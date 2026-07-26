#!/usr/bin/env python3
"""T_2 census — the tail mass in the split sum_z C(h,2) <= (H-1)M/2 + (h_max-1)T_H/2.

    T_H := sum over fibres with h(z) > H of h(z),     H = 2  ->  T_2 = sum_{h>=3} h

The split (elementary) makes Conj:SA <== (h_max-1)*T_2 = O(n^3), with the free
term M/2 = C(n+2,3)/2 ~ n^3/12 unconditional. So h_max enters ONLY multiplied by
T_2, and the live question is the tail, not the max.

Two open points this census addresses:

  * n = 2^v: is T_2 = 0 (equivalently h_max <= 2)? Measured 0 through n = 192.
  * 3 | n:   "T_2 = n/3 exactly" holds at n = 12,24,48,96 and BREAKS at n = 192
             (sup_p T_2 = 2752 vs 64, off-(0,0), at 2 of 143 primes). Does the
             break persist, and does the tail term stay below the free term?

Everything is exact integer arithmetic over the FULL window p = 1 (mod n),
n^2 < p < 4n^2, every prime, no sampling. The bound is checked against the
directly computed sum_z C(h,2), so the split is validated numerically as well.

Usage:
    python3 experiments/c1_T2_census.py --n 256 384
"""

import argparse
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from c1_interval_vs_mu_ladder import (            # noqa: E402
    multiset_indices, primitive_root, sieve, window_primes)


def mu_elements(n, p):
    """The n-th roots of unity in F_p, as ω^0..ω^{n-1}.

    Asserts the order is exactly n. Guards the primitivity bug that bit the
    non-2-power path elsewhere: g^((p-1)/n) has order n only when g is a genuine
    primitive root, and for composite n a wrong generator silently collapses the
    domain.
    """
    g = primitive_root(p)
    w = pow(g, (p - 1) // n, p)
    x = np.empty(n, dtype=np.int64)
    cur = 1
    for t in range(n):
        x[t] = cur
        cur = cur * w % p
    assert len(np.unique(x)) == n, f"mu_{n} not faithful at p={p}"
    return x


def fibre_stats(n, p, idx, o):
    """One prime: the full fibre-size profile of (p_1, p_2) on 3-multisets."""
    i_a, j_a, k_a = idx
    x = mu_elements(n, p)
    x2 = x * x % p
    s1 = (x[i_a] + x[j_a] + x[k_a]) % p
    s2 = (x2[i_a] + x2[j_a] + x2[k_a]) % p
    codes = s1 * p + s2
    order = np.argsort(codes, kind="stable")
    c = codes[order]
    starts = np.flatnonzero(np.r_[True, c[1:] != c[:-1]])
    ends = np.r_[starts[1:], c.size]
    h = (ends - starts).astype(np.int64)
    at_zero = c[starts] == 0

    big = h >= 3
    T2 = int(h[big].sum())
    T2_zero = int(h[big & at_zero].sum())
    T2_off = int(h[big & ~at_zero].sum())
    sum_C = int((h * (h - 1) // 2).sum())            # the actual target
    h_max = int(h.max())
    h_off = int(h[~at_zero].max()) if (~at_zero).any() else 0
    h_zero = int(h[at_zero].max()) if at_zero.any() else 0

    # Exc = 2 * sum over colliding pairs of o(A)o(B) = sum_z G^2 - sum_A o^2
    ow = o[order]
    G = np.add.reduceat(ow, starts)
    sq = np.add.reduceat(ow.astype(np.float64) ** 2, starts)
    exc = float((G.astype(np.float64) ** 2 - sq).sum())

    return {"T2": T2, "T2_zero": T2_zero, "T2_off": T2_off, "sum_C": sum_C,
            "h_max": h_max, "h_off": h_off, "h_zero": h_zero, "exc": exc}


def run(ns):
    for n in ns:
        n3 = n ** 3
        M = math.comb(n + 2, 3)
        free = M / 2 / n3
        kind = ("2-power" if n & (n - 1) == 0 else
                ("3|n" if n % 3 == 0 else "odd multiplier"))
        print("=" * 104)
        print(f"n = {n}  ({kind})   M = C(n+2,3) = {M:,}   "
              f"free term M/2 = {free:.4f} n^3   n/3 = {n//3 if n%3==0 else '-'}")
        print("=" * 104)
        primes = sieve(4 * n * n + 10)
        ps = window_primes(n, primes)
        i_a, j_a, k_a, o = multiset_indices(n)
        idx = (i_a, j_a, k_a)
        print(f"{len(ps)} primes in the full window "
              f"({n*n} < p < {4*n*n})\n")
        print(f"{'p':>8} {'p/n^2':>6} {'T_2':>8} {'off(0,0)':>9} {'h_max':>6} "
              f"{'h_off':>6} {'sumC/n^3':>9} {'tail/n^3':>9} {'bound/n^3':>10} "
              f"{'Exc/n^3':>8}")
        rows = []
        for p in ps:
            r = fibre_stats(n, p, idx, o)
            tail = (r["h_max"] - 1) * r["T2"] / 2 / n3
            bound = free + tail
            rows.append((p, r, tail, bound))
            if r["T2_off"] or r["T2"] > (n // 3 if n % 3 == 0 else 0) or \
                    r["h_max"] > 2 and n % 3 != 0:
                print(f"{p:>8} {p/n/n:>6.2f} {r['T2']:>8} {r['T2_off']:>9} "
                      f"{r['h_max']:>6} {r['h_off']:>6} "
                      f"{r['sum_C']/n3:>9.5f} {tail:>9.5f} {bound:>10.5f} "
                      f"{r['exc']/n3:>8.5f}   <-- tail off (0,0)"
                      if r["T2_off"] else
                      f"{p:>8} {p/n/n:>6.2f} {r['T2']:>8} {r['T2_off']:>9} "
                      f"{r['h_max']:>6} {r['h_off']:>6} "
                      f"{r['sum_C']/n3:>9.5f} {tail:>9.5f} {bound:>10.5f} "
                      f"{r['exc']/n3:>8.5f}")
                sys.stdout.flush()

        supT2 = max(r["T2"] for _, r, _, _ in rows)
        supoff = max(r["T2_off"] for _, r, _, _ in rows)
        suph = max(r["h_max"] for _, r, _, _ in rows)
        suphoff = max(r["h_off"] for _, r, _, _ in rows)
        supC = max(r["sum_C"] for _, r, _, _ in rows) / n3
        suptail = max(t for _, _, t, _ in rows)
        supbound = max(b for _, _, _, b in rows)
        nz = sum(1 for _, r, _, _ in rows if r["T2_off"] > 0)
        zerohit = sum(1 for _, r, _, _ in rows if r["h_zero"] > 0)

        print()
        print(f"  sup_p T_2               = {supT2:>10}"
              + (f"   (n/3 = {n//3},  n^2 = {n*n})" if n % 3 == 0
                 else f"   (n^2 = {n*n})"))
        print(f"  sup_p T_2 off (0,0)     = {supoff:>10}   "
              f"[{nz}/{len(rows)} primes have any]")
        print(f"  sup_p h_max             = {suph:>10}")
        print(f"  sup_p h_max off (0,0)   = {suphoff:>10}")
        print(f"  primes with (0,0) hit   = {zerohit:>10}/{len(rows)}")
        print()
        print(f"  sup_p sum_z C(h,2)/n^3  = {supC:>10.5f}   <- the actual target")
        print(f"  free term M/2      /n^3 = {free:>10.5f}")
        print(f"  sup_p tail term    /n^3 = {suptail:>10.5f}"
              f"   (ratio free/tail = "
              f"{free/suptail if suptail else float('inf'):.1f}x)")
        print(f"  sup_p BOUND        /n^3 = {supbound:>10.5f}   "
              f"[valid: {all(r['sum_C']/n3 <= b + 1e-9 for _, r, _, b in rows)}]")
        print(f"  sup_p Exc          /n^3 = "
              f"{max(r['exc'] for _, r, _, _ in rows)/n3:>10.5f}")
        print(f"  window sum Exc     /n^3 = "
              f"{sum(r['exc'] for _, r, _, _ in rows)/n3:>10.5f}")
        print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[256, 384])
    args = ap.parse_args()
    run(args.n)


if __name__ == "__main__":
    main()
