#!/usr/bin/env python3
"""Verify B22: W=2 => B_{d-2} <= C(n-2, k-1) (bridging_lemma.md)."""
from __future__ import annotations

import itertools
import random
from collections import Counter
from math import comb

CONFIGS = [(13, 8, 1, 400), (17, 8, 2, 400), (19, 9, 2, 300)]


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


def find_e2_zero(C, p, n, k, rng, tries=40000):
    for _ in range(tries):
        f2 = [rng.randrange(p) for _ in range(n)]
        if max(agr(f2, c) for c in C) == k:
            return f2
    raise RuntimeError("no e2=0")


def main():
    rng = random.Random(11)
    for p, n, k, trials in CONFIGS:
        d = n - k
        bound = comb(n - 2, k - 1)
        C = build_code(p, n, k)
        f2 = find_e2_zero(C, p, n, k, rng)
        D = build_D(f2, C, p, n)
        assert min(sum(1 for x in v if x) for v in D if any(v)) >= d
        found = bad = 0
        mx = 0
        for _ in range(trials):
            f1 = [0] * n
            i, j = rng.sample(range(n), 2)
            f1[i] = rng.randrange(1, p)
            f1[j] = rng.randrange(1, p)
            bw = coset_weights(f1, D, p, n)
            if min(w for w, c in bw.items() if c) != 2:
                continue
            found += 1
            b = bw[d - 2]
            mx = max(mx, b)
            if b > bound:
                bad += 1
                print("FAIL", b, bound, dict(bw))
        print(f"p={p} n={n} k={k}: W2={found} max B_{d-2}={mx} bound={bound} fails={bad}")
        assert found > 0 and bad == 0
    print("B22 ok")


if __name__ == "__main__":
    main()
