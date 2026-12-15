# Benchmarks Audit Manifest (M0)

Audit date: 2026-12-15
Work directory audited: `D:\llm\` (read-only audit)
Subject model: `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf`
Hardware / Build: Intel Core i5-11400F, 2x8 GB DDR4-3200 dual channel, NVIDIA GeForce GTX 1660 SUPER 6 GB (driver 610.88), Windows 11, `llama.cpp` `b13269` (`win-cuda-12.4-x64`).

---

## 1. Existing Artifact Inventory (`D:\llm\`)

Note: Prebuilt CUDA/llama.cpp executables and DLLs in `D:\llm\bin\` are excluded from redistribution per repository policy (hash/size of model and text artifacts recorded below; upstream build release is `b13269`).

| File | Bytes | SHA-256 | What It Proves | Run Assignment | Available Runs (`n`) |
| :--- | ---: | :--- | :--- | :--- | ---: |
| `models\Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf` | 11,849,327,552 | `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e` | Exact quantized weight file on disk matches HF LFS digest | All prior runs | N/A |
| `bench_sweep.ps1` | 2,047 | `53ce8bda6fc9189d063e96ce15adad72a3033df302d2cb6ba5907d9b15a3c27f` | Exact `llama-bench.exe` CLI parameters used in prior sweep | Sweeps 1 and 2 | N/A |
| `fast_dl.py` | 4,886 | `d87ac44faf77787a4371b6f19c871f0231dfc495eb9cded7b31deab2f1aab179` | Downloader script (not an experimental benchmark) | Setup | N/A |
| `quality_suite.py` | 3,250 | `2cefb29c536833819c43b5230bab050630d9004ab75fa75295e25b81c7c94595` | 5-prompt `temp=0.0`, `max_tokens=512` workload (`seed` omitted in initial script) | Server Runs 1, 4, 5, 6, 7, 8 | N/A |
| `run_phase1_test.ps1` | 3,005 | `36a6bff3a53b5cbea16fa3f802640b3acde40b7ea87946552d37b6cebebe44c1` | Harness invoking `llama-server.exe` + `quality_suite.py` | Server Runs 1, 4, 5, 6, 7 | N/A |
| `run_server.ps1` | 1,457 | `639210d557793e9ce1e41cf6d31d53dc6414396d23414d678ea6b05e747a5575` | Production server launcher updated before Run 8 | Server Run 8 | N/A |
| `logs\phase1_cpumoe_stderr.log` | 12,078 | `85a706a4939315c4b7c517125832e329c50ebea9009a89962877726d172f4b66` | `llama-server` slot timing (`pp`, `tg`) for 5 prompts at `--cpu-moe`, `8K` | Run 1 (`00:24:14–00:31:50`) | `n=1` |
| `logs\phase1_cpumoe_stdout.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Empty (`0` bytes); launcher stdout was not saved here | Run 1 | 0 |
| `logs\bench_sweep_20261215_003227.txt` | 13,190 | `f750045a339935c94461896017a3ea931c66fddab3b6ec503859e067b0f629f3` | `llama-bench` `-r 3` `mean +/- sd` for `-ncmoe 48,40,38,36,34,32,30` | Run 2 (`00:32:27–00:41:23`) | `r=3` |
| `logs\bench_sweep_20261215_004148.txt` | 5,734 | `cfb1847a0a751c5936abf99b3ccd29276d09e3926a19735d0d7c4bb66af75bca` | `llama-bench` `-r 3` `mean +/- sd` for `-ncmoe 28,26,24` (`pp512` drop at 26) | Run 3 (`00:41:48–00:46:04`) | `r=3` |
| `logs\phase2_ncmoe32_stderr.log` | 10,383 | `70b6581e52e9a1eb999c71456a6f93dd0568098e17a3870236ef5f4ef592ef53` | `llama-server` slot timing for `-ncmoe 32`, `8K` | Run 4 (`00:46:19–00:49:17`) | `n=1` |
| `logs\phase2_ncmoe32_stdout.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Empty (`0` bytes) | Run 4 | 0 |
| `logs\phase3_cache1536_s95_stderr.log` | 9,204 | `0d830d19102763368a9b059132d5bee97dda06d2fc756ad297eb865d98957b76` | `llama-server` slot timing + Windows `pin:` line for `--moe-cache-mib 1536`, `8K` | Run 5 (`00:49:28–00:51:49`) | `n=1` |
| `logs\phase3_cache1536_s95_stdout.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Empty (`0` bytes) | Run 5 | 0 |
| `logs\phase3_cache3584_s95_stderr.log` | 8,677 | `cdc625c793933b981fc632b4215d7ac54df6166f2337cd88c01be5478f554963` | `llama-server` slot timing + `pin:` line for `--moe-cache-mib 3584`, `8K` | Run 6 (`00:52:12–00:54:10`) | `n=1` (1 of 2) |
| `logs\phase3_cache3584_s95_stdout.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Empty (`0` bytes) | Run 6 | 0 |
| `logs\phase3_ctx16k_c3072_s95_stderr.log` | 8,794 | `55753ef7c01fa00050f1149f13ff6bd00a48c8fb56097fefc12e241972227c9a` | `llama-server` slot timing + `pin:` line for `-c 16384 --moe-cache-mib 3072` | Run 7 (`00:54:25–00:57:22`) | `n=1` |
| `logs\phase3_ctx16k_c3072_s95_stdout.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | Empty (`0` bytes) | Run 7 | 0 |
| `logs\final_launcher_stderr.log` | 8,570 | `bb93c0239acad72f02f67e3609f33b5df66681827e93cd2ca7b4563e901e1cee` | `llama-server` slot timing + `pin:` line for `run_server.ps1` (`cache 3584`, `8K`) | Run 8 (`00:57:48–00:59:34`) | `n=1` (2 of 2) |
| `logs\final_launcher_stdout.log` | 440 | `2b50e7a22208470879bb6a5e2835d908614372755e73c1356b95d1b0188c5b0b` | `run_server.ps1` header output (pre-launch Free RAM, pre-launch `nvidia-smi`, CLI args) | Run 8 | `n=1` |
| `logs\quality_results.json` | 11,318 | `5ff43fdc607e1fc70de63ad087fe8b8726567a6756be40e5dc9478b4486c235c` | Full JSON responses for Run 8 only (earlier runs were overwritten by this fixed output filename) | Run 8 | `n=1` |
| `logs\ablit_stderr.log` | 3,149 | `3e8f67502d56ebb1d43e33ea144242819291dd52d47737b27e1b90f66d08116a` | Excluded non-refusal check (must not be published per M1g) | Run 9 (`00:59:54–01:00:20`) | Excluded |
| `logs\ablit_stdout.log` | 440 | `d9e90afc13e501b5d11c6f0750b8d9707258a545ce2e92e9e96481208fc3cdc0` | Excluded non-refusal check (must not be published per M1g) | Run 9 | Excluded |
| `logs\abliterated_check.json` | 1,101 | `00f5e9332de97070cd67e275c14706afd55fb6f6a151f33c7daba8b705c7d880` | Excluded non-refusal check (must not be published per M1g) | Run 9 | Excluded |
| `logs\ui_llama_server.log` | 725 | `4c90c5052a9f007edbed85ed1910ca511be0986d41df993c6a0ce5a50e4ae680` | UI lifecycle verification log (not an experiment benchmark) | Run 10 (`01:12:08`) | Excluded |

---

## 2. Reconstructed Chronological Run History (2026-12-15, local UTC+02:00)

1. `00:24:14–00:31:50` — Run 1 (`phase1_cpumoe`): `llama-server` baseline (`--cpu-moe`, `8K`, `q8_0` KV) executing `quality_suite.py` (`n=1`). Prompt 1 (`en_math`) ran cold (`0.44 tok/s` prefill, `8.03 tok/s` decode).
2. `00:32:27–00:41:23` — Run 2 (`bench_sweep_20261215_003227.txt`): `llama-bench` `-ncmoe` `48,40,38,36,34,32,30` (`-r 3`, `pp512`/`tg128`).
3. `00:41:48–00:46:04` — Run 3 (`bench_sweep_20261215_004148.txt`): `llama-bench` `-ncmoe` `28,26,24` (`-r 3`, `pp512`/`tg128`). `pp512` fell from `117.55` at `28` to `46.59` at `26` and `48.00` at `24`.
4. `00:46:19–00:49:17` — Run 4 (`phase2_ncmoe32`): `llama-server` with static `-ncmoe 32`, `8K` (`n=1`).
5. `00:49:28–00:51:49` — Run 5 (`phase3_cache1536_s95`): `llama-server` with `--cpu-moe --moe-cache-mib 1536 --moe-cache-cpu-share 0.95`, `8K` (`n=1`).
6. `00:52:12–00:54:10` — Run 6 (`phase3_cache3584_s95`): `llama-server` with `--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95`, `8K` (`n=1`).
7. `00:54:25–00:57:22` — Run 7 (`phase3_ctx16k_c3072_s95`): `llama-server` with `-c 16384 --cpu-moe --moe-cache-mib 3072 --moe-cache-cpu-share 0.95` (`n=1`).
8. `00:57:48–00:59:34` — Run 8 (`final_launcher`): `run_server.ps1` verification at `8K` + `cache 3584` + `share 0.95` (`n=1`), overwriting `quality_results.json`.
9. `00:59:54–01:00:20` — Run 9 (`ablit_*`): Prompt test excluded per M1g.
10. `01:12:08` — Run 10 (`ui_llama_server.log`): Browser chat UI verification artifact.

---

## 3. Audit Gap List (`walkthrough.md` Claims Lacking Sufficient Raw Evidence)

1. **Insufficient sample size (`n < 3` / `n < 5`) across all server configurations:**
   - `--cpu-moe` (`n=1`), `-ncmoe 32` (`n=1`), `cache 1536` (`n=1`), `cache 3584` (`n=2` with distinct wrappers), and `16K + cache 3072` (`n=1`).
   - Completely unmeasured cache points needed for M1a/M1b: `cache 1024`, `cache 2048`, `cache 2560`, and `8K + cache 3072`.
2. **`llama-bench` sample depth & missing intermediate values (`M1c`):**
   - Existing sweeps used `-r 3` (`3` repeats, aggregated only as `mean +/- sd`) and skipped odd/even points `-ncmoe 46, 44, 42` as well as full range `48..24`. Individual trial data was not saved (`-o jsonl` not used).
3. **Missing raw GPU VRAM, FreeRAM, PageFile, GPU Temperature, and Wall-Clock logs in `D:\llm\logs\`:**
   - `run_phase1_test.ps1` printed pre/post telemetry (`FreeRAM`, `nvidia-smi`, `PageFileUsage`) to transient console stdout only, leaving empty `*_stdout.log` files (`0` bytes) on disk for Runs 1, 4, 5, 6, and 7.
   - `walkthrough.md` cites `~4,700 MiB est.` (`-ncmoe 32`), `~5,141 MiB est.` (`-ncmoe 30`), `3,243 MiB`, `5,038 MiB`, `3,025 MiB`, `5,111 MiB`, `4,990-5,025 MiB`, `PageFile` deltas, `tg_3s=35.51`, and wall times (`7m41s`, `3m01s`, `2m23s`, `2m00s`, `2m59s`, `1m47s`), none of which currently reside inside persistent files in `D:\llm\logs\`.
4. **Unverified causal attribution for the `-ncmoe 26` cliff (`M1d`):**
   - `walkthrough.md` labels `-ncmoe 26` (`pp512 46.59`) a `"Silent WDDM shared-RAM VRAM spill cliff"` and claims `"zero WDDM spill"` elsewhere without per-process `\GPU Process Memory(*)\Dedicated Usage` or `\GPU Process Memory(*)\Shared Usage` counter recordings.
5. **Confounded `16K` vs `8K` comparison (`M1b`):**
   - Run 7 changed both context (`8192 -> 16384`) and MoE cache (`3584 -> 3072`) simultaneously, preventing causal isolation of context length.
6. **Uncontrolled cold-vs-warm measurement (`M1e`):**
   - Only one accidental cold observation existed (Run 1, prompt 1 `0.44 tok/s` prefill). No controlled `n >= 3` cold-start vs warmed-server protocol was recorded.
7. **Incomplete range summary & missing seed (`M1`):**
   - `walkthrough.md` cited `"27.8-32.3 tok/s"` vs `"15.2-16.1"` while `cache 3584` actually ranged `18.58-32.27 tok/s` (dropping `strict_format` on `final_launcher`), and `cache 1536` actually ranged `16.12-27.59 tok/s` (claiming `"21.84-27.59"`).
   - `quality_suite.py` omitted `"seed"` in request payloads.
8. **Missing quantitative perplexity benchmark (`M1f`):**
   - `walkthrough.md` contained no `llama-perplexity` comparison on a fixed public text corpus (`IQ3_XXS` vs `Q3_K_M`, or non-abliterated `IQ3_XXS`).
   - Exact observed Arabic medical lexical artifacts (`تهابض نسيجي`, `خلايا مغصية`) and the Python docstring slip (`[1, 1, 1, 1] -> 1`) exist in `quality_results.json` for Run 8 only (needs archival under M1g/limitations without generalization).
9. **Excluded refusal prompt artifacts (`M1g`) and editorial compliance:**
   - Run 9 (`ablit_*`, `abliterated_check.json`) must be excluded from published data.
   - `walkthrough.md` includes non-allowed wording (`"Uncensored"`) and emoji markers, which must not carry over to the repository.

---

---

---

---

---

## 4. Repository `benchmarks/raw/` Inventory (M1 Controlled + M0 Scrubbed Prior Logs)

Note on M1 scope: Controlled M1d (`cliff_ncmoe_28`, `cliff_ncmoe_26`, `n=3`), M1e (`cold` vs `warm`, `n=3`), and M1c partial (`bench_ncmoe_48` through `bench_ncmoe_40`, `r=5`) completed before the user directed stopping further benchmarking (`stop benshmarking we have already enough to note`). Remaining planned runs (M1a `n=5` server matrix, M1b isolated `8K` vs `16K` at `cache 3072`, remaining M1c points `39..24`, and M1f `llama-perplexity`) were not executed and remain unmeasured or `n=1`/`n=2` from Session 1 exploratory logs.

Note on Session 3 (`v0.2.0` Optimization Before/After Extension): `12` complete two-turn desktop-load optimization benchmarks (`~9.5 GiB` free physical RAM) plus `1` post-optimization live UI cancellation verification log (`opt_ui_cancel_32k_q4`) are stored under `benchmarks/raw/opt_*/run-1/` and extracted strictly separately into `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json`.

Note on Session 4 (`v0.3.0` Controlled H1-H9 Closure + M1f Perplexity): `73` controlled GPU benchmark runs across `25` conditions (`s4_*`, with graceful `CTRL_C_EVENT` cache-stats logging, `1 Hz nvidia-smi dmon` power/PCIe counters, and filtered process-scoped `typeperf_proc.csv`) plus `1` `llama-perplexity` baseline (`perplexity_ablit_iq3_xxs`) are archived separately and extracted into `benchmarks/processed/s4_runs.csv`, `s4_summary.csv`, `s4_comparisons.json`, `h7_trace_replay.csv`, and `perplexity.csv`.

Expected `benchmarks/processed/runs.csv` total rows: `79` across `30` series. Expected `benchmarks/processed/optimization_ab.csv` rows: `12`. Expected `benchmarks/processed/s4_runs.csv` rows: `73` across `25` configs. Expected `benchmarks/processed/perplexity.csv` rows: `1`.

### 4.1 Series Row Contract

| Config | Raw Source Directory | Expected Rows in `runs.csv` | Session / Replicates |
| :--- | :--- | ---: | :--- |
| `bench_ncmoe_40` | `benchmarks/raw/bench_ncmoe_40/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_41` | `benchmarks/raw/bench_ncmoe_41/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_42` | `benchmarks/raw/bench_ncmoe_42/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_43` | `benchmarks/raw/bench_ncmoe_43/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_44` | `benchmarks/raw/bench_ncmoe_44/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_45` | `benchmarks/raw/bench_ncmoe_45/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_46` | `benchmarks/raw/bench_ncmoe_46/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_47` | `benchmarks/raw/bench_ncmoe_47/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `bench_ncmoe_48` | `benchmarks/raw/bench_ncmoe_48/run-1/` | 5 | Session 2 controlled (`r=5` repeats) |
| `cliff_ncmoe_26` | `benchmarks/raw/cliff_ncmoe_26/run-1..3/` | 3 | Session 2 controlled (`n=3` runs with 1 Hz `typeperf`) |
| `cliff_ncmoe_28` | `benchmarks/raw/cliff_ncmoe_28/run-1..3/` | 3 | Session 2 controlled (`n=3` runs with 1 Hz `typeperf`) |
| `m1e_cold_cache_3584_8k` | `benchmarks/raw/m1e_cold_cache_3584_8k/run-1..3/` | 3 | Session 2 controlled (`n=3` server restarts) |
| `m1e_cold_cpu_moe_8k` | `benchmarks/raw/m1e_cold_cpu_moe_8k/run-1..3/` | 3 | Session 2 controlled (`n=3` server restarts) |
| `m1e_warm_cache_3584_8k` | `benchmarks/raw/m1e_warm_cache_3584_8k/run-1..3/` | 3 | Session 2 controlled (`n=3` server restarts) |
| `m1e_warm_cpu_moe_8k` | `benchmarks/raw/m1e_warm_cpu_moe_8k/run-1..3/` | 3 | Session 2 controlled (`n=3` server restarts) |
| `prior_bench_ncmoe_24` | `benchmarks/raw/prior_bench_sweep_28_24/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_26` | `benchmarks/raw/prior_bench_sweep_28_24/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_28` | `benchmarks/raw/prior_bench_sweep_28_24/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_30` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_32` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_34` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_36` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_38` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_40` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_bench_ncmoe_48` | `benchmarks/raw/prior_bench_sweep_48_30/run-1/` | 1 | Session 1 exploratory (`r=3` aggregated summary row) |
| `prior_server_cache_1536_8k` | `benchmarks/raw/prior_server_cache_1536_8k/` | 1 | Session 1 exploratory (`n=1` server log) |
| `prior_server_cache_3072_16k` | `benchmarks/raw/prior_server_cache_3072_16k/` | 1 | Session 1 exploratory (`n=1` server log) |
| `prior_server_cache_3584_8k` | `benchmarks/raw/prior_server_cache_3584_8k/` | 2 | Session 1 exploratory (`n=2` server log) |
| `prior_server_cpu_moe_8k` | `benchmarks/raw/prior_server_cpu_moe_8k/` | 1 | Session 1 exploratory (`n=1` server log) |
| `prior_server_ncmoe_32_8k` | `benchmarks/raw/prior_server_ncmoe_32_8k/` | 1 | Session 1 exploratory (`n=1` server log) |

### 4.2 Complete `benchmarks/raw/` File Checksums

| Relative Path (`benchmarks/raw/`) | Bytes | SHA-256 |
| :--- | ---: | :--- |
| `bench_ncmoe_40/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_40/run-1/bench_stdout.jsonl` | 2375 | `4051778fea917bf56131f9b421d2571bc22cc4295eefee08aa75d340573582eb` |
| `bench_ncmoe_40/run-1/metrics.json` | 1091 | `7d35bedd10c1009f287f1b01b71ea5f1846112e036f6fcbecd607acaad515502` |
| `bench_ncmoe_41/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_41/run-1/bench_stdout.jsonl` | 2373 | `ba9604dfb0bbd800de2e13afcb63ae519c51b1897f6dc50c8f93937aaef9958d` |
| `bench_ncmoe_41/run-1/metrics.json` | 1091 | `b41eed515464074956f40d2a7445d51807a1f0d3ee00de991a2577114223aa48` |
| `bench_ncmoe_42/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_42/run-1/bench_stdout.jsonl` | 2375 | `1349fffc5b4e744e756ecdbf5bf0df4b700043e7be714e2130a3faab77ccade2` |
| `bench_ncmoe_42/run-1/metrics.json` | 1091 | `82b43829a08bd4f9f5811e57ce13e42645ad9e66c612b91d5ee2bdbb880f4eff` |
| `bench_ncmoe_43/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_43/run-1/bench_stdout.jsonl` | 2370 | `15d938d5b64de1c11013a865e17333a8ebe6988dbfb499be856d3fe8bec3400e` |
| `bench_ncmoe_43/run-1/metrics.json` | 1090 | `a421615d59694e99a144f62cec7b2fe440493b55d929354fbbb5416270824481` |
| `bench_ncmoe_44/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_44/run-1/bench_stdout.jsonl` | 2370 | `ad0e0fb3a1cf1dd2302a4827bb042b613b9eca8ba8cb1d1cda7480d67df03d27` |
| `bench_ncmoe_44/run-1/metrics.json` | 1089 | `a480a4705fb6b2548c02372aae777286994fea1ab9b6be6e4957fea307cffbfb` |
| `bench_ncmoe_45/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_45/run-1/bench_stdout.jsonl` | 2371 | `1c9276a126da239b9f907cc3cc5dd738fbcfcaf3797f97cd7d428594736211fd` |
| `bench_ncmoe_45/run-1/metrics.json` | 1089 | `2f466427d2f46453b66a39912b472fa0eafb73de7ab46d13bd8d5629db3c3f7e` |
| `bench_ncmoe_46/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_46/run-1/bench_stdout.jsonl` | 2379 | `f180dee8701c5627c614c1a0657cf5682739b6089e3ef372fc2420a3949c0eef` |
| `bench_ncmoe_46/run-1/metrics.json` | 1091 | `49aed55f574f1d40e2c010951457663d99b9f092aeb25790932eb66bf655c1dc` |
| `bench_ncmoe_47/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_47/run-1/bench_stdout.jsonl` | 2381 | `5682cf804d2119851ddadacc9a91fcf664f9e5cece935470f8f5c59f76b7f2a1` |
| `bench_ncmoe_47/run-1/metrics.json` | 1093 | `678b557e3093940a015df811467705fea7ab514092fd79a5b87001041c7b1d4d` |
| `bench_ncmoe_48/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `bench_ncmoe_48/run-1/bench_stdout.jsonl` | 2381 | `b00e74112af9762a419cc2cd406f35cab20dbb7ac3d8f1893eba6a51dc941ebe` |
| `bench_ncmoe_48/run-1/metrics.json` | 1094 | `215c7e431d7ffe185f3dfc6243b49676b840748d57e792bac63883be92f3e4ee` |
| `cliff_ncmoe_26/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_26/run-1/bench_stdout.jsonl` | 2291 | `71ae8560d30f9f4a315ff1e3b20971b8d76e4dea98b097d5f7fe6017c1c16f93` |
| `cliff_ncmoe_26/run-1/metrics.json` | 1202 | `b17b02095837e478fa46d91e7c8cca11ff459ba88e4fec6c766bb17288d588d4` |
| `cliff_ncmoe_26/run-1/typeperf_raw.csv` | 3309 | `f626b7b1bf2923c22e52f6071f2b499cdf7d7cb5b8ede0636647e0d275ac03f4` |
| `cliff_ncmoe_26/run-2/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_26/run-2/bench_stdout.jsonl` | 2292 | `5da685b573391f61d15168e7e37bc144f41d7ae40d91eb2a4d4be16c3c98f281` |
| `cliff_ncmoe_26/run-2/metrics.json` | 1204 | `8437b840c2780782c433d05e17259b5ba2124323be38bfa04b13b24865109541` |
| `cliff_ncmoe_26/run-2/typeperf_raw.csv` | 2970 | `f6872ed49da0351fb50dd032ebb4a4d72a68aeebebb4ea197be7ae69c0cc1967` |
| `cliff_ncmoe_26/run-3/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_26/run-3/bench_stdout.jsonl` | 2289 | `1d34e046ba465c589ecae0e5abfb4aa1f889196e5abbab5ed8c0e96c6ca4b892` |
| `cliff_ncmoe_26/run-3/metrics.json` | 1202 | `c3834100925769b230a7d91805cd8cd81a5ced51f6d3f0e7d989b9a428d022d9` |
| `cliff_ncmoe_26/run-3/typeperf_raw.csv` | 1952 | `0edd85a6f69c432557f024279a0bc965621c008d25fdbdf3abd9d608e04dbd65` |
| `cliff_ncmoe_28/run-1/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_28/run-1/bench_stdout.jsonl` | 2291 | `0a8bda9a786576d8c8431233848a3c558de3401745fad55aa1ee4fab379865ba` |
| `cliff_ncmoe_28/run-1/metrics.json` | 1207 | `cbac70fdcdcd355b6aea6b939c33c275a0b21f036a42a56a71d8f6b7d5b3901d` |
| `cliff_ncmoe_28/run-1/typeperf_raw.csv` | 7330 | `6db693d3a886f509700e396681072457b5fff0f62d65b51cabd8c306d6c38756` |
| `cliff_ncmoe_28/run-2/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_28/run-2/bench_stdout.jsonl` | 2289 | `aa82510a40dd8534880f61cbc2fbd5c65bdeb3aea6e03e957d32f63930ac822b` |
| `cliff_ncmoe_28/run-2/metrics.json` | 1206 | `b572c975fe98c496b44864dd869dfda0b4149d79a0d988e3ef2b360eb965cfd8` |
| `cliff_ncmoe_28/run-2/typeperf_raw.csv` | 5162 | `91dc983d0af1364154a52d9edcdc1d3d8afdeca72100c5c5c0263180641ef1db` |
| `cliff_ncmoe_28/run-3/bench_stderr.log` | 637 | `0032841ba35918e19936dc01a54ee5810521dcbe433292e905c591aca92ba4bf` |
| `cliff_ncmoe_28/run-3/bench_stdout.jsonl` | 2289 | `c7975bbfd4afba00fe97fc94b5904a829b143c19fdc0e2905e7516c9e470af6b` |
| `cliff_ncmoe_28/run-3/metrics.json` | 1204 | `42bb7138b79fb0807724c0fbd2655401577031afa5811126bf91a5456e114bf2` |
| `cliff_ncmoe_28/run-3/typeperf_raw.csv` | 3463 | `a65a7b16d321eaf5ee7f1737062419fbcfbb6e44dab8132831696732c0317df2` |
| `hr_kfs_audit/run-1/metrics.json` | 292 | `5c536a0e80fc75e4d891b1f923a398d262b8c0e4bd721667d678ee5b8b50366e` |
| `m1e_cold_cache_3584_8k/run-1/metrics.json` | 1752 | `a72334e9c3636e13727a181cfe551f871036e912910a04b0265fbe1f52f024cf` |
| `m1e_cold_cache_3584_8k/run-1/server_stderr.log` | 4908 | `6badaf8f370b3fd5d2d0b62a2a89718d8353881f66c6540a6c843a654c1d545f` |
| `m1e_cold_cache_3584_8k/run-2/metrics.json` | 1762 | `7cc5ab16635ef8da1b3a98bf71e7514e36a0cf58986ddb2bde441471d8616a44` |
| `m1e_cold_cache_3584_8k/run-2/server_stderr.log` | 4908 | `4643d39c3c0d201ee94e684453447082f29a4c44dd353d447833560cfe39e93f` |
| `m1e_cold_cache_3584_8k/run-3/metrics.json` | 1759 | `e184fbd7530de8f7d544186ca691e5f6f8dd49c08c4355c5bebbf3da4e9b1941` |
| `m1e_cold_cache_3584_8k/run-3/server_stderr.log` | 4804 | `e0b3d740fddcf928aba44812446a28da65ae129a9b63d7a69500a04fcf9a72b3` |
| `m1e_cold_cpu_moe_8k/run-1/metrics.json` | 1757 | `a9b42cf395db11b16a97d89689f221ef0db3746126bbb7219b0690fc471cccff` |
| `m1e_cold_cpu_moe_8k/run-1/server_stderr.log` | 6484 | `85ee462d731b6da3e299efe0020e51d93834ac88afb6b91d843607fccba223ff` |
| `m1e_cold_cpu_moe_8k/run-2/metrics.json` | 1759 | `67f358a6eebed12128de9c6fd0ef3b26977b9aa13fc0e0e01e1d2eaa81795ef2` |
| `m1e_cold_cpu_moe_8k/run-2/server_stderr.log` | 6482 | `88c806c40024f083744c7b6d4dc579599fe48a071b8237a98268b399d9c0d08e` |
| `m1e_cold_cpu_moe_8k/run-3/metrics.json` | 1760 | `d47ef28dc40b1fc4984983becc89971acb658843eee383b050bf2e10b1424074` |
| `m1e_cold_cpu_moe_8k/run-3/server_stderr.log` | 6589 | `5ba054e2b2504186740244c3d5d1a2bbe13d35b3c11e2f50debe7ab1681b1965` |
| `m1e_warm_cache_3584_8k/run-1/metrics.json` | 2097 | `5cfd6ac1760314d4043b6f9190fb5ae71058b06ede8b9e62a2c22354fb66a1f5` |
| `m1e_warm_cache_3584_8k/run-1/server_stderr.log` | 4908 | `6badaf8f370b3fd5d2d0b62a2a89718d8353881f66c6540a6c843a654c1d545f` |
| `m1e_warm_cache_3584_8k/run-2/metrics.json` | 2095 | `6cf40e47696bb2f7334628242c3eb69aef44f7d84a8e0ba582338d67d77fb49b` |
| `m1e_warm_cache_3584_8k/run-2/server_stderr.log` | 4908 | `4643d39c3c0d201ee94e684453447082f29a4c44dd353d447833560cfe39e93f` |
| `m1e_warm_cache_3584_8k/run-3/metrics.json` | 2095 | `57f22920264dc47b78cabb748f0345e5b579dc96bc2b063137e40a6350f47756` |
| `m1e_warm_cache_3584_8k/run-3/server_stderr.log` | 4804 | `e0b3d740fddcf928aba44812446a28da65ae129a9b63d7a69500a04fcf9a72b3` |
| `m1e_warm_cpu_moe_8k/run-1/metrics.json` | 2094 | `4a3e9c6a0f09dab926001fe35f3740c91e21be3457d744c1138cc7fe67b5b9f1` |
| `m1e_warm_cpu_moe_8k/run-1/server_stderr.log` | 6484 | `85ee462d731b6da3e299efe0020e51d93834ac88afb6b91d843607fccba223ff` |
| `m1e_warm_cpu_moe_8k/run-2/metrics.json` | 2094 | `47337e2048f11dfcb0d76ecdedec4abfbe60be80e2a3c77930a39cd55da48888` |
| `m1e_warm_cpu_moe_8k/run-2/server_stderr.log` | 6482 | `88c806c40024f083744c7b6d4dc579599fe48a071b8237a98268b399d9c0d08e` |
| `m1e_warm_cpu_moe_8k/run-3/metrics.json` | 2092 | `ecbe0f91128f1fe638cb53825790d582e4966e9c0da5859d0f7ea4a9e3323500` |
| `m1e_warm_cpu_moe_8k/run-3/server_stderr.log` | 6589 | `5ba054e2b2504186740244c3d5d1a2bbe13d35b3c11e2f50debe7ab1681b1965` |
| `opt_32k_iq4nl_s95/run-1/metrics.json` | 430 | `2263030a859d9d5e14dc4b224b2a61848f4e3ae00a69b08799a97c054a883de5` |
| `opt_32k_iq4nl_s95/run-1/server_stderr.log` | 3490 | `e519ff02f277f790e1d22b01e667f048a42e2f9d76fb6d4e75a309403a636e71` |
| `opt_32k_q4q4_s95_auto_dio/run-1/metrics.json` | 423 | `0246d0c6a396363f31dcadab76aa96ac5da6496db852a0430ff834c49549d861` |
| `opt_32k_q4q4_s95_auto_dio/run-1/server_stderr.log` | 32948 | `400fa0115eb91d5b17493bfc45ba3df701bec439de9b2848abf609113581afcf` |
| `opt_32k_q4q4_s95_dio1/run-1/metrics.json` | 416 | `1186bbbe0df070e4e163365d427d640c77bb736f7e17c06323ba907d24d95da8` |
| `opt_32k_q4q4_s95_dio1/run-1/server_stderr.log` | 32977 | `2a59b0a9210813a93689910f388a5b3ffab1764d20eb232087dd28f37f44d66a` |
| `opt_32k_q5q4_s95/run-1/metrics.json` | 426 | `0b8fda09bdabaad28fec10c96d7ae0c884a4ccf43b3464545d33d9b1b283cdba` |
| `opt_32k_q5q4_s95/run-1/server_stderr.log` | 3592 | `5cb78d6af87426bd22db8e543560257423c309d70244ec8a0c2b9484dc2c72ff` |
| `opt_8k_q8q8_ref/run-1/metrics.json` | 424 | `20b0de652a5305ce6cc8c4c7a6d1797386bf25f2738a94b33e09e375f34706a7` |
| `opt_8k_q8q8_ref/run-1/server_stderr.log` | 3383 | `1cc8598b3ed30fab15c82e5afd4626017df21180ba8e38aa37d6ddb1ffce6a9b` |
| `opt_dio0_32k_q4q4_fastflags/run-1/metrics.json` | 431 | `12e7de92daecf9e924176ae0261a0c1401f3cbf5031c1298ad4435b14cc32b77` |
| `opt_dio0_32k_q4q4_fastflags/run-1/server_stderr.log` | 31980 | `6715fa2213f35ef98f0ba798e34c4c631e09995147c81c9d32ff23e92ab04ae2` |
| `opt_dio0_32k_q4q4_ngram_reuse/run-1/metrics.json` | 435 | `ce1116bd7c1611a97534dc9ac27dca240ecbc023de30b0ba1370fcfe47753f15` |
| `opt_dio0_32k_q4q4_ngram_reuse/run-1/server_stderr.log` | 33629 | `0eef469972063e9c5de71c9f734e925e65892de0684f72af32137cb706c75553` |
| `opt_dio0_noreg_32k_q4q4/run-1/metrics.json` | 424 | `147cc6bf2feea0c2a60f579b6a229d6f45220930b36829a4b5fff2e529f6f5a0` |
| `opt_dio0_noreg_32k_q4q4/run-1/server_stderr.log` | 31793 | `7d9cd7f935d345c0e6b9be2ca07289d8719bc7a52ba8051feb415f00d91fca0a` |
| `opt_dio0_pin_32k_q4q4/run-1/metrics.json` | 415 | `63f118d9399e194d841571c3a1012f06ca589a34289cdd1e728f823790761dab` |
| `opt_dio0_pin_32k_q4q4/run-1/server_stderr.log` | 31977 | `c059e286fe8a2bb406b890183b3e09af9724d49bed19dadcea21b05fc4fd4cf8` |
| `opt_dio0_pin_32k_q8q8/run-1/metrics.json` | 415 | `4de12720503c9c07d04d177a9a47516090c88b69831e1add7fbfc2bf8b904d9c` |
| `opt_dio0_pin_32k_q8q8/run-1/server_stderr.log` | 31978 | `d99ef2c6ec857bf0fbdb22b7e02b98774893a7669cb938da7c7204308a61f9b6` |
| `opt_dio0_pin_64k_q4q4/run-1/metrics.json` | 415 | `c9133767432e2c8d4ffe7d23a93e7996e603ace43f6c7c7e5b487b814974da8b` |
| `opt_dio0_pin_64k_q4q4/run-1/server_stderr.log` | 32082 | `fd9678b6f6a1a8f277e766ce401e3c22f002c88b1932a791c8db2f379c06bc13` |
| `opt_dio0_s00_32k_q4q4/run-1/metrics.json` | 425 | `f646f26be4ffcfb715123dc9b1f18d0f4de19d9f82f438ab086e3f68b092f352` |
| `opt_dio0_s00_32k_q4q4/run-1/server_stderr.log` | 31973 | `fbf5216b12fb899265bc243e9eda402bb9a3b75220c8699741da984b876d490a` |
| `opt_ui_cancel_32k_q4/run-1/server_stderr.log` | 2980 | `3fe9715505ddc4e0840e08966d410fc0ac88036eb9c7d0b1277f0b2e0aac7c0b` |
| `perplexity_ablit_iq3_xxs/run-1/metrics.json` | 1420 | `f4f44c19fda67b2707b0a1b605da23980f16e36916c11597cbecb9df94346b9b` |
| `perplexity_ablit_iq3_xxs/run-1/perplexity_stderr.log` | 1189 | `e9310c8abc8437e78c9a1b16f1aa460cbd803a31921c05529ee0df6a06d6b2fe` |
| `perplexity_ablit_iq3_xxs/run-1/perplexity_stdout.log` | 230 | `120c222527acb1a4f7ca349db0214c6360ca7e4fd49ff39fa97c70e35c9c164c` |
| `prior_bench_sweep_28_24/run-1/bench_sweep_stdout.txt` | 5734 | `cfb1847a0a751c5936abf99b3ccd29276d09e3926a19735d0d7c4bb66af75bca` |
| `prior_bench_sweep_48_30/run-1/bench_sweep_stdout.txt` | 13190 | `f750045a339935c94461896017a3ea931c66fddab3b6ec503859e067b0f629f3` |
| `prior_server_cache_1536_8k/run-1/server_stderr.log` | 9204 | `0d830d19102763368a9b059132d5bee97dda06d2fc756ad297eb865d98957b76` |
| `prior_server_cache_3072_16k/run-1/server_stderr.log` | 8794 | `55753ef7c01fa00050f1149f13ff6bd00a48c8fb56097fefc12e241972227c9a` |
| `prior_server_cache_3584_8k/run-1/server_stderr.log` | 8677 | `cdc625c793933b981fc632b4215d7ac54df6166f2337cd88c01be5478f554963` |
| `prior_server_cache_3584_8k/run-2/launcher_stdout.log` | 442 | `e489d03bb8447671f26a41f6c5f816d749f118917ce8af5a6f16e4e9c8593cf6` |
| `prior_server_cache_3584_8k/run-2/responses.json` | 11321 | `b3fd1c173c2aacd0306271f584448f4f20f7ecb14574158fc3d7e13ca8fbf51a` |
| `prior_server_cache_3584_8k/run-2/server_stderr.log` | 8570 | `bb93c0239acad72f02f67e3609f33b5df66681827e93cd2ca7b4563e901e1cee` |
| `prior_server_cpu_moe_8k/run-1/server_stderr.log` | 12078 | `85a706a4939315c4b7c517125832e329c50ebea9009a89962877726d172f4b66` |
| `prior_server_ncmoe_32_8k/run-1/server_stderr.log` | 10383 | `70b6581e52e9a1eb999c71456a6f93dd0568098e17a3870236ef5f4ef592ef53` |
| `s4_h1_cache_3584_s95/run-1/client.json` | 5927 | `e3f1ffd8715630e48377c83ab27bc05420cbb15d672566e08c4817a042ffacf9` |
| `s4_h1_cache_3584_s95/run-1/dmon.csv` | 12357 | `bf52d5cadb7f5e952906fef9749c9f9217d54e812737491527e99882d6aa510c` |
| `s4_h1_cache_3584_s95/run-1/post_run_gpu.json` | 3264 | `466a6b1167e5bf2bfca6527f87e5af436f62c24f91a2bb6b4c6bb4857fdfcb0c` |
| `s4_h1_cache_3584_s95/run-1/post_run_system.json` | 215 | `f3fad794cf5fb56c91f23f93c216934d711c9d20e978f46acbfe90ec13f61d5d` |
| `s4_h1_cache_3584_s95/run-1/pre_run_gpu.json` | 3146 | `d861df603d7cba4c1cde7fe29317be0968eaef79711425530da505c23aea8508` |
| `s4_h1_cache_3584_s95/run-1/pre_run_system.json` | 216 | `a08938bb18435a61e57f240f2a980e77830605e333b0df8d55acc22f30c0cfcf` |
| `s4_h1_cache_3584_s95/run-1/run.json` | 6681 | `c37373d61e24385ba53fbe30bd3816caeeb83c4ae11d0002172a131484571556` |
| `s4_h1_cache_3584_s95/run-1/server_stderr.log` | 48697 | `1eb9e6ec94c85186ceab3c02e2c9434c10bd92f09d7d10338b594e0303355309` |
| `s4_h1_cache_3584_s95/run-1/typeperf_proc.csv` | 4070 | `db8f44bff2e086a35127c37f51ca75482e5498f3569145ac9befea3d9dfaa77a` |
| `s4_h1_cache_3584_s95/run-2/client.json` | 5906 | `55538348630d3e0ed51dc82a20404d7470d1bbc9b24509a8d8286d0124c49d44` |
| `s4_h1_cache_3584_s95/run-2/dmon.csv` | 12357 | `f03ee615410e1e0eea4d5ef51b4aeb86dab1cd2c68db7e45d738f55bcf2176b7` |
| `s4_h1_cache_3584_s95/run-2/post_run_gpu.json` | 3269 | `1c5ce0eae51276a0d6128fb3abafd9e5df7e6d8ee7cc9acb7ab538a16886032c` |
| `s4_h1_cache_3584_s95/run-2/post_run_system.json` | 215 | `c54b84f65b7db5c603e7cbf5221df897ede3e2c87c1d97361a36bedc9fa3f42f` |
| `s4_h1_cache_3584_s95/run-2/pre_run_gpu.json` | 3143 | `06575c0a238e215ba83b2bfab802e0070d3063aecd4cf9fb8fc94ca9d5a733ea` |
| `s4_h1_cache_3584_s95/run-2/pre_run_system.json` | 216 | `7c86c1d64212eb385efc0de6faff314f4f16b1a22a93e980e88d0024401b88d4` |
| `s4_h1_cache_3584_s95/run-2/run.json` | 6661 | `802f5fed65e804ac9691218436325efcaea6f6ec6d931ba9986915ce029ea393` |
| `s4_h1_cache_3584_s95/run-2/server_stderr.log` | 48695 | `4a451138fd385c283da505a375a269035066fd8e827be7898550a04fc2778037` |
| `s4_h1_cache_3584_s95/run-2/typeperf_proc.csv` | 3506 | `e44afbb9974c678dc249098b5b26b06593ba37311e7fb9c6682b407502105c24` |
| `s4_h1_cache_3584_s95/run-3/client.json` | 5919 | `fedf6aad1e4847046e198fcff8fae6bb7c371f64c8841410fbcf5e232ee50c1e` |
| `s4_h1_cache_3584_s95/run-3/dmon.csv` | 12357 | `ebfcaecaae084a2a4418a19f100badf3793c5cebe5118a861c479dea9774db67` |
| `s4_h1_cache_3584_s95/run-3/post_run_gpu.json` | 3268 | `537d8c2fac1b0e76fe1bf337c0d8c1b6c066946f17c62f86f25005c378508875` |
| `s4_h1_cache_3584_s95/run-3/post_run_system.json` | 213 | `022f6da2a4e38cac499511909c2c169b6804e08a49a6f26ece7e3cf9cfbb5edd` |
| `s4_h1_cache_3584_s95/run-3/pre_run_gpu.json` | 3144 | `3750ee585bac62622a79cfed1e43204ea59e02bab6d98158d1d8d9b6a7e07f88` |
| `s4_h1_cache_3584_s95/run-3/pre_run_system.json` | 216 | `de5018fa489bd09640268c3ab3b022f73d750cdf49f31353b13d4fa240154b37` |
| `s4_h1_cache_3584_s95/run-3/run.json` | 6673 | `cac5af19ffc63cdf795951726cde82d888a7214785a88441a849e5515680671d` |
| `s4_h1_cache_3584_s95/run-3/server_stderr.log` | 48590 | `d6bcca84528f4e5a889e93de8af684693b58a806b3bb88f5f3df38018df616c7` |
| `s4_h1_cache_3584_s95/run-3/typeperf_proc.csv` | 3506 | `6b3f0cfc243aaaad4291837f5e0ffac0a8565678e5fa572c5dd62ebda3e8eaa5` |
| `s4_h1_cpu_moe/run-1/client.json` | 5937 | `2d310666bda4b813e2a3fb3701a365ea7e5a9b2ecd9d24ee1ae752301d064f4e` |
| `s4_h1_cpu_moe/run-1/dmon.csv` | 37071 | `fc4ce78862d67b22148412c131df5045d3505b615c1b0ca7d0b45037a85e6b31` |
| `s4_h1_cpu_moe/run-1/post_run_gpu.json` | 3269 | `198c1ae0ae4f78caa0a33c092648fa2b3f975e1d62a78d94192d456a01f38458` |
| `s4_h1_cpu_moe/run-1/post_run_system.json` | 213 | `ddc4db2fa1d29b9fd7d65db6138f929bbf75adc940b64fa9b310d2fd26e9e6d4` |
| `s4_h1_cpu_moe/run-1/pre_run_gpu.json` | 3492 | `c8edff3dee17b1a1d151865c0d6e47a49ac296ab539308618683d4538710a5a5` |
| `s4_h1_cpu_moe/run-1/pre_run_system.json` | 216 | `1cdb9fcfefe197d3e0ed0df0f2ec12396301c13ff211c55be8660e212e285f07` |
| `s4_h1_cpu_moe/run-1/run.json` | 6605 | `52944b5234a99bebd719165521b0a2b6331ec2372854f20adadcf7d8647646a8` |
| `s4_h1_cpu_moe/run-1/server_stderr.log` | 49974 | `2dbadbb9ce53b13fe487d6cd223ac88bd91f85d7b57dcd112def8caf5152c6fc` |
| `s4_h1_cpu_moe/run-1/typeperf_proc.csv` | 10251 | `1d48b2fe3d6ffbf6d9fa695806061f53af494ad03e0e5a33e57860b6633ccbf5` |
| `s4_h1_cpu_moe/run-2/client.json` | 5934 | `6c361963431d7fd82b54a2c3128df34ca20aacc695919904ea7a182ef7ce2752` |
| `s4_h1_cpu_moe/run-2/dmon.csv` | 28833 | `f529a2f5ec69f9cd409fafcb0cd50dfa8d38ff578db0d0d725f4aaebc02b940e` |
| `s4_h1_cpu_moe/run-2/post_run_gpu.json` | 3268 | `9c6fbca355c72d08f8b93513f6e2444febc4e6daab17cd89550b4711bb93c50c` |
| `s4_h1_cpu_moe/run-2/post_run_system.json` | 216 | `acbffffa98218b3289aa79319344d19788d5eb4590a89b9c8d64a4bd5e9b5935` |
| `s4_h1_cpu_moe/run-2/pre_run_gpu.json` | 3144 | `35c229bb4e2b57348c408c9fd34622fdb3d1b7e0e7bcb9bad00f4d974ebe3633` |
| `s4_h1_cpu_moe/run-2/pre_run_system.json` | 216 | `1da6354b9ee0e3348109f9d1d7b0f534565fd2da51eaa12cc34402fd2525e873` |
| `s4_h1_cpu_moe/run-2/run.json` | 6602 | `474e5022a165570300c5e2547535c33232aa254f85ba52281e9fb710b5fe7b41` |
| `s4_h1_cpu_moe/run-2/server_stderr.log` | 49664 | `fe11e1d5e7f7c2395a34303c854df463c628dcf15c03b347f84cabf1b4941d0d` |
| `s4_h1_cpu_moe/run-2/typeperf_proc.csv` | 8316 | `a0b08600e7b26097f81cc7a9a233ee03c1b6e8f72721fd2cc021a91626f47ad6` |
| `s4_h1_cpu_moe/run-3/client.json` | 5933 | `bd071e5707dab30773c55301e6ce6ee1b5fc7a6114ad3756e66660b10aacf84e` |
| `s4_h1_cpu_moe/run-3/dmon.csv` | 28833 | `e6c7dd4d97d525f1802d10daf25063d09e23a26424faf3f8d587774e2f969f68` |
| `s4_h1_cpu_moe/run-3/post_run_gpu.json` | 3268 | `80d651b4d1b264406e55a2c2f45e50325c54a0f376085a15974623aef74927ea` |
| `s4_h1_cpu_moe/run-3/post_run_system.json` | 215 | `1103cb553a764ae4ca4f9b99eb26281d9bf7325b347f4de75c73787fc3d5b001` |
| `s4_h1_cpu_moe/run-3/pre_run_gpu.json` | 3143 | `291dc934fadb69c4113515eae3c67b3e2c2b0f8eae863fb27ba855e95a6b577f` |
| `s4_h1_cpu_moe/run-3/pre_run_system.json` | 216 | `7e48cef57db208214b53c1ade7677cad17c9b053f7536fabb4e5f32380bd3ef7` |
| `s4_h1_cpu_moe/run-3/run.json` | 6601 | `dd3b75f648925c93ae41b7889d1b89d59a408c595d974430f4b6dc1a25779ca3` |
| `s4_h1_cpu_moe/run-3/server_stderr.log` | 49661 | `0a4e277b530917f54fa5e86fbe20a2444ad68ef8e162ad4b41c421a01b676f58` |
| `s4_h1_cpu_moe/run-3/typeperf_proc.csv` | 7957 | `921954c492e777955153e5579d08022fda9ea599be661bead7361f589b36e0fa` |
| `s4_h3_cache_1024/run-1/client.json` | 3846 | `8116792036b672351690f2e7477820c729f7974378177eb2064ef57be9594d68` |
| `s4_h3_cache_1024/run-1/dmon.csv` | 8238 | `b188912bc02263b834ce25c5bb90d2e6dfc323eb4db56af410b3834e882b3e6e` |
| `s4_h3_cache_1024/run-1/post_run_gpu.json` | 3270 | `bd191fd62b4d412c33da487904f9b0742a6134d9e1800fe35efdc8778503dd1d` |
| `s4_h3_cache_1024/run-1/post_run_system.json` | 216 | `4df1fd0ea552632912b1132443964b6f48020b7762456a39e3b42e3286793df4` |
| `s4_h3_cache_1024/run-1/pre_run_gpu.json` | 3144 | `3b20720d877aa2fb673d52dff6f104ee55bf1d66173f15317d58a4218a716cf7` |
| `s4_h3_cache_1024/run-1/pre_run_system.json` | 216 | `e163bce4b3df54d65552b58f2ea388df42310e735d12e10fcecb764e7451ba1d` |
| `s4_h3_cache_1024/run-1/run.json` | 4501 | `9d580c46bd1ba60c30577f669b3eb76c43fdd5aa7cb56f675a8855fe48cf4071` |
| `s4_h3_cache_1024/run-1/server_stderr.log` | 40778 | `8704bb958482d47d1ede727d933082ac5efa03ed95374d2ff327b01589cc883b` |
| `s4_h3_cache_1024/run-1/typeperf_proc.csv` | 3224 | `ed7ba79e4dcecd760f86b4a86efb9b4b4cbe577f8466472114936373e0a5df1b` |
| `s4_h3_cache_1024/run-2/client.json` | 3847 | `bc77764cefca62ffd04d8d692462c14fcaf60ed6d05830ae4c3224dcc0795058` |
| `s4_h3_cache_1024/run-2/dmon.csv` | 8238 | `fcbbb5acc8995975b93a43b93227214a4325b6948fe6e0ef1c1bbbc5de53aa8b` |
| `s4_h3_cache_1024/run-2/post_run_gpu.json` | 3270 | `3e073affa947752b3a61545e4b83addf36bdf30ba15a019867db1516adb6f05b` |
| `s4_h3_cache_1024/run-2/post_run_system.json` | 216 | `ea3e1acc743ce74fa6a94a7c40fd622b344a11a8c199a38ccdf40169b4b787c2` |
| `s4_h3_cache_1024/run-2/pre_run_gpu.json` | 3144 | `a810960e64238e174f61a3ea212cb59a6b88cd1b1289f0d4b1e7df11b05b933c` |
| `s4_h3_cache_1024/run-2/pre_run_system.json` | 216 | `7fda9686a0125ea2e4c3d28a03741a50cf4695e727e14b9427a5313a382d1693` |
| `s4_h3_cache_1024/run-2/run.json` | 4502 | `be268ba18768c5a8fe10fda5b4ba375c6b138d239ace55ab7559ab116ac6d9df` |
| `s4_h3_cache_1024/run-2/server_stderr.log` | 40778 | `3e902d713082ba103664c8c13edbb589d0b93cd5c3d5a26c5e1eb131a5a049c4` |
| `s4_h3_cache_1024/run-2/typeperf_proc.csv` | 2707 | `a6e5bcc6fdfaaa24e77b37cae671057fc0e543aad9a9811b9a71d34a275621e5` |
| `s4_h3_cache_1024/run-3/client.json` | 3850 | `bf79820e1977ff1754cefdd673749b9df6f568eb6356e8c4f746f7ff9950ca90` |
| `s4_h3_cache_1024/run-3/dmon.csv` | 8238 | `86265bb85ae997beed477275dcefc0918b821adbf89c2402fbd8188ad8e5de51` |
| `s4_h3_cache_1024/run-3/post_run_gpu.json` | 3270 | `86b73b8a72f60a3862b4967fbf35f4ea913076a4493aa96b7b952d2009d7ef7a` |
| `s4_h3_cache_1024/run-3/post_run_system.json` | 216 | `3284b7e1cf8cf97c51daba1eaeb73da99477545eafef161af5acd7224781e57a` |
| `s4_h3_cache_1024/run-3/pre_run_gpu.json` | 3143 | `1ee46d0494c3c0c671adb160f8c164e26293b77becd1ea260db3c0fbdb1f19f8` |
| `s4_h3_cache_1024/run-3/pre_run_system.json` | 216 | `5e330145fb941abe2cfabcf87fbb3e57f34cc472056cc578e5bc063a39473b78` |
| `s4_h3_cache_1024/run-3/run.json` | 4505 | `c28c9d7d6b5c36a4f75c51290c52723e568e07a6a483010383d6a5029afab770` |
| `s4_h3_cache_1024/run-3/server_stderr.log` | 40776 | `34d594e4cc66c58c584578ec5589b537e776b36954a762dcbf3266b340e428b3` |
| `s4_h3_cache_1024/run-3/typeperf_proc.csv` | 2613 | `f414feb2c4cda87bda7556d9135acf4977f37c23708e4cb3180c8b392040a1b5` |
| `s4_h3_cache_1536/run-1/client.json` | 3850 | `1ddb9dc7f8ef966bc134a052887dc7acf946f2513ae1ec008ccbb6606dec15e7` |
| `s4_h3_cache_1536/run-1/dmon.csv` | 8238 | `07ce70a129bc8417e882c0f22faf5f194879f7d93f234520326c44a43524bdf3` |
| `s4_h3_cache_1536/run-1/post_run_gpu.json` | 3270 | `265ab6d58cf20b658188a6271c2b0001c2fb1e79ee8f7634e46b7967c90677e3` |
| `s4_h3_cache_1536/run-1/post_run_system.json` | 216 | `758d10c070c522a92ece5da0d0d4949df6f860bb577731d402f554831b3edf59` |
| `s4_h3_cache_1536/run-1/pre_run_gpu.json` | 3144 | `501d2b95ad9eb73dc4920f06d94963dc5730214148311f172144854b1b79d2b0` |
| `s4_h3_cache_1536/run-1/pre_run_system.json` | 214 | `6e3673eaddf259a69d4d606b24b322442254ec0650b79e8a66af3738b37b9d71` |
| `s4_h3_cache_1536/run-1/run.json` | 4505 | `12e2050849f40e1924486df0e3a1c0e5d26738a8a057faec9d3bb578afa5c0c7` |
| `s4_h3_cache_1536/run-1/server_stderr.log` | 40569 | `0134336c823b6740c4b7e3036755d55efcaca1df6c39031b9dff578a3c1d820d` |
| `s4_h3_cache_1536/run-1/typeperf_proc.csv` | 2425 | `2fc421227cd130014e7b69eeae62843df60bc87753370a4cca3724a58e3c4002` |
| `s4_h3_cache_1536/run-2/client.json` | 3853 | `58e4263736fe29a9ce18eca03cdee5756836993eb0611dbe525194df892f304c` |
| `s4_h3_cache_1536/run-2/dmon.csv` | 8238 | `8a0c69c6eeb138c570c59fcaa513454a0fa6727715f64d9470ca64a57215d4ff` |
| `s4_h3_cache_1536/run-2/post_run_gpu.json` | 3270 | `17d05e9a95e092b4550f206fa8abbe4520069c80f80dbb580b5aae971f91bade` |
| `s4_h3_cache_1536/run-2/post_run_system.json` | 216 | `3fe512af4bbfce156c09921378a4c253fc59a3827ba1e3e9368e1f666b0ac42e` |
| `s4_h3_cache_1536/run-2/pre_run_gpu.json` | 3144 | `d600381ebd1f06bf043cc50242de9e6b0903ecbe772fba171bd854ac0db0c0cc` |
| `s4_h3_cache_1536/run-2/pre_run_system.json` | 216 | `f1663f0e72e859d173739b67d9f92ccfd8c7b17f28a7a5a95b7c4ad88ce7ba6c` |
| `s4_h3_cache_1536/run-2/run.json` | 4508 | `64753699a77008e62fbe89b346c3f1fc8841191110258163fef80fc8209aaf78` |
| `s4_h3_cache_1536/run-2/server_stderr.log` | 40569 | `8ce48ebc7494f3d3d60f07a23a6f0dbeb11226d17757cba941bce5f709daf1f5` |
| `s4_h3_cache_1536/run-2/typeperf_proc.csv` | 2378 | `b122b390fec591d63584a9d8d875df3a1307621c4a0221a53c5a97a84516336d` |
| `s4_h3_cache_1536/run-3/client.json` | 3839 | `31af7686422e4e4f8b04cde653b7ffa2348b451642d7285927f41c85747c3fc2` |
| `s4_h3_cache_1536/run-3/dmon.csv` | 8238 | `68230a1ddc7252716b11e1dab57e31bd825964410ae63d876eb387db7206cff7` |
| `s4_h3_cache_1536/run-3/post_run_gpu.json` | 3270 | `508ce682bdae985194d82f0282c30f37032393b68dd5094468422fb5740adc12` |
| `s4_h3_cache_1536/run-3/post_run_system.json` | 216 | `e1b8232909c5b500337488c77599bc0d18d89061a2cd807d276a0a491af1ad88` |
| `s4_h3_cache_1536/run-3/pre_run_gpu.json` | 3144 | `0bc62f98afd791454aed3bd636abe06ab552f3a87e247e04f90eda2acd26ab91` |
| `s4_h3_cache_1536/run-3/pre_run_system.json` | 216 | `043479b9b90f7e5d691312905e3328b306d0c9adfdf3b7cf802ce9e1c0620aa4` |
| `s4_h3_cache_1536/run-3/run.json` | 4494 | `0f1e3d613476de19288acf148d059d62a0adf7502a1c6ff24f6320e16cdd856e` |
| `s4_h3_cache_1536/run-3/server_stderr.log` | 40673 | `fc0ade00cf54793a21c6f737df7df13294c35fb98aec5f161701cacbc60c6eec` |
| `s4_h3_cache_1536/run-3/typeperf_proc.csv` | 2425 | `a835665579d0d2a296410723c5ee2efbd26afa2ea686e89e43da77121f876694` |
| `s4_h3_cache_2048/run-1/client.json` | 3835 | `866e6670a42bf20936c7145fb09fd88205c78159f6d0c4fad3bb17d16ef38b31` |
| `s4_h3_cache_2048/run-1/dmon.csv` | 4119 | `8eca1158c50c557c074adf493ffc5a7c0263fdd3d6006e88387c867f9ff11ecd` |
| `s4_h3_cache_2048/run-1/post_run_gpu.json` | 3270 | `d93122cacf6cb0e9b64473750bc34562602ff9afcc05ad90309c92e93bb7191d` |
| `s4_h3_cache_2048/run-1/post_run_system.json` | 216 | `cdc3a08af95975b9abb2f30ad30bc4e0289f2360702f62773af2b4464007dafe` |
| `s4_h3_cache_2048/run-1/pre_run_gpu.json` | 3144 | `08961df338c44168c9fbb403bf00f5cca77b07e1abc1d5a0593dbe0c031a64cc` |
| `s4_h3_cache_2048/run-1/pre_run_system.json` | 216 | `56a04cc583b3babe273c61f0162f15b06fcbd950312b5df75eaf1e0ffcab9f96` |
| `s4_h3_cache_2048/run-1/run.json` | 4490 | `640928bd02a6e084c8a42ef367861d4f0982def8de5ebaa068afa44984b33e38` |
| `s4_h3_cache_2048/run-1/server_stderr.log` | 40567 | `f61ef6b2976c4d2397924f17e89fd42116509af0cc9bcbcff56c28f1cfceda0a` |
| `s4_h3_cache_2048/run-1/typeperf_proc.csv` | 2237 | `ede7b2e5b26e9678c070b3afdbc137aaada9d2c71eeb78c704ef3bb16812cf51` |
| `s4_h3_cache_2048/run-2/client.json` | 3842 | `1b62485a2bf59b911ce5f40ec9e1e6d63546cb7bc5a2c80e685b1a01ca30d771` |
| `s4_h3_cache_2048/run-2/dmon.csv` | 4119 | `d512f6cc46c626fe74f02503298c53b5210459cedf3612a6d80f62b75f08a240` |
| `s4_h3_cache_2048/run-2/post_run_gpu.json` | 3269 | `981afe724aaf1cd21d9dc77bc163614a5c0addd6bb41f6758f627a426fb1d1d1` |
| `s4_h3_cache_2048/run-2/post_run_system.json` | 216 | `46bd84a853411bf76fd21550dc5480ad1cffe8f3422498fdf0848d1711ee97cf` |
| `s4_h3_cache_2048/run-2/pre_run_gpu.json` | 3144 | `0f4fb0eb6a6784bd722e7a50c1c12fdbddbe97484d6b6993b46b2b1e1084fcf3` |
| `s4_h3_cache_2048/run-2/pre_run_system.json` | 216 | `aa3bd86783096cb35e919b0f33d8a221da832891235f60dfec52f74cf6118b3b` |
| `s4_h3_cache_2048/run-2/run.json` | 4496 | `65fa166d7a24b0e5eaf8519fbd25dbf850cc554dcafc00581d0987f296db0f78` |
| `s4_h3_cache_2048/run-2/server_stderr.log` | 40569 | `80e95477986a26c097d1daf5a9ecc3baa6ab2ec143a12988c03af163f733e153` |
| `s4_h3_cache_2048/run-2/typeperf_proc.csv` | 2284 | `89e6a6f4b15f9174e0b0ee6a9f5358500f64edcc894d7a337d3fa5d3aebd418c` |
| `s4_h3_cache_2048/run-3/client.json` | 3827 | `4308fd47456913d146acd602df73f91afc1bd1a16cc712483c2c911684b24afb` |
| `s4_h3_cache_2048/run-3/dmon.csv` | 4119 | `544edadb4debf409f9513c01252839b3635fdabb319f9a732dc4357e46c539e7` |
| `s4_h3_cache_2048/run-3/post_run_gpu.json` | 3269 | `eca5bfeab9cf36bf2146cdc4fdc59993db536f2e547c368ca74dc3a5659e0db1` |
| `s4_h3_cache_2048/run-3/post_run_system.json` | 216 | `d7f325b46334949071a90d2e54ddb296878ffd1e761020ace0eca87fa91bea12` |
| `s4_h3_cache_2048/run-3/pre_run_gpu.json` | 3146 | `2c78360b5d9af47167888d87f9607cf56851ee02f44c3de6f46e99e4094e5192` |
| `s4_h3_cache_2048/run-3/pre_run_system.json` | 216 | `1518c24e49b3d3b69d4815d942802127bdb0543bef588af80bbc76e9ddbda52b` |
| `s4_h3_cache_2048/run-3/run.json` | 4481 | `684bdfb342d86d84d357622744a700100df1898cc57233960963e0066beb00ad` |
| `s4_h3_cache_2048/run-3/server_stderr.log` | 40569 | `073e3d851fa6e3a5d567f90abc9162128266c9007f5414b0687874ca48a67dec` |
| `s4_h3_cache_2048/run-3/typeperf_proc.csv` | 2284 | `20770a391d3ef71f6144f2a644591cc3335b0a84cbdc459fe21e0ea2b3403d80` |
| `s4_h3_cache_2560/run-1/client.json` | 3841 | `ab62d7328a70078f4fda964873509809a3159d9fc38182670bba7cdc6a763e0e` |
| `s4_h3_cache_2560/run-1/dmon.csv` | 4119 | `7536ca6ec5674dc93249e11ba335e3ad6b8ee64a936b78b1af3a2535d96c68ae` |
| `s4_h3_cache_2560/run-1/post_run_gpu.json` | 3270 | `50a56ef7c46e637ce6e02fa66cf11818e49f4c052a6fb0849dc437a4a480f044` |
| `s4_h3_cache_2560/run-1/post_run_system.json` | 216 | `23c086adb2b4e19e337819a72cce36888df6bbe095b7650b497e1a6784270420` |
| `s4_h3_cache_2560/run-1/pre_run_gpu.json` | 3144 | `1402156d6e9068e7626ee6fe9cc4411a7b68e8e391da921c40bc6ef561c129e8` |
| `s4_h3_cache_2560/run-1/pre_run_system.json` | 216 | `da7891a0adbd9d99c40f663673f4d7b90a4ee2006c0e56c32166889262f5b427` |
| `s4_h3_cache_2560/run-1/run.json` | 4496 | `92391ea12d946133de27a0d527615b336a24ced3ed96ba78dc8e4533e8b6f62c` |
| `s4_h3_cache_2560/run-1/server_stderr.log` | 40568 | `9c7da7ed4b7e71030408f88d6b8340537ee61a8a15f29d0c9019eedf549aa9e1` |
| `s4_h3_cache_2560/run-1/typeperf_proc.csv` | 2096 | `0736c84f0c72504894bca118e8e467b9c90562fb9e096dcf7122d42d7671ba77` |
| `s4_h3_cache_2560/run-2/client.json` | 3851 | `d9f5f5c64181b2978f6154559cc7f32f5b206ada466f48cae7daeb3a73019bbb` |
| `s4_h3_cache_2560/run-2/dmon.csv` | 4119 | `3ce24b11eeab55643a7a46773e51c8e50a0f5ddf9c5e6da1806e28c7c0805e1c` |
| `s4_h3_cache_2560/run-2/post_run_gpu.json` | 3270 | `3bcb3d442468e511b22958fba09b56583d3250665ae9951f3cff3d76a4f0f7c6` |
| `s4_h3_cache_2560/run-2/post_run_system.json` | 216 | `b809017a85f9c052df698fde80a063dd854fb1ddb20e8e160d77e31d8a53cf12` |
| `s4_h3_cache_2560/run-2/pre_run_gpu.json` | 3144 | `15ce9a56354428aa09eadb62390d5d214f5dd8106bcf9250bebdf86929cd2386` |
| `s4_h3_cache_2560/run-2/pre_run_system.json` | 216 | `0575422bd13f4bb9b6935c84800dc4ccf209ca97eda5c260150071601d4d682e` |
| `s4_h3_cache_2560/run-2/run.json` | 4506 | `e818b901be4127a3d35ab43ad0e555772926d7b9cae4b62f16aa165835a4a265` |
| `s4_h3_cache_2560/run-2/server_stderr.log` | 40570 | `0b80b676211cad73c62902a37dceba56acdda1f8f8972cda45c0882d81f3750f` |
| `s4_h3_cache_2560/run-2/typeperf_proc.csv` | 2190 | `f11d8f853b36f519399f2d69d6cb7e355924ab30ffed4dd736296066c8405e1b` |
| `s4_h3_cache_2560/run-3/client.json` | 3848 | `564506c21a60b6082b4dc6a83375ef8fae99452a27fdfc403dd12b0470396716` |
| `s4_h3_cache_2560/run-3/dmon.csv` | 4119 | `04acc85ec60a424eac54c8c34007ea5d296edc80daed362602ca48d20059c20d` |
| `s4_h3_cache_2560/run-3/post_run_gpu.json` | 3270 | `807cec5f563ebbdfe61093a2161af007a847db9dedc632109b33aa1dd69bea5f` |
| `s4_h3_cache_2560/run-3/post_run_system.json` | 216 | `cba9f68f2cebdd4d02017851bc43b35c4fa65833c318b847159e774b4783a3fd` |
| `s4_h3_cache_2560/run-3/pre_run_gpu.json` | 3144 | `2a6c1d8d255cfbf42532d833529684b1c8150006093c2dd1137796fce613db6e` |
| `s4_h3_cache_2560/run-3/pre_run_system.json` | 216 | `4cf17e3d732d8f4e340c3c44b8430cdcf3fb7cd1740aa6283558afa68485af25` |
| `s4_h3_cache_2560/run-3/run.json` | 4503 | `bda3601213e02a4435b494e0a61116144f9e4f7a262e7e430b2d24c37f824f27` |
| `s4_h3_cache_2560/run-3/server_stderr.log` | 40570 | `96f2e680fd223d15512a3ad0209ede232ea6927a6e2740bef71a058d13875b69` |
| `s4_h3_cache_2560/run-3/typeperf_proc.csv` | 2096 | `9ec154555230394dd0ea4239036630c30a711a25c3aafd432666b1db0ff9a5f4` |
| `s4_h3_cache_3072/run-1/client.json` | 3846 | `7d1b721ee78ed17864848483e1589e8a831fae9f9da75a2478b4984688cf5bd3` |
| `s4_h3_cache_3072/run-1/dmon.csv` | 4119 | `3c6aadd33e40d7d20cafbb44985cba189ba0b0a49c6fccb27289d5bab3b723ff` |
| `s4_h3_cache_3072/run-1/post_run_gpu.json` | 3268 | `681a01b6604d9b4abc25ecbfa928e7cdb4fb02928c3b7b7bd5acae2301a38dd5` |
| `s4_h3_cache_3072/run-1/post_run_system.json` | 216 | `fcf4c0017f0a58363c5de64f3f57ca86236f68159233afcd1ab6660a0b855ba8` |
| `s4_h3_cache_3072/run-1/pre_run_gpu.json` | 3144 | `d62ad3b0e991a46be79a616a8715a41e92eb4cb6ec87a3e7aa3f74975cf0753d` |
| `s4_h3_cache_3072/run-1/pre_run_system.json` | 216 | `70c40b8b53ac0d1a25ba357618031f177b016b784956f80cb9835b6eeb0eeec5` |
| `s4_h3_cache_3072/run-1/run.json` | 4500 | `2a2f5fe65130ee0dfcf41ad0df91fd5e76f36ed278d6c27b3ad5894043affaf4` |
| `s4_h3_cache_3072/run-1/server_stderr.log` | 40340 | `5314b01f7e5d851c83562c187081c94f0c3bd2c852a45e81ee4cfa820f38cb5a` |
| `s4_h3_cache_3072/run-1/typeperf_proc.csv` | 1955 | `8d09b5857c73346499fc29ead1e2f0524c522ef188615617e90a6d0037f5201b` |
| `s4_h3_cache_3072/run-2/client.json` | 3839 | `677eeeb1908534dfd184178d8dd8a949c7be5b68842cb53c7a7e9b664a489f84` |
| `s4_h3_cache_3072/run-2/dmon.csv` | 4119 | `87c81dd019eaf3bdf4ede4da82f7118a8a785d0646d8d4d735be06931493ee71` |
| `s4_h3_cache_3072/run-2/post_run_gpu.json` | 3270 | `3406991ab0fc7a665bbb0490161f2bd04473a71b12460b60c7f2bbab4e7c6bf8` |
| `s4_h3_cache_3072/run-2/post_run_system.json` | 216 | `1be5cf6655c87ab53c7487de222248d659ac7f284ace195ef5b74071984fb14c` |
| `s4_h3_cache_3072/run-2/pre_run_gpu.json` | 3144 | `a1baa80168f3370d8c01f7aeeca93c19949e0c5a013e5083faf4dd806d410517` |
| `s4_h3_cache_3072/run-2/pre_run_system.json` | 216 | `b6b5f2a7f5ffb9bfb90bc1072b3623fc8c2a3f9520947b051851f5f16c6c9bf7` |
| `s4_h3_cache_3072/run-2/run.json` | 4494 | `1afc802b4239bc80bde6a934c16f7954dceaaf9b2f5fd2182187687214e42933` |
| `s4_h3_cache_3072/run-2/server_stderr.log` | 40340 | `1f38d847a2dbea129f39d8f6e108b071099cb4907124e84202b3e8025decf5ba` |
| `s4_h3_cache_3072/run-2/typeperf_proc.csv` | 2002 | `84a7cc473ac36e6d8e2c998597fa411b17a1e459e197f54cb50bb5d833582794` |
| `s4_h3_cache_3072/run-3/client.json` | 3846 | `7565282b8ad6d64ce478f8c7ec278798b4b288ab0977625ac1032bb57a0d0e93` |
| `s4_h3_cache_3072/run-3/dmon.csv` | 4119 | `2822cf327959125aca8951160a8aa3ad1ceb1ba68da6ddc078b91301ac1713a5` |
| `s4_h3_cache_3072/run-3/post_run_gpu.json` | 3270 | `85d3ad6093287336607f19233d880ce9971cf669ddfa0d8fd7c4ee9ebc7de5a5` |
| `s4_h3_cache_3072/run-3/post_run_system.json` | 216 | `3e55747e59bf0cac5930b650f5e50ca1dcb76712ad785cb6c382b5a1b779f999` |
| `s4_h3_cache_3072/run-3/pre_run_gpu.json` | 3144 | `42e720cae336ababde05a755dd128be87e06b189264689fa093d910870ca6c0c` |
| `s4_h3_cache_3072/run-3/pre_run_system.json` | 216 | `164dd3d8238c4c5d4eaeedfc6741a7fdceb280aedc2634cf2dc08bfc1d73ba17` |
| `s4_h3_cache_3072/run-3/run.json` | 4501 | `240ea4465db9ca0c9766888a030e6bd65e133f799a480c474ba2f512111f3d0d` |
| `s4_h3_cache_3072/run-3/server_stderr.log` | 40340 | `cea8af7bd249afb1244f0fb3b2126d39d57f2fb8ad8af3168a1d353d44a52932` |
| `s4_h3_cache_3072/run-3/typeperf_proc.csv` | 2002 | `871ac1e5372834efbc8348fbf347018a3d3df882c20f6cd235e6265ec091e93f` |
| `s4_h3_cache_3584/run-1/client.json` | 3841 | `7c6922623ff4ae8fb61cf23454b223a2ef2c14e5794d90a50ead343d7ee26531` |
| `s4_h3_cache_3584/run-1/dmon.csv` | 4119 | `8f8f802e1937083258677c844ef70b503e7d610c0b7c180a00dacdb6ea0dc35c` |
| `s4_h3_cache_3584/run-1/post_run_gpu.json` | 3268 | `2bb6d14616c4635371c64405119a0732e4a8e4f9a4aafbee9dbc8a1d56ca0fb9` |
| `s4_h3_cache_3584/run-1/post_run_system.json` | 216 | `972c39c0eb82c04d53a1350e4cdc647fedec86ee1048a76baf9d566bb5b0d07e` |
| `s4_h3_cache_3584/run-1/pre_run_gpu.json` | 3144 | `b53d53401e6145d81fa1574e909c0847d51fa010c1621ed6eb74dd3bfd57a823` |
| `s4_h3_cache_3584/run-1/pre_run_system.json` | 216 | `371f673fb971604582a6e1f96ec55cb9915184d9a84d5ed2135d45833df9eab5` |
| `s4_h3_cache_3584/run-1/run.json` | 4495 | `3652b834a5abb0e4c7e6c07ab4f3a4d61ff666681d2055f04f944ab9513937ba` |
| `s4_h3_cache_3584/run-1/server_stderr.log` | 40357 | `20a48016e63653806881cb88a213e941038fa780c40f7b78eb5e7c0bbbda3928` |
| `s4_h3_cache_3584/run-1/typeperf_proc.csv` | 2143 | `0615174b46cd00acf4824ae6f5862a41bd677fc7a07d604324f523942a18e28c` |
| `s4_h3_cache_3584/run-2/client.json` | 3838 | `413d7da1c9ea23183787eb4ef5b7742fbeb138fb2fe45fd1774cd6cebd801cc6` |
| `s4_h3_cache_3584/run-2/dmon.csv` | 4119 | `3306f5813dab82c67dd2ad098388416af3b8baa7c6adecceb605a6f5f57a3159` |
| `s4_h3_cache_3584/run-2/post_run_gpu.json` | 3269 | `84a1f9af6cad20bb0372e6f770a149d70ca6f927070c3f20fc11020939051668` |
| `s4_h3_cache_3584/run-2/post_run_system.json` | 216 | `16b20a1c38514a89bede0eff65618e5be052903e2d51db4add65549148c02d3f` |
| `s4_h3_cache_3584/run-2/pre_run_gpu.json` | 3144 | `6a2536e882d92ad5bf875179e04bb1f91f00e555aa24df63c3121b89a1b020b1` |
| `s4_h3_cache_3584/run-2/pre_run_system.json` | 216 | `7f306346c631fb613694d7309a81ed2650339dfd9e705f8659539598d207fa1d` |
| `s4_h3_cache_3584/run-2/run.json` | 4493 | `c56d244d4914075987a1644c1272ea9b89194656d919c824c6fc9aa6fa29ad60` |
| `s4_h3_cache_3584/run-2/server_stderr.log` | 40357 | `9652efef22d1d6b3eb7d2ef832b774cb947579aabda2459bb064da8ddd854211` |
| `s4_h3_cache_3584/run-2/typeperf_proc.csv` | 1908 | `ccac184eb2aee356c3b941207c12d63043e146a626c575007a7dca77306dd360` |
| `s4_h3_cache_3584/run-3/client.json` | 3837 | `c68a54d476771d4e01e526035d5c9dac674956cbc9357a54ffc885a1d36905bd` |
| `s4_h3_cache_3584/run-3/dmon.csv` | 4119 | `2fec49e8bd6ff273eae4a075e8edebeb4e442058de729819f8f03b771304361d` |
| `s4_h3_cache_3584/run-3/post_run_gpu.json` | 3269 | `2e2b3c6cda699f4c35caf898475e971285b5febb02bb36ad8ce8daa7bae900ec` |
| `s4_h3_cache_3584/run-3/post_run_system.json` | 216 | `88265a4bc1e84130be68750822eacbf333938065a8e535918dc7b385652a6c12` |
| `s4_h3_cache_3584/run-3/pre_run_gpu.json` | 3144 | `e83c52ffec20a00007ec6f1e3aa909679bd8544456d76c4f18964a583b10082b` |
| `s4_h3_cache_3584/run-3/pre_run_system.json` | 216 | `a441692900b040ba58327bc9c04d855b646945c3a70a1f8ffd2d0e560509b04a` |
| `s4_h3_cache_3584/run-3/run.json` | 4492 | `791bd7f8a85ce4d47a87f79b2ce1450af1f166631399d3528eb9b4892f6eee3d` |
| `s4_h3_cache_3584/run-3/server_stderr.log` | 40357 | `27b2520976e2a2277e9de2dc69cdde40eeaaeec3b4a7a89c9e5057babbdf9302` |
| `s4_h3_cache_3584/run-3/typeperf_proc.csv` | 1908 | `018478e774edb0ab17edde1b9207cd519f0b2c2921f47907be3d3345bd0fd03d` |
| `s4_h3_cache_4096/run-1/client.json` | 3852 | `7507df801c5b83422702a056bc2573e8464f76804eec4766aee30fa58608c3dd` |
| `s4_h3_cache_4096/run-1/dmon.csv` | 4119 | `3b6065a5d0fc39d948e1e89b1ae3c3cc9abd9791211dacf4e7f2f9d86a9a7924` |
| `s4_h3_cache_4096/run-1/post_run_gpu.json` | 3268 | `907ec33e869093346770b6b5a0410ff76952be998d5cd37c1ac3adad69726419` |
| `s4_h3_cache_4096/run-1/post_run_system.json` | 215 | `a61603996a64e1734cc71928393e18aef322a6d01f9a1b9ddc0353a959781efd` |
| `s4_h3_cache_4096/run-1/pre_run_gpu.json` | 3144 | `e47d1aa6a0e81ccf1bd999d038e01360be571e908d792c9fcb924709f5580f95` |
| `s4_h3_cache_4096/run-1/pre_run_system.json` | 216 | `2460df5d2528dad71d479c5667939a134ca053dcce8617b205cda0afdc6d7776` |
| `s4_h3_cache_4096/run-1/run.json` | 4506 | `4b974b02cc1fff517b9017b86ffc7195b83f8288bf224fdf5369c4c462f8fbb9` |
| `s4_h3_cache_4096/run-1/server_stderr.log` | 40357 | `69bc55024b04a6307b4451c60e2e4b44be370cf0ac44aadb85a1fb61e29a1ca0` |
| `s4_h3_cache_4096/run-1/typeperf_proc.csv` | 2002 | `70082f9cdbb769344437c55d06f923c0a4ba9ad02c49094e62edf091096815a5` |
| `s4_h3_cache_4096/run-2/client.json` | 3848 | `5440b94eddcc8b74d57c2b059796000b25005c427cc08516e7cd65e376c66e59` |
| `s4_h3_cache_4096/run-2/dmon.csv` | 4119 | `d1c4f00dc3ddb82c209ac08da09b7bf242bf0c4fc73c9e12d75d0b2e43f38e94` |
| `s4_h3_cache_4096/run-2/post_run_gpu.json` | 3268 | `71be4efe5b02c8bdc78ef03f99f475485a4607c15120a3e2f67b599b48dae83d` |
| `s4_h3_cache_4096/run-2/post_run_system.json` | 214 | `a6e190629c5dab588a288eca41c255edc0ef362c90e7b8a51bf1d6fbbdf12586` |
| `s4_h3_cache_4096/run-2/pre_run_gpu.json` | 3144 | `4827bce29c592c70b2150ddb2a24c1ba28b49c19e47872c67d4b9b039d7e3d95` |
| `s4_h3_cache_4096/run-2/pre_run_system.json` | 216 | `5ed9acdf97fe281fe6d0af39f9cbc92c775090c0f7b7d2a090dceec81463ef0e` |
| `s4_h3_cache_4096/run-2/run.json` | 4502 | `166cdb74126bf534b70e3b7cd56c0a4a9253fb6d964a0c463d451b0ba9863cf1` |
| `s4_h3_cache_4096/run-2/server_stderr.log` | 40357 | `182c7e365ca3a77400d40c2d66374530137d6c5c7a9a59c7b64d13311b9aaff4` |
| `s4_h3_cache_4096/run-2/typeperf_proc.csv` | 2096 | `bac94fbee515b63d4207b4da6180248a0a91be7a36295e68736711443ab38e14` |
| `s4_h3_cache_4096/run-3/client.json` | 3838 | `f3d99e5913ba0e723563f47defdfe6ed13f47fc6427e97aa8296cf912fd7e4f9` |
| `s4_h3_cache_4096/run-3/dmon.csv` | 4119 | `f3da81ab54c1c06550b68cd1df10750d76cc085d869e7b959795824f25f60ebc` |
| `s4_h3_cache_4096/run-3/post_run_gpu.json` | 3269 | `dfd0ef3795c582b04406ba81900bda0f3e7784ce0c3afb561bf4be5c936b7077` |
| `s4_h3_cache_4096/run-3/post_run_system.json` | 214 | `adf6ce5bf39472d177c2961c92dfe317edf977522a7c6f86bfcd6ca2c1ab2904` |
| `s4_h3_cache_4096/run-3/pre_run_gpu.json` | 3144 | `95cb04eced90b6156fdec6026e943ca874b8b5aa92d0e5e88a655f5346a517d7` |
| `s4_h3_cache_4096/run-3/pre_run_system.json` | 214 | `c2b88b3fe3bedf3e7859b946f154a248aec3ab75cf201e2627ae5b971946d069` |
| `s4_h3_cache_4096/run-3/run.json` | 4493 | `830ae001ca5b022585d202f1e8d670b69e59a57aa67d136d6e20e781ccb4fe5d` |
| `s4_h3_cache_4096/run-3/server_stderr.log` | 40357 | `584e0f6bbd95956ee5812723b54303b782a77b329d5ad3b4376c6493c1d0d687` |
| `s4_h3_cache_4096/run-3/typeperf_proc.csv` | 1861 | `c469bbd4b4cd79e7e497d948ba2bd3b0a94c420410aaf340693cf3f524b57898` |
| `s4_h3_cache_4608/run-1/client.json` | 3857 | `356511fa75ee34a6fd76c4d5a91e73200f07656a30788ba812cb3651f3a10ed3` |
| `s4_h3_cache_4608/run-1/dmon.csv` | 12357 | `948bcee96e238dd1177e5e2956e327ae27635e33a78ebd83df9094cfcaa2e000` |
| `s4_h3_cache_4608/run-1/post_run_gpu.json` | 3269 | `3c71c1681895cbbdafff7787585a73c910ac787601bc55e82250a0c8848a8394` |
| `s4_h3_cache_4608/run-1/post_run_system.json` | 215 | `05f73a7e75ade89e8111392b75b3b21fa9b98d2c85dd27918b0937d377835b65` |
| `s4_h3_cache_4608/run-1/pre_run_gpu.json` | 3144 | `ef883c1a3c75ee76d96cccf1d487a1d6838bef5ce9eefd3deb5e0d2f9d061ebb` |
| `s4_h3_cache_4608/run-1/pre_run_system.json` | 216 | `0bf6eb4fbfb6ba73c1e5f5ca5f1fa9d0bd1c6a45b544b6025369a701f176ff35` |
| `s4_h3_cache_4608/run-1/run.json` | 4512 | `6829975f3ca0ecdc8bb9b8153a763f2f67b05687771f803266677dd3dca11897` |
| `s4_h3_cache_4608/run-1/server_stderr.log` | 40672 | `9732cc4c81f7a40c4bc5084fdd92cf222a0a8e1f9bfa7af73e005c5e6ebd3324` |
| `s4_h3_cache_4608/run-1/typeperf_proc.csv` | 3506 | `cb748f2713e32cab9c6a186ffca600e7c418436442ecb8845afcb7f3158efd97` |
| `s4_h3_cache_4608/run-2/client.json` | 3845 | `4dd9603e9343ce050272191129da0471a6134d7693c731ac5d859dd27d2f9e12` |
| `s4_h3_cache_4608/run-2/dmon.csv` | 12357 | `a7ff6ef8ebd675b8a16331f87c822cdc72362c3a8bf24349624a16d88dc71cee` |
| `s4_h3_cache_4608/run-2/post_run_gpu.json` | 3268 | `f637dfb6fcc89b4409905db7fc1e52369cb16f47336feea56411f0e4ca6e10a4` |
| `s4_h3_cache_4608/run-2/post_run_system.json` | 214 | `b2b4fdb490337277cd0171fc0eb45fc1eca464add28a9358e9d8f5649c33590d` |
| `s4_h3_cache_4608/run-2/pre_run_gpu.json` | 3144 | `f98ea22a5027cd62b4e5a02d74f6cff2507c7f9db1cb8e1a2553ae69231cacf5` |
| `s4_h3_cache_4608/run-2/pre_run_system.json` | 216 | `0339a53ddd0511538040b44cf2bf2dc3758f4cf1062d64382754bb6d11b4df60` |
| `s4_h3_cache_4608/run-2/run.json` | 4499 | `671b4f3c86828901dc437d1e6a70b3c07b871a3a891a60922692727597dfca06` |
| `s4_h3_cache_4608/run-2/server_stderr.log` | 40336 | `89e879bcbad05742d112db3995044b874db14388af034959a4ef6335eb9b51b3` |
| `s4_h3_cache_4608/run-2/typeperf_proc.csv` | 3600 | `01e9e9bdaad513d16466ba8e4c40324f73897604cf985b60a33a820a96b98c23` |
| `s4_h3_cache_4608/run-3/client.json` | 3839 | `a0a60d92c889f01872a6a98dcddbd8122f0bb91590c24eed1319d0f857ea3e33` |
| `s4_h3_cache_4608/run-3/dmon.csv` | 8238 | `8c546824e4fa81d8d0bebd26f05cd22d987271bbc04b410ebdd62c0b2c928611` |
| `s4_h3_cache_4608/run-3/post_run_gpu.json` | 3269 | `f4ec774e80de00827c13f35caef20a585540c9f37edb45546c8ac8f349accaf1` |
| `s4_h3_cache_4608/run-3/post_run_system.json` | 216 | `98c2e64cfade98710b2f4d1f02e1e40c3c38baa398374093d3d11048a4dbcfd0` |
| `s4_h3_cache_4608/run-3/pre_run_gpu.json` | 3144 | `0234c05690e8760f722595bb5a5b801093f70c550203cc300cf586fcc0edfae4` |
| `s4_h3_cache_4608/run-3/pre_run_system.json` | 214 | `a5132b4b22288bc27cafd9fb0c7ff95863255c4662acffa2b232ae722e345657` |
| `s4_h3_cache_4608/run-3/run.json` | 4494 | `6d8f47ac5783621a080657b5856bc444da747ba2ace944bac6284250a4b077bf` |
| `s4_h3_cache_4608/run-3/server_stderr.log` | 40568 | `712df782d760c54f1d26cb22e70807fff138b518edc3b77db2aaf39b4abcd0f4` |
| `s4_h3_cache_4608/run-3/typeperf_proc.csv` | 3177 | `e9393ead775636f4402a002401ebf097470ffc2bd13f3b77fb7a01313884970d` |
| `s4_h3_cache_512/run-1/client.json` | 3849 | `d9d800736fe09d2e88dc775b580affebeed48a1386fddc011aef76bdb11df3ca` |
| `s4_h3_cache_512/run-1/dmon.csv` | 12357 | `bf425c90c55ad5d59060b3d501ee42f277151b44f8f7eb49974d4e3443673f34` |
| `s4_h3_cache_512/run-1/post_run_gpu.json` | 3270 | `7a0ba66e58b0fa23801dedacc605b5248881dd2182567274a69e79af45660650` |
| `s4_h3_cache_512/run-1/post_run_system.json` | 216 | `3c2fe803025af5de5664f9870d145a76bcb548b74bfdf433e6cd11938dbd61d7` |
| `s4_h3_cache_512/run-1/pre_run_gpu.json` | 3143 | `4b69c5162f86f370056b760dc9ecfb636e9248340fba8869240d26ebd87c7875` |
| `s4_h3_cache_512/run-1/pre_run_system.json` | 216 | `18782844b4df58b4220da4feac02334932c3ccc48c8667ecf802829464637544` |
| `s4_h3_cache_512/run-1/run.json` | 4502 | `256faaf4667a922c77f1967d0eae142b35a05a2ce4faeb48e0ceb07149810758` |
| `s4_h3_cache_512/run-1/server_stderr.log` | 40988 | `139a24e2e4e77ce9a1e9ce0c60f83969ab081a05785590ea5df7fb1e4a359051` |
| `s4_h3_cache_512/run-1/typeperf_proc.csv` | 3553 | `1be7d05553c063f3751e04815c697312279333d7503fc5131fb10c7b9bd42819` |
| `s4_h3_cache_512/run-2/client.json` | 3842 | `15a9969bbe5df8fb5f62a9c70b890217924fda33c71d9ec3c86750821d13f8ad` |
| `s4_h3_cache_512/run-2/dmon.csv` | 8238 | `8200fd2572796fea96346d7edc24707e68802c598648a208821484503aaf6c88` |
| `s4_h3_cache_512/run-2/post_run_gpu.json` | 3270 | `c71e6d7a07eda84f3f4dafe5ac161c3bfafe168b04af9219b90a675a155f2f5e` |
| `s4_h3_cache_512/run-2/post_run_system.json` | 216 | `045a253c2adc39b1a74ce2b42587142d7304b2c2253f0230cfe116e31fce9c42` |
| `s4_h3_cache_512/run-2/pre_run_gpu.json` | 3144 | `44ed05712af4178b624476ce230b349d85f78831d1c5193afa440e86d1897f84` |
| `s4_h3_cache_512/run-2/pre_run_system.json` | 216 | `31e21da62e8f212b827a0fdd8d2d0c771eb5e24f702c5500a7b95c050c099338` |
| `s4_h3_cache_512/run-2/run.json` | 4495 | `1c9264beb3b692830e5b8e83755d0826065ab4e77bfe82b7c26fc53a0eeac470` |
| `s4_h3_cache_512/run-2/server_stderr.log` | 40988 | `f8433fa3b65dbbb74b4efb15bb77e0e96b34b9a8159f3d4233b92a161381f1e5` |
| `s4_h3_cache_512/run-2/typeperf_proc.csv` | 2989 | `c58135adfce047dc37d76809d001a15945d5d32670a987bba2e5d7461c3d8fdc` |
| `s4_h3_cache_512/run-3/client.json` | 3849 | `f2afe1b378a762d4f0e45abce37450897bd9a16e050e9dc8ddef2fe76d2a1268` |
| `s4_h3_cache_512/run-3/dmon.csv` | 8238 | `43c16b8bd5d31edafeb58daf6540671fe23d429d591d2184cfd281ed3d9d6f3b` |
| `s4_h3_cache_512/run-3/post_run_gpu.json` | 3270 | `ac2cbbdc0c88e1869f4d6c04649f91e78989f92196c78d23f1b5c56921f7d84d` |
| `s4_h3_cache_512/run-3/post_run_system.json` | 216 | `045b3c039c7c25eb56598e83fb1776f3d4229749ffaa71a4e369cdf5a5cb27a4` |
| `s4_h3_cache_512/run-3/pre_run_gpu.json` | 3144 | `e27240385e40bf05f72f8ac4fa8a16e5841a0599a9cb7e3b8b12c7ef2fc90d94` |
| `s4_h3_cache_512/run-3/pre_run_system.json` | 216 | `0b7365ec89733b954a181a16d66abbf49af53fb4e52374d97278ee0bdf0cb237` |
| `s4_h3_cache_512/run-3/run.json` | 4502 | `6b1effb79e0fefb9c9d7f0a24bd56a0b2a6e7894613185e37b43a026d63a69e3` |
| `s4_h3_cache_512/run-3/server_stderr.log` | 40988 | `9c870948b07978b50f89ca93fdb7032e86663fe4f8876c6cfcaeb3508a31c5b5` |
| `s4_h3_cache_512/run-3/typeperf_proc.csv` | 3036 | `e7aec3ee31946c97c4b8e009562c2e8da37615fe1ecf853c0174ac5f21bb4dfe` |
| `s4_h6_ctx_16384/run-1/client.json` | 4830 | `d61f6333503b53048100328baf553ca4b9a956afbdefec4d7fe584bfbfbea4d1` |
| `s4_h6_ctx_16384/run-1/dmon.csv` | 8238 | `55b3e04780c6e9fc74ae9779c4637d2510803b33e916b1b6767dee6cc4b6064d` |
| `s4_h6_ctx_16384/run-1/post_run_gpu.json` | 3269 | `64cf1aae9ce593fb47e21685b67a0c7dc03e1b51e7101e9a1d826922bfbe01ad` |
| `s4_h6_ctx_16384/run-1/post_run_system.json` | 215 | `a29620d017c955770d18789bf6d413b4d8ff88e86740279067b366efdb94b97a` |
| `s4_h6_ctx_16384/run-1/pre_run_gpu.json` | 3144 | `98a92896847f9794ca689132028cef4faee7b30821b31055dd10ff36c3f9c419` |
| `s4_h6_ctx_16384/run-1/pre_run_system.json` | 216 | `5ea99b861e2e5ac01540e47e821faf644e91f39fae1587845a2957870d411e38` |
| `s4_h6_ctx_16384/run-1/run.json` | 5532 | `6c633623573b22e4165484a7a5f2761ed0a82543aba3b227c5447bac69466ff0` |
| `s4_h6_ctx_16384/run-1/server_stderr.log` | 45232 | `45104c6a362bea44d0734cad03fca12d08ab33483755b676474aebf4eda5d5a4` |
| `s4_h6_ctx_16384/run-1/typeperf_proc.csv` | 2848 | `462000dabac0ba23fb7dc759cf6c6201cd342c9ff39faaa27a452fb546818c0d` |
| `s4_h6_ctx_16384/run-2/client.json` | 4832 | `07880ec2b6a6981b7a2b09ce023ac6afa5635be280fac0e6ec143cfa1daea631` |
| `s4_h6_ctx_16384/run-2/dmon.csv` | 8238 | `fd07c056394fb753b615e6c226bea08d6a3a3dbd9f8bb80e47230b482a6390d1` |
| `s4_h6_ctx_16384/run-2/post_run_gpu.json` | 3270 | `485ff42805380dec5ae1829f49c1102f30b75a20e540753efe3c804d37049798` |
| `s4_h6_ctx_16384/run-2/post_run_system.json` | 216 | `2803bdbff908ecf31f21a72f278f7587bbe74c653c37e6e6acb350bbd3015ae3` |
| `s4_h6_ctx_16384/run-2/pre_run_gpu.json` | 3144 | `1b8ccb17f3c29dfc69087fa087eb13883ffbdc691c63e0c01dac6d0ab19da97b` |
| `s4_h6_ctx_16384/run-2/pre_run_system.json` | 214 | `6019b41ade294cd09c59fc2b69fbd7cacedd5ed682ecc36078accbf56a4db314` |
| `s4_h6_ctx_16384/run-2/run.json` | 5535 | `3caa39da5dd5f4f581a3a92e5c14ff7d09dd58c4df6e16d7d1f03d6a31dd11a3` |
| `s4_h6_ctx_16384/run-2/server_stderr.log` | 45232 | `c36107ef3294082a6e9a159cb7a5a148ddc360130fa0a20f69a58ef06b607b32` |
| `s4_h6_ctx_16384/run-2/typeperf_proc.csv` | 2848 | `c5cdbf56fe6014a1db984e3253475f8c6655225dae5963a00dbc9819dab54b08` |
| `s4_h6_ctx_16384/run-3/client.json` | 4834 | `5e653df60f94ca2b7349043cbb8536ef7f2e7dfca643a608d39329ad89cb9437` |
| `s4_h6_ctx_16384/run-3/dmon.csv` | 8238 | `8c2db896abd2e1c67a0abef2d4f53b774cbfffe86dd0df0dbc869b30b8695e19` |
| `s4_h6_ctx_16384/run-3/post_run_gpu.json` | 3270 | `52f218b4c6ad62fab672072beb9bebf0bf8234ef48b7b1db85fda665fda174cf` |
| `s4_h6_ctx_16384/run-3/post_run_system.json` | 215 | `5d5fd361803e63233733cae37ad1330e2a555871bca2d6b69b5d160eca5b8abf` |
| `s4_h6_ctx_16384/run-3/pre_run_gpu.json` | 3144 | `0e005dfcafe610e33c546951d3d706d1009afaeb25025614155c02b702d3f28f` |
| `s4_h6_ctx_16384/run-3/pre_run_system.json` | 216 | `4951e8d96f58c504dfbc3591512e3e208e2725b823436d902152e084289be113` |
| `s4_h6_ctx_16384/run-3/run.json` | 5537 | `f26feaa20247fed34e2dee8d3e378edcb593e17f83c9671c1ec10809e5f74e51` |
| `s4_h6_ctx_16384/run-3/server_stderr.log` | 45232 | `22c39cf1100036de8ac1320d01a078968a1288861f4f589707eee794eff119d4` |
| `s4_h6_ctx_16384/run-3/typeperf_proc.csv` | 2848 | `f1b6505f2a927e819518039dc20f4ef3716f4e3137910abf827ab42b9376f832` |
| `s4_h6_ctx_32768/run-1/client.json` | 4838 | `4c3776d442f1989a4201f31b4cdc24240c50e57eaee61242b193002380ff582a` |
| `s4_h6_ctx_32768/run-1/dmon.csv` | 12357 | `d3e04c4588184025bb009f137f4eecf26c05d529d654a5e03d0f9c1041f3010c` |
| `s4_h6_ctx_32768/run-1/post_run_gpu.json` | 3269 | `a57755ffa73f2e5fc05f10e7d6e2241e9df13f96dacc2b6d24f8fa8fa0c314ea` |
| `s4_h6_ctx_32768/run-1/post_run_system.json` | 216 | `501615ab05d9a3c0ca3f0c1b630ed4f03e77aed89569b0f3719fa87dfbc7a9d0` |
| `s4_h6_ctx_32768/run-1/pre_run_gpu.json` | 3144 | `d34524a360b8f47b1f326fff2c69dedb1ee7f35f0a249ccaf87756c52aca60f0` |
| `s4_h6_ctx_32768/run-1/pre_run_system.json` | 214 | `a91e9d8928f4ee2e571f95561d4dadd18128a46ab7e5eba86fb0ddb6bf234002` |
| `s4_h6_ctx_32768/run-1/run.json` | 5540 | `dd58e860957a552a20fc6ac4d9a6aed576fdc87525908781962c00e81c40a9cd` |
| `s4_h6_ctx_32768/run-1/server_stderr.log` | 45333 | `ec3fa5c48d66c40507ede6dff3ebf09cb457efba2e0a1b4dff668ab3ab95b453` |
| `s4_h6_ctx_32768/run-1/typeperf_proc.csv` | 4023 | `153499735ced876ba860fd8f580e6a497ea2e713deea577c4932323dd8673175` |
| `s4_h6_ctx_32768/run-2/client.json` | 4826 | `0665f5ea5a5b277cfb81436079205ae3bbdfa1d4de4c2214e81264fedc06df51` |
| `s4_h6_ctx_32768/run-2/dmon.csv` | 8238 | `cbd96b7582512760a4211ff48ebcd255cf1fcb5937e4a90e4ea1c9c2da7c6fcd` |
| `s4_h6_ctx_32768/run-2/post_run_gpu.json` | 3270 | `1ba733da0aad46b38f8d10c9eb9f78f0fbbd10c8864c6a4773d113da74be776a` |
| `s4_h6_ctx_32768/run-2/post_run_system.json` | 216 | `05d7b76858a1c692e3f809dad05453a1307da6eb58ef5712ddb4d482ca607266` |
| `s4_h6_ctx_32768/run-2/pre_run_gpu.json` | 3144 | `ef4e3824236b427910863bc7d85d7e0050a18429703e7c504beb88836b60b27e` |
| `s4_h6_ctx_32768/run-2/pre_run_system.json` | 216 | `cf0708d9dcc38ffab051669228a8572cd414223c907fe1421becc071de66fe3a` |
| `s4_h6_ctx_32768/run-2/run.json` | 5529 | `60671ab0e229fd71f8fe3998d6fad2bf6bc96847f4cc2f592a75557d9ed51c45` |
| `s4_h6_ctx_32768/run-2/server_stderr.log` | 45231 | `087bbd24728f7aa8d46e80a352fd5b2b2b8d8f1b1d84fdec4c4c471ec55b5f3e` |
| `s4_h6_ctx_32768/run-2/typeperf_proc.csv` | 2895 | `2c0a5d9afc0fe15f55a1a33bac7e8ee354ffecb04ea580639fc450a6a301f0d6` |
| `s4_h6_ctx_32768/run-3/client.json` | 4836 | `17222145a27d1e7f39c22c3390c311385f3ca0f22d45a9143ab2e0e694d4d607` |
| `s4_h6_ctx_32768/run-3/dmon.csv` | 8238 | `ad2aa48b73b3c8fab2a7b37a096568d6489c36d38cc69e13e51484de46dba714` |
| `s4_h6_ctx_32768/run-3/post_run_gpu.json` | 3270 | `942364b764a441d15269d8888b734603b5fe71ba55d41a3f19dece6f6d8c4486` |
| `s4_h6_ctx_32768/run-3/post_run_system.json` | 216 | `a1eb377b21d4ea32a84f22b0efb94e688692fc2dce95408aa92c57d383635c3d` |
| `s4_h6_ctx_32768/run-3/pre_run_gpu.json` | 3144 | `fb5c31e3ef752e3567b212f03bc6e019f5e96121372245733ba8347bc3c0c23b` |
| `s4_h6_ctx_32768/run-3/pre_run_system.json` | 216 | `7522a0fe302c4e601878d53abf7ad1c4c0fa14add887d0730100a98f0959436a` |
| `s4_h6_ctx_32768/run-3/run.json` | 5539 | `287d1a61a2c6bab3230a4578175f42597cbf8362ea30c0d6e08b769a7ee48640` |
| `s4_h6_ctx_32768/run-3/server_stderr.log` | 45232 | `05aa1a10481155dc790a1565319d470d139dd37e68ff52274d4c0c3ec05bddcc` |
| `s4_h6_ctx_32768/run-3/typeperf_proc.csv` | 2942 | `a1dd09bf3d2db133992dd612b1c852e0171cdcef50e76c394ec51c765c5f5057` |
| `s4_h6_ctx_4096/run-1/client.json` | 4842 | `5012fbc66896eb8bcc14fe65aac1658aba9d89a5f13c113646fb6fe426cb13c5` |
| `s4_h6_ctx_4096/run-1/dmon.csv` | 16476 | `09534b6d858e521d17429a3d5dfdfcaef329faec7afe6cba11f133ef41ce7cea` |
| `s4_h6_ctx_4096/run-1/post_run_gpu.json` | 3270 | `e6bd2026ac1f7b697f144497336f1d8e16fb95bd4d7700f2c63e628bd0d8d219` |
| `s4_h6_ctx_4096/run-1/post_run_system.json` | 213 | `2293338fd9403b60141abd3f9b9408f549ddd916fc41e7916a6cd11bd8a12b1c` |
| `s4_h6_ctx_4096/run-1/pre_run_gpu.json` | 3144 | `a697425d1d79bf23c29bbde621b476031bf0eaedd5fb7ab6ea71386391c6cd9a` |
| `s4_h6_ctx_4096/run-1/pre_run_system.json` | 216 | `80cad8639235112b3c61e095e90761a67d8aeca47c675fda78a5e9f7b9250ceb` |
| `s4_h6_ctx_4096/run-1/run.json` | 5543 | `64e7b5972cd3bfe17382602194fd6d57ceb2c5601511320dff9ac9751446b75b` |
| `s4_h6_ctx_4096/run-1/server_stderr.log` | 45323 | `90edee830a2d9db52f2fbd4ff9657b263285836a70042a7b7599d163036e575e` |
| `s4_h6_ctx_4096/run-1/typeperf_proc.csv` | 5010 | `bce41b4ad39fa009e4695045c854c179f083b87664f53950032e215ee2f7ead2` |
| `s4_h6_ctx_4096/run-2/client.json` | 4831 | `f00784a8cf5ff98976e01e2bfbc45f24476f4591598cb09a0fa002bf355bf5fe` |
| `s4_h6_ctx_4096/run-2/dmon.csv` | 8238 | `1ce7fb6cfb536da35e01bbded6db2a76b4cd1fc4b7dfa7ac9d13f7ab5cd766a2` |
| `s4_h6_ctx_4096/run-2/post_run_gpu.json` | 3270 | `ec2322b3924160b91f21e5d9db996dd59b3731686688a847b64e380b4a6887cf` |
| `s4_h6_ctx_4096/run-2/post_run_system.json` | 215 | `561d5c8d2c2ed463ddcabb6705b7db4061b5d823da5e5d1ea65b4c32f5806795` |
| `s4_h6_ctx_4096/run-2/pre_run_gpu.json` | 3144 | `05a48b996d2e6a9be888d2ad087b6468b5faf21df0ef887c63e21e182a0726c5` |
| `s4_h6_ctx_4096/run-2/pre_run_system.json` | 216 | `e9062953bfc96171fe4780b4efca8089016900e2de8ea6c34415d36243c519a0` |
| `s4_h6_ctx_4096/run-2/run.json` | 5532 | `e9e229a3b46ad76e82bd0360f62f07371eeb365f8a6bcac264ea1fecbf03536f` |
| `s4_h6_ctx_4096/run-2/server_stderr.log` | 45217 | `91b148d2e23adef395bcbf9062c2d2da296185907729ee20a5220b2e31b70f36` |
| `s4_h6_ctx_4096/run-2/typeperf_proc.csv` | 2801 | `1c882088fda1354f998e728233e5ecf27e9a6ac9f8a26c5a95134351b5363127` |
| `s4_h6_ctx_4096/run-3/client.json` | 4843 | `d9b224fced640caa7e4855575001aac7a6a1a883e74a8ca07f6bad870c2c385b` |
| `s4_h6_ctx_4096/run-3/dmon.csv` | 8238 | `7f9e01193d1548cf9cc9f1e4242c4d60638ee8cd798bf710a483189f57bd2db6` |
| `s4_h6_ctx_4096/run-3/post_run_gpu.json` | 3269 | `53b61a4fa78b7402bce24bd6983f8050ff2b9ea05c6f603d7e084a226f271ae1` |
| `s4_h6_ctx_4096/run-3/post_run_system.json` | 216 | `cbf53621165b897e04ee8faea4f109101d52f0a0a6b62719015866fe3a5ab5f8` |
| `s4_h6_ctx_4096/run-3/pre_run_gpu.json` | 3144 | `8933ce6ffb8bbd0a02cd0799ebc9f07f00f2a75eefb1e894d06ec7246ba55891` |
| `s4_h6_ctx_4096/run-3/pre_run_system.json` | 216 | `9d63f73455d62ef7510591a257473f492bb7750a7fdf0320236149477987217c` |
| `s4_h6_ctx_4096/run-3/run.json` | 5543 | `41e4231fc1925a759cd2e749bde1dac4145e8fb85b80ae3f1d2c79c68ae4cd01` |
| `s4_h6_ctx_4096/run-3/server_stderr.log` | 45217 | `e7d9e8923a061f203f7724eb181a8821366dbfc9001fefb93f3dc36a5610d4e7` |
| `s4_h6_ctx_4096/run-3/typeperf_proc.csv` | 2848 | `083a4910ab689468e567ea8aae9804b88a4dc33dcfc0ca060d21d555780c40ff` |
| `s4_h6_ctx_65536/run-1/client.json` | 4839 | `27390f6ff8aae16999f21264c869a59f744979014d40f5d05d4d551f7e845716` |
| `s4_h6_ctx_65536/run-1/dmon.csv` | 8238 | `2ed84311b26999b718c39a593bf5552b45708aab3d58b7940a1b44175ac9b5ee` |
| `s4_h6_ctx_65536/run-1/post_run_gpu.json` | 3269 | `520095acd7699db5e7bbdd0aa2101221a09dea9619704967b71d3b8fdb101bbe` |
| `s4_h6_ctx_65536/run-1/post_run_system.json` | 216 | `633af0ff7de7a972db91bad86b9a7ba7fa89d954c07ad9afb7cb527b068b6572` |
| `s4_h6_ctx_65536/run-1/pre_run_gpu.json` | 3144 | `bec6bad4d04f7d79709f0d5dbf22ca7edc4890c88de5cc7bc171621b8ecd4087` |
| `s4_h6_ctx_65536/run-1/pre_run_system.json` | 216 | `3d92fd8f00b4adbba09326e90c252963c6ca901bf803ba26a65f95f1ff7d71b0` |
| `s4_h6_ctx_65536/run-1/run.json` | 5542 | `71cd4e08da441ecab24bb7da0adef5623d445e93c2d4484e2c4782e5c3de1c78` |
| `s4_h6_ctx_65536/run-1/server_stderr.log` | 45232 | `0897261f785794d2382964a6f68a3ac8f711568d4a95a500fcfa28ad40c70b41` |
| `s4_h6_ctx_65536/run-1/typeperf_proc.csv` | 3036 | `fa8498d79a058a71123e7f752d89697ee4ce7954fd1dfa2633edc55a7405f3a0` |
| `s4_h6_ctx_65536/run-2/client.json` | 4838 | `813d725ee0bf47fad829eabf960efbb35b1b40fa4ebcadd37144b9bc180c2828` |
| `s4_h6_ctx_65536/run-2/dmon.csv` | 8238 | `ee012258b94c4c67e7aed4c3f008616740afdb437b6b69e64a59443c44d1d949` |
| `s4_h6_ctx_65536/run-2/post_run_gpu.json` | 3269 | `96ca238507fa8cd7d7cdefcb41930713c6d06bdc56a9010f47d740a520941244` |
| `s4_h6_ctx_65536/run-2/post_run_system.json` | 216 | `594f60ea3b268610655452102b8fb72dea2501e802af26298d5263c4f63141f5` |
| `s4_h6_ctx_65536/run-2/pre_run_gpu.json` | 3143 | `ded5ae8a881b32f43b114e2b9ded7d8734b1193c904d8d2e6863eb1b092039c7` |
| `s4_h6_ctx_65536/run-2/pre_run_system.json` | 216 | `9fc93dedd935ea7f352d489c25d9d5e2db45c44f0f01654e9b12121b4bdbf907` |
| `s4_h6_ctx_65536/run-2/run.json` | 5541 | `0e9c4cfb244761d11f30e1ff5d1dfb0ccecc5b7e1347d5193719018655ed76f0` |
| `s4_h6_ctx_65536/run-2/server_stderr.log` | 45232 | `1c079dcf0811da727a40a2ad5ec0f9406992eda6e18fb46bb3186fb6ab538e1f` |
| `s4_h6_ctx_65536/run-2/typeperf_proc.csv` | 2848 | `35173aa30f5195d729232085f8b71180d4d245aaf5a7ed74fe17905234580ccb` |
| `s4_h6_ctx_65536/run-3/client.json` | 4844 | `2419580abf5e2b72e25e66aac19bafd31909bea9d3be9f9106afa1c089c9963c` |
| `s4_h6_ctx_65536/run-3/dmon.csv` | 8238 | `53de237f08c11428b5eba117e61fab413a362db45247f03c93908277a8a7762c` |
| `s4_h6_ctx_65536/run-3/post_run_gpu.json` | 3269 | `169ff9575c867c3b926601cbcfd2450f24fb1683f869a09b374ad851ef59bc2c` |
| `s4_h6_ctx_65536/run-3/post_run_system.json` | 215 | `5853d823539d23b715cb4c6b84a6e114199dc846bad5886466b581dc392a9360` |
| `s4_h6_ctx_65536/run-3/pre_run_gpu.json` | 3144 | `5f3f236eb1c6bfaf41074412e5d4df581a0d4ad915920f76992ed46486fbf1b3` |
| `s4_h6_ctx_65536/run-3/pre_run_system.json` | 216 | `ef53176ade1c2bf71eb6fb1420ce76565512e457b7c170421a9a1b5439fe90cb` |
| `s4_h6_ctx_65536/run-3/run.json` | 5547 | `cc20cd1c49a4eef49ec805c616023d946bf9841a01419669bd55e23c7b28542b` |
| `s4_h6_ctx_65536/run-3/server_stderr.log` | 45229 | `bfad9401ba16d1bd79bdea32f9dab02f3d6b8be06c9c5484f90c5269ec326ecf` |
| `s4_h6_ctx_65536/run-3/typeperf_proc.csv` | 3177 | `f0841bcdd63e178a91a16d9cb039ab11095231d7a5fea77f531f1379c441c2db` |
| `s4_h6_ctx_8192/run-1/client.json` | 4839 | `b67423c8c8c05920fe6ad595b8f5823c6f58ff6ad66471ecaacbb841cad4b597` |
| `s4_h6_ctx_8192/run-1/dmon.csv` | 8238 | `1fa54130780ebce6a61b998012bba6170b3dc3a60c7b6a581991ec5a405d73eb` |
| `s4_h6_ctx_8192/run-1/post_run_gpu.json` | 3269 | `ec3435cef0e5fce41ea578ec6db4127c2d6fb150d7d036b3497fc7255dbe28c0` |
| `s4_h6_ctx_8192/run-1/post_run_system.json` | 214 | `e74989ef07f917f980e2d485cfebd3a86517025659c865f38253e667d4299e73` |
| `s4_h6_ctx_8192/run-1/pre_run_gpu.json` | 3144 | `22ba3f0ada720d464c039a7943138ead881b17d2b1b9eb045850acfdca6d256c` |
| `s4_h6_ctx_8192/run-1/pre_run_system.json` | 216 | `9f53a4985c73167e66f546e037264cdddfdf618372f6cc1038c47cce3abcafb5` |
| `s4_h6_ctx_8192/run-1/run.json` | 5539 | `c0b00811f5d0b5db2df8349129c034ea89cdaf86806535dbcb98c6dadb664571` |
| `s4_h6_ctx_8192/run-1/server_stderr.log` | 45321 | `a4296be09f5738c5836c00ed609d2e43874d6da1aa4a5c0144a6e7e46ba19804` |
| `s4_h6_ctx_8192/run-1/typeperf_proc.csv` | 2942 | `7476d66592aa8116866e98fa46f255b03e66788a27bcb98c909c978bb275c067` |
| `s4_h6_ctx_8192/run-2/client.json` | 4834 | `112f78fa2a5eeb896b9a2d3e425c167c6d1617fdc1bd36e81864513f85d27382` |
| `s4_h6_ctx_8192/run-2/dmon.csv` | 8238 | `49792b6c625713f4b7102961bd447e611b1e34cd47bdf76df8b58e872d659ec1` |
| `s4_h6_ctx_8192/run-2/post_run_gpu.json` | 3269 | `ae866d975b831315659f4e7fe5c7d73bf5a625c5fe606d872ac3caee96d0a948` |
| `s4_h6_ctx_8192/run-2/post_run_system.json` | 216 | `611b0ddfafbc9da3366ce507a7d4fbf9d68e580b7836a48caca0b166a4c31a61` |
| `s4_h6_ctx_8192/run-2/pre_run_gpu.json` | 3144 | `9dd263cd94e5e2e5d7faa34f8dd5e135473bd4d9617187899254f87c6b178a4d` |
| `s4_h6_ctx_8192/run-2/pre_run_system.json` | 216 | `bde368239c0fc155c9d5a5aff012e2f18b20a3a0a75947dac0792463e6410cb2` |
| `s4_h6_ctx_8192/run-2/run.json` | 5534 | `8c97a973fa4581b6a64b41354d80d3c20ca56bfc1272611ff9786bba0f623bf8` |
| `s4_h6_ctx_8192/run-2/server_stderr.log` | 45217 | `7482983936842feddef9ba51264df1ead1e7cc7fbc1d338fe5465c556615d5b4` |
| `s4_h6_ctx_8192/run-2/typeperf_proc.csv` | 2848 | `b3d4853e1656ff938a92ba114f42d36ac34007cfd41fc00154179663813303e3` |
| `s4_h6_ctx_8192/run-3/client.json` | 4827 | `bd96d4a98a722c24cd40b6dd333f750885dda94ee1af06416c4eb06a9b2a6468` |
| `s4_h6_ctx_8192/run-3/dmon.csv` | 8238 | `e46be93682002e0e91bda5b39749384de5b69ebc91d3a19e9705e93c5f3280e2` |
| `s4_h6_ctx_8192/run-3/post_run_gpu.json` | 3270 | `763678c15bc9b1d65afd5c1611319c6414b2acb5e27b65b74aee067c7f3ec56c` |
| `s4_h6_ctx_8192/run-3/post_run_system.json` | 216 | `149a11385d9a3aee6439a47e09d786835ef428181d5fe036ae3e5897607c3bb4` |
| `s4_h6_ctx_8192/run-3/pre_run_gpu.json` | 3144 | `ff6879dc78ea11d73282b814942c000ba2f2bebb263ef687bf25f5cd4c7a1c61` |
| `s4_h6_ctx_8192/run-3/pre_run_system.json` | 214 | `850be4f6348351c1efc402fe4610b44765b92603d350cb0525678c55fa800b1f` |
| `s4_h6_ctx_8192/run-3/run.json` | 5528 | `1dc54bebecccfb661262b2a42367ef97eb00de3bdb0c26181306be65d23bd808` |
| `s4_h6_ctx_8192/run-3/server_stderr.log` | 45217 | `eb5cb7f73db70ce41454e44a6b7abfd72ea97464b91af1f34a2cb55dfcc2ab4d` |
| `s4_h6_ctx_8192/run-3/typeperf_proc.csv` | 2801 | `b2e51bd113f42bddb5626b2097ece0ae07922973e98e1d1b3c528710dacd7ce3` |
| `s4_h7_trace/run-1/client.json` | 3849 | `94158c0f0cb23e3cd01fb60132c92e599a122485b5f9f606d87bf518c24b150a` |
| `s4_h7_trace/run-1/dmon.csv` | 8238 | `36fa194a5f78949c8db8a4c745b6ea22fdf74e03756c7116e1d3442233521c81` |
| `s4_h7_trace/run-1/h7_hitrate_skip0.csv` | 611 | `841cdfe64d7e76592431ca0a1480789a67a7705e91e95494d9bad3dee2efa04e` |
| `s4_h7_trace/run-1/h7_hitrate_vs_cache.csv` | 617 | `abadb30cad47056ac76fd1686d4de7c04228b9208f9d8ca32d352ebdd4bca11b` |
| `s4_h7_trace/run-1/post_run_gpu.json` | 3617 | `b2ec2b23e30a860aba058b6b3c233664a68f6bf5aec5ff1fd6e3167f3239e434` |
| `s4_h7_trace/run-1/post_run_system.json` | 215 | `b5eb0e37ca5ac6373d86f592b63f121cff76a88366d1a4597a6f98312a756de7` |
| `s4_h7_trace/run-1/pre_run_gpu.json` | 3493 | `c5eaa6218bb8710adbd4f92bdbe0c8ac26d1f78f9a91df8e842dd0cebd8b673a` |
| `s4_h7_trace/run-1/pre_run_system.json` | 215 | `3e33f1a8407e36abcfe2a0cc65cbddcdb441994a59ee1ffc642b5731c53bfcf9` |
| `s4_h7_trace/run-1/route.trace` | 2278096 | `eb1462bad0958d5d71ba0f376417e523eb8b00c7637b434bc23ce7de391d08c3` |
| `s4_h7_trace/run-1/run.json` | 4598 | `fa0c5df901227ecb759375ecf22dca5f2b08aa6103a2a3bdfb679e18b353078e` |
| `s4_h7_trace/run-1/server_stderr.log` | 40460 | `cefdc20df62e1c050cc78d8b98edf6aae124368aa622f97153f4769a9ba04b91` |
| `s4_h7_trace/run-1/typeperf_proc.csv` | 2895 | `7b760e765a7aa632f451efc5b70654054454596d52b73a7c4a94b8c0b040861b` |
| `s4_h8_ncmoe_26/run-1/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_26/run-1/bench_stdout.jsonl` | 2376 | `801fe16a622585a9554fa6c646cf637244d5ccf29be16df3897c28e384904602` |
| `s4_h8_ncmoe_26/run-1/dmon.csv` | 8238 | `779af3c6763dfda18f63ae272a2ddd079546eb54e9c2bbf06dac31badf7e9474` |
| `s4_h8_ncmoe_26/run-1/post_run_gpu.json` | 3145 | `80a79d54677f817f47f810c4de9700f6b7df5f9a0313b5f9dede0b487643a8ae` |
| `s4_h8_ncmoe_26/run-1/post_run_system.json` | 215 | `78ceb14503cd316af9e176850dcfbbb7a5f8d192d75bbdd26cdf1db97c284101` |
| `s4_h8_ncmoe_26/run-1/pre_run_gpu.json` | 3144 | `25435150f0390888ea922e84af529a9132670cdefa8b2736e7b21c3b8fe54d31` |
| `s4_h8_ncmoe_26/run-1/pre_run_system.json` | 216 | `61dac874e926323cf38343662bbaeb5dfbdfdd151ac867111e36aeaaf3323555` |
| `s4_h8_ncmoe_26/run-1/run.json` | 623 | `960b56f7fb1f06cf0b9ee3c35d9507c738a44326526b5f3d4b265f406ff79d09` |
| `s4_h8_ncmoe_26/run-1/typeperf_proc.csv` | 2643 | `fc4721b25c9539cb146ba769ff7ff5f964a596f7d65c0e1a92b35b3e03615c1f` |
| `s4_h8_ncmoe_26/run-2/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_26/run-2/bench_stdout.jsonl` | 2374 | `2a319da57ae7a9b23ba5a6fe875d1abb379a29a75661a7288b08b9bb4c6f3ba7` |
| `s4_h8_ncmoe_26/run-2/dmon.csv` | 8238 | `9ce5cbde0434dce069f9968e073cf5052bb327b019577ba48989a34561964f3c` |
| `s4_h8_ncmoe_26/run-2/post_run_gpu.json` | 3146 | `22bae13669c752f514fda8825bbff4f42023b92564f81e004d8350f271886f0f` |
| `s4_h8_ncmoe_26/run-2/post_run_system.json` | 215 | `73d21eea756b61efc9610bd305c34f4e9fbc5a1c088fa6c89e61e8511f58d072` |
| `s4_h8_ncmoe_26/run-2/pre_run_gpu.json` | 3144 | `20a571f722814ae693c3dc1829babdb15981d844cdfaef93d953479aee2f5128` |
| `s4_h8_ncmoe_26/run-2/pre_run_system.json` | 216 | `30b702087965f929b406007bd93f3d3e0c3a8cb8e92a553709e645590aa59f3e` |
| `s4_h8_ncmoe_26/run-2/run.json` | 623 | `7187497e0544658313d0c55362c5f099ccb219c8c3d49d059a7c78d48a017ee6` |
| `s4_h8_ncmoe_26/run-2/typeperf_proc.csv` | 2643 | `6b2ddd0a898ae60c4e3526d98727e0d432c7cf1bc179d3313212a5c9a174d79e` |
| `s4_h8_ncmoe_26/run-3/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_26/run-3/bench_stdout.jsonl` | 2372 | `d3dc16f4dad6c398554ffee579a1148279fe948df3955be1379aaab625af3d27` |
| `s4_h8_ncmoe_26/run-3/dmon.csv` | 8238 | `756dfac01572fb065056220c3590da13e2822131de804b1b68c7a97bc45ad1a2` |
| `s4_h8_ncmoe_26/run-3/post_run_gpu.json` | 3146 | `abf0355a6ea4f72c26ec87e7125e0372e8b3b162f0fd2133247947c18b3e825e` |
| `s4_h8_ncmoe_26/run-3/post_run_system.json` | 217 | `eac8d580bb039060b1d23a8868a2fe9482f0dc7120887902d62298e6dde9b693` |
| `s4_h8_ncmoe_26/run-3/pre_run_gpu.json` | 3144 | `13508d1c7e80f954f6a7542190d484cc5743c309a67806c1f5223f39699032f6` |
| `s4_h8_ncmoe_26/run-3/pre_run_system.json` | 216 | `05b7ab547080d2aa5776662b4237832bfc0935c0c69236c9867fbf47df06f610` |
| `s4_h8_ncmoe_26/run-3/run.json` | 624 | `fabef34beebcb3fe13dff290f78429e826ebb65ac41a20adbe4c3ef7c59e7018` |
| `s4_h8_ncmoe_26/run-3/typeperf_proc.csv` | 2893 | `6c1e20d58122d28e883ac62f8622d98f4951cc2c1088a729ebfd6c76141b1743` |
| `s4_h8_ncmoe_28/run-1/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_28/run-1/bench_stdout.jsonl` | 2375 | `2fffb497228cba30233f7d6f06963af25018bf108057e189ecf7aa50ef5e311a` |
| `s4_h8_ncmoe_28/run-1/dmon.csv` | 8238 | `c1cdf1db4eeb6849d74ba2e9444546ce289cfc0d24686198e3fa1195dc6cb73a` |
| `s4_h8_ncmoe_28/run-1/post_run_gpu.json` | 3146 | `5c57b6b6622d6466d99e1ab6578f5173fef69e0858087a0d5a830dc426c66fed` |
| `s4_h8_ncmoe_28/run-1/post_run_system.json` | 217 | `5efdaae51f5101727cdc91f7b4b01885d42c041c54c902ec93aa6a9e28dd94ef` |
| `s4_h8_ncmoe_28/run-1/pre_run_gpu.json` | 3143 | `2ddd2090ee2ec3d7e197467dcd84391b925f8d9434e9ff5157b99bc71fcaeda7` |
| `s4_h8_ncmoe_28/run-1/pre_run_system.json` | 216 | `36f2b30332e847965810e8d9484ba73a10e9790bcfce8be104e71b53bbbf6bf8` |
| `s4_h8_ncmoe_28/run-1/run.json` | 623 | `9c71c273055109f4752050573bbda7fd7488e149a3f277f64babe65109355aae` |
| `s4_h8_ncmoe_28/run-1/typeperf_proc.csv` | 2910 | `b5e7b8d0778a9499d09b571ad2fccf0f81a619ef46b1956ff0c336914986a606` |
| `s4_h8_ncmoe_28/run-2/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_28/run-2/bench_stdout.jsonl` | 2376 | `38703a3ad0babbf7a4385290e3130f254ad691d61638371f96bb136de355f5e6` |
| `s4_h8_ncmoe_28/run-2/dmon.csv` | 8238 | `d3ce278395e126789b8237abb5c36677f8716be5395854a883c7dd53b2e51e50` |
| `s4_h8_ncmoe_28/run-2/post_run_gpu.json` | 3145 | `39aa9819f0c9ccece82a715964ee4ee2c12a2b3c7f1255913bdb033d5bd2c276` |
| `s4_h8_ncmoe_28/run-2/post_run_system.json` | 215 | `8f8cc7e4839a8b9ce7e67974b2b7bf2c5eccda99062987df8f3098065e5b99fb` |
| `s4_h8_ncmoe_28/run-2/pre_run_gpu.json` | 3144 | `62215e866f97e3e12bd06905b2c8ab157b62505e1c122c91c037c5e977a63696` |
| `s4_h8_ncmoe_28/run-2/pre_run_system.json` | 214 | `af59f98ccdb4408c68768c0fd9410ee8c2a31c9f596fc9c7f2ec3c2f39a6a80b` |
| `s4_h8_ncmoe_28/run-2/run.json` | 624 | `b10366ccc1291d1d1d8ffef97967e45adf1f5687af2e332972b3b712e9a587cd` |
| `s4_h8_ncmoe_28/run-2/typeperf_proc.csv` | 2688 | `528bde82bc8b7f1c1da09e4ea3fa4bd3a586b7cc2ebb2ce7b89bca658f8d11d9` |
| `s4_h8_ncmoe_28/run-3/bench_stderr.log` | 639 | `b32af4ed278b7bfd49e37d63d5bd1c29f5f1e870fa9aab3ca0c27a7b9f739d32` |
| `s4_h8_ncmoe_28/run-3/bench_stdout.jsonl` | 2376 | `c6eb6de22dbcc2345a7b977b791438d38d61bc254dcaae1ac11a8f2c4206f9f6` |
| `s4_h8_ncmoe_28/run-3/dmon.csv` | 8238 | `38e184834c139b415ccbcb3d42533df40c17e30d2f8e1fbfebee387a32b0ab59` |
| `s4_h8_ncmoe_28/run-3/post_run_gpu.json` | 3145 | `38a622cf959fc21bbe45b3a7acff043e2558de893a0e0d44dacc223025a46843` |
| `s4_h8_ncmoe_28/run-3/post_run_system.json` | 217 | `7dde95fe9f7a95edeb02707e1dd101455e8628d3a58da3ec27687f66ad99e0e7` |
| `s4_h8_ncmoe_28/run-3/pre_run_gpu.json` | 3144 | `628b381dc7c94115e32ebac8660824012b23d719d502a1ae23ed505f4f68833b` |
| `s4_h8_ncmoe_28/run-3/pre_run_system.json` | 216 | `afbedc7257b250503597e9743c08c133b50ff7a82c064451c7d6845af42e816d` |
| `s4_h8_ncmoe_28/run-3/run.json` | 624 | `65e5bd38c7cb36d5e18555c2f7a149ef18e2805b77c8c35bb197ef557b4f80f4` |
| `s4_h8_ncmoe_28/run-3/typeperf_proc.csv` | 2778 | `6f644285e3c0c95a1dfdb89ec483b2463852cdb061bf1e8a421d588307429184` |
| `s4_h9_share_000/run-1/client.json` | 3845 | `60a8436fc74ef2de5e581dd60f2871fe8afbe9afbad35f0dbe2687105dbcfada` |
| `s4_h9_share_000/run-1/dmon.csv` | 4119 | `23cc613bd18568974f2c2c255592990e51a23671898dfcedde15e2520b8a51d5` |
| `s4_h9_share_000/run-1/post_run_gpu.json` | 3268 | `ca9d18e9a29e488cc28819445d9e31d69fc0659e2b25e17b7abe8dc8f360fe5f` |
| `s4_h9_share_000/run-1/post_run_system.json` | 216 | `05be6207810b76b448d081df81975b8f2e51b4515c8c64358aab7c62d02ecdc9` |
| `s4_h9_share_000/run-1/pre_run_gpu.json` | 3144 | `d2ec0084e52ae8d1cfd1c17e5ea41ee3a6a0cfdac84919c4ab766dd582b40a08` |
| `s4_h9_share_000/run-1/pre_run_system.json` | 216 | `376898e9099cfaef941dcfd621fe748adea2a15f35a077d79b0310e756912049` |
| `s4_h9_share_000/run-1/run.json` | 4498 | `334b882bb2ae6feb9e5cea9e6ba1881617d3f4f8f8f0daaad327c0c244a3925b` |
| `s4_h9_share_000/run-1/server_stderr.log` | 40220 | `81480cc938e5c65b057444dd3649eaa38af253983734a855240c4308db9efef9` |
| `s4_h9_share_000/run-1/typeperf_proc.csv` | 2096 | `68eba71604a85b62622e044cc0460c0d14f0ba84597b6a48e60154223ee25670` |
| `s4_h9_share_000/run-2/client.json` | 3848 | `ff165cc1051ea909dfdb9395e35fede31ca3ceb667449239d64173663d903929` |
| `s4_h9_share_000/run-2/dmon.csv` | 4119 | `271f501ccf14503681f6cbdf79fa2a31b280ef61eec40ee3540349f259aa3569` |
| `s4_h9_share_000/run-2/post_run_gpu.json` | 3268 | `7aa97435c73c22a12b7dadce3c727bad41f5a26a2af04bc664cbd12924a5b16c` |
| `s4_h9_share_000/run-2/post_run_system.json` | 216 | `a9ad21cb5fe7e7bc8ef38b521f0cd26bd1bb0e210b8efe978f8cbc764011b886` |
| `s4_h9_share_000/run-2/pre_run_gpu.json` | 3144 | `1518f0d44b29b4f04dd13cd1c2d0e00fa124ffed03f9850022e4b27f8cce2326` |
| `s4_h9_share_000/run-2/pre_run_system.json` | 216 | `727fdb44e206eaa525b78babacb3906940ac33b4a63a2f15412ff17014ad9d2b` |
| `s4_h9_share_000/run-2/run.json` | 4501 | `9ecf968a7563ab820170830e7c44d077ff347833500bc01e606bf98fb57fac85` |
| `s4_h9_share_000/run-2/server_stderr.log` | 40337 | `c6f9a2a733427e51dba1827c64d1f99257d308de02827480e2065a8e6845fb03` |
| `s4_h9_share_000/run-2/typeperf_proc.csv` | 2143 | `5b257b25aec5a348f4970c74aa06f556dc501805a0ca090edf64303f60c75164` |
| `s4_h9_share_000/run-3/client.json` | 3856 | `4776b3f47983f334db47f9d8e3d3ab44d43931050fdbb17f063ae80f951636a4` |
| `s4_h9_share_000/run-3/dmon.csv` | 4119 | `afb4238e615adda4099d81a47f335e752963a943fdb3bae226f3278683f468a0` |
| `s4_h9_share_000/run-3/post_run_gpu.json` | 3268 | `a492d88b075bf531b6cfb52b407d88393399d9ef78c1e4955dd82ad9cb14b7ba` |
| `s4_h9_share_000/run-3/post_run_system.json` | 216 | `d51bd243c37509d17fcc59305e752e7aa97b9b07f753ccb1701b6673d0b28af0` |
| `s4_h9_share_000/run-3/pre_run_gpu.json` | 3144 | `42651a06e3b46030ece972edadf3112f071610ff5b511e76c16703b7c5102d22` |
| `s4_h9_share_000/run-3/pre_run_system.json` | 216 | `114c01877b97423022a077e2237ebdd9c5e14ad1357a3e6c2dee006cf22f9a91` |
| `s4_h9_share_000/run-3/run.json` | 4509 | `b62333d7573df8364a8268e10e0f95d57776714e4830dae8680e2aefb6e46b59` |
| `s4_h9_share_000/run-3/server_stderr.log` | 40337 | `d849cf60159dd65d7b06a9f9a683889ffc0cc3c57ad604f131eee81585a7c8b3` |
| `s4_h9_share_000/run-3/typeperf_proc.csv` | 2096 | `b307ec25e7d976d0c4be2b1e4ed22184dfd47671abab6d19ae7726faf44eb77f` |
| `s4_h9_share_050/run-1/client.json` | 3855 | `afa2ec769f53dd9bfcb0466780bca7a190437c9eb8651e2b7c2bbdb4de179154` |
| `s4_h9_share_050/run-1/dmon.csv` | 8238 | `599e0c47d47c7200cbcaa240536028e084a6c822fb45879bc6a6fed8a04f4ea8` |
| `s4_h9_share_050/run-1/post_run_gpu.json` | 3268 | `82b19f4279fe7b11cc9539d28aa5f8740fa971e03aa7e273cba763da767f3e9d` |
| `s4_h9_share_050/run-1/post_run_system.json` | 216 | `4c42fbdb16046bb6b5a8c9f2070832dea9de993eaab9a61900006e7f84bec9ef` |
| `s4_h9_share_050/run-1/pre_run_gpu.json` | 3144 | `45fd7e6eb1595eae73ad4d3033dba243f69b12053471edb7fcf6ff1c0d78bc40` |
| `s4_h9_share_050/run-1/pre_run_system.json` | 216 | `ff841c736ea836100b6d8332f3c9be7a97157dd171785a5dc01afcede7e7c8e4` |
| `s4_h9_share_050/run-1/run.json` | 4508 | `9f3fa2525003602c816af23b1bcbb1b63f12e3436e9b49278c713f142bbe32af` |
| `s4_h9_share_050/run-1/server_stderr.log` | 40230 | `76cde1ccc5445f167282485cfa706ea23c0a7aa86cc8dbf492a89372fd49924a` |
| `s4_h9_share_050/run-1/typeperf_proc.csv` | 2895 | `a8fbfa047e65ca2a1af4b1da80621d052b186abb4635b11c95f6bb26a7c73868` |
| `s4_h9_share_050/run-2/client.json` | 3841 | `33e9afb40ee806cfe8deb831f888b1946314477a49e77bfc0d9880ecf22901fa` |
| `s4_h9_share_050/run-2/dmon.csv` | 8238 | `bedf028bdc4e317e896e3b3daf96f111de6ba07f08a80de9617cf00bf1b33a4e` |
| `s4_h9_share_050/run-2/post_run_gpu.json` | 3269 | `4ddd4b04f308446ccb8ee3a735c3b368e99d5014e3defab62ee4099f111664b8` |
| `s4_h9_share_050/run-2/post_run_system.json` | 216 | `20d34c48ca290d15cf417791dd8c1f898f6fd6cd5247e919a8a2bb26c617c4a5` |
| `s4_h9_share_050/run-2/pre_run_gpu.json` | 3144 | `9960f33c4151fc79f8619862ba7f210bf35274b9647b2173676712edfde67087` |
| `s4_h9_share_050/run-2/pre_run_system.json` | 216 | `2c4755669a9fa4c0765a67a901ff75723edee35cfd74ac7d7e13c6ac95eed486` |
| `s4_h9_share_050/run-2/run.json` | 4495 | `3e8148dcc998e760e57fa6d37f03ca9f20965ceb880568e71bae04a91a7fc2c9` |
| `s4_h9_share_050/run-2/server_stderr.log` | 40463 | `8a3f1fd183525010e4404b1a1908ab1969beedb68996f8c411dc127e3af491dd` |
| `s4_h9_share_050/run-2/typeperf_proc.csv` | 2472 | `fa870e0089c784b6b94c6c481def44b64e8ab48aeaaf994c0f09c56af030e898` |
| `s4_h9_share_050/run-3/client.json` | 3852 | `4debfb68b04aaf8462c2ef73dd6319238daccefe56681f54909f71aa41d2f0d7` |
| `s4_h9_share_050/run-3/dmon.csv` | 4119 | `de029d9a69d6ff463b131b4ed1b3658b2dfbb605b3e0fa4cefd871033545a31b` |
| `s4_h9_share_050/run-3/post_run_gpu.json` | 3269 | `71bf663d9385b8786f73cc09f2d1ab52388e10f844d1bbedfd6f2a6bcd1adbb4` |
| `s4_h9_share_050/run-3/post_run_system.json` | 216 | `80ea4cfa32c1419b354f72acf9c3d81248832071ab176bcd987dc262cfa52ffa` |
| `s4_h9_share_050/run-3/pre_run_gpu.json` | 3144 | `a6ce1e1b4d62bb6cf7f0ade1c4b7c09c16b654a4b8d26b2a32018e311eb937a1` |
| `s4_h9_share_050/run-3/pre_run_system.json` | 216 | `0837095f9ed5e4cfd84873c8357a6c05b7222bc44465240a6bfb6b40ce6d7013` |
| `s4_h9_share_050/run-3/run.json` | 4506 | `5ba906336ed7fc4fc69dec9bbe37571a975c4f22403e11450f0c1702318e731e` |
| `s4_h9_share_050/run-3/server_stderr.log` | 40358 | `4a0137f99cd290ba4db854445d46cd8027c7f251a8b909856d0a97f59181afdb` |
| `s4_h9_share_050/run-3/typeperf_proc.csv` | 2002 | `4a2d9c4386c8b7764e8d233cbb50b2e2b9a9bbe7744a7f47db30fcc2d566934e` |
| `s4_h9_share_095/run-1/client.json` | 3850 | `dd9797edfc5aee88dc6ba04e5263a5d215711f2694bba6bc349192c675939c59` |
| `s4_h9_share_095/run-1/dmon.csv` | 8238 | `ac4088407da022371ab5909869c102907f25b721712b272063f83930e60a8d52` |
| `s4_h9_share_095/run-1/post_run_gpu.json` | 3269 | `022178b6693dcf2cb120261db7315a816b274608e98315c3d19349fd40b861f0` |
| `s4_h9_share_095/run-1/post_run_system.json` | 216 | `be63fffb93f2c772aa786cde70f21d1b1e5c99506edb6faf2919d8a810cf973e` |
| `s4_h9_share_095/run-1/pre_run_gpu.json` | 3144 | `074d774002a958e64c2c84ac47e3a77433b7644eff0f0f52c2dc35ee0b45ca72` |
| `s4_h9_share_095/run-1/pre_run_system.json` | 216 | `0b872253f7448da82268b38891ce37111285a20985f5255af351d8abd43e8f91` |
| `s4_h9_share_095/run-1/run.json` | 4504 | `661652bc34efeddf82c62a00b08737d2d8cbba80709e0bd7ef8708b0ed1b749c` |
| `s4_h9_share_095/run-1/server_stderr.log` | 40461 | `4389df0a99da5287da50432a311d6394ee3dcff13215ae1378e7cd2a50a3e3fd` |
| `s4_h9_share_095/run-1/typeperf_proc.csv` | 2942 | `7df67116c0f5cc3c956f31bd1a45f719c875ade366149fda67a867b92d3cabf2` |
| `s4_h9_share_095/run-2/client.json` | 3844 | `774d7285ddb755583b5d1b7fe166d34e0d29990bf065208223ef64307f5f7555` |
| `s4_h9_share_095/run-2/dmon.csv` | 8238 | `001c7f31d013346cb3c51723298388a6a65ede2a56c652eb0f989cc184f98b4b` |
| `s4_h9_share_095/run-2/post_run_gpu.json` | 3269 | `3adc42c5e1255a713b179f527a6154426761298be3effb6559283d16dbecf2b3` |
| `s4_h9_share_095/run-2/post_run_system.json` | 216 | `88fc7f4dc833d92fcb059ae1e7f9e4caa286918919c9c999cf7f2698230d4546` |
| `s4_h9_share_095/run-2/pre_run_gpu.json` | 3144 | `e1a94558142cde3e26d6fdf1d5a0957eb56c8c703e657950c6eed3560d0be7da` |
| `s4_h9_share_095/run-2/pre_run_system.json` | 216 | `b9a9c8561d0a07603af86c2dc59353d6d1d3673447506441b8033e62d29c1fd0` |
| `s4_h9_share_095/run-2/run.json` | 4498 | `1a33f353971b83cd07d1b3e96a32789f70b2fcbf9aca94602d432d1262a2e85e` |
| `s4_h9_share_095/run-2/server_stderr.log` | 40461 | `ddd0abcb228c01b398ceb81d98497d14fcdf8a213e8462435fb75507b89b937e` |
| `s4_h9_share_095/run-2/typeperf_proc.csv` | 2566 | `d6a80468866f1c566e4f92ec405ba57280040c72297a49eaf808dae68635fd4a` |
| `s4_h9_share_095/run-3/client.json` | 3844 | `42e340290da56c7efacf1a45005efc8c966b874500ea69b2d03d9728ce273cbb` |
| `s4_h9_share_095/run-3/dmon.csv` | 8238 | `6c718591f755b48f26e56e364d0879070b31f7e21b17f8298c883e4020ad280f` |
| `s4_h9_share_095/run-3/post_run_gpu.json` | 3269 | `15f369765a947def7939f797e40eb058c7a6cda5152f7ed58a2ac53b2442f013` |
| `s4_h9_share_095/run-3/post_run_system.json` | 216 | `0e856d6296ff9f3d6fa55750c44cfffc28aab1ac0accfe380ea8475f017ee1df` |
| `s4_h9_share_095/run-3/pre_run_gpu.json` | 3144 | `00afa8dbc2f09d5e60c40f77f3627efef70453a6daf8eecb482f536e77840412` |
| `s4_h9_share_095/run-3/pre_run_system.json` | 216 | `9e0c99c52b86bb67cfc623f04e73a47830150de0baf5ee61eba623ddc865f927` |
| `s4_h9_share_095/run-3/run.json` | 4498 | `53e7deeabb8fef2452f8a3a4e92be1ba458c7076bdebd6b8071ad71f1f34c079` |
| `s4_h9_share_095/run-3/server_stderr.log` | 40461 | `87d0c3301643d183cdc1448ca4a1219d400296695b8d5458d4a9f052ff744724` |
| `s4_h9_share_095/run-3/typeperf_proc.csv` | 2942 | `673fd282f8d528c1ff1db3805b26195b624e49f55060acca0408451a543d546a` |
| `s4_h9_share_099/run-1/client.json` | 3844 | `67ab1ed9d9d8e6f71aab6d036c681ac32e2f8a4e2cb67f1f57e7f37038becc3d` |
| `s4_h9_share_099/run-1/dmon.csv` | 8238 | `32756e9cc73b6695c9dfe042bde7580118f1bf0f2fb99ca53d16292f764f5ed2` |
| `s4_h9_share_099/run-1/post_run_gpu.json` | 3269 | `71b12ade72ea2db6a7742ae63cb21bc12f166e2c9f1f55f1b6462c5e896f3f2e` |
| `s4_h9_share_099/run-1/post_run_system.json` | 216 | `b2eda4f0acf7b1260814e6e84aeaaaabd80cf6ffaa9b40d842f7a837b8a8be2e` |
| `s4_h9_share_099/run-1/pre_run_gpu.json` | 3144 | `ca13f1da7aa009acc8bc93c36dcd4388ba844a55f1e4b5cc3b4b28b0d3a1ab88` |
| `s4_h9_share_099/run-1/pre_run_system.json` | 216 | `f8c040d67abab4120a5562c03cfff32357658ad26ef731cd7b35d77716be8717` |
| `s4_h9_share_099/run-1/run.json` | 4498 | `2e8d2e19673b4bf47e9547af41b618f2837c4e1e71cf935c97ae1dd07c129d77` |
| `s4_h9_share_099/run-1/server_stderr.log` | 40462 | `8946089bc0e618e104888899493d7dc767db71ca5f78209b4f9b29624ebb28de` |
| `s4_h9_share_099/run-1/typeperf_proc.csv` | 2801 | `654fdd69e07b8c5207a9fbbe05344ed8f3529e48d8d3bf3b311cf35dee6953a1` |
| `s4_h9_share_099/run-2/client.json` | 3854 | `9dd856017dd20afcc1e51030bfc1fab5f841fdbd6e6eb1a7115bb1f95c563d41` |
| `s4_h9_share_099/run-2/dmon.csv` | 8238 | `3a701b5678f04046d3ae8f9a7eff954418e80aa8072bbbb47b4891a3fbd113a4` |
| `s4_h9_share_099/run-2/post_run_gpu.json` | 3269 | `64686c2cd58a5682878244ceded85bee67bd959571c9e11d104578bc6da3f618` |
| `s4_h9_share_099/run-2/post_run_system.json` | 216 | `79e66d1223c77538c10a7688a2f42bc130fe49ae43bf3214bd5b2e7814703e86` |
| `s4_h9_share_099/run-2/pre_run_gpu.json` | 3144 | `36063a7164224720fdc0919a6d160ed0756c78f74ee8464e69c9f11458131864` |
| `s4_h9_share_099/run-2/pre_run_system.json` | 216 | `bc009a520feb338716923faa0de71d400fe7f3998c737a37d7be3f3b890c6b5b` |
| `s4_h9_share_099/run-2/run.json` | 4508 | `187cebd9f57dc7bd367e4c46369231f8d598d4d1cee07d68417461ec546728a5` |
| `s4_h9_share_099/run-2/server_stderr.log` | 40462 | `9ac3c6146c3152e8a5b842b21afd1c4f3e7563db3ec06b0442eee03cf55b750b` |
| `s4_h9_share_099/run-2/typeperf_proc.csv` | 2613 | `c599102a1d5bb613ca10d8f4e94d62c58a280215f558af24c488667fd5041773` |
| `s4_h9_share_099/run-3/client.json` | 3847 | `b21c8c8097d107b5dbe73954c9e9936587142d28ed14f882637f14c12d506d58` |
| `s4_h9_share_099/run-3/dmon.csv` | 4119 | `4073f6088cf29cf7c1644e476ac3d0a1dcb4449fe3d2fd0f8da9e93f235f293f` |
| `s4_h9_share_099/run-3/post_run_gpu.json` | 3269 | `272f558a5eb8e0648feea2ba454aa1d69b0c57ebb514b1a26596c1eadcabd67a` |
| `s4_h9_share_099/run-3/post_run_system.json` | 216 | `483b26636d38642f0b293a9605e77d95e54f671fbd5870682b027ff9e95e03ae` |
| `s4_h9_share_099/run-3/pre_run_gpu.json` | 3144 | `a1e82ba74eab84e6b7015cd51927aa63f5e741c564a68f8ae2fa4db32491d902` |
| `s4_h9_share_099/run-3/pre_run_system.json` | 216 | `45848bd61e38522ad4cd894ffbdba276da8ddc4bb2c5c713c82b7b016ec77192` |
| `s4_h9_share_099/run-3/run.json` | 4501 | `1e4e23063e9abfea03b52ad29f4aa3b916d4d347a33022d90f345da93e6ac6f9` |
| `s4_h9_share_099/run-3/server_stderr.log` | 40462 | `d3f7de5d9b8fa72af8f635cb1dc0fc4effddf9d46db359850d918e1112d585f5` |
| `s4_h9_share_099/run-3/typeperf_proc.csv` | 2002 | `63bf6cca3f7886459330cbaec2c71dd0114e781493fc08592fb48f3e40325a02` |
| `s4_s3_32k_q4_dio0/run-1/client.json` | 3859 | `9007af1efb15ad4df2a9baadd136f0b2d1c57b54be9798313dc0fbc85cde4f9d` |
| `s4_s3_32k_q4_dio0/run-1/dmon.csv` | 4119 | `11fd7cc2da49023f17ffdd26c45e354e11de6646b10b4bcae4fa067728dda435` |
| `s4_s3_32k_q4_dio0/run-1/post_run_gpu.json` | 3268 | `ad5fb6a4f4449f2ba93a6b2222f6ddf4d893a362674a36f84b78ca64fb1a9de3` |
| `s4_s3_32k_q4_dio0/run-1/post_run_system.json` | 214 | `fb8163d88b99323cbc6f24ea6a0ddc006394d607fa835c89fea431dffc6c4e13` |
| `s4_s3_32k_q4_dio0/run-1/pre_run_gpu.json` | 3144 | `a090688985c8884d57dbfd9c42a0a2edb8dfc93263ec69fd01446d5b2462fba8` |
| `s4_s3_32k_q4_dio0/run-1/pre_run_system.json` | 216 | `b2f99e00cd35e75014066b63bcfd86d070a34a40ee64c65357560b9f5c084383` |
| `s4_s3_32k_q4_dio0/run-1/run.json` | 4519 | `3f107e9c9ebf2227323482bf9059c16466437ddb9b45be06da0cd98a23d33d4c` |
| `s4_s3_32k_q4_dio0/run-1/server_stderr.log` | 40590 | `658c9bae7a6cdcde05bfea055fb13a5d645f0c8584bb78703ae29f17ab2db597` |
| `s4_s3_32k_q4_dio0/run-1/typeperf_proc.csv` | 2190 | `2fb6b81b297e72613dadfc4ad2b8c89065ef52476fa1d025d7aa4cefedcc23d2` |
| `s4_s3_32k_q4_dio0/run-2/client.json` | 3859 | `a02d05002dc46cd0c9428445b5d8d3292782267735b956648cee31e256a4f91e` |
| `s4_s3_32k_q4_dio0/run-2/dmon.csv` | 8238 | `85600f32dab0bfa90955605df3f5398d65a280a856d1a9e43a13b00d3f49a6c4` |
| `s4_s3_32k_q4_dio0/run-2/post_run_gpu.json` | 3269 | `c842f791bff3499c05fe25e73558e433b58b66e737f4d686e736832fdb56677c` |
| `s4_s3_32k_q4_dio0/run-2/post_run_system.json` | 216 | `db63e9969d72fc91aaa05e2a23c880f247dcab0d0bcbe5b7333b1f47edc65f0a` |
| `s4_s3_32k_q4_dio0/run-2/pre_run_gpu.json` | 3143 | `86fa6bd026d7f9f3b2e274fdb8f9b16890bded37cb9f0d3bfea972f4c31889bd` |
| `s4_s3_32k_q4_dio0/run-2/pre_run_system.json` | 214 | `9246eed565de461c6994b016c0ed094dd83f76f7e953afe7a16f82071fd48eef` |
| `s4_s3_32k_q4_dio0/run-2/run.json` | 4520 | `04c3d4c91be44b1470258f8c0b67d112ead03991ca8d42d73981545439d6a620` |
| `s4_s3_32k_q4_dio0/run-2/server_stderr.log` | 40590 | `1ce709ac713d7c2ee428dab5038c5a1e7045c08ba9330535e780acea165d8300` |
| `s4_s3_32k_q4_dio0/run-2/typeperf_proc.csv` | 2472 | `08ea4b00d37b0fc2b3d39d92529e9c389565668daf5ef2991e995c3167ba8553` |
| `s4_s3_32k_q4_dio0/run-3/client.json` | 3860 | `7e40e0d75f70fa24c0a2034bc25f1613b2635fbb4c06af4739d43e3c97d5dbb3` |
| `s4_s3_32k_q4_dio0/run-3/dmon.csv` | 4119 | `7cc9ab7114eb836191b8c4bb226957724e4139e8b693cf09bff5660a44c876ba` |
| `s4_s3_32k_q4_dio0/run-3/post_run_gpu.json` | 3269 | `dc55128e9d20dfc92de2959f6869a8f80268b6495844542cb79cd431a3af0827` |
| `s4_s3_32k_q4_dio0/run-3/post_run_system.json` | 216 | `7fad1beb49747adc6ab104600fe8c486ab48765a6b12161353d5b8d750d88aca` |
| `s4_s3_32k_q4_dio0/run-3/pre_run_gpu.json` | 3144 | `c98896ea2bdc9770c2d52bf7a3ae54fb364b18ef48850eb8cc10ec1b9ec24919` |
| `s4_s3_32k_q4_dio0/run-3/pre_run_system.json` | 216 | `17505138ab63e632bff5a1e56970fbc4a77b614c97206cd6a1ee656d4c118a54` |
| `s4_s3_32k_q4_dio0/run-3/run.json` | 4521 | `315bb86cbcea75a30c7b9504e80366d634478f5add60de4e7f9dad355a953e06` |
| `s4_s3_32k_q4_dio0/run-3/server_stderr.log` | 40590 | `3af9cb8df2bdf977d01717026d877cdaaafc09e0f2775e5bbba7c7b15d26b636` |
| `s4_s3_32k_q4_dio0/run-3/typeperf_proc.csv` | 2190 | `aa8973bcd9ee8599d19bd201b11abcb6628a881d8ccf59fa47b8e01aee4f00e2` |
| `s4_s3_32k_q4_dio1/run-1/client.json` | 3865 | `263ec51aaf95d17d2cb89cf3afba73c68b965a5744329200a754596e5dbab3de` |
| `s4_s3_32k_q4_dio1/run-1/dmon.csv` | 20595 | `3090d86b58978a1bbad96736275e8b03a8b9619c34f038a4623032c85aa44f36` |
| `s4_s3_32k_q4_dio1/run-1/post_run_gpu.json` | 3267 | `3b0b3c4075963c101f8552fcf007c0662b2986d6b15f259bb87b6aa06caf0405` |
| `s4_s3_32k_q4_dio1/run-1/post_run_system.json` | 216 | `661ecb5226f57acf5379cb151b7e1eb19d1201b69b8f97efe5cfdc3d6b3c31bd` |
| `s4_s3_32k_q4_dio1/run-1/pre_run_gpu.json` | 3144 | `2b85d410d365f56bc0df86ef8c99a3af4533b33540ab0bc0722e6565ee1d2573` |
| `s4_s3_32k_q4_dio1/run-1/pre_run_system.json` | 216 | `9b7f2cdd59a9a43830d8448d1dfb9a9973ca9c7f128cb96fdfdfd4b6d300a297` |
| `s4_s3_32k_q4_dio1/run-1/run.json` | 4524 | `5138baa6c66db3ca3a805ad9d2d6449a7ca71221e33bb270919148982f79d458` |
| `s4_s3_32k_q4_dio1/run-1/server_stderr.log` | 41366 | `b82f0762f4328d75ce239febe389249bae85b2bf320d8f2741060404bac6d338` |
| `s4_s3_32k_q4_dio1/run-1/typeperf_proc.csv` | 6608 | `34b0c76b6f7059d2a9465a4d33fd10d1081944afd8867314224f260b09caa439` |
| `s4_s3_32k_q4_dio1/run-2/client.json` | 3852 | `93a0bf8625b7bef36699787ae935c6687c217e9966750c17739e9e3f1f5e1877` |
| `s4_s3_32k_q4_dio1/run-2/dmon.csv` | 16476 | `6ebbdbb26f5b745efd7bc1af8323e00e11afe58d2a9bcdc8b5b82a543a09b6cc` |
| `s4_s3_32k_q4_dio1/run-2/post_run_gpu.json` | 3267 | `5b1d9333d4f91f9999a830e634759df5ad31198755e1db5399a8a7f74edc065c` |
| `s4_s3_32k_q4_dio1/run-2/post_run_system.json` | 216 | `b639686a7b82bac2a85c5c7d37675557f5af935eedff5d9eb83d7322d211aed9` |
| `s4_s3_32k_q4_dio1/run-2/pre_run_gpu.json` | 3143 | `45cb35404c9f1dbd00db80280c5ca9dcf61d0906fe6cb8a012333823dfab5eab` |
| `s4_s3_32k_q4_dio1/run-2/pre_run_system.json` | 216 | `4c78aad10a494bac673ba78af842646104df18089e403b4dd71eda100cff2f53` |
| `s4_s3_32k_q4_dio1/run-2/run.json` | 4512 | `d62e330dad7a83d75e7ff4b26689b4dea7227515c67cb217b12277a936bdb3c3` |
| `s4_s3_32k_q4_dio1/run-2/server_stderr.log` | 41781 | `2cb4f2448123282b05117af9e5d906d6789cc1f7d4c22226eb5eb2e024403b8d` |
| `s4_s3_32k_q4_dio1/run-2/typeperf_proc.csv` | 5151 | `5b0e238768f85f73794ca16390d551363f2fb458368af93e43fb03b1f7103bb1` |
| `s4_s3_32k_q4_dio1/run-3/client.json` | 3857 | `1fdd9dbfc3ef80429e54ae25c580a561ddb9ec1136e3ebeab6f88d1b09c06944` |
| `s4_s3_32k_q4_dio1/run-3/dmon.csv` | 24714 | `69c530bc9d3201e91dcabe02ef8118f0496801eda8225a232c2da0d16afbbccd` |
| `s4_s3_32k_q4_dio1/run-3/post_run_gpu.json` | 3270 | `fcd704e7fef666ca5005143a8cfdfe23250e8bfec899c4826eb702b97539b20e` |
| `s4_s3_32k_q4_dio1/run-3/post_run_system.json` | 216 | `1d9a101004bdc945d445b7a10ad6853dabeffeba4df2b7e602357f6b18d7202d` |
| `s4_s3_32k_q4_dio1/run-3/pre_run_gpu.json` | 3144 | `ced668c2d35f70387197580e1ae87ca6c9b021f8cae62d178a350fdff8184048` |
| `s4_s3_32k_q4_dio1/run-3/pre_run_system.json` | 216 | `d40da2a150a9eadfc0bf7a488f06d725d06b61eb0f1d465f8f72b591faa98fd2` |
| `s4_s3_32k_q4_dio1/run-3/run.json` | 4518 | `240419d2d382c7a897cfc1e424569d811358a8912ef49ee371cf3428c3a3973c` |
| `s4_s3_32k_q4_dio1/run-3/server_stderr.log` | 41578 | `6267102b9c609dbe8ad5994541128685ea1e7fa1bae531332626d38807fa59f5` |
| `s4_s3_32k_q4_dio1/run-3/typeperf_proc.csv` | 7360 | `466855fb952cdb02496cfffc21125fcaa7d4085fc3c1e6ec386cbf7ecba08e90` |
| `system_profile.json` | 951 | `1b8488ffcdf59c9d8daf1327ac532ad3daff8195cc21ad9f647b3a000e96a523` |
