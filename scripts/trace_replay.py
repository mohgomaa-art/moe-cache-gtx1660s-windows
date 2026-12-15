#!/usr/bin/env python3
"""H7: hit rate and upload traffic vs cache size, replayed from a real routing trace.

One run of llama-server with LLAMA_MOE_CACHE_TRACE=<file> records the experts each
layer selects for every ubatch. This script replays that trace through a copy of the
shipped cache policy (vendored from ggml-org/llama.cpp scripts/moe-cache-tune.py, MIT,
commit 467be7e23) at any cache size and CPU share, so H7 and the shape of H3 cost no
extra GPU time.

  python trace_replay.py --trace experiments/raw/h7/h7_trace/run-1/route.trace \
      --out measurements/h7_hitrate_vs_cache.csv --sizes 512,1024,1536,2048,2560,3072,3584,4096,4608,5120

Output columns: cache_mib, slots, capacity_fraction, share, hit_pct, upload_gib_per_token,
cpu_gib_per_token, tokens_replayed. If --log is given and that log has a hit-rate line,
the measured rate is appended as a check on the replay.
"""

import argparse
import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "vendor"))
from moe_cache_tune_upstream import ClassLRU, read_trace, f32  # noqa: E402

MAX_BATCH = 32  # llama_moe_cache::impl::max_batch


def replay(trace, cache_mib, share, skip_tokens):
    """(hit_pct, upload_gib_per_token, cpu_gib_per_token) of the shipped policy"""
    n_layer, n_expert_used, groups, records = trace
    share = f32(share)
    share_q = int(math.floor(f32(share * 65536.0) + 0.5))
    n_zero = min(n_expert_used, 64) if share > 0.0 else 0

    caches, group_of, slots = [], {}, 0
    for ig, g in enumerate(groups):
        budget = float(cache_mib * 1024 * 1024) * (g.split / g.split_sum) * (g.host_bytes / g.dev_host_bytes)
        per_slot = sum(g.nb2)  # bytes of one expert of one layer in this group
        n = int(budget // per_slot) if per_slot else 0
        caches.append(ClassLRU(g.layers, g.n_expert, n) if n > 0 else None)
        slots += n
        for il in g.layers:
            group_of[il] = ig

    first = min(il for il, _, _ in records)
    acc = [0] * n_layer
    tokens = seen = 0
    hits = misses = cpu_hits = 0
    up = cpu = 0
    for il, n_used, ids in records:
        n_tokens = len(ids) // n_used
        if il == first:
            seen += n_tokens
        count = seen > skip_tokens
        if count and il == first:
            tokens += n_tokens
        g = groups[group_of[il]]
        c = caches[group_of[il]]
        distinct = len(set(ids))
        if c is None or n_tokens > MAX_BATCH or min(n_tokens * n_used, g.n_expert) > c.n_slots:
            if count:
                misses += distinct
                cpu += distinct * g.expert_bytes
            continue

        def n_cpu(n_miss):
            v = n_miss * (share_q if c.n_filled == c.n_slots else 0) + acc[il]
            acc[il] = v & 0xFFFF
            return v >> 16

        n_fill, n_c = c.plan(il, ids, n_used, n_zero, n_cpu)
        if count:
            hits += distinct - n_fill - n_c
            misses += n_fill + n_c
            up += n_fill * g.expert_bytes
            cpu += n_c * g.expert_bytes

    tokens = max(tokens, 1)
    total = max(hits + misses, 1)
    return (100.0 * hits / total,
            up / 2 ** 30 / tokens,
            cpu / 2 ** 30 / tokens,
            slots)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trace", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--sizes", default="512,1024,1536,2048,2560,3072,3584,4096,4608,5120")
    ap.add_argument("--share", type=float, default=0.95)
    ap.add_argument("--skip-tokens", type=int, default=256)
    ap.add_argument("--log", default=None)
    args = ap.parse_args()

    trace = read_trace(args.trace)
    n_layer, n_expert_used, groups, records = trace
    n_expert_total = sum(g.n_expert * len(g.layers) for g in groups)

    rows = []
    for size in [int(s) for s in args.sizes.split(",") if s.strip()]:
        hit, up, cpu, slots = replay(trace, size, args.share, args.skip_tokens)
        rows.append({"cache_mib": size, "slots": slots,
                     "capacity_fraction": round(slots / max(n_expert_total, 1), 4),
                     "share": args.share, "hit_pct": round(hit, 2),
                     "upload_gib_per_token": round(up, 5),
                     "cpu_gib_per_token": round(cpu, 5)})

    measured = None
    if args.log and os.path.isfile(args.log):
        with open(args.log, "r", errors="replace") as f:
            m = re.search(r"ubatch <= 8: hits = (\d+), misses = (\d+).*?hit rate = ([\d.]+)%", f.read())
        if m:
            measured = float(m.group(3))

    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + (["measured_hit_pct_in_log"] if measured else []))
        w.writeheader()
        for r in rows:
            if measured:
                r["measured_hit_pct_in_log"] = measured
            w.writerow(r)

    print("replayed %d layers, %d experts/group, %d records -> %s"
          % (n_layer, n_expert_total, len(records), args.out))
    for r in rows:
        print("  %5d MiB  %6.1f%% hit  %7.4f GiB/token uploaded  %7.4f GiB/token on CPU"
              % (r["cache_mib"], r["hit_pct"], r["upload_gib_per_token"], r["cpu_gib_per_token"]))
    if measured is not None:
        print("  the log for this run reports %.2f%% at its own cache size" % measured)


if __name__ == "__main__":
    main()
