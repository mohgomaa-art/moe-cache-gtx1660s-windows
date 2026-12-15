"""Reproduce the 1024x1024 synthetic matrix test for the HR-KFS compression appendix."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "benchmarks" / "raw" / "hr_kfs_audit" / "run-1" / "metrics.json"


def fwht_1d(x: np.ndarray) -> np.ndarray:
    y = x.astype(np.float32, copy=True)
    n = y.shape[-1]
    assert (n & (n - 1)) == 0 and n > 0
    h = 1
    while h < n:
        y = y.reshape(-1, n // (2 * h), 2, h)
        a = y[:, :, 0, :].copy()
        b = y[:, :, 1, :].copy()
        y[:, :, 0, :] = a + b
        y[:, :, 1, :] = a - b
        h *= 2
    return (y.reshape(x.shape) / np.sqrt(n)).astype(np.float32)


def fwht_2d(W: np.ndarray) -> np.ndarray:
    return fwht_1d(fwht_1d(W).T).T


def quantize_int8_symmetric(arr: np.ndarray) -> tuple[np.ndarray, np.float32]:
    max_abs = float(np.max(np.abs(arr))) + 1e-8
    scale = np.float32(max_abs / 127.0)
    q = np.clip(np.round(arr / scale), -127, 127).astype(np.int8)
    return q, scale


def run_audit() -> dict[str, float | int]:
    rng = np.random.default_rng(42)
    m, n = 1024, 1024
    m1, n1, rank_r, residual_ratio = 32, 32, 32, 0.015
    m2, n2 = m // m1, n // n1

    U_syn = rng.normal(0, 0.05, size=(m, 64)).astype(np.float32)
    V_syn = rng.normal(0, 0.05, size=(64, n)).astype(np.float32)
    W = U_syn @ V_syn + rng.normal(0, 0.002, size=(m, n)).astype(np.float32)
    W[:, 0] *= 15.0

    W_rot = fwht_2d(W)
    R_W = W_rot.reshape(m1, m2, n1, n2).transpose(0, 2, 1, 3).reshape(m1 * n1, m2 * n2)
    U, S, Vt = np.linalg.svd(R_W, full_matrices=False)
    s_sqrt = np.sqrt(S[:rank_r]).astype(np.float32)
    A_fp = (U[:, :rank_r] * s_sqrt[None, :]).T.reshape(rank_r, m1, n1)
    B_fp = (Vt[:rank_r, :] * s_sqrt[:, None]).reshape(rank_r, m2, n2)
    A_q, A_scale = quantize_int8_symmetric(A_fp)
    B_q, B_scale = quantize_int8_symmetric(B_fp)

    A_deq = A_q.astype(np.float32) * A_scale
    B_deq = B_q.astype(np.float32) * B_scale
    R_approx = A_deq.reshape(rank_r, -1).T @ B_deq.reshape(rank_r, -1)
    W_approx = R_approx.reshape(m1, n1, m2, n2).transpose(0, 2, 1, 3).reshape(m, n)

    diff = W_rot - W_approx
    abs_diff = np.abs(diff).ravel()
    k = max(1, int(abs_diff.size * residual_ratio))
    thresh = np.partition(abs_diff, abs_diff.size - k)[abs_diff.size - k]
    mask = np.abs(diff) >= thresh
    res_q, res_scale = quantize_int8_symmetric(diff[mask])

    row_ptr = np.zeros(m + 1, dtype=np.uint32)
    cols_list = []
    for row in range(m):
        cols = np.flatnonzero(mask[row]).astype(np.uint16)
        cols_list.append(cols)
        row_ptr[row + 1] = row_ptr[row] + len(cols)
    col_idx = np.concatenate(cols_list) if cols_list else np.array([], dtype=np.uint16)

    x = rng.normal(0, 1.0, size=(n,)).astype(np.float32)
    y_true = W @ x
    x_rot = fwht_1d(x)
    T = np.einsum("cd,rbd->rcb", x_rot.reshape(n1, n2), B_deq, optimize=True)
    y_rot = np.einsum("rac,rcb->ab", A_deq, T, optimize=True).reshape(m)
    res_vals = res_q.astype(np.float32) * res_scale
    for row in range(m):
        s, e = row_ptr[row], row_ptr[row + 1]
        if s < e:
            y_rot[row] += np.dot(res_vals[s:e], x_rot[col_idx[s:e]])
    y_pred = fwht_1d(y_rot)

    rel_err = float(np.linalg.norm(y_true - y_pred) / (np.linalg.norm(y_true) + 1e-8))
    fp16_bytes = m * n * 2
    kronecker_bytes = int(A_q.nbytes + B_q.nbytes + 8)
    sparse_bytes = int(row_ptr.nbytes + col_idx.nbytes + res_q.nbytes + 4)
    total_bytes = kronecker_bytes + sparse_bytes
    reduction_pct = float((1.0 - total_bytes / fp16_bytes) * 100.0)

    payload = {
        "matrix_dim": m,
        "kronecker_grid": m1,
        "rank_r": rank_r,
        "residual_ratio": residual_ratio,
        "seed": 42,
        "fp16_kb": round(fp16_bytes / 1024.0, 2),
        "compressed_kb": round(total_bytes / 1024.0, 2),
        "compressed_pct_of_fp16": round(100.0 * total_bytes / fp16_bytes, 2),
        "memory_reduction_pct": round(reduction_pct, 2),
        "output_rel_err": round(rel_err, 5),
        "output_rel_err_pct": round(rel_err * 100.0, 2),
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
