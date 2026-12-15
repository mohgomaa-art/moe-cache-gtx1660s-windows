"""Archive scrubbed Session 3 optimization raw logs from D:\\llm\\logs into benchmarks/raw/opt_*."""
from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = REPO_ROOT / "benchmarks" / "raw"
DEFAULT_LLM_LOGS = Path(os.environ.get("LOCAL_LLM_ROOT", r"D:\llm")) / "logs"


def scrub_text(text: str) -> str:
    text = re.sub(r"[A-Za-z]:\\Users\\[^\\\s\"']+", r"C:\\Users\\REDACTED", text)
    text = re.sub(r"\\\\[A-Za-z0-9._-]+\\", r"\\\\HOST\\", text)
    return text


RUN_SPECS: list[dict[str, Any]] = [
    {
        "config": "opt_8k_q8q8_ref",
        "src_log": "opt_bench_8k_q8q8_ref.log",
        "group": "lv3_128_128",
        "phase_label": "before_diagnostic",
        "context": 8192,
        "kv_type": "q8_0/q8_0",
        "cache_mib": 3584,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "unset",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 27.21,
        "free_ram_gb": 1.56,
        "commit_used_gb": 22.81,
        "vram_used_mib": 5443,
        "vram_free_mib": 524,
    },
    {
        "config": "opt_32k_q5q4_s95",
        "src_log": "opt_bench_32k_q5q4_s95.log",
        "group": "lv3_128_128",
        "phase_label": "rejected_ablation",
        "context": 32768,
        "kv_type": "q5_0/q4_0",
        "cache_mib": 3072,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "unset",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 37.98,
        "free_ram_gb": 1.07,
        "commit_used_gb": 22.82,
        "vram_used_mib": 5468,
        "vram_free_mib": 499,
    },
    {
        "config": "opt_32k_iq4nl_s95",
        "src_log": "opt_bench_32k_iq4nl_s95.log",
        "group": "lv3_128_128",
        "phase_label": "rejected_ablation",
        "context": 32768,
        "kv_type": "iq4_nl/iq4_nl",
        "cache_mib": 3072,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "unset",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": None,
        "free_ram_gb": None,
        "commit_used_gb": None,
        "vram_used_mib": None,
        "vram_free_mib": None,
    },
    {
        "config": "opt_32k_q4q4_s95_auto_dio",
        "src_log": "opt_bench_32k_q4q4_s95_mmap.log",
        "group": "lv4_160_120",
        "phase_label": "before",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 3072,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "unset",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 21.61,
        "free_ram_gb": 0.42,
        "commit_used_gb": 26.0,
        "vram_used_mib": 5798,
        "vram_free_mib": 169,
    },
    {
        "config": "opt_32k_q4q4_s95_dio1",
        "src_log": "opt_bench_32k_q4q4_s95_dio1.log",
        "group": "lv4_160_120",
        "phase_label": "before",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 3072,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "1",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 40.01,
        "free_ram_gb": 0.89,
        "commit_used_gb": 24.24,
        "vram_used_mib": 5597,
        "vram_free_mib": 370,
    },
    {
        "config": "opt_dio0_pin_32k_q4q4",
        "src_log": "opt_bench_dio0_pin_32k_q4q4.log",
        "group": "lv4_160_120",
        "phase_label": "after",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2560,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 13.74,
        "free_ram_gb": 0.76,
        "commit_used_gb": 23.69,
        "vram_used_mib": 5038,
        "vram_free_mib": 929,
    },
    {
        "config": "opt_dio0_noreg_32k_q4q4",
        "src_log": "opt_bench_dio0_noreg_32k_q4q4.log",
        "group": "lv4_160_120",
        "phase_label": "after_low_ram",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2560,
        "cpu_share": 0.95,
        "load_mode": "mmap",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 8.32,
        "free_ram_gb": 1.07,
        "commit_used_gb": 19.54,
        "vram_used_mib": 5081,
        "vram_free_mib": 886,
    },
    {
        "config": "opt_dio0_s00_32k_q4q4",
        "src_log": "opt_bench_dio0_s00_32k_q4q4.log",
        "group": "lv4_160_120",
        "phase_label": "rejected_ablation",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2560,
        "cpu_share": 0.0,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 52.46,
        "free_ram_gb": 0.44,
        "commit_used_gb": 23.3,
        "vram_used_mib": 4994,
        "vram_free_mib": 973,
    },
    {
        "config": "opt_dio0_pin_32k_q8q8",
        "src_log": "opt_bench_dio0_pin_32k_q8q8.log",
        "group": "lv4_160_120",
        "phase_label": "after",
        "context": 32768,
        "kv_type": "q8_0/q8_0",
        "cache_mib": 2560,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 19.12,
        "free_ram_gb": 0.52,
        "commit_used_gb": 24.16,
        "vram_used_mib": 5762,
        "vram_free_mib": 205,
    },
    {
        "config": "opt_dio0_pin_64k_q4q4",
        "src_log": "opt_bench_dio0_pin_64k_q4q4.log",
        "group": "lv4_160_120",
        "phase_label": "after",
        "context": 65536,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2048,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 18.68,
        "free_ram_gb": 0.52,
        "commit_used_gb": 23.85,
        "vram_used_mib": 5406,
        "vram_free_mib": 561,
    },
    {
        "config": "opt_dio0_32k_q4q4_fastflags",
        "src_log": "opt_bench_dio0_32k_q4q4_fastflags.log",
        "group": "lv4_160_120",
        "phase_label": "after_default",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2560,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "1024/512",
        "threads_tb": "6/12",
        "load_s": 18.32,
        "free_ram_gb": 0.57,
        "commit_used_gb": 23.4,
        "vram_used_mib": 4959,
        "vram_free_mib": 1008,
    },
    {
        "config": "opt_dio0_32k_q4q4_ngram_reuse",
        "src_log": "opt_bench_dio0_32k_q4q4_ngram_reuse.log",
        "group": "lv4_160_120",
        "phase_label": "rejected_ablation",
        "context": 32768,
        "kv_type": "q4_0/q4_0",
        "cache_mib": 2560,
        "cpu_share": 0.95,
        "load_mode": "auto",
        "direct_io_env": "0",
        "batch_ubatch": "512/256",
        "threads_tb": "6/6",
        "load_s": 71.15,
        "free_ram_gb": 0.47,
        "commit_used_gb": 23.68,
        "vram_used_mib": 5080,
        "vram_free_mib": 887,
    },
]


def archive(llm_logs: Path = DEFAULT_LLM_LOGS) -> None:
    for spec in RUN_SPECS:
        src = llm_logs / spec["src_log"]
        if not src.exists():
            raise FileNotFoundError(src)
        run_dir = RAW_ROOT / spec["config"] / "run-1"
        run_dir.mkdir(parents=True, exist_ok=True)
        dst_log = run_dir / "server_stderr.log"
        dst_meta = run_dir / "metrics.json"
        txt = scrub_text(src.read_text(encoding="utf-8", errors="replace"))
        dst_log.write_text(txt, encoding="utf-8")
        meta = {k: v for k, v in spec.items() if k != "src_log"}
        dst_meta.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        digest = hashlib.sha256(dst_log.read_bytes()).hexdigest()[:12]
        print(f"ARCHIVED {spec['config']}/run-1 ({dst_log.stat().st_size} B, sha256:{digest}...)")

    # Also archive scrubbed live UI cancellation E2E log (post-optimization verification evidence)
    ui_src = llm_logs / "ui_llama_server.log"
    if ui_src.exists():
        ui_dir = RAW_ROOT / "opt_ui_cancel_32k_q4" / "run-1"
        ui_dir.mkdir(parents=True, exist_ok=True)
        ui_dst = ui_dir / "server_stderr.log"
        ui_dst.write_text(scrub_text(ui_src.read_text(encoding="utf-8", errors="replace")), encoding="utf-8")
        print(f"ARCHIVED opt_ui_cancel_32k_q4/run-1 ({ui_dst.stat().st_size} B)")


if __name__ == "__main__":
    archive()
