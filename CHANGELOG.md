# Changelog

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
