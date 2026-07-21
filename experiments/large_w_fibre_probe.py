#!/usr/bin/env python3
"""
large_w_fibre_probe.py -- decisive probe of the max fibre at w = Theta(n).

Reformulation (coordinator): subsets M of mu_n with |M|=m  <->  monic degree-m divisors
sigma_M | X^n - 1.  Sharing the top w elementary symmetric functions  <=>  sigma_M - sigma_M'
has degree < k = m-w, i.e. sigma_M lies in a fixed k-flat of coefficient space.
   Lambda_max(m,w) = max over k-flats of #{monic degree-m divisors of X^n-1 in the flat}.
Annealed A = C(n,m)/p^w.  Interior band: 1-sqrt(rho) < delta < 1-rho, rho=(m-w)/n, delta=1-m/n.

Two regimes compared:
  * p ~ n^2   (the prize regime)
  * p huge    (char-0 proxy: mod-p-only coincidences are negligible, so the measured
               fibre is essentially the CHARACTERISTIC-ZERO fibre)
If the char-0 fibre is already super-polynomial in the interior band, the interior-band
conjecture is FALSE and no method can prove it.
"""
import sys
from itertools import combinations
from collections import Counter
from math import comb
from sympy import isprime, primitive_root


def subgroup(p, n):
    g = int(primitive_root(p))
    h = pow(g, (p - 1) // n, p)
    return [pow(h, k, p) for k in range(n)]


def topw_coeffs(M, w, p):
    """top w coefficients (after the monic leading 1) of prod (X - a), a in M, mod p"""
    coeffs = [1]                      # highest first
    for a in M:
        new = coeffs + [0]
        for i in range(1, len(new)):
            new[i] = (new[i] - a * coeffs[i - 1]) % p
        coeffs = new
    return tuple(coeffs[1:w + 1])


def probe(p, n, m, w):
    mu = subgroup(p, n)
    cnt = Counter()
    for M in combinations(mu, m):
        cnt[topw_coeffs(M, w, p)] += 1
    lam = max(cnt.values())
    total = comb(n, m)
    A = total / p ** w
    k = m - w
    rho = k / n
    delta = 1 - m / n
    johnson = 1 - rho ** 0.5
    cap = 1 - rho
    band = "INTERIOR" if johnson < delta < cap else ("<=Johnson" if delta <= johnson else ">=cap")
    return dict(lam=lam, total=total, A=A, rho=rho, delta=delta, J=johnson, cap=cap,
                band=band, nfib=len(cnt))


def main():
    print("Lambda_max at w = Theta(n).  'A' = annealed C(n,m)/p^w.  band from (rho,delta).")
    print()
    for (n, plist) in [(16, [257, (1 << 61) - 1]), (20, [281, None])]:
        for p in plist:
            if p is None:
                # large prime = 1 mod n (char-0 proxy)
                q = 10 ** 9
                while True:
                    q += 1
                    if (q - 1) % n == 0 and isprime(q):
                        p = q; break
            if (p - 1) % n or not isprime(p):
                continue
            tag = "prize p~n^2" if p < 10 * n * n else "char-0 proxy (p huge)"
            print(f"=== n={n}  p={p}  [{tag}] ===")
            print(f"{'m':>3} {'w':>3} {'k':>3} {'rho':>5} {'delta':>6} {'band':>9} "
                  f"{'C(n,m)':>9} {'Lambda_max':>10} {'A':>12} {'Lam/A':>10}")
            for m in range(max(2, n // 2 - 2), n - 1):
                for w in range(1, m):
                    k = m - w
                    if k < 1: continue
                    rho = k / n; delta = 1 - m / n
                    if not (1 - rho ** 0.5 < delta < 1 - rho):   # interior band only
                        continue
                    if comb(n, m) > 400000:
                        continue
                    r = probe(p, n, m, w)
                    ratio = r['lam'] / r['A'] if r['A'] > 0 else float('inf')
                    print(f"{m:>3} {w:>3} {k:>3} {r['rho']:>5.3f} {r['delta']:>6.3f} "
                          f"{r['band']:>9} {r['total']:>9} {r['lam']:>10} {r['A']:>12.3e} "
                          f"{ratio:>10.3g}")
            print()


if __name__ == "__main__":
    main()
