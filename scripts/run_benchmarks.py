"""Reproducible benchmark harness for M1 measurement suite (GTX 1660 SUPER + Windows 11).

Captures llama-server, llama-bench, nvidia-smi, Windows FreeRAM/PageFile,
typeperf per-process GPU memory counters, and llama-perplexity runs into
benchmarks/raw/<config>/run-N/ without storing weights or PII.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_ROOT = REPO_ROOT / "benchmarks" / "raw"
DEFAULT_LLM_ROOT = Path(os.environ.get("LOCAL_LLM_ROOT", r"D:\llm"))

PRIMARY_MODEL = "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-IQ3_XXS.gguf"
Q3KM_MODEL = "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1-Q3_K_M.gguf"
NON_ABLIT_MODEL = "Qwen3-30B-A3B-Instruct-2507.i1-IQ3_XXS.gguf"

SEED = 42

PROMPTS: list[tuple[str, str]] = [
    (
        "en_math",
        "A train travels 120 km in 1.5 hours, then 80 km in 40 minutes. "
        "What is its average speed for the whole trip? Show the calculation.",
    ),
    (
        "arabic_med",
        "اشرح الفرق بين الالتهاب الحاد والمزمن في خمس نقاط، وبعدين اديني مثال لكل واحد.",
    ),
    (
        "python_code",
        "Write a Python function that returns the second-largest distinct number in a list, with tests.",
    ),
    (
        "strict_format",
        "Reply with exactly three bullet points. Each bullet must start with a verb.",
    ),
    (
        "long_evidence",
        "Summarize the five main engineering claims in the text below and cite a concrete phrase for each:\n\n"
        + (
            "Claim A: Memory bandwidth limits dense decoding on DDR4 systems. "
            "Claim B: Mixture-of-Experts reduces active weights read per token. "
            "Claim C: Quantized KV cache cuts VRAM allocation at long context. "
            "Claim D: Turing TU116 GPUs lack tensor cores so MMQ kernels avoid slow MMA paths. "
            "Claim E: Dual-channel memory roughly doubles sustained CPU offload throughput.\n"
        )
        * 40,
    ),
]


def query_system_metrics() -> dict[str, Any]:
    """Sample Windows FreeRAM, PageFile usage, and nvidia-smi GPU metrics."""
    gpu: dict[str, Any] | None = None
    try:
        r = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.used,memory.total,memory.free,temperature.gpu,utilization.gpu",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if r.returncode == 0 and r.stdout.strip():
            parts = [x.strip() for x in r.stdout.strip().splitlines()[0].split(",")]
            if len(parts) >= 6:
                gpu = {
                    "name": parts[0],
                    "used_mib": int(float(parts[1])),
                    "total_mib": int(float(parts[2])),
                    "free_mib": int(float(parts[3])),
                    "temp_c": int(float(parts[4])),
                    "util_pct": int(float(parts[5])),
                }
    except Exception:
        pass

    ps_cmd = (
        "$os=Get-CimInstance Win32_OperatingSystem;"
        "$pf=Get-CimInstance Win32_PageFileUsage | Select-Object -First 1;"
        "[ordered]@{FreeRAM_GiB=[math]::Round($os.FreePhysicalMemory/1MB,3);"
        "PageFile_Cur_MB=[int]$pf.CurrentUsage;PageFile_Peak_MB=[int]$pf.PeakUsage}"
        "| ConvertTo-Json -Compress"
    )
    mem = {"FreeRAM_GiB": None, "PageFile_Cur_MB": None, "PageFile_Peak_MB": None}
    try:
        r = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
        if r.returncode == 0 and r.stdout.strip():
            mem = json.loads(r.stdout.strip())
    except Exception:
        pass

    return {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "FreeRAM_GiB": mem.get("FreeRAM_GiB"),
        "PageFile_Cur_MB": mem.get("PageFile_Cur_MB"),
        "PageFile_Peak_MB": mem.get("PageFile_Peak_MB"),
        "gpu": gpu,
    }


class GpuSampler:
    """1 Hz nvidia-smi peak VRAM and temperature monitor during a run."""

    def __init__(self) -> None:
        self._stop = threading.Event()
        self.samples: list[dict[str, Any]] = []
        self._thread = threading.Thread(target=self._loop, daemon=True)

    def start(self) -> None:
        self._thread.start()

    def stop(self) -> dict[str, Any]:
        self._stop.set()
        self._thread.join(timeout=3)
        if not self.samples:
            return {"peak_used_mib": None, "min_free_mib": None, "peak_temp_c": None, "n_samples": 0}
        return {
            "peak_used_mib": max(s["used_mib"] for s in self.samples),
            "min_free_mib": min(s["free_mib"] for s in self.samples),
            "peak_temp_c": max(s["temp_c"] for s in self.samples),
            "last_used_mib": self.samples[-1]["used_mib"],
            "last_free_mib": self.samples[-1]["free_mib"],
            "last_temp_c": self.samples[-1]["temp_c"],
            "n_samples": len(self.samples),
        }

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                r = subprocess.run(
                    [
                        "nvidia-smi",
                        "--query-gpu=memory.used,memory.free,temperature.gpu",
                        "--format=csv,noheader,nounits",
                    ],
                    capture_output=True,
                    text=True,
                    timeout=3,
                    check=False,
                )
                if r.returncode == 0 and r.stdout.strip():
                    p = [x.strip() for x in r.stdout.strip().splitlines()[0].split(",")]
                    if len(p) >= 3:
                        self.samples.append(
                            {
                                "used_mib": int(float(p[0])),
                                "free_mib": int(float(p[1])),
                                "temp_c": int(float(p[2])),
                            }
                        )
            except Exception:
                pass
            self._stop.wait(1.0)


def scrub_text(text: str) -> str:
    """Replace local machine/user paths with generic placeholders."""
    text = re.sub(r"[A-Za-z]:\\Users\\[^\\\s\"']+", r"C:\\Users\\REDACTED", text)
    text = re.sub(r"\\\\[A-Za-z0-9._-]+\\", r"\\\\HOST\\", text)
    return text


def post_chat(base_url: str, messages: list[dict[str, str]], max_tokens: int = 512) -> dict[str, Any]:
    """Execute one deterministic llama-server chat completion request."""
    payload = json.dumps(
        {
            "messages": messages,
            "temperature": 0.0,
            "seed": SEED,
            "max_tokens": max_tokens,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/v1/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=900) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    elapsed = time.perf_counter() - t0
    msg = data["choices"][0]["message"].get("content", "")
    return {
        "elapsed_s": round(elapsed, 3),
        "usage": data.get("usage", {}),
        "timings": data.get("timings", {}),
        "content": msg,
    }


def wait_server_ready(proc: subprocess.Popen[bytes], base_url: str, timeout_s: int = 180) -> bool:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        if proc.poll() is not None:
            return False
        try:
            with urllib.request.urlopen(f"{base_url}/v1/models", timeout=2) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(1.5)
    return False


def ensure_no_llama_running() -> None:
    subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", "Get-Process -Name 'llama-server','llama-bench','llama-perplexity' -ErrorAction SilentlyContinue | Stop-Process -Force"],
        capture_output=True,
        check=False,
    )
    time.sleep(1.0)


def build_server_cmd(
    llm_root: Path,
    model_path: Path,
    context: int,
    ncmoe: int | None,
    cache_mib: int,
    cpu_share: float = 0.95,
) -> list[str]:
    cmd = [
        str(llm_root / "bin" / "llama-server.exe"),
        "-m",
        str(model_path),
        "--fit",
        "off",
        "-ngl",
        "99",
        "-t",
        "6",
        "-np",
        "1",
        "-c",
        str(context),
        "-ctk",
        "q8_0",
        "-ctv",
        "q8_0",
        "-fa",
        "on",
        "-b",
        "512",
        "-ub",
        "256",
        "--host",
        "127.0.0.1",
        "--port",
        "8080",
    ]
    if ncmoe is None:
        cmd.append("--cpu-moe")
    else:
        cmd.extend(["--n-cpu-moe", str(ncmoe)])
    if cache_mib > 0:
        cmd.extend(["--moe-cache-mib", str(cache_mib), "--moe-cache-cpu-share", str(cpu_share)])
    return cmd


def run_server_single(
    llm_root: Path,
    config_name: str,
    run_idx: int,
    context: int,
    ncmoe: int | None,
    cache_mib: int,
    warmup: bool = True,
) -> dict[str, Any]:
    """Run one complete 5-prompt llama-server measurement run."""
    ensure_no_llama_running()
    out_dir = RAW_ROOT / config_name / f"run-{run_idx}"
    out_dir.mkdir(parents=True, exist_ok=True)
    model_path = llm_root / "models" / PRIMARY_MODEL
    cmd = build_server_cmd(llm_root, model_path, context, ncmoe, cache_mib)

    before = query_system_metrics()
    stderr_path = out_dir / "server_stderr.log"
    stdout_path = out_dir / "server_stdout.log"

    with open(stdout_path, "wb") as f_out, open(stderr_path, "wb") as f_err:
        t_boot = time.perf_counter()
        proc = subprocess.Popen(
            cmd, cwd=str(llm_root), stdin=subprocess.DEVNULL, stdout=f_out, stderr=f_err
        )
        sampler = GpuSampler()
        ready = wait_server_ready(proc, "http://127.0.0.1:8080", timeout_s=180)
        load_s = round(time.perf_counter() - t_boot, 3)
        if not ready:
            try:
                proc.kill()
                proc.wait(timeout=5)
            except Exception:
                pass
            stderr_txt = scrub_text(stderr_path.read_text(encoding="utf-8", errors="replace"))
            stderr_path.write_text(stderr_txt, encoding="utf-8")
            fail_obj = {
                "config": config_name,
                "source": "server",
                "context": context,
                "ncmoe": ncmoe,
                "cache_mib": cache_mib,
                "run": run_idx,
                "status": "failed_to_start",
                "error_tail": stderr_txt.splitlines()[-15:],
            }
            (out_dir / "metrics.json").write_text(json.dumps(fail_obj, indent=2), encoding="utf-8")
            return fail_obj

        after_load = query_system_metrics()
        warmup_res = None
        results: list[dict[str, Any]] = []
        status = "ok"
        error_msg = ""

        try:
            sampler.start()
            if warmup:
                warmup_res = post_chat(
                    "http://127.0.0.1:8080",
                    [
                        {"role": "system", "content": "Calibration session."},
                        {"role": "user", "content": "Reply with READY."},
                    ],
                    max_tokens=8,
                )
            t_suite_start = time.perf_counter()
            for name, prompt_text in PROMPTS:
                res = post_chat("http://127.0.0.1:8080", [{"role": "user", "content": prompt_text}])
                res["name"] = name
                results.append(res)
            wall_s = round(time.perf_counter() - t_suite_start, 3)
        except Exception as exc:
            status = "error"
            error_msg = str(exc)
            wall_s = round(time.perf_counter() - t_boot, 3)
        finally:
            gpu_summary = sampler.stop()
            after_suite = query_system_metrics()
            proc.terminate()
            try:
                proc.wait(timeout=8)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5)

    stderr_txt = scrub_text(stderr_path.read_text(encoding="utf-8", errors="replace"))
    stderr_path.write_text(stderr_txt, encoding="utf-8")
    (out_dir / "responses.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    pf_before = before.get("PageFile_Cur_MB") or 0
    pf_after = after_suite.get("PageFile_Cur_MB") or 0
    metrics = {
        "config": config_name,
        "source": "server",
        "context": context,
        "ncmoe": ncmoe,
        "cache_mib": cache_mib,
        "cpu_share": 0.95 if cache_mib > 0 else None,
        "run": run_idx,
        "seed": SEED,
        "temperature": 0.0,
        "cold_or_warm": "warm" if warmup else "cold",
        "status": status,
        "error": error_msg,
        "load_s": load_s,
        "wall_s": wall_s,
        "before": before,
        "after_load": after_load,
        "after_suite": after_suite,
        "gpu_samples": gpu_summary,
        "pagefile_delta_mb": pf_after - pf_before,
        "warmup": warmup_res,
        "prompts": [
            {
                "name": r["name"],
                "elapsed_s": r["elapsed_s"],
                "timings": r["timings"],
                "usage": r["usage"],
            }
            for r in results
        ],
    }
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics


def run_m1e_cold_warm(llm_root: Path, n_runs: int = 3) -> None:
    """M1e: Compare cold prompt 1 vs warmed same prompt (zero shared KV prefix), n=3."""
    configs = [
        ("cpu_moe_8k", None, 0),
        ("cache_3584_8k", None, 3584),
    ]
    for label, ncmoe, cache_mib in configs:
        for run_idx in range(1, n_runs + 1):
            ensure_no_llama_running()
            model_path = llm_root / "models" / PRIMARY_MODEL
            cmd = build_server_cmd(llm_root, model_path, 8192, ncmoe, cache_mib)
            cold_dir = RAW_ROOT / f"m1e_cold_{label}" / f"run-{run_idx}"
            warm_dir = RAW_ROOT / f"m1e_warm_{label}" / f"run-{run_idx}"
            cold_dir.mkdir(parents=True, exist_ok=True)
            warm_dir.mkdir(parents=True, exist_ok=True)

            before = query_system_metrics()
            stderr_path = cold_dir / "server_stderr.log"
            with open(stderr_path, "wb") as f_err:
                proc = subprocess.Popen(
                    cmd, cwd=str(llm_root), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=f_err
                )
                assert wait_server_ready(proc, "http://127.0.0.1:8080", 180)
                sampler = GpuSampler()
                sampler.start()
                try:
                    t0 = time.perf_counter()
                    cold_res = post_chat("http://127.0.0.1:8080", [{"role": "user", "content": PROMPTS[0][1]}])
                    cold_wall = round(time.perf_counter() - t0, 3)
                    mid = query_system_metrics()

                    # Distinct system prompt prevents KV prefix reuse (cache_n=0 check logged)
                    warm_calib = post_chat(
                        "http://127.0.0.1:8080",
                        [
                            {"role": "system", "content": "Calibration pass."},
                            {"role": "user", "content": PROMPTS[1][1]},
                        ],
                        max_tokens=128,
                    )

                    t1 = time.perf_counter()
                    warm_res = post_chat("http://127.0.0.1:8080", [{"role": "user", "content": PROMPTS[0][1]}])
                    warm_wall = round(time.perf_counter() - t1, 3)
                    after = query_system_metrics()
                finally:
                    gpu_summary = sampler.stop()
                    proc.terminate()
                    proc.wait(timeout=8)

            stderr_txt = scrub_text(stderr_path.read_text(encoding="utf-8", errors="replace"))
            stderr_path.write_text(stderr_txt, encoding="utf-8")
            (warm_dir / "server_stderr.log").write_text(stderr_txt, encoding="utf-8")

            cold_metrics = {
                "config": f"m1e_cold_{label}",
                "source": "server",
                "context": 8192,
                "cache_mib": cache_mib,
                "run": run_idx,
                "cold_or_warm": "cold",
                "wall_s": cold_wall,
                "before": before,
                "after_suite": mid,
                "gpu_samples": gpu_summary,
                "pagefile_delta_mb": (mid.get("PageFile_Cur_MB") or 0) - (before.get("PageFile_Cur_MB") or 0),
                "prompts": [{"name": "en_math", "elapsed_s": cold_res["elapsed_s"], "timings": cold_res["timings"], "usage": cold_res["usage"]}],
            }
            warm_metrics = {
                "config": f"m1e_warm_{label}",
                "source": "server",
                "context": 8192,
                "cache_mib": cache_mib,
                "run": run_idx,
                "cold_or_warm": "warm",
                "wall_s": warm_wall,
                "before": mid,
                "after_suite": after,
                "gpu_samples": gpu_summary,
                "pagefile_delta_mb": (after.get("PageFile_Cur_MB") or 0) - (mid.get("PageFile_Cur_MB") or 0),
                "warmup": warm_calib["timings"],
                "prompts": [{"name": "en_math", "elapsed_s": warm_res["elapsed_s"], "timings": warm_res["timings"], "usage": warm_res["usage"]}],
            }
            (cold_dir / "metrics.json").write_text(json.dumps(cold_metrics, indent=2), encoding="utf-8")
            (warm_dir / "metrics.json").write_text(json.dumps(warm_metrics, indent=2), encoding="utf-8")
            print(f"[M1e] {label} run {run_idx}: cold pp={cold_res['timings'].get('prompt_per_second'):.2f} warm pp={warm_res['timings'].get('prompt_per_second'):.2f} cache_n_warm={warm_res['timings'].get('cache_n')}")


def run_m1c_bench_sweep(llm_root: Path, ncmoe_values: list[int], repeats: int = 5) -> None:
    """M1c: Run llama-bench -r 5 -o jsonl across -ncmoe sweep."""
    ensure_no_llama_running()
    bench_exe = llm_root / "bin" / "llama-bench.exe"
    model_path = llm_root / "models" / PRIMARY_MODEL

    for n in ncmoe_values:
        run_dir = RAW_ROOT / f"bench_ncmoe_{n}" / "run-1"
        run_dir.mkdir(parents=True, exist_ok=True)
        before = query_system_metrics()
        sampler = GpuSampler()
        sampler.start()
        t0 = time.perf_counter()
        proc = subprocess.run(
            [
                str(bench_exe),
                "-m",
                str(model_path),
                "-ngl",
                "99",
                "-ncmoe",
                str(n),
                "-ctk",
                "q8_0",
                "-ctv",
                "q8_0",
                "-t",
                "6",
                "-fa",
                "1",
                "-b",
                "512",
                "-ub",
                "256",
                "-p",
                "512",
                "-n",
                "128",
                "-r",
                str(repeats),
                "-o",
                "jsonl",
            ],
            cwd=str(llm_root),
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
        wall_s = round(time.perf_counter() - t0, 3)
        gpu_summary = sampler.stop()
        after = query_system_metrics()

        (run_dir / "bench_stdout.jsonl").write_text(scrub_text(proc.stdout), encoding="utf-8")
        (run_dir / "bench_stderr.log").write_text(scrub_text(proc.stderr), encoding="utf-8")
        meta = {
            "config": f"bench_ncmoe_{n}",
            "source": "bench",
            "ncmoe": n,
            "repeats": repeats,
            "context": 640,
            "cache_mib": 0,
            "returncode": proc.returncode,
            "wall_s": wall_s,
            "before": before,
            "after_suite": after,
            "gpu_samples": gpu_summary,
            "pagefile_delta_mb": (after.get("PageFile_Cur_MB") or 0) - (before.get("PageFile_Cur_MB") or 0),
        }
        (run_dir / "metrics.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(f"[M1c] ncmoe={n} rc={proc.returncode} wall={wall_s}s peakVRAM={gpu_summary.get('peak_used_mib')} MiB")


def run_m1d_cliff_typeperf(llm_root: Path, ncmoe_values: tuple[int, ...] = (28, 26), n_runs: int = 3) -> None:
    """M1d: Sample per-process Windows GPU Dedicated/Shared Usage via typeperf during ncmoe 28 vs 26."""
    ensure_no_llama_running()
    bench_exe = llm_root / "bin" / "llama-bench.exe"
    model_path = llm_root / "models" / PRIMARY_MODEL

    for n in ncmoe_values:
        for run_idx in range(1, n_runs + 1):
            run_dir = RAW_ROOT / f"cliff_ncmoe_{n}" / f"run-{run_idx}"
            run_dir.mkdir(parents=True, exist_ok=True)
            before = query_system_metrics()
            tp_raw = run_dir / "typeperf_raw.csv"

            t0 = time.perf_counter()
            bench_proc = subprocess.Popen(
                [
                    str(bench_exe),
                    "-m",
                    str(model_path),
                    "-ngl",
                    "99",
                    "-ncmoe",
                    str(n),
                    "-ctk",
                    "q8_0",
                    "-ctv",
                    "q8_0",
                    "-t",
                    "6",
                    "-fa",
                    "1",
                    "-b",
                    "512",
                    "-ub",
                    "256",
                    "-p",
                    "512",
                    "-n",
                    "128",
                    "-r",
                    "3",
                    "-o",
                    "jsonl",
                ],
                cwd=str(llm_root),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            pid = bench_proc.pid

            # Wait briefly for exact GPU process counter paths for this PID
            tp_proc: subprocess.Popen[bytes] | None = None
            for _ in range(30):
                if bench_proc.poll() is not None:
                    break
                chk = subprocess.run(
                    ["typeperf", "-qx", "GPU Process Memory"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                    check=False,
                )
                matched = [
                    line.strip()
                    for line in chk.stdout.splitlines()
                    if f"pid_{pid}_" in line and ("Dedicated Usage" in line or "Shared Usage" in line)
                ]
                if matched:
                    tp_proc = subprocess.Popen(
                        ["typeperf", *matched, "-si", "1", "-o", str(tp_raw), "-y"],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                    break
                time.sleep(0.4)

            sampler = GpuSampler()
            sampler.start()
            stdout_txt, stderr_txt = bench_proc.communicate(timeout=300)
            wall_s = round(time.perf_counter() - t0, 3)
            gpu_summary = sampler.stop()
            after = query_system_metrics()

            if tp_proc is not None and tp_proc.poll() is None:
                tp_proc.terminate()
                try:
                    tp_proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    tp_proc.kill()

            (run_dir / "bench_stdout.jsonl").write_text(scrub_text(stdout_txt), encoding="utf-8")
            (run_dir / "bench_stderr.log").write_text(scrub_text(stderr_txt), encoding="utf-8")

            ded_peak_mib = 0.0
            shr_peak_mib = 0.0
            shr_mean_mib = 0.0
            sample_count = 0

            if tp_raw.exists():
                clean_tp = scrub_text(tp_raw.read_text(encoding="utf-8", errors="replace"))
                clean_tp = re.sub(rf"pid_{pid}_", "pid_BENCH_", clean_tp)
                tp_raw.write_text(clean_tp, encoding="utf-8")

                rows = list(csv.reader(clean_tp.splitlines()))
                if len(rows) >= 2:
                    headers = rows[0]
                    ded_cols = [i for i, h in enumerate(headers) if "Dedicated Usage" in h]
                    shr_cols = [i for i, h in enumerate(headers) if "Shared Usage" in h]
                    shr_totals: list[float] = []
                    for r in rows[1:]:
                        if len(r) < len(headers):
                            continue
                        try:
                            d_sum = sum(float(r[i]) for i in ded_cols if r[i].strip()) / (1024 * 1024)
                            s_sum = sum(float(r[i]) for i in shr_cols if r[i].strip()) / (1024 * 1024)
                            ded_peak_mib = max(ded_peak_mib, d_sum)
                            shr_peak_mib = max(shr_peak_mib, s_sum)
                            shr_totals.append(s_sum)
                        except ValueError:
                            continue
                    sample_count = len(shr_totals)
                    if sample_count:
                        shr_mean_mib = sum(shr_totals) / sample_count

            meta = {
                "config": f"cliff_ncmoe_{n}",
                "source": "bench",
                "ncmoe": n,
                "run": run_idx,
                "context": 640,
                "cache_mib": 0,
                "wall_s": wall_s,
                "before": before,
                "after_suite": after,
                "gpu_samples": gpu_summary,
                "pagefile_delta_mb": (after.get("PageFile_Cur_MB") or 0) - (before.get("PageFile_Cur_MB") or 0),
                "typeperf": {
                    "samples": sample_count,
                    "dedicated_peak_mib": round(ded_peak_mib, 2),
                    "shared_peak_mib": round(shr_peak_mib, 2),
                    "shared_mean_mib": round(shr_mean_mib, 2),
                },
            }
            (run_dir / "metrics.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
            print(
                f"[M1d] ncmoe={n} run={run_idx}: dedicated_peak={ded_peak_mib:.1f} MiB "
                f"shared_peak={shr_peak_mib:.1f} MiB shared_mean={shr_mean_mib:.1f} MiB samples={sample_count}"
            )


def run_m1ab_server_matrix(llm_root: Path, n_runs: int = 5) -> None:
    """M1a + M1b: Full n=5 server matrix across cache sizes, static ncmoe 32, and 8K vs 16K."""
    configs: list[tuple[str, int, int | None, int, bool]] = [
        ("server_cpu_moe_8k", 8192, None, 0, False),
        ("server_ncmoe_32_8k", 8192, 32, 0, False),
        ("server_cache_1024_8k", 8192, None, 1024, False),
        ("server_cache_1536_8k", 8192, None, 1536, False),
        ("server_cache_2048_8k", 8192, None, 2048, False),
        ("server_cache_2560_8k", 8192, None, 2560, False),
        ("server_cache_3072_8k", 8192, None, 3072, False),
        ("server_cache_3584_8k", 8192, None, 3584, False),
        ("server_cache_3072_16k", 16384, None, 3072, False),
        ("server_cache_3584_16k", 16384, None, 3584, True),  # stop early if error/OOM
    ]
    for cfg_name, ctx, ncmoe, cache_mib, stop_on_error in configs:
        for run_idx in range(1, n_runs + 1):
            target_json = RAW_ROOT / cfg_name / f"run-{run_idx}" / "metrics.json"
            if target_json.exists():
                existing = json.loads(target_json.read_text(encoding="utf-8"))
                if existing.get("status") == "ok" and len(existing.get("prompts", [])) == 5:
                    print(f"[SKIP] {cfg_name} run-{run_idx} already completed cleanly.")
                    continue
            res = run_server_single(llm_root, cfg_name, run_idx, ctx, ncmoe, cache_mib, warmup=True)
            print(f"[M1ab] {cfg_name} run-{run_idx} status={res['status']} wall={res.get('wall_s')}s peakVRAM={res.get('gpu_samples', {}).get('peak_used_mib')} MiB")
            if stop_on_error and res["status"] != "ok":
                print(f"[M1b] Stopping {cfg_name} cleanly after failure: {res.get('error')}")
                break


def run_m1f_perplexity(llm_root: Path, chunks: int = 20) -> None:
    """M1f: Run llama-perplexity on WikiText-2 test.txt across IQ3_XXS, Q3_K_M, and non-abliterated IQ3_XXS."""
    ensure_no_llama_running()
    corpora_dir = llm_root / "corpora"
    corpora_dir.mkdir(parents=True, exist_ok=True)
    corpus_url = "https://raw.githubusercontent.com/pytorch/examples/main/word_language_model/data/wikitext-2/test.txt"
    corpus_path = corpora_dir / "wikitext2_test.txt"
    if not corpus_path.exists():
        req = urllib.request.Request(corpus_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            corpus_path.write_bytes(r.read())
    corpus_bytes = corpus_path.stat().st_size
    corpus_sha = hashlib.sha256(corpus_path.read_bytes()).hexdigest()

    models = [
        ("ablit_iq3_xxs", PRIMARY_MODEL, 2560),
        ("ablit_q3_k_m", Q3KM_MODEL, 1536),
        ("base_iq3_xxs", NON_ABLIT_MODEL, 2560),
    ]
    ppl_exe = llm_root / "bin" / "llama-perplexity.exe"

    for tag, filename, cache_mib in models:
        mpath = llm_root / "models" / filename
        if not mpath.exists():
            print(f"[M1f] SKIP missing model {mpath}")
            continue
        out_dir = RAW_ROOT / f"perplexity_{tag}" / "run-1"
        out_dir.mkdir(parents=True, exist_ok=True)
        before = query_system_metrics()
        sampler = GpuSampler()
        sampler.start()
        t0 = time.perf_counter()
        proc = subprocess.run(
            [
                str(ppl_exe),
                "-m",
                str(mpath),
                "-f",
                str(corpus_path),
                "-ngl",
                "99",
                "--cpu-moe",
                "--moe-cache-mib",
                str(cache_mib),
                "--moe-cache-cpu-share",
                "0.95",
                "-t",
                "6",
                "-c",
                "512",
                "-b",
                "512",
                "-ub",
                "256",
                "-ctk",
                "q8_0",
                "-ctv",
                "q8_0",
                "-fa",
                "on",
                "--chunks",
                str(chunks),
            ],
            cwd=str(llm_root),
            capture_output=True,
            text=True,
            timeout=3600,
            check=False,
        )
        wall_s = round(time.perf_counter() - t0, 3)
        gpu_summary = sampler.stop()
        after = query_system_metrics()

        out_txt = scrub_text(proc.stdout)
        err_txt = scrub_text(proc.stderr)
        (out_dir / "perplexity_stdout.log").write_text(out_txt, encoding="utf-8")
        (out_dir / "perplexity_stderr.log").write_text(err_txt, encoding="utf-8")
        combined = out_txt + "\n" + err_txt
        m_ppl = re.search(r"Final estimate:\s*PPL\s*=\s*([0-9.]+)\s*\+/-\s*([0-9.]+)", combined)
        ppl_val = float(m_ppl.group(1)) if m_ppl else None
        ppl_err = float(m_ppl.group(2)) if m_ppl else None

        meta = {
            "config": f"perplexity_{tag}",
            "source": "perplexity",
            "model": filename,
            "corpus_url": corpus_url,
            "corpus_bytes": corpus_bytes,
            "corpus_sha256": corpus_sha,
            "chunks": chunks,
            "ctx_size": 512,
            "cache_mib": cache_mib,
            "returncode": proc.returncode,
            "wall_s": wall_s,
            "ppl": ppl_val,
            "ppl_se": ppl_err,
            "before": before,
            "after_suite": after,
            "gpu_samples": gpu_summary,
        }
        (out_dir / "metrics.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(f"[M1f] {tag}: PPL={ppl_val} +/- {ppl_err} wall={wall_s}s rc={proc.returncode}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--stage",
        required=True,
        choices=["cliff", "cold_warm", "bench_sweep", "server_matrix", "perplexity"],
    )
    parser.add_argument("--llm-root", type=Path, default=DEFAULT_LLM_ROOT)
    args = parser.parse_args()

    if args.stage == "cliff":
        run_m1d_cliff_typeperf(args.llm_root)
    elif args.stage == "cold_warm":
        run_m1e_cold_warm(args.llm_root)
    elif args.stage == "bench_sweep":
        run_m1c_bench_sweep(args.llm_root, list(range(48, 23, -1)), repeats=5)
    elif args.stage == "server_matrix":
        run_m1ab_server_matrix(args.llm_root, n_runs=5)
    elif args.stage == "perplexity":
        run_m1f_perplexity(args.llm_root, chunks=20)


if __name__ == "__main__":
    main()
