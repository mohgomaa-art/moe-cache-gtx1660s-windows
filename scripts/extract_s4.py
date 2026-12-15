"""Deterministic extractor for Session 4 (H1..H9 + S3_dio), H7 trace replay, M1e paired H2, and M1f perplexity."""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path
from typing import Any

T95 = {
    1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306,
    9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 15: 2.131, 20: 2.086, 30: 2.042,
}

RX = {
    "pin_req": re.compile(r"pin: pinning ([\d.]+) of ([\d.]+) MiB"),
    "pin": re.compile(r"pin: pinned ([\d.]+) of ([\d.]+) MiB of mmap'd weights"),
    "cache_size": re.compile(
        r"MoE cache size =\s*([\d.]+) MiB for ([\d.]+) MiB of host experts,\s*([\d.]+)% of the misses on the CPU"
    ),
    "hit": re.compile(
        r"llama_moe_cache: ubatch\s*(<=|>)\s*8: hits = (\d+), misses = (\d+)(?: \((\d+) on the CPU\))?, hit rate = ([\d.]+)%, uploaded = ([\d.]+) MiB"
    ),
    "dio": re.compile(r"direct I/O: ([\d.]+) MiB read"),
    "clean_exit": re.compile(r"cleaning up before exit"),
}

S4_RUN_COLUMNS = [
    "config", "stage", "condition", "rep", "status", "graceful_exit",
    "cold_decode_srv", "warm_decode_srv", "cold_wall_s", "warm_wall_s",
    "cold_prefill_srv", "warm_prefill_srv", "parity_decode_srv", "parity_tokens",
    "python_decode_srv", "arabic_decode_srv", "long_ctx_pp_srv", "long_ctx_tg_srv",
    "total_completion_tokens", "total_client_wall_s",
    "hit_rate_small_pct", "uploaded_small_mib", "cache_mib", "cpu_share_pct",
    "pinned_mib", "dio_read_mib", "vram_used_pre", "vram_used_post", "vram_free_post",
    "peak_dmon_fb_mib", "pcie_gen", "pcie_width", "typeperf_dedicated_max_mib",
    "typeperf_shared_max_mib", "peak_power_w", "mean_power_w", "gpu_energy_j",
    "gpu_j_per_token", "gpu_tok_s_per_w", "mean_rxpci_mbs", "peak_rxpci_mbs",
    "mean_txpci_mbs", "peak_txpci_mbs", "bench_pp512", "bench_tg128",
]

S4_SUMMARY_COLUMNS = [
    "config", "stage", "n",
    "warm_tg_mean", "warm_tg_sd", "warm_tg_ci_lo", "warm_tg_ci_hi",
    "warm_pp_mean", "warm_pp_sd", "cold_tg_mean", "cold_tg_sd",
    "cold_pp_mean", "cold_pp_sd", "parity_tg_mean", "parity_tg_sd",
    "python_tg_mean", "arabic_tg_mean", "long_ctx_pp_mean", "long_ctx_tg_mean",
    "hit_rate_mean", "hit_rate_sd", "uploaded_mib_mean", "cache_mib_mean", "cpu_share_pct",
    "bench_pp512_mean", "bench_pp512_sd", "bench_tg128_mean", "bench_tg128_sd",
    "vram_peak_mean", "vram_free_post_mean", "typeperf_ded_mean", "typeperf_shr_mean",
    "power_mean_w", "power_peak_w", "gpu_j_per_tok_mean", "gpu_j_per_tok_sd",
    "gpu_tok_per_w_mean", "rxpci_mean_mbs", "rxpci_peak_mbs", "txpci_mean_mbs", "txpci_peak_mbs",
    "dio_read_mib_mean",
]

PPL_COLUMNS = [
    "config", "model", "corpus_sha256", "corpus_bytes", "chunks", "ctx_size",
    "cache_mib", "wall_s", "ppl", "ppl_se", "peak_vram_mib", "min_free_mib", "returncode",
]


def _t95(df: int) -> float:
    if df < 1:
        return float("nan")
    if df in T95:
        return T95[df]
    return T95[max(k for k in T95 if k <= df)]


def _stats(xs: list[float]) -> dict[str, Any]:
    n = len(xs)
    if n == 0:
        return {"n": 0, "mean": None, "sd": None, "ci_lo": None, "ci_hi": None}
    mean = sum(xs) / n
    if n < 2:
        return {"n": n, "mean": round(mean, 4), "sd": None, "ci_lo": None, "ci_hi": None}
    sd = math.sqrt(sum((x - mean) ** 2 for x in xs) / (n - 1))
    half = _t95(n - 1) * sd / math.sqrt(n)
    return {
        "n": n,
        "mean": round(mean, 4),
        "sd": round(sd, 4),
        "ci_lo": round(mean - half, 4),
        "ci_hi": round(mean + half, 4),
    }


def _paired_diff(xs_a: list[float], xs_b: list[float]) -> dict[str, Any]:
    n = min(len(xs_a), len(xs_b))
    if n < 2:
        return {"n": n, "mean_diff": None, "sd_diff": None, "ci_lo": None, "ci_hi": None, "dz": None, "excludes_zero": False}
    diffs = [xs_a[i] - xs_b[i] for i in range(n)]
    md = sum(diffs) / n
    sd = math.sqrt(sum((d - md) ** 2 for d in diffs) / (n - 1))
    half = _t95(n - 1) * sd / math.sqrt(n)
    dz = None if sd == 0 else md / sd
    return {
        "n": n,
        "mean_diff": round(md, 4),
        "sd_diff": round(sd, 4),
        "ci_lo": round(md - half, 4),
        "ci_hi": round(md + half, 4),
        "dz": None if dz is None else round(dz, 3),
        "excludes_zero": bool((md - half > 0) or (md + half < 0)),
    }


def _cohen_d(a: list[float], b: list[float]) -> float | None:
    if len(a) < 2 or len(b) < 2:
        return None
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    va = sum((x - ma) ** 2 for x in a) / (len(a) - 1)
    vb = sum((x - mb) ** 2 for x in b) / (len(b) - 1)
    sp = math.sqrt(((len(a) - 1) * va + (len(b) - 1) * vb) / (len(a) + len(b) - 2))
    return None if sp == 0 else (ma - mb) / sp


def _ratio_ci(a: list[float], b: list[float]) -> dict[str, Any] | None:
    sa, sb = _stats(a), _stats(b)
    if sa["sd"] is None or sb["sd"] is None or sa["mean"] <= 0 or sb["mean"] <= 0:
        return None
    se = math.sqrt((sa["sd"] / sa["mean"]) ** 2 / sa["n"] + (sb["sd"] / sb["mean"]) ** 2 / sb["n"])
    df = min(sa["n"], sb["n"]) - 1
    log_r = math.log(sa["mean"] / sb["mean"])
    half = _t95(df) * se
    return {"ratio": sa["mean"] / sb["mean"], "lo": math.exp(log_r - half), "hi": math.exp(log_r + half), "df": df}


def _fmt(val: Any) -> str:
    if val is None:
        return ""
    if isinstance(val, bool):
        return "True" if val else "False"
    if isinstance(val, float):
        return f"{val:.4f}".rstrip("0").rstrip(".") or "0"
    return str(val)


def _parse_dmon(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    lines = [ln for ln in path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if ln.strip()]
    header, offset = None, 0
    for ln in lines:
        low = ln.lower()
        if "pwr" in low and ("sm" in low or "gtemp" in low):
            raw_cols = [c.strip() for c in ln.lstrip("# ").split()]
            if len(raw_cols) >= 3 and raw_cols[0].lower() == "date" and raw_cols[1].lower() == "time":
                header = raw_cols[2:]
                offset = 2
            else:
                header = raw_cols
                offset = 0
            break
    if not header:
        return {}
    idx = {name: i for i, name in enumerate(header)}
    cols: dict[str, list[float]] = {k: [] for k in ("pwr", "fb", "rxpci", "txpci")}
    for ln in lines:
        if ln.startswith("#"):
            continue
        parts = ln.split()
        if len(parts) < offset + len(header):
            continue
        vals = parts[offset:]
        for k in cols:
            if k in idx and vals[idx[k]] not in ("-", "N/A"):
                try:
                    cols[k].append(float(vals[idx[k]]))
                except ValueError:
                    pass
    out: dict[str, Any] = {}
    if cols["pwr"]:
        out["peak_power_w"] = round(max(cols["pwr"]), 2)
        out["mean_power_w"] = round(sum(cols["pwr"]) / len(cols["pwr"]), 2)
    if cols["fb"]:
        out["peak_dmon_fb_mib"] = round(max(cols["fb"]), 1)
    if cols["rxpci"]:
        out["mean_rxpci_mbs"] = round(sum(cols["rxpci"]) / len(cols["rxpci"]), 2)
        out["peak_rxpci_mbs"] = round(max(cols["rxpci"]), 2)
    if cols["txpci"]:
        out["mean_txpci_mbs"] = round(sum(cols["txpci"]) / len(cols["txpci"]), 2)
        out["peak_txpci_mbs"] = round(max(cols["txpci"]), 2)
    return out


def _parse_typeperf_proc(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    lines = [ln for ln in path.read_text(encoding="utf-8-sig", errors="replace").splitlines() if ln.strip()]
    if len(lines) < 2:
        return {}
    rows = list(csv.reader(lines))
    header = rows[0]
    ded_idx = [i for i, h in enumerate(header) if "Dedicated Usage" in h]
    shr_idx = [i for i, h in enumerate(header) if "Shared Usage" in h]
    ded_vals, shr_vals = [], []
    for r in rows[1:]:
        if len(r) < len(header):
            continue
        for idx, dst in ((ded_idx, ded_vals), (shr_idx, shr_vals)):
            if idx:
                total, seen = 0.0, False
                for i in idx:
                    try:
                        total += float(r[i]) / (1024.0 * 1024.0)
                        seen = True
                    except ValueError:
                        pass
                if seen:
                    dst.append(total)
    out: dict[str, Any] = {}
    if ded_vals:
        out["typeperf_dedicated_max_mib"] = round(max(ded_vals), 2)
    if shr_vals:
        out["typeperf_shared_max_mib"] = round(max(shr_vals), 2)
    return out


def _parse_bench(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    out: dict[str, Any] = {}
    for ln in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        ln = ln.strip()
        if not ln.startswith("{"):
            continue
        try:
            rec = json.loads(ln)
        except ValueError:
            continue
        avg = rec.get("avg_ts")
        if avg is None:
            continue
        if (rec.get("n_prompt") or 0) >= 100 and (rec.get("n_gen") or 0) == 0:
            out["bench_pp512"] = round(float(avg), 3)
        elif (rec.get("n_gen") or 0) >= 50:
            out["bench_tg128"] = round(float(avg), 3)
    return out


def _compare(rows: list[dict[str, Any]], name: str, arm_a: str, arm_b: str, field: str, null_ratio: float | None, higher_is_better: bool = True) -> dict[str, Any]:
    a = [float(r[field]) for r in rows if r["condition"] == arm_a and r["status"] == "ok" and r.get(field) is not None]
    b = [float(r[field]) for r in rows if r["condition"] == arm_b and r["status"] == "ok" and r.get(field) is not None]
    sa, sb = _stats(a), _stats(b)
    rc = _ratio_ci(a, b)
    d = _cohen_d(a, b)
    out: dict[str, Any] = {
        "name": name, "field": field, "arm_a": arm_a, "arm_b": arm_b,
        "n_a": len(a), "n_b": len(b),
        "mean_a": sa["mean"], "sd_a": sa["sd"], "ci95_a": [sa["ci_lo"], sa["ci_hi"]],
        "mean_b": sb["mean"], "sd_b": sb["sd"], "ci95_b": [sb["ci_lo"], sb["ci_hi"]],
        "cohen_d": None if d is None else round(d, 3),
        "ratio": None if not rc else round(rc["ratio"], 3),
        "ratio_ci95": None if not rc else [round(rc["lo"], 3), round(rc["hi"], 3)],
        "verdict": "INSUFFICIENT",
    }
    if len(a) >= 3 and len(b) >= 3 and rc:
        if null_ratio is None:
            out["verdict"] = "REPORTED"
        elif higher_is_better:
            out["verdict"] = "SUPPORTED" if rc["lo"] > null_ratio else ("UNPROVEN" if rc["lo"] <= null_ratio <= rc["hi"] else "CONTRADICTED")
        else:
            out["verdict"] = "SUPPORTED" if rc["hi"] < null_ratio else ("UNPROVEN" if rc["lo"] <= null_ratio <= rc["hi"] else "CONTRADICTED")
    return out


def extract_s2_paired_h2(run_rows: list[dict[str, Any]], processed_root: Path) -> None:
    """Compute exact paired t-intervals for Session 2 M1e (n=3)."""
    res: dict[str, Any] = {}
    for arm_name, cold_cfg, warm_cfg in (
        ("cache_3584", "m1e_cold_cache_3584_8k", "m1e_warm_cache_3584_8k"),
        ("cpu_moe", "m1e_cold_cpu_moe_8k", "m1e_warm_cpu_moe_8k"),
    ):
        c_rows = sorted([r for r in run_rows if r["config"] == cold_cfg], key=lambda x: x["run"])
        w_rows = sorted([r for r in run_rows if r["config"] == warm_cfg], key=lambda x: x["run"])
        cw = [float(r["wall_s"]) for r in c_rows]
        ww = [float(r["wall_s"]) for r in w_rows]
        cp = [float(r["pp_tok_s"]) for r in c_rows]
        wp = [float(r["pp_tok_s"]) for r in w_rows]
        res[arm_name] = {
            "cold_wall": _stats(cw),
            "warm_wall": _stats(ww),
            "wall_ratio_ci95": _ratio_ci(cw, ww),
            "paired_wall_diff": _paired_diff(cw, ww),
            "cold_prefill": _stats(cp),
            "warm_prefill": _stats(wp),
            "prefill_ratio_ci95": _ratio_ci(wp, cp),
            "paired_prefill_diff": _paired_diff(wp, cp),
        }
    (processed_root / "s2_paired_h2.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")


def extract_session4_and_perplexity(raw_root: Path, processed_root: Path, s12_runs: list[dict[str, Any]]) -> None:
    extract_s2_paired_h2(s12_runs, processed_root)

    # 1. Perplexity baseline(s)
    ppl_rows: list[dict[str, Any]] = []
    for cfg_dir in sorted(p for p in raw_root.iterdir() if p.is_dir() and p.name.startswith("perplexity_")):
        mpath = cfg_dir / "run-1" / "metrics.json"
        if not mpath.is_file():
            continue
        m = json.loads(mpath.read_text(encoding="utf-8-sig"))
        gpu = m.get("gpu_samples", {})
        ppl_rows.append({
            "config": m["config"],
            "model": m["model"],
            "corpus_sha256": m["corpus_sha256"],
            "corpus_bytes": m["corpus_bytes"],
            "chunks": m["chunks"],
            "ctx_size": m["ctx_size"],
            "cache_mib": m["cache_mib"],
            "wall_s": m["wall_s"],
            "ppl": m["ppl"],
            "ppl_se": m["ppl_se"],
            "peak_vram_mib": gpu.get("peak_used_mib"),
            "min_free_mib": gpu.get("min_free_mib"),
            "returncode": m["returncode"],
        })
    if ppl_rows:
        with open(processed_root / "perplexity.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=PPL_COLUMNS)
            w.writeheader()
            for r in ppl_rows:
                w.writerow({k: _fmt(r[k]) for k in PPL_COLUMNS})

    # 2. Session 4 runs
    s4_runs: list[dict[str, Any]] = []
    for cfg_dir in sorted(p for p in raw_root.iterdir() if p.is_dir() and p.name.startswith("s4_")):
        for run_dir in sorted(p for p in cfg_dir.iterdir() if p.is_dir() and p.name.startswith("run-")):
            rj_path = run_dir / "run.json"
            if not rj_path.is_file():
                continue
            run = json.loads(rj_path.read_text(encoding="utf-8-sig"))
            row: dict[str, Any] = {k: None for k in S4_RUN_COLUMNS}
            row.update({
                "config": cfg_dir.name,
                "stage": run.get("stage"),
                "condition": run.get("condition"),
                "rep": run.get("rep"),
                "status": run.get("status"),
            })
            log_path = run_dir / "server_stderr.log"
            if log_path.is_file():
                txt = log_path.read_text(encoding="utf-8-sig", errors="replace")
                row["graceful_exit"] = bool(RX["clean_exit"].search(txt))
                m = RX["pin"].search(txt)
                if m:
                    row["pinned_mib"] = float(m.group(1))
                m = RX["cache_size"].search(txt)
                if m:
                    row["cache_mib"] = float(m.group(1))
                    row["cpu_share_pct"] = float(m.group(3))
                for m in RX["hit"].finditer(txt):
                    if m.group(1) == "<=":
                        row["hit_rate_small_pct"] = float(m.group(5))
                        row["uploaded_small_mib"] = float(m.group(6))
                m = RX["dio"].search(txt)
                if m:
                    row["dio_read_mib"] = float(m.group(1))

            client_path = run_dir / "client.json"
            if client_path.is_file():
                cl = json.loads(client_path.read_text(encoding="utf-8-sig"))
                ph = cl.get("phases", {})
                cold, warm = ph.get("cold") or {}, ph.get("warm") or {}
                par, pyc = ph.get("parity_128") or {}, ph.get("python_code") or {}
                arm, lctx = ph.get("arabic_med") or {}, ph.get("long_context") or {}
                row["cold_decode_srv"] = cold.get("decode_tok_s_server")
                row["warm_decode_srv"] = warm.get("decode_tok_s_server")
                row["cold_wall_s"] = cold.get("wall_s")
                row["warm_wall_s"] = warm.get("wall_s")
                row["cold_prefill_srv"] = cold.get("prefill_tok_s_server")
                row["warm_prefill_srv"] = warm.get("prefill_tok_s_server")
                row["parity_decode_srv"] = par.get("decode_tok_s_server")
                row["parity_tokens"] = par.get("completion_tokens")
                row["python_decode_srv"] = pyc.get("decode_tok_s_server")
                row["arabic_decode_srv"] = arm.get("decode_tok_s_server")
                row["long_ctx_pp_srv"] = lctx.get("prefill_tok_s_server")
                row["long_ctx_tg_srv"] = lctx.get("decode_tok_s_server")
                tok_sum = sum(int(p.get("completion_tokens") or 0) for p in ph.values() if isinstance(p, dict))
                wall_sum = sum(float(p.get("wall_s") or 0.0) for p in ph.values() if isinstance(p, dict))
                row["total_completion_tokens"] = tok_sum or None
                row["total_client_wall_s"] = round(wall_sum, 3) if wall_sum > 0 else None

            gp_pre = run_dir / "pre_run_gpu.json"
            if gp_pre.is_file():
                g = json.loads(gp_pre.read_text(encoding="utf-8-sig"))
                if g.get("gpus"):
                    g0 = g["gpus"][0]
                    row["vram_used_pre"] = float(g0.get("memory.used"))
                    row["pcie_gen"] = int(g0.get("pcie.link.gen.current"))
                    row["pcie_width"] = int(g0.get("pcie.link.width.current"))
            gp_post = run_dir / "post_run_gpu.json"
            if gp_post.is_file():
                g = json.loads(gp_post.read_text(encoding="utf-8-sig"))
                if g.get("gpus"):
                    g0 = g["gpus"][0]
                    row["vram_used_post"] = float(g0.get("memory.used"))
                    row["vram_free_post"] = float(g0.get("memory.free"))

            row.update(_parse_dmon(run_dir / "dmon.csv"))
            row.update(_parse_typeperf_proc(run_dir / "typeperf_proc.csv"))
            row.update(_parse_bench(run_dir / "bench_stdout.jsonl"))

            if row["mean_power_w"] and row["total_client_wall_s"] and row["total_completion_tokens"]:
                ej = row["mean_power_w"] * row["total_client_wall_s"]
                row["gpu_energy_j"] = round(ej, 2)
                row["gpu_j_per_token"] = round(ej / row["total_completion_tokens"], 3)
            if row["mean_power_w"] and row["warm_decode_srv"]:
                row["gpu_tok_s_per_w"] = round(row["warm_decode_srv"] / row["mean_power_w"], 4)

            s4_runs.append(row)

    if not s4_runs:
        return

    with open(processed_root / "s4_runs.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=S4_RUN_COLUMNS)
        w.writeheader()
        for r in s4_runs:
            w.writerow({k: _fmt(r[k]) for k in S4_RUN_COLUMNS})

    # Group summary stats
    by_cfg: dict[str, list[dict[str, Any]]] = {}
    for r in s4_runs:
        by_cfg.setdefault(r["config"], []).append(r)

    s4_sum: list[dict[str, Any]] = []
    for cfg in sorted(by_cfg):
        grp = [r for r in by_cfg[cfg] if r["status"] == "ok"]
        def col(field: str) -> list[float]:
            return [float(r[field]) for r in grp if r.get(field) is not None]

        wt = _stats(col("warm_decode_srv"))
        wp = _stats(col("warm_prefill_srv"))
        ct = _stats(col("cold_decode_srv"))
        cp = _stats(col("cold_prefill_srv"))
        pt = _stats(col("parity_decode_srv"))
        hr = _stats(col("hit_rate_small_pct"))
        bp = _stats(col("bench_pp512"))
        bt = _stats(col("bench_tg128"))
        jtok = _stats(col("gpu_j_per_token"))

        s4_sum.append({
            "config": cfg,
            "stage": grp[0]["stage"] if grp else by_cfg[cfg][0]["stage"],
            "n": len(grp),
            "warm_tg_mean": wt["mean"], "warm_tg_sd": wt["sd"],
            "warm_tg_ci_lo": wt["ci_lo"], "warm_tg_ci_hi": wt["ci_hi"],
            "warm_pp_mean": wp["mean"], "warm_pp_sd": wp["sd"],
            "cold_tg_mean": ct["mean"], "cold_tg_sd": ct["sd"],
            "cold_pp_mean": cp["mean"], "cold_pp_sd": cp["sd"],
            "parity_tg_mean": pt["mean"], "parity_tg_sd": pt["sd"],
            "python_tg_mean": _stats(col("python_decode_srv"))["mean"],
            "arabic_tg_mean": _stats(col("arabic_decode_srv"))["mean"],
            "long_ctx_pp_mean": _stats(col("long_ctx_pp_srv"))["mean"],
            "long_ctx_tg_mean": _stats(col("long_ctx_tg_srv"))["mean"],
            "hit_rate_mean": hr["mean"], "hit_rate_sd": hr["sd"],
            "uploaded_mib_mean": _stats(col("uploaded_small_mib"))["mean"],
            "cache_mib_mean": _stats(col("cache_mib"))["mean"],
            "cpu_share_pct": _stats(col("cpu_share_pct"))["mean"],
            "bench_pp512_mean": bp["mean"], "bench_pp512_sd": bp["sd"],
            "bench_tg128_mean": bt["mean"], "bench_tg128_sd": bt["sd"],
            "vram_peak_mean": _stats(col("peak_dmon_fb_mib"))["mean"],
            "vram_free_post_mean": _stats(col("vram_free_post"))["mean"],
            "typeperf_ded_mean": _stats(col("typeperf_dedicated_max_mib"))["mean"],
            "typeperf_shr_mean": _stats(col("typeperf_shared_max_mib"))["mean"],
            "power_mean_w": _stats(col("mean_power_w"))["mean"],
            "power_peak_w": _stats(col("peak_power_w"))["mean"],
            "gpu_j_per_tok_mean": jtok["mean"], "gpu_j_per_tok_sd": jtok["sd"],
            "gpu_tok_per_w_mean": _stats(col("gpu_tok_s_per_w"))["mean"],
            "rxpci_mean_mbs": _stats(col("mean_rxpci_mbs"))["mean"],
            "rxpci_peak_mbs": _stats(col("peak_rxpci_mbs"))["mean"],
            "txpci_mean_mbs": _stats(col("mean_txpci_mbs"))["mean"],
            "txpci_peak_mbs": _stats(col("peak_txpci_mbs"))["mean"],
            "dio_read_mib_mean": _stats(col("dio_read_mib"))["mean"],
        })

    with open(processed_root / "s4_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=S4_SUMMARY_COLUMNS)
        w.writeheader()
        for r in s4_sum:
            w.writerow({k: _fmt(r[k]) for k in S4_SUMMARY_COLUMNS})

    # Recompute exact comparisons + H2 paired + H3 shape
    comps = [
        _compare(s4_runs, "H1 warm en_math decode (srv, cache 3584 vs cpu-moe)", "h1_cache_3584_s95", "h1_cpu_moe", "warm_decode_srv", 2.0),
        _compare(s4_runs, "H1 matched-length parity_128 decode (srv)", "h1_cache_3584_s95", "h1_cpu_moe", "parity_decode_srv", 2.0),
        _compare(s4_runs, "H1 python_code decode (srv)", "h1_cache_3584_s95", "h1_cpu_moe", "python_decode_srv", 1.5),
        _compare(s4_runs, "H1 arabic_med decode (srv)", "h1_cache_3584_s95", "h1_cpu_moe", "arabic_decode_srv", 1.5),
        _compare(s4_runs, "H5 GPU power draw (cache vs cpu-moe)", "h1_cache_3584_s95", "h1_cpu_moe", "mean_power_w", None),
        _compare(s4_runs, "H5 GPU J/token lower is better (cache vs cpu-moe)", "h1_cache_3584_s95", "h1_cpu_moe", "gpu_j_per_token", 1.0, higher_is_better=False),
        _compare(s4_runs, "H6 isolated 32K vs 4K decode (q4_0, cache=2048)", "h6_ctx_32768", "h6_ctx_4096", "warm_decode_srv", 1.0, higher_is_better=False),
        _compare(s4_runs, "H6 isolated 64K vs 4K long-ctx decode (q4_0, cache=2048)", "h6_ctx_65536", "h6_ctx_4096", "long_ctx_tg_srv", 1.0, higher_is_better=False),
        _compare(s4_runs, "H8 -ncmoe 26 vs 28 llama-bench pp512", "h8_ncmoe_26", "h8_ncmoe_28", "bench_pp512", 1.0),
        _compare(s4_runs, "H9 share 0.95 vs 0.00 decode", "h9_share_095", "h9_share_000", "warm_decode_srv", None),
        _compare(s4_runs, "H9 share 0.99 vs 0.95 decode", "h9_share_099", "h9_share_095", "warm_decode_srv", None),
        _compare(s4_runs, "H9 PCIe rxpci MB/s share 0.00 vs 0.95", "h9_share_000", "h9_share_095", "mean_rxpci_mbs", None),
        _compare(s4_runs, "S3 32K q4_0 cold decode DIRECT_IO=0 vs 1", "s3_32k_q4_dio0", "s3_32k_q4_dio1", "cold_decode_srv", 1.0),
    ]

    h2 = {}
    for cond in ("h1_cache_3584_s95", "h1_cpu_moe"):
        ok_runs = [r for r in s4_runs if r["condition"] == cond and r["status"] == "ok"]
        cw = [float(r["cold_wall_s"]) for r in ok_runs if r["cold_wall_s"] and r["warm_wall_s"]]
        ww = [float(r["warm_wall_s"]) for r in ok_runs if r["cold_wall_s"] and r["warm_wall_s"]]
        cp = [float(r["cold_prefill_srv"]) for r in ok_runs if r["cold_prefill_srv"] and r["warm_prefill_srv"]]
        wp = [float(r["warm_prefill_srv"]) for r in ok_runs if r["cold_prefill_srv"] and r["warm_prefill_srv"]]
        h2[cond] = {
            "cold_wall": _stats(cw), "warm_wall": _stats(ww),
            "paired_wall_diff": _paired_diff(cw, ww), "wall_ratio_ci95": _ratio_ci(cw, ww),
            "cold_prefill": _stats(cp), "warm_prefill": _stats(wp),
            "paired_prefill_diff": _paired_diff(wp, cp), "prefill_ratio_ci95": _ratio_ci(wp, cp),
        }

    h3_pts = sorted((float(r["cache_mib_mean"]), float(r["warm_tg_mean"])) for r in s4_sum if r["stage"] == "h3")
    xs = [p[0] for p in h3_pts]
    ys = [p[1] for p in h3_pts]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    syy = sum((y - my) ** 2 for y in ys)
    slope = sxy / sxx
    r2_all = 1 - sum((y - (my + slope * (x - mx))) ** 2 for x, y in zip(xs, ys)) / syy
    h3_fit_pts = [p for p in h3_pts if p[0] <= 4200]
    fxs, fys = [p[0] for p in h3_fit_pts], [p[1] for p in h3_fit_pts]
    fmx, fmy = sum(fxs) / len(fxs), sum(fys) / len(fys)
    fsxx = sum((x - fmx) ** 2 for x in fxs)
    fsxy = sum((x - fmx) * (y - fmy) for x, y in zip(fxs, fys))
    fsyy = sum((y - fmy) ** 2 for y in fys)
    fslope = fsxy / fsxx
    r2_pre_cliff = 1 - sum((y - (fmy + fslope * (x - fmx))) ** 2 for x, y in zip(fxs, fys)) / fsyy
    d2_pre_cliff = [round(fys[i + 1] - 2 * fys[i] + fys[i - 1], 4) for i in range(1, len(fys) - 1)]

    comp_obj = {
        "comparisons": comps,
        "h2_paired": h2,
        "h3_curve": {
            "all_points": h3_pts,
            "r2_linear_all": round(r2_all, 4),
            "pre_cliff_r2_linear": round(r2_pre_cliff, 4),
            "pre_cliff_second_differences": d2_pre_cliff,
        },
    }
    (processed_root / "s4_comparisons.json").write_text(json.dumps(comp_obj, indent=2) + "\n", encoding="utf-8")

    # 3. Direct deterministic H7 ClassLRU replay from committed route.trace binary
    trace_file = raw_root / "s4_h7_trace" / "run-1" / "route.trace"
    if trace_file.is_file():
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import trace_replay as tr  # noqa: E402

        trace = tr.read_trace(str(trace_file))
        _, _, groups, _ = trace
        n_expert_total = sum(g.n_expert * len(g.layers) for g in groups)
        sizes = [512, 1024, 1536, 2048, 2560, 3072, 3584, 4096, 4608, 5120]
        live_hit_map = {
            round(float(r["cache_mib_mean"])): r["hit_rate_mean"]
            for r in s4_sum
            if r["stage"] == "h3" and r.get("cache_mib_mean") is not None
        }
        replay_rows = []
        for sz in sizes:
            hit0, up0, cpu0, slots = tr.replay(trace, sz, 0.95, 0)
            hit256, _, _, _ = tr.replay(trace, sz, 0.95, 256)
            # Match closest initialized cache size from H3 (e.g. 511.63 ~ 512)
            live_match = None
            for k, v in live_hit_map.items():
                if abs(k - sz) <= 4:
                    live_match = v
                    break
            replay_rows.append({
                "cache_mib": sz,
                "slots": slots,
                "capacity_fraction": round(slots / max(n_expert_total, 1), 4),
                "share": 0.95,
                "replay_skip0_hit_pct": round(hit0, 2),
                "replay_skip256_hit_pct": round(hit256, 2),
                "live_h3_hit_pct": live_match,
                "upload_gib_per_token": round(up0, 5),
                "cpu_gib_per_token": round(cpu0, 5),
            })
        rep_cols = list(replay_rows[0].keys())
        with open(processed_root / "h7_trace_replay.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=rep_cols)
            w.writeheader()
            for rr in replay_rows:
                w.writerow({k: _fmt(rr[k]) for k in rep_cols})
