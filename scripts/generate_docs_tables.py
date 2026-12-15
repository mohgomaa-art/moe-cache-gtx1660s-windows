"""Generate Markdown tables and metric blocks directly from benchmarks/processed/."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PROC = REPO_ROOT / "benchmarks" / "processed"


def load_summary() -> dict[str, dict[str, str]]:
    with open(PROC / "summary.csv", encoding="utf-8") as f:
        return {r["config"]: r for r in csv.DictReader(f)}


def load_runs() -> list[dict[str, str]]:
    with open(PROC / "runs.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_prompts() -> list[dict[str, str]]:
    with open(PROC / "prompts.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_facts() -> dict[str, Any]:
    return json.loads((PROC / "system_facts.json").read_text(encoding="utf-8"))


def load_hr_kfs() -> dict[str, Any]:
    return json.loads((PROC / "hr_kfs_audit.json").read_text(encoding="utf-8"))


def load_opt_ab() -> list[dict[str, str]]:
    with open(PROC / "optimization_ab.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_ui_e2e() -> dict[str, Any]:
    return json.loads((PROC / "ui_e2e_verification.json").read_text(encoding="utf-8"))


def _opt_row(rows: list[dict[str, str]], cfg: str) -> dict[str, str]:
    for r in rows:
        if r["config"] == cfg:
            return r
    raise KeyError(f"Missing opt config: {cfg}")


def load_quality_obs() -> dict[str, Any]:
    return json.loads((PROC / "quality_observations.json").read_text(encoding="utf-8"))


def fmt_num(val: str | None, dec: int = 2) -> str:
    if not val:
        return "NA"
    return f"{float(val):.{dec}f}"


def fmt_mean_sd(mean_s: str | None, sd_s: str | None, n_s: str, dec: int = 2) -> str:
    if not mean_s:
        return "NA"
    n_int = int(n_s)
    m = f"{float(mean_s):.{dec}f}"
    if n_int <= 1 or not sd_s:
        return m
    return f"{m} +/- {float(sd_s):.{dec}f}"


def mean_sd_floats(vals: list[float]) -> tuple[float, float]:
    mean = sum(vals) / len(vals)
    if len(vals) < 2:
        return mean, 0.0
    var = sum((x - mean) ** 2 for x in vals) / (len(vals) - 1)
    return mean, var ** 0.5


def build_blocks() -> dict[str, str]:
    s = load_summary()
    runs = load_runs()
    prompts = load_prompts()
    facts = load_facts()
    hr = load_hr_kfs()
    qobs = load_quality_obs()

    c3584_w = s["m1e_warm_cache_3584_8k"]
    cpu_w = s["m1e_warm_cpu_moe_8k"]
    c3584_c = s["m1e_cold_cache_3584_8k"]
    cpu_c = s["m1e_cold_cpu_moe_8k"]
    s1_3584 = s["prior_server_cache_3584_8k"]
    s1_nc32 = s["prior_server_ncmoe_32_8k"]
    s1_1536 = s["prior_server_cache_1536_8k"]
    s1_16k = s["prior_server_cache_3072_16k"]
    s1_cpu = s["prior_server_cpu_moe_8k"]
    cliff28 = s["cliff_ncmoe_28"]
    cliff26 = s["cliff_ncmoe_26"]
    s1_cliff26 = s["prior_bench_ncmoe_26"]
    s1_cliff28 = s["prior_bench_ncmoe_28"]
    b48 = s["bench_ncmoe_48"]
    b40 = s["bench_ncmoe_40"]

    c3584_w_wall_sd = mean_sd_floats([float(r["wall_s"]) for r in runs if r["config"] == "m1e_warm_cache_3584_8k"])[1]
    c3584_c_wall_sd = mean_sd_floats([float(r["wall_s"]) for r in runs if r["config"] == "m1e_cold_cache_3584_8k"])[1]
    cpu_w_wall_sd = mean_sd_floats([float(r["wall_s"]) for r in runs if r["config"] == "m1e_warm_cpu_moe_8k"])[1]
    cpu_c_wall_sd = mean_sd_floats([float(r["wall_s"]) for r in runs if r["config"] == "m1e_cold_cpu_moe_8k"])[1]

    ratio_warm_p1 = float(c3584_w["tg_mean"]) / float(cpu_w["tg_mean"])
    pp_drop_s1_pct = 100.0 * (float(s1_cliff26["pp_mean"]) - float(s1_cliff28["pp_mean"])) / float(s1_cliff28["pp_mean"])

    # 1) README 3-sentence summary
    readme_summary = (
        f"On one Windows 11 workstation ({facts['cpu']}, {facts['ram_config']}, {facts['gpu']} {facts['vram_total_mib']} MiB, `llama.cpp` `{facts['llama_cpp_build']}`), "
        f"enabling dynamic GPU MoE caching (`--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95`) reached `MEASURED (n={c3584_w['n']})` "
        f"{fmt_mean_sd(c3584_w['tg_mean'], c3584_w['tg_sd'], c3584_w['n'])} tok/s warm decode on prompt 1 (`en_math`, `cache_n <= 1`) versus "
        f"{fmt_mean_sd(cpu_w['tg_mean'], cpu_w['tg_sd'], cpu_w['n'])} tok/s without cache (`DERIVED`: {ratio_warm_p1:.2f}x on that workload). "
        f"Across Session 1 5-prompt `llama-server` runs, token-weighted decode rose from {fmt_num(s1_cpu['tg_mean'])} tok/s (`n={s1_cpu['n']}`, cold prompt 1) and {fmt_num(s1_nc32['tg_mean'])} tok/s (`-ncmoe 32`, `n={s1_nc32['n']}`) to {fmt_mean_sd(s1_3584['tg_mean'], s1_3584['tg_sd'], s1_3584['n'])} tok/s (`n={s1_3584['n']}`). "
        f"Session 2 controlled `typeperf` checks at `-ncmoe 26` (`n={cliff26['n']}`) measured {fmt_mean_sd(cliff26['pp_mean'], cliff26['pp_sd'], cliff26['n'])} tok/s prefill with `{fmt_num(cliff26['shared_gpu_mean'], 1)} MiB` peak Shared GPU usage, leaving the earlier Session 1 `-ncmoe 26` prefill drop (`{fmt_num(s1_cliff26['pp_mean'])} tok/s`, `{pp_drop_s1_pct:.1f}%` vs `28`) with **cause unconfirmed**."
    )

    # 2) Hardware block
    hardware_block = "\n".join([
        f"- **CPU:** {facts['cpu']} ({facts['cpu_cores']} cores / {facts['cpu_threads']} threads; `{', '.join(facts['cpu_isa'])}`)",
        f"- **Motherboard & System RAM:** {facts['motherboard']}, {facts['ram_config']} (`{facts['ram_module']}`, `{facts['ram_gb_usable']} GiB` OS-usable / `{facts['ram_gb_nominal']} GB` nominal)",
        f"- **GPU:** {facts['gpu']} (`{facts['gpu_arch']}`, `{facts['vram_total_mib']} MiB` dedicated VRAM / `{facts['vram_cuda_mib']} MiB` CUDA, `{facts['pcie_link']}`)",
        f"- **Storage:** `{facts['ssd_drive']}` (working directory `D:\\llm\\`)",
        f"- **Software:** `{facts['os']}`, NVIDIA driver `{facts['nvidia_driver']}`, `llama.cpp` `{facts['llama_cpp_build']}` (`{facts['llama_cpp_commit']}`, `{facts['cuda_runtime']}`)",
        f"- **Weight File (link + digest only):** `{facts['model_name']}` (`{facts['model_bytes']:,}` bytes, SHA-256 `{facts['model_sha256']}`)",
    ])

    # 3) Key findings block
    key_findings = "\n".join([
        f"- **Dynamic MoE cache vs CPU-only (prompt 1 warm, `n={c3584_w['n']}` restarts):** `MEASURED ({c3584_w['n']})` decode speed rose from `{fmt_mean_sd(cpu_w['tg_mean'], cpu_w['tg_sd'], cpu_w['n'])}` tok/s (`--cpu-moe`, `8K`) to `{fmt_mean_sd(c3584_w['tg_mean'], c3584_w['tg_sd'], c3584_w['n'])}` tok/s (`--moe-cache-mib 3584 --moe-cache-cpu-share 0.95`, peak VRAM `{fmt_num(c3584_w['vram_used_mean'], 0)} MiB`, `{fmt_num(c3584_w['vram_free_mean'], 0)} MiB` free); `DERIVED` speedup `{ratio_warm_p1:.2f}x` on this single prompt.",
        f"- **Cold vs warm server session (`M1e`, `n={c3584_c['n']}` restarts):** `MEASURED ({c3584_c['n']})` at `cache 3584` `8K`, prompt 1 wall time dropped from `{float(c3584_c['wall_mean']):.2f} +/- {c3584_c_wall_sd:.2f}s` (`pp {fmt_mean_sd(c3584_c['pp_mean'], c3584_c['pp_sd'], c3584_c['n'])}` tok/s) when cold to `{float(c3584_w['wall_mean']):.2f} +/- {c3584_w_wall_sd:.2f}s` (`pp {fmt_mean_sd(c3584_w['pp_mean'], c3584_w['pp_sd'], c3584_w['n'])}` tok/s) after one distinct warm-up turn (`cache_n <= 1`). At `--cpu-moe` (`cache=0`), cold wall time was `{float(cpu_c['wall_mean']):.2f} +/- {cpu_c_wall_sd:.2f}s` vs `{float(cpu_w['wall_mean']):.2f} +/- {cpu_w_wall_sd:.2f}s` warm.",
        f"- **Cliff attribution at `-ncmoe 26` (`M1d`, `n={cliff26['n']}` with 1 Hz `typeperf`):** Session 1 exploratory `llama-bench` (`r=3`) dropped in prefill from `{fmt_mean_sd(s1_cliff28['pp_mean'], s1_cliff28['pp_sd'], '3')}` tok/s (`-ncmoe 28`) to `{fmt_mean_sd(s1_cliff26['pp_mean'], s1_cliff26['pp_sd'], '3')}` tok/s (`-ncmoe 26`, `DERIVED` `{pp_drop_s1_pct:.1f}%`). Session 2 controlled `M1d` (`n={cliff26['n']}`) did not reproduce the drop (`pp512 {fmt_mean_sd(cliff26['pp_mean'], cliff26['pp_sd'], cliff26['n'])}` tok/s; `tg128 {fmt_mean_sd(cliff26['tg_mean'], cliff26['tg_sd'], cliff26['n'])}` tok/s; peak VRAM `{fmt_num(cliff26['vram_used_mean'], 0)} MiB`; `typeperf` Shared GPU `{fmt_num(cliff26['shared_gpu_mean'], 1)} MiB` vs `{fmt_num(cliff28['shared_gpu_mean'], 1)} MiB` at `N=28`). **Classification:** `cause unconfirmed` (`WDDM demotion` NOT observed by `typeperf`).",
        f"- **Linear VRAM scaling in `-ncmoe 48..40` (`M1c` partial, `r={b48['reported_repeats']}`):** `MEASURED (r=5)` peak `nvidia-smi` VRAM grew monotonically from `{fmt_num(b48['vram_used_mean'], 0)} MiB` (`N=48`, `{fmt_num(b48['vram_free_mean'], 0)} MiB` free) to `{fmt_num(b40['vram_used_mean'], 0)} MiB` (`N=40`, `{fmt_num(b40['vram_free_mean'], 0)} MiB` free), while decode increased from `{fmt_mean_sd(b48['tg_mean'], b48['tg_sd'], b48['n'])}` to `{fmt_mean_sd(b40['tg_mean'], b40['tg_sd'], b40['n'])}` tok/s.",
        f"- **Windows `mmap` auto-pinning ceiling observed in `server_stderr.log`:** `MEASURED` / log-observed (`prior_server_cache_3584_8k/run-2`): `pin: pinned {facts['pinned_mib']:.2f} of {facts['mmap_total_mib']:.2f} MiB of mmap'd weights`, consistent with `SOURCE-DOC` (`docs/moe-cache.md`) Windows pinning limits (`RAM/2 - 4 GiB`).",
        f"- **Session 1 5-prompt `llama-server` series (low-`n` exploratory):** `MEASURED (n=1)` at `-ncmoe 32` (`8K`) was `{fmt_num(s1_nc32['tg_mean'])}` tok/s decode; `cache 1536` (`n={s1_1536['n']}`) `{fmt_num(s1_1536['tg_mean'])}` tok/s; `cache 3584` (`n={s1_3584['n']}`) `{fmt_mean_sd(s1_3584['tg_mean'], s1_3584['tg_sd'], s1_3584['n'])}` tok/s; `16K` with `cache 3072` (`n={s1_16k['n']}`) `{fmt_num(s1_16k['tg_mean'])}` tok/s (`UNVERIFIED` context isolation because `8K+3072` control and `M1a` `n=5` sweeps were halted per user instruction).",
    ])

    # 4) Main summary table (generated from summary.csv, ordered cleanly)
    order = sorted(s.keys(), key=lambda k: (s[k]["session"], s[k]["source"], s[k]["config"]))
    tbl_lines = [
        "| Config | Source | Session | Ctx | Cache (MiB) | Mode | n (reps) | Prefill pp (tok/s) | Decode tg (tok/s) | Peak VRAM (MiB) | Shared GPU (MiB) | Wall (s) |",
        "| :--- | :--- | :--- | ---: | ---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for cfg in order:
        r = s[cfg]
        sess_short = "S2" if r["session"] == "session_2_controlled" else "S1"
        n_disp = f"{r['n']} (r={r['reported_repeats']})" if r["n"] != r["reported_repeats"] else f"{r['n']}"
        pp_txt = fmt_mean_sd(r["pp_mean"], r["pp_sd"], r["reported_repeats"])
        tg_txt = fmt_mean_sd(r["tg_mean"], r["tg_sd"], r["reported_repeats"])
        tbl_lines.append(
            f"| `{cfg}` | `{r['source']}` | `{sess_short}` | {r['context']} | {r['cache_mib']} | `{r['cold_or_warm']}` | {n_disp} | {pp_txt} | {tg_txt} | {fmt_num(r['vram_used_mean'], 0)} | {fmt_num(r['shared_gpu_mean'], 1)} | {fmt_num(r['wall_mean'], 1)} |"
        )
    summary_table = "\n".join(tbl_lines)

    # 5) Session 1 per-prompt table from prompts.csv
    p_lines = [
        "| Config | Run | Prompt # | Task ID | Prompt Tokens | pp (tok/s) | Gen Tokens | tg (tok/s) | Mode |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |",
    ]
    for p in prompts:
        p_lines.append(
            f"| `{p['config']}` | {p['run']} | {p['prompt_index']} | {p['task_id']} | {p['prompt_tokens']} | {fmt_num(p['pp_tok_s'], 2)} | {p['eval_tokens']} | {fmt_num(p['tg_tok_s'], 2)} | `{p['cold_or_warm']}` |"
        )
    prompts_table = "\n".join(p_lines)

    # 6) Discrepancy cross-check block (>20% divergence between S1 and S2)
    discrepancy_block = "\n".join([
        "| Quantity | Session 1 (`prior_bench_ncmoe_26`) | Session 2 (`cliff_ncmoe_26`) | Relative Diff | Interpretation |",
        "| :--- | ---: | ---: | ---: | :--- |",
        f"| Prefill `pp512` at `-ncmoe 26` | {fmt_mean_sd(s1_cliff26['pp_mean'], s1_cliff26['pp_sd'], '3')} tok/s (`r=3`) | {fmt_mean_sd(cliff26['pp_mean'], cliff26['pp_sd'], cliff26['n'])} tok/s (`n=3`) | +{((float(cliff26['pp_mean'])/float(s1_cliff26['pp_mean']))-1)*100:.1f}% | Exceeds 20% cross-check flag; not a parser bug — Session 1 ran after other GPU allocations (`GPU_before` 436–639 MiB), whereas Session 2 idle VRAM headroom accommodated `5919 MiB` (`48 MiB` free) with `Shared GPU` flat at `{fmt_num(cliff26['shared_gpu_mean'], 1)} MiB`. |",
    ])

    # 7) HR-KFS synthetic audit block
    hr_kfs_block = (
        f"| Matrix Dim | Kronecker Grid | Rank `r` | Sparse Residual | Seed | FP16 Size | Compressed Size | % of FP16 | Output Relative Error (`L2`) |\n"
        f"| ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |\n"
        f"| {hr['matrix_dim']}x{hr['matrix_dim']} | {hr['kronecker_grid']}x{hr['kronecker_grid']} | {hr['rank_r']} | {hr['residual_ratio']*100:.1f}% | {hr['seed']} | {hr['fp16_kb']:.1f} KB | {hr['compressed_kb']:.2f} KB | {hr['compressed_pct_of_fp16']:.2f}% | {hr['output_rel_err']:.5f} ({hr['output_rel_err_pct']:.2f}%) |"
    )

    # 8) Observed Arabic & Python output defects from archived JSON
    quality_block = "\n".join([
        f"- **Archived source:** `{qobs['source_file']}` (`MEASURED` qualitative inspection of `n=1` archived `IQ3_XXS` output at `temp=0.0`, `max_tokens=512`)",
        f"- **Arabic medical lexical distortions observed:** `{', '.join(qobs['arabic_terms_observed'])}` appeared inside the bulleted comparison alongside truncation at `{qobs['arabic_med_completion_tokens']}` tokens before the two requested clinical examples.",
        f"- **Python docstring inconsistency observed:** `{qobs['python_docstring_duplicate_line']}` doctest example expected `1` while the function body returned `None` for `< 2` distinct items.",
    ])

    opt = load_opt_ab()
    ui = load_ui_e2e()

    b_auto = _opt_row(opt, "opt_32k_q4q4_s95_auto_dio")
    b_dio1 = _opt_row(opt, "opt_32k_q4q4_s95_dio1")
    a_pin = _opt_row(opt, "opt_dio0_pin_32k_q4q4")
    a_fast = _opt_row(opt, "opt_dio0_32k_q4q4_fastflags")
    a_mmap = _opt_row(opt, "opt_dio0_noreg_32k_q4q4")
    a_q8 = _opt_row(opt, "opt_dio0_pin_32k_q8q8")
    a_64k = _opt_row(opt, "opt_dio0_pin_64k_q4q4")
    r_s00 = _opt_row(opt, "opt_dio0_s00_32k_q4q4")
    r_q5 = _opt_row(opt, "opt_32k_q5q4_s95")
    r_iq4 = _opt_row(opt, "opt_32k_iq4nl_s95")
    r_ng = _opt_row(opt, "opt_dio0_32k_q4q4_ngram_reuse")

    t1_b, t1_a = float(b_auto["t1_tg_tok_s"]), float(a_pin["t1_tg_tok_s"])
    t2_b, t2_a = float(b_auto["t2_tg_tok_s"]), float(a_pin["t2_tg_tok_s"])
    vf_b, vf_a = int(float(b_auto["vram_free_mib"])), int(float(a_pin["vram_free_mib"]))
    cb, ca, cm = float(b_auto["commit_used_gb"]), float(a_pin["commit_used_gb"]), float(a_mmap["commit_used_gb"])
    up_pin, up_s00 = float(a_pin["moe_uploaded_small_mib"]), float(r_s00["moe_uploaded_small_mib"])

    opt_summary = "\n".join(
        [
            f"- **Before vs After pinned 32K (`q4_0/q4_0`, desktop load, `n=1`):** `MEASURED (n=1)` disabling Windows direct I/O (`DIRECT_IO=0`, cache `3072 -> 2560 MiB`) raised Turn 1 cold decode from `{t1_b:.2f}` to `{t1_a:.2f}` tok/s (`DERIVED` `{t1_a / t1_b:.2f}x`) and Turn 2 warm decode from `{t2_b:.2f}` to `{t2_a:.2f}` tok/s (`DERIVED` `{t2_a / t2_b:.2f}x`), eliminated `{float(b_auto['direct_io_read_mib']):.2f}` MiB of `DirectIO` reads, increased free VRAM headroom from `{vf_b}` to `{vf_a}` MiB (`+{vf_a - vf_b} MiB`), and lowered system commit from `{cb:.2f}` to `{ca:.2f}` GiB. (`DIRECT_IO=1` baseline measured `{float(b_dio1['t1_tg_tok_s']):.2f}` / `{float(b_dio1['t2_tg_tok_s']):.2f}` tok/s across T1/T2.)",
            f"- **Tuned runtime flags (`opt_dio0_32k_q4q4_fastflags`, `n=1`):** `MEASURED (n=1)` with `-b 1024 -ub 512 -tb 12 --prio 2 --poll 100`, Turn 2 decode reached `{float(a_fast['t2_tg_tok_s']):.2f}` tok/s (`T1 {float(a_fast['t1_tg_tok_s']):.2f}` tok/s) with `{int(float(a_fast['vram_free_mib']))} MiB` free VRAM (`{float(a_fast['commit_used_gb']):.2f}` GiB commit).",
            f"- **Low-RAM `-lm mmap` mode (`opt_dio0_noreg_32k_q4q4`, `n=1`):** `MEASURED (n=1)` avoiding duplicate heap buffer copies cut Windows commit charge to `{cm:.2f}` GiB (`DERIVED` `{cb - cm:.2f}` GiB lower than Before) and server load time to `{float(a_mmap['load_s']):.2f} s`, achieving `{float(a_mmap['t1_tg_tok_s']):.2f}` / `{float(a_mmap['t2_tg_tok_s']):.2f}` tok/s (T1/T2).",
            f"- **Higher KV precision and 64K headroom (`n=1`):** `MEASURED (n=1)` `32K q8_0/q8_0` (`cache=2560`) reached `{float(a_q8['t2_tg_tok_s']):.2f}` tok/s Turn 2 decode (`{int(float(a_q8['vram_free_mib']))} MiB` free VRAM); `64K q4_0/q4_0` (`cache=2048`) reached `{float(a_64k['t2_tg_tok_s']):.2f}` tok/s Turn 2 decode with `{int(float(a_64k['vram_free_mib']))} MiB` free VRAM inside `6144 MiB`.",
            f"- **Rejected ablations (`MEASURED n=1`):** Setting `--moe-cache-cpu-share 0.0` (`IN_GRAPH` path) slowed model load to `{float(r_s00['load_s']):.2f} s` and raised small-batch uploads to `{up_s00:.2f}` MiB (`DERIVED` `{up_s00 / up_pin:.2f}x` vs `{up_pin:.2f}` MiB); `q5_0/q4_0` KV triggered a FlashAttention fallback warning (`fa_fallback_warn={r_q5['fa_fallback_warn']}`, Turn 2 `{float(r_q5['t2_tg_tok_s']):.2f}` tok/s); `iq4_nl/iq4_nl` slowed Turn 2 to `{float(r_iq4['t2_tg_tok_s']):.2f}` tok/s; `--spec-type ngram-cache --cache-reuse 256` stalled load to `{float(r_ng['load_s']):.2f} s` and Turn 1 to `{float(r_ng['t1_tg_tok_s']):.2f}` tok/s.",
            f"- **Web UI + `llama-server` host E2E (`{ui['source_file']}`):** `MEASURED (n=1)` `--no-webui` active (`webui_disabled={ui['webui_disabled']}`), slot context `{ui['n_ctx_slot']}`, FlashAttention fallback `{ui['fa_fallback_warn']}`, Turn 1 (`{ui['turn1_eval_tokens']}` tokens) `{ui['turn1_tg_tok_s']:.2f}` tok/s (`pp {ui['turn1_pp_tok_s']:.2f}` tok/s), and server cancel latency `{ui['cancel_latency_ms']:.1f} ms` (task `{ui['cancel_task_id']}`).",
        ]
    )

    order = {"before": 0, "before_diagnostic": 1, "after": 2, "after_default": 3, "after_low_ram": 4, "rejected_ablation": 5}
    opt_sorted = sorted(opt, key=lambda r: (order.get(r["phase_label"], 9), r["config"]))
    opt_lines = [
        "| Config | Phase | Ctx | KV | Cache (MiB) | Direct IO | Load | Load (s) | T1 pp | T1 tg | T2 pp | T2 tg | Hit (%) | Upload (MiB) | Commit (GiB) | VRAM Free (MiB) | FA Drop |",
        "| :--- | :--- | ---: | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |",
    ]
    for r in opt_sorted:
        opt_lines.append(
            "| `{config}` | `{phase}` | {ctx} | `{kv}` | {cache} | `{dio}` | `{lm}` | {ls} | {t1pp} | {t1tg} | {t2pp} | {t2tg} | {hit} | {up} | {com} | {vf} | {fa} |".format(
                config=r["config"],
                phase=r["phase_label"],
                ctx=r["context"],
                kv=r["kv_type"],
                cache=r["cache_mib"],
                dio=r["direct_io_active"],
                lm=r["load_mode"],
                ls=r["load_s"] or "NA",
                t1pp=r["t1_pp_tok_s"] or "NA",
                t1tg=r["t1_tg_tok_s"] or "NA",
                t2pp=r["t2_pp_tok_s"] or "NA",
                t2tg=r["t2_tg_tok_s"] or "NA",
                hit=r["moe_hit_rate_small_pct"] or "NA",
                up=r["moe_uploaded_small_mib"] or "NA",
                com=r["commit_used_gb"] or "NA",
                vf=r["vram_free_mib"] or "NA",
                fa=r["fa_fallback_warn"] or "0",
            )
        )

    ui_lines = [
        "| Verification Field | Measured Value | Source |",
        "| :--- | :--- | :--- |",
        f"| Active `llama-server` slot context | `{ui['n_ctx_slot']}` | `{ui['source_file']}` |",
        f"| Built-in upstream web UI disabled (`--no-webui`) | `{ui['webui_disabled']}` | `{ui['source_file']}` |",
        f"| FlashAttention fallback warning | `{ui['fa_fallback_warn']}` | `{ui['source_file']}` |",
        f"| Live Turn 1 prefill / decode (`{ui['turn1_eval_tokens']}` tokens) | `{ui['turn1_pp_tok_s']:.2f}` / `{ui['turn1_tg_tok_s']:.2f}` tok/s | `{ui['source_file']}` |",
        f"| Slot cancellation latency (task `{ui['cancel_task_id']}`) | `{ui['cancel_latency_ms']:.1f} ms` | `{ui['source_file']}` |",
    ]

    return {
        "README_SUMMARY": readme_summary,
        "HARDWARE_SPEC": hardware_block,
        "KEY_FINDINGS": key_findings,
        "SUMMARY_TABLE": summary_table,
        "PROMPTS_TABLE": prompts_table,
        "DISCREPANCY_TABLE": discrepancy_block,
        "HR_KFS_TABLE": hr_kfs_block,
        "QUALITY_OBSERVATIONS": quality_block,
        "OPTIMIZATION_SUMMARY": opt_summary,
        "OPTIMIZATION_TABLE": "\n".join(opt_lines),
        "UI_E2E_VERIFICATION": "\n".join(ui_lines),
    }


def inject_blocks(blocks: dict[str, str], files: list[Path]) -> int:
    changed = 0
    for path in files:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        orig = text
        for key, content in blocks.items():
            pattern = re.compile(
                rf"(<!-- BEGIN GENERATED: {re.escape(key)} -->\r?\n)([\s\S]*?)(\r?\n<!-- END GENERATED: {re.escape(key)} -->)"
            )
            text = pattern.sub(lambda m: f"{m.group(1)}{content}{m.group(3)}", text)
        if text != orig:
            path.write_text(text, encoding="utf-8")
            changed += 1
    return changed


def main() -> None:
    blocks = build_blocks()
    targets = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "report" / "research-report.md",
        REPO_ROOT / "report" / "results.md",
        REPO_ROOT / "report" / "limitations.md",
        REPO_ROOT / "docs" / "hardware.md",
        REPO_ROOT / "docs" / "hr-kfs-audit.md",
        REPO_ROOT / "docs" / "before-after-optimization.md",
    ]
    updated = inject_blocks(blocks, targets)
    print(f"Generated documentation blocks across {len(targets)} target files ({updated} modified).")


if __name__ == "__main__":
    main()
