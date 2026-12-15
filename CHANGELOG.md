# Changelog

## v0.3.0 - 2026-12-15

- Completed full controlled Session 4 closure (`73` runs, `0` failed) across `H1` (`parity_128` token-length parity + prompts), `H3` (`512..4608 MiB` cache saturation sweep), `H5` (`nvidia-smi dmon` GPU power + `PCIe rxpci/txpci`), `H6` (`4K..64K` isolated context sweep at `cache=2048 q4_0`), `H7` (`51,700`-record offline ClassLRU trace replay), `H8` (`-ncmoe 28 vs 26` threshold dependency), `H9` (`--moe-cache-cpu-share` `0.00..0.99`), `S3_dio` (`n=3` `GGML_CUDA_DIRECT_IO=0` vs `1`), and `M1f` WikiText-2 `llama-perplexity` on `IQ3_XXS`.
- Fixed `scripts/extract.py` peak VRAM selection (`B1`/`B2` fix: `gpu_samples.peak_used_mib` ahead of `after_suite.gpu`, updating `m1e_*_cache_3584_8k` to `5033.33` used / `933.67` free in `summary.csv` and `F6`), plus added `scripts/extract_s4.py`, `scripts/archive_s4_logs.py`, `scripts/trace_replay.py`, `s2_paired_h2.json`, and draft-2020-12 schemas `s4_summary.schema.json` and `perplexity.schema.json`.
- Fixed doc metric calibration bugs `B1`–`B6` in `scripts/generate_docs_tables.py` (exact requested pin `4014.73 MiB` vs realized `3969.00 MiB`, paired H2 `95% CI` ratios/differences, `471` vs `512` token generation caveat, and monotonic `-ncmoe 48..40` phrasing) and added `S4_KEY_FINDINGS`, `S4_SUMMARY_TABLE`, `S4_COMPARISONS_TABLE`, `H7_REPLAY_TABLE`, and `PERPLEXITY_TABLE`.
- Added deterministic SVG/PNG Figures 9 (`f9-cache-saturation-and-replay`) and 10 (`f10-context-share-power-pcie`) and updated Figure 6 (`F6`) and `figures/QA.md` (`206` verified data points across `11` PNG+SVG outputs).
- Renamed repository slug to `qwen3-30b-on-6gb-vram` (formerly `moe-cache-gtx1660s-windows`) for plain-language discoverability and published the `v0.3.0` release.
- Added [`docs/session4-closure.md`](docs/session4-closure.md) and updated `README.md`, `report/`, `ATTRIBUTION.md`, and `tests/`.

## v0.2.0 - 2026-12-15

- Archived Session 3 desktop-load before/after optimization and ablation logs (`12` 2-turn `llama-server` runs + `1` live Web UI slot-cancel trace) in `benchmarks/raw/opt_*/run-1/` and `benchmarks/MANIFEST.md`.
- Extended `scripts/extract.py` with `benchmarks/schemas/optimization_ab.schema.json`, outputting isolated `benchmarks/processed/optimization_ab.csv` and `benchmarks/processed/ui_e2e_verification.json`.
- Added deterministic Figure 8 (`f8-before-after-optimization.png` / `.svg` via `figures/src/components/F8BeforeAfterOptimization.tsx`), inspected and logged in `figures/QA.md`, with numeric parity checked across all 9 PNG+SVG pairs.
- Added [`docs/before-after-optimization.md`](docs/before-after-optimization.md) and regenerated `OPTIMIZATION_SUMMARY`, `OPTIMIZATION_TABLE`, and `UI_E2E_VERIFICATION` blocks across repository documentation via `scripts/generate_docs_tables.py`.

## v0.1.0 - 2026-12-15

- Initial public-ready private release (`moe-cache-gtx1660s-windows`).
- Audited `D:\llm\` Session 1 exploratory runs (`bench_sweep` `r=3`, 5-prompt `llama-server` logs, excluded refusal tests) in `benchmarks/MANIFEST.md`.
- Collected controlled Session 2 measurements (`M1d` `typeperf` cliff attribution at `-ncmoe 28, 26`, `n=3`; `M1e` cold vs warm prompt-1 server trials, `n=3`; `M1c` partial `-ncmoe 48..40`, `r=5`). Documented halted M1 sweeps cleanly as not run.
- Built deterministic Python extractor (`scripts/extract.py`), JSON schemas, pytest validation, deterministic TSX-to-PNG/SVG figure pipeline (`npm run figures`, `1800x1100` F1-F7 + `1280x640` social preview), and script-generated Markdown documentation (`README.md`, `report/`, `docs/`).
