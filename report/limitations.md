# Limitations and Observed Artifacts

## 1. Halted Measurement Scope (`M1`)

Benchmarking stopped per explicit user directive (`stop benshmarking we have already enough to note`). Consequently:

- **Uncompleted M1a (`n=5` server matrix):** Cache sizes `1024`, `2048`, `2560`, and `3072 MiB` at `8K` were not tested; Session 1 server runs remain `n=1` (`cache 3584` `n=2`).
- **Uncompleted M1b (`8K` vs `16K` isolation):** Comparing `8K` (`cache 3584`, `n=2`) against `16K` (`cache 3072`, `n=1`) changes two variables simultaneously and lacks a controlled `8K + cache 3072` baseline (`UNVERIFIED`). Whether `16K + cache 3584` fits without error was not tested.
- **Uncompleted M1c (`-ncmoe 39..24`, `-r 5`):** The full controlled sweep reached `N=48..40` before cancellation; `N=28` and `N=26` were measured separately in `M1d` (`n=3` each).
- **Uncompleted M1f (`llama-perplexity`):** Objective perplexity on a fixed public corpus (`IQ3_XXS` vs `Q3_K_M`, and vs non-abliterated `IQ3_XXS`) was not measured (`NOT VERIFIED`).

## 2. Metric and Causal Constraints

- **Cliff attribution (`M1d`):** `typeperf` per-process `Shared Usage` at `-ncmoe 26` (`M1d`) stayed at baseline (`90.0 MiB`) while `Dedicated Usage` reached `5768.8 MiB` and `pp512` reached `118.0-169.3 tok/s`. Thus, the earlier `46.59 tok/s` Session 1 drop at `N=26` is classified strictly as **`cause unconfirmed`**.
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
