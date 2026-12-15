# Dynamic Expert Caching vs Static Placement for Qwen3-30B-A3B on a GTX 1660 SUPER (Windows, llama.cpp b13269): A Reproducible Measurement Study

**Running a 30B Mixture-of-Experts LLM (`Qwen3-30B-A3B`) on a 6 GB VRAM GPU (GTX 1660 SUPER, Windows 11) — one machine, one build (`llama.cpp b13269`), raw logs included.**

> **Scope and Attribution Notice:** This is an empirical engineering measurement study of existing runtime features already shipped in upstream `llama.cpp` (`--cpu-moe`, `--n-cpu-moe`, `--moe-cache-mib`, `--moe-cache-cpu-share`). Dynamic expert caching was **not** invented or modified by this repository. The study is not peer reviewed, and all results apply solely to the single Windows 11 workstation and software build tested here.

<!-- BEGIN GENERATED: README_SUMMARY -->
On one Windows 11 workstation (Intel Core i5-11400F, 2x8 GB DDR4-3200 dual channel, NVIDIA GeForce GTX 1660 SUPER 6144 MiB, `llama.cpp` `b13269`), controlled Session 4 experiments (`H1`, `n=3`, `8K q8_0`, `-lv 4 --fit off`) measured `33.86 +/- 0.40` tok/s warm decode with `--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95` versus `11.10 +/- 0.29` tok/s with `--cpu-moe` alone (`DERIVED` `3.051x`, `95% CI [2.844, 3.274]`; matched `128`-token `parity_128` `2.663x` `[2.216, 3.201]`). Across the `H3` cache sweep (`512..4608 MiB`, `n=3`), throughput peaked at `4096 MiB` (`35.74` tok/s, `pre_cliff_r2=0.9743`) before colliding with WDDM saturation at `4608 MiB` (`-25.3%` decode, `-77.7%` prefill, `typeperf Shared` rising `+491 MiB`), while `M1f` WikiText-2 perplexity measured `PPL = 9.3818 +/- 0.3852` on `IQ3_XXS`.
<!-- END GENERATED: README_SUMMARY -->

## Main Figure

![Cache saturation curve and offline trace replay](figures/png/f9-cache-saturation-and-replay.png)
![Decode throughput by placement across llama-bench and llama-server runs](figures/png/f3-decode-throughput.png)

## Hardware

Measurements were collected on a single hardware and software configuration (`D:\llm\`):

<!-- BEGIN GENERATED: HARDWARE_SPEC -->
- **CPU:** Intel Core i5-11400F (6 cores / 12 threads; `AVX2, AVX512F, ggml-cpu-icelake.dll`)
- **Motherboard & System RAM:** ASUS PRIME H510M-E, 2x8 GB DDR4-3200 dual channel (`Lexar LD4AU008G-3200ST`, `15.84 GiB` OS-usable / `16 GB` nominal)
- **GPU:** NVIDIA GeForce GTX 1660 SUPER (`Turing TU116 (CC 7.5, no tensor cores)`, `6144 MiB` dedicated VRAM / `6143 MiB` CUDA, `PCIe 3.0 x16`)
- **Storage:** `D: SATA SSD` (working directory `D:\llm\`)
- **Software:** `Windows 11`, NVIDIA driver `610.88`, `llama.cpp` `b13269` (`467be7e23`, `win-cuda-12.4-x64`)
- **Weight File (link + digest only):** `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf` (`11,849,327,552` bytes, SHA-256 `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e`)
<!-- END GENERATED: HARDWARE_SPEC -->

## Key Findings

<!-- BEGIN GENERATED: KEY_FINDINGS -->
- **Dynamic MoE cache vs CPU-only (`M1e` prompt 1 warm, `n=3` restarts):** `MEASURED (3)` decode speed rose from `11.60 +/- 0.27` tok/s (`--cpu-moe`, `8K`) to `32.88 +/- 0.87` tok/s (`--moe-cache-mib 3584 --moe-cache-cpu-share 0.95`, sampled peak VRAM `5033 MiB`, `934 MiB` free); `DERIVED` `2.83x`. Generation-length caveat: `m1e_warm_cache_3584_8k` stopped on EOS at `471` tokens while `m1e_warm_cpu_moe_8k` hit `max_tokens=512`; Session 4 `H1` controlled `ignore_eos=True` (`parity_128`, `n=3`) removes this confound (`31.42` vs `11.80` tok/s, ratio `2.663x` `95% CI [2.216, 3.201]`).
- **Cold vs warm server session (`M1e`, `n=3` paired restarts):** `MEASURED (3)` at `cache 3584` `8K`, prompt 1 wall time dropped from `36.17 +/- 18.24s` (`pp 4.59 +/- 2.90` tok/s) when cold to `15.09 +/- 0.40s` (`pp 60.19 +/- 2.43` tok/s). Paired prefill gain is statistically reliable (`+55.61` tok/s, `95% CI [51.44, 59.78]`, `excludes_zero=True`), whereas paired wall-time difference reflects cold SSD/standby variance (`+21.08 s`, `95% CI [-23.25, 65.40]`, `excludes_zero=False`).
- **Cliff attribution at `-ncmoe 26` (`M1d` + `H8` `n=3` with 1 Hz `typeperf`):** Session 1 exploratory `llama-bench` (`r=3`) dropped in prefill from `117.55 +/- 20.90` (`N=28`) to `46.59 +/- 3.12` tok/s (`N=26`). Session 2 `M1d` (`n=3`) stayed fast (`135.32 +/- 29.42` tok/s, `Shared GPU 90.0 MiB`, `cause unconfirmed`). Session 4 `H8` (`n=3`) directly reproduced the threshold dependency on initial desktop VRAM: runs 1–2 (`pre_vram 231-244 MiB`) scored `pp512 170.00` and `169.05` tok/s (`Shared 90 MiB`), whereas run 3 (`pre_vram 256 MiB`) dropped `-24.4%` to `128.15` tok/s while `typeperf Shared Usage` rose from `90` to `154 MiB` and `txpci` jumped to `1569.4 MB/s` (`WDDM demotion observed` under tighter headroom).
- **Monotonic VRAM growth in `-ncmoe 48..40` (`M1c` partial, `r=5`):** `MEASURED (r=5)` peak `nvidia-smi` VRAM grew monotonically from `1107 MiB` (`N=48`, `4860 MiB` free) to `2949 MiB` (`N=40`, `3018 MiB` free), while decode increased from `11.20 +/- 0.63` to `14.55 +/- 0.93` tok/s (exact linear fit is evaluated separately in `H3`).
- **Windows `mmap` auto-pinning ceiling observed in `server_stderr.log`:** `MEASURED` (`-lv 4` stderr): `llama.cpp` requested `pin: pinning 4014.73 MiB` (matching `RAM/2 - 4 GiB = 4014.08 MiB` to `0.02%`) and succeeded on `3969.00 of 10584.00 MiB` (`-1.14%` below request).
- **Session 1 5-prompt `llama-server` series (superseded by Session 4 `H1..H9`):** `MEASURED (n=1)` `-ncmoe 32` `8K` (`15.70` tok/s), `cache 1536` (`23.79`), `cache 3584` (`n=2`, `29.14`), `16K cache 3072` (`26.62`, confounded); all context and cache curves are now closed cleanly in Session 4 (`n=3`).
<!-- END GENERATED: KEY_FINDINGS -->

## Comparison Table

All rows below are generated directly from `benchmarks/processed/summary.csv`. Session 1 (`S1`, exploratory) and Session 2 (`S2`, controlled) are reported separately and never pooled, and `llama-bench` (`context=640`) is kept separate from `llama-server` (`8192` and `16384`).

<!-- BEGIN GENERATED: SUMMARY_TABLE -->
| Config | Source | Session | Ctx | Cache (MiB) | Mode | n (reps) | Prefill pp (tok/s) | Decode tg (tok/s) | Peak VRAM (MiB) | Shared GPU (MiB) | Wall (s) |
| :--- | :--- | :--- | ---: | ---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| `prior_bench_ncmoe_24` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 48.00 +/- 3.29 | 19.94 +/- 0.76 | NA | NA | NA |
| `prior_bench_ncmoe_26` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 46.59 +/- 3.12 | 19.12 +/- 1.13 | NA | NA | NA |
| `prior_bench_ncmoe_28` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 117.55 +/- 20.90 | 19.57 +/- 0.39 | NA | NA | NA |
| `prior_bench_ncmoe_30` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 112.76 +/- 19.19 | 18.38 +/- 1.19 | NA | NA | NA |
| `prior_bench_ncmoe_32` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 109.71 +/- 20.05 | 16.71 +/- 0.91 | NA | NA | NA |
| `prior_bench_ncmoe_34` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 106.04 +/- 19.08 | 15.74 +/- 0.62 | NA | NA | NA |
| `prior_bench_ncmoe_36` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 102.66 +/- 20.22 | 13.62 +/- 1.29 | NA | NA | NA |
| `prior_bench_ncmoe_38` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 97.68 +/- 18.56 | 15.10 +/- 0.30 | NA | NA | NA |
| `prior_bench_ncmoe_40` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 94.28 +/- 19.65 | 14.70 +/- 0.24 | NA | NA | NA |
| `prior_bench_ncmoe_48` | `bench` | `S1` | 640 | 0 | `warm` | 1 (r=3) | 106.88 +/- 9.28 | 10.79 +/- 0.15 | NA | NA | NA |
| `prior_server_cache_1536_8k` | `server` | `S1` | 8192 | 1536 | `warm` | 1 | 93.49 | 23.79 | NA | NA | 121.3 |
| `prior_server_cache_3072_16k` | `server` | `S1` | 16384 | 3072 | `warm` | 1 | 60.66 | 26.62 | NA | NA | 131.6 |
| `prior_server_cache_3584_8k` | `server` | `S1` | 8192 | 3584 | `warm` | 2 | 97.21 +/- 8.03 | 29.14 +/- 0.59 | NA | NA | 103.9 |
| `prior_server_cpu_moe_8k` | `server` | `S1` | 8192 | 0 | `mixed` | 1 | 22.34 | 9.78 | NA | NA | 359.3 |
| `prior_server_ncmoe_32_8k` | `server` | `S1` | 8192 | 0 | `warm` | 1 | 88.00 | 15.70 | NA | NA | 168.5 |
| `bench_ncmoe_40` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 101.84 +/- 16.53 | 14.55 +/- 0.93 | 2949 | NA | 100.4 |
| `bench_ncmoe_41` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 98.91 +/- 17.36 | 14.27 +/- 0.53 | 2739 | NA | 128.9 |
| `bench_ncmoe_42` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 105.27 +/- 10.15 | 14.06 +/- 0.33 | 2540 | NA | 92.7 |
| `bench_ncmoe_43` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 143.83 +/- 3.65 | 14.56 +/- 1.46 | 2320 | NA | 72.7 |
| `bench_ncmoe_44` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 144.16 +/- 1.94 | 15.78 +/- 0.42 | 1991 | NA | 68.5 |
| `bench_ncmoe_45` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 142.74 +/- 2.17 | 15.51 +/- 0.83 | 1771 | NA | 69.9 |
| `bench_ncmoe_46` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 98.28 +/- 8.62 | 12.43 +/- 0.29 | 1553 | NA | 104.3 |
| `bench_ncmoe_47` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 89.86 +/- 16.25 | 11.67 +/- 0.57 | 1339 | NA | 143.1 |
| `bench_ncmoe_48` | `bench` | `S2` | 640 | 0 | `warm` | 5 | 84.52 +/- 35.68 | 11.20 +/- 0.63 | 1107 | NA | 119.9 |
| `cliff_ncmoe_26` | `bench` | `S2` | 640 | 0 | `warm` | 3 | 135.32 +/- 29.42 | 21.59 +/- 1.34 | 5919 | 90.0 | 51.1 |
| `cliff_ncmoe_28` | `bench` | `S2` | 640 | 0 | `warm` | 3 | 105.23 +/- 15.62 | 18.55 +/- 0.21 | 5764 | 111.3 | 103.8 |
| `m1e_cold_cache_3584_8k` | `server` | `S2` | 8192 | 3584 | `cold` | 3 | 4.59 +/- 2.90 | 25.18 +/- 2.30 | 5033 | NA | 36.2 |
| `m1e_cold_cpu_moe_8k` | `server` | `S2` | 8192 | 0 | `cold` | 3 | 7.80 +/- 6.93 | 10.57 +/- 0.68 | 1405 | NA | 61.9 |
| `m1e_warm_cache_3584_8k` | `server` | `S2` | 8192 | 3584 | `warm` | 3 | 60.19 +/- 2.43 | 32.88 +/- 0.87 | 5033 | NA | 15.1 |
| `m1e_warm_cpu_moe_8k` | `server` | `S2` | 8192 | 0 | `warm` | 3 | 45.56 +/- 1.97 | 11.60 +/- 0.27 | 1405 | NA | 45.1 |
<!-- END GENERATED: SUMMARY_TABLE -->

## Method

Two `llama.cpp` `b13269` (`win-cuda-12.4-x64`) executables were measured in isolation after stopping unnecessary processes:

1. **Controlled microbenchmarks (`llama-bench.exe`, `M1c`/`M1d`):** `-ngl 99 -t 6 -fa 1 -ctk q8_0 -ctv q8_0 -b 512 -ub 256 -p 512 -n 128 -o jsonl` with `-r 5` (`-ncmoe 48..40`) or `-r 3` (`-ncmoe 28, 26` across `n=3` runs with 1 Hz Windows `typeperf` per-process GPU memory sampling).
2. **Controlled server warm/cold trials (`llama-server.exe`, `M1e`):** Independent restarts (`n=3`) measuring cold prompt 1 (`en_math`, `temperature=0.0`, `seed=42`, `max_tokens=512`, `cache_n=0`) before a distinct-prefix calibration turn, followed by a repeat measurement (`cache_n <= 1`) with 1 Hz `nvidia-smi` sampling.
3. **Session 1 exploratory server series (`S1`):** Single- or dual-run 5-prompt evaluations (`en_math`, `arabic_med`, `python_code`, `strict_format`, `long_evidence`) archived separately with token-weighted means parsed directly from raw stderr slot timings. No refusal or alignment prompts are published (`M1g`).

Full protocol details appear in [`report/methodology.md`](report/methodology.md).

## Reproduce

1. **Extract processed CSVs and schemas from `benchmarks/raw/` (no weights required):**
   ```powershell
   python scripts/extract.py
   python scripts/update_manifest.py
   python scripts/generate_docs_tables.py
   python -m pytest -v tests/
   ```
2. **Render deterministic SVG and PNG figures from CSVs (`1800x1100` + `1280x640`):**
   ```powershell
   npm ci
   npm run figures
   npm run verify:figures
   ```
3. **Re-run hardware measurements (`D:\llm\` binaries and model required):** See [`docs/reproduction.md`](docs/reproduction.md) and [`scripts/run_benchmarks.py`](scripts/run_benchmarks.py).

## Structure

```text
qwen3-30b-on-6gb-vram/
  benchmarks/
    MANIFEST.md          # Complete file/SHA-256 audit and gap accounting
    raw/                 # Raw JSONL, server logs, typeperf CSVs (no weights)
    processed/           # Generated CSVs and summary JSON files
    schemas/             # JSON Schemas (Draft 2020-12) for processed CSVs
  docs/                  # Hardware, install, reproduction, glossary, HR-KFS audit
  figures/
    png/                 # Committed deterministic PNGs (1800x1100, 1280x640)
    svg/                 # Committed deterministic SVGs
    src/                 # TSX figure components, data loader, OFL fonts, Resvg driver
    QA.md                # Per-figure visual inspection and fix log
  report/                # Full technical report, methodology, results, limitations, BibTeX
  scripts/               # Benchmark runner, extractor, table generator, HR-KFS repro
  tests/                 # Pytest verification suite
```

## Controlled Empirical Closure (`v0.3.0`, Session 4, `n=3`)

Seventy-three controlled experiments (`H1`–`H9` and `S3 DIRECT_IO`) plus `M1f` WikiText-2 perplexity close the earlier M1 gaps with 1 Hz `nvidia-smi dmon`, `typeperf`, and graceful `-lv 4` `llama_moe_cache` exit stats (`docs/session4-closure.md`):

![Figure 9. Cache saturation cliff and trace replay](figures/png/f9-cache-saturation-and-replay.png)
![Figure 10. Context isolation, cpu-share PCIe RX, power, and DIRECT_IO](figures/png/f10-context-share-power-pcie.png)

<!-- BEGIN GENERATED: S4_KEY_FINDINGS -->
<!-- END GENERATED: S4_KEY_FINDINGS -->

### Formal Comparisons (`95% CI`) and `M1f` Perplexity

<!-- BEGIN GENERATED: S4_COMPARISONS_TABLE -->
<!-- END GENERATED: S4_COMPARISONS_TABLE -->

<!-- BEGIN GENERATED: PERPLEXITY_TABLE -->
<!-- END GENERATED: PERPLEXITY_TABLE -->

## Before vs After Desktop Optimization (`v0.2.0`, Session 3)

Isolated `n=1` two-turn `llama-server` trials under active desktop memory load (`32K` / `64K` context, kept strictly separate from Session 1/2 controlled runs; full table and rejected ablations in [`docs/before-after-optimization.md`](docs/before-after-optimization.md)):

![Figure 8. Before vs after desktop optimization](figures/png/f8-before-after-optimization.png)

<!-- BEGIN GENERATED: OPTIMIZATION_SUMMARY -->
- **Before vs After pinned 32K (`q4_0/q4_0`, desktop load, `n=1`):** `MEASURED (n=1)` disabling Windows direct I/O (`DIRECT_IO=0`, cache `3072 -> 2560 MiB`) raised Turn 1 cold decode from `4.88` to `18.52` tok/s (`DERIVED` `3.80x`) and Turn 2 warm decode from `9.72` to `18.41` tok/s (`DERIVED` `1.89x`), eliminated `8354.19` MiB of `DirectIO` reads, increased free VRAM headroom from `169` to `929` MiB (`+760 MiB`), and lowered system commit from `26.00` to `23.69` GiB. (`DIRECT_IO=1` baseline measured `3.83` / `11.76` tok/s across T1/T2.)
- **Tuned runtime flags (`opt_dio0_32k_q4q4_fastflags`, `n=1`):** `MEASURED (n=1)` with `-b 1024 -ub 512 -tb 12 --prio 2 --poll 100`, Turn 2 decode reached `19.55` tok/s (`T1 16.08` tok/s) with `1008 MiB` free VRAM (`23.40` GiB commit).
- **Low-RAM `-lm mmap` mode (`opt_dio0_noreg_32k_q4q4`, `n=1`):** `MEASURED (n=1)` avoiding duplicate heap buffer copies cut Windows commit charge to `19.54` GiB (`DERIVED` `6.46` GiB lower than Before) and server load time to `8.32 s`, achieving `17.48` / `14.89` tok/s (T1/T2).
- **Higher KV precision and 64K headroom (`n=1`):** `MEASURED (n=1)` `32K q8_0/q8_0` (`cache=2560`) reached `21.98` tok/s Turn 2 decode (`205 MiB` free VRAM); `64K q4_0/q4_0` (`cache=2048`) reached `18.91` tok/s Turn 2 decode with `561 MiB` free VRAM inside `6144 MiB`.
- **Rejected ablations (`MEASURED n=1`):** Setting `--moe-cache-cpu-share 0.0` (`IN_GRAPH` path) slowed model load to `52.46 s` and raised small-batch uploads to `40713.26` MiB (`DERIVED` `7.03x` vs `5789.85` MiB); `q5_0/q4_0` KV triggered a FlashAttention fallback warning (`fa_fallback_warn=1`, Turn 2 `4.21` tok/s); `iq4_nl/iq4_nl` slowed Turn 2 to `3.38` tok/s; `--spec-type ngram-cache --cache-reuse 256` stalled load to `71.15 s` and Turn 1 to `5.79` tok/s.
- **Web UI + `llama-server` host E2E (`benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log`):** `MEASURED (n=1)` `--no-webui` active (`webui_disabled=True`), slot context `32768`, FlashAttention fallback `False`, Turn 1 (`301` tokens) `17.51` tok/s (`pp 4.97` tok/s), and server cancel latency `39.0 ms` (task `327`).
<!-- END GENERATED: OPTIMIZATION_SUMMARY -->

## Limitations and Safety Note

- **Scope and replicated vs open cells:** Controlled `S4` (`73` runs, `n=3`), `H7` offline replay (`51,700` layer accesses), and `M1f` WikiText-2 perplexity on `IQ3_XXS` close the cache curve (`512..4608 MiB`), `4K..64K` context isolation (`cache=2048 q4_0`), `cpu-share` sweep (`0.00..0.99`), `S3` `DIRECT_IO` (`n=3`), and `H8` WDDM threshold dependency (`N=26`). Cross-quantization perplexity (`IQ3_XXS` vs `Q3_K_M` and non-abliterated `IQ3_XXS`) remains `UNVERIFIED` locally (other GGUFs not downloaded), and `H5` reports GPU board energy only (CPU/DRAM rail unmeasured).
- **WDDM cliff causality:** At both `H3` `4608 MiB` (`+491 MiB` `typeperf Shared`, `txpci 13.7x`) and `H8` `-ncmoe 26` run 3 (`pre_vram 256 MiB`, `Shared 90 -> 154 MiB`), WDDM shared-memory demotion is directly confirmed by `typeperf` when free VRAM tightens below hardware/driver margin. PageFile deltas do not measure GPU shared memory.
- **Output quality and non-generalization:** Five prompts do not constitute a capability benchmark, and single-machine numbers do not generalize beyond this hardware/driver/build combination. Specific `IQ3_XXS` Arabic lexical artifacts are logged in [`report/limitations.md`](report/limitations.md).
- **Safety note:** The tested model is a third-party abliterated derivative (`huihui-ai` / `mradermacher`). This repository reports systems performance and benchmark instrumentation only, claims nothing regarding refusal rates, and provides no guidance on misuse.

## Related Work

Verified references checked live during authoring (`HTTP 200`):

- `ggml-org/llama.cpp` (`MIT`, tested `b13269` commit `467be7e23`; repo `HEAD 6db3c57`, 2026-12-14) — [docs/moe-cache.md](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/docs/moe-cache.md), [Discussion #24528](https://github.com/ggml-org/llama.cpp/discussions/24528), [PR #30966](https://github.com/ggml-org/llama.cpp/pull/30966).
- `AbdHajjar/hotset` (`Apache-2.0`, `HEAD 1363a65`, 2026-12-10) — [GitHub repository](https://github.com/AbdHajjar/hotset).
- `mohamed-rabee3/bantam` (`License: NOASSERTION`, `HEAD 95932f3`, 2026-12-05) — [GitHub repository](https://github.com/mohamed-rabee3/bantam).
- `FedericoTs/quantprobe` (`MIT`, `HEAD 0a4334a`, 2026-11-28) — [GitHub repository](https://github.com/FedericoTs/quantprobe).
- `Cavemanmining` GTX 1660 SUPER MMQ/Turing build report — [GitHub Gist](https://gist.github.com/Cavemanmining/b1ccb2d1d0e3b414eaab595346566731).
- Base model (`Apache-2.0`): [Qwen/Qwen3-30B-A3B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507); third-party abliterated + quantized variant: [mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF](https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF).

## Citation

See [`CITATION.cff`](CITATION.cff), [`report/references.bib`](report/references.bib), and [`ATTRIBUTION.md`](ATTRIBUTION.md). License split: original scripts under MIT ([`LICENSE`](LICENSE)); original raw data, CSVs, documentation, and figures under CC-BY-4.0 ([`LICENSE-DATA`](LICENSE-DATA)).
