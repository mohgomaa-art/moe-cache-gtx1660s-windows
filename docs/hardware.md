# Test Workstation Hardware and Software Profile

All hardware identifiers originate from `benchmarks/raw/system_profile.json` and `benchmarks/processed/system_facts.json`.

<!-- BEGIN GENERATED: HARDWARE_SPEC -->
- **CPU:** Intel Core i5-11400F (6 cores / 12 threads; `AVX2, AVX512F, ggml-cpu-icelake.dll`)
- **Motherboard & System RAM:** ASUS PRIME H510M-E, 2x8 GB DDR4-3200 dual channel (`Lexar LD4AU008G-3200ST`, `15.84 GiB` OS-usable / `16 GB` nominal)
- **GPU:** NVIDIA GeForce GTX 1660 SUPER (`Turing TU116 (CC 7.5, no tensor cores)`, `6144 MiB` dedicated VRAM / `6143 MiB` CUDA, `PCIe 3.0 x16`)
- **Storage:** `D: SATA SSD` (working directory `D:\llm\`)
- **Software:** `Windows 11`, NVIDIA driver `610.88`, `llama.cpp` `b13269` (`467be7e23`, `win-cuda-12.4-x64`)
- **Weight File (link + digest only):** `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf` (`11,849,327,552` bytes, SHA-256 `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e`)
<!-- END GENERATED: HARDWARE_SPEC -->

## Architectural Implications (`SOURCE-DOC` & `DERIVED`)

- **Bandwidth ceiling (`DERIVED`):** Dual-channel DDR4-3200 peaks at ~51.2 GB/s theoretical host bandwidth, whereas GDDR6 on GTX 1660 SUPER reaches ~336 GB/s. Moving frequently selected experts from DDR4 to dedicated GDDR6 (`--moe-cache-mib`) shifts token decode off CPU DDR4 reads.
- **No Tensor Cores (`SOURCE-DOC` / stderr verified):** TU116 (`compute capability 7.5` without tensor cores) triggers `llama.cpp`'s startup advisory recommending MMQ kernels. Prebuilt upstream `b13269` binaries ran unmodified.
- **Windows WDDM pinning behavior (`MEASURED` log line):** At `-lv 4`, `llama-server` requests `pin: pinning 4014.73 MiB of mmap'd weights in place` (matching `RAM/2 - 4 GiB = (15.84/2 - 4)*1024 = 4014.08 MiB` to `0.02%`) and logs `pin: pinned 3969.00 of 10584.00 MiB of mmap'd weights` (`-1.14%` below request), matching upstream `docs/moe-cache.md` notes on Windows memory pinning limits.
