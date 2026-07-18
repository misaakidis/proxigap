#!/usr/bin/env python3
"""Verify B16 / B17 / B19 slices for e2=0 MDS cosets of D = RS_k + <f2>.

B16: W=1 => N_t <= 1 for t >= k+2; N_{k+1} <= 1 + C(n-1, k)
B17: W >= d-1 => N_t = 0 for t >= k+2
B19: W = d-2 => N_t = 0 for t >= k+3
"""
from __future__ import annotations

import itertools
import math
import random
from collections import Counter

P, N, K = 17, 8, 2
D_MDS = N - K  # MDS distance of D


def rs_eval(coeffs: list[int], xs: list[int], p: int) -> list[int]:
    return [sum(c * pow(x, i, p) for i, c in enumerate(coeffs)) % p for x in xs]


def build_code(p: int, n: int, k: int) -> list[list[int]]:
    xs = list(range(n))
    return [rs_eval(list(coeffs), xs, p) for coeffs in itertools.product(range(p), repeat=k)]


def agr(a: list[int], b: list[int]) -> int:
    return sum(1 for u, v in zip(a, b) if u == v)


def build_D(f2: list[int], C: list[list[int]], p: int, n: int) -> list[tuple[int, ...]]:
    return list(
        {
            tuple((c[i] + a * f2[i]) % p for i in range(n))
            for c in C
            for a in range(p)
        }
    )


def coset_weights(f1: list[int], D: list[tuple[int, ...]], p: int, n: int) -> Counter:
    bw: Counter = Counter()
    for dv in D:
        w = sum(1 for i in range(n) if (f1[i] + dv[i]) % p)
        bw[w] += 1
    return bw


def Nt_from_bw(bw: Counter, n: int, t: int) -> int:
    return sum(bw[w] for w in range(0, n - t + 1))


def find_e2_zero(C: list[list[int]], p: int, n: int, k: int, rng: random.Random):
    for _ in range(500):
        f2 = [rng.randrange(1, p) for _ in range(n)]
        if max(agr(f2, c) for c in C) == k:
            return f2
    raise RuntimeError("no e2=0 f2")


def main() -> None:
    rng = random.Random(0)
    C = build_code(P, N, K)
    f2 = find_e2_zero(C, P, N, K, rng)
    D = build_D(f2, C, P, N)
    assert len(D) == P ** (K + 1)

    checks = {"B16": 0, "B17": 0, "B19": 0}
    fails = 0

    # Plant W=1 leaders
    for pos in range(N):
        for val in range(1, P):
            f1 = [0] * N
            f1[pos] = val
            bw = coset_weights(f1, D, P, N)
            W = min(w for w, cnt in bw.items() if cnt)
            if W != 1:
                continue
            ok = (
                Nt_from_bw(bw, N, K + 1) <= 1 + math.comb(N - 1, K)
                and all(Nt_from_bw(bw, N, t) <= 1 for t in range(K + 2, N))
                and Nt_from_bw(bw, N, N) == 0
                and bw[1] == 1
                and all(bw[w] == 0 for w in range(2, D_MDS - 1))
            )
            checks["B16"] += 1
            if not ok:
                fails += 1
                print("B16 fail", dict(bw))
            if checks["B16"] >= 5:
                break
        if checks["B16"] >= 5:
            break

    # Random cosets: collect B17 / B19
    for _ in range(400):
        f1 = [rng.randrange(P) for _ in range(N)]
        bw = coset_weights(f1, D, P, N)
        W = min(w for w, cnt in bw.items() if cnt)
        if W == 0:
            continue
        if W >= D_MDS - 1:
            ok = all(Nt_from_bw(bw, N, t) == 0 for t in range(K + 2, N + 1))
            checks["B17"] += 1
            if not ok:
                fails += 1
                print("B17 fail", W, dict(bw))
        if W == D_MDS - 2:
            ok = all(Nt_from_bw(bw, N, t) == 0 for t in range(K + 3, N + 1))
            checks["B19"] += 1
            if not ok:
                fails += 1
                print("B19 fail", dict(bw))

    print("checks", checks, "fails", fails)
    assert fails == 0
    assert checks["B16"] > 0
    assert checks["B17"] + checks["B19"] > 0


if __name__ == "__main__":
    main()
