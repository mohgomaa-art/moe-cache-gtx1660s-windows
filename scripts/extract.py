"""Deterministic extraction pipeline: benchmarks/raw/ -> benchmarks/processed/*.csv."""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = REPO_ROOT / "benchmarks" / "raw"
PROCESSED_ROOT = REPO_ROOT / "benchmarks" / "processed"
SCHEMA_ROOT = REPO_ROOT / "benchmarks" / "schemas"

RUN_COLUMNS = [
    "config",
    "source",
    "context",
    "cache_mib",
    "run",
    "pp_tok_s",
    "tg_tok_s",
    "vram_used_mib",
    "vram_free_mib",
    "shared_gpu_mib",
    "pagefile_delta_mb",
    "wall_s",
    "temp_c",
    "cold_or_warm",
]

PROMPT_COLUMNS = [
    "config",
    "run",
    "prompt_index",
    "task_id",
    "cache_n",
    "prompt_tokens",
    "prompt_ms",
    "pp_tok_s",
    "eval_tokens",
    "eval_ms",
    "tg_tok_s",
    "cold_or_warm",
]

SUMMARY_COLUMNS = [
    "config",
    "source",
    "session",
    "context",
    "cache_mib",
    "cold_or_warm",
    "n",
    "reported_repeats",
    "pp_mean",
    "pp_sd",
    "tg_mean",
    "tg_sd",
    "vram_used_mean",
    "vram_free_mean",
    "shared_gpu_mean",
    "pagefile_delta_mean",
    "wall_mean",
    "temp_mean",
]

OPT_AB_COLUMNS = [
    "config",
    "group",
    "phase_label",
    "context",
    "kv_type",
    "cache_mib",
    "cpu_share",
    "load_mode",
    "direct_io_env",
    "direct_io_active",
    "batch_ubatch",
    "threads_tb",
    "load_s",
    "t1_pp_tok_s",
    "t1_tg_tok_s",
    "t2_pp_tok_s",
    "t2_tg_tok_s",
    "moe_hit_rate_small_pct",
    "moe_uploaded_small_mib",
    "direct_io_read_mib",
    "fa_fallback_warn",
    "pinned_mib",
    "free_ram_gb",
    "commit_used_gb",
    "vram_used_mib",
    "vram_free_mib",
]


def parse_bench_jsonl(text: str) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Parse llama-bench JSONL lines into (pp512_record, tg128_record)."""
    pp_rec = None
    tg_rec = None
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        obj = json.loads(line)
        if obj.get("n_prompt", 0) > 0 and obj.get("n_gen", 0) == 0:
            pp_rec = obj
        elif obj.get("n_gen", 0) > 0 and obj.get("n_prompt", 0) == 0:
            tg_rec = obj
    return pp_rec, tg_rec


def parse_prior_bench_sweep_md(text: str) -> list[dict[str, Any]]:
    """Parse llama-bench Markdown table sweep log into per-ncmoe summary dicts."""
    rows: dict[int, dict[str, Any]] = {}
    table_re = re.compile(
        r"\|\s*qwen3moe[^|]+\|\s*[^|]+\|\s*[^|]+\|\s*CUDA\s*\|\s*\d+\s*\|\s*(\d+)\s*\|"
        r"\s*\d+\s*\|\s*\d+\s*\|\s*\w+\s*\|\s*\w+\s*\|\s*\d+\s*\|\s*(pp512|tg128)\s*\|"
        r"\s*([0-9.]+)\s*(?:\+/-|±)\s*([0-9.]+)\s*\|"
    )
    for m in table_re.finditer(text):
        ncmoe = int(m.group(1))
        test_name = m.group(2)
        mean_val = float(m.group(3))
        sd_val = float(m.group(4))
        entry = rows.setdefault(
            ncmoe,
            {
                "ncmoe": ncmoe,
                "pp_mean": None,
                "pp_sd": None,
                "tg_mean": None,
                "tg_sd": None,
            },
        )
        if test_name == "pp512":
            entry["pp_mean"] = mean_val
            entry["pp_sd"] = sd_val
        else:
            entry["tg_mean"] = mean_val
            entry["tg_sd"] = sd_val
    return [rows[k] for k in sorted(rows.keys(), reverse=True)]


def _log_time_to_seconds(ts: str) -> float:
    """Convert llama-server M.SS.mmm timestamp token (e.g. '4.28.783.479' or '0.04.743.277') to seconds."""
    parts = ts.split(".")
    if len(parts) < 3:
        return 0.0
    mins = int(parts[0])
    secs = int(parts[1])
    millis = int(parts[2])
    return mins * 60.0 + secs + millis / 1000.0


def parse_server_stderr_timings(text: str) -> dict[str, Any]:
    """Parse slot timing entries, wall window, and pin line from llama-server stderr."""
    pin_match = re.search(r"pin:\s*pinned\s*([0-9.]+)\s*of\s*([0-9.]+)\s*MiB", text)
    launch_times = re.findall(r"^(\d+\.\d+\.\d+\.\d+)\s+I\s+slot\s+launch_slot_:", text, flags=re.M)
    release_times = re.findall(r"^(\d+\.\d+\.\d+\.\d+)\s+I\s+slot\s+release:", text, flags=re.M)

    prompt_re = re.compile(
        r"task\s+(\d+)\s*\|\s*prompt eval time\s*=\s*([0-9.]+)\s*ms\s*/\s*(\d+)\s*tokens\s*\([^,]+,\s*([0-9.]+)\s*tokens per second\)"
    )
    eval_re = re.compile(
        r"task\s+(\d+)\s*\|\s*eval time\s*=\s*([0-9.]+)\s*ms\s*/\s*(\d+)\s*tokens\s*\([^,]+,\s*([0-9.]+)\s*tokens per second\)"
    )

    prompts_by_task: dict[int, dict[str, Any]] = {}
    for m in prompt_re.finditer(text):
        tid = int(m.group(1))
        prompts_by_task.setdefault(tid, {"task_id": tid})
        prompts_by_task[tid].update(
            {
                "prompt_ms": float(m.group(2)),
                "prompt_tokens": int(m.group(3)),
                "pp_tok_s": float(m.group(4)),
            }
        )
    for m in eval_re.finditer(text):
        tid = int(m.group(1))
        prompts_by_task.setdefault(tid, {"task_id": tid})
        prompts_by_task[tid].update(
            {
                "eval_ms": float(m.group(2)),
                "eval_tokens": int(m.group(3)),
                "tg_tok_s": float(m.group(4)),
            }
        )

    ordered = [prompts_by_task[k] for k in sorted(prompts_by_task.keys())]
    wall_s = None
    if launch_times and release_times:
        wall_s = round(_log_time_to_seconds(release_times[-1]) - _log_time_to_seconds(launch_times[0]), 3)

    return {
        "pinned_mib": float(pin_match.group(1)) if pin_match else None,
        "mmap_total_mib": float(pin_match.group(2)) if pin_match else None,
        "wall_s": wall_s,
        "prompts": ordered,
    }


def mean_sd(values: list[float]) -> tuple[float | None, float | None]:
    if not values:
        return None, None
    mean = sum(values) / len(values)
    if len(values) < 2:
        return round(mean, 4), 0.0
    var = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    return round(mean, 4), round(math.sqrt(var), 4)


def fmt_csv_val(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, float):
        return f"{v:.4f}".rstrip("0").rstrip(".") if not math.isnan(v) else ""
    return str(v)


def extract_all(
    raw_root: Path = RAW_ROOT, processed_root: Path = PROCESSED_ROOT
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Extract runs, prompt details, and aggregated summary statistics from raw_root."""
    processed_root.mkdir(parents=True, exist_ok=True)
    run_rows: list[dict[str, Any]] = []
    prompt_rows: list[dict[str, Any]] = []
    prior_sd_lookup: dict[str, tuple[float | None, float | None, int]] = {}

    if not raw_root.exists():
        raise FileNotFoundError(f"Missing raw root: {raw_root}")

    for cfg_dir in sorted(p for p in raw_root.iterdir() if p.is_dir()):
        cfg = cfg_dir.name

        # 1. M1c llama-bench -r 5 JSONL sweep
        if cfg.startswith("bench_ncmoe_"):
            run_dir = cfg_dir / "run-1"
            metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
            pp_rec, tg_rec = parse_bench_jsonl((run_dir / "bench_stdout.jsonl").read_text(encoding="utf-8"))
            if not pp_rec or not tg_rec:
                continue
            pp_samples = pp_rec.get("samples_ts", [])
            tg_samples = tg_rec.get("samples_ts", [])
            n_reps = min(len(pp_samples), len(tg_samples))
            gpu = metrics.get("gpu_samples", {})
            for idx in range(n_reps):
                run_rows.append(
                    {
                        "config": cfg,
                        "source": "bench",
                        "context": metrics.get("context", 640),
                        "cache_mib": metrics.get("cache_mib", 0),
                        "run": idx + 1,
                        "pp_tok_s": pp_samples[idx],
                        "tg_tok_s": tg_samples[idx],
                        "vram_used_mib": gpu.get("peak_used_mib"),
                        "vram_free_mib": gpu.get("min_free_mib"),
                        "shared_gpu_mib": None,
                        "pagefile_delta_mb": metrics.get("pagefile_delta_mb"),
                        "wall_s": metrics.get("wall_s"),
                        "temp_c": gpu.get("peak_temp_c"),
                        "cold_or_warm": "warm",
                    }
                )
            continue

        # 2. M1d typeperf cliff attribution runs
        if cfg.startswith("cliff_ncmoe_"):
            for run_dir in sorted(p for p in cfg_dir.iterdir() if p.is_dir() and p.name.startswith("run-")):
                metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
                pp_rec, tg_rec = parse_bench_jsonl((run_dir / "bench_stdout.jsonl").read_text(encoding="utf-8"))
                gpu = metrics.get("gpu_samples", {})
                tp = metrics.get("typeperf", {})
                run_rows.append(
                    {
                        "config": cfg,
                        "source": "bench",
                        "context": metrics.get("context", 640),
                        "cache_mib": metrics.get("cache_mib", 0),
                        "run": metrics["run"],
                        "pp_tok_s": round(pp_rec["avg_ts"], 4) if pp_rec else None,
                        "tg_tok_s": round(tg_rec["avg_ts"], 4) if tg_rec else None,
                        "vram_used_mib": gpu.get("peak_used_mib"),
                        "vram_free_mib": gpu.get("min_free_mib"),
                        "shared_gpu_mib": tp.get("shared_peak_mib"),
                        "pagefile_delta_mb": metrics.get("pagefile_delta_mb"),
                        "wall_s": metrics.get("wall_s"),
                        "temp_c": gpu.get("peak_temp_c"),
                        "cold_or_warm": "warm",
                    }
                )
            continue

        # 3. M1e cold vs warm latency runs
        if cfg.startswith("m1e_"):
            for run_dir in sorted(p for p in cfg_dir.iterdir() if p.is_dir() and p.name.startswith("run-")):
                metrics = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
                p0 = metrics["prompts"][0]
                t = p0["timings"]
                gpu = metrics.get("gpu_samples", {})
                after_gpu = (metrics.get("after_suite") or {}).get("gpu") or {}
                run_rows.append(
                    {
                        "config": cfg,
                        "source": "server",
                        "context": metrics.get("context", 8192),
                        "cache_mib": metrics.get("cache_mib", 0),
                        "run": metrics["run"],
                        "pp_tok_s": round(t["prompt_per_second"], 4),
                        "tg_tok_s": round(t["predicted_per_second"], 4),
                        "vram_used_mib": gpu.get("peak_used_mib") if gpu.get("peak_used_mib") is not None else after_gpu.get("used_mib"),
                        "vram_free_mib": gpu.get("min_free_mib") if gpu.get("min_free_mib") is not None else after_gpu.get("free_mib"),
                        "shared_gpu_mib": None,
                        "pagefile_delta_mb": metrics.get("pagefile_delta_mb"),
                        "wall_s": metrics.get("wall_s"),
                        "temp_c": after_gpu.get("temp_c") or gpu.get("peak_temp_c"),
                        "cold_or_warm": metrics.get("cold_or_warm", "cold"),
                    }
                )
                prompt_rows.append(
                    {
                        "config": cfg,
                        "run": metrics["run"],
                        "prompt_index": 1,
                        "task_id": 0,
                        "cache_n": t.get("cache_n", 0),
                        "prompt_tokens": t.get("prompt_n"),
                        "prompt_ms": round(t.get("prompt_ms", 0.0), 3),
                        "pp_tok_s": round(t.get("prompt_per_second", 0.0), 4),
                        "eval_tokens": t.get("predicted_n"),
                        "eval_ms": round(t.get("predicted_ms", 0.0), 3),
                        "tg_tok_s": round(t.get("predicted_per_second", 0.0), 4),
                        "cold_or_warm": metrics.get("cold_or_warm", "cold"),
                    }
                )
            continue

        # 4. Prior Session 1 llama-bench Markdown sweeps
        if cfg.startswith("prior_bench_sweep_"):
            txt = (cfg_dir / "run-1" / "bench_sweep_stdout.txt").read_text(encoding="utf-8")
            for item in parse_prior_bench_sweep_md(txt):
                sub_cfg = f"prior_bench_ncmoe_{item['ncmoe']}"
                prior_sd_lookup[sub_cfg] = (item["pp_sd"], item["tg_sd"], 3)
                run_rows.append(
                    {
                        "config": sub_cfg,
                        "source": "bench",
                        "context": 640,
                        "cache_mib": 0,
                        "run": 1,
                        "pp_tok_s": item["pp_mean"],
                        "tg_tok_s": item["tg_mean"],
                        "vram_used_mib": None,
                        "vram_free_mib": None,
                        "shared_gpu_mib": None,
                        "pagefile_delta_mb": None,
                        "wall_s": None,
                        "temp_c": None,
                        "cold_or_warm": "warm",
                    }
                )
            continue

        # 5. Prior Session 1 llama-server 5-prompt runs
        if cfg.startswith("prior_server_"):
            ctx = 16384 if "_16k" in cfg else 8192
            m_cache = re.search(r"cache_(\d+)_", cfg)
            cache_mib = int(m_cache.group(1)) if m_cache else 0
            for run_dir in sorted(p for p in cfg_dir.iterdir() if p.is_dir() and p.name.startswith("run-")):
                run_num = int(run_dir.name.split("-")[1])
                parsed = parse_server_stderr_timings((run_dir / "server_stderr.log").read_text(encoding="utf-8"))
                prompts = parsed["prompts"]
                tot_ptok = sum(p["prompt_tokens"] for p in prompts)
                tot_pms = sum(p["prompt_ms"] for p in prompts)
                tot_etok = sum(p["eval_tokens"] for p in prompts)
                tot_ems = sum(p["eval_ms"] for p in prompts)
                agg_pp = round(tot_ptok / (tot_pms / 1000.0), 4) if tot_pms > 0 else None
                agg_tg = round(tot_etok / (tot_ems / 1000.0), 4) if tot_ems > 0 else None
                c_or_w = "mixed" if cfg == "prior_server_cpu_moe_8k" else "warm"

                run_rows.append(
                    {
                        "config": cfg,
                        "source": "server",
                        "context": ctx,
                        "cache_mib": cache_mib,
                        "run": run_num,
                        "pp_tok_s": agg_pp,
                        "tg_tok_s": agg_tg,
                        "vram_used_mib": None,
                        "vram_free_mib": None,
                        "shared_gpu_mib": None,
                        "pagefile_delta_mb": None,
                        "wall_s": parsed["wall_s"],
                        "temp_c": None,
                        "cold_or_warm": c_or_w,
                    }
                )
                for idx, p in enumerate(prompts, start=1):
                    p_mode = "cold" if (c_or_w == "mixed" and idx == 1) else "warm"
                    prompt_rows.append(
                        {
                            "config": cfg,
                            "run": run_num,
                            "prompt_index": idx,
                            "task_id": p["task_id"],
                            "cache_n": None,
                            "prompt_tokens": p["prompt_tokens"],
                            "prompt_ms": p["prompt_ms"],
                            "pp_tok_s": p["pp_tok_s"],
                            "eval_tokens": p["eval_tokens"],
                            "eval_ms": p["eval_ms"],
                            "tg_tok_s": p["tg_tok_s"],
                            "cold_or_warm": p_mode,
                        }
                    )

    # Sort deterministically
    run_rows.sort(key=lambda r: (r["config"], r["run"]))

    with open(processed_root / "runs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=RUN_COLUMNS)
        w.writeheader()
        for r in run_rows:
            w.writerow({k: fmt_csv_val(r[k]) for k in RUN_COLUMNS})

    with open(processed_root / "prompts.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PROMPT_COLUMNS)
        w.writeheader()
        for r in prompt_rows:
            w.writerow({k: fmt_csv_val(r[k]) for k in PROMPT_COLUMNS})

    # Build grouped summary CSV cleanly without merging distinct sessions/sources
    grouped: dict[tuple[str, str, int, int, str], list[dict[str, Any]]] = {}
    for r in run_rows:
        key = (r["config"], r["source"], r["context"], r["cache_mib"], r["cold_or_warm"])
        grouped.setdefault(key, []).append(r)

    summary_rows: list[dict[str, Any]] = []
    for (cfg, src, ctx, cache_mib, c_w), items in grouped.items():
        session = "session_1_exploratory" if cfg.startswith("prior_") else "session_2_controlled"
        pp_vals = [x["pp_tok_s"] for x in items if x["pp_tok_s"] is not None]
        tg_vals = [x["tg_tok_s"] for x in items if x["tg_tok_s"] is not None]
        vram_u = [x["vram_used_mib"] for x in items if x["vram_used_mib"] is not None]
        vram_f = [x["vram_free_mib"] for x in items if x["vram_free_mib"] is not None]
        shr_g = [x["shared_gpu_mib"] for x in items if x["shared_gpu_mib"] is not None]
        pf_d = [x["pagefile_delta_mb"] for x in items if x["pagefile_delta_mb"] is not None]
        walls = [x["wall_s"] for x in items if x["wall_s"] is not None]
        temps = [x["temp_c"] for x in items if x["temp_c"] is not None]

        pp_m, pp_s = mean_sd(pp_vals)
        tg_m, tg_s = mean_sd(tg_vals)
        reps = len(items)
        if cfg in prior_sd_lookup:
            pp_s, tg_s, reps = prior_sd_lookup[cfg]

        summary_rows.append(
            {
                "config": cfg,
                "source": src,
                "session": session,
                "context": ctx,
                "cache_mib": cache_mib,
                "cold_or_warm": c_w,
                "n": len(items),
                "reported_repeats": reps,
                "pp_mean": pp_m,
                "pp_sd": pp_s,
                "tg_mean": tg_m,
                "tg_sd": tg_s,
                "vram_used_mean": mean_sd(vram_u)[0],
                "vram_free_mean": mean_sd(vram_f)[0],
                "shared_gpu_mean": mean_sd(shr_g)[0],
                "pagefile_delta_mean": mean_sd(pf_d)[0],
                "wall_mean": mean_sd(walls)[0],
                "temp_mean": mean_sd(temps)[0],
            }
        )

    with open(processed_root / "summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SUMMARY_COLUMNS)
        w.writeheader()
        for r in summary_rows:
            w.writerow({k: fmt_csv_val(r[k]) for k in SUMMARY_COLUMNS})

    profile_path = raw_root / "system_profile.json"
    facts: dict[str, Any] = {}
    if profile_path.exists():
        facts = json.loads(profile_path.read_text(encoding="utf-8"))
    # Merge directly parsed facts from raw logs
    pin_src = raw_root / "prior_server_cache_3584_8k" / "run-2" / "server_stderr.log"
    if pin_src.exists():
        parsed_pin = parse_server_stderr_timings(pin_src.read_text(encoding="utf-8"))
        facts["pinned_mib"] = parsed_pin.get("pinned_mib")
        facts["mmap_total_mib"] = parsed_pin.get("mmap_total_mib")
    m1d_28 = [r for r in summary_rows if r["config"] == "cliff_ncmoe_28"]
    m1d_26 = [r for r in summary_rows if r["config"] == "cliff_ncmoe_26"]
    if m1d_28 and m1d_26:
        facts["m1d_ncmoe28_shared_mib"] = m1d_28[0]["shared_gpu_mean"]
        facts["m1d_ncmoe26_shared_mib"] = m1d_26[0]["shared_gpu_mean"]
        facts["cliff_cause_label"] = "cause unconfirmed"
    (processed_root / "system_facts.json").write_text(
        json.dumps(facts, indent=2), encoding="utf-8"
    )

    hr_kfs_src = raw_root / "hr_kfs_audit" / "run-1" / "metrics.json"
    if hr_kfs_src.exists():
        (processed_root / "hr_kfs_audit.json").write_text(
            hr_kfs_src.read_text(encoding="utf-8"), encoding="utf-8"
        )

    resp_src = raw_root / "prior_server_cache_3584_8k" / "run-2" / "responses.json"
    if resp_src.exists():
        resp_list = json.loads(resp_src.read_text(encoding="utf-8"))
        ar = next((x for x in resp_list if x.get("name") == "arabic_med"), None)
        py = next((x for x in resp_list if x.get("name") == "python_code"), None)
        obs = {
            "source_file": "benchmarks/raw/prior_server_cache_3584_8k/run-2/responses.json",
            "arabic_med_completion_tokens": (ar or {}).get("usage", {}).get("completion_tokens"),
            "arabic_terms_observed": [
                t for t in ["خلايا مغصية", "تهابض نسيجي"] if t in ((ar or {}).get("content", ""))
            ],
            "python_docstring_duplicate_line": (
                ">>> second_largest_distinct([1, 1, 1, 1])"
                if "second_largest_distinct([1, 1, 1, 1])" in ((py or {}).get("content", ""))
                else None
            ),
        }
        (processed_root / "quality_observations.json").write_text(
            json.dumps(obs, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    extract_optimization_ab(raw_root, processed_root)
    from extract_s4 import extract_session4_and_perplexity

    extract_session4_and_perplexity(raw_root, processed_root, run_rows)
    return run_rows, prompt_rows, summary_rows


def extract_optimization_ab(raw_root: Path = RAW_ROOT, processed_root: Path = PROCESSED_ROOT) -> list[dict[str, Any]]:
    """Extract Session 3 Before/After desktop-load runs and live UI cancel log cleanly."""
    opt_rows: list[dict[str, Any]] = []
    for cfg_dir in sorted(p for p in raw_root.iterdir() if p.is_dir() and p.name.startswith("opt_")):
        run_dir = cfg_dir / "run-1"
        meta_path = run_dir / "metrics.json"
        log_path = run_dir / "server_stderr.log"
        if not meta_path.is_file() or not log_path.is_file():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        txt = log_path.read_text(encoding="utf-8", errors="replace")
        parsed = parse_server_stderr_timings(txt)
        prompts = parsed["prompts"]
        if len(prompts) < 2:
            continue

        dio_m = re.search(r"direct I/O (on|off)", txt)
        dio_read_m = re.search(r"llama_moe_cache: direct I/O: ([0-9.]+) MiB read", txt)
        hit_small_m = re.search(
            r"llama_moe_cache: ubatch <= 8: hits = \d+, misses = \d+ \(\d+ on the CPU\), hit rate = ([0-9.]+)%, uploaded = ([0-9.]+) MiB",
            txt,
        )
        fa_warn = 1 if "no FlashAttention vector kernel compiled" in txt else 0

        opt_rows.append(
            {
                "config": meta["config"],
                "group": meta["group"],
                "phase_label": meta["phase_label"],
                "context": int(meta["context"]),
                "kv_type": meta["kv_type"],
                "cache_mib": int(meta["cache_mib"]),
                "cpu_share": float(meta["cpu_share"]),
                "load_mode": meta["load_mode"],
                "direct_io_env": meta["direct_io_env"],
                "direct_io_active": dio_m.group(1) if dio_m else "unknown",
                "batch_ubatch": meta["batch_ubatch"],
                "threads_tb": meta["threads_tb"],
                "load_s": meta.get("load_s"),
                "t1_pp_tok_s": prompts[0]["pp_tok_s"],
                "t1_tg_tok_s": prompts[0]["tg_tok_s"],
                "t2_pp_tok_s": prompts[1]["pp_tok_s"],
                "t2_tg_tok_s": prompts[1]["tg_tok_s"],
                "moe_hit_rate_small_pct": float(hit_small_m.group(1)) if hit_small_m else None,
                "moe_uploaded_small_mib": float(hit_small_m.group(2)) if hit_small_m else None,
                "direct_io_read_mib": float(dio_read_m.group(1)) if dio_read_m else None,
                "fa_fallback_warn": fa_warn,
                "pinned_mib": parsed["pinned_mib"],
                "free_ram_gb": meta.get("free_ram_gb"),
                "commit_used_gb": meta.get("commit_used_gb"),
                "vram_used_mib": meta.get("vram_used_mib"),
                "vram_free_mib": meta.get("vram_free_mib"),
            }
        )

    if opt_rows:
        with open(processed_root / "optimization_ab.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=OPT_AB_COLUMNS)
            w.writeheader()
            for r in opt_rows:
                w.writerow({k: fmt_csv_val(r[k]) for k in OPT_AB_COLUMNS})

    ui_log = raw_root / "opt_ui_cancel_32k_q4" / "run-1" / "server_stderr.log"
    if ui_log.is_file():
        utxt = ui_log.read_text(encoding="utf-8", errors="replace")
        uparsed = parse_server_stderr_timings(utxt)
        ctx_m = re.search(r"n_ctx_slot = (\d+)", utxt)
        cancel_m = re.search(r"^(\d+\.\d+\.\d+\.\d+)\s+W\s+srv\s+stop: cancel task, id_task = (\d+)", utxt, flags=re.M)
        rel_after = None
        cancel_latency_ms = None
        if cancel_m:
            tid = cancel_m.group(2)
            rel_m = re.search(rf"^(\d+\.\d+\.\d+\.\d+)\s+I\s+slot\s+release:.*stop processing", utxt[cancel_m.end():], flags=re.M)
            if rel_m:
                rel_after = rel_m.group(1)
                cancel_latency_ms = round((_log_time_to_seconds(rel_after) - _log_time_to_seconds(cancel_m.group(1))) * 1000.0, 1)
        p0 = uparsed["prompts"][0] if uparsed["prompts"] else {}
        ui_info = {
            "source_file": "benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log",
            "n_ctx_slot": int(ctx_m.group(1)) if ctx_m else None,
            "webui_disabled": "The UI is disabled" in utxt,
            "fa_fallback_warn": "no FlashAttention vector kernel compiled" in utxt,
            "turn1_eval_tokens": p0.get("eval_tokens"),
            "turn1_pp_tok_s": p0.get("pp_tok_s"),
            "turn1_tg_tok_s": p0.get("tg_tok_s"),
            "cancel_task_id": int(cancel_m.group(2)) if cancel_m else None,
            "cancel_latency_ms": cancel_latency_ms,
        }
        (processed_root / "ui_e2e_verification.json").write_text(json.dumps(ui_info, indent=2) + "\n", encoding="utf-8")

    return opt_rows


if __name__ == "__main__":
    runs, prompts, summary = extract_all()
    print(f"Extracted {len(runs)} run rows, {len(prompts)} prompt rows, {len(summary)} summary rows.")
