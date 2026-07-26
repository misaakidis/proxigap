#!/usr/bin/env python3
"""Verify H_dist on all prize-window primes for n = 2^v ≤ 128.

For each window prime p ≡ 1 (mod n) in [n², 4n²], check that every (e1,e2)
bucket contains at most two distinct-element 3-subsets of μ_n (and at most two
3-multisets overall).

Usage:
  python3 experiments/verify_thmH_window.py
  python3 experiments/verify_thmH_window.py 64
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import combinations, combinations_with_replacement

from excess_measure_fit import primes_in, subgroup


def check(n: int, p: int) -> tuple[bool, str]:
    mu = [int(x) for x in subgroup(n, p)]
    mb: dict[tuple[int, int], set] = defaultdict(set)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        mb[(e1, e2)].add(tuple(sorted([x, y, z])))
    hmax = max((len(v) for v in mb.values()), default=0)
    if hmax > 2:
        return False, f"multiset h_max={hmax}"

    db: dict[tuple[int, int], set] = defaultdict(set)
    for i, j, k in combinations(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        db[(e1, e2)].add(tuple(sorted([x, y, z])))
    dmax = max((len(v) for v in db.values()), default=0)
    if dmax > 2:
        return False, f"distinct h_max={dmax}"
    return True, f"h_max={hmax} distinct_max={dmax}"


def main() -> None:
    ns = [int(sys.argv[1])] if len(sys.argv) > 1 else [16, 32, 64, 128]
    all_ok = True
    for n in ns:
        ps = primes_in(n, 500)
        print(f"n={n}: {len(ps)} window primes")
        bad = []
        dmax_global = 0
        for p in ps:
            ok, msg = check(n, p)
            if "distinct_max=" in msg:
                dmax_global = max(dmax_global, int(msg.split("distinct_max=")[1]))
            if not ok:
                bad.append((p, msg))
                all_ok = False
        if bad:
            print(f"  FAIL: {bad[:5]}")
        else:
            print(f"  OK: all h_max≤2 (global distinct_max={dmax_global})")
    if not all_ok:
        sys.exit(1)
    print("ALL PASS — H_dist on window for listed n")


if __name__ == "__main__":
    main()
