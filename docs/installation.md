# Installation and Third-Party Dependencies

Model weights, CUDA libraries, and `llama.cpp` binaries are **not** stored in this repository (`D:\llm\` work directory only). Verify checksums after downloading upstream artifacts.

## 1. Upstream Software Links (Checksums & Licenses)

1. **`llama.cpp` Windows CUDA build (`b13269`, MIT License):**
   - Upstream repository: `https://github.com/ggml-org/llama.cpp`
   - Release binary archive used (`D:\llm\bin\`): `llama-b13269-bin-win-cuda-12.4-x64.zip` (`410,465,320` bytes) + matching CUDA 12.4 runtime zip (`391,443,627` bytes).
   - Required files in `D:\llm\bin\`: `llama-server.exe`, `llama-bench.exe`, `ggml-cuda.dll`, `ggml-cpu-icelake.dll`, `cublas64_12.dll`, `cublasLt64_12.dll`, `cudart64_12.dll`.
2. **Model weight file (`Apache-2.0`, third-party abliterated derivative):**
   - Hugging Face repository: `https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF`
   - Target filename: `D:\llm\models\Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf`
   - Verified size: `11,849,327,552` bytes
   - Verified SHA-256: `2e1f167d6c038ed2b0edc03c9740190a07955a19ea580cd410d4858bfe82c84e`

## 2. Repository Environment (Processing & Figure Generation Only)

```powershell
# Python 3.12+ (data extraction and tests)
python -m pip install pytest numpy

# Node.js 20+ (TSX -> SVG/PNG deterministic figure generation)
npm ci
```

All fonts (`Inter` 4.1 and `JetBrains Mono`) are already bundled under `figures/src/fonts/` with their SIL OFL 1.1 texts.
