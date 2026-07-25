#!/usr/bin/env python3
r"""Sparse Norm census in the Conj:SA window — Lemma F completeness probe.

At n=2^v, enumerate f with support in [0, n/2), size ≤5, coeffs in
{-2,-1,1,2} (at most one |coeff|=2). Record monoprime odd parts
q ≡ 1 (mod n) in [n², 4n²] and their 2-adic valuations v₂(|N|).

Finding (n=32): among the 23 window primes ≡1 mod 32,
  {q : ∃ sparse f with |N(f)| = 2⁹·q or 2¹⁰·q}
equals exactly the 7 W_auto packages. So the high 2-power sparse Norm
filter selects W_auto with no extras and no misses.

See notes/c1_automatic_norms.md §3.3.
"""
from __future__ import annotations

import itertools
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import factor_int  # noqa: E402
from norm_rung_check import norm_fD  # noqa: E402

# Empirically observed W_auto package valuations at n=32.
N32_WAUTO = {
    1217: 10,
    1249: 10,
    2273: 9,
    2593: 9,
    2689: 9,
    3137: 9,
    4001: 9,
}
N32_WBOTH = {1217: 2, 1249: 2, 1409: 1, 2113: 3}


def is_prime(q: int) -> bool:
    if q < 2:
        return False
    if q % 2 == 0:
        return q == 2
    i = 3
    while i * i <= q:
        if q % i == 0:
            return False
        i += 2
    return True


def window_primes(n: int) -> list[int]:
    lo, hi = n * n, 4 * n * n
    return [q for q in range(lo | 1, hi + 1, 2) if is_prime(q) and q % n == 1]


def sparse_v2_census(n: int, max_support: int = 5) -> dict[int, set[int]]:
    """q → {v₂ : ∃ sparse f with |N| = 2^v · q}."""
    half = n // 2
    win = set(window_primes(n))
    v2s: dict[int, set[int]] = defaultdict(set)
    for k in range(1, max_support + 1):
        for idxs in itertools.combinations(range(1, half), k - 1):
            for cs in itertools.product([-2, -1, 1, 2], repeat=k - 1):
                if sum(abs(c) == 2 for c in cs) > 1:
                    continue
                for c0 in (1, 2):
                    if c0 == 2 and any(abs(c) == 2 for c in cs):
                        continue
                    f = {0: c0}
                    for i, e in enumerate(idxs):
                        f[e] = cs[i]
                    N = abs(norm_fD(f, n))
                    v = 0
                    o = N
                    while o % 2 == 0:
                        o //= 2
                        v += 1
                    if o in win:
                        v2s[o].add(v)
    return dict(v2s)


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
    n = 1 << v
    t0 = time.time()
    win = window_primes(n)
    print(f"=== sparse window census n={n} ===")
    print(f"#primes ≡1 mod {n} in [{n*n},{4*n*n}]: {len(win)}")
    print(f"primes: {win}")

    v2s = sparse_v2_census(n)
    print(f"sparse census [{time.time()-t0:.1f}s]; "
          f"#primes hit: {sum(1 for q in win if q in v2s)}/{len(win)}")

    print("\nv₂ profiles (monoprime sparse Norms):")
    for q in win:
        print(f"  q={q:5d}  v2={sorted(v2s.get(q, []))}")

    if n == 32:
        auto_vals = {9, 10}
        cand = [q for q in win if v2s.get(q, set()) & auto_vals]
        print(f"\nW_auto filter v2∈{{9,10}}: {cand}")
        print(f"  equals known W_auto? {set(cand) == set(N32_WAUTO)}")
        print(f"  known W_auto: {sorted(N32_WAUTO)}")

        both_vals = {1, 2, 3}
        both_cand = [q for q in win if v2s.get(q, set()) & both_vals]
        print(f"\nW_both exponent filter v2∈{{1,2,3}}: {len(both_cand)} primes "
              f"(too loose; need Ker(Norm)/equality)")
        print(f"  known W_both: {sorted(N32_WBOTH)}")
        print(f"  subset? {set(N32_WBOTH) <= set(both_cand)}")

        # package Norm presence
        print("\npackage Norms present in sparse class:")
        ok = True
        for q, a in sorted(N32_WAUTO.items()):
            has = a in v2s.get(q, set())
            if not has:
                ok = False
            print(f"  |N|=2^{a}·{q}: {'OK' if has else 'MISS'}")
        for q, a in sorted(N32_WBOTH.items()):
            has = a in v2s.get(q, set())
            if not has:
                ok = False
            print(f"  |N|=2^{a}·{q} (both): {'OK' if has else 'MISS'}")
        print("VERIFY", "OK" if ok and set(cand) == set(N32_WAUTO) else "FAIL")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
