"""Tiny sanity check for off-diagonal pair-vanishing (Lemma A.5.2* / §A.5.3).

For s=8 and s=16: among distinct Γ-orbits of non-forced weight-4 tuples,
which primes p≡1 (mod s) divide gcd(|N(α_τ)|, |N(α_τ')|)?

Uses exact norms via Res(Φ_s, Σ x^{e_i}). No large empirics (s≤16 only).

Expected (and observed):
  s=8:  zero off-diagonal p≡1(mod 8)
  s=16: only p∈{17,113}; 56 / 1225 orbit-pairs share such a prime
"""
from __future__ import annotations

import itertools
import math
from itertools import combinations

import sympy as sp

x = sp.symbols("x")


def is_forced_weight4(exps: list[int] | tuple[int, ...], s: int) -> bool:
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (exps[a] - exps[b]) % s == s // 2 and (exps[c] - exps[d]) % s == s // 2:
            return True
    return False


def canon_orbit(exps: tuple[int, ...], s: int) -> tuple[int, ...]:
    """Representative under Γ = (Z/s) ⋊ (Z/s)× acting on multisets."""
    best: tuple[int, ...] | None = None
    units = [u for u in range(1, s) if math.gcd(u, s) == 1]
    for u in units:
        scaled = [(u * e) % s for e in exps]
        for shift in range(s):
            key = tuple(sorted((t + shift) % s for t in scaled))
            if best is None or key < best:
                best = key
    assert best is not None
    return best


def exact_norm(exps: tuple[int, ...], s: int) -> int:
    f = sum(x**e for e in exps)
    return abs(int(sp.resultant(sp.cyclotomic_poly(s, x), f)))


def analyze(s: int) -> dict:
    assert s >= 4 and (s & (s - 1)) == 0
    by_orb: dict[tuple[int, ...], int] = {}
    for exps in itertools.combinations_with_replacement(range(s), 4):
        if is_forced_weight4(exps, s):
            continue
        N = exact_norm(exps, s)
        if N == 0:
            continue
        orb = canon_orbit(exps, s)
        if orb in by_orb:
            assert by_orb[orb] == N
        else:
            by_orb[orb] = N

    n_orb = len(by_orb)
    n_pairs = n_orb * (n_orb - 1) // 2
    shared_primes: set[int] = set()
    n_share = 0
    sum_log_D = 0.0
    max_D = 1
    for (_o1, N1), (_o2, N2) in combinations(by_orb.items(), 2):
        g = math.gcd(N1, N2)
        D = 1
        for p, v in sp.factorint(g).items():
            if p % s == 1:
                D *= p**v
                shared_primes.add(p)
        if D > 1:
            n_share += 1
            sum_log_D += math.log(D)
            max_D = max(max_D, D)

    out = {
        "s": s,
        "orbits": n_orb,
        "pairs": n_pairs,
        "pairs_sharing_p_1mod_s": n_share,
        "shared_primes": sorted(shared_primes),
        "max_good_gcd": max_D,
        "sum_log_good_gcd": sum_log_D,
        "avg_log_good_gcd": sum_log_D / max(n_pairs, 1),
    }
    # Empirics vs Conjecture A.5.3* budget s^{8+κ} (orbit-pair proxy)
    budget0 = float(s) ** 8
    print(
        f"s={s}: orbits={n_orb} pairs={n_pairs} "
        f"share_p≡1(s)={n_share} primes={out['shared_primes']} "
        f"max_D={max_D} sum_logD={sum_log_D:.2f} avg_logD={out['avg_log_good_gcd']:.4f} "
        f"sum/s^8={sum_log_D / budget0:.3e}"
    )
    return out


if __name__ == "__main__":
    import sys

    ss = [int(a) for a in sys.argv[1:]] or [8, 16]
    for s in ss:
        analyze(s)
