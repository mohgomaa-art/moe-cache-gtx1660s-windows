"""Archive scrubbed non-refusal Session 1 raw logs from D:\\llm\\logs into benchmarks/raw/prior_*."""
from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = REPO_ROOT / "benchmarks" / "raw"
DEFAULT_LLM_LOGS = Path(os.environ.get("LOCAL_LLM_ROOT", r"D:\llm")) / "logs"


def scrub_text(text: str) -> str:
    text = re.sub(r"[A-Za-z]:\\Users\\[^\\\s\"']+", r"C:\\Users\\REDACTED", text)
    text = re.sub(r"\\\\[A-Za-z0-9._-]+\\", r"\\\\HOST\\", text)
    return text


def archive(llm_logs: Path = DEFAULT_LLM_LOGS) -> None:
    mapping = [
        (llm_logs / "bench_sweep_20261215_003227.txt", RAW_ROOT / "prior_bench_sweep_48_30" / "run-1" / "bench_sweep_stdout.txt"),
        (llm_logs / "bench_sweep_20261215_004148.txt", RAW_ROOT / "prior_bench_sweep_28_24" / "run-1" / "bench_sweep_stdout.txt"),
        (llm_logs / "phase1_cpumoe_stderr.log", RAW_ROOT / "prior_server_cpu_moe_8k" / "run-1" / "server_stderr.log"),
        (llm_logs / "phase2_ncmoe32_stderr.log", RAW_ROOT / "prior_server_ncmoe_32_8k" / "run-1" / "server_stderr.log"),
        (llm_logs / "phase3_cache1536_s95_stderr.log", RAW_ROOT / "prior_server_cache_1536_8k" / "run-1" / "server_stderr.log"),
        (llm_logs / "phase3_cache3584_s95_stderr.log", RAW_ROOT / "prior_server_cache_3584_8k" / "run-1" / "server_stderr.log"),
        (llm_logs / "final_launcher_stderr.log", RAW_ROOT / "prior_server_cache_3584_8k" / "run-2" / "server_stderr.log"),
        (llm_logs / "final_launcher_stdout.log", RAW_ROOT / "prior_server_cache_3584_8k" / "run-2" / "launcher_stdout.log"),
        (llm_logs / "quality_results.json", RAW_ROOT / "prior_server_cache_3584_8k" / "run-2" / "responses.json"),
        (llm_logs / "phase3_ctx16k_c3072_s95_stderr.log", RAW_ROOT / "prior_server_cache_3072_16k" / "run-1" / "server_stderr.log"),
    ]
    for src, dst in mapping:
        if not src.exists():
            raise FileNotFoundError(src)
        dst.parent.mkdir(parents=True, exist_ok=True)
        txt = scrub_text(src.read_text(encoding="utf-8", errors="replace"))
        dst.write_text(txt, encoding="utf-8")
        digest = hashlib.sha256(dst.read_bytes()).hexdigest()[:16]
        print(f"ARCHIVED {dst.relative_to(RAW_ROOT)} ({dst.stat().st_size} B, sha256:{digest}...)")


if __name__ == "__main__":
    archive()
