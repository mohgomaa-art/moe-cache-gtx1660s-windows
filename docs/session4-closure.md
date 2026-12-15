# Session 4 Empirical Closure (`v0.3.0`, Controlled `n=3`)

All controlled `H1`–`H9` and `S3 DIRECT_IO` measurements in this document were collected after closing background GPU desktop workloads, with `-lv 4 -np 1 --fit off --seed 42 --temp 0.0`, 1 Hz `nvidia-smi dmon -s pucvmet`, per-process Windows `typeperf` GPU memory counters, and graceful `CTRL_C_EVENT` server teardown so every run flushed `llama_moe_cache` hit statistics (`73/73` runs `ok`, `0` failed).

![Figure 9. Cache saturation cliff (4608 MiB) and expert hit-rate replay](../figures/png/f9-cache-saturation-and-replay.png)
![Figure 10. Context isolation, cpu-share PCIe RX, power, and DIRECT_IO](../figures/png/f10-context-share-power-pcie.png)

## 1. Key Findings (`H1`–`H9`, `S3`, and `M1f`)

<!-- BEGIN GENERATED: S4_KEY_FINDINGS -->
<!-- END GENERATED: S4_KEY_FINDINGS -->

## 2. Formal Statistical Comparisons (`benchmarks/processed/s4_comparisons.json`)

<!-- BEGIN GENERATED: S4_COMPARISONS_TABLE -->
<!-- END GENERATED: S4_COMPARISONS_TABLE -->

## 3. Session 4 Condition Summary (`benchmarks/processed/s4_summary.csv`)

<!-- BEGIN GENERATED: S4_SUMMARY_TABLE -->
<!-- END GENERATED: S4_SUMMARY_TABLE -->

## 4. Offline ClassLRU Trace Replay (`H7`, `51,700` Layer Accesses)

Replaying `benchmarks/raw/s4_h7_trace/route.trace` (`51,700` layer access records) with `scripts/trace_replay.py` against upstream `moe_cache_tune_upstream.py` (`--skip-tokens 0` and `--skip-tokens 256`) yields predicted hit rates directly comparable to live `H3` `llama_moe_cache` hit rates:

<!-- BEGIN GENERATED: H7_REPLAY_TABLE -->
<!-- END GENERATED: H7_REPLAY_TABLE -->

## 5. `M1f` Objective Perplexity (`llama-perplexity.exe`, WikiText-2 Test Corpus)

<!-- BEGIN GENERATED: PERPLEXITY_TABLE -->
<!-- END GENERATED: PERPLEXITY_TABLE -->

Notice that `Q3_K_M` and non-abliterated `Qwen3-30B-A3B-Instruct-2507` `IQ3_XXS` comparisons remain `UNVERIFIED` locally because neither weight file is present on `D:\llm\models\`.
