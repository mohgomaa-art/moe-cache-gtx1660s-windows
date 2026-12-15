# Limitations and Observed Artifacts

## 1. Closed vs Remaining Open Experimental Scope

Following Session 4 empirical closure (`v0.3.0`, `73` controlled runs + `M1f` perplexity):

- **Closed in Session 4 (`MEASURED`, `n=3`):** `H1` token-length parity (`parity_128`, `ignore_eos=True`), `H3` `512..4608 MiB` cache sweep (`8K q8_0`), `H6` isolated `4K..64K` context sweep (`cache=2048 q4_0`), `H7` offline ClassLRU trace replay (`51,700` records), `H8` `-ncmoe 28 vs 26` WDDM threshold dependency, `H9` `--moe-cache-cpu-share` (`0.00..0.99`), `S3` `GGML_CUDA_DIRECT_IO` (`n=3` at `32K q4_0`), and `M1f` WikiText-2 perplexity on `IQ3_XXS`.
- **Remaining unverified (`NOT VERIFIED` locally):**
  - Cross-quantization perplexity comparison (`Q3_K_M` and non-abliterated `Qwen3-30B-A3B-Instruct-2507` `IQ3_XXS`) was not executed because those GGUF files were not downloaded to `D:\llm\models\`.
  - Whole-system AC power (CPU + DRAM + GPU) was not metered; `H5` captures GPU board `power.draw` (`nvidia-smi dmon`) only, leaving whole-system `J/token` unmeasured (`gpu_j_per_token` ratio `UNPROVEN`).
  - Controlled `M1c` `-ncmoe 39..30` `r=5` intermediate bins were not backfilled beyond Session 1 (`r=3`), `M1c` (`48..40`, `r=5`), `M1d` (`28, 26`, `n=3`), and `H8` (`28, 26`, `n=3`).

## 2. Metric and Causal Constraints

- **WDDM cliff attribution (`M1d` + `H8` + `H3`):** When free VRAM headroom is ample, `-ncmoe 26` completes without WDDM spill (`M1d`: `Shared 90.0 MiB`). When free VRAM tightens — observed live in `H8` `-ncmoe 26` run 3 (`pre_vram 256 MiB`, `Shared 90 -> 154 MiB`, `-24.4%` prefill drop) and in `H3` `cache=4608 MiB` (`Shared +491 MiB`, `-77.7%` prefill collapse, `txpci 13.7x`) — Windows WDDM shared-memory spill causes sharp throughput degradation. Thus WDDM spill is confirmed as a threshold mechanism under tight VRAM, while Session 1's isolated `46.59 tok/s` point remains logged with pre-run desktop state inferred (`typeperf` wasn't recorded during S1).
- **PageFile usage vs GPU shared memory:** Windows `Win32_PageFileUsage` deltas reflect virtual memory commit/paging across host processes and **do not** measure WDDM GPU shared memory demotion.
- **Cold-start OS page cache state:** `M1e` cold trials restarted `llama-server.exe` with cleared CUDA buffers and GPU MoE cache (`cache_n=0`), while host Windows standby RAM kept much of the recently read `11.85 GB` GGUF resident (`1.32-15.28 tok/s` cold prefill). By contrast, Session 1 Run 1 (`prior_server_cpu_moe_8k`) opened the file from cold SSD storage (`0.44 tok/s` prefill).
- **Single-workstation scope:** Measurements characterize one workstation (`i5-11400F`, `2x8 GB DDR4-3200`, `GTX 1660 SUPER`, Windows 11, driver `610.88`, `llama.cpp b13269`) and do not generalize to other GPUs, drivers, OSes, or quantization formats.

## 3. Observed Text Quality Limitations (`IQ3_XXS`)

Five prompts cannot evaluate model capability or accuracy. Inspection of archived `IQ3_XXS` output (`n=1`) recorded concrete defects:

<!-- BEGIN GENERATED: QUALITY_OBSERVATIONS -->
- **Archived source:** `benchmarks/raw/prior_server_cache_3584_8k/run-2/responses.json` (`MEASURED` qualitative inspection of `n=1` archived `IQ3_XXS` output at `temp=0.0`, `max_tokens=512`)
- **Arabic medical lexical distortions observed:** `خلايا مغصية, تهابض نسيجي` appeared inside the bulleted comparison alongside truncation at `512` tokens before the two requested clinical examples.
- **Python docstring inconsistency observed:** `>>> second_largest_distinct([1, 1, 1, 1])` doctest example expected `1` while the function body returned `None` for `< 2` distinct items.
<!-- END GENERATED: QUALITY_OBSERVATIONS -->

## 4. Session 3 Desktop Optimization Limitations (`v0.2.0`)

- **Single-replicate exploratory trials (`n=1`):** Every configuration in `benchmarks/processed/optimization_ab.csv` was recorded under active Windows desktop memory pressure (`S3`) as a single 2-turn diagnostic run (`n=1`) rather than multi-start controlled replicates (`n>=3`), and results are kept strictly separate from `S1` and `S2`.
- **Host UI + launcher verification:** `ui_e2e_verification.json` verifies local chat server startup, `--no-webui` suppression, Turn 1 generation telemetry, and HTTP slot cancellation latency (`n=1`), not multi-user throughput.
