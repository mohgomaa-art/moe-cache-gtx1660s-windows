# Changelog

## v0.1.0 - 2026-12-15

- Initial public-ready private release (`moe-cache-gtx1660s-windows`).
- Audited `D:\llm\` Session 1 exploratory runs (`bench_sweep` `r=3`, 5-prompt `llama-server` logs, excluded refusal tests) in `benchmarks/MANIFEST.md`.
- Collected controlled Session 2 measurements (`M1d` `typeperf` cliff attribution at `-ncmoe 28, 26`, `n=3`; `M1e` cold vs warm prompt-1 server trials, `n=3`; `M1c` partial `-ncmoe 48..40`, `r=5`). Documented halted M1 sweeps cleanly as not run.
- Built deterministic Python extractor (`scripts/extract.py`), JSON schemas, pytest validation, deterministic TSX-to-PNG/SVG figure pipeline (`npm run figures`, `1800x1100` F1-F7 + `1280x640` social preview), and script-generated Markdown documentation (`README.md`, `report/`, `docs/`).
