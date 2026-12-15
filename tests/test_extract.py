"""Pytest suite for M2 extraction pipeline using 3 real verbatim log snippets and MANIFEST parity."""
from __future__ import annotations

import csv
import json
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import extract  # noqa: E402
import update_manifest  # noqa: E402

# 1) Real verbatim snippet from bench_ncmoe_48/run-1/bench_stdout.jsonl
SNIPPET_BENCH_JSONL = """ggml_cuda_init: found 1 CUDA devices (Total VRAM: 6143 MiB):
{"build_commit": "467be7e23", "build_number": 13269, "n_prompt": 512, "n_gen": 0, "avg_ts": 84.5215, "stddev_ts": 35.6791, "samples_ts": [ 135.42, 71.11, 70.21, 72.81, 73.06 ]}
{"build_commit": "467be7e23", "build_number": 13269, "n_prompt": 0, "n_gen": 128, "avg_ts": 11.2025, "stddev_ts": 0.631, "samples_ts": [ 11.98, 11.12, 10.95, 11.45, 10.51 ]}
"""

# 2) Real verbatim snippet from prior_bench_sweep_28_24/run-1/bench_sweep_stdout.txt
SNIPPET_PRIOR_SWEEP_MD = """=== ncmoe=28 | FreeRAM_GiB=11.34 | GPU_before=631 MiB, 5336 MiB ===
| model                          |       size |     params | backend    | ngl |  n_cpu_moe | n_batch | n_ubatch | type_k | type_v |  fa |            test |                  t/s |
| ------------------------------ | ---------: | ---------: | ---------- | --: | ---------: | ------: | -------: | -----: | -----: | --: | --------------: | -------------------: |
| qwen3moe 30B.A3B IQ3_XXS - 3.0625 bpw |  11.03 GiB |    30.53 B | CUDA       |  99 |         28 |     512 |      256 |   q8_0 |   q8_0 |   1 |           pp512 |       117.55 ± 20.90 |
| qwen3moe 30B.A3B IQ3_XXS - 3.0625 bpw |  11.03 GiB |    30.53 B | CUDA       |  99 |         28 |     512 |      256 |   q8_0 |   q8_0 |   1 |           tg128 |         19.57 ± 0.39 |
| qwen3moe 30B.A3B IQ3_XXS - 3.0625 bpw |  11.03 GiB |    30.53 B | CUDA       |  99 |         26 |     512 |      256 |   q8_0 |   q8_0 |   1 |           pp512 |         46.59 ± 3.12 |
| qwen3moe 30B.A3B IQ3_XXS - 3.0625 bpw |  11.03 GiB |    30.53 B | CUDA       |  99 |         26 |     512 |      256 |   q8_0 |   q8_0 |   1 |           tg128 |         19.12 ± 1.13 |
"""

# 3) Real verbatim snippet from prior_server_cache_3584_8k/run-2/server_stderr.log
SNIPPET_SERVER_STDERR = """0.01.874.703 W pin: pinned 3969.00 of 10584.00 MiB of mmap'd weights, uploads from the others are slower
0.04.743.474 I slot launch_slot_: id  0 | task 0 | processing task, is_child = 0
0.22.440.393 I slot print_timing: id  0 | task 0 | prompt eval time =    2238.18 ms /    48 tokens (   46.63 ms per token,    21.45 tokens per second)
0.22.440.402 I slot print_timing: id  0 | task 0 |        eval time =   15458.71 ms /   472 tokens (   32.82 ms per token,    30.47 tokens per second)
0.22.440.463 I slot      release: id  0 | task 0 | stop processing: n_tokens = 519, truncated = 0
1.45.639.180 I slot print_timing: id  0 | task 1533 | prompt eval time =   26465.50 ms /  3145 tokens (    8.42 ms per token,   118.83 tokens per second)
1.45.639.187 I slot print_timing: id  0 | task 1533 |        eval time =   18387.91 ms /   512 tokens (   35.98 ms per token,    27.79 tokens per second)
1.45.639.254 I slot      release: id  0 | task 1533 | stop processing: n_tokens = 3659, truncated = 0
"""


def test_parse_bench_jsonl_real_snippet() -> None:
    pp, tg = extract.parse_bench_jsonl(SNIPPET_BENCH_JSONL)
    assert pp is not None and tg is not None
    assert len(pp["samples_ts"]) == 5
    assert pp["samples_ts"][0] == 135.42
    assert tg["avg_ts"] == 11.2025


def test_parse_prior_bench_sweep_md_real_snippet() -> None:
    parsed = extract.parse_prior_bench_sweep_md(SNIPPET_PRIOR_SWEEP_MD)
    assert len(parsed) == 2
    assert parsed[0] == {"ncmoe": 28, "pp_mean": 117.55, "pp_sd": 20.90, "tg_mean": 19.57, "tg_sd": 0.39}
    assert parsed[1] == {"ncmoe": 26, "pp_mean": 46.59, "pp_sd": 3.12, "tg_mean": 19.12, "tg_sd": 1.13}


def test_parse_server_stderr_real_snippet() -> None:
    parsed = extract.parse_server_stderr_timings(SNIPPET_SERVER_STDERR)
    assert parsed["pinned_mib"] == 3969.0
    assert parsed["mmap_total_mib"] == 10584.0
    assert len(parsed["prompts"]) == 2
    assert parsed["prompts"][0]["tg_tok_s"] == 30.47
    assert parsed["prompts"][1]["pp_tok_s"] == 118.83
    assert parsed["wall_s"] == 100.896


def test_processed_csv_matches_manifest_and_schema() -> None:
    runs_csv = REPO_ROOT / "benchmarks" / "processed" / "runs.csv"
    summary_csv = REPO_ROOT / "benchmarks" / "processed" / "summary.csv"
    manifest_text = (REPO_ROOT / "benchmarks" / "MANIFEST.md").read_text(encoding="utf-8")

    with open(runs_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(summary_csv, encoding="utf-8") as f:
        srows = list(csv.DictReader(f))

    expected_counts = update_manifest.count_expected_rows()
    assert len(rows) == sum(expected_counts.values())
    assert f"total rows: `{len(rows)}`" in manifest_text
    assert len(srows) == len(expected_counts)

    schema = json.loads((REPO_ROOT / "benchmarks" / "schemas" / "runs.schema.json").read_text(encoding="utf-8"))
    req_cols = schema["required"]
    assert list(rows[0].keys()) == req_cols

    for row in rows:
        assert row["source"] in schema["properties"]["source"]["enum"]
        assert row["cold_or_warm"] in schema["properties"]["cold_or_warm"]["enum"]
        assert int(row["context"]) >= 1
        assert int(row["cache_mib"]) >= 0
        assert int(row["run"]) >= 1


def test_optimization_csv_matches_manifest_and_schema() -> None:
    opt_csv = REPO_ROOT / "benchmarks" / "processed" / "optimization_ab.csv"
    manifest_text = (REPO_ROOT / "benchmarks" / "MANIFEST.md").read_text(encoding="utf-8")
    with open(opt_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    exp = update_manifest.count_expected_opt_rows()
    assert len(rows) == exp
    assert f"`benchmarks/processed/optimization_ab.csv` rows: `{exp}`" in manifest_text

    schema = json.loads(
        (REPO_ROOT / "benchmarks" / "schemas" / "optimization_ab.schema.json").read_text(encoding="utf-8")
    )
    assert list(rows[0].keys()) == schema["required"]
    for row in rows:
        assert row["group"] in schema["properties"]["group"]["enum"]
        assert row["phase_label"] in schema["properties"]["phase_label"]["enum"]
        assert float(row["t1_tg_tok_s"]) > 0
        assert float(row["t2_tg_tok_s"]) > 0
