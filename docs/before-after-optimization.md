# Session 3: Before vs After Desktop Optimization (`v0.2.0`)

All numbers in this document are generated from `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json` by `scripts/generate_docs_tables.py`.

## Experimental Isolation Notice

- **Separate experiment (`S3` vs `S1`/`S2`):** Session 3 (`opt_*`) evaluated 2-turn `llama-server` responsiveness and memory footprint on an active desktop workload (`~9.5 GiB` free physical RAM) at `32K` (`32768`) and `64K` (`65536`) contexts, with `n=1` single-trial sweeps and ablations.
- **No dataset pooling:** Session 3 rows live exclusively in `benchmarks/processed/optimization_ab.csv` and are never merged into Session 1/2 `summary.csv`.

![Figure 8. Before vs after desktop optimization](../figures/png/f8-before-after-optimization.png)

## 1. Key Findings (`MEASURED` and `DERIVED`)

<!-- BEGIN GENERATED: OPTIMIZATION_SUMMARY -->
- **Before vs After pinned 32K (`q4_0/q4_0`, desktop load, `n=1`):** `MEASURED (n=1)` disabling Windows direct I/O (`DIRECT_IO=0`, cache `3072 -> 2560 MiB`) raised Turn 1 cold decode from `4.88` to `18.52` tok/s (`DERIVED` `3.80x`) and Turn 2 warm decode from `9.72` to `18.41` tok/s (`DERIVED` `1.89x`), eliminated `8354.19` MiB of `DirectIO` reads, increased free VRAM headroom from `169` to `929` MiB (`+760 MiB`), and lowered system commit from `26.00` to `23.69` GiB. (`DIRECT_IO=1` baseline measured `3.83` / `11.76` tok/s across T1/T2.)
- **Tuned runtime flags (`opt_dio0_32k_q4q4_fastflags`, `n=1`):** `MEASURED (n=1)` with `-b 1024 -ub 512 -tb 12 --prio 2 --poll 100`, Turn 2 decode reached `19.55` tok/s (`T1 16.08` tok/s) with `1008 MiB` free VRAM (`23.40` GiB commit).
- **Low-RAM `-lm mmap` mode (`opt_dio0_noreg_32k_q4q4`, `n=1`):** `MEASURED (n=1)` avoiding duplicate heap buffer copies cut Windows commit charge to `19.54` GiB (`DERIVED` `6.46` GiB lower than Before) and server load time to `8.32 s`, achieving `17.48` / `14.89` tok/s (T1/T2).
- **Higher KV precision and 64K headroom (`n=1`):** `MEASURED (n=1)` `32K q8_0/q8_0` (`cache=2560`) reached `21.98` tok/s Turn 2 decode (`205 MiB` free VRAM); `64K q4_0/q4_0` (`cache=2048`) reached `18.91` tok/s Turn 2 decode with `561 MiB` free VRAM inside `6144 MiB`.
- **Rejected ablations (`MEASURED n=1`):** Setting `--moe-cache-cpu-share 0.0` (`IN_GRAPH` path) slowed model load to `52.46 s` and raised small-batch uploads to `40713.26` MiB (`DERIVED` `7.03x` vs `5789.85` MiB); `q5_0/q4_0` KV triggered a FlashAttention fallback warning (`fa_fallback_warn=1`, Turn 2 `4.21` tok/s); `iq4_nl/iq4_nl` slowed Turn 2 to `3.38` tok/s; `--spec-type ngram-cache --cache-reuse 256` stalled load to `71.15 s` and Turn 1 to `5.79` tok/s.
- **Web UI + `llama-server` host E2E (`benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log`):** `MEASURED (n=1)` `--no-webui` active (`webui_disabled=True`), slot context `32768`, FlashAttention fallback `False`, Turn 1 (`301` tokens) `17.51` tok/s (`pp 4.97` tok/s), and server cancel latency `39.0 ms` (task `327`).
<!-- END GENERATED: OPTIMIZATION_SUMMARY -->

## 2. Full Session 3 Optimization & Ablation Matrix (`optimization_ab.csv`)

<!-- BEGIN GENERATED: OPTIMIZATION_TABLE -->
| Config | Phase | Ctx | KV | Cache (MiB) | Direct IO | Load | Load (s) | T1 pp | T1 tg | T2 pp | T2 tg | Hit (%) | Upload (MiB) | Commit (GiB) | VRAM Free (MiB) | FA Drop |
| :--- | :--- | ---: | :--- | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `opt_32k_q4q4_s95_auto_dio` | `before` | 32768 | `q4_0/q4_0` | 3072 | `on` | `auto` | 21.61 | 5.23 | 4.88 | 4.48 | 9.72 | 73.82 | 6246.35 | 26 | 169 | 0 |
| `opt_32k_q4q4_s95_dio1` | `before` | 32768 | `q4_0/q4_0` | 3072 | `on` | `auto` | 40.01 | 5.27 | 3.83 | 2.57 | 11.76 | 73.82 | 6246.35 | 24.24 | 370 | 0 |
| `opt_8k_q8q8_ref` | `before_diagnostic` | 8192 | `q8_0/q8_0` | 3584 | `unknown` | `auto` | 27.21 | 2.49 | 5.73 | 14.14 | 9.41 | NA | NA | 22.81 | 524 | 0 |
| `opt_dio0_pin_32k_q4q4` | `after` | 32768 | `q4_0/q4_0` | 2560 | `off` | `auto` | 13.74 | 4.98 | 18.52 | 12.02 | 18.41 | 64.23 | 5789.85 | 23.69 | 929 | 0 |
| `opt_dio0_pin_32k_q8q8` | `after` | 32768 | `q8_0/q8_0` | 2560 | `off` | `auto` | 19.12 | 2.52 | 16.08 | 10.47 | 21.98 | 67.83 | 5452.21 | 24.16 | 205 | 0 |
| `opt_dio0_pin_64k_q4q4` | `after` | 65536 | `q4_0/q4_0` | 2048 | `off` | `auto` | 18.68 | 2.52 | 10.85 | 3.84 | 18.91 | 57.87 | 5891.48 | 23.85 | 561 | 0 |
| `opt_dio0_32k_q4q4_fastflags` | `after_default` | 32768 | `q4_0/q4_0` | 2560 | `off` | `auto` | 18.32 | 2.52 | 16.08 | 12.17 | 19.55 | 64.23 | 5789.85 | 23.4 | 1008 | 0 |
| `opt_dio0_noreg_32k_q4q4` | `after_low_ram` | 32768 | `q4_0/q4_0` | 2560 | `off` | `mmap` | 8.32 | 3.43 | 17.48 | 2.19 | 14.89 | 64.23 | 5789.85 | 19.54 | 886 | 0 |
| `opt_32k_iq4nl_s95` | `rejected_ablation` | 32768 | `iq4_nl/iq4_nl` | 3072 | `unknown` | `auto` | NA | 4.31 | 7.3 | 12.61 | 3.38 | NA | NA | NA | NA | 0 |
| `opt_32k_q5q4_s95` | `rejected_ablation` | 32768 | `q5_0/q4_0` | 3072 | `unknown` | `auto` | 37.98 | 4.16 | 8.14 | 10.57 | 4.21 | NA | NA | 22.82 | 499 | 1 |
| `opt_dio0_32k_q4q4_ngram_reuse` | `rejected_ablation` | 32768 | `q4_0/q4_0` | 2560 | `off` | `auto` | 71.15 | 2.54 | 5.79 | 13.34 | 13.18 | 68.61 | 4788.98 | 23.68 | 887 | 0 |
| `opt_dio0_s00_32k_q4q4` | `rejected_ablation` | 32768 | `q4_0/q4_0` | 2560 | `off` | `auto` | 52.46 | 2.52 | 12.78 | 11.42 | 15.78 | 78.09 | 40713.26 | 23.3 | 973 | 0 |
<!-- END GENERATED: OPTIMIZATION_TABLE -->

## 3. Live Web UI + `llama-server` Host Verification

<!-- BEGIN GENERATED: UI_E2E_VERIFICATION -->
| Verification Field | Measured Value | Source |
| :--- | :--- | :--- |
| Active `llama-server` slot context | `32768` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Built-in upstream web UI disabled (`--no-webui`) | `True` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| FlashAttention fallback warning | `False` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Live Turn 1 prefill / decode (`301` tokens) | `4.97` / `17.51` tok/s | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Slot cancellation latency (task `327`) | `39.0 ms` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
<!-- END GENERATED: UI_E2E_VERIFICATION -->

## 4. Kept Parameters vs Rejected Ablations

- **Kept (`DIRECT_IO=0`, cache `2560 MiB` at `32K`, `2048 MiB` at `64K`):** Eliminated Windows unbuffered direct-I/O stalls seen on cold auto-DIO baseline while preserving dedicated VRAM headroom under active WDDM desktop load (see Section 1 generated metrics and Table 2).
- **Low-RAM `mmap` option (`-lm mmap`):** Preserved as an explicit profile when physical free RAM is constrained, reducing Windows system commit and server startup latency while keeping warm decode responsive.
- **Rejected cleanly by ablation (`n=1`):** `--moe-cache-cpu-share 0.0` (excessive `IN_GRAPH` upload churn), asymmetric `q5_0/q4_0` KV (triggered FlashAttention fallback), `iq4_nl/iq4_nl` KV, and `--spec-type ngram-cache --cache-reuse 256` (slowed load and degraded Turn 1).
