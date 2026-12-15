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
| `bench_ncmoe_40/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_40/run-1/bench_stdout.jsonl` | 2373 | `4e7b5bf8d63eadb9b0a375cd5793a159f702d56fded8f0d038c5ad85c3406d9d` |
| `bench_ncmoe_40/run-1/metrics.json` | 1044 | `7a8955f52881ec9c587917f97bdbd3d9de7d98ae70c602c11b509aaa4a4b88d5` |
| `bench_ncmoe_41/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_41/run-1/bench_stdout.jsonl` | 2371 | `0a960906af23730c9d43aa1af00912d24e99d865d4808073f0f5ef78bf25fed3` |
| `bench_ncmoe_41/run-1/metrics.json` | 1044 | `b0500071ad1f0bc11343af3e04b54a770424309ad04f730486fa7c6f0fdd7d4f` |
| `bench_ncmoe_42/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_42/run-1/bench_stdout.jsonl` | 2373 | `7621ec165c09564634914203af4b23f8bc6b121ef13dbf7faa3c252aaa68e154` |
| `bench_ncmoe_42/run-1/metrics.json` | 1044 | `34c03a24f8abd42818f1006fd3634970c0dca2a38d8aab2c6ced47206d978ed9` |
| `bench_ncmoe_43/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_43/run-1/bench_stdout.jsonl` | 2368 | `a8711e0d77e7d3589710b5b3af22cd814b0ea937ef724e6cde68ab036b39c78d` |
| `bench_ncmoe_43/run-1/metrics.json` | 1043 | `c903a4de5b21fc30503d01c6f484a694bba3e6f446fdff28ba5d38ae0bb8a9d5` |
| `bench_ncmoe_44/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_44/run-1/bench_stdout.jsonl` | 2368 | `481364046f57815b13ba67d4c3e45ffeeee3245f4d92866e54aee8a9abdc4d54` |
| `bench_ncmoe_44/run-1/metrics.json` | 1042 | `ae8f98b636293cf01ebbfdf26c0f7eb9c519065e17ba634085e16e696bf67bf3` |
| `bench_ncmoe_45/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_45/run-1/bench_stdout.jsonl` | 2369 | `2f9b2a6d3b07d2f416a41cc51e71d1f53cebd84cad33d693e3fd0bc43214e210` |
| `bench_ncmoe_45/run-1/metrics.json` | 1042 | `8597e9284c42515e9b3063112eec075c1faba0d096fd95a3b4c99892bf2800a1` |
| `bench_ncmoe_46/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_46/run-1/bench_stdout.jsonl` | 2377 | `f8ee2482580601ede35d7f0b7d96c6afcd3b05be073ca8a7e58004b5b2837f96` |
| `bench_ncmoe_46/run-1/metrics.json` | 1044 | `7a82cb538a4f7e84eb14a22531bc7e5edbb3e1f8e81190f0baa221cd3f713a65` |
| `bench_ncmoe_47/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_47/run-1/bench_stdout.jsonl` | 2379 | `73c936a0437c4693baa188810784041d2e10a48a1edf4426fc321a017c2d5563` |
| `bench_ncmoe_47/run-1/metrics.json` | 1046 | `529fe211d0b1fe940d0267e844ad902721e0c1d0cf68bafbee3972d5581f9acc` |
| `bench_ncmoe_48/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `bench_ncmoe_48/run-1/bench_stdout.jsonl` | 2379 | `b965aec798ca6ae1307b5dc222af5866aca2dc42696fbdc200e357faccdfaeec` |
| `bench_ncmoe_48/run-1/metrics.json` | 1047 | `fa6f9c5a631728e82b4711c4c70b38d3b8b8412a6e755e7214573230ee71909f` |
| `cliff_ncmoe_26/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_26/run-1/bench_stdout.jsonl` | 2289 | `25cad3b9399d33d74d3e9d6524273ab2e4d2611f2e50af79a1efe18d61abd48c` |
| `cliff_ncmoe_26/run-1/metrics.json` | 1150 | `260f656b729a0a32e7d0b184e2a3e08370bd31fb721a9249913b4bf44870725e` |
| `cliff_ncmoe_26/run-1/typeperf_raw.csv` | 3247 | `ffe3aadd240edfc79cd8baa2ae0ed495da7b442763e194a69b21581d1e76b302` |
| `cliff_ncmoe_26/run-2/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_26/run-2/bench_stdout.jsonl` | 2290 | `181b928cde5ccab5199a85f55de73bbbe008f091d1ac5bb01efb9632a8cf7935` |
| `cliff_ncmoe_26/run-2/metrics.json` | 1152 | `c6c1558e4ac480212554e4dc943847ad299e51c81bee043e7c21c67b7e1eba07` |
| `cliff_ncmoe_26/run-2/typeperf_raw.csv` | 2915 | `90648bbfdd3f4403d5e5a8ffe96c09203eb3825df3a40e606f8417e516204a13` |
| `cliff_ncmoe_26/run-3/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_26/run-3/bench_stdout.jsonl` | 2287 | `5cd61c892a604480a08ea17a3b6a7c9225720a4a71dc7ab3c0090ec50303a0f6` |
| `cliff_ncmoe_26/run-3/metrics.json` | 1150 | `5750e6970c5a842f570743fc7acbb90456db711c5e56c5cc50af8edcad9a78e5` |
| `cliff_ncmoe_26/run-3/typeperf_raw.csv` | 1917 | `94c26d246903d198081c2a34e189b76156dfd089026af2194739a688ff707025` |
| `cliff_ncmoe_28/run-1/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_28/run-1/bench_stdout.jsonl` | 2289 | `6eab63b3a0577fdfba44ceebefecf6df45f83f9c4d2892cc96e6f28c2f571d1f` |
| `cliff_ncmoe_28/run-1/metrics.json` | 1155 | `72a9299968b38d7f417a666a537c5af0e9adbad25b894cb608b756c07bb4fb56` |
| `cliff_ncmoe_28/run-1/typeperf_raw.csv` | 7189 | `633986a5a79ab1d829c66bb5d3ad4c1a1d78e23b1558550b6a26567dea6ac557` |
| `cliff_ncmoe_28/run-2/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_28/run-2/bench_stdout.jsonl` | 2287 | `b62910176a420af9296eef230336f521e6fa8a3b807321a38575bc69fdde5f98` |
| `cliff_ncmoe_28/run-2/metrics.json` | 1154 | `19fef27c8d63fd7d47e7943e4d61ded7069d6a34d823ce367b8cfe45ebc27f65` |
| `cliff_ncmoe_28/run-2/typeperf_raw.csv` | 5065 | `d5de8a1ec4b2ce01c73f43af66b907890b75697d0a6b161f9cce7152d2edb596` |
| `cliff_ncmoe_28/run-3/bench_stderr.log` | 629 | `4326824d4a0816751f84f86b6f91648d94add519929bff1fcb60ef2fbac45846` |
| `cliff_ncmoe_28/run-3/bench_stdout.jsonl` | 2287 | `bfedf4ecd85851407ba8134884a4b47f1ba3bb34245b5cfb41c985441e956700` |
| `cliff_ncmoe_28/run-3/metrics.json` | 1152 | `049d7af8e78619daf6f23c6817a379ea6978b6ebb221f2ba7c3b384c667161b5` |
| `cliff_ncmoe_28/run-3/typeperf_raw.csv` | 3398 | `dbf414794ad893840c501de02a9c1c0273b34c92e2006aa77820435bc8ea6b71` |
| `hr_kfs_audit/run-1/metrics.json` | 280 | `edeffd42035a25239a312e8d4174b0710b2783eabf894eb6aa2a0852cd957249` |
| `m1e_cold_cache_3584_8k/run-1/metrics.json` | 1681 | `3114f2991478ca0ba44692d74c9a0a41108b2f53f853155cc3554400a6a67d2a` |
| `m1e_cold_cache_3584_8k/run-1/server_stderr.log` | 4863 | `641483808da95c78028aadea853b0be24e31b3a52f0ad8adfc7047edc0d15130` |
| `m1e_cold_cache_3584_8k/run-2/metrics.json` | 1691 | `d5c36abf05573091840b1a195d4c7074560042edb222b95f14bdaceda2dfd7ac` |
| `m1e_cold_cache_3584_8k/run-2/server_stderr.log` | 4863 | `d2f56d464df6543192f391f560e60839aac1e5472bf9c9754e53f8b20c9d816a` |
| `m1e_cold_cache_3584_8k/run-3/metrics.json` | 1688 | `4cc6de16cb6a37544adcfad146e5c099c70e026cc9186644381b5540e2d7ed97` |
| `m1e_cold_cache_3584_8k/run-3/server_stderr.log` | 4760 | `8a56842b316cd5def0fdd4f3d971673aea3a9cd01e731defa233d57ec34601c6` |
| `m1e_cold_cpu_moe_8k/run-1/metrics.json` | 1686 | `17d756f9a6ff966a143bd0bf7b07b0ce28641d75fa2474260262a07088d268ae` |
| `m1e_cold_cpu_moe_8k/run-1/server_stderr.log` | 6424 | `616aab278f72141ccce6145ad1f854c2c44c6d6a1734653ef19c7950e08f7977` |
| `m1e_cold_cpu_moe_8k/run-2/metrics.json` | 1688 | `7c0216675c86593c777e2ddb6c200a9b24e174ab8da54d892bbf443f769ad9ae` |
| `m1e_cold_cpu_moe_8k/run-2/server_stderr.log` | 6422 | `097f45d6e97be43d2fe9cc5e04cff1cf8380d424971b8202b6684149438f0303` |
| `m1e_cold_cpu_moe_8k/run-3/metrics.json` | 1689 | `6c6b0684fe515c3bff841761fe553943f1b62ce673796abd3ee6bcf174761466` |
| `m1e_cold_cpu_moe_8k/run-3/server_stderr.log` | 6528 | `a0d080bfb983bb2c835408b4c7d4bef647c27723a807f9a9fc543c742220d598` |
| `m1e_warm_cache_3584_8k/run-1/metrics.json` | 2015 | `826912d2f4d1bec19b450add9feee7bc2433ff4d42db273a93b76dfc812b5387` |
| `m1e_warm_cache_3584_8k/run-1/server_stderr.log` | 4863 | `641483808da95c78028aadea853b0be24e31b3a52f0ad8adfc7047edc0d15130` |
| `m1e_warm_cache_3584_8k/run-2/metrics.json` | 2013 | `59d8a5fb5f59b36416c404d3010f3efd1804f7e35d2fecbcd6758f6d6adefd56` |
| `m1e_warm_cache_3584_8k/run-2/server_stderr.log` | 4863 | `d2f56d464df6543192f391f560e60839aac1e5472bf9c9754e53f8b20c9d816a` |
| `m1e_warm_cache_3584_8k/run-3/metrics.json` | 2013 | `5a18fdc21d66e91cb7ffea3edf09d7ca767681c6b70601d6826acf53c1bdc401` |
| `m1e_warm_cache_3584_8k/run-3/server_stderr.log` | 4760 | `8a56842b316cd5def0fdd4f3d971673aea3a9cd01e731defa233d57ec34601c6` |
| `m1e_warm_cpu_moe_8k/run-1/metrics.json` | 2012 | `27a3d1500fc71391eea5dae87146b343be7264940508423b7ad4b5c3f375dfb7` |
| `m1e_warm_cpu_moe_8k/run-1/server_stderr.log` | 6424 | `616aab278f72141ccce6145ad1f854c2c44c6d6a1734653ef19c7950e08f7977` |
| `m1e_warm_cpu_moe_8k/run-2/metrics.json` | 2012 | `7d499707362b82a18d7fa82eba5e97e181586d113aa5b1267a2195e08ba90ac3` |
| `m1e_warm_cpu_moe_8k/run-2/server_stderr.log` | 6422 | `097f45d6e97be43d2fe9cc5e04cff1cf8380d424971b8202b6684149438f0303` |
| `m1e_warm_cpu_moe_8k/run-3/metrics.json` | 2010 | `235a9b8eb594c22413cba5335f5b75310189f03c8f037795f28c5294c6ddb53a` |
| `m1e_warm_cpu_moe_8k/run-3/server_stderr.log` | 6528 | `a0d080bfb983bb2c835408b4c7d4bef647c27723a807f9a9fc543c742220d598` |
| `opt_32k_iq4nl_s95/run-1/metrics.json` | 412 | `bcf5efb7662c245100f8f830e5f20046c0f75c594a5a2cc5cfc52d22385a253b` |
| `opt_32k_iq4nl_s95/run-1/server_stderr.log` | 3457 | `894abbea8352d72dd719f36cbfd0a1c36e2d727a5a9e95384782eaa6022d445e` |
| `opt_32k_q4q4_s95_auto_dio/run-1/metrics.json` | 405 | `272c47ec85c2bf921b7c7b1f58250a79a34740ed8234dcdd9d1028df180ad3e9` |
| `opt_32k_q4q4_s95_auto_dio/run-1/server_stderr.log` | 32561 | `ee66cef029d5bf946cd594b4957c9c66304e2d3670d0029eba0f2ccf4238a2a2` |
| `opt_32k_q4q4_s95_dio1/run-1/metrics.json` | 398 | `30552fc1a964cef23e0beefe6543da4e22e0b176267cf2cce7affe75ca498b76` |
| `opt_32k_q4q4_s95_dio1/run-1/server_stderr.log` | 32590 | `a45eeeb153f8ef9f4358e9ff12748c798ef9b1d1f419c669c4243bad1db4c78e` |
| `opt_32k_q5q4_s95/run-1/metrics.json` | 408 | `618a84918faf2998dd6524cb6b00f83f8f2dffa92581160649f4c41089a4833a` |
| `opt_32k_q5q4_s95/run-1/server_stderr.log` | 3559 | `0a18a1bfe4e970c73c9eb1929a53c063e32adcd03f095e106bd93b34a163d92d` |
| `opt_8k_q8q8_ref/run-1/metrics.json` | 406 | `bb387027ae0989addf6410d93ab58b533445b74eb5f0ceb516f21341ff94cd76` |
| `opt_8k_q8q8_ref/run-1/server_stderr.log` | 3351 | `c6ba7eebafe892c615e9155bd9b5c31de886c7fb598c906d2b44336004d46d0f` |
| `opt_dio0_32k_q4q4_fastflags/run-1/metrics.json` | 413 | `2b8193416a2f35b150515bd1e14e021643caad40e0d105df8bc994f86bb9c136` |
| `opt_dio0_32k_q4q4_fastflags/run-1/server_stderr.log` | 31602 | `6788ce9445d22c7e2f48db9f7b6abfba661cd3c3ef02438eb3c6ea0645fa4d11` |
| `opt_dio0_32k_q4q4_ngram_reuse/run-1/metrics.json` | 417 | `51ae8195546b0d3ad7e652c42373956fe9c181546c908d0e753f1c16567ffe8f` |
| `opt_dio0_32k_q4q4_ngram_reuse/run-1/server_stderr.log` | 33240 | `db85156079b072cf64f714ff75845929fce107394f00ae283c7698d18b9a787b` |
| `opt_dio0_noreg_32k_q4q4/run-1/metrics.json` | 406 | `eedd729eabc5ab7f38cd387b503e637c002aa998d2ed216a9730a02e6aed50c8` |
| `opt_dio0_noreg_32k_q4q4/run-1/server_stderr.log` | 31417 | `f2ebab52feabccf60e0cf7d4b7246f0ae16f7463a2f337c0e5799ec91dc5f7c3` |
| `opt_dio0_pin_32k_q4q4/run-1/metrics.json` | 397 | `69119c1f03bb9ced8fa300432ee20350c81888d2bf4918daacb13d1879d65ade` |
| `opt_dio0_pin_32k_q4q4/run-1/server_stderr.log` | 31599 | `7796363fa2db7d908150b3c8156d36b3decfddf3eb924d21068192a93147d94a` |
| `opt_dio0_pin_32k_q8q8/run-1/metrics.json` | 397 | `710a7c7d42bdef5ddc9701d2ebb04aef5f078789cdf9467ad7e29c4947d01f42` |
| `opt_dio0_pin_32k_q8q8/run-1/server_stderr.log` | 31600 | `40bf40cf9032d82e44e113508079ab16b364e6764e25d9a61cd791d7ce2913e7` |
| `opt_dio0_pin_64k_q4q4/run-1/metrics.json` | 397 | `e2669974717d4038473de65860e108f7dead12336f57da756a6f60a2bb2ead50` |
| `opt_dio0_pin_64k_q4q4/run-1/server_stderr.log` | 31703 | `7d28129863c96da42b7615b376b8fd0da15c2d0955b75325a4b13d83d0aedff8` |
| `opt_dio0_s00_32k_q4q4/run-1/metrics.json` | 407 | `5d95125f82520553818270de96ab745e29aeacd6dd551b1dd4ff355d26566311` |
| `opt_dio0_s00_32k_q4q4/run-1/server_stderr.log` | 31595 | `c8cc3511353b01821e275af57b3a924908d8f444a68af1fb7f3e250d40ada5cc` |
| `opt_ui_cancel_32k_q4/run-1/server_stderr.log` | 2951 | `5aae6045746d1567ac32399c46d027e2dee37f20359c7778f2bfac78be035a31` |
| `perplexity_ablit_iq3_xxs/run-1/metrics.json` | 1369 | `d497c916577e3ed10e475c92955f96125b5a58aeb7016b7c71bc7c0f8a65b80d` |
| `perplexity_ablit_iq3_xxs/run-1/perplexity_stderr.log` | 1179 | `e629d842ccb1114ff87bbf9bfbda842057dd52759734713b1aa92c23833e94b8` |
| `perplexity_ablit_iq3_xxs/run-1/perplexity_stdout.log` | 227 | `e284a363bd242557daa2ba5bd89decec93c7c788661ed99e74a9ba7a2c118444` |
| `prior_bench_sweep_28_24/run-1/bench_sweep_stdout.txt` | 5663 | `f53a1ed415d08d43665861f9ab8048bb2f43687901b2711545a4c778c7a8eb96` |
| `prior_bench_sweep_48_30/run-1/bench_sweep_stdout.txt` | 13027 | `8b525f87c235dd935ce9c8294aca6d1b912bd6553b6022ebbf842847e27224a3` |
| `prior_server_cache_1536_8k/run-1/server_stderr.log` | 9123 | `5e3276b9f3ddbdeb715f1b8596924ec4f7c0a1eaecaf3a627bde9767b3371e80` |
| `prior_server_cache_3072_16k/run-1/server_stderr.log` | 8717 | `fbe50223d449f18a1118d5d454f3718f821fd0cd1192e4cfceb3d7a58b2c741d` |
| `prior_server_cache_3584_8k/run-1/server_stderr.log` | 8601 | `c2cd6ce5a9c2656f58a68a44daf1dca2a38493bd10eb51a03ba79385b67f5855` |
| `prior_server_cache_3584_8k/run-2/launcher_stdout.log` | 438 | `db081c165687be58bb6cb5cca6b676aadecc26fc3f770e13a2f2813ee1ba238d` |
| `prior_server_cache_3584_8k/run-2/responses.json` | 11200 | `d943635e4db0e1bb8b81d4f658ec93c50ce6d6aec84c7b2b92447dd474dc6396` |
| `prior_server_cache_3584_8k/run-2/server_stderr.log` | 8495 | `8bd35d0299cb0d63c983fd99b06d0066e8a23538c964d79c734a9996d61c8920` |
| `prior_server_cpu_moe_8k/run-1/server_stderr.log` | 11970 | `6855875671b70b0229e10a91b1ec26e84f5f8795fc5f99d0a569ed48652d4d82` |
| `prior_server_ncmoe_32_8k/run-1/server_stderr.log` | 10291 | `feea8883947448cec2a8920087fc9440e61fd1661105a1a7d4ffa9db4dca0eb9` |
| `s4_h1_cache_3584_s95/run-1/client.json` | 5774 | `511fce4b720e1f84a6f5a10d8a6f4d561b704060a82cf46f382c0318c8ad6848` |
| `s4_h1_cache_3584_s95/run-1/dmon.csv` | 12288 | `0db57aa0385ed22bbdc6b3a8fabdd6bcfec9c8ae94e939b592ad5addafcb4ced` |
| `s4_h1_cache_3584_s95/run-1/post_run_gpu.json` | 3152 | `56fd55b4a33b61ff4aaf8238114a2db2bc33d3e5066ee409ac64683ebff92b6e` |
| `s4_h1_cache_3584_s95/run-1/post_run_system.json` | 206 | `1f8a3156ce5a9609c8274d1f4bed577d1816f230a5409c9c8be0f54ce260f778` |
| `s4_h1_cache_3584_s95/run-1/pre_run_gpu.json` | 3039 | `fb604dbad2b6c446dff9278cdb813f220d0d576d135408d73aba02d55be7a5f5` |
| `s4_h1_cache_3584_s95/run-1/pre_run_system.json` | 207 | `fc4322e1ea36c7015605cb19826247f1240573af1a2f587db0986d2043e307a0` |
| `s4_h1_cache_3584_s95/run-1/run.json` | 6506 | `65a8ef9d4e4be2a0e2120dcc835d82bd4c5f4b56a4dc6f5df91d99df0fd92807` |
| `s4_h1_cache_3584_s95/run-1/server_stderr.log` | 48161 | `f7a2e0325e4ca68ff9e835e1849a604a1f2e22a4de1bf827bc6f8004cef70821` |
| `s4_h1_cache_3584_s95/run-1/typeperf_proc.csv` | 3987 | `f45a1a03c8440d558f7313765a029481e6ed1e9308fd4750bdf6ea98c1222151` |
| `s4_h1_cache_3584_s95/run-2/client.json` | 5753 | `50c3e0ca07c833136ae08d5be332e3a2b78c9337dc9085d799fa5752824d9547` |
| `s4_h1_cache_3584_s95/run-2/dmon.csv` | 12288 | `ac62c56769197e1c0ec79baefcc46265e77d8379be79d3ce5dec73fcedcee4ce` |
| `s4_h1_cache_3584_s95/run-2/post_run_gpu.json` | 3157 | `8f4e050665810ac16e548c2337b454fd1f944d32861391337ec7dede00f6602a` |
| `s4_h1_cache_3584_s95/run-2/post_run_system.json` | 206 | `d0f0239dc65a709fbcf8be88b5bdc8943726087e4935efd28145d752d61c6ab3` |
| `s4_h1_cache_3584_s95/run-2/pre_run_gpu.json` | 3036 | `26c9342936afecbf5d7e4b803bbcd77ec226993f9d27926b6a4d0bad99606e17` |
| `s4_h1_cache_3584_s95/run-2/pre_run_system.json` | 207 | `cd9ba0242759b31471d7a916122a65f340e928005601cf60392b28f2aeef33dd` |
| `s4_h1_cache_3584_s95/run-2/run.json` | 6486 | `a815064bad33107b4a566547d3755a2284559a4af7469bf399375112178df92c` |
| `s4_h1_cache_3584_s95/run-2/server_stderr.log` | 48159 | `41c1a31ba671bbe825357a9b739910ce44b5784a7af577c80448202d99058a9b` |
| `s4_h1_cache_3584_s95/run-2/typeperf_proc.csv` | 3435 | `467f9102820f03c51625ad66ece05d1dc340a95a1d5371ce4036672aa16aef43` |
| `s4_h1_cache_3584_s95/run-3/client.json` | 5766 | `22f6106392396a403253d3762caf9b7ec3ede44b11693ce88261daf6c19b3e46` |
| `s4_h1_cache_3584_s95/run-3/dmon.csv` | 12288 | `5dfb646ebca1f0e3be22bc479cf86f39c0886ac1e6622707d00029c2abde5fe1` |
| `s4_h1_cache_3584_s95/run-3/post_run_gpu.json` | 3156 | `805743911c6b2e085972ae9a3ea3a25c2f3f413f086cbba6eef2769ce288465e` |
| `s4_h1_cache_3584_s95/run-3/post_run_system.json` | 204 | `9549d9750859da8130405a84359e1e4d0668cba48b8fafe45802013870c44a8d` |
| `s4_h1_cache_3584_s95/run-3/pre_run_gpu.json` | 3037 | `e6051f2650f98b4a1ab84a2ded76c0cc070c62b7f1c0230d5a00951346cded5f` |
| `s4_h1_cache_3584_s95/run-3/pre_run_system.json` | 207 | `0865c7307ba3ebe993865917b7f618513df22a0cd28d7b1d6a726813e6402bb2` |
| `s4_h1_cache_3584_s95/run-3/run.json` | 6498 | `4d353fc52bfa8d492c3c52efd305bc26780c01e516001b15fda00d9cf48b94b1` |
| `s4_h1_cache_3584_s95/run-3/server_stderr.log` | 48055 | `9ef5951865c3903cf55ae63d5343b248c2b3e14ff5a3b3afe0874a494ba4cb35` |
| `s4_h1_cache_3584_s95/run-3/typeperf_proc.csv` | 3435 | `95454a9a801482e6f378eebcdf62f374b421968da3dc5e15c7fdbb13eeaed18a` |
| `s4_h1_cpu_moe/run-1/client.json` | 5784 | `b3c7a35c80e029b40a4cfa735142fee685fe2b8f4004a94a3e17e7f00a10e464` |
| `s4_h1_cpu_moe/run-1/dmon.csv` | 36864 | `62459c459c420da226580266c024284df67ae64ef0c254bf4c80c08fcc7c1069` |
| `s4_h1_cpu_moe/run-1/post_run_gpu.json` | 3157 | `629f7388e7dcb9f0e7192a2b4316363d2c0eb68726d2673e1935ce0a785cb8f9` |
| `s4_h1_cpu_moe/run-1/post_run_system.json` | 204 | `2bd219d198d57a6a07fd75af1ab67b7664a850f05592a78c30b07a7fde4f89b4` |
| `s4_h1_cpu_moe/run-1/pre_run_gpu.json` | 3375 | `89c77793a75f5b48725a89ebbf0712260fe8187e6f63975a8382715837c6ffd9` |
| `s4_h1_cpu_moe/run-1/pre_run_system.json` | 207 | `ea2b055bdaa41b60c3fa817f8f00f38ae52baae0c86c2d943b44574f514b81ae` |
| `s4_h1_cpu_moe/run-1/run.json` | 6434 | `f3d3dc33d4e66872f35e192bab039122b4978157730d34da93161e17a8b29dc4` |
| `s4_h1_cpu_moe/run-1/server_stderr.log` | 49425 | `c8343d716146aad1c8687a9609bc0c61e10bcd21e1e3ffdbc118bb4326296b2d` |
| `s4_h1_cpu_moe/run-1/typeperf_proc.csv` | 10027 | `2d46ebc8794c4508d38feff0a977c75dab1e4efa830e0b5bb713521da98aec04` |
| `s4_h1_cpu_moe/run-2/client.json` | 5781 | `f3de84a30778df8ee7ad17598b8918cda656a9dbfe005e43c6b6ad688d48b18c` |
| `s4_h1_cpu_moe/run-2/dmon.csv` | 28672 | `605bf271575e0f2cd3400e115891b795e3fb76ec82ec331b280e1717f4486b17` |
| `s4_h1_cpu_moe/run-2/post_run_gpu.json` | 3156 | `4d1ba3a664e13b349e9865d87f03744d7b3d8f3d43d70b2483d127591078b7cd` |
| `s4_h1_cpu_moe/run-2/post_run_system.json` | 207 | `e8e27892b94e2bac16bade609158b6c424f99a8f3f4e1f1e1f282dedb7091970` |
| `s4_h1_cpu_moe/run-2/pre_run_gpu.json` | 3037 | `56b9578b16e0f0ac8d04b1c12156652c4e5f52f044026ace8b8d1fc5c2697b50` |
| `s4_h1_cpu_moe/run-2/pre_run_system.json` | 207 | `eba60938318907c48181e448b68d7419eeea73aa7e17f991fc02281387f6dd6a` |
| `s4_h1_cpu_moe/run-2/run.json` | 6431 | `0c1b842ab34b4092e203a57babd8adac0f2d24dfe52bf91f9778382a072c6a5d` |
| `s4_h1_cpu_moe/run-2/server_stderr.log` | 49118 | `361b252197c40ceccab1d0a3e126f96c44fafba9141e93b850e5a145d847da6f` |
| `s4_h1_cpu_moe/run-2/typeperf_proc.csv` | 8135 | `1ede173b9e6cc12d9fa7fde7e63d30dd8694e842b3c2d7595c30f82240bba8fc` |
| `s4_h1_cpu_moe/run-3/client.json` | 5780 | `ba523b32a3a4698c660e37b25242d9a1af5e54af840236fc3907e82120cc7f6a` |
| `s4_h1_cpu_moe/run-3/dmon.csv` | 28672 | `6a6357285ad6a29ca702071e8e724c5341285636973b2c480cb90c2e495b6e93` |
| `s4_h1_cpu_moe/run-3/post_run_gpu.json` | 3156 | `a198fa60a60b1eb34395dad450247fe35102f15d59ef5c1dcacfd9d47d24d062` |
| `s4_h1_cpu_moe/run-3/post_run_system.json` | 206 | `4cb459cd1989566db8cc63017e65c8964686795a3ca066c64ff3e9292bc9a7c8` |
| `s4_h1_cpu_moe/run-3/pre_run_gpu.json` | 3036 | `d9bc6f31310df3266c603112066b775af7dc60633426ec9db9a4052d197f7b18` |
| `s4_h1_cpu_moe/run-3/pre_run_system.json` | 207 | `78656df4c5403fe2bb3fd8313ae1058cf9588c0c7ca25087531c3b0075f4ef91` |
| `s4_h1_cpu_moe/run-3/run.json` | 6430 | `17d9909cb365a3bc76056122ddaffd6d0a98365ce418a2c23cffc853716847dd` |
| `s4_h1_cpu_moe/run-3/server_stderr.log` | 49115 | `dccb781f176ebae406c050981b2ce6af553c2bd453b36eebe4e12b01b5f4b60e` |
| `s4_h1_cpu_moe/run-3/typeperf_proc.csv` | 7784 | `b9ad302ac4293f3e5f24508f43a70cbacb5040565c09438f280e25d5cf8f540b` |
| `s4_h3_cache_1024/run-1/client.json` | 3741 | `4d2b41ceea1b877736e3ac6072d1da0469ded0e7d04d9a0a6e12650e28ddf33e` |
| `s4_h3_cache_1024/run-1/dmon.csv` | 8192 | `f2d9540dcbd538705a8c4769a33e9e186db0626f106ea77f904c9513a632e420` |
| `s4_h3_cache_1024/run-1/post_run_gpu.json` | 3158 | `80e46e7cd5b06e2e812a81b7c90b5f026163b6356a109b712843ccb315aeb16d` |
| `s4_h3_cache_1024/run-1/post_run_system.json` | 207 | `23d4e709f5ad2b2e7a05dd9518173a345f86b12dec182628439f86554a4ad2b7` |
| `s4_h3_cache_1024/run-1/pre_run_gpu.json` | 3037 | `ce03c2f8fe3826de6c7215265026cc8ace46c16a4f247896f47c24630e139354` |
| `s4_h3_cache_1024/run-1/pre_run_system.json` | 207 | `9bfafe2ecce1fa0b38b56e3312e9f5e9e27a2662b6bdb4d41727f1ef33a42f14` |
| `s4_h3_cache_1024/run-1/run.json` | 4374 | `095c0ad6853ca30a085ad4c8726b1f22ec8751b8d8e70996406d22b11911fd1c` |
| `s4_h3_cache_1024/run-1/server_stderr.log` | 40316 | `5daec57919ac7f7d9290cdf55f58c55898a35f073936334702c79da01dc2798d` |
| `s4_h3_cache_1024/run-1/typeperf_proc.csv` | 3159 | `b2703ccb5686baabb107570f308d596c7c70e0b6f35741401ae1d23cb7023a7e` |
| `s4_h3_cache_1024/run-2/client.json` | 3742 | `27c8a4e9be882f4be17ab8eccdeeb20ca9f3447c37b1841aacb74f4a89b74c81` |
| `s4_h3_cache_1024/run-2/dmon.csv` | 8192 | `f77f0d3cf798cd92018f64c8054fd8dd43cd6ae1c90052f85f8d1d3cff4659af` |
| `s4_h3_cache_1024/run-2/post_run_gpu.json` | 3158 | `e4827f68690f6beb371ff2ae8c18888ee9f6025a31fb8fd5dbb1e2236b2da440` |
| `s4_h3_cache_1024/run-2/post_run_system.json` | 207 | `a41791be0dd2ad7ebf031be392b7027a6db8005e0041ef1acfde84bc8f800bf0` |
| `s4_h3_cache_1024/run-2/pre_run_gpu.json` | 3037 | `b75cd560c6fd38c2fc535d5327669244fc46547506b9cf51a7c3cd1672c11d0e` |
| `s4_h3_cache_1024/run-2/pre_run_system.json` | 207 | `51970a038a6dc191f7556f093dada70d6fb9f2e704e6bdb8d079b53ce2c7e7fb` |
| `s4_h3_cache_1024/run-2/run.json` | 4375 | `471a1457ea476c4aff308563d0938f8ef7a6ecd4d436e4edd75739486b7a5a0c` |
| `s4_h3_cache_1024/run-2/server_stderr.log` | 40316 | `94b57ff7125081069e6dd381914b3937877a23401e6ce96f0313bc4d0e15163f` |
| `s4_h3_cache_1024/run-2/typeperf_proc.csv` | 2653 | `5c933842a8c8c8c7c90b6bd8b57eaa3d038d3dcb815f7e6dcb3005b1221fd6a9` |
| `s4_h3_cache_1024/run-3/client.json` | 3745 | `ebadb8f96057cc80c4286857b83147ffb4e2210cef356ec5d3789680a8717f65` |
| `s4_h3_cache_1024/run-3/dmon.csv` | 8192 | `a82b43aa218471c5e1a40229fcf7c3376a80f84aabbc7fed216b5d87c2b81db2` |
| `s4_h3_cache_1024/run-3/post_run_gpu.json` | 3158 | `2303224e8809f14ab9b39aafb2fa7c1d7eab235ebe4c0352b299b3e2044b9db0` |
| `s4_h3_cache_1024/run-3/post_run_system.json` | 207 | `878c5ec859256fa2488409f002b2a906ca360d293d106dbc1c694f13be80abf8` |
| `s4_h3_cache_1024/run-3/pre_run_gpu.json` | 3036 | `81f04150149e7e0ad0f79153b7ffc977782d2e9090770b2b203b0f9caf602eb9` |
| `s4_h3_cache_1024/run-3/pre_run_system.json` | 207 | `99e2179224b5394a205ba26bd53b0464bc9c1f0366b2d2e5dcf06e153f12d896` |
| `s4_h3_cache_1024/run-3/run.json` | 4378 | `de25b41a6e21c895f8659aea281f6738f9ea7772d26ed48fadc445187f03497f` |
| `s4_h3_cache_1024/run-3/server_stderr.log` | 40314 | `52a335d1e4f0b1c797c1fa9eae6f3f7541da9f0edb5e30b3d08c111b118b5bec` |
| `s4_h3_cache_1024/run-3/typeperf_proc.csv` | 2561 | `cb45aca04dfc922af570959acf8a463fc39b39c2c0a2ce4152d563f882c2cedc` |
| `s4_h3_cache_1536/run-1/client.json` | 3745 | `5ea6cca6a0825ba848b5ef21e53c37849c5c5a0172da145f5e313df1ae407ca0` |
| `s4_h3_cache_1536/run-1/dmon.csv` | 8192 | `ec16c1ba756e40372c319eeefd0b9cf772491f498e65bf1b0b22733411e204ad` |
| `s4_h3_cache_1536/run-1/post_run_gpu.json` | 3158 | `09fcf62accdc57f719ac2fd7fcc3c50c0fbe8e6dee3859da61a46090aea08326` |
| `s4_h3_cache_1536/run-1/post_run_system.json` | 207 | `c6504d249a5ec3e5230193129e3d8b15432fb8c9bcdb0b2f57016e36dd727c74` |
| `s4_h3_cache_1536/run-1/pre_run_gpu.json` | 3037 | `b7f965c1ab468799dfb42800512036a681e1c4151ba8b0f67158f8e01ef09cb4` |
| `s4_h3_cache_1536/run-1/pre_run_system.json` | 205 | `4b75ea0561de145f3d8c8eb3a6707ef2c9a89963bb10e42925f4d4c2a5bce638` |
| `s4_h3_cache_1536/run-1/run.json` | 4378 | `f235bcc687b004463f9218645151107a49bc3eb0441d5b3b8b3288872302bdd8` |
| `s4_h3_cache_1536/run-1/server_stderr.log` | 40109 | `4c10d6289e54096173e367df1bf565ad076b959b785f50c017ecd0246c35f520` |
| `s4_h3_cache_1536/run-1/typeperf_proc.csv` | 2377 | `93f2119301c2f16162dda0d83eeb7c13d6423a4225eb06ecee261804c5c8c81a` |
| `s4_h3_cache_1536/run-2/client.json` | 3748 | `decee5975ecc319d2570917ae1e8d8e147faf9545eb908a2c66f3c42adf45c61` |
| `s4_h3_cache_1536/run-2/dmon.csv` | 8192 | `f6f6ef7935a790111d35662fccd18eb759992b19ab5f9d942d919d7ad19d194c` |
| `s4_h3_cache_1536/run-2/post_run_gpu.json` | 3158 | `496d9c83efe0ac9f8f5a3e8a381d81e3a263e00817dabc9888e07ecd0e9516f2` |
| `s4_h3_cache_1536/run-2/post_run_system.json` | 207 | `a428dfa798c19317ed597f4a6333f8cc0b61c5c09d714446b1c7dc1b94653274` |
| `s4_h3_cache_1536/run-2/pre_run_gpu.json` | 3037 | `90fb13aac3dd259905b234efd6ec143e827671c2ffdad9fa69930ab854fd8acd` |
| `s4_h3_cache_1536/run-2/pre_run_system.json` | 207 | `7d0cbf06a209f135a005542f59936ce5e5876e41be08a5fececaf19d71b65d45` |
| `s4_h3_cache_1536/run-2/run.json` | 4381 | `fcb9bd3a98a37971b49dc116fec13443617c62a25a2e2d46ead6d3277fac7a40` |
| `s4_h3_cache_1536/run-2/server_stderr.log` | 40109 | `df3fff7c93eb5ee6ea20e1a54b1c4c99612567cb6bd2fba95921c2fa35baef1b` |
| `s4_h3_cache_1536/run-2/typeperf_proc.csv` | 2331 | `e1566d103d6b40bd5824fcf0740af6f36cd6422c671bced6d9dd3d56ca069e33` |
| `s4_h3_cache_1536/run-3/client.json` | 3734 | `fda8f3e053215109accf053160911c164c150e9083323321ab607a8f87c23d22` |
| `s4_h3_cache_1536/run-3/dmon.csv` | 8192 | `8942cc2c562fa28448052a00949352b0765cbf06d238921a4ae333c6f30407b2` |
| `s4_h3_cache_1536/run-3/post_run_gpu.json` | 3158 | `e0999beb6ca9b19274383289b70f2ef7675ef38804e8d0a08aa8e84c3d8a51f0` |
| `s4_h3_cache_1536/run-3/post_run_system.json` | 207 | `0a9c0a5ec96f763f3d156c5b0cc5f5b2cee73ddb537a2699297c270179a7416b` |
| `s4_h3_cache_1536/run-3/pre_run_gpu.json` | 3037 | `b0e8243b9ac1dabe1307878465ddfbdea855553bd0ebf8a2db67c59315840bca` |
| `s4_h3_cache_1536/run-3/pre_run_system.json` | 207 | `7f05d3fa0c2f93a6d82b820fce6b25453ba8fc1a5734fd62dc56edd8a81bea5e` |
| `s4_h3_cache_1536/run-3/run.json` | 4367 | `38a83658cce355b310c9b2fb7c84383b94fcfb1dff66de48bacd73273407fd82` |
| `s4_h3_cache_1536/run-3/server_stderr.log` | 40212 | `bbc24c1c0b5c1d4af12d006b4dc50ef57acaf7db8a73dfbfb00ddb4af2003da0` |
| `s4_h3_cache_1536/run-3/typeperf_proc.csv` | 2377 | `84921dd3f59d48b3ea1b59272527333fc301e9b94c702b92a657ec99f5e6fe83` |
| `s4_h3_cache_2048/run-1/client.json` | 3730 | `f54404292c54a0535701d87c033a666d1ec4517c09ca492970250f46bddca5b1` |
| `s4_h3_cache_2048/run-1/dmon.csv` | 4096 | `3eb7214346042c3befba37f7abc557c60e93c24520d3366786feeab613d884f9` |
| `s4_h3_cache_2048/run-1/post_run_gpu.json` | 3158 | `41f1a20b516357c943982c56ad8f7ba89b4af8d5e1a20dc4302c75d5374bd2d9` |
| `s4_h3_cache_2048/run-1/post_run_system.json` | 207 | `4c10d5bec7a3ad88558c47daba0d47c9641f85b19d766457db3c75ceea8f49bc` |
| `s4_h3_cache_2048/run-1/pre_run_gpu.json` | 3037 | `77df37120f7d8336a77f3f18b64baef082c875add0164afd93fef77c4fcccfa1` |
| `s4_h3_cache_2048/run-1/pre_run_system.json` | 207 | `ea949ae0ec81dcff1edc1dd2d177f6d5eb867e095b27a33c43b479713fbe91ba` |
| `s4_h3_cache_2048/run-1/run.json` | 4363 | `d8d5def046e7b31e8ceee1174b5c49c8106da58ac76d10e0b795556ac5627e2b` |
| `s4_h3_cache_2048/run-1/server_stderr.log` | 40107 | `fbf37a0ddc09845ea6fa8cdd0df31b2e07ac65d69c08818b6fa6523298587bee` |
| `s4_h3_cache_2048/run-1/typeperf_proc.csv` | 2193 | `f6ef004cc388d67e1a8338676be3c43958cbe9bc71c74759bb1fee654ff9552b` |
| `s4_h3_cache_2048/run-2/client.json` | 3737 | `ec1c30b999964a9acb10d2d331f43f3288a1254a0264b3f0a9f2eb518dcad004` |
| `s4_h3_cache_2048/run-2/dmon.csv` | 4096 | `463cde7cb40a3f0ff8a999886e7bd93bc47d8df337ed60261696ea21af332bd8` |
| `s4_h3_cache_2048/run-2/post_run_gpu.json` | 3157 | `165feed8fc350bda11f925287c804d4e9f2613784e820ceba7b4967ae28278a4` |
| `s4_h3_cache_2048/run-2/post_run_system.json` | 207 | `7589266aba9bbe3067a3d8d078ae77548020fbb717ff31f20b3ac497242b39db` |
| `s4_h3_cache_2048/run-2/pre_run_gpu.json` | 3037 | `f2f436c17ce65f687a1099693c27d1fe914c4173a63a07a09ffa8813427a8f7b` |
| `s4_h3_cache_2048/run-2/pre_run_system.json` | 207 | `832285a470eb586a77dab0e13f7c910c80a4306a14404f217de81e31e3b82628` |
| `s4_h3_cache_2048/run-2/run.json` | 4369 | `83397477ce76d8d5d696bf17688ff7b73f8f03b5cf40ca4e5a1e78ab9b50ff76` |
| `s4_h3_cache_2048/run-2/server_stderr.log` | 40109 | `ccee98b9efc67766c57e7ca0c7a4368d6f19f99a790db758e42e138fda073031` |
| `s4_h3_cache_2048/run-2/typeperf_proc.csv` | 2239 | `00099c8618057abaf65824ad7290fcf53ee2398ad47adc7c666a063246cc4a66` |
| `s4_h3_cache_2048/run-3/client.json` | 3722 | `3eb9d6cfd0a7e5b1e2ff846434472da3bfcec543f26cdc3117c1ca4b3d8cd4f7` |
| `s4_h3_cache_2048/run-3/dmon.csv` | 4096 | `806ca3e96cc7516a4c8e08d5c3c3bea999b953b1d868ad8129360ba0bc98ecbc` |
| `s4_h3_cache_2048/run-3/post_run_gpu.json` | 3157 | `c55f987e06fa596f60bb2ec24c23f1311c566c06435669b6ebfff73196403676` |
| `s4_h3_cache_2048/run-3/post_run_system.json` | 207 | `051484ab7be1db8740d1a851bca3f53d31913acc09fcd2e7dbfcdc5bfc4fba17` |
| `s4_h3_cache_2048/run-3/pre_run_gpu.json` | 3039 | `e9199dc293001676f499634b6250fd230d82b9f1a27cfd8a0678a8531c44e155` |
| `s4_h3_cache_2048/run-3/pre_run_system.json` | 207 | `256ccddbe927ee092ca52b177ed21d3add1fc60746ee83105ed4edc5236c5a58` |
| `s4_h3_cache_2048/run-3/run.json` | 4354 | `5bdd3a4d05efcceb44a9c0a0277f7dc93356dffe8a4324625b0756b7bd64a3f7` |
| `s4_h3_cache_2048/run-3/server_stderr.log` | 40109 | `2850e73ac83dcc1c6a01c188e0c04310d8e0bafa4676497423ef350d57741203` |
| `s4_h3_cache_2048/run-3/typeperf_proc.csv` | 2239 | `afce4fa88e3eb96b3646b1dea0b8475acbff3a4d5b00d00d51abcce693a1d96e` |
| `s4_h3_cache_2560/run-1/client.json` | 3736 | `e80deee984eed70b451908bf03e577fa07c6583ed1cb414e1db99d7b21b376b6` |
| `s4_h3_cache_2560/run-1/dmon.csv` | 4096 | `d1031c1dabcc931aed7cbb680e54dddf767d5363ea98e32839eeb82b17376cf9` |
| `s4_h3_cache_2560/run-1/post_run_gpu.json` | 3158 | `81278c29b0f9a8ae453e947dd5d7c78b8a76204b5891334d8e99a013e0231287` |
| `s4_h3_cache_2560/run-1/post_run_system.json` | 207 | `11d2a3b74fcb485d0ea35cfd80827f5cd32e6f710b9da7ce86ddfc2451be72d1` |
| `s4_h3_cache_2560/run-1/pre_run_gpu.json` | 3037 | `890d9bb4253d1e52146d9a23dd8e912a1aa1036b0547ef620e7454215713606a` |
| `s4_h3_cache_2560/run-1/pre_run_system.json` | 207 | `1d45df79c68a5390ec9d5481a4295876a8bea70773a7f4a91a647a2421123c7a` |
| `s4_h3_cache_2560/run-1/run.json` | 4369 | `625094fd5db11ae218310498058ead58d5970a026743db89be397284745f7ce2` |
| `s4_h3_cache_2560/run-1/server_stderr.log` | 40108 | `ed59e5b43c10284e2da8edfa727f61db2af26e7c9d441db56a332ab4c1e8e4c0` |
| `s4_h3_cache_2560/run-1/typeperf_proc.csv` | 2055 | `93be5e220ae384b16e24548b9e7119d977b33ebcbb68f4215292b48a90225cf3` |
| `s4_h3_cache_2560/run-2/client.json` | 3746 | `42cbeeb78374245c133ad213faac8b585d893dcbba7efd9ba5de0e17376e7dfe` |
| `s4_h3_cache_2560/run-2/dmon.csv` | 4096 | `cd178ed0215088ba9962a6180e801dad7a1a10c7688df5319b30f6776af5a127` |
| `s4_h3_cache_2560/run-2/post_run_gpu.json` | 3158 | `8ca34d61f4828704d0ff3e46d8bba8366f5598973c78a402f1a56a58415d5f99` |
| `s4_h3_cache_2560/run-2/post_run_system.json` | 207 | `18d5d561a45dfa2b7ced87ea87b02f9df6b5ebba288e84815ec40862ea432439` |
| `s4_h3_cache_2560/run-2/pre_run_gpu.json` | 3037 | `9e137d45357b25be8e48459d3cd3b16bb07c74fe05add95baf499378b661c00d` |
| `s4_h3_cache_2560/run-2/pre_run_system.json` | 207 | `39a1da4fa4112426a8c30cc55db6d65b75a07d4b13087cb09bd014704ed9d56d` |
| `s4_h3_cache_2560/run-2/run.json` | 4379 | `908d119a43d257fff44321a9aa4be708410561106307cf641918327f64c43550` |
| `s4_h3_cache_2560/run-2/server_stderr.log` | 40110 | `81f02ba351e3981630f59397fc38ba9bcf94e5685602da614eec6e88b42f7229` |
| `s4_h3_cache_2560/run-2/typeperf_proc.csv` | 2147 | `5f57de20243057d6703ceab9ff3e12fe01f62df63f4e7e17385ff19b76112bef` |
| `s4_h3_cache_2560/run-3/client.json` | 3743 | `8b1676e619078c055da27d50d520b46805cadcb4fba8d38bd56a76c09ec8c0e8` |
| `s4_h3_cache_2560/run-3/dmon.csv` | 4096 | `92a3741e22068077d74bd677c09f3d60ff080c9747ddce13742d842633ff130e` |
| `s4_h3_cache_2560/run-3/post_run_gpu.json` | 3158 | `a9764c9ffab2aa2d4161007aadaec80ee5d25e8032b9f63cb19516ace2c00363` |
| `s4_h3_cache_2560/run-3/post_run_system.json` | 207 | `f45a142c804627fc6caf9f05485f10fb7fb291fc26b31e2bdcb8c464cd55bdb6` |
| `s4_h3_cache_2560/run-3/pre_run_gpu.json` | 3037 | `3447962268d992d3d7d540d4b8790c4c91310082faf5789b30c9b219d56ddf0b` |
| `s4_h3_cache_2560/run-3/pre_run_system.json` | 207 | `23d94140a7e286f7ebb44b0d6abfecce19d514f80d795b92c7534de56047dab9` |
| `s4_h3_cache_2560/run-3/run.json` | 4376 | `00daa4c3adf46aa91a2e6762c9046e671aecfcb4e9c5b6a855265dce196e815e` |
| `s4_h3_cache_2560/run-3/server_stderr.log` | 40110 | `cfa35987647f2ea112cf640054338fee9b4f1cb5c607a05bb90deb32b13b25ba` |
| `s4_h3_cache_2560/run-3/typeperf_proc.csv` | 2055 | `3e3f2a2c171474f88eb6c58205d9898a878f4673ebf1c44cf3cbfa677437f292` |
| `s4_h3_cache_3072/run-1/client.json` | 3741 | `706b31e8572903c7084bbfb43ec03e13f7973dc399c865c45c04e08100bdddbc` |
| `s4_h3_cache_3072/run-1/dmon.csv` | 4096 | `3041c1eb91fe8542417fe7d8b5d846b7c78bd9ba18804a2c50f8ea326aa675bb` |
| `s4_h3_cache_3072/run-1/post_run_gpu.json` | 3156 | `c5c7a462ce9d410f90998c0cfe381c4c16cf0a70efe00048703674fa7d830d90` |
| `s4_h3_cache_3072/run-1/post_run_system.json` | 207 | `7e7a356405b7cb6e458d5cd12832f8286eebdc1be86028e861daae2500aedddb` |
| `s4_h3_cache_3072/run-1/pre_run_gpu.json` | 3037 | `3db3f322487125e9f38f89fbfa89ad05af7fe398d41e57da27e93e91e1a2b38d` |
| `s4_h3_cache_3072/run-1/pre_run_system.json` | 207 | `904ba14bc815e753db446d9d00c327547617ddd5dc961c4d4d40c27c4a3796f6` |
| `s4_h3_cache_3072/run-1/run.json` | 4373 | `fe7ec006e57234945ce7618580098691cabb55945c21eabe76e92227ff163b4d` |
| `s4_h3_cache_3072/run-1/server_stderr.log` | 39882 | `1e08cb2f35db76a04324f01c9871c8d4c432f4de2f44dd8c6332bb8d22cf90b8` |
| `s4_h3_cache_3072/run-1/typeperf_proc.csv` | 1917 | `bc2f08d3fd787f8c2ab5f8979edf66133e1d5f0548c412bb384e480a836f98e6` |
| `s4_h3_cache_3072/run-2/client.json` | 3734 | `4589d105c06af52e7aa8e1511e039019579db514c8a1d780d29a8df0e1a09a83` |
| `s4_h3_cache_3072/run-2/dmon.csv` | 4096 | `f12686df9476a1e6defafcee1c87d46c527b834e97ac67313e1d3eaf73c91ad0` |
| `s4_h3_cache_3072/run-2/post_run_gpu.json` | 3158 | `1d142de944831cd94e9f0b9808ae2145d48233e0c4713d72284dae9eeb9db79b` |
| `s4_h3_cache_3072/run-2/post_run_system.json` | 207 | `df18572cdf861e7c0acb1a37d2b9e529a96c5eeccea9be67b202a43604622856` |
| `s4_h3_cache_3072/run-2/pre_run_gpu.json` | 3037 | `a971a4fa39a18614806cccf20eed2ad15b7a68cea76af7bbf39989d4f3f28fdf` |
| `s4_h3_cache_3072/run-2/pre_run_system.json` | 207 | `c166b8ad61be04e1ada40d59bc20ea5e68511cd627bc4c43d5eb48816c5f7a4f` |
| `s4_h3_cache_3072/run-2/run.json` | 4367 | `fe92b905b7a45e1fcd995631023527b109b53cdcb2fad913e7b0ec4c7b27d4c4` |
| `s4_h3_cache_3072/run-2/server_stderr.log` | 39882 | `b4e20ee6624592147eaf3dfdd74e4b1d8877ba29d1b306cbf8ae7a0c3de6de28` |
| `s4_h3_cache_3072/run-2/typeperf_proc.csv` | 1963 | `54caf365a8b6a6b92fde0d3ef33a763ec2f7677c701ac536e091223894fd89b7` |
| `s4_h3_cache_3072/run-3/client.json` | 3741 | `fb59bd02794fcf967b72f954c0e5c171974e733a0179d1f3d6d9b7dc1767fa05` |
| `s4_h3_cache_3072/run-3/dmon.csv` | 4096 | `5950c1317dade0eceabff790f5bcae86ff290f39a4b755bc5c14c251c895bfe9` |
| `s4_h3_cache_3072/run-3/post_run_gpu.json` | 3158 | `8be21cd525c4237d13d789cd5ff1a3067e158bc3ef1dd9dac482a005f892d970` |
| `s4_h3_cache_3072/run-3/post_run_system.json` | 207 | `4b8d41b6a1d06cb53bf55e7a6f028bb3929183014aac58222e931cc650d634eb` |
| `s4_h3_cache_3072/run-3/pre_run_gpu.json` | 3037 | `da94029146eddcba17c7efbb9b402ae659c62283cd5a063df7cb826c82e60b6c` |
| `s4_h3_cache_3072/run-3/pre_run_system.json` | 207 | `67ec6c71dc3b74a10ec1809e617d74c15cc510646ea6787c649ceb67d19d2c50` |
| `s4_h3_cache_3072/run-3/run.json` | 4374 | `ac46041e8d3e04a844b34905a5bd951fb83c4fc526568b0f12bab5bb46af36c2` |
| `s4_h3_cache_3072/run-3/server_stderr.log` | 39882 | `b44d09ef42e99f0563d6b9fd107ff11ad8873cb7feb357d2cb41063358270903` |
| `s4_h3_cache_3072/run-3/typeperf_proc.csv` | 1963 | `9ba9d34754be55bc2b5486d03bda79377e36e6e5bae7be4ebd79ab39236c909b` |
| `s4_h3_cache_3584/run-1/client.json` | 3736 | `06e2417a65ba2546382ee9123ad55d2f6a43bf2d34857cf6fe3bbe2514fe336d` |
| `s4_h3_cache_3584/run-1/dmon.csv` | 4096 | `e1b0df171d85b5580f800502f61c3bd0b6148fe14aaa9673397099cedb66dd02` |
| `s4_h3_cache_3584/run-1/post_run_gpu.json` | 3156 | `4f6614f88f62c8cf669604147beab8f5ccb0897a8d62ba7c641c7e23dfe2d60c` |
| `s4_h3_cache_3584/run-1/post_run_system.json` | 207 | `6768287860e838c5824a687c4bf20ce20f5b4c267b409b3cdcf07be8e1ae7384` |
| `s4_h3_cache_3584/run-1/pre_run_gpu.json` | 3037 | `b80cca5acb69fcee3c45cf48c08afe07d790575d8e7dfeaf4d25abcc2b0331e2` |
| `s4_h3_cache_3584/run-1/pre_run_system.json` | 207 | `fed8a1e06b78915b38aad03b3f93dd21cc965781994c54b4aab3270d75acc37b` |
| `s4_h3_cache_3584/run-1/run.json` | 4368 | `36c667868ea0a764bc07f6c5cd016ffcc0b3a22337439cb963c2398241999a5a` |
| `s4_h3_cache_3584/run-1/server_stderr.log` | 39899 | `4d7349b0e954097892af3cdce24d43a882c7f2eed6b64730a24b9d413b012753` |
| `s4_h3_cache_3584/run-1/typeperf_proc.csv` | 2101 | `8d5d7c4f1afefc2e72c9d23b2b2557a924c318a6e06c3cb5175c28ebfcc4ed47` |
| `s4_h3_cache_3584/run-2/client.json` | 3733 | `e5eec5e2939d360dcd58c47af5d894236b2e950c0a7b000f1252867099a049d7` |
| `s4_h3_cache_3584/run-2/dmon.csv` | 4096 | `9540812ddd9115d8d940d0a6dbca29bb43518340b79f2ec2651309aef4eabac2` |
| `s4_h3_cache_3584/run-2/post_run_gpu.json` | 3157 | `e3afef3aac395d0461430bc63e9c323c4b1c480ea2c19d6aff2b738d77a879bc` |
| `s4_h3_cache_3584/run-2/post_run_system.json` | 207 | `234e031e1591e298073bbab428f72bc4c03f8ab4aaa9f23b1130e843184f25ef` |
| `s4_h3_cache_3584/run-2/pre_run_gpu.json` | 3037 | `94e2bf0e70f9063b70bd617f9ed19be37a531a8fd4cec18c1d6dcda36e640917` |
| `s4_h3_cache_3584/run-2/pre_run_system.json` | 207 | `853752784c768fe6552848783b183b14a2cca8b3f0fb2c98c6b3b564e2a27b35` |
| `s4_h3_cache_3584/run-2/run.json` | 4366 | `3ab0a358d070e34c0320e0bfaee0c8cbb489ad2ff6f101246d693ec18331c343` |
| `s4_h3_cache_3584/run-2/server_stderr.log` | 39899 | `6db923a0634f1706d5fa68e6cbf1f76ef6ba01e6b0363961fabc2153d6025762` |
| `s4_h3_cache_3584/run-2/typeperf_proc.csv` | 1871 | `89b1a49e9f185dc8e6b35791117b3d9863a7d7c7ecadb2012c79b02339096c0d` |
| `s4_h3_cache_3584/run-3/client.json` | 3732 | `da68a61d0b1792ac5d8e5bf00af33fa5159ea37d7a096edc68dc831ad12070e3` |
| `s4_h3_cache_3584/run-3/dmon.csv` | 4096 | `e739625b70dc02e5f4d5a1328408fbf4e8527aff4389930adc6dd4e966a2d96d` |
| `s4_h3_cache_3584/run-3/post_run_gpu.json` | 3157 | `88cd0bf3b81bdead07429747b196aab037daac7f6a2133f6e934526709f650c5` |
| `s4_h3_cache_3584/run-3/post_run_system.json` | 207 | `1ad51b6c3a8a40499bb059f866a01d2de8fc51cc8a01bc8376783fb2e36d9bde` |
| `s4_h3_cache_3584/run-3/pre_run_gpu.json` | 3037 | `f53cba0679286de5ffedc909914c5d377229fa3661737953d33e1fa8cb08000b` |
| `s4_h3_cache_3584/run-3/pre_run_system.json` | 207 | `f602cb44c8a4bce8a0c866caf2ca57abec8527057ce57f43646593519a912843` |
| `s4_h3_cache_3584/run-3/run.json` | 4365 | `bf349129e8337004ba0836ebd1b5cc8ce1ae6587ef66099370c2839d09cc9e49` |
| `s4_h3_cache_3584/run-3/server_stderr.log` | 39899 | `464f89ba995ec0706e40f1a5bd770b4d9f83d86f08d5074fc2a131d0cd896e14` |
| `s4_h3_cache_3584/run-3/typeperf_proc.csv` | 1871 | `a77032675e969975a8d1fc8086fbe048540ef0674fe019dc880a8d6aac83b7aa` |
| `s4_h3_cache_4096/run-1/client.json` | 3747 | `42e0dd9e7bfe1c798aefd7b300e5583f0306f5cd5c4db9c43cf346a30cd5ab94` |
| `s4_h3_cache_4096/run-1/dmon.csv` | 4096 | `093eb6b9ce124da21836d9a689c132838f4e663b7caac3970fdfb46f5d461b5b` |
| `s4_h3_cache_4096/run-1/post_run_gpu.json` | 3156 | `157746bcc099e6b029a11fceea1711965419b46190bc5b9f582510b12b65ad33` |
| `s4_h3_cache_4096/run-1/post_run_system.json` | 206 | `077d83b19f23fc67385e3f9b91a499752e85a8e112232bc5e64c27484b58fbed` |
| `s4_h3_cache_4096/run-1/pre_run_gpu.json` | 3037 | `55e7ae9fc563ec7ab0443d6bcb72d3e9b3e05db30ae40de20a410221f6a0788b` |
| `s4_h3_cache_4096/run-1/pre_run_system.json` | 207 | `394ce9acc4b2d45a1be360ebd8db126771ab733e69f40b2bf4f6e1013a9c9103` |
| `s4_h3_cache_4096/run-1/run.json` | 4379 | `e75caad5367829960d0ba3caa3ac062371d1e24d4d4edeeaec908df9524f3156` |
| `s4_h3_cache_4096/run-1/server_stderr.log` | 39899 | `317e0ebc4b5efee843cb0e504df5b73df901ff0581b2100b88ae2c7b2f9a967a` |
| `s4_h3_cache_4096/run-1/typeperf_proc.csv` | 1963 | `3b8899c9819f4ff68e615f292fe2bd1e71df36bc8761147efd6473aaaa2351dd` |
| `s4_h3_cache_4096/run-2/client.json` | 3743 | `3715d443361bcbf9deba8ec895a1260e030501c5ed14e0efaaf488c6caee5d1b` |
| `s4_h3_cache_4096/run-2/dmon.csv` | 4096 | `23879d187fec0f5374f00ffcf1eb55f4c2da07a880cadc8ca9a2a2d13732c868` |
| `s4_h3_cache_4096/run-2/post_run_gpu.json` | 3156 | `167dc42486f2077d1c5ef5c6684ab3b27a9f21c124875bfd8f969e6eaccbaead` |
| `s4_h3_cache_4096/run-2/post_run_system.json` | 205 | `59d7f24cc9cc0fd3d79906072def0c21460079591fda444f64bb1a9c387880c4` |
| `s4_h3_cache_4096/run-2/pre_run_gpu.json` | 3037 | `9b66f392a1738694f007aaf5472a7fc88aaa069f144d489e2aa4373fe9a231fe` |
| `s4_h3_cache_4096/run-2/pre_run_system.json` | 207 | `8bb93d3a7a0e8f14718a52593c3c5f9103d3159d481a18ca7faad6a575f898ab` |
| `s4_h3_cache_4096/run-2/run.json` | 4375 | `6f205fea208c494e600cdb8b28694c7bf00469460c16fdad0d48595db8d3cdae` |
| `s4_h3_cache_4096/run-2/server_stderr.log` | 39899 | `a0c76e76ae87b32cb08c11ac0aa8028d44b1162d1c76d172f879ea4bebb15bc5` |
| `s4_h3_cache_4096/run-2/typeperf_proc.csv` | 2055 | `d1776ce4aebb4d11ded870c3b6772e8ada1b9ce75dc5dc0509bf5def1de304f6` |
| `s4_h3_cache_4096/run-3/client.json` | 3733 | `4718a6f1799ff00bb86b9772084818fb841269f46b0466ff4a68b3e80f564c36` |
| `s4_h3_cache_4096/run-3/dmon.csv` | 4096 | `b06215e5dad6fad3c3340e62fe2b26224bf0dacccc2147562f022206dc7a2e44` |
| `s4_h3_cache_4096/run-3/post_run_gpu.json` | 3157 | `ec9739a43f5cb3c16eefd5b35279628976f117d89c67eaffd9b524346c35484a` |
| `s4_h3_cache_4096/run-3/post_run_system.json` | 205 | `625839a4b43632c97087b33d838492031df8d445eccf9eb58a62bd23e648163d` |
| `s4_h3_cache_4096/run-3/pre_run_gpu.json` | 3037 | `8626a335bea8f6a1e77fc52e417210c2b942f905c305fb0b9e5d3baacc3d3c1d` |
| `s4_h3_cache_4096/run-3/pre_run_system.json` | 205 | `3cf21738e8dd968e829750209b254ebe95e530f87d18682a6a78e69ae71713ba` |
| `s4_h3_cache_4096/run-3/run.json` | 4366 | `c667894e2e339b438eb3470be9b2b17d9e49d6a4f1d0238c8150175878d8565a` |
| `s4_h3_cache_4096/run-3/server_stderr.log` | 39899 | `3d2acea6ad503942599cd658acd3524c917cf443f2dc53da7284a0c1aa39e616` |
| `s4_h3_cache_4096/run-3/typeperf_proc.csv` | 1825 | `c235140735e7e0c2cbc72a9cac54d7868cb84d9553c41e9163db12c762016d60` |
| `s4_h3_cache_4608/run-1/client.json` | 3752 | `35283e9b2f812fb9364bc5f9950a1196cca6c6ad81edc4e4fb3237d54b37ea79` |
| `s4_h3_cache_4608/run-1/dmon.csv` | 12288 | `577dda07ed945a94ba37fff9273e08687eed068742c4a70bf327235ad4f020bf` |
| `s4_h3_cache_4608/run-1/post_run_gpu.json` | 3157 | `c7ccf2a415f5eb28a8d1fbcb5e1bab0f6e52075e0aacdee36353b0d7bd2f2596` |
| `s4_h3_cache_4608/run-1/post_run_system.json` | 206 | `f8da8ce5deb760da863934dc62e702c8eea79890b98ed8e657117bfe20f9328a` |
| `s4_h3_cache_4608/run-1/pre_run_gpu.json` | 3037 | `269699166423964a331065b29ec843ca1c51f31d79446d8afef7e2142519c22e` |
| `s4_h3_cache_4608/run-1/pre_run_system.json` | 207 | `c8bf9dc8b322c50669f278a4faeb3d1c3f0abe5a7a1d06143ce13b7c81685b08` |
| `s4_h3_cache_4608/run-1/run.json` | 4385 | `f768fe4f8cdafce1ad7e156e9b775c1f53f6d65f40e99e6c60a20c3558c1ef59` |
| `s4_h3_cache_4608/run-1/server_stderr.log` | 40211 | `79f414241b75dd2f98e45259ed1f7ddc9630d6e68b54f556fb66c1ea88f415c0` |
| `s4_h3_cache_4608/run-1/typeperf_proc.csv` | 3435 | `84cf0b5d8d635fad1b246e3d7f483c4952adf69b4913af4836c4da340897da60` |
| `s4_h3_cache_4608/run-2/client.json` | 3740 | `90fd59c4f65f50f582a027a05394367ba2a66ee56f963fe6119cb0fe9cef0bfa` |
| `s4_h3_cache_4608/run-2/dmon.csv` | 12288 | `382e920638ec525cb0041f62c5ac53ec914ebe719b55dcfa06e4422c4f4600b4` |
| `s4_h3_cache_4608/run-2/post_run_gpu.json` | 3156 | `a0bf2c926dc47e23e7df3cd04783cb6ab9905032f0ba8b62a2b27e6a312ba9d4` |
| `s4_h3_cache_4608/run-2/post_run_system.json` | 205 | `18e44ca2ef536be8f0e95650a3cbc593de5d394e53918145f1f2b532dbf05c96` |
| `s4_h3_cache_4608/run-2/pre_run_gpu.json` | 3037 | `b8930eb0b3d59213bb92a5790471a87baac9dfbbef18bdb2a43b454c45c58d99` |
| `s4_h3_cache_4608/run-2/pre_run_system.json` | 207 | `485c8408f827cb0db00763f5e26e8a561e31bbf1801567e133c3d47ff0909932` |
| `s4_h3_cache_4608/run-2/run.json` | 4372 | `e6b00a614516dcfbda746dde5be800445bf73a1bd13a479fec5ffb032895d1ca` |
| `s4_h3_cache_4608/run-2/server_stderr.log` | 39878 | `a002ab836517c5851bde20f7ffca0ee4240ce000791a1ec0b6e259d7fadf6cde` |
| `s4_h3_cache_4608/run-2/typeperf_proc.csv` | 3527 | `f9e9ca04e024eef0b7bcb902dfce3ec2d3c458e3cc575dbcbcc127673f0011a4` |
| `s4_h3_cache_4608/run-3/client.json` | 3734 | `a58100a81730f67de6ddc32fce6516efdb531008695eaffeeaea0fabb14613e0` |
| `s4_h3_cache_4608/run-3/dmon.csv` | 8192 | `38024df8d010d630f88f6a3d0a47c5432741586acd7cb8065e40fe19f2bdc4f8` |
| `s4_h3_cache_4608/run-3/post_run_gpu.json` | 3157 | `b297f6d36a7fca8cb9529d9bd45b1d8c9d2bca27985bb9354abb7a91ef2cf4a2` |
| `s4_h3_cache_4608/run-3/post_run_system.json` | 207 | `0b03cb520af0c5ec181dcebfa5909b20cfa4ec5370db16d1603d0b1f3a01054d` |
| `s4_h3_cache_4608/run-3/pre_run_gpu.json` | 3037 | `762a890fd4558f26e1ab567097ae97bae1b7dac2e82931683b33f83ec867fa4d` |
| `s4_h3_cache_4608/run-3/pre_run_system.json` | 205 | `858abcbb5eef8b22f334cb7699612f570ecf3b99f15c51b265e94e739fc44f33` |
| `s4_h3_cache_4608/run-3/run.json` | 4367 | `58a58b240dbc122e40f5bfda809d46f1aca4785fddca6070a4fcab982aa04ef6` |
| `s4_h3_cache_4608/run-3/server_stderr.log` | 40108 | `b860064fb642e5ef33c1a9ad9b6a057034ca74dcdf6446c6216cce91b087b0f1` |
| `s4_h3_cache_4608/run-3/typeperf_proc.csv` | 3113 | `a032fb4738107178d4b0fea4b11f29740376d1d0504c9ead02f558a8aeeb40b9` |
| `s4_h3_cache_512/run-1/client.json` | 3744 | `0793b61ff726e4d1498eca17122a69e9331519b7ff303a89f97d1e14c22dc485` |
| `s4_h3_cache_512/run-1/dmon.csv` | 12288 | `e3dd3c838c4363afeb89ff446d6ac60775914da90def5cbd11675c758d755e66` |
| `s4_h3_cache_512/run-1/post_run_gpu.json` | 3158 | `fb1945a0415540566062acb57d69ce218ca452ad8b8a56b9e08356b1427429da` |
| `s4_h3_cache_512/run-1/post_run_system.json` | 207 | `a29af93996810d38d4a23bc5fbfdc3c0adc9fcc8cf0650b216732081fd7c9318` |
| `s4_h3_cache_512/run-1/pre_run_gpu.json` | 3036 | `fbe66955652daed9729bd7a11b0bbff2d059f7620d7587caec5a09cf77485499` |
| `s4_h3_cache_512/run-1/pre_run_system.json` | 207 | `449fded0415048471a02b0fc4f00335cafe45e41d737176c856402d37251421b` |
| `s4_h3_cache_512/run-1/run.json` | 4375 | `6087c0ce2bf846c95303f0b93e026d7f2345149e18e31cb9090c6fcedefc1498` |
| `s4_h3_cache_512/run-1/server_stderr.log` | 40524 | `7d8a5e27220f1b90219f6817698798256eea9e7b9e04cb5c303cadea245ef703` |
| `s4_h3_cache_512/run-1/typeperf_proc.csv` | 3481 | `72aa302f3bcf14ff65c17a1ea0451bc1bdbb85485c2b0c6bc325a898dfcb612d` |
| `s4_h3_cache_512/run-2/client.json` | 3737 | `585246b808df321e5bd574cccf17da59312a07b7de1179b9b08eca2c22e711d9` |
| `s4_h3_cache_512/run-2/dmon.csv` | 8192 | `3fe9192eaca112e14275771a4fc38ce8acf43a18eb03aa608da34e5ffa45c85d` |
| `s4_h3_cache_512/run-2/post_run_gpu.json` | 3158 | `d96806477811f0ef1ff1fba05c229f5d16afc4d469baf10e94038f5116e2e631` |
| `s4_h3_cache_512/run-2/post_run_system.json` | 207 | `d15f0e5aadb4646a58ddd720a8dd5148da1780b65b6efe51d24901601f039a48` |
| `s4_h3_cache_512/run-2/pre_run_gpu.json` | 3037 | `2cf70c24304cb5e75a5d3e7a7f707b5824d93daf23522b6091cf1dd32d650e3b` |
| `s4_h3_cache_512/run-2/pre_run_system.json` | 207 | `ccc5640a3fc5d2cb2791fbdd5e1ca8cb150165fa069d6e8c2bc0cdecc3d4e0cc` |
| `s4_h3_cache_512/run-2/run.json` | 4368 | `e67200a114af0938b4cd5ae7ef915dec0dcf3b954bdd9b34f6aeacbea73766b4` |
| `s4_h3_cache_512/run-2/server_stderr.log` | 40524 | `5b524b1f49d0fec1694fd505f3da731ff10336237159c202f996a627230cdd2e` |
| `s4_h3_cache_512/run-2/typeperf_proc.csv` | 2929 | `8df8c7fca2a24510ac71300a4f886790991b920553e5a49bd3d2a0ded4c6f1fe` |
| `s4_h3_cache_512/run-3/client.json` | 3744 | `63328d8d855b2efc2a1b1f845e3fde9d3bb789ce5f359a2f746e9193891310da` |
| `s4_h3_cache_512/run-3/dmon.csv` | 8192 | `060fe4c1089423a369a853901c702ea1ac0baec186a59c084d21c8ff6b53eece` |
| `s4_h3_cache_512/run-3/post_run_gpu.json` | 3158 | `9e6457633d33f532abee0767c7b2c57a2d4f2bc811a72645514b24783d533fef` |
| `s4_h3_cache_512/run-3/post_run_system.json` | 207 | `efad06451d194308dce66b1bd77ce204048c789b39fbac481120ff2b925d16ca` |
| `s4_h3_cache_512/run-3/pre_run_gpu.json` | 3037 | `d57fed57b8ac9ecd888d485de9b2127fc8098c3d7527c5e056f37b92d96037e1` |
| `s4_h3_cache_512/run-3/pre_run_system.json` | 207 | `0df84acf7c7ad8aaaa6d6d19c50bbb1d5dd80bdd29298be983cc20a2b86c956b` |
| `s4_h3_cache_512/run-3/run.json` | 4375 | `f59997c5746c98bff8e0cfd069d564215d1bdede6b61cc6462d9000289ac8e07` |
| `s4_h3_cache_512/run-3/server_stderr.log` | 40524 | `5a9444a5e0a7a3d1ae491eb7437f42e3149abfe8b9c83985926662a57c33e8bf` |
| `s4_h3_cache_512/run-3/typeperf_proc.csv` | 2975 | `19688eceb88224a9e89beeb33cfbb79a2e94d2a62f7d0e8ee56e75afc81bd731` |
| `s4_h6_ctx_16384/run-1/client.json` | 4701 | `4f4ee46f22b1d2970bd4d14ac8ea64bfd3790345c949190cb0297d411f7c95ab` |
| `s4_h6_ctx_16384/run-1/dmon.csv` | 8192 | `019193bac4a14b2e2cd55793fa2e123de607aaf6f9e6bed2e395aa182b024b25` |
| `s4_h6_ctx_16384/run-1/post_run_gpu.json` | 3157 | `170cf9b0a6a5b0a6cc9ffcd5bbb4b4e879d30f407b01b789e9eefbbe840a5800` |
| `s4_h6_ctx_16384/run-1/post_run_system.json` | 206 | `7c4d70a576d57479b3ebec2a1e7764d891fe5bbf43d7b8e5841a05a51f9a1b8a` |
| `s4_h6_ctx_16384/run-1/pre_run_gpu.json` | 3037 | `0306c96ed42fc4609721303ac57ecc8682e28daad1c61cfa33167ca6536b6f0f` |
| `s4_h6_ctx_16384/run-1/pre_run_system.json` | 207 | `6dde2c3d697dc41fac50bbcc55c45f7f07050a73c2bab88b00a1a00a33e77f2a` |
| `s4_h6_ctx_16384/run-1/run.json` | 5381 | `58b6afdbdeeb5a5907823a42ab6df811e7a7e5ce2104707b6530ba26388448a6` |
| `s4_h6_ctx_16384/run-1/server_stderr.log` | 44730 | `aa8e5f5c7cd71043be7ee8296690621420dd4a07eaf14597cf429d947a9a174a` |
| `s4_h6_ctx_16384/run-1/typeperf_proc.csv` | 2791 | `50a303dc290b9637240d171b86003cfc5781280142cac1a26ffdb11a6976eca1` |
| `s4_h6_ctx_16384/run-2/client.json` | 4703 | `6a3e627ad808cfa5f54b56c7094135e9681843ccb63bb7a6638e15b47de34645` |
| `s4_h6_ctx_16384/run-2/dmon.csv` | 8192 | `b8e3205a2b1a6fe2deb2661b178fdaa91ecda7e971cc20f9a9d77be868847aa6` |
| `s4_h6_ctx_16384/run-2/post_run_gpu.json` | 3158 | `436f6c21e73e5be5fbd8fd8d57afb5084edd2bd1e81da59f015398ffda238fa6` |
| `s4_h6_ctx_16384/run-2/post_run_system.json` | 207 | `91db6bb8f5470fdbe019b953a7294327bf45edfe5b8a4a0d5440e0bdfb4ebe29` |
| `s4_h6_ctx_16384/run-2/pre_run_gpu.json` | 3037 | `2b291de5c272f215d29ae7e848661756cebb8fb1ce4ed049aaa1311d5ff5d680` |
| `s4_h6_ctx_16384/run-2/pre_run_system.json` | 205 | `ee16268deaa6f3307978b1cd19d8f2b2ad14ad443d4c2f4786158ecb56c29ddf` |
| `s4_h6_ctx_16384/run-2/run.json` | 5384 | `baa5c0932438109169ac2d99d710a36a6302e538c5157aa18bec2cfefcea922c` |
| `s4_h6_ctx_16384/run-2/server_stderr.log` | 44730 | `ecdce90f513c9f0d09e932d1a8451c3e892c7ac39e214a6c84d6b428ffcc4903` |
| `s4_h6_ctx_16384/run-2/typeperf_proc.csv` | 2791 | `a1d0812f049f182f1a834341e76c3855250161e4fe32b8ad608622b1bf28c51f` |
| `s4_h6_ctx_16384/run-3/client.json` | 4705 | `93dd9133d2f8caed905985ad1d23f260bc069fde0a1efe2364d32d85b552fed2` |
| `s4_h6_ctx_16384/run-3/dmon.csv` | 8192 | `f7a0036db2100121ed5a3d502ccd897cd6094c6bc8972dc78f0a93c25eb06820` |
| `s4_h6_ctx_16384/run-3/post_run_gpu.json` | 3158 | `66c1d4864b55aff5129c5b5c29c523b1a8d00a697f7bd11312d26e84b1c1e8ad` |
| `s4_h6_ctx_16384/run-3/post_run_system.json` | 206 | `3f96968ffa3fe341fcd3f6567f9e75eb68f5d189ef37d9e677f1d2da22e2996d` |
| `s4_h6_ctx_16384/run-3/pre_run_gpu.json` | 3037 | `1760327c047171e46fc9089c9af352e8af81cc6e2cc41ecafab922f30e28e8db` |
| `s4_h6_ctx_16384/run-3/pre_run_system.json` | 207 | `dc6024885669e1584cc4b43202fc7a05078e227aada6f380f7b16187e1462e41` |
| `s4_h6_ctx_16384/run-3/run.json` | 5386 | `8c585bdb2e82faae2f77cfca307d70ea45eaab3bab0486589ee3c6809ca79ac1` |
| `s4_h6_ctx_16384/run-3/server_stderr.log` | 44730 | `ff48ebef0a0c332500cad547511d0da8a3d0b938e8a354e3dd133617e61d3566` |
| `s4_h6_ctx_16384/run-3/typeperf_proc.csv` | 2791 | `25e1474e6f6ed9c51c4f515f6ba2b630d6ce77da20900ce81c902fdbec8e7b9e` |
| `s4_h6_ctx_32768/run-1/client.json` | 4709 | `17761d31b4e05a21c5ac803e555b7e24cf05e09baf3195866ce6e23d440d0fc5` |
| `s4_h6_ctx_32768/run-1/dmon.csv` | 12288 | `7bb4f0aaca8ac5ce7c722c8a530065593d4e8686c32ec81cd6a4d47cc3142a58` |
| `s4_h6_ctx_32768/run-1/post_run_gpu.json` | 3157 | `2e2873d82818db80c549473b693fe0eb6e7ca5813fbad3b56a6bb3f94873cae2` |
| `s4_h6_ctx_32768/run-1/post_run_system.json` | 207 | `2f602f3615d99aac01d861df53f0e60aa4547b24f3f1bba9a5a7c32e8e07da2e` |
| `s4_h6_ctx_32768/run-1/pre_run_gpu.json` | 3037 | `2bc99c6fdce0da62737e85a940fadc6c18fd95d8c48937a8279c1704a1f4a449` |
| `s4_h6_ctx_32768/run-1/pre_run_system.json` | 205 | `b28356b843639e9576b76c4e06a80bb8a4c95c94e43a856fea47dbfc03b0b553` |
| `s4_h6_ctx_32768/run-1/run.json` | 5389 | `d9bd672553b9ff36cc9f8d0ecd19c6eeb9a00d0aeb1c7a37fba43c9f0d7c02e7` |
| `s4_h6_ctx_32768/run-1/server_stderr.log` | 44830 | `f53c8416267875fd519e141c494efbe89b9f766ea0a5c49254188824dfecbde9` |
| `s4_h6_ctx_32768/run-1/typeperf_proc.csv` | 3941 | `2cb6b2270008c0fcbdddd3ededcc8105f1c7e9d1c190cead74a0add049e41650` |
| `s4_h6_ctx_32768/run-2/client.json` | 4697 | `8c7c29e9233d022cfda9b2706fa22c7fb4d35a346554264b34bc6b3262e15192` |
| `s4_h6_ctx_32768/run-2/dmon.csv` | 8192 | `0e9f6681aaae98d47eb298f100378fc1c2e0cd83ea339b71100e606eb695b2b3` |
| `s4_h6_ctx_32768/run-2/post_run_gpu.json` | 3158 | `58b123beffa202d54f2cd650958d62938a17ff155bed62054cf8f03685042774` |
| `s4_h6_ctx_32768/run-2/post_run_system.json` | 207 | `46bfd6c15a2b49892b68f242d084cf0932345e6dd3319f38bca5e309ad2bc3c3` |
| `s4_h6_ctx_32768/run-2/pre_run_gpu.json` | 3037 | `0a7732ec044e406eaaf6dba84895982d3d98f0e4d76d6cac2eb423b6abceaada` |
| `s4_h6_ctx_32768/run-2/pre_run_system.json` | 207 | `86270f261344365119a94348bccd80c179f075c32df46c11be2f161ecba60130` |
| `s4_h6_ctx_32768/run-2/run.json` | 5378 | `eb1e3f3172af6f38509ac24f386e4399e39dae64bdfa073bff0b178f51e0ee4b` |
| `s4_h6_ctx_32768/run-2/server_stderr.log` | 44729 | `970d1f245f9880cd72df17e21facb0bb1b1450bd17aa836d98c5c7a3f6e52af5` |
| `s4_h6_ctx_32768/run-2/typeperf_proc.csv` | 2837 | `04f4da8f1e8479b9b7690e5447359c4cdefe5de52814105620f0eacb398d6481` |
| `s4_h6_ctx_32768/run-3/client.json` | 4707 | `8f40da44cbfa1fa3ed8956095dca7e7bbd8e569f5bf5d964ad1b4fb4372dca28` |
| `s4_h6_ctx_32768/run-3/dmon.csv` | 8192 | `16175c4e0f94bcf3b20817dea2dcb134fe1f6f5d70b208eab66bbcdcfac5d9ff` |
| `s4_h6_ctx_32768/run-3/post_run_gpu.json` | 3158 | `2cfc717acf2b2e8ee9a1b3aa83c491bc346bda7182dbe393ec1f22caf2a5d9a4` |
| `s4_h6_ctx_32768/run-3/post_run_system.json` | 207 | `848a6c04b9d4f02b1e50d08bd5fa31866d022d3fe44c6df7df72bcf89456d39b` |
| `s4_h6_ctx_32768/run-3/pre_run_gpu.json` | 3037 | `559435bc8996c3305fb776d12a2b83b5331c74d85e738a516334878e3a7ce543` |
| `s4_h6_ctx_32768/run-3/pre_run_system.json` | 207 | `520062a4e84c24f4612e3a4eab289d035e93edf0dba7d691f642f257ec327c8e` |
| `s4_h6_ctx_32768/run-3/run.json` | 5388 | `7fd82f692c93559c570a5c1fa175272e208d583da784d7f1c8290da5f6a8384c` |
| `s4_h6_ctx_32768/run-3/server_stderr.log` | 44730 | `c6ad31cd037978f29ed9fce2d3baae4adee680a8d6eb930489ac1970ecb68a57` |
| `s4_h6_ctx_32768/run-3/typeperf_proc.csv` | 2883 | `1d90d5fa0891b32e2dc01af0cbaa7e7012e9e558661ffa9370e95e9bb6fbc1b3` |
| `s4_h6_ctx_4096/run-1/client.json` | 4713 | `62f052c8fe39f6ccb471ea0323ac3bda0a0b1e9ab9755d7dc0d477902875d7b6` |
| `s4_h6_ctx_4096/run-1/dmon.csv` | 16384 | `e1a12050b43676f186b1764e17d67f229585885f2fdf5c4e6f6a4c041bca69c0` |
| `s4_h6_ctx_4096/run-1/post_run_gpu.json` | 3158 | `722e4aa5f501413d2856fb78838d666e3eb26164e27f554f735eab3b1f19df52` |
| `s4_h6_ctx_4096/run-1/post_run_system.json` | 204 | `8a223a7f4e3984b7750a1fcaf423dc1fba87f45ee2b90e7bb0af71a58348ca7d` |
| `s4_h6_ctx_4096/run-1/pre_run_gpu.json` | 3037 | `1cc6fc89c008f13a432ee3e8d7715695e93e89b4fd4b8dc5f60b3f4356a22ab6` |
| `s4_h6_ctx_4096/run-1/pre_run_system.json` | 207 | `530aa0f9c150f61f2aaf2cc0a6b806d1ee4a5976f10353597b64c6b832e35f78` |
| `s4_h6_ctx_4096/run-1/run.json` | 5392 | `082febfabbc0b5887f0cdb168816da932d0ae59ba3ec0ec98493dfff16ee2d8b` |
| `s4_h6_ctx_4096/run-1/server_stderr.log` | 44820 | `d1829e3c1362ad321dcc1f3831340482049a3d4483f2badb8043ad7c37a5846d` |
| `s4_h6_ctx_4096/run-1/typeperf_proc.csv` | 4907 | `ae05ad3ac68521f05e42cf793c4787b1d638bdbb81db07e2a597cbb5337f2f1e` |
| `s4_h6_ctx_4096/run-2/client.json` | 4702 | `7bea928c0f46a5027f7dde9d50c7425115ef6e989d0510915d053d5a49fc6bcd` |
| `s4_h6_ctx_4096/run-2/dmon.csv` | 8192 | `0eb6f16de3402d6f95d41cd19fc386b4b85d436922b54ded9517e4d19cc0ff2a` |
| `s4_h6_ctx_4096/run-2/post_run_gpu.json` | 3158 | `1347126d324fc41f0cd1e1a288118faf5cd08bc7c05bb81a074df10745cd3e9b` |
| `s4_h6_ctx_4096/run-2/post_run_system.json` | 206 | `d9f58d997868bbd26008285e3ddbed0b9198601092028a76e0b33c98b51d1211` |
| `s4_h6_ctx_4096/run-2/pre_run_gpu.json` | 3037 | `11b615a6ffeeb624f652068ae3efb777867f9dd4d7a8c484c9a38f8816059586` |
| `s4_h6_ctx_4096/run-2/pre_run_system.json` | 207 | `4f2ffca8f47778ae42ec3930b42f322584c4a24e9117c4ff9825fa5f4a1187ad` |
| `s4_h6_ctx_4096/run-2/run.json` | 5381 | `9ddf06efedeaffe3a3ed42d833382860b9ca6f407b3b654ab70baa7b2a62f2f9` |
| `s4_h6_ctx_4096/run-2/server_stderr.log` | 44715 | `dd1c68437a2e6b7db364c660606ad0ab28193beb125f0887f0f01897bded244a` |
| `s4_h6_ctx_4096/run-2/typeperf_proc.csv` | 2745 | `0e4b7acdbdd1adcd3b5546ce620b342d03438c725c046b66125948962f2f80e9` |
| `s4_h6_ctx_4096/run-3/client.json` | 4714 | `dfcd8c74d6883a148c8d1e8cd6021edb7fc25f048a9da9459e9d11abdeaeee5f` |
| `s4_h6_ctx_4096/run-3/dmon.csv` | 8192 | `222f88db10699b76bb71cc4026daa6cdb11fff25444686e4380c86078988fc02` |
| `s4_h6_ctx_4096/run-3/post_run_gpu.json` | 3157 | `ff5c26637f15fff15ae8594a8518fe2f33d7381d22f80c52b1864df9cb4d280c` |
| `s4_h6_ctx_4096/run-3/post_run_system.json` | 207 | `1bc729b542f68801828d14ab571da80735cf52bd0523674f00feef738c5daed0` |
| `s4_h6_ctx_4096/run-3/pre_run_gpu.json` | 3037 | `cf8746804190090545e41ced7fa7c1c695c8ac87a36931ba92c332e881ec2300` |
| `s4_h6_ctx_4096/run-3/pre_run_system.json` | 207 | `c7ac921bf5d0bef2affc478c6233c519530e62c9deeb68b1502aeda815e391e0` |
| `s4_h6_ctx_4096/run-3/run.json` | 5392 | `fb04e27b91bd89218339291dab0edce899693aa6dae574ff7a5a41cb09117dbe` |
| `s4_h6_ctx_4096/run-3/server_stderr.log` | 44715 | `8ceff49405674553ae1bfa3478afba47a2ba1fcd75aab3a559f88febf52c3655` |
| `s4_h6_ctx_4096/run-3/typeperf_proc.csv` | 2791 | `893142e450cae76a49bb31089f4dc049e04789b2d028a795e29eeb41d5bee3f3` |
| `s4_h6_ctx_65536/run-1/client.json` | 4710 | `a2d4dbc948df18d96a0d81070bbecafc11bf1b7295d1100612f01fdb36af26af` |
| `s4_h6_ctx_65536/run-1/dmon.csv` | 8192 | `7451af7ef7872aef9030adc01b855982c7eb433f658aa78b1d2c7e8d99e35a24` |
| `s4_h6_ctx_65536/run-1/post_run_gpu.json` | 3157 | `9bc967a59eea579aa1b430028b68fa2976c934af4f383c6b971dc600dac2ac37` |
| `s4_h6_ctx_65536/run-1/post_run_system.json` | 207 | `2c5b19326cdf7064c3b16ecf341a6223f17b3e3c4336ce3f22d5a785efc7f065` |
| `s4_h6_ctx_65536/run-1/pre_run_gpu.json` | 3037 | `dbee6da057d90faa3dfbaf6fdd4d0b167a6dd804279ff2a2dc66b24befd3983c` |
| `s4_h6_ctx_65536/run-1/pre_run_system.json` | 207 | `cf22494eed655a04cccfb573b9376f4046f214fe4f06f2a3b22404bd46b5990f` |
| `s4_h6_ctx_65536/run-1/run.json` | 5391 | `efdf2c93feaf4a24808a024d1237f156dc237d6987e1be0afd0ff09e493ad65b` |
| `s4_h6_ctx_65536/run-1/server_stderr.log` | 44730 | `2cf6338f18239c0e4a321cd01aeaba4c63a5a90e297128a64be1eaeff441f81b` |
| `s4_h6_ctx_65536/run-1/typeperf_proc.csv` | 2975 | `c2e0dc61857c4421ff984e424d78980cd413a1cd4e5a05fb08246adcd1d0c56d` |
| `s4_h6_ctx_65536/run-2/client.json` | 4709 | `3d4744a1c4b7b1f632956cc8707b5426346c6e4a6ba9c6d4424469184ece29b4` |
| `s4_h6_ctx_65536/run-2/dmon.csv` | 8192 | `1ce9f2a877b1bf337db4592655d9d5c8b585daa734486cb24d1cbb41565f0236` |
| `s4_h6_ctx_65536/run-2/post_run_gpu.json` | 3157 | `b29e9f0fcb0df532960391809448984bd5d53d75a328d846edeb284ea110290f` |
| `s4_h6_ctx_65536/run-2/post_run_system.json` | 207 | `f31ea4279008b042d4a7142fece080196f95c44d519033aaafa402f14bb3978b` |
| `s4_h6_ctx_65536/run-2/pre_run_gpu.json` | 3036 | `99ab8f40be931da20192c11ca3291e6c35c8d7b92b9f0dbafacbe0789efc2f1e` |
| `s4_h6_ctx_65536/run-2/pre_run_system.json` | 207 | `c123ac64193d2c2b08d556cfb7d4cd6d5cfee083dcf2376d52b1f27bb99e5d08` |
| `s4_h6_ctx_65536/run-2/run.json` | 5390 | `16d9254e9254ccb2ce05e9c765d78ad47e868b7b459627ed83b0201a905ba7ec` |
| `s4_h6_ctx_65536/run-2/server_stderr.log` | 44730 | `0edee6c087c4a7645cfae3c16d0b557dddaa5f58edda37454610d5b9c8af551c` |
| `s4_h6_ctx_65536/run-2/typeperf_proc.csv` | 2791 | `3b0becff7e8b5787f25f3042c18af6a6b7b8ff9700cdd26c42e13c7298a7fa03` |
| `s4_h6_ctx_65536/run-3/client.json` | 4715 | `f9a97e3de27e1d763ed0ef768b5a29871d0d7c9f2f428494a987b7c48f09b214` |
| `s4_h6_ctx_65536/run-3/dmon.csv` | 8192 | `35d1f3b6c2e75791fcb22a2df9cfca8403fd79ed6e02daffe68fd8d9f06dd14b` |
| `s4_h6_ctx_65536/run-3/post_run_gpu.json` | 3157 | `fe3ea849eb0b881d730407080d1b995bc3bd13e1943d486ebc6ff72311568a88` |
| `s4_h6_ctx_65536/run-3/post_run_system.json` | 206 | `dec9c8127df5cbee9dcd75171c5827877c13c778e2d460a90791bf6bb13158a2` |
| `s4_h6_ctx_65536/run-3/pre_run_gpu.json` | 3037 | `02c6b80a3a8551274a716391def565f9a7269fbd14b6ec6c8551a7821365d244` |
| `s4_h6_ctx_65536/run-3/pre_run_system.json` | 207 | `e7a37cea15a52289b5151b10360fa2c2e31c844d9470a9594cdf9e465e288c13` |
| `s4_h6_ctx_65536/run-3/run.json` | 5396 | `dc317f1f4ae8774011476ad149df00798f6e1eac338d5da0730d9488cf87f0ec` |
| `s4_h6_ctx_65536/run-3/server_stderr.log` | 44727 | `8849360117174546a6a3a3f20e8ec85f57e32935016ecf76601311726796674c` |
| `s4_h6_ctx_65536/run-3/typeperf_proc.csv` | 3113 | `2e1ead577e5d2c11cb907e779fc0aa5126dddcd7bfcffda59e765ad0c7f6f2cb` |
| `s4_h6_ctx_8192/run-1/client.json` | 4710 | `e4a8a1ae053e526bb6e9125306817629e81f81b35838888fd87091a7bcb5779a` |
| `s4_h6_ctx_8192/run-1/dmon.csv` | 8192 | `4a2e3eccc52e5ee8094b79dd11ab46527bcbe4bef93b4dbc23894754956c7e50` |
| `s4_h6_ctx_8192/run-1/post_run_gpu.json` | 3157 | `86b8051d1d342e4418b3f7b9abb6c7c1db4afc0afd78ea2fc3079a409f675b55` |
| `s4_h6_ctx_8192/run-1/post_run_system.json` | 205 | `ecfec2823540de35253b1b929b771a2d2773e1a47fe2560f520d6f154798b696` |
| `s4_h6_ctx_8192/run-1/pre_run_gpu.json` | 3037 | `0d822b281f64d64b0f0ade39873ae257d230e7e9ad4ac901e660fca4de2c72ca` |
| `s4_h6_ctx_8192/run-1/pre_run_system.json` | 207 | `52e4dea493f3df5ed294f9201b978aa20cc8d86e202ee04ed70bec22668cd736` |
| `s4_h6_ctx_8192/run-1/run.json` | 5388 | `1121af97d07d154683ac16cb0e0412328a888d9d192ee78c2d18d36cb7ee4539` |
| `s4_h6_ctx_8192/run-1/server_stderr.log` | 44818 | `ec989087dad3a0af5c899ce83c1d122076db8d06deb6e9e7e867eeed3e6a62d7` |
| `s4_h6_ctx_8192/run-1/typeperf_proc.csv` | 2883 | `9c06fa7b3250f248091581b472b1b6e58334cb9035cfa66c109f28617cb0d1ed` |
| `s4_h6_ctx_8192/run-2/client.json` | 4705 | `baa1470e617296c9f66dc25302bacefacc746f2012c44d54dfb32792517e714d` |
| `s4_h6_ctx_8192/run-2/dmon.csv` | 8192 | `b5a654e8690d59c0b0d7283937165d4fdc19c03f55fbd24361963338c194ae7d` |
| `s4_h6_ctx_8192/run-2/post_run_gpu.json` | 3157 | `26d3c335f710d4960b0220c6d1179a571f6964a3b2bb856e3505cbfb4cae3ed1` |
| `s4_h6_ctx_8192/run-2/post_run_system.json` | 207 | `d1c1c5e6a77f172e0a7671d998f175aee64039a36a9e7a6019f91544b826858b` |
| `s4_h6_ctx_8192/run-2/pre_run_gpu.json` | 3037 | `15ce10a59547a349e9a2c2ff758bafcc5a246ef28952beb7aeb31a51f686f6c6` |
| `s4_h6_ctx_8192/run-2/pre_run_system.json` | 207 | `4db76c0963671bdd57990e9f9c31c16d0e46261ae340de95d24f1f113d2b047c` |
| `s4_h6_ctx_8192/run-2/run.json` | 5383 | `58fbb98006b5c5a0c51c3fb1b1112333990f43c25efdb1b84f2537cbe0cc390f` |
| `s4_h6_ctx_8192/run-2/server_stderr.log` | 44715 | `9b7ca15b557803dd607d8c2e576da9cb19bfb014dcde28037ccafb36e1557213` |
| `s4_h6_ctx_8192/run-2/typeperf_proc.csv` | 2791 | `3acda2fbe16e587f2e6f250b9e70f6c86b19eb9a53698ddc7ee9052dec585d91` |
| `s4_h6_ctx_8192/run-3/client.json` | 4698 | `0bdd1429b75013c0ee0c9d15bcfcd41349a2105176ace657bd3fb58780643973` |
| `s4_h6_ctx_8192/run-3/dmon.csv` | 8192 | `8878650ee5cdd566a7748ad16e1bd2a2dc709de85fee3a0d5dd661b6cc662b98` |
| `s4_h6_ctx_8192/run-3/post_run_gpu.json` | 3158 | `aa0067434dbbdd07ed4cdab6c82074076da0ac6384ef7caf4b7fd7f5711cde7b` |
| `s4_h6_ctx_8192/run-3/post_run_system.json` | 207 | `5654ee24a5574069b15c8683e2b20bce480d37129f91203fb49b22337158c6ee` |
| `s4_h6_ctx_8192/run-3/pre_run_gpu.json` | 3037 | `b0aab40d3805afaae2ce9cffb3e5bd27c35cf3fcedd4c06c4241a21abc0a59ca` |
| `s4_h6_ctx_8192/run-3/pre_run_system.json` | 205 | `423b0e407402a83b9aa6632d990a7ed9ef23980535938df35c36f009020a8e71` |
| `s4_h6_ctx_8192/run-3/run.json` | 5377 | `a1d685e2cf3233e710ff27f041c0198bb96b5eed82e43f72789cc456c1da5a86` |
| `s4_h6_ctx_8192/run-3/server_stderr.log` | 44715 | `3ed436d897c2129866ff3290a826d39de6cfa90c05554a8f73df4ce1852c7d54` |
| `s4_h6_ctx_8192/run-3/typeperf_proc.csv` | 2745 | `bc79cacf6223cb73be4c1a8c1cc02bea610947f42b3b4e9d143967280fa042d6` |
| `s4_h7_trace/run-1/client.json` | 3744 | `17f149aceda6cbc323fac236ae9a083e73291f4e872f2080431840d507c77195` |
| `s4_h7_trace/run-1/dmon.csv` | 8192 | `a56646730c7242e59156d92a72482928ebccc115586e22f5be91421248940b75` |
| `s4_h7_trace/run-1/h7_hitrate_skip0.csv` | 600 | `3572c6d3dcf016e1f313f24adf2da52e9cd2472c68b8423973ddd73e11c4e7aa` |
| `s4_h7_trace/run-1/h7_hitrate_vs_cache.csv` | 606 | `0e153398d4d8b7204b9e04c8733a3aecaf11030f0bfd2ea25495e2cccdcf03e5` |
| `s4_h7_trace/run-1/post_run_gpu.json` | 3495 | `bb2411fd9377d9d1b4831e22b41220b93f257c5c439c2eae9598d441c60609cd` |
| `s4_h7_trace/run-1/post_run_system.json` | 206 | `48ff8f4e79c6dc3bf676267136a1912b636d2b6bb5031f59305e5776476449dd` |
| `s4_h7_trace/run-1/pre_run_gpu.json` | 3376 | `b8d4b2c0d3899dfaf52e30b2474a62ad71b960d89417421221e8eb98a637a01d` |
| `s4_h7_trace/run-1/pre_run_system.json` | 206 | `efda91a09d71bf2638f073c196e61bc308a6c25f9b9109163d1cc8b63e2dd616` |
| `s4_h7_trace/run-1/route.trace` | 2278096 | `eb1462bad0958d5d71ba0f376417e523eb8b00c7637b434bc23ce7de391d08c3` |
| `s4_h7_trace/run-1/run.json` | 4471 | `a86121f17367e79d55c7f93950fe2fa0126af88a04ee82ac4bd5295754c1bc18` |
| `s4_h7_trace/run-1/server_stderr.log` | 40001 | `574838bc144fd7312260cbd65f79ad335995ba9faa4f31151f48bf68d5a74447` |
| `s4_h7_trace/run-1/typeperf_proc.csv` | 2837 | `a63df5f72eef72d4752971470bbae2544962227510d5158ffd30382dc21d60c1` |
| `s4_h8_ncmoe_26/run-1/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_26/run-1/bench_stdout.jsonl` | 2373 | `8ead47862e836f66bdf84ccc27c0c75f6696dccd1d2914dbd3b3e0f71bb325a2` |
| `s4_h8_ncmoe_26/run-1/dmon.csv` | 8192 | `5e0ab18de0b2c4a3d15e9cbedeabb648e25e4ac90f9d28b906bf7adf5b57f6e2` |
| `s4_h8_ncmoe_26/run-1/post_run_gpu.json` | 3038 | `8d6a3511cb27ac5e5b107e3044c377fa1f9647b6e7d4656a37a3b573dbe7b667` |
| `s4_h8_ncmoe_26/run-1/post_run_system.json` | 206 | `80585ac834dacedbcfb17d86ef42ac5c2e4f38d3102376da6826cf071452799a` |
| `s4_h8_ncmoe_26/run-1/pre_run_gpu.json` | 3037 | `78661e71aab2803e1cb1ff408584d22016790c017ee7ad8c48ae1e857155e34a` |
| `s4_h8_ncmoe_26/run-1/pre_run_system.json` | 207 | `8bf60960daa86f10df901c9416fb232e7a7e0358b2530da6cc8b7d08bbf97c19` |
| `s4_h8_ncmoe_26/run-1/run.json` | 601 | `55d607892ccfa0f9e5f7b2562f909ad5e9b4bcb104de431469371261a392d835` |
| `s4_h8_ncmoe_26/run-1/typeperf_proc.csv` | 2588 | `786d61ac9854af750bb6f0e404edbc79cd83a4c2e203cbb1399307d63bd56842` |
| `s4_h8_ncmoe_26/run-2/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_26/run-2/bench_stdout.jsonl` | 2371 | `572b0e9bf554e6a59b59fcbcc3de26af627fb4b2015e50bf21d72f037e900c7d` |
| `s4_h8_ncmoe_26/run-2/dmon.csv` | 8192 | `2f568f0bf4af289a35604665f32b9b57522fcda363356a02f44f28569ef34286` |
| `s4_h8_ncmoe_26/run-2/post_run_gpu.json` | 3039 | `3e3435484360456bf320fab7cf4c1028131aecf60f9d662d09c1c9a4a1c63db3` |
| `s4_h8_ncmoe_26/run-2/post_run_system.json` | 206 | `cb963d0bc6c2d22682d6060bdf602b1d4a7666158d08fe5c2d84039e4fc04a48` |
| `s4_h8_ncmoe_26/run-2/pre_run_gpu.json` | 3037 | `6f34034608c0e5d8cffb8eb58439b6cbd986202d3897b310a7868a56f587078a` |
| `s4_h8_ncmoe_26/run-2/pre_run_system.json` | 207 | `d8a2f8eeabb9c576a03bef6c8cbb21c3405d546f1a03e9f093d4ffc1b4fe4ad6` |
| `s4_h8_ncmoe_26/run-2/run.json` | 601 | `2ef1cdc473d50f019972ae2526927a23f3cd3da99a36c9621d8f1dfbd2dbd2cd` |
| `s4_h8_ncmoe_26/run-2/typeperf_proc.csv` | 2588 | `fee17eaf6fc6e514678473e787b2337cba905c8b4baeab4159709142262d1d1e` |
| `s4_h8_ncmoe_26/run-3/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_26/run-3/bench_stdout.jsonl` | 2369 | `9399c99bac0f868951184662851e2c8d9ccd96ec636cd73f18890ff346fa1229` |
| `s4_h8_ncmoe_26/run-3/dmon.csv` | 8192 | `1ac42123d2f2b8c6610f0493f21912b274e102f9692086c43d061374933e3021` |
| `s4_h8_ncmoe_26/run-3/post_run_gpu.json` | 3039 | `00d03d92e4e1c373d0f16185a71769debfd7554a060ed8bc74085f36c5e1e096` |
| `s4_h8_ncmoe_26/run-3/post_run_system.json` | 208 | `36d9638e89cff9e500a726b1747f935f451fb8a99bb177f3f2bbbb4430227ba3` |
| `s4_h8_ncmoe_26/run-3/pre_run_gpu.json` | 3037 | `c476ac4c51af0ee4ba9b1f8ec5ba43ba3e71a1c4d23027ce4d9db537552e250d` |
| `s4_h8_ncmoe_26/run-3/pre_run_system.json` | 207 | `37ba78c6e052ab4844175da51a80897b9295fcddf7bef8987a3924224571b5e1` |
| `s4_h8_ncmoe_26/run-3/run.json` | 602 | `a4f9fca23a764960bec9b3b40fe6fb2ea3a7ec5e100dbb3913184b8ee0c9f6a0` |
| `s4_h8_ncmoe_26/run-3/typeperf_proc.csv` | 2833 | `330087b38f586b37a5cf101fbd6a15ab2ebdf8899a2503c3f0c8a64213ea3474` |
| `s4_h8_ncmoe_28/run-1/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_28/run-1/bench_stdout.jsonl` | 2372 | `628ac82f6974b814952209614bcb196aa79e47bb7cba9944c4d4c6bebb0c429d` |
| `s4_h8_ncmoe_28/run-1/dmon.csv` | 8192 | `049af2e29974daa471e99036a0085e12fe651b8fe9ef1584e58217259979b10d` |
| `s4_h8_ncmoe_28/run-1/post_run_gpu.json` | 3039 | `73df40f1ad4270a375e1196b610dbbf190f72b317d82c2511499cdbc9b4cd2cc` |
| `s4_h8_ncmoe_28/run-1/post_run_system.json` | 208 | `058a5fff44a73b18123a0ee4f87632ba66e069987903ea010a5ddc88c096e4ad` |
| `s4_h8_ncmoe_28/run-1/pre_run_gpu.json` | 3036 | `f0a665c00cae7d9ea7c176ce74f84c1eadb41d93503cee05afc6923acab2507c` |
| `s4_h8_ncmoe_28/run-1/pre_run_system.json` | 207 | `94129a1c9bf31487444e681e910ed10cafd2f08a152f65c8a7e0656594c4cfe8` |
| `s4_h8_ncmoe_28/run-1/run.json` | 601 | `1b03924301aa672073114ab9dcca7d6c31a324395931cc558ceb61bf6cfacf0a` |
| `s4_h8_ncmoe_28/run-1/typeperf_proc.csv` | 2849 | `d6ea89055c3deae5c96eee528486f4c84ac43b6a4c291c1e514888ab1eb46ff3` |
| `s4_h8_ncmoe_28/run-2/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_28/run-2/bench_stdout.jsonl` | 2373 | `a62dfbf95e641653503773c0259ed524fcd5c317332fb15ab5be3f2298512864` |
| `s4_h8_ncmoe_28/run-2/dmon.csv` | 8192 | `41cccb923b1318e32b875f57f86603d04ef5eed2d10c658dba44e293ecfd5145` |
| `s4_h8_ncmoe_28/run-2/post_run_gpu.json` | 3038 | `11a910df4fd564c96523f57e7cbc9ad8b8aa08e817e9630558659c339200e1b8` |
| `s4_h8_ncmoe_28/run-2/post_run_system.json` | 206 | `bbad675078e09178301149937e4297eaf8a0a4b0b7e1d49b6c86efbf21fe2078` |
| `s4_h8_ncmoe_28/run-2/pre_run_gpu.json` | 3037 | `70377ef972617ea443f205ac8018ab1a9380cc1308c7cf060553fceab08c0775` |
| `s4_h8_ncmoe_28/run-2/pre_run_system.json` | 205 | `9bba810ac012761cd5f0d311489151acd9cec60a0c04a03b09d0e4e4fbe49bab` |
| `s4_h8_ncmoe_28/run-2/run.json` | 602 | `ad69ddc7040859f3b959967769da6eb303272b364d53f609c93c8baef80c9f55` |
| `s4_h8_ncmoe_28/run-2/typeperf_proc.csv` | 2632 | `33530c0ef50990a0773c6e32cdd060c523cc7c7c31a507139bb2906573d9af50` |
| `s4_h8_ncmoe_28/run-3/bench_stderr.log` | 630 | `a10802ad253c2ee19de6c31f3f27aa1136964773b6c064712d1c2c3c52c37ed9` |
| `s4_h8_ncmoe_28/run-3/bench_stdout.jsonl` | 2373 | `8d667838b1e910e9bcd0a1be41679d2db70ad97378b8996ee8a5c9e38418f2b5` |
| `s4_h8_ncmoe_28/run-3/dmon.csv` | 8192 | `f6e9e59eb15043aa84108ab76e38122d2bc3e695b9acbdd86425bcb3823fd5f5` |
| `s4_h8_ncmoe_28/run-3/post_run_gpu.json` | 3038 | `da081d6515c73a27643527300803688b959e290987e72a2634d2e83cd985f015` |
| `s4_h8_ncmoe_28/run-3/post_run_system.json` | 208 | `945dc3265c16c649168aae6f8a67c585f2e59e9e270d10aa9c1ffa2bd1e1c36a` |
| `s4_h8_ncmoe_28/run-3/pre_run_gpu.json` | 3037 | `80e6f047d2b8843691094fa3292cc8ca778cbdb9485522e29ef0a1c076a02fc7` |
| `s4_h8_ncmoe_28/run-3/pre_run_system.json` | 207 | `4e8b98d920921204202fde123d8288c08133c6df96fb3412f337527a933d9012` |
| `s4_h8_ncmoe_28/run-3/run.json` | 602 | `9a74517d480e667caac2921fc3727eab45cb235ca291924c7c84958c73f931cd` |
| `s4_h8_ncmoe_28/run-3/typeperf_proc.csv` | 2720 | `0dcd63af89cfe6eea01ac6ea425948143f15de9d053f7c84cc619c5b078673dd` |
| `s4_h9_share_000/run-1/client.json` | 3740 | `1f6996c2bbbe5762cb45a806f280a6778b8f5ebb43ef2cf4b7e3ae9071cd18d1` |
| `s4_h9_share_000/run-1/dmon.csv` | 4096 | `8e341c8fa9cf215c147961c8d8ecc49cc554f25b33b8bac343ec17973196d366` |
| `s4_h9_share_000/run-1/post_run_gpu.json` | 3156 | `1956f0a3a7a99b8c81e9b23dde22f5f9ead968036c5a896f1e6aa86a949ca549` |
| `s4_h9_share_000/run-1/post_run_system.json` | 207 | `a2e36db8170d30288c6148ec328cf55c1e1e3438d02f094f3aa15ff57ff0c99f` |
| `s4_h9_share_000/run-1/pre_run_gpu.json` | 3037 | `41406e1b63e160ad79e0a8ae464967fd8f71d2142547a0b4453201986f42a054` |
| `s4_h9_share_000/run-1/pre_run_system.json` | 207 | `433159a85224939e2fb30df082078269bd390f1a0f7ccbf29cff6b0bc2e47500` |
| `s4_h9_share_000/run-1/run.json` | 4371 | `0d92e91fc7760cb4b36c9f02785b7f19bb663eb747bc1bd54d8de3122658d6a3` |
| `s4_h9_share_000/run-1/server_stderr.log` | 39763 | `288b4809dfacc91f8c22d37bc3c6aab11191ec25ca3315ed0a30e98fb74f9f83` |
| `s4_h9_share_000/run-1/typeperf_proc.csv` | 2055 | `0d1584b1dbd2a67aa4a0002c52d541b24b54cefe8864121c2aafde1e034d743e` |
| `s4_h9_share_000/run-2/client.json` | 3743 | `becf0f2b06ae5ade4c3f961e4f8e5715f60fc80aa3dc0ecf5797ba48e40c695b` |
| `s4_h9_share_000/run-2/dmon.csv` | 4096 | `f72fc9625622a0c479a2aace519928131b73a2d202f18403f2e45ba20e63f6e2` |
| `s4_h9_share_000/run-2/post_run_gpu.json` | 3156 | `39a5aba60beffc643dd914c5a473468223fa87b81096a288220faf448558d274` |
| `s4_h9_share_000/run-2/post_run_system.json` | 207 | `93f6f18a733e1c8b38d4473ef6c8685b95e61c52eb9049a3724700bbf999977a` |
| `s4_h9_share_000/run-2/pre_run_gpu.json` | 3037 | `e67a7ab9c37fc0d4396484a3deb2e31095a33c734e19b93ab61e5d4d048c2d61` |
| `s4_h9_share_000/run-2/pre_run_system.json` | 207 | `17ea82c086e3c985496b40496e9b13f3761525abb1e8a4d64291ddfc1a93a127` |
| `s4_h9_share_000/run-2/run.json` | 4374 | `d0b4ad7ac105eef2e76a87d67454090c65e0cf0ee36892807e1e7b4156d555f5` |
| `s4_h9_share_000/run-2/server_stderr.log` | 39879 | `455868aca153e7784f461de753fa3fd535d29f996136aac6e89fda71f5345218` |
| `s4_h9_share_000/run-2/typeperf_proc.csv` | 2101 | `711e7aa7296c182a67acf8689b7af4e42ba26c608a4c81552beaa924fd057d60` |
| `s4_h9_share_000/run-3/client.json` | 3751 | `35e540cf6c69a1ff3afc80a3234c3baa04d38726bceee95fafd9ee7d73b3a37e` |
| `s4_h9_share_000/run-3/dmon.csv` | 4096 | `01f1ffef8c0a398c83b2d8bf1a9f54d9618c8f12350a949cc58605bbd296a687` |
| `s4_h9_share_000/run-3/post_run_gpu.json` | 3156 | `0620686b4e4a0b9edc7cacdd772d28153058594925cc91f1e7718fccd1ebfeca` |
| `s4_h9_share_000/run-3/post_run_system.json` | 207 | `c15dafaa24c5530d9022f7f64cacfeca738a1a643f20e0f6dc807decd6f7c932` |
| `s4_h9_share_000/run-3/pre_run_gpu.json` | 3037 | `16c8b759a58fa3bb6f92ae97eedde4b19c6edb4aa1bce8caae85d0fda39eee85` |
| `s4_h9_share_000/run-3/pre_run_system.json` | 207 | `6f6567a52a0eb311df4eab229916b407f68430b4c7082419fcff4471bf4e53f5` |
| `s4_h9_share_000/run-3/run.json` | 4382 | `3883360ddacdc754b87b4899abbb1fd0297dd7e3ca498bc3e3a2da1ebf6a0af9` |
| `s4_h9_share_000/run-3/server_stderr.log` | 39879 | `fccc8bdcff7b74edfda5e99cac3623cef17d61417ab53b68e2f6f47843aefd0b` |
| `s4_h9_share_000/run-3/typeperf_proc.csv` | 2055 | `9a134bfc505c8eab5b80425c34a9b53105e0f33a13b87ceee0c0ea35791d3736` |
| `s4_h9_share_050/run-1/client.json` | 3750 | `deb72bf86791e78fb6ca7ba4b14d5b808363716fa8e5c3053dd978063056d606` |
| `s4_h9_share_050/run-1/dmon.csv` | 8192 | `8f7a1297304ce75845943903d34c4bcd2e2b62a60ef3da738ec9f5773d214e90` |
| `s4_h9_share_050/run-1/post_run_gpu.json` | 3156 | `5b54b124105b9d6817b8c94940abde070550d41cda0fcd62adad50a407dcdfd6` |
| `s4_h9_share_050/run-1/post_run_system.json` | 207 | `68f93c00145b87a41b70c096d74942b5276bc582e41c830b3eb4a47c12cac263` |
| `s4_h9_share_050/run-1/pre_run_gpu.json` | 3037 | `202fc1a0a11d7fe2a452b46cc0aa7d08aa8fee44f2957308f4fa267d8c972b07` |
| `s4_h9_share_050/run-1/pre_run_system.json` | 207 | `ce5d7380c9d99a8d1d8a977c06e980f5538278a217214aa659add93a33b668a9` |
| `s4_h9_share_050/run-1/run.json` | 4381 | `5b52dfe6aec187b8461309274948cc29ee00481d5fbc584904b49791d2629d5c` |
| `s4_h9_share_050/run-1/server_stderr.log` | 39773 | `d0d8bd9f64474be3c40dcb3d7fb8a1680011834017283160dad5425ca7ce402c` |
| `s4_h9_share_050/run-1/typeperf_proc.csv` | 2837 | `3c0c859948ef185e4d9edf39dcceedd4a16d84695c911d1494f5d3bd4d13cde3` |
| `s4_h9_share_050/run-2/client.json` | 3736 | `17cda078e6d817f19f1c97079fd5e77747af9776502406818992734966dde0d2` |
| `s4_h9_share_050/run-2/dmon.csv` | 8192 | `7e5a166d5f895e2832f1340948223878080bc50279c872d0d61096426863b054` |
| `s4_h9_share_050/run-2/post_run_gpu.json` | 3157 | `c1f2dfdb195af92b9616ab633b18f640cb3d937d25ff7c1ee6894c8d1322665b` |
| `s4_h9_share_050/run-2/post_run_system.json` | 207 | `837d908ee76fb9819c66167b28f10207df7fee353542efd32e09da25c249da9a` |
| `s4_h9_share_050/run-2/pre_run_gpu.json` | 3037 | `b214f13faf61b60fb89412e3e6499bcf362294698c2cf7b0e550bb00772e0969` |
| `s4_h9_share_050/run-2/pre_run_system.json` | 207 | `874e2803837a068fa692f6dc315074072babf0c5addcef84a0693b212b4477e5` |
| `s4_h9_share_050/run-2/run.json` | 4368 | `b9a5635484eb50311acd3a805dfd69d5bb633058218b15b6ac7dc5acc8e2c2ac` |
| `s4_h9_share_050/run-2/server_stderr.log` | 40004 | `ce99e63388ae66b0585d028858cfc3a0f75277a9123cc12954bab294875d7715` |
| `s4_h9_share_050/run-2/typeperf_proc.csv` | 2423 | `7470d45ad05f4be72c6c515324912a8400d86833dd8578fc57e59c2f0a455344` |
| `s4_h9_share_050/run-3/client.json` | 3747 | `08458eea07f7caade8d424ee37c1816f04cc932139ccfa3088dfe0b29110cc57` |
| `s4_h9_share_050/run-3/dmon.csv` | 4096 | `b312badcc1a0c0c0fcf5b6a7dbde72ee2b0167e26e46fdf0451fcc4ba9d7b24d` |
| `s4_h9_share_050/run-3/post_run_gpu.json` | 3157 | `aaf97b3ccab2642db3d5e39713356528a496ba2675949562e9c14f7535271abd` |
| `s4_h9_share_050/run-3/post_run_system.json` | 207 | `1edc38533ee128233ab51a9412beb6d52410e94ea9e2ea667cb37bdb02b34e26` |
| `s4_h9_share_050/run-3/pre_run_gpu.json` | 3037 | `65ffa0e571f1116c0e1b88378a83181013887bbe1035ed8f9190b2aecae9a245` |
| `s4_h9_share_050/run-3/pre_run_system.json` | 207 | `835dfa247cec92f6d6afaed6fa68e58ae69d6344b011ee79036dfde3b2d49612` |
| `s4_h9_share_050/run-3/run.json` | 4379 | `4f6ef5b8baa8b8af5ea154a39f39b2de2356787b44ba920bbbef81b593e1deb3` |
| `s4_h9_share_050/run-3/server_stderr.log` | 39900 | `4e13ef65cd25e79d9b2551ef06c4145d6a8777495ca8cdb703b6bd0af02f6187` |
| `s4_h9_share_050/run-3/typeperf_proc.csv` | 1963 | `402990273ce94ee15041224d6cda26f552d55a3dacefeda569b02517f1e15459` |
| `s4_h9_share_095/run-1/client.json` | 3745 | `d43bfadc33026c75eef2f22ccff690e7a40546ef942b3cf1c5e28d1d860ceab3` |
| `s4_h9_share_095/run-1/dmon.csv` | 8192 | `96f027813d9016d6b173e4029969ff6ce57e67cf62be6fe74f8f5fb2fc340473` |
| `s4_h9_share_095/run-1/post_run_gpu.json` | 3157 | `67a7761fd058e2524a30dd6d8e7c305a7c281689d89fc3e9c9e90954e92ee27c` |
| `s4_h9_share_095/run-1/post_run_system.json` | 207 | `c87c278d87c652bc117f45d6e7b76e3f509c35b7cebef69261fd773ffd2db9e1` |
| `s4_h9_share_095/run-1/pre_run_gpu.json` | 3037 | `84579e9980030440365fb0d2abecf51ef8d1f8aa3fbe98c979211fb6bedbd8b5` |
| `s4_h9_share_095/run-1/pre_run_system.json` | 207 | `3f341cc5fa50af2468406bb906a97b6d7c4b715bc1173d033e7cb253da0385d5` |
| `s4_h9_share_095/run-1/run.json` | 4377 | `5cc925b8ed7b95b15e492993bafb10dcec24567c1e91e97d8c919d7d155225a8` |
| `s4_h9_share_095/run-1/server_stderr.log` | 40002 | `f08dd171b34764ee943a69231e2fa63409679900d4426dd4b4a13fab72a04d3c` |
| `s4_h9_share_095/run-1/typeperf_proc.csv` | 2883 | `fdf8725408430973f90b63f80b615fdb8fb9054246b028ff154e70e6cd8aa48f` |
| `s4_h9_share_095/run-2/client.json` | 3739 | `728025534094129e5b68de0dffc56aa7eebe4e1ba1c5d32ca2b210f4d14dc975` |
| `s4_h9_share_095/run-2/dmon.csv` | 8192 | `f6b2182d2eea87cf424e54eb5e514670c0b5096b2468d4aec0ffa8a91286b674` |
| `s4_h9_share_095/run-2/post_run_gpu.json` | 3157 | `3c216fcb7a8067f1b026d4d98358ab42aa36b447b097ad56b05e165177399686` |
| `s4_h9_share_095/run-2/post_run_system.json` | 207 | `57d8769877b208b4558078ffa19f8c68d016bde88effab0098ad070ffcba5de1` |
| `s4_h9_share_095/run-2/pre_run_gpu.json` | 3037 | `875a1b906990963de4d07f0687f2b94d05fb69d7e97acea89742174b8bf0ad35` |
| `s4_h9_share_095/run-2/pre_run_system.json` | 207 | `c175eaca434605da9ee9636095bf6efb4f175638d2c5be3bfa65124da5dc6e4c` |
| `s4_h9_share_095/run-2/run.json` | 4371 | `42d41ff334df5afdcfea7f0ce4c86d264ec18850c2bfda3cb7bd15b7025d9a05` |
| `s4_h9_share_095/run-2/server_stderr.log` | 40002 | `0322fbbdfa7e627976b15a0d67e6aba2765d4ce98dd0bc201f6fd5e9a4b1c936` |
| `s4_h9_share_095/run-2/typeperf_proc.csv` | 2515 | `399ca62c34d2eee00dc3e646bf81fc9ff80270120e0cc67e51bffd6ece4bb8a4` |
| `s4_h9_share_095/run-3/client.json` | 3739 | `768a7c777634cb6fe59779a0f15bd5719de23af98a491bf678aca8603482769a` |
| `s4_h9_share_095/run-3/dmon.csv` | 8192 | `d8228ba85dd03a150aa2c38f2244428c3c09c073dc11883a59669634e36c0038` |
| `s4_h9_share_095/run-3/post_run_gpu.json` | 3157 | `bb44517922aa3e3ed7dd4878034de925d7dc33bb493727f7be6e100bd9fcfa9a` |
| `s4_h9_share_095/run-3/post_run_system.json` | 207 | `5e3a67f2a7ec1b0053459c6598aaf408e324e5bdcac199322991b148d0c4a1dc` |
| `s4_h9_share_095/run-3/pre_run_gpu.json` | 3037 | `b214aefcc8259418d31fd542fb013d423307dc5191e9d4b31fd4e2ed6ce100db` |
| `s4_h9_share_095/run-3/pre_run_system.json` | 207 | `d5dfaf6f14cda60573e8debeebce9e9ab20c5f584d7438de524886fe61e8ede4` |
| `s4_h9_share_095/run-3/run.json` | 4371 | `ebe4060de7e08f4d039bcfec83e0a93bf875139e712997319359c3fb18c6499a` |
| `s4_h9_share_095/run-3/server_stderr.log` | 40002 | `3319bfd20471a19e6c6c33db66916c2d857ab4e6f9384c2ee347e67e3f67b231` |
| `s4_h9_share_095/run-3/typeperf_proc.csv` | 2883 | `c17e3060a199b7b0482369baeb8766270f61605902a6f54b417bec9f6394b688` |
| `s4_h9_share_099/run-1/client.json` | 3739 | `abff14143f6e98fe4610a4fa0b3daa0376e81a20cdd149e9d443600da0399a0a` |
| `s4_h9_share_099/run-1/dmon.csv` | 8192 | `aca39ef058bb17e63df3df80767ba5e90bb987f833ad900b12780825570a926c` |
| `s4_h9_share_099/run-1/post_run_gpu.json` | 3157 | `c417c87fcb2f90677ba3fcdf12012fd54ffec1957703cc520b5af075922720a4` |
| `s4_h9_share_099/run-1/post_run_system.json` | 207 | `c5aedd62d00abf9cb670b0f22edec4d2d7e615d7e748dc943441081fae5c5a2f` |
| `s4_h9_share_099/run-1/pre_run_gpu.json` | 3037 | `d346d9970cbe13007261a0a385e4a2aad5bff10b117867546237827b0e72bc31` |
| `s4_h9_share_099/run-1/pre_run_system.json` | 207 | `7a1b465c8052e6e1887277e194e7b336a664df6e1b9cdfbf8f337deae057175b` |
| `s4_h9_share_099/run-1/run.json` | 4371 | `852a3a9fbe4e9f31527dfdbb22eec04f6140dc5a15ecdd9fa73e95744db6171c` |
| `s4_h9_share_099/run-1/server_stderr.log` | 40003 | `fe28a2ea9ad1d07a8f727bf7eb7d425a3443830b1b493c5c4a941811408693c3` |
| `s4_h9_share_099/run-1/typeperf_proc.csv` | 2745 | `3ac52ac2d9374e5d72604385f6f48b4ef1789eee365b6d83123a938076c601d5` |
| `s4_h9_share_099/run-2/client.json` | 3749 | `27dc5125d6b2707fc4ae62a2fdf7200534f4ca77cf95f1eb363cb891afc9a6af` |
| `s4_h9_share_099/run-2/dmon.csv` | 8192 | `6e6191d8a91feafc0122ce427cf406897c572ee337336c4ce71383129e281096` |
| `s4_h9_share_099/run-2/post_run_gpu.json` | 3157 | `2188acf6ce43c6b56ea255de42154b3dd7104a896c15ccb89943acce253d4bcf` |
| `s4_h9_share_099/run-2/post_run_system.json` | 207 | `cf05838b33727c7f972ebf60c35cbd7e17fa8a29df6f0fbb3009aedb03b617e2` |
| `s4_h9_share_099/run-2/pre_run_gpu.json` | 3037 | `781186053e4929c44cea60ef13cb550273a6be84da811cbe311a5717e881fe02` |
| `s4_h9_share_099/run-2/pre_run_system.json` | 207 | `7c46111e80aa0069968bf20c5c95fed6b08c617389f30b67356d82afd60864c5` |
| `s4_h9_share_099/run-2/run.json` | 4381 | `4b8d98a7fac5310b0fa90f9956b4ada1e14ac1a35090d865e0c1d9b76aaeff47` |
| `s4_h9_share_099/run-2/server_stderr.log` | 40003 | `53d03d5db2e545523a69e6bca434f47dc0adba53a6ba36d87172b9ff1f60bbf3` |
| `s4_h9_share_099/run-2/typeperf_proc.csv` | 2561 | `92c0ee91439c868df461a478a013352c91d55657e4c65a1702d70bcd1164dbb9` |
| `s4_h9_share_099/run-3/client.json` | 3742 | `5034d38e2817330daac591520c02080ba30fe9a572bbbdae84cd2a6c23b9877b` |
| `s4_h9_share_099/run-3/dmon.csv` | 4096 | `e03c2dec9444cc7eabcecd73432214eb0200fb1e0c166d82bc1c883d1c8097d3` |
| `s4_h9_share_099/run-3/post_run_gpu.json` | 3157 | `793126dae64bbadd2acba169fd513284699f8edbd8db241d736762e1cf4e3ada` |
| `s4_h9_share_099/run-3/post_run_system.json` | 207 | `032467cd68b6234e4b0ecb18161c05743905b6fc4b9915ecf67360c01625c733` |
| `s4_h9_share_099/run-3/pre_run_gpu.json` | 3037 | `1731b70a16c88ff20868e078100d95b433f8feb9755ab5604f1e7c9abffb32cb` |
| `s4_h9_share_099/run-3/pre_run_system.json` | 207 | `5365105521c7186bf65c571dc62177079bd364a32af184cda011697e4c354a92` |
| `s4_h9_share_099/run-3/run.json` | 4374 | `5cf3e1a3194dcb6f98d2e252563dd763a1f6697844dff43da9f18e65c8b439a9` |
| `s4_h9_share_099/run-3/server_stderr.log` | 40003 | `502f932ef00adfa099f467f1b5c09554455ee5faed4d61542fea108a36f80922` |
| `s4_h9_share_099/run-3/typeperf_proc.csv` | 1963 | `108092afd381a09d127362b7707e3166bf163801e6f06c9ca2a7f5d4bba7095f` |
| `s4_s3_32k_q4_dio0/run-1/client.json` | 3754 | `6464c2c6f75b02515879462dbd70f43431c94edf391a389371a18ceabaab2e1a` |
| `s4_s3_32k_q4_dio0/run-1/dmon.csv` | 4096 | `4fed450b19a212ae0edf48adb3be05e284719689a0d6790ccd80baa370e0eea1` |
| `s4_s3_32k_q4_dio0/run-1/post_run_gpu.json` | 3156 | `bbf6846a2031f1d06c0c6bc29f2815b5c161abd0111ed0ee58ff8fbba478376f` |
| `s4_s3_32k_q4_dio0/run-1/post_run_system.json` | 205 | `5133b0dd2906e082458bbad0c0a84b1e68ca9ca72dbc12d0ea3a181880a7f869` |
| `s4_s3_32k_q4_dio0/run-1/pre_run_gpu.json` | 3037 | `caae1962b315041655ba2ff500284aa536e5cac480760c7f84f6bd7755a1a5ee` |
| `s4_s3_32k_q4_dio0/run-1/pre_run_system.json` | 207 | `0b23086587286754facc66ecbfa6b5ff600780daa4218c4c5c6ea07372ccb894` |
| `s4_s3_32k_q4_dio0/run-1/run.json` | 4392 | `3dc458a0f19ef589cdc868d8bd3325d8bdd8bc3ea908e4904d3f17918da2c058` |
| `s4_s3_32k_q4_dio0/run-1/server_stderr.log` | 40130 | `8c5cdc5c1b90cc1d2eeb83c48cec6e0beb0ed28e2cae8baa14e8e1ef846f8f58` |
| `s4_s3_32k_q4_dio0/run-1/typeperf_proc.csv` | 2147 | `15a0d768182e0653bcdb5aec9fc0afedd1a18565b16e7b0dfe1f19951d181dd3` |
| `s4_s3_32k_q4_dio0/run-2/client.json` | 3754 | `eb42001b34d8d5350137ba26a531955ecfd2c17691df4deab45aacce64a0b335` |
| `s4_s3_32k_q4_dio0/run-2/dmon.csv` | 8192 | `dfe78d5a3e088f7d66e9234ac0b08c898cc79aed6cb90fcd66c247ece7ba5096` |
| `s4_s3_32k_q4_dio0/run-2/post_run_gpu.json` | 3157 | `5bf34d707ee54b7dcbe8e24cfd40436cc1c41818d3aa9045c433ea5f55575635` |
| `s4_s3_32k_q4_dio0/run-2/post_run_system.json` | 207 | `b8eec42ba17db2e14fa6eef467b94dbe09f7ce29e5811870e0884f2f952bd46c` |
| `s4_s3_32k_q4_dio0/run-2/pre_run_gpu.json` | 3036 | `85af93e3922939b5a426ba7e07563ca259f2f9731096bb7f5382bc1285dcdfa1` |
| `s4_s3_32k_q4_dio0/run-2/pre_run_system.json` | 205 | `cadbfcffbe344ce2fa85bf53c25ca99cff442f3446ccc5d16d1c4bc9ebf42fe7` |
| `s4_s3_32k_q4_dio0/run-2/run.json` | 4393 | `977835ffd6b9a6b0568281a1230d9cc99e26afe538606a16513052acf7f24b1c` |
| `s4_s3_32k_q4_dio0/run-2/server_stderr.log` | 40130 | `4b54253f627bf4c42178a17c3e70ebd2835fdb730272409b3531745618835b98` |
| `s4_s3_32k_q4_dio0/run-2/typeperf_proc.csv` | 2423 | `faabe38093171223cae1aa3a8c66da6e70dc968dbe5cea811038bdfb5e629796` |
| `s4_s3_32k_q4_dio0/run-3/client.json` | 3755 | `06881f8ff42dd5fff98e571d8dcf53699cb980d8d26683bbc4078b5ca98f30c4` |
| `s4_s3_32k_q4_dio0/run-3/dmon.csv` | 4096 | `1259a438c0a2e8d0179a0a78363288b09d66e3430332af3d799cfa9e668df422` |
| `s4_s3_32k_q4_dio0/run-3/post_run_gpu.json` | 3157 | `569645e60421d6250540efeb6e3b3617476da3387360854fe81497854e9ecec4` |
| `s4_s3_32k_q4_dio0/run-3/post_run_system.json` | 207 | `fe3b7d5c75315f38686bf0b15dd8152fee6d79fc143a37f7187b55b33a5635a6` |
| `s4_s3_32k_q4_dio0/run-3/pre_run_gpu.json` | 3037 | `db38b90e33c61ef5232aea6e7caeab1046f642749fa17925b0808c1dbf21a59c` |
| `s4_s3_32k_q4_dio0/run-3/pre_run_system.json` | 207 | `810423e06304869764ac3089ddd9bce4228dd06a600dae5c8dd7527aa1b897ab` |
| `s4_s3_32k_q4_dio0/run-3/run.json` | 4394 | `1f83819bc9c4733d090a7bf41a2e4cc5722e8ea761411d3bf14ebf4452b80953` |
| `s4_s3_32k_q4_dio0/run-3/server_stderr.log` | 40130 | `66e4be89836b1db03651b83e055b7a63fd835e9070320e2a0d0cc1dec1667f02` |
| `s4_s3_32k_q4_dio0/run-3/typeperf_proc.csv` | 2147 | `046101be28b41451ff783671c64827f200ac77e594aef31ae004c3ca0736e871` |
| `s4_s3_32k_q4_dio1/run-1/client.json` | 3760 | `7768278241481d42589c4fa15979ec1ba1374bc67fe42c700455eca9b194cec5` |
| `s4_s3_32k_q4_dio1/run-1/dmon.csv` | 20480 | `7340b7c46dbda50479b08e5be4b27ffbb208fd73f8117a23ccb7d4bd501a0120` |
| `s4_s3_32k_q4_dio1/run-1/post_run_gpu.json` | 3155 | `94565997818f4e3c70172395677c37c11db18ef930ee3ef3537064936ddea271` |
| `s4_s3_32k_q4_dio1/run-1/post_run_system.json` | 207 | `82e6b3d9d49dfaa27c05393c9f2141a739db34b20e97a0e1cfcb1693bdbbb3ed` |
| `s4_s3_32k_q4_dio1/run-1/pre_run_gpu.json` | 3037 | `27d47716ebd4a3cf4195fad2e7f2df313c69d063e7783af1ab45443ddf61a972` |
| `s4_s3_32k_q4_dio1/run-1/pre_run_system.json` | 207 | `733721d078d21a90d04af3034a748231782bd11c5636a31f43a41279d7393648` |
| `s4_s3_32k_q4_dio1/run-1/run.json` | 4397 | `9f22f00d52528134ae550284f1d7cce203bd1eef72720c9feec564d64a2deed0` |
| `s4_s3_32k_q4_dio1/run-1/server_stderr.log` | 40899 | `6c48d83d36f7cb31fc2359e0a5287dd53b658778d1964856c26c08c0f5fc1968` |
| `s4_s3_32k_q4_dio1/run-1/typeperf_proc.csv` | 6471 | `97a3856d5edc850f4f4ac65a59079b49caac2a85d63674031d4f12725f881736` |
| `s4_s3_32k_q4_dio1/run-2/client.json` | 3747 | `c82e25321e3c9dca9e7250c3d4ce16a607381678a1e0c3a6f0424c738c45d1ef` |
| `s4_s3_32k_q4_dio1/run-2/dmon.csv` | 16384 | `ede238ddecea2b9f3945333a560a93110c0fdb0f5884ffc5f73b13a895708388` |
| `s4_s3_32k_q4_dio1/run-2/post_run_gpu.json` | 3155 | `beebbbffc23a9bfa2a55dacc41431da4a98dddc75492563808ea6f576fce6529` |
| `s4_s3_32k_q4_dio1/run-2/post_run_system.json` | 207 | `83fd5593fe21515dcf888845921dad30dfd223ef46166e3893613f67be52ef36` |
| `s4_s3_32k_q4_dio1/run-2/pre_run_gpu.json` | 3036 | `a62a4bcb2fd7a113b1511332f31436523dfbc2b7c56fb85d0f389f07c3d7c3f1` |
| `s4_s3_32k_q4_dio1/run-2/pre_run_system.json` | 207 | `7b33bf5913082a657689b56a844faaeb033305e1a63d74972453937c33267336` |
| `s4_s3_32k_q4_dio1/run-2/run.json` | 4385 | `5061e45270732be2cce66ed518ffc0d835cba368ec13e2cad7b2d445f647fb63` |
| `s4_s3_32k_q4_dio1/run-2/server_stderr.log` | 41310 | `adc51e347d892ae9537628246a08ac4cc8c8579e42f2abfa49ab4a75c7a73011` |
| `s4_s3_32k_q4_dio1/run-2/typeperf_proc.csv` | 5045 | `e953223f948df3bff5d9eb41f5be05aa68d248197fb2d564fec50c3749959cac` |
| `s4_s3_32k_q4_dio1/run-3/client.json` | 3752 | `738e6ce6d02f18b0c4afc42228860b853d1f56b75fc74231f951030127315f07` |
| `s4_s3_32k_q4_dio1/run-3/dmon.csv` | 24576 | `365918908f43e1eb33e62089f07a6955ca35b89cca930d212ce9553b432c938f` |
| `s4_s3_32k_q4_dio1/run-3/post_run_gpu.json` | 3158 | `71968bf6d4ac50ad227d050f1b0b53db9ae3f8952444789e82e3761abc62ab36` |
| `s4_s3_32k_q4_dio1/run-3/post_run_system.json` | 207 | `76d7daa190df850f59b8ee1ab77d4b9433715d166ec6bd559bb849a87fc4a063` |
| `s4_s3_32k_q4_dio1/run-3/pre_run_gpu.json` | 3037 | `259c0f39222eed2ea9d92d8d5d4c5833c31e9ee6b99f657df14a174ded773d76` |
| `s4_s3_32k_q4_dio1/run-3/pre_run_system.json` | 207 | `2251ca481109f190f7e559ad62779da841e0f8266eaa9921ea4e24ebf8d5d005` |
| `s4_s3_32k_q4_dio1/run-3/run.json` | 4391 | `41a410ab4c5c41f318090d4e2965b0bb345c4eaeb01f1da6a6e0fc54ae2218cc` |
| `s4_s3_32k_q4_dio1/run-3/server_stderr.log` | 41109 | `81c335879c593b2fc1cb6ffd65e8c320708c33dbffbf42c96f57e558655ea12b` |
| `s4_s3_32k_q4_dio1/run-3/typeperf_proc.csv` | 7207 | `374ba06bbfac369582978b9250a5be41896f276653dcb5c8e1037b1ab0074689` |
| `system_profile.json` | 951 | `1b8488ffcdf59c9d8daf1327ac532ad3daff8195cc21ad9f647b3a000e96a523` |
