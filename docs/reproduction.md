# Reproduction Guide

## A. Reproduce Tables, Schemas, Figures, and Tests from Committed Raw Logs

No model weights or GPU are required to verify data extraction and figure rendering deterministically:

```powershell
# 1. Extract CSVs, JSON schemas, and system facts from benchmarks/raw/
python scripts/extract.py

# 2. Verify MANIFEST checksums and expected row contracts
python scripts/update_manifest.py

# 3. Regenerate Markdown tables from processed CSVs
python scripts/generate_docs_tables.py

# 4. Run Python unit and schema tests
python -m pytest -v tests/

# 5. Typecheck, render all 11 PNG+SVG figures (F1-F10 + social preview), and assert numeric parity (tol <= 0.01)
npm ci
npx tsc --noEmit
npm run figures
npm run verify:figures
```

## B. Re-Run Live Workstation Measurements (`D:\llm\`)

Requires Windows 11, GTX 1660 SUPER 6 GB, driver `610.88`, `D:\llm\bin\llama.cpp` `b13269`, and the verified `IQ3_XXS` GGUF in `D:\llm\models\`:

```powershell
# Close unrelated GUI/GPU apps first to match low idle VRAM baseline.
python scripts/run_benchmarks.py --stage cliff
python scripts/run_benchmarks.py --stage cold_warm
python scripts/run_benchmarks.py --stage bench_sweep
python scripts/run_benchmarks.py --stage perplexity

# Session 4 offline ClassLRU trace replay:
python scripts/trace_replay.py --trace benchmarks/raw/s4_h7_trace/route.trace --skip-tokens 0 --sizes-mib 512,1024,1536,2048,2560,3072,3584,4096,4608,5120 --share 0.95 --csv-out benchmarks/processed/h7_trace_replay.csv
```
