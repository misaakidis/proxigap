"""Off-diagonal pair-vanishing sanity (Lemma A.5.2* / §A.5.3 / Conjecture A.5.3*).

Among distinct Γ-orbits of non-forced weight-4 tuples, measure
gcd(|N(α_τ)|, |N(α_τ')|) on primes p≡1 (mod s).

By Lemma A.5.3.2, only pairs whose good-gcd has a prime factor > X can feed
Off in the window P_X; at the TZ edge X = s^{12/5}.

Uses exact norms via Res(Φ_s, Σ x^{e_i}). Default s∈{8,16,32}.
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
    X_tz = float(s) ** (12 / 5)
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
    large_primes: set[int] = set()  # p ≡ 1(s) and p > X_tz
    n_share = 0
    n_share_large = 0
    sum_log_D = 0.0
    sum_log_D_large = 0.0  # only p>X_tz factors of good gcd
    max_D = 1
    for (_o1, N1), (_o2, N2) in combinations(by_orb.items(), 2):
        g = math.gcd(N1, N2)
        D = 1
        D_large = 1
        for p, v in sp.factorint(g).items():
            if p % s == 1:
                D *= p**v
                shared_primes.add(p)
                if p > X_tz:
                    D_large *= p**v
                    large_primes.add(p)
        if D > 1:
            n_share += 1
            sum_log_D += math.log(D)
            max_D = max(max_D, D)
        if D_large > 1:
            n_share_large += 1
            sum_log_D_large += math.log(D_large)

    budget0 = float(s) ** 8
    out = {
        "s": s,
        "X_tz": X_tz,
        "orbits": n_orb,
        "pairs": n_pairs,
        "pairs_sharing_p_1mod_s": n_share,
        "pairs_sharing_p_gt_Xtz": n_share_large,
        "shared_primes": sorted(shared_primes),
        "large_primes": sorted(large_primes),
        "max_good_gcd": max_D,
        "sum_log_good_gcd": sum_log_D,
        "sum_log_large": sum_log_D_large,
        "avg_log_good_gcd": sum_log_D / max(n_pairs, 1),
    }
    print(
        f"s={s}: X_tz≈{X_tz:.1f} orbits={n_orb} pairs={n_pairs} "
        f"share={n_share} share>X={n_share_large} "
        f"sum_logD={sum_log_D:.2f} sum_logD(>X)={sum_log_D_large:.2f} "
        f"sum/s^8={sum_log_D / budget0:.3e} "
        f"sum(>X)/s^8={sum_log_D_large / budget0:.3e} "
        f"large_p={out['large_primes']}"
    )
    return out


if __name__ == "__main__":
    import sys

    ss = [int(a) for a in sys.argv[1:]] or [8, 16, 32]
    for s in ss:
        analyze(s)
