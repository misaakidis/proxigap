#!/usr/bin/env python3
"""Verify the L² quartic and Theorem S₄-generic / S₁₆ ingredients.

1. Quartic formula: Q(w) = ∏ (w − (±r±s±u)²) equals
       w⁴ − 4 e₁ w³ + (6 e₁² − 8 e₂) w² − 4(e₁³ − 4 e₁ e₂ + 16 e₃) w + (e₁² − 4 e₂)²
   with e₁=Σ A_i, e₂=Σ A_i A_j, e₃=A₁A₂A₃, A_i = r_i².

2. Same-e₁ distinct square-multisets ⇒ |L² ∩ L²| ≤ 2 (random + window collisions).

3. Window branch-(ii): max L-fibre ≤ 2, |Surv| ≤ 6 ≤ 16.

Usage:
  python3 experiments/formula11_Surv_quartic.py
"""
from __future__ import annotations

import random
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product

from excess_measure_fit import primes_in, subgroup


def e_sym(As: tuple[int, ...]):
    A, B, C = As
    return A + B + C, A * B + B * C + C * A, A * B * C


def Q_formula(e1: int, e2: int, e3: int, w: int, p: int) -> int:
    return (
        pow(w, 4, p)
        - 4 * e1 * pow(w, 3, p)
        + (6 * e1 * e1 - 8 * e2) * pow(w, 2, p)
        - 4 * (e1 * e1 * e1 - 4 * e1 * e2 + 16 * e3) * w
        + pow(e1 * e1 - 4 * e2, 2, p)
    ) % p


def Q_direct(rs: tuple[int, ...], w: int, p: int) -> int:
    vals = [
        (e1 * rs[0] + e2 * rs[1] + e3 * rs[2]) % p
        for e1, e2, e3 in product([1, -1], repeat=3)
    ]
    # product over unique squares
    sq = sorted({(v * v) % p for v in vals})
    acc = 1
    for s in sq:
        acc = (acc * ((w - s) % p)) % p
    # if fewer than 4 distinct squares (degenerate), pad with the multiplicity
    # Direct product over the four (a±b±c) representatives:
    a, b, c = rs
    four = [
        (a + b + c) % p,
        (a + b - c) % p,
        (a - b + c) % p,
        (a - b - c) % p,
    ]
    acc = 1
    for v in four:
        acc = (acc * ((w - (v * v) % p) % p)) % p
    return acc


def verify_quartic(trials: int = 500, p: int = 97) -> None:
    rng = random.Random(0)
    for _ in range(trials):
        rs = tuple(rng.randrange(1, p) for _ in range(3))
        As = tuple((r * r) % p for r in rs)
        e1, e2, e3 = e_sym(As)
        w = rng.randrange(0, p)
        assert Q_formula(e1, e2, e3, w, p) == Q_direct(rs, w, p)
    print(f"quartic formula: OK ({trials} trials mod {p})")


def L2(rs, p):
    return {
        (sum(e * r for e, r in zip(eps, rs)) % p) ** 2 % p
        for eps in product([1, -1], repeat=3)
    }


def imL(rs, p):
    return {
        sum(e * r for e, r in zip(eps, rs)) % p
        for eps in product([1, -1], repeat=3)
    }


def verify_intersection_bound(trials: int = 20000, p: int = 97) -> None:
    rng = random.Random(1)
    hist = Counter()
    for _ in range(trials):
        a = tuple(rng.randrange(1, p) for _ in range(3))
        b = tuple(rng.randrange(1, p) for _ in range(3))
        qa = sum(x * x for x in a) % p
        qb = sum(x * x for x in b) % p
        if qa != qb:
            continue
        if sorted((x * x) % p for x in a) == sorted((x * x) % p for x in b):
            continue
        inter = len(L2(a, p) & L2(b, p))
        hist[inter] += 1
        assert inter <= 2, (a, b, inter)
    print(f"L² intersection ≤ 2: OK  hist={dict(sorted(hist.items()))} (p={p})")


def sq_roots(mu, p):
    half = {}
    for x in mu:
        half.setdefault((x * x) % p, []).append(x)
    return half


def max_fibre(rs, p):
    fib = Counter()
    for eps in product([1, -1], repeat=3):
        fib[sum(e * r for e, r in zip(eps, rs)) % p] += 1
    return max(fib.values()) if fib else 0


def verify_window_S16(n: int = 64, budget: int = 49) -> None:
    max_surv = 0
    max_fib = 0
    sizes = Counter()
    for p in primes_in(n, budget):
        mu = [int(x) for x in subgroup(n, p)]
        roots = sq_roots(mu, p)
        buckets = defaultdict(list)
        for i, j, k in combinations_with_replacement(range(n), 3):
            x, y, z = mu[i], mu[j], mu[k]
            buckets[((x + y + z) % p, (x * y + y * z + z * x) % p)].append((i, j, k))
        seen = set()
        for g in buckets.values():
            u = sorted(set(g))
            for A, B in combinations(u, 2):
                As = tuple(sorted((mu[a] * mu[a]) % p for a in A))
                Bs = tuple(sorted((mu[b] * mu[b]) % p for b in B))
                if As == Bs:
                    continue
                key = tuple(sorted([As, Bs]))
                if key in seen:
                    continue
                seen.add(key)
                ra = [roots[y][0] for y in As]
                rb = [roots[y][0] for y in Bs]
                mf = max(max_fibre(ra, p), max_fibre(rb, p))
                max_fib = max(max_fib, mf)
                # |Surv|
                fa = Counter(
                    sum(e * r for e, r in zip(eps, ra)) % p
                    for eps in product([1, -1], repeat=3)
                )
                fb = Counter(
                    sum(e * r for e, r in zip(eps, rb)) % p
                    for eps in product([1, -1], repeat=3)
                )
                surv = sum(fa[t] * fb[t] for t in fa if t in fb)
                sizes[surv] += 1
                max_surv = max(max_surv, surv)
                assert mf <= 2
                assert surv <= 16
                # L² intersection bound
                assert len(L2(ra, p) & L2(rb, p)) <= 2
    print(
        f"window n={n}: max_fibre={max_fib} max|Surv|={max_surv} "
        f"sizes={dict(sizes)}  (S₁₆ OK)"
    )


def main() -> None:
    verify_quartic()
    verify_intersection_bound()
    for n, b in ((16, 40), (32, 40), (64, 49)):
        verify_window_S16(n, b)
    print("all checks passed")


if __name__ == "__main__":
    main()
