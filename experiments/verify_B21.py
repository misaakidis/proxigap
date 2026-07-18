#!/usr/bin/env python3
"""Verify B21: weight-W spectrum collapse for W <= tau (bridging_lemma.md).

For e2=0 MDS D, coset weight W with 1<=W<=tau=floor((d-1)/2):
  B_W=1, B_w=0 for W+1..d-W-1, N_{k+W+1}<=1.
"""
from __future__ import annotations

import itertools
import random
from collections import Counter

CONFIGS = [
    (13, 8, 1, 1500),  # d=7, tau=3 — reaches W=3
    (19, 9, 2, 1500),  # d=7, tau=3
    (17, 8, 2, 800),   # d=6, tau=2
]


def rs_eval(coeffs, xs, p):
    return [sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in xs]


def build_code(p, n, k):
    return [rs_eval(list(c), list(range(n)), p) for c in itertools.product(range(p), repeat=k)]


def agr(a, b):
    return sum(u == v for u, v in zip(a, b))


def build_D(f2, C, p, n):
    return list({tuple((c[i] + a * f2[i]) % p for i in range(n)) for c in C for a in range(p)})


def coset_weights(f1, D, p, n):
    bw = Counter()
    for dv in D:
        bw[sum(1 for i in range(n) if (f1[i] + dv[i]) % p)] += 1
    return bw


def find_e2_zero(C, p, n, k, rng, tries=30000):
    for _ in range(tries):
        f2 = [rng.randrange(1, p) for _ in range(n)]
        if max(agr(f2, c) for c in C) == k:
            return f2
    raise RuntimeError(f"no e2=0 for p={p} n={n} k={k}")


def run(p, n, k, trials, rng):
    d = n - k
    tau = (d - 1) // 2
    C = build_code(p, n, k)
    f2 = find_e2_zero(C, p, n, k, rng)
    D = build_D(f2, C, p, n)
    assert len(D) == p ** (k + 1)
    assert min(sum(1 for x in v if x) for v in D if any(v)) >= d
    print(f"=== p={p} n={n} k={k} d={d} tau={tau} ===")
    for W0 in range(1, tau + 1):
        found = bad = 0
        for _ in range(trials):
            f1 = [0] * n
            for i in rng.sample(range(n), W0):
                f1[i] = rng.randrange(1, p)
            bw = coset_weights(f1, D, p, n)
            W = min(w for w, c in bw.items() if c)
            if W != W0:
                continue
            found += 1
            mid = sum(bw[w] for w in range(W0 + 1, d - W0))
            Nt = sum(bw[w] for w in range(0, n - (k + W0 + 1) + 1))
            if not (bw[W0] == 1 and mid == 0 and Nt <= 1):
                bad += 1
                print("FAIL", W0, dict(bw), mid, Nt)
            if found >= 100:
                break
        print(f"  W={W0}: found={found} fails={bad}")
        assert found > 0 and bad == 0, (W0, found, bad)


def main():
    rng = random.Random(7)
    for cfg in CONFIGS:
        run(*cfg, rng=rng)
    print("B21 ok")


if __name__ == "__main__":
    main()
