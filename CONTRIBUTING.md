# Contributing

Contributions that add reproducible raw benchmarks, fix extraction bugs, or expand statistical replication are welcome via pull request.

1. Keep raw logs verbatim (scrubbing usernames, hostnames, emails, or IP addresses outside `127.0.0.1`) under `benchmarks/raw/<config>/run-N/`.
2. Never commit GGUF weights, CUDA DLLs, or compiled binaries.
3. Run the deterministic verification chain before committing:
   ```powershell
   python scripts/extract.py
   python scripts/update_manifest.py
   python scripts/generate_docs_tables.py
   python -m pytest -v tests/
   npm run figures
   npm run verify:figures
   ```
4. Preserve claim labels (`MEASURED`, `DERIVED`, `SOURCE-DOC`, `HYPOTHESIS`, `UNVERIFIED`) and avoid generalizing beyond verified hardware configurations.
