# Appendix: Synthetic Reproduction Audit of HR-KFS Prototype

This appendix documents the isolated NumPy micro-test run on the synthetic Hadamard-Kronecker-Sparse (`HR-KFS`) weight factorization prototype (`scripts/audit_hr_kfs.py`, saved to `benchmarks/raw/hr_kfs_audit/run-1/metrics.json`).

## Measured Synthetic Test Result

<!-- BEGIN GENERATED: HR_KFS_TABLE -->
| Matrix Dim | Kronecker Grid | Rank `r` | Sparse Residual | Seed | FP16 Size | Compressed Size | % of FP16 | Output Relative Error (`L2`) |
| ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1024x1024 | 32x32 | 32 | 1.5% | 42 | 2048.0 KB | 114.09 KB | 5.57% | 0.63274 (63.27%) |
<!-- END GENERATED: HR_KFS_TABLE -->

## What This Result Shows

1. **`MEASURED` compression ratio vs reconstruction fidelity:** On its own `1024x1024` structured low-rank + channel-outlier test matrix (`rank=32`, `1.5%` sparse CSR residual, INT8 factor/residual quantization), the compacted package occupies `5.57%` of FP16 bytes while producing an `L2` output vector relative error of `0.63274` (`63.27%`).
2. **Scope of the check:** High synthetic reconstruction error demonstrates that low-rank Kronecker SVD without activation-weighted calibration (`AWQ`/`KSVD`) or fine-tuning fails to preserve arbitrary synthetic matrix-vector outputs at `5.57%` footprint.

## What This Result Does Not Show

1. This synthetic NumPy test does **not** benchmark transformer language modeling perplexity, attention dynamics, or calibrated fine-tuned Kronecker weights on real LLM matrices.
2. It includes no CUDA kernel or fused contraction path, so runtime latency on a GTX 1660 SUPER cannot be inferred from this prototype.
3. Because real quantized LLM inference was required on this workstation, the study evaluated `llama.cpp`'s production `IQ3_XXS` GGUF path rather than uncalibrated `HR-KFS`.
