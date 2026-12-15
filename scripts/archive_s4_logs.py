"""Copy and scrub Session 4 (H1..H9 + S3_dio) raw telemetry logs from moe-research into benchmarks/raw/."""
from __future__ import annotations

import csv
import json
import os
import re
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
USER_HOME = Path(os.environ.get("USERPROFILE", r"C:\Users\REDACTED"))
RESEARCH_RAW = Path(os.environ.get("MOE_RESEARCH_DIR", str(USER_HOME / "Desktop" / "LOMAA" / "moe-research"))) / "experiments" / "raw"
RESEARCH_MEAS = RESEARCH_RAW.parent.parent / "measurements"
DST_RAW = REPO_ROOT / "benchmarks" / "raw"

USERNAME = os.environ.get("USERNAME", "")


def scrub_text(text: str) -> str:
    text = re.sub(r"[A-Za-z]:\\Users\\[^\\\s\"']+", r"C:\\Users\\REDACTED", text)
    if USERNAME:
        text = re.sub(rf"\b{re.escape(USERNAME)}\b", "REDACTED", text, flags=re.IGNORECASE)
    text = re.sub(r"\\\\[A-Za-z0-9._-]+\\", r"\\\\HOST\\", text)
    return text


def filter_typeperf(src: Path, dst: Path, target_pid: int | None) -> None:
    if not src.is_file():
        return
    txt = src.read_text(encoding="utf-8-sig", errors="replace")
    lines = [ln for ln in txt.splitlines() if ln.strip()]
    if len(lines) < 2:
        return
    rows = list(csv.reader(lines))
    header = rows[0]
    pid_tag = f"pid_{target_pid}_" if target_pid else None
    keep_idx = [0] + [
        i
        for i, h in enumerate(header[1:], start=1)
        if ("Dedicated Usage" in h or "Shared Usage" in h) and (pid_tag is None or pid_tag in h)
    ]
    if len(keep_idx) <= 1:
        return

    clean_header = [
        scrub_text(re.sub(r"pid_\d+_", "pid_TARGET_", header[i])) for i in keep_idx
    ]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(clean_header)
        for r in rows[1:]:
            if len(r) < len(header):
                continue
            w.writerow([r[i] for i in keep_idx])


def clean_json_obj(obj: object) -> object:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k in {"top_processes", "power_plan"}:
                continue
            out[k] = clean_json_obj(v)
        return out
    if isinstance(obj, list):
        return [clean_json_obj(x) for x in obj]
    if isinstance(obj, str):
        return scrub_text(obj)
    return obj


def main() -> None:
    count = 0
    for stage_dir in sorted(p for p in RESEARCH_RAW.iterdir() if p.is_dir()):
        for cond_dir in sorted(p for p in stage_dir.iterdir() if p.is_dir()):
            dst_cfg = f"s4_{cond_dir.name}"
            for run_dir in sorted(p for p in cond_dir.iterdir() if p.is_dir() and p.name.startswith("run-")):
                dst_dir = DST_RAW / dst_cfg / run_dir.name
                dst_dir.mkdir(parents=True, exist_ok=True)

                run_json_path = run_dir / "run.json"
                target_pid = None
                if run_json_path.is_file():
                    rj = json.loads(run_json_path.read_text(encoding="utf-8-sig"))
                    target_pid = rj.get("target_pid")
                    rj_clean = clean_json_obj(rj)
                    (dst_dir / "run.json").write_text(
                        json.dumps(rj_clean, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
                    )

                for jname in ("client.json", "pre_run_gpu.json", "post_run_gpu.json", "pre_run_system.json", "post_run_system.json"):
                    jp = run_dir / jname
                    if jp.is_file():
                        data = json.loads(jp.read_text(encoding="utf-8-sig"))
                        (dst_dir / jname).write_text(
                            json.dumps(clean_json_obj(data), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
                        )

                for tname in ("server_stderr.log", "bench_stdout.jsonl", "bench_stderr.log", "dmon.csv"):
                    tp = run_dir / tname
                    if tp.is_file():
                        (dst_dir / tname).write_text(
                            scrub_text(tp.read_text(encoding="utf-8-sig", errors="replace")), encoding="utf-8"
                        )

                filter_typeperf(run_dir / "typeperf.csv", dst_dir / "typeperf_proc.csv", target_pid)

                trace_src = run_dir / "route.trace"
                if trace_src.is_file():
                    shutil.copy2(trace_src, dst_dir / "route.trace")

                count += 1

    # Also archive scrubbed perplexity stderr/stdout cleanly if needed
    for rp in DST_RAW.glob("perplexity_*/run-*/*.log"):
        rp.write_text(scrub_text(rp.read_text(encoding="utf-8", errors="replace")), encoding="utf-8")

    # Vendor upstream trace_replay dependencies for offline reproduction
    vendor_dst = REPO_ROOT / "scripts" / "vendor"
    vendor_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(
        RESEARCH_RAW.parent.parent / "harness" / "vendor" / "moe_cache_tune_upstream.py",
        vendor_dst / "moe_cache_tune_upstream.py",
    )
    shutil.copy2(
        RESEARCH_RAW.parent.parent / "harness" / "py" / "trace_replay.py",
        REPO_ROOT / "scripts" / "trace_replay.py",
    )

    # Fix trace_replay.py import path to point cleanly at scripts/vendor/
    tr_path = REPO_ROOT / "scripts" / "trace_replay.py"
    tr_txt = tr_path.read_text(encoding="utf-8")
    tr_txt = tr_txt.replace('os.path.join(HERE, "..", "vendor")', 'os.path.join(HERE, "vendor")')
    tr_path.write_text(tr_txt, encoding="utf-8")

    # Save replay CSVs alongside raw h7 artifacts for exact verification
    h7_dir = DST_RAW / "s4_h7_trace" / "run-1"
    for cname in ("h7_hitrate_vs_cache.csv", "h7_hitrate_skip0.csv"):
        csrc = RESEARCH_MEAS / cname
        if csrc.is_file():
            shutil.copy2(csrc, h7_dir / cname)

    print(f"Archived and scrubbed {count} Session 4 runs + perplexity + trace_replay.")


if __name__ == "__main__":
    main()
