# Dynamic Expert Caching vs Static Placement for Qwen3-30B-A3B on a GTX 1660 SUPER (Windows, llama.cpp b13269): A Reproducible Measurement Study

## Abstract

We document an empirical, single-workstation study evaluating dynamic VRAM expert caching (`--cpu-moe --moe-cache-mib N --moe-cache-cpu-share 0.95`) versus static layer offloading (`--n-cpu-moe N`) and CPU-only MoE placement (`--cpu-moe`) in `llama.cpp` `b13269` on Windows 11 with a 6 GB NVIDIA GeForce GTX 1660 SUPER and 16 GB dual-channel DDR4-3200. Across controlled prompt-1 server trials (`M1e`, `n=3`), enabling a `3584 MiB` GPU expert cache increased warm decode throughput over `--cpu-moe` and reduced cold-vs-warm prompt latency variance while leaving nearly `1 GiB` VRAM headroom. During Session 2 controlled cliff diagnostics (`M1d`, `n=3`) using Windows `typeperf`, an earlier exploratory prefill drop at `-ncmoe 26` did not reproduce and per-process Shared GPU memory did not rise, leaving the earlier anomaly's cause unconfirmed.

<!-- BEGIN GENERATED: README_SUMMARY -->
On one Windows 11 workstation (Intel Core i5-11400F, 2x8 GB DDR4-3200 dual channel, NVIDIA GeForce GTX 1660 SUPER 6144 MiB, `llama.cpp` `b13269`), enabling dynamic GPU MoE caching (`--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95`) reached `MEASURED (n=3)` 32.88 +/- 0.87 tok/s warm decode on prompt 1 (`en_math`, `cache_n <= 1`) versus 11.60 +/- 0.27 tok/s without cache (`DERIVED`: 2.83x on that workload). Across Session 1 5-prompt `llama-server` runs, token-weighted decode rose from 9.78 tok/s (`n=1`, cold prompt 1) and 15.70 tok/s (`-ncmoe 32`, `n=1`) to 29.14 +/- 0.59 tok/s (`n=2`). Session 2 controlled `typeperf` checks at `-ncmoe 26` (`n=3`) measured 135.32 +/- 29.42 tok/s prefill with `90.0 MiB` peak Shared GPU usage, leaving the earlier Session 1 `-ncmoe 26` prefill drop (`46.59 tok/s`, `-60.4%` vs `28`) with **cause unconfirmed**.
<!-- END GENERATED: README_SUMMARY -->

---

## 1. Research Question

On a memory-constrained Windows 11 workstation (6 GB GDDR6 VRAM, 15.84 GiB usable DDR4-3200), does `llama.cpp`'s built-in dynamic GPU MoE expert cache (`--moe-cache-mib` + `--moe-cache-cpu-share`) outperform static `--n-cpu-moe` offloading under `llama-server`, how repeatable are cold-start penalties and VRAM allocations, and can a previously observed prefill drop at `-ncmoe 26` be attributed to Windows WDDM shared-memory demotion via per-process GPU counters?

---

## 2. Related Work

- **`llama.cpp` dynamic MoE cache (`MIT`, tested `b13269` `467be7e23`, upstream `HEAD 6db3c57`):** Upstream `docs/moe-cache.md`, Discussion #24528, and PR #30966 document hybrid CPU/GPU expert caching (`--moe-cache-mib`, `--moe-cache-cpu-share`) and note Windows pinning ceilings around half RAM (`pin: pinned 3969.00 of 10584.00 MiB` observed in our logs).
- **`AbdHajjar/hotset` (`Apache-2.0`, `1363a65`):** Dynamic hot-expert residency management prototype.
- **`mohamed-rabee3/bantam` (`NOASSERTION`, `95932f3`):** Experimental MoE quantization/offload fork (untested here; license unclear, linked only).
- **`FedericoTs/quantprobe` (`MIT`, `0a4334a`):** Memory-fit and speed estimator for hybrid MoE placements.
- **`Cavemanmining` Turing GTX 1660 SUPER Gist:** Documents Pascal/Turing MMQ tuning considerations on TU116 GPUs lacking tensor cores (prebuilt upstream `win-cuda-12.4-x64` was used unmodified in this study).
- **Model provenance (`Apache-2.0`):** `Qwen/Qwen3-30B-A3B-Instruct-2507` base model, `huihui-ai` weight abliteration, and `mradermacher` i1-imatrix `IQ3_XXS` quantization.
- **Rejected synthetic proposal (`HR-KFS`):** Reproduced cleanly in [`docs/hr-kfs-audit.md`](../docs/hr-kfs-audit.md) (`1024x1024` synthetic test yields `63.27%` output relative error).

---

## 3. Hardware and Software

![Figure 1. Hardware hierarchy](../figures/png/f1-hardware.png)

<!-- BEGIN GENERATED: HARDWARE_SPEC -->
- **CPU:** Intel Core i5-11400F (6 cores / 12 threads; `AVX2, AVX512F, ggml-cpu-icelake.dll`)
- **Motherboard & System RAM:** ASUS PRIME H510M-E, 2x8 GB DDR4-3200 dual channel (`Lexar LD4AU008G-3200ST`, `15.84 GiB` OS-usable / `16 GB` nominal)
- **GPU:** NVIDIA GeForce GTX 1660 SUPER (`Turing TU116 (CC 7.5, no tensor cores)`, `6144 MiB` dedicated VRAM / `6143 MiB` CUDA, `PCIe 3.0 x16`)
- **Storage:** `D: SATA SSD` (working directory `D:\llm\`)
- **Software:** `Windows 11`, NVIDIA driver `610.88`, `llama.cpp` `b13269` (`467be7e23`, `win-cuda-12.4-x64`)
- **Weight File (link + digest only):** `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf` (`11,849,327,552` bytes, SHA-256 `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e`)
<!-- END GENERATED: HARDWARE_SPEC -->

All hardware numbers originate from `benchmarks/raw/system_profile.json` and runtime headers verified in `D:\llm\`.

---

## 4. Model and Quantization

The tested weight file (`Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf`, `11,849,327,552` bytes, SHA-256 `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e`) is a 3.0625 bpw imatrix quantization of a third-party abliterated derivative of Qwen3-30B-A3B-Instruct-2507 (48 layers, 30.53B total parameters, ~3B active per token). Perplexity evaluation across `IQ3_XXS`, `Q3_K_M`, and the non-abliterated base model was planned in `M1f` but halted by the user before execution (`UNVERIFIED`).

---

## 5. Method

![Figure 2. Runtime placement and workflow](../figures/png/f2-runtime-method.png)

Detailed command-line flags, slot timing parsers, `typeperf` counter capture, and separation invariants between exploratory Session 1 (`S1`) and controlled Session 2 (`S2`) appear in [`methodology.md`](methodology.md). Refusal-check logs created during initial setup were excluded (`M1g`).

---

## 6. Results by Configuration

![Figure 3. Decode throughput by placement](../figures/png/f3-decode-throughput.png)
![Figure 4. -ncmoe prefill and decode sweep](../figures/png/f4-ncmoe-sweep.png)
![Figure 5. Measured GPU MoE cache points](../figures/png/f5-cache-sweep.png)
![Figure 6. Peak GPU VRAM and headroom](../figures/png/f6-vram-headroom.png)
![Figure 7. Context comparison and cold-vs-warm latency](../figures/png/f7-context-and-cold-warm.png)
![Figure 8. Before vs after desktop optimization](../figures/png/f8-before-after-optimization.png)

<!-- BEGIN GENERATED: KEY_FINDINGS -->
- **Dynamic MoE cache vs CPU-only (prompt 1 warm, `n=3` restarts):** `MEASURED (3)` decode speed rose from `11.60 +/- 0.27` tok/s (`--cpu-moe`, `8K`) to `32.88 +/- 0.87` tok/s (`--moe-cache-mib 3584 --moe-cache-cpu-share 0.95`, peak VRAM `4970 MiB`, `997 MiB` free); `DERIVED` speedup `2.83x` on this single prompt.
- **Cold vs warm server session (`M1e`, `n=3` restarts):** `MEASURED (3)` at `cache 3584` `8K`, prompt 1 wall time dropped from `36.17 +/- 18.24s` (`pp 4.59 +/- 2.90` tok/s) when cold to `15.09 +/- 0.40s` (`pp 60.19 +/- 2.43` tok/s) after one distinct warm-up turn (`cache_n <= 1`). At `--cpu-moe` (`cache=0`), cold wall time was `61.90 +/- 16.63s` vs `45.12 +/- 1.04s` warm.
- **Cliff attribution at `-ncmoe 26` (`M1d`, `n=3` with 1 Hz `typeperf`):** Session 1 exploratory `llama-bench` (`r=3`) dropped in prefill from `117.55 +/- 20.90` tok/s (`-ncmoe 28`) to `46.59 +/- 3.12` tok/s (`-ncmoe 26`, `DERIVED` `-60.4%`). Session 2 controlled `M1d` (`n=3`) did not reproduce the drop (`pp512 135.32 +/- 29.42` tok/s; `tg128 21.59 +/- 1.34` tok/s; peak VRAM `5919 MiB`; `typeperf` Shared GPU `90.0 MiB` vs `111.3 MiB` at `N=28`). **Classification:** `cause unconfirmed` (`WDDM demotion` NOT observed by `typeperf`).
- **Linear VRAM scaling in `-ncmoe 48..40` (`M1c` partial, `r=5`):** `MEASURED (r=5)` peak `nvidia-smi` VRAM grew monotonically from `1107 MiB` (`N=48`, `4860 MiB` free) to `2949 MiB` (`N=40`, `3018 MiB` free), while decode increased from `11.20 +/- 0.63` to `14.55 +/- 0.93` tok/s.
- **Windows `mmap` auto-pinning ceiling observed in `server_stderr.log`:** `MEASURED` / log-observed (`prior_server_cache_3584_8k/run-2`): `pin: pinned 3969.00 of 10584.00 MiB of mmap'd weights`, consistent with `SOURCE-DOC` (`docs/moe-cache.md`) Windows pinning limits (`RAM/2 - 4 GiB`).
- **Session 1 5-prompt `llama-server` series (low-`n` exploratory):** `MEASURED (n=1)` at `-ncmoe 32` (`8K`) was `15.70` tok/s decode; `cache 1536` (`n=1`) `23.79` tok/s; `cache 3584` (`n=2`) `29.14 +/- 0.59` tok/s; `16K` with `cache 3072` (`n=1`) `26.62` tok/s (`UNVERIFIED` context isolation because `8K+3072` control and `M1a` `n=5` sweeps were halted per user instruction).
<!-- END GENERATED: KEY_FINDINGS -->

Full numeric tables and prompt-level outputs appear in [`results.md`](results.md).

### 6.2 Session 3: Before vs After Desktop Optimization (`v0.2.0`, `n=1`)

Under active Windows desktop usage (`32K` and `64K` context, isolated from `S1` and `S2`), disabling implicit direct I/O (`LLAMA_ARG_DIRECT_IO=0`), tuning GPU cache ceilings (`2560 MiB` at `32K`, `2048 MiB` at `64K`), and comparing `-lm mmap` vs rejected ablations (`cpu_share=0.0`, `q5_0/q4_0`, `iq4_nl/iq4_nl`, `ngram-cache`) produced the following measured single-trial outcomes (full dataset in [`../docs/before-after-optimization.md`](../docs/before-after-optimization.md)):

<!-- BEGIN GENERATED: OPTIMIZATION_SUMMARY -->
- **Before vs After pinned 32K (`q4_0/q4_0`, desktop load, `n=1`):** `MEASURED (n=1)` disabling Windows direct I/O (`DIRECT_IO=0`, cache `3072 -> 2560 MiB`) raised Turn 1 cold decode from `4.88` to `18.52` tok/s (`DERIVED` `3.80x`) and Turn 2 warm decode from `9.72` to `18.41` tok/s (`DERIVED` `1.89x`), eliminated `8354.19` MiB of `DirectIO` reads, increased free VRAM headroom from `169` to `929` MiB (`+760 MiB`), and lowered system commit from `26.00` to `23.69` GiB. (`DIRECT_IO=1` baseline measured `3.83` / `11.76` tok/s across T1/T2.)
- **Tuned runtime flags (`opt_dio0_32k_q4q4_fastflags`, `n=1`):** `MEASURED (n=1)` with `-b 1024 -ub 512 -tb 12 --prio 2 --poll 100`, Turn 2 decode reached `19.55` tok/s (`T1 16.08` tok/s) with `1008 MiB` free VRAM (`23.40` GiB commit).
- **Low-RAM `-lm mmap` mode (`opt_dio0_noreg_32k_q4q4`, `n=1`):** `MEASURED (n=1)` avoiding duplicate heap buffer copies cut Windows commit charge to `19.54` GiB (`DERIVED` `6.46` GiB lower than Before) and server load time to `8.32 s`, achieving `17.48` / `14.89` tok/s (T1/T2).
- **Higher KV precision and 64K headroom (`n=1`):** `MEASURED (n=1)` `32K q8_0/q8_0` (`cache=2560`) reached `21.98` tok/s Turn 2 decode (`205 MiB` free VRAM); `64K q4_0/q4_0` (`cache=2048`) reached `18.91` tok/s Turn 2 decode with `561 MiB` free VRAM inside `6144 MiB`.
- **Rejected ablations (`MEASURED n=1`):** Setting `--moe-cache-cpu-share 0.0` (`IN_GRAPH` path) slowed model load to `52.46 s` and raised small-batch uploads to `40713.26` MiB (`DERIVED` `7.03x` vs `5789.85` MiB); `q5_0/q4_0` KV triggered a FlashAttention fallback warning (`fa_fallback_warn=1`, Turn 2 `4.21` tok/s); `iq4_nl/iq4_nl` slowed Turn 2 to `3.38` tok/s; `--spec-type ngram-cache --cache-reuse 256` stalled load to `71.15 s` and Turn 1 to `5.79` tok/s.
- **Web UI + `llama-server` host E2E (`benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log`):** `MEASURED (n=1)` `--no-webui` active (`webui_disabled=True`), slot context `32768`, FlashAttention fallback `False`, Turn 1 (`301` tokens) `17.51` tok/s (`pp 4.97` tok/s), and server cancel latency `39.0 ms` (task `327`).
<!-- END GENERATED: OPTIMIZATION_SUMMARY -->

---

## 7. Discussion: Demonstrated vs Suggested vs Unknown vs Needs Replication

| Epistemic Category | Specific Items from This Study |
| :--- | :--- |
| **Demonstrated (`MEASURED`, `n>=3`)** | (1) On `M1e` prompt 1 (`n=3`), warm `--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95` outpaces warm `--cpu-moe` without cache; (2) cold prompt-1 start exhibits large latency mean and variance compared to post-warmup prompt 1 with `cache_n <= 1`; (3) in `M1c` partial (`-ncmoe 48..40`, `r=5`), `nvidia-smi` peak VRAM rises linearly as experts move to GPU; (4) in `M1d` (`n=3`), `typeperf` per-process Shared GPU stayed flat at `-ncmoe 26` while `pp512` remained `118.0-169.3` tok/s. |
| **Suggested (`n=1..2` exploratory `S1` / `S3`)** | In 5-prompt `8K` `S1` server sessions, `cache 3584` (`n=2`) and `cache 1536` (`n=1`) decode faster than static `-ncmoe 32` (`n=1`), and `16K` with `cache 3072` (`n=1`) runs without immediate CUDA error. In `S3` desktop-load `n=1` trials, setting `LLAMA_ARG_DIRECT_IO=0` with trimmed GPU cache (`2560`/`2048 MiB`) avoids `DirectIO` stalls and preserves VRAM headroom at `32K`/`64K`. |
| **Unknown (`UNVERIFIED` / Halted)** | (1) Exact cause of Session 1's `-ncmoe 26` drop (`46.59` tok/s, possibly higher pre-run desktop GPU allocation of `436-639 MiB`); (2) isolated `8K` vs `16K` effect at matched `cache 3072`; (3) intermediate cache curve shape (`1024, 2048, 2560, 3072 MiB`); (4) perplexity difference (`IQ3_XXS` vs `Q3_K_M` vs non-abliterated `IQ3_XXS`); (5) Arabic/coding quality degradation across quantizations. |
| **Needs Replication** | Full `n>=5` randomized cache sweep (`0..3584 MiB`), matched `8K/16K` `3072 MiB` trials, controlled desktop-VRAM stress tests (`436+ MiB` pre-occupied VRAM) with `typeperf` to reproduce or refute the Session 1 `-ncmoe 26` cliff, and multi-system Windows/Linux comparison. |

---

## 8. Limitations, Reproducibility, and Conclusion

See [`limitations.md`](limitations.md) for all experimental limitations and [`../docs/reproduction.md`](../docs/reproduction.md) for exact pipeline reproduction commands. On this single Windows 11 GTX 1660 SUPER system, `llama.cpp`'s built-in dynamic GPU MoE cache (`3584 MiB` at `8K` with `0.95` CPU spill share) provided the highest directly measured prompt-1 warm decode throughput while keeping ~1 GiB GPU VRAM free; multi-prompt `n=5` sweeps and perplexity benchmarks remain open due to the early user stop directive.
