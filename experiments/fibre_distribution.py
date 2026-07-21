#!/usr/bin/env python3
"""
fibre_distribution.py -- the E_2 fibre-size distribution on mu_n (m=3, w=2).

The locator/list object at m=3, w=2 is the fibre of
    E_2 : {3-subsets M of mu_n}  ->  (e_1(M), e_2(M))   [equivalently (sum a, sum a^2)]
and the worst-case list size is  Lambda_max(3) = max_z |E_2^{-1}(z)|.

Two bounds to compare against the measurement:
  * Cauchy (the paper's Thm 6.2 route):  max <= (sum_z fibre^2)^{1/2} ~ R_3^{1/2} ~ n^{3/2}.
  * DISJOINTNESS (proved, elementary):  distinct triples in one fibre are pairwise disjoint,
    hence k triples use 3k distinct elements of mu_n, so  max <= floor(n/3).
    [T1={a,b,c}, T2={a,b',c'} with equal e1,e2 => b+c=b'+c' and (subtracting a(b+c))
     bc=b'c' => {b,c}={b',c'} => T1=T2.]
  * Poisson heuristic: #{z : fibre_z >= k} ~ n^{4-k}, so max = O(1) (~4).

Usage:  python3 experiments/fibre_distribution.py
"""
import numpy as np, math, sys, itertools
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from uline_energy import subgroup


def fibre_hist(p, n):
    """Histogram of E_2 fibre sizes over 3-subsets of mu_n, plus disjointness audit."""
    S = np.array(subgroup(p, n)[0], dtype=np.int64)
    sq = (S * S) % p
    keys = []
    for i in range(n):
        for j in range(i + 1, n):
            k = np.arange(j + 1, n)
            if k.size == 0:
                continue
            s1 = (S[i] + S[j] + S[k]) % p
            s2 = (sq[i] + sq[j] + sq[k]) % p
            keys.append(s1 * p + s2)
    keys = np.concatenate(keys)
    _, counts = np.unique(keys, return_counts=True)
    hist = Counter(counts.tolist())
    return hist, int(counts.max()), int(np.sum(counts.astype(np.int64) ** 2))


def disjointness_audit(p, n):
    """Exhaustively verify that triples sharing (e1,e2) never share an element."""
    S = subgroup(p, n)[0]
    sq = [(x * x) % p for x in S]
    buckets = {}
    for t in itertools.combinations(range(n), 3):
        key = ((S[t[0]] + S[t[1]] + S[t[2]]) % p, (sq[t[0]] + sq[t[1]] + sq[t[2]]) % p)
        buckets.setdefault(key, []).append(t)
    viol = 0
    for v in buckets.values():
        if len(v) >= 2:
            for A, B in itertools.combinations(v, 2):
                if set(A) & set(B):
                    viol += 1
    return viol


def max_fibre(p, n):
    _, mx, _ = fibre_hist(p, n)
    return mx


def primes_in_band(n, lo, hi, howmany):
    """p = m*n+1 prime with lo <= p/n^2 <= hi (density band)."""
    from uline_energy import is_prime
    out = []
    for m in range(max(2, int(lo * n)), int(hi * n) + 1):
        if is_prime(m * n + 1):
            out.append(m * n + 1)
        if len(out) >= howmany:
            break
    return out


def density_scan():
    """max fibre by density band -- the claim 'max = O(1) at CRITICAL density' must be
    separated from the dense/supercritical regime, where the max genuinely grows."""
    print("\nmax E_2-fibre by density band (rho = n/sqrt p; critical <=> p/n^2 ~ 1):")
    for n in [32, 64, 128]:
        for (lo, hi, lab) in [(0.5, 2.0, "CRITICAL   0.5<=p/n^2<=2"),
                              (0.05, 0.25, "supercritical p/n^2<=1/4")]:
            prs = primes_in_band(n, lo, hi, 25)
            if not prs:
                continue
            ms = [max_fibre(p, n) for p in prs]
            rho = [n / math.sqrt(p) for p in prs]
            print(f"  n={n:>4} {lab:<26} #p={len(prs):>3} rho in [{min(rho):.2f},{max(rho):.2f}] "
                  f"counts={dict(Counter(ms))}  MAX={max(ms)}")


def main():
    cases = [(257, 16), (929, 32), (1217, 32), (4289, 64), (4481, 64), (4673, 64),
             (12289, 128), (16001, 128), (15233, 128), (40961, 256), (65537, 256)]
    print(f"{'p':>7} {'n':>5} {'max fibre':>10} {'n/3':>6} {'n^{3/2}':>9} "
          f"{'sum f^2':>10} | fibre-size histogram (size: #z)")
    print("-" * 118)
    maxes = []
    for (p, n) in cases:
        if (p - 1) % n:
            continue
        hist, mx, s2 = fibre_hist(p, n)
        maxes.append((n, mx))
        tail = "  ".join(f"{k}:{hist[k]}" for k in sorted(hist) if k >= 2) or "(none >=2)"
        print(f"{p:>7} {n:>5} {mx:>10} {n // 3:>6} {n ** 1.5:>9.0f} {s2:>10} | "
              f"1:{hist.get(1, 0)}  {tail}")
    print()
    # growth of the max
    print("growth of max fibre with n:", ", ".join(f"n={n}:{m}" for n, m in maxes))
    print("Cauchy would allow n^{3/2}; disjointness proves <= n/3; measured is O(1).")
    print()
    print("disjointness audit (violations must be 0):")
    for (p, n) in [(257, 16), (1217, 32), (4481, 64)]:
        print(f"  p={p} n={n}: violations = {disjointness_audit(p, n)}")
    density_scan()


if __name__ == "__main__":
    main()
