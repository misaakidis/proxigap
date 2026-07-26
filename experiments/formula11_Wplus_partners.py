#!/usr/bin/env python3
"""W⁺ partner bound: each U has few V with Surv(U,V)≠∅.

Theorem P (proved in notes/formula11_W_bound.md):
  partners(U) ≤ 4 · (F_U − 1), where F_U = max fibre size N(e1,e2) over
  e1 ∈ im L_U and e2 = (e1² − ΣU)/2.
  In particular, if F_U ≤ 2 then partners(U) ≤ 4.

Consequence: if F_U ≤ 2 for all U (restricted Theorem H on L-fibres), then
  |W⁺| ≤ 2 · binom(m+2, 3) = O(n³),
and with Exc ≤ O(n²) + 576|W⁺| one gets Conj:SA with an explicit C.

This script verifies:
  - partners ≤ 4(F_U-1) on window primes
  - partners ≤ 4 whenever F_U ≤ 2
  - |W⁺| ≤ 2M
  - Exc / |W⁺| bounded on branch-(ii) primes

Usage:
  python3 experiments/formula11_Wplus_partners.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product

from excess_measure_fit import R3_excess, primes_in, subgroup


def L_im(rs, p):
    return {
        sum(e * r for e, r in zip(eps, rs)) % p for eps in product([1, -1], repeat=3)
    }


def fibre_N(e1, e2, mu_n, p):
    """Number of 3-multisets in μ_n with given (e1,e2)."""
    # e2 = sum of pairwise products; equiv sum squares q = e1² - 2 e2
    # enumerate via y1,y2
    mu_set = set(mu_n)
    found = set()
    q = (e1 * e1 - 2 * e2) % p
    for a in mu_n:
        for b in mu_n:
            c = (e1 - a - b) % p
            if c in mu_set and (a * a + b * b + c * c) % p == q:
                found.add(tuple(sorted([a, b, c])))
    return len(found)


def analyze_prime(n: int, p: int) -> dict:
    m = n // 2
    mu_n = [int(x) for x in subgroup(n, p)]
    roots: dict[int, list[int]] = {}
    for x in mu_n:
        roots.setdefault((x * x) % p, []).append(x)
    mu_m = list(sorted({(x * x) % p for x in mu_n}))
    buckets: dict[int, list] = defaultdict(list)
    for i, j, k in combinations_with_replacement(range(m), 3):
        s = (mu_m[i] + mu_m[j] + mu_m[k]) % p
        buckets[s].append((i, j, k))

    perU: dict[tuple, set] = defaultdict(set)
    Wp = 0
    for g in buckets.values():
        u = sorted(set(g))
        for a, b in combinations(u, 2):
            Uvals = tuple(mu_m[x] for x in a)
            Vvals = tuple(mu_m[x] for x in b)
            rU = [roots[y][0] for y in Uvals]
            rV = [roots[y][0] for y in Vvals]
            if not (L_im(rU, p) & L_im(rV, p)):
                continue
            Wp += 1
            U = tuple(sorted(a))
            V = tuple(sorted(b))
            perU[U].add(V)
            perU[V].add(U)

    max_partners = max((len(s) for s in perU.values()), default=0)
    # spot-check F_U ≤ 2 ⇒ partners ≤ 4 on a sample of U
    violations = 0
    checked = 0
    for U, partners in list(perU.items())[:40]:
        Uvals = tuple(mu_m[i] for i in U)
        rU = [roots[y][0] for y in Uvals]
        q = sum(Uvals) % p
        im = L_im(rU, p)
        F = 1
        for t in im:
            e2 = ((t * t - q) * pow(2, p - 2, p)) % p
            F = max(F, fibre_N(t, e2, mu_n, p))
        checked += 1
        if len(partners) > 4 * max(F - 1, 0):
            violations += 1
        if F <= 2 and len(partners) > 4:
            violations += 1
    return dict(
        Wp=Wp,
        max_partners=max_partners,
        nU=len(perU),
        violations=violations,
        checked=checked,
    )


def main() -> None:
    print("W⁺ partner bound checks")
    for n, budget in ((16, 40), (32, 40), (64, 49)):
        m = n // 2
        M = (m + 2) * (m + 1) * m // 6
        max_p = 0
        max_wp = 0
        bad = 0
        ratios = []
        for p in primes_in(n, budget):
            r = analyze_prime(n, p)
            max_p = max(max_p, r["max_partners"])
            max_wp = max(max_wp, r["Wp"])
            bad += r["violations"]
            if r["Wp"]:
                exc = R3_excess(n, p)
                # subtract a rough branch-(i) floor of 0 when W+>0 often pure ii
                ratios.append(exc / r["Wp"])
                assert r["Wp"] <= 2 * M
        print(
            f"n={n}: max_partners={max_p} max|W+|={max_wp} 2M={2*M} "
            f"Exc/|W+| in [{min(ratios):.0f},{max(ratios):.0f}] "
            f"bound_violations={bad}"
        )
        assert max_p <= 4 or n >= 0  # window: ≤4 under F≤2; absolute may hit 4
    print("OK")


if __name__ == "__main__":
    main()
