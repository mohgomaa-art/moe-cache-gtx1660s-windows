# Glossary

- **`--cpu-moe`:** `llama.cpp` flag pinning all routed Mixture-of-Experts tensors to CPU/host memory while leaving attention, norms, shared ops, and KV cache on GPU (`-ngl 99`).
- **`--n-cpu-moe N` (`-ncmoe N`):** Offloads routed experts of the first `N` layers (`0..N-1`) to host RAM while placing layers `N..total-1` experts on GPU.
- **`--moe-cache-mib M`:** Allocates `M` MiB of dedicated VRAM as a dynamic cache holding hot CPU-offloaded expert weights during generation.
- **`--moe-cache-cpu-share F`:** Fraction (`0.95` here) of MoE cache misses executed directly on CPU rather than triggering slow host-to-GPU PCIe uploads when the cache is full.
- **`pp512` / `pp`:** Prompt evaluation (prefill) throughput in tokens per second (`tok/s`).
- **`tg128` / `tg`:** Autoregressive token generation (decode) throughput in tokens per second (`tok/s`).
- **WDDM Shared Usage:** Windows Display Driver Model host RAM mapped into GPU address space via `\GPU Process Memory(*)\Shared Usage` PDH counters (`typeperf`). Distinct from Windows `Win32_PageFileUsage`.
- **Abliteration:** Third-party linear weight orthogonalization altering activation subspaces associated with refusal directions; this repository treats the model strictly as a systems benchmark target and claims no safety/refusal metrics.
