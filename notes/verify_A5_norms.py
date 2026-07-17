"""Empirical probe for Conjecture A.5: dyadic spreading of prime factors of
cyclotomic norms N(α_τ) among p ≡ 1 (mod s).

For fixed s=2^v the set {N(α_τ)} is finite. A.5 asserts that the Ω-mass of
these integers on primes p≡1(s) is equidistributed across dyadic windows.

Norms are computed as ∏_{(a,s)=1} σ_a(α) in ℂ and rounded (exact for small s;
cross-checked against multiplication-matrix dets on a sample).

Mertens comparison: expected bucket weight ∝ Σ_{p≡1(s), p∈I} 1/p on the
occupied support (not flat-in-log).
"""
from __future__ import annotations

import cmath
import itertools
import math
import time
from collections import Counter, defaultdict

from sympy import factorint, primerange


def is_forced_weight4(exps: list[int], s: int) -> bool:
    """Lam–Leung for s=2^v: vanishing iff multiset is a union of antipodal pairs."""
    for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
        if (exps[a] - exps[b]) % s == s // 2 and (exps[c] - exps[d]) % s == s // 2:
            return True
    return False


def ordered_multiplicity(exps: tuple[int, ...]) -> int:
    """Number of ordered 4-tuples realizing this multiset."""
    c = Counter(exps)
    n = math.factorial(len(exps))
    for v in c.values():
        n //= math.factorial(v)
    return n


def cyclotomic_norm_weight4(exps: list[int] | tuple[int, ...], s: int) -> int:
    """N_{Q(ζ_s)/Q}(Σ ζ^{e}) via Galois product in ℂ, rounded to ℤ."""
    units = [a for a in range(1, s) if math.gcd(a, s) == 1]
    ang = 2 * math.pi / s
    prod = 1 + 0j
    for a in units:
        z = 0j
        for e in exps:
            z += cmath.exp(1j * ang * a * e)
        prod *= z
    # algebraic integer ⇒ product ∈ ℤ; take nearest int of real part
    return int(round(prod.real))


def mertens_weights(s: int, buckets: list[int]) -> dict[int, float]:
    """Σ 1/p for p≡1(s) in each dyadic bucket [2^b, 2^{b+1})."""
    if not buckets:
        return {}
    lo = 2 ** min(buckets)
    hi = 2 ** (max(buckets) + 1)
    w: dict[int, float] = defaultdict(float)
    for p in primerange(lo, hi):
        if p % s == 1:
            w[int(math.log2(p))] += 1.0 / p
    return dict(w)


def run(s: int) -> dict:
    assert s >= 4 and (s & (s - 1)) == 0
    t0 = time.perf_counter()
    print(f"=== Conjecture A.5 probe: s={s}, m=4 ===")
    # unique |N| with multiplicity (orbit duplicates collapse for factoring)
    norm_mult: Counter[int] = Counter()
    forced = 0
    zero_norm = 0
    n_ordered = 0
    for exps in itertools.combinations_with_replacement(range(s), 4):
        mult = ordered_multiplicity(exps)
        n_ordered += mult
        if is_forced_weight4(list(exps), s):
            forced += mult
            continue
        N = abs(cyclotomic_norm_weight4(exps, s))
        if N == 0:
            zero_norm += mult
            continue
        norm_mult[N] += mult
    assert n_ordered == s**4
    n_norms = sum(norm_mult.values())
    print(
        f"non-forced norms: {n_norms}  unique |N|: {len(norm_mult)}  "
        f"forced≈{forced}  N=0 unexpected={zero_norm}"
    )
    bucket: dict[int, int] = defaultdict(int)
    total_omega = 0
    for N, mult in norm_mult.items():
        for p, v in factorint(N).items():
            if p % s == 1:
                mass = v * mult
                bucket[int(math.log2(p))] += mass
                total_omega += mass
    print(f"total Ω-mass on p≡1(mod s): {total_omega}")
    # Mertens on occupied Ω-buckets only (same convention as s=8/16 table).
    mw = mertens_weights(s, sorted(bucket))
    mertens_total = sum(mw.get(b, 0.0) for b in bucket)
    print(
        f"{'bucket':>8} {'p-range':>20} {'Ω-mass':>8} {'frac':>8} "
        f"{'Mertens':>8} {'obs/M':>8}"
    )
    ratios: dict[int, float] = {}
    for b in sorted(bucket):
        lo, hi = 2**b, 2 ** (b + 1)
        mass = bucket[b]
        frac = mass / total_omega if total_omega else 0.0
        mfrac = (mw.get(b, 0.0) / mertens_total) if mertens_total else 0.0
        ratio = (frac / mfrac) if mfrac > 0 else float("inf")
        ratios[b] = ratio
        print(
            f"{b:>8} [{lo:>8},{hi:>8}) {mass:>8} {frac:>8.4f} "
            f"{mfrac:>8.4f} {ratio:>8.2f}×"
        )
    elapsed = time.perf_counter() - t0
    summary: dict = {
        "s": s,
        "n_norms": n_norms,
        "forced": forced,
        "total_omega_1mod_s": total_omega,
        "bucket": dict(bucket),
        "obs_over_mertens": ratios,
        "elapsed_s": elapsed,
    }
    if total_omega and bucket:
        bs = sorted(bucket)
        span = bs[-1] - bs[0] + 1
        max_over_mean = max(bucket.values()) / (total_omega / span)
        print(
            f"occupied dyadic span={span}; flat frac={1/span:.4f}; "
            f"max/mean={max_over_mean:.2f}; elapsed={elapsed:.2f}s"
        )
        summary["span"] = span
        summary["max_over_mean"] = max_over_mean
    return summary


if __name__ == "__main__":
    import sys

    ss = [int(a) for a in sys.argv[1:]] or [8, 16]
    for s in ss:
        run(s)
        print()
