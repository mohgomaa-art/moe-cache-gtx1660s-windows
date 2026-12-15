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

## 4. Repository `benchmarks/raw/` Inventory (M1 Controlled + M0 Scrubbed Prior Logs)

Note on M1 scope: Controlled M1d (`cliff_ncmoe_28`, `cliff_ncmoe_26`, `n=3`), M1e (`cold` vs `warm`, `n=3`), and M1c partial (`bench_ncmoe_48` through `bench_ncmoe_40`, `r=5`) completed before the user directed stopping further benchmarking (`stop benshmarking we have already enough to note`). Remaining planned runs (M1a `n=5` server matrix, M1b isolated `8K` vs `16K` at `cache 3072`, remaining M1c points `39..24`, and M1f `llama-perplexity`) were not executed and remain unmeasured or `n=1`/`n=2` from Session 1 exploratory logs.

Note on Session 3 (`v0.2.0` Optimization Before/After Extension): `12` complete two-turn desktop-load optimization benchmarks (`~9.5 GiB` free physical RAM) plus `1` post-optimization live UI cancellation verification log (`opt_ui_cancel_32k_q4`) are stored under `benchmarks/raw/opt_*/run-1/` and extracted strictly separately into `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json`.

Expected `benchmarks/processed/runs.csv` total rows: `79` across `30` series. Expected `benchmarks/processed/optimization_ab.csv` rows: `12`.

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
| `system_profile.json` | 951 | `1b8488ffcdf59c9d8daf1327ac532ad3daff8195cc21ad9f647b3a000e96a523` |
