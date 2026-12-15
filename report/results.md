# Results

All values in this file are generated directly from `benchmarks/processed/summary.csv`, `benchmarks/processed/runs.csv`, and `benchmarks/processed/prompts.csv` by `scripts/generate_docs_tables.py`.

## 1. Summary Table Across All Configurations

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

## 2. Session 1 vs Session 2 Discrepancy Audit (>20% Flag)

Per study verification rules, any >20% divergence between earlier Session 1 observations and controlled Session 2 measurements is flagged explicitly below:

<!-- BEGIN GENERATED: DISCREPANCY_TABLE -->
| Quantity | Session 1 (`prior_bench_ncmoe_26`) | Session 2 (`cliff_ncmoe_26`) | Relative Diff | Interpretation |
| :--- | ---: | ---: | ---: | :--- |
| Prefill `pp512` at `-ncmoe 26` | 46.59 +/- 3.12 tok/s (`r=3`) | 135.32 +/- 29.42 tok/s (`n=3`) | +190.5% | Exceeds 20% cross-check flag; not a parser bug — Session 1 ran after other GPU allocations (`GPU_before` 436–639 MiB), whereas Session 2 idle VRAM headroom accommodated `5919 MiB` (`48 MiB` free) with `Shared GPU` flat at `90.0 MiB`. |
<!-- END GENERATED: DISCREPANCY_TABLE -->

## 3. Per-Prompt Latency Breakdown (`prompts.csv`)

Token-level prefill (`pp`) and decode (`tg`) speeds recorded per prompt turn across `M1e` and `S1` server logs:

<!-- BEGIN GENERATED: PROMPTS_TABLE -->
| Config | Run | Prompt # | Task ID | Prompt Tokens | pp (tok/s) | Gen Tokens | tg (tok/s) | Mode |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `m1e_cold_cache_3584_8k` | 1 | 1 | 0 | 48 | 5.61 | 472 | 25.48 | `cold` |
| `m1e_cold_cache_3584_8k` | 2 | 1 | 0 | 48 | 1.32 | 472 | 22.75 | `cold` |
| `m1e_cold_cache_3584_8k` | 3 | 1 | 0 | 48 | 6.83 | 472 | 27.32 | `cold` |
| `m1e_cold_cpu_moe_8k` | 1 | 1 | 0 | 48 | 15.28 | 512 | 11.36 | `cold` |
| `m1e_cold_cpu_moe_8k` | 2 | 1 | 0 | 48 | 6.51 | 512 | 10.27 | `cold` |
| `m1e_cold_cpu_moe_8k` | 3 | 1 | 0 | 48 | 1.61 | 512 | 10.09 | `cold` |
| `m1e_warm_cache_3584_8k` | 1 | 1 | 0 | 47 | 59.35 | 471 | 33.30 | `warm` |
| `m1e_warm_cache_3584_8k` | 2 | 1 | 0 | 47 | 58.30 | 471 | 31.88 | `warm` |
| `m1e_warm_cache_3584_8k` | 3 | 1 | 0 | 47 | 62.93 | 471 | 33.47 | `warm` |
| `m1e_warm_cpu_moe_8k` | 1 | 1 | 0 | 47 | 47.83 | 512 | 11.64 | `warm` |
| `m1e_warm_cpu_moe_8k` | 2 | 1 | 0 | 47 | 44.53 | 512 | 11.86 | `warm` |
| `m1e_warm_cpu_moe_8k` | 3 | 1 | 0 | 47 | 44.32 | 512 | 11.32 | `warm` |
| `prior_server_cache_1536_8k` | 1 | 1 | 0 | 48 | 12.44 | 483 | 23.60 | `warm` |
| `prior_server_cache_1536_8k` | 1 | 2 | 484 | 33 | 15.41 | 512 | 27.59 | `warm` |
| `prior_server_cache_1536_8k` | 1 | 3 | 997 | 23 | 18.85 | 512 | 23.32 | `warm` |
| `prior_server_cache_1536_8k` | 1 | 4 | 1510 | 20 | 33.64 | 33 | 16.12 | `warm` |
| `prior_server_cache_1536_8k` | 1 | 5 | 1544 | 3145 | 115.84 | 512 | 21.84 | `warm` |
| `prior_server_cache_3072_16k` | 1 | 1 | 0 | 48 | 2.20 | 498 | 23.82 | `warm` |
| `prior_server_cache_3072_16k` | 1 | 2 | 499 | 33 | 13.09 | 512 | 31.17 | `warm` |
| `prior_server_cache_3072_16k` | 1 | 3 | 1012 | 23 | 17.29 | 512 | 26.90 | `warm` |
| `prior_server_cache_3072_16k` | 1 | 4 | 1525 | 20 | 38.91 | 33 | 17.13 | `warm` |
| `prior_server_cache_3072_16k` | 1 | 5 | 1559 | 3145 | 113.35 | 512 | 26.19 | `warm` |
| `prior_server_cache_3584_8k` | 1 | 1 | 0 | 48 | 10.42 | 472 | 29.94 | `warm` |
| `prior_server_cache_3584_8k` | 1 | 2 | 473 | 33 | 14.31 | 512 | 31.99 | `warm` |
| `prior_server_cache_3584_8k` | 1 | 3 | 986 | 23 | 20.00 | 512 | 28.92 | `warm` |
| `prior_server_cache_3584_8k` | 1 | 4 | 1499 | 20 | 43.01 | 33 | 18.63 | `warm` |
| `prior_server_cache_3584_8k` | 1 | 5 | 1533 | 3145 | 115.68 | 512 | 25.59 | `warm` |
| `prior_server_cache_3584_8k` | 2 | 1 | 0 | 48 | 21.45 | 472 | 30.47 | `warm` |
| `prior_server_cache_3584_8k` | 2 | 2 | 473 | 33 | 20.36 | 512 | 32.27 | `warm` |
| `prior_server_cache_3584_8k` | 2 | 3 | 986 | 23 | 23.83 | 512 | 28.94 | `warm` |
| `prior_server_cache_3584_8k` | 2 | 4 | 1499 | 20 | 41.39 | 33 | 18.58 | `warm` |
| `prior_server_cache_3584_8k` | 2 | 5 | 1533 | 3145 | 118.83 | 512 | 27.79 | `warm` |
| `prior_server_cpu_moe_8k` | 1 | 1 | 0 | 48 | 0.44 | 512 | 8.03 | `cold` |
| `prior_server_cpu_moe_8k` | 1 | 2 | 513 | 33 | 5.97 | 512 | 10.16 | `warm` |
| `prior_server_cpu_moe_8k` | 1 | 3 | 1026 | 23 | 8.94 | 512 | 10.33 | `warm` |
| `prior_server_cpu_moe_8k` | 1 | 4 | 1539 | 20 | 13.27 | 32 | 5.69 | `warm` |
| `prior_server_cpu_moe_8k` | 1 | 5 | 1572 | 3145 | 109.61 | 512 | 11.65 | `warm` |
| `prior_server_ncmoe_32_8k` | 1 | 1 | 0 | 48 | 6.98 | 493 | 15.23 | `warm` |
| `prior_server_ncmoe_32_8k` | 1 | 2 | 494 | 33 | 12.21 | 512 | 15.63 | `warm` |
| `prior_server_ncmoe_32_8k` | 1 | 3 | 1007 | 23 | 8.83 | 512 | 15.72 | `warm` |
| `prior_server_ncmoe_32_8k` | 1 | 4 | 1520 | 20 | 29.08 | 32 | 15.40 | `warm` |
| `prior_server_ncmoe_32_8k` | 1 | 5 | 1553 | 3145 | 129.56 | 512 | 16.09 | `warm` |
<!-- END GENERATED: PROMPTS_TABLE -->

## 4. Session 3: Before vs After Desktop Optimization (`v0.2.0`, `n=1`)

All metrics below originate exclusively from `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json` (kept separate from Session 1/2 controlled runs; see [`../docs/before-after-optimization.md`](../docs/before-after-optimization.md)).

<!-- BEGIN GENERATED: OPTIMIZATION_SUMMARY -->
- **Before vs After pinned 32K (`q4_0/q4_0`, desktop load, `n=1`):** `MEASURED (n=1)` disabling Windows direct I/O (`DIRECT_IO=0`, cache `3072 -> 2560 MiB`) raised Turn 1 cold decode from `4.88` to `18.52` tok/s (`DERIVED` `3.80x`) and Turn 2 warm decode from `9.72` to `18.41` tok/s (`DERIVED` `1.89x`), eliminated `8354.19` MiB of `DirectIO` reads, increased free VRAM headroom from `169` to `929` MiB (`+760 MiB`), and lowered system commit from `26.00` to `23.69` GiB. (`DIRECT_IO=1` baseline measured `3.83` / `11.76` tok/s across T1/T2.)
- **Tuned runtime flags (`opt_dio0_32k_q4q4_fastflags`, `n=1`):** `MEASURED (n=1)` with `-b 1024 -ub 512 -tb 12 --prio 2 --poll 100`, Turn 2 decode reached `19.55` tok/s (`T1 16.08` tok/s) with `1008 MiB` free VRAM (`23.40` GiB commit).
- **Low-RAM `-lm mmap` mode (`opt_dio0_noreg_32k_q4q4`, `n=1`):** `MEASURED (n=1)` avoiding duplicate heap buffer copies cut Windows commit charge to `19.54` GiB (`DERIVED` `6.46` GiB lower than Before) and server load time to `8.32 s`, achieving `17.48` / `14.89` tok/s (T1/T2).
- **Higher KV precision and 64K headroom (`n=1`):** `MEASURED (n=1)` `32K q8_0/q8_0` (`cache=2560`) reached `21.98` tok/s Turn 2 decode (`205 MiB` free VRAM); `64K q4_0/q4_0` (`cache=2048`) reached `18.91` tok/s Turn 2 decode with `561 MiB` free VRAM inside `6144 MiB`.
- **Rejected ablations (`MEASURED n=1`):** Setting `--moe-cache-cpu-share 0.0` (`IN_GRAPH` path) slowed model load to `52.46 s` and raised small-batch uploads to `40713.26` MiB (`DERIVED` `7.03x` vs `5789.85` MiB); `q5_0/q4_0` KV triggered a FlashAttention fallback warning (`fa_fallback_warn=1`, Turn 2 `4.21` tok/s); `iq4_nl/iq4_nl` slowed Turn 2 to `3.38` tok/s; `--spec-type ngram-cache --cache-reuse 256` stalled load to `71.15 s` and Turn 1 to `5.79` tok/s.
- **Web UI + `llama-server` host E2E (`benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log`):** `MEASURED (n=1)` `--no-webui` active (`webui_disabled=True`), slot context `32768`, FlashAttention fallback `False`, Turn 1 (`301` tokens) `17.51` tok/s (`pp 4.97` tok/s), and server cancel latency `39.0 ms` (task `327`).
<!-- END GENERATED: OPTIMIZATION_SUMMARY -->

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

### UI + `llama-server` Host Verification

<!-- BEGIN GENERATED: UI_E2E_VERIFICATION -->
| Verification Field | Measured Value | Source |
| :--- | :--- | :--- |
| Active `llama-server` slot context | `32768` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Built-in upstream web UI disabled (`--no-webui`) | `True` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| FlashAttention fallback warning | `False` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Live Turn 1 prefill / decode (`301` tokens) | `4.97` / `17.51` tok/s | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
| Slot cancellation latency (task `327`) | `39.0 ms` | `benchmarks/raw/opt_ui_cancel_32k_q4/run-1/server_stderr.log` |
<!-- END GENERATED: UI_E2E_VERIFICATION -->

## 5. Session 4 Controlled Empirical Closure (`v0.3.0`, `n=3`)

All values below originate from `benchmarks/processed/{s4_summary.csv,s4_comparisons.json,h7_trace_replay.csv,perplexity.csv}` (isolated controlled trials, `n=3` per condition except `H7` `n=1` trace capture and `M1f` `20`-chunk WikiText-2 run; see [`../docs/session4-closure.md`](../docs/session4-closure.md)).

### 5.1 Formal Comparisons (`s4_comparisons.json`)

<!-- BEGIN GENERATED: S4_COMPARISONS_TABLE -->
<!-- END GENERATED: S4_COMPARISONS_TABLE -->

### 5.2 Condition Summary (`s4_summary.csv`)

<!-- BEGIN GENERATED: S4_SUMMARY_TABLE -->
<!-- END GENERATED: S4_SUMMARY_TABLE -->

### 5.3 Offline Trace Replay (`h7_trace_replay.csv`) and `M1f` Perplexity (`perplexity.csv`)

<!-- BEGIN GENERATED: H7_REPLAY_TABLE -->
<!-- END GENERATED: H7_REPLAY_TABLE -->

<!-- BEGIN GENERATED: PERPLEXITY_TABLE -->
<!-- END GENERATED: PERPLEXITY_TABLE -->
