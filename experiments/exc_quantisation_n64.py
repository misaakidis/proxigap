#!/usr/bin/env python3
"""Test the Exc quantisation at n=64 (and 128) over the FULL window.

Main's `exc_as_a_newton_fibre_count.md` §5 flags, on 11 nonzero points at
n=16,32: Exc in {144,576,1152,2304,4608}, every value 9*2^b, all divisible by
144, and Exc/n^3 in {9/256, 9/128, 9/64} only.  It asks for n=64 before any
2-adic structure is claimed.

This script computes, per window prime:
  * Exc (via the corpus's R3_excess),
  * the colliding-fibre decomposition: #fibres, multisets per fibre, weights
    2*o(A)*o(B), and the identity Exc = 2 * sum o(A)o(B),
  * whether Exc / 9 is a power of 2, and Exc / n^3.

Usage:
  python3 experiments/exc_quantisation_n64.py 64
  python3 experiments/exc_quantisation_n64.py 16 32 64
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import combinations_with_replacement

from excess_measure_fit import R3_excess, primes_in, subgroup


def orderings(mult: tuple[int, int, int]) -> int:
    a, b, c = mult
    if a == b == c:
        return 1
    if a == b or b == c or a == c:
        return 3
    return 6


def fibre_report(n: int, p: int) -> dict:
    mu = [int(x) for x in subgroup(n, p)]
    buckets: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        buckets[(e1, e2)].append(tuple(sorted((x, y, z))))

    colliding = {e: ms for e, ms in buckets.items() if len(set(ms)) >= 2}
    exc_from_fibres = 0
    sizes = defaultdict(int)
    weights = defaultdict(int)
    for ms in colliding.values():
        uniq = sorted(set(ms))
        sizes[len(uniq)] += 1
        for A, B in combinations_with_replacement(uniq, 2):
            if A == B:
                continue
            w = 2 * orderings(A) * orderings(B)
            exc_from_fibres += w
            weights[w] += 1
    return dict(
        n_fibres=len(colliding),
        sizes=dict(sizes),
        weights=dict(weights),
        exc_from_fibres=exc_from_fibres,
    )


def is_pow2(m: int) -> bool:
    return m > 0 and (m & (m - 1)) == 0


def run(n: int) -> None:
    ps = primes_in(n, 500)
    print(f"n={n}: {len(ps)} window primes, n^3={n**3}")
    print(
        f"{'p':>7} {'Exc':>8} {'9*2^b?':>7} {'Exc/n^3':>9} "
        f"{'fibres':>7} {'/(n/2)':>7} {'allsize2':>9} {'ident':>6}"
    )
    quant_ok = True
    div_ok = True
    all_size2 = True
    ratios = set()
    quotients = set()
    max_ratio = 0.0
    for p in ps:
        exc = int(R3_excess(n, p))
        rep = fibre_report(n, p)
        ident = exc == rep["exc_from_fibres"]
        q = exc // 9 if exc % 9 == 0 else None
        pw = (q is not None) and is_pow2(q)
        nf = rep["n_fibres"]
        quot = nf / (n // 2)
        sizes_ok = set(rep["sizes"]) <= {2}
        if exc:
            ratios.add(exc / n**3)
            max_ratio = max(max_ratio, exc / n**3)
            quotients.add(nf // (n // 2) if nf % (n // 2) == 0 else None)
            if not pw:
                quant_ok = False
            if nf % (n // 2) != 0:
                div_ok = False
            if not sizes_ok:
                all_size2 = False
        print(
            f"{p:7d} {exc:8d} {str(pw):>7} {exc/n**3:9.5f} "
            f"{nf:7d} {quot:7.2f} {str(sizes_ok):>9} {str(ident):>6}"
        )
        assert ident, (n, p, exc, rep)
    print(f"\n  Exc = 2*sum o(A)o(B) identity: {len(ps)}/{len(ps)} exact")
    print(f"  quantisation Exc = 9*2^b on all nonzero: {quant_ok}")
    print(f"  #fibres divisible by n/2={n//2} on all nonzero: {div_ok}")
    print(f"  every colliding fibre has exactly 2 multisets: {all_size2}")
    print(f"  #fibres/(n/2) values (the orbit multiplicity): {sorted(quotients)}")
    print(f"  distinct Exc/n^3 values: {sorted(ratios)}")
    print(f"  max Exc/n^3 = {max_ratio:.5f}  (target: bounded)")


def main() -> None:
    ns = [int(a) for a in sys.argv[1:]] or [16, 32, 64]
    for n in ns:
        run(n)
        print()


if __name__ == "__main__":
    main()
