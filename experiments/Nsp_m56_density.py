#!/usr/bin/env python3
"""
Nsp_m56_density.py -- does the m=4 answer ("N_sp is a pure density effect,
governed by the size of p, with no arithmetic anomaly") extend to m = 5, 6, ...?

The m=4 density law N_sp ~ n^3/(24 p^2) is exactly the naive count
   E[#{m-subsets of mu_n with p1 = p2 = 0}] = C(n,m)/p^2
divided by the orbit size n (since C(n,4)/n ~ n^3/24).  So the general
prediction is

      rho(n,m,p) := C(n,m) / (n p^2)         [expected N_sp]

with the char-0 term Lambda_0 = C(n/4, m/4) (0 unless 4|m) removed separately.

Counts are EXACT, by meet-in-the-middle over mu_n split in half.
Usage: python3 experiments/Nsp_m56_density.py
"""
import sys, math
import numpy as np
from sympy import isprime

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import mu_list, g00_mitm, lambda0, nsp_m4


def rho(n, m, p):
    return math.comb(n, m) / (n * p ** 2)


def run(n, ms, pmax):
    ps = [k * n + 1 for k in range(1, pmax // n + 1) if isprime(k * n + 1)]
    print(f"\n=== n = {n},  all {len(ps)} primes p = 1 mod n with p <= {pmax} ===")
    for m in ms:
        l0 = lambda0(n, m)
        print(f"\n  m = {m}   Lambda_0 = {l0}   C(n,m) = {math.comb(n,m)}")
        print(f"  {'p':>8}{'G(0,0)':>10}{'N_sp':>8}{'rho pred':>10}{'ratio':>8}"
              f"{'int?':>6}{'3|p-1':>7}")
        obs, exp = [], []
        for p in ps:
            S = mu_list(p, n)
            g = g00_mitm(p, n, m, S)
            num = g - l0
            integral = (num % n == 0)
            nsp = num // n if integral else num / n
            r = rho(n, m, p)
            if m == 4:
                chk = nsp_m4(p, n, S)[0]
                assert chk == nsp, (n, m, p, chk, nsp)
            obs.append(nsp); exp.append(r)
            if r > 0.02 or nsp:
                print(f"  {p:>8}{g:>10}{nsp:>8}{r:>10.3f}{nsp/r if r else 0:>8.3f}"
                      f"{'Y' if integral else 'N!':>6}"
                      f"{'yes' if (p-1)%3==0 else 'no':>7}")
        o, e = np.array(obs, float), np.array(exp, float)
        print(f"    -> sum N_sp = {o.sum():.0f}, sum rho = {e.sum():.1f}, "
              f"global O/E = {o.sum()/max(e.sum(),1e-9):.3f}, max N_sp = {o.max():.0f}"
              f" at p = {ps[int(np.argmax(o))]}")
        t3 = np.array([(p - 1) % 3 == 0 for p in ps])
        if t3.any() and (~t3).any():
            print(f"    -> 3|p-1: O/E = {o[t3].sum()/max(e[t3].sum(),1e-9):.3f} "
                  f"(sumN={o[t3].sum():.0f}, exp={e[t3].sum():.1f})   |   "
                  f"3 nmid p-1: O/E = {o[~t3].sum()/max(e[~t3].sum(),1e-9):.3f} "
                  f"(sumN={o[~t3].sum():.0f}, exp={e[~t3].sum():.1f})")


if __name__ == "__main__":
    print("N_sp beyond m=4: is it still pure density?  (exact meet-in-the-middle)")
    run(32, (4, 5, 6, 7, 8), 6000)
    run(64, (4, 5, 6), 3000)
