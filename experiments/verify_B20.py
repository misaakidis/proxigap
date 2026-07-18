#!/usr/bin/env python3
"""Verify B20: W=2 MDS coset spectrum collapse (bridging_lemma.md).

For e2=0, d=n-k>=5, W=2: B2=1, B_w=0 for 3..d-3, N_{k+3}<=1.
"""
from __future__ import annotations

import itertools
import random
from collections import Counter

P, N, K, SAMPLES = 17, 8, 2, 300


def rs_eval(coeffs: list[int], xs: list[int], p: int) -> list[int]:
    return [sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in xs]


def build_code(p: int, n: int, k: int) -> list[list[int]]:
    xs = list(range(n))
    return [rs_eval(list(coeffs), xs, p) for coeffs in itertools.product(range(p), repeat=k)]


def agr(a: list[int], b: list[int]) -> int:
    return sum(1 for u, v in zip(a, b) if u == v)


def build_D(f2: list[int], C: list[list[int]], p: int, n: int):
    return list(
        {
            tuple((c[i] + a * f2[i]) % p for i in range(n))
            for c in C
            for a in range(p)
        }
    )


def coset_weights(f1: list[int], D, p: int, n: int) -> Counter:
    bw: Counter = Counter()
    for dv in D:
        w = sum(1 for i in range(n) if (f1[i] + dv[i]) % p)
        bw[w] += 1
    return bw


def main() -> None:
    rng = random.Random(0)
    d = N - K
    assert d >= 5
    C = build_code(P, N, K)
    f2 = None
    for _ in range(2000):
        cand = [rng.randrange(1, P) for _ in range(N)]
        if max(agr(cand, c) for c in C) == K:
            f2 = cand
            break
    assert f2 is not None
    D = build_D(f2, C, P, N)
    found = bad = 0
    max_bd2 = 0
    for _ in range(SAMPLES):
        f1 = [0] * N
        i, j = rng.sample(range(N), 2)
        f1[i] = rng.randrange(1, P)
        f1[j] = rng.randrange(1, P)
        bw = coset_weights(f1, D, P, N)
        W = min(w for w, c in bw.items() if c)
        if W != 2:
            continue
        found += 1
        mid = sum(bw[w] for w in range(3, d - 2))
        n_kp3 = sum(bw[w] for w in range(0, N - (K + 3) + 1))
        max_bd2 = max(max_bd2, bw[d - 2])
        if not (mid == 0 and n_kp3 <= 1 and bw[2] == 1):
            bad += 1
            print("FAIL", dict(bw))
    print(f"W=2 cosets={found} fails={bad} max B_{d-2}={max_bd2}")
    assert found > 0 and bad == 0


if __name__ == "__main__":
    main()
