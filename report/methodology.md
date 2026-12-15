# Methodology

## 1. Measurement Design and Session Separation

Because benchmarking was stopped by the user during `M1`, this repository strictly separates two sessions collected on the same machine:

1. **Session 1 (`S1`, exploratory, Dec 15 00:24–00:59 UTC+02:00):**
   - `prior_bench_sweep_*`: `llama-bench.exe` with `-r 3` aggregated Markdown outputs (`mean +/- sd`) across `-ncmoe 48,40,38,36,34,32,30` (`GPU_before` `605–652 MiB`) and `-ncmoe 28,26,24` (`GPU_before` `268–631 MiB`). Peak in-run VRAM was **not** captured to files in `S1`.
   - `prior_server_*`: Single-run (`n=1`, `n=2` for `cache 3584`) `llama-server.exe` evaluations of 5 fixed prompts (`en_math`, `arabic_med`, `python_code`, `strict_format`, `long_evidence`) at `temperature=0.0`, `max_tokens=512`. `S1` scripts printed `nvidia-smi` and `PageFileUsage` to transient terminal stdout rather than log files; therefore VRAM/PageFile columns are left `NA` for `S1` rows in `runs.csv` and `summary.csv`.
2. **Session 2 (`S2`, controlled, Dec 15 01:17–01:53 UTC+02:00):**
   - `scripts/run_benchmarks.py` automated fresh process launches, pre/post Windows `Win32_OperatingSystem` (`FreePhysicalMemory`) and `Win32_PageFileUsage`, 1 Hz background `nvidia-smi` peak VRAM/temperature sampling, and explicit `seed=42`, `temperature=0.0`.
   - **`M1c` partial (`bench_ncmoe_48..40`):** `llama-bench.exe` with `-r 5 -o jsonl`, emitting all 5 individual `samples_ts` per config (`9` configs, `45` rows). Cancelled at `-ncmoe 39` per user stop instruction.
   - **`M1d` cliff attribution (`cliff_ncmoe_28`, `cliff_ncmoe_26`):** `llama-bench.exe` (`-r 3`, `n=3` separate invocations per `N`) monitored by Windows `typeperf.exe` (`-si 1`) polling exact PDH instances `\GPU Process Memory(pid_<PID>_*)\Dedicated Usage` and `\GPU Process Memory(pid_<PID>_*)\Shared Usage`. Decision rule locked before measurement: assert `"WDDM demotion observed"` **only** if `Shared Usage` rises significantly at `N=26`; otherwise state `"cause unconfirmed"`.
   - **`M1e` cold vs warm (`m1e_*`):** Across `n=3` fresh `llama-server.exe` startups for `--cpu-moe` and `--cpu-moe --moe-cache-mib 3584 --moe-cache-cpu-share 0.95`:
     1. Measure `en_math` immediately after `/v1/models` returns `200` (`cold`, `cache_n=0`).
     2. Send one distinct calibration turn with a `system` message (`Calibration pass.`) so `llama-server`'s single slot (`-np 1`) evicts the `user`-prefixed KV history.
     3. Re-run `en_math` (`warm`) and verify `cache_n <= 1` (observed `cache_n=1`, i.e., `47` of `48` tokens freshly evaluated without KV cache contamination).

## 2. Prompt Suite (`quality_suite`)

All server multi-prompt runs used the exact 5 prompts:
1. `en_math` (`48` input tokens): Multi-step train speed word problem.
2. `arabic_med` (`36` input tokens): 5-point comparison of acute vs chronic inflammation + examples in Arabic.
3. `python_code` (`26` input tokens): Implement and test `second_largest_distinct(numbers)`.
4. `strict_format` (`23` input tokens): Exactly 3 bullets starting with a verb.
5. `long_evidence` (`3,148` input tokens): Summarize 5 repeated engineering claims (`x40` repetition) with verbatim citations.

## 3. Excluded Artifacts (`M1g`)

Three Session 1 refusal/non-refusal diagnostic files (`ablit_stderr.log`, `ablit_stdout.log`, `abliterated_check.json`) and one interactive chat UI lifecycle log (`ui_llama_server.log`) remain excluded from `benchmarks/raw/` and are never loaded by `extract.py`.


## 4. Session 4 Controlled Protocol (`v0.3.0`, `n=3`)

All `H1`–`H9` and `S3_dio` (`73` runs) were collected using isolated restarts with `-lv 4 -np 1 --fit off`, `CTRL_C_EVENT` console teardown so `llama-server.exe` runs its destructor and flushes `llama_moe_cache: ubatch <= 8` hit rates, 1 Hz `nvidia-smi dmon -s pucvmet`, and per-process `typeperf` GPU counters (`Dedicated Usage` and `Shared Usage`).

- **`H1` Token-length parity:** Fixed `128`-token `ignore_eos=True` (`parity_128`) alongside variable-length `en_math`, `python_code`, and `arabic_med` prompts (`temp=0.0`, `seed=42`).
- **`H3` Saturation curve:** Sweeps `--moe-cache-mib` from `512` to `4608 MiB` at `8K q8_0` (`share=0.95`, `n=3`).
- **`H6` Isolated context sweep:** Holds `cache=2048 MiB`, `q4_0/q4_0` KV constant across `4K..64K` (`n=3`) to isolate context size without altering cache capacity.
- **`H7` Offline ClassLRU trace replay:** Captures `route.trace` (`51,700` layer records) using `LLAMA_MOE_TRACE=1` (`n=1`) and replays across `512..5120 MiB` via `scripts/trace_replay.py`.
- **`H8` `-ncmoe 28 vs 26` (`n=3`):** Controlled `llama-bench -r 5` restarts with `nvidia-smi dmon` PCIe RX/TX + `typeperf` Dedicated/Shared usage.
- **`H9` CPU spill share (`n=3`):** Sweeps `--moe-cache-cpu-share` `{0.00, 0.50, 0.95, 0.99}` at `cache=3584 MiB`, `8K q8_0`.
- **`S3_dio` (`n=3`):** Controlled `32K q4_0`, `cache=2560` comparison of `GGML_CUDA_DIRECT_IO=0` vs `1`.
- **`M1f` Objective perplexity:** `llama-perplexity.exe` over `20` chunks of WikiText-2 (`corpus_bytes = 1,256,449`, `ctx=512`, `cache=2560`) for the locally stored `IQ3_XXS` GGUF.
