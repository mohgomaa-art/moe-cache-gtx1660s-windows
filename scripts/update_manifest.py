"""Generate reproducible raw artifact inventory + M1 halted-scope status in benchmarks/MANIFEST.md."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = REPO_ROOT / "benchmarks" / "raw"
PROCESSED_ROOT = REPO_ROOT / "benchmarks" / "processed"
MANIFEST_PATH = REPO_ROOT / "benchmarks" / "MANIFEST.md"


def count_expected_rows() -> dict[str, int]:
    counts: dict[str, int] = {}
    for cfg_dir in sorted(p for p in RAW_ROOT.iterdir() if p.is_dir()):
        cfg = cfg_dir.name
        if cfg.startswith("bench_ncmoe_"):
            mj = cfg_dir / "run-1" / "bench_stdout.jsonl"
            for line in mj.read_text(encoding="utf-8").splitlines():
                if line.strip().startswith("{"):
                    obj = json.loads(line)
                    if obj.get("n_prompt", 0) > 0:
                        counts[cfg] = len(obj.get("samples_ts", []))
                        break
        elif cfg.startswith(("cliff_ncmoe_", "m1e_", "prior_server_")):
            counts[cfg] = sum(1 for d in cfg_dir.iterdir() if d.is_dir() and d.name.startswith("run-"))
        elif cfg == "prior_bench_sweep_48_30":
            for n in [48, 40, 38, 36, 34, 32, 30]:
                counts[f"prior_bench_ncmoe_{n}"] = 1
        elif cfg == "prior_bench_sweep_28_24":
            for n in [28, 26, 24]:
                counts[f"prior_bench_ncmoe_{n}"] = 1
    return counts


def count_expected_opt_rows() -> int:
    count = 0
    for cfg_dir in sorted(p for p in RAW_ROOT.iterdir() if p.is_dir() and p.name.startswith("opt_")):
        if (cfg_dir / "run-1" / "metrics.json").is_file():
            count += 1
    return count


def count_expected_s4_rows() -> tuple[int, int]:
    runs = 0
    cfgs = 0
    for cfg_dir in sorted(p for p in RAW_ROOT.iterdir() if p.is_dir() and p.name.startswith("s4_")):
        cfgs += 1
        runs += sum(1 for r in cfg_dir.iterdir() if r.is_dir() and r.name.startswith("run-") and (r / "run.json").is_file())
    return runs, cfgs


def count_expected_ppl_rows() -> int:
    return sum(1 for p in RAW_ROOT.iterdir() if p.is_dir() and p.name.startswith("perplexity_") and (p / "run-1" / "metrics.json").is_file())


def update_manifest() -> None:
    expected = count_expected_rows()
    total_expected = sum(expected.values())
    expected_opt = count_expected_opt_rows()
    s4_runs, s4_cfgs = count_expected_s4_rows()
    ppl_rows = count_expected_ppl_rows()

    marker = "## 4. Repository `benchmarks/raw/` Inventory (M1 Controlled + M0 Scrubbed Prior Logs)"
    base = MANIFEST_PATH.read_text(encoding="utf-8")
    if marker in base:
        base = re.sub(r"(?:\r?\n---\s*)+$", "", base[: base.index(marker)].rstrip()) + "\n"

    lines = [
        base.rstrip(),
        "",
        "---",
        "",
        marker,
        "",
        "Note on M1 scope: Controlled M1d (`cliff_ncmoe_28`, `cliff_ncmoe_26`, `n=3`), M1e (`cold` vs `warm`, `n=3`), and M1c partial (`bench_ncmoe_48` through `bench_ncmoe_40`, `r=5`) completed before the user directed stopping further benchmarking (`stop benshmarking we have already enough to note`). Remaining planned runs (M1a `n=5` server matrix, M1b isolated `8K` vs `16K` at `cache 3072`, remaining M1c points `39..24`, and M1f `llama-perplexity`) were not executed and remain unmeasured or `n=1`/`n=2` from Session 1 exploratory logs.",
        "",
        f"Note on Session 3 (`v0.2.0` Optimization Before/After Extension): `{expected_opt}` complete two-turn desktop-load optimization benchmarks (`~9.5 GiB` free physical RAM) plus `1` post-optimization live UI cancellation verification log (`opt_ui_cancel_32k_q4`) are stored under `benchmarks/raw/opt_*/run-1/` and extracted strictly separately into `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json`.",
        "",
        f"Note on Session 4 (`v0.3.0` Controlled H1-H9 Closure + M1f Perplexity): `{s4_runs}` controlled GPU benchmark runs across `{s4_cfgs}` conditions (`s4_*`, with graceful `CTRL_C_EVENT` cache-stats logging, `1 Hz nvidia-smi dmon` power/PCIe counters, and filtered process-scoped `typeperf_proc.csv`) plus `{ppl_rows}` `llama-perplexity` baseline (`perplexity_ablit_iq3_xxs`) are archived separately and extracted into `benchmarks/processed/s4_runs.csv`, `s4_summary.csv`, `s4_comparisons.json`, `h7_trace_replay.csv`, and `perplexity.csv`.",
        "",
        f"Expected `benchmarks/processed/runs.csv` total rows: `{total_expected}` across `{len(expected)}` series. Expected `benchmarks/processed/optimization_ab.csv` rows: `{expected_opt}`. Expected `benchmarks/processed/s4_runs.csv` rows: `{s4_runs}` across `{s4_cfgs}` configs. Expected `benchmarks/processed/perplexity.csv` rows: `{ppl_rows}`.",
        "",
        "### 4.1 Series Row Contract",
        "",
        "| Config | Raw Source Directory | Expected Rows in `runs.csv` | Session / Replicates |",
        "| :--- | :--- | ---: | :--- |",
    ]
    for cfg in sorted(expected.keys()):
        if cfg.startswith("bench_ncmoe_"):
            raw_src = f"`benchmarks/raw/{cfg}/run-1/`"
            note = "Session 2 controlled (`r=5` repeats)"
        elif cfg.startswith("prior_bench_ncmoe_"):
            n_val = int(cfg.split("_")[-1])
            folder = "prior_bench_sweep_48_30" if n_val >= 30 else "prior_bench_sweep_28_24"
            raw_src = f"`benchmarks/raw/{folder}/run-1/`"
            note = "Session 1 exploratory (`r=3` aggregated summary row)"
        elif cfg.startswith("cliff_ncmoe_"):
            raw_src = f"`benchmarks/raw/{cfg}/run-1..3/`"
            note = "Session 2 controlled (`n=3` runs with 1 Hz `typeperf`)"
        elif cfg.startswith("m1e_"):
            raw_src = f"`benchmarks/raw/{cfg}/run-1..3/`"
            note = "Session 2 controlled (`n=3` server restarts)"
        else:
            raw_src = f"`benchmarks/raw/{cfg}/`"
            note = f"Session 1 exploratory (`n={expected[cfg]}` server log)"
        lines.append(f"| `{cfg}` | {raw_src} | {expected[cfg]} | {note} |")

    lines.extend([
        "",
        "### 4.2 Complete `benchmarks/raw/` File Checksums",
        "",
        "| Relative Path (`benchmarks/raw/`) | Bytes | SHA-256 |",
        "| :--- | ---: | :--- |",
    ])
    for p in sorted(RAW_ROOT.rglob("*")):
        if p.is_file():
            rel = p.relative_to(RAW_ROOT).as_posix()
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            lines.append(f"| `{rel}` | {p.stat().st_size} | `{digest}` |")

    MANIFEST_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Updated MANIFEST.md ({total_expected} expected runs.csv rows, {len(expected)} configs).")


if __name__ == "__main__":
    update_manifest()
