#!/usr/bin/env python3
"""
Nsp_small_prime_regime.py -- where the p-dependence of N_sp actually lives.

Stage 2 of Nsp_prime_dependence.py found N_sp = 0 for essentially every p
sampled log-uniformly up to 1e10.  The single exception (n=256, p=257, N_sp=10)
is p = n+1, a Fermat prime.  That is the clue: the heuristic point count is

      T  ~  #Q(F_p) * (n/p)^3  ~  n^3/p^2 ,      N_sp ~ n^3/(24 p^2)

so N_sp can only be large when p is SMALL relative to n^{3/2}.  Since
p = 1 mod n forces p >= n+1, the worst case is p = n+1 and gives N_sp ~ n/24.

There is also a TRIVIAL UNIFORM BOUND: Q is monic quadratic in c
(c^2 + (b+1)c + (b^2+b+1)), so each b in mu_n admits at most 2 values of c.
Hence T <= 2n and N_sp <= (2n-6)/24 = (n-3)/12, uniformly in p.

This script:
  (A) p_min(n) table: the smallest prime = 1 mod n, N_sp there, vs n^3/24p^2
      and vs the uniform bound (n-3)/12.  Includes the Fermat cases.
  (B) EXHAUSTIVE sweep of all primes p = 1 mod n up to X(n), for several n --
      the only regime where N_sp can be nonzero.  Records arithmetic features.
  (C) hypothesis tests on the pooled sweep: 3 | p-1 (leading guess), p mod 12,
      v2(p-1), largest prime factor of p-1, vs the density parameter n^3/p^2.

Usage: python3 experiments/Nsp_small_prime_regime.py [A|B|C|all]
"""
import sys, json, math
from collections import defaultdict

import numpy as np
from sympy import isprime, factorint

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import (mu_list, nsp_m4, sqrt_mod, smallest_primes_1_mod_n)

SCRATCH = ("/tmp/claude-1000/-home-marios-source-proxigap/"
           "3d7131ea-18f8-4c82-8e7f-ca88a2937155/scratchpad")


# ------------------------------------------------------------------ (A)

def stageA(vmax=17):
    print("=" * 96)
    print("(A)  the smallest admissible prime p_min(n) = min{p prime : p = 1 mod n}")
    print("     density prediction  N_sp ~ n^3/(24 p^2);  uniform bound  N_sp <= (n-3)/12")
    print("=" * 96)
    print(f"{'v':>3} {'n':>7} {'p_min':>9} {'p/n':>7} {'T':>8} {'2n (max)':>9} "
          f"{'N_sp':>7} {'pred n^3/24p^2':>15} {'bound (n-3)/12':>15} {'3|p-1':>6}")
    rows = []
    for v in range(4, vmax + 1):
        n = 1 << v
        p = smallest_primes_1_mod_n(n, 1)[0]
        nsp, T, _ = nsp_m4(p, n)
        pred = n ** 3 / (24 * p ** 2)
        rows.append({"v": v, "n": n, "p": p, "T": T, "N_sp": nsp, "pred": pred})
        print(f"{v:>3} {n:>7} {p:>9} {p/n:>7.2f} {T:>8} {2*n:>9} {nsp:>7} "
              f"{pred:>15.2f} {(n-3)/12:>15.2f} {'yes' if (p-1)%3==0 else 'no':>6}")
    print("\n  T <= 2n is a THEOREM: Q is monic quadratic in c, so <=2 roots per b in mu_n.")
    return rows


def stageA2():
    """The Fermat-prime family p = n+1: n = 16, 256, 65536.  The extremal case."""
    print("\n" + "=" * 96)
    print("(A2) the extremal family p = n + 1 (Fermat primes 17, 257, 65537)")
    print("=" * 96)
    print(f"{'n':>7} {'p':>7} {'T':>8} {'2n':>8} {'T/2n':>7} {'N_sp':>8} "
          f"{'(n-3)/12':>10} {'n^3/24p^2':>11}")
    for n, p in [(16, 17), (256, 257), (65536, 65537)]:
        nsp, T, _ = nsp_m4(p, n)
        print(f"{n:>7} {p:>7} {T:>8} {2*n:>8} {T/(2*n):>7.3f} {nsp:>8} "
              f"{(n-3)/12:>10.1f} {n**3/(24*p**2):>11.1f}")
    print("\n  also: n = 2^v with p = 65537 fixed (n | p-1 for all v <= 16) --")
    print(f"{'n':>7} {'p':>7} {'T':>8} {'2n':>8} {'N_sp':>8} {'n^3/24p^2':>11}")
    for v in (11, 12, 13, 14, 15, 16):
        n = 1 << v
        nsp, T, _ = nsp_m4(65537, n)
        print(f"{n:>7} {65537:>7} {T:>8} {2*n:>8} {nsp:>8} {n**3/(24*65537**2):>11.1f}")


# ------------------------------------------------------------------ (B)

def all_primes_1_mod_n(n, X):
    return [k * n + 1 for k in range(1, X // n + 1) if isprime(k * n + 1)]


def stageB(ns=(64, 128, 256, 512, 1024, 2048, 4096), out=None):
    print("\n" + "=" * 96)
    print("(B)  EXHAUSTIVE sweep: every prime p = 1 mod n with p <= n^2")
    print("     (for p >> n^{3/2} the density n^3/p^2 << 1 and N_sp is 0 a.s.)")
    print("=" * 96)
    data = {}
    for n in ns:
        X = n * n
        ps = all_primes_1_mod_n(n, X)
        rows = []
        for p in ps:
            nsp, T, Traw = nsp_m4(p, n)
            f = factorint(p - 1)
            rows.append({
                "p": p, "n": n, "N_sp": nsp, "T": T, "T_raw": Traw,
                "dens": n ** 3 / p ** 2,
                "three": 1 if (p - 1) % 3 == 0 else 0,
                "p_mod_12": p % 12, "v2": f.get(2, 0),
                "five": 1 if (p - 1) % 5 == 0 else 0,
                "lpf": max(f), "omega": len(f), "k": (p - 1) // n,
            })
        data[n] = rows
        a = np.array([r["N_sp"] for r in rows])
        d = np.array([r["dens"] for r in rows])
        print(f"  n={n:>5}  {len(ps):>4} primes p<=n^2={X:<10}  "
              f"max N_sp={a.max():>4}  mean={a.mean():.3f}  "
              f"nonzero={int((a>0).sum())}  sum N_sp={int(a.sum())}  "
              f"sum pred={d.sum()/24:.1f}")
    if out:
        with open(out, "w") as fh:
            json.dump({str(k): v for k, v in data.items()}, fh)
        print(f"\n  written to {out}")
    return data


# ------------------------------------------------------------------ (C)

def stageC(data):
    print("\n" + "=" * 96)
    print("(C)  hypothesis tests on the pooled exhaustive sweep")
    print("=" * 96)
    rows = [r for v in data.values() for r in v]
    a = np.array([r["N_sp"] for r in rows], dtype=float)
    d = np.array([r["dens"] for r in rows], dtype=float)
    print(f"  pooled sample: {len(rows)} (n,p) pairs;  "
          f"sum N_sp = {a.sum():.0f}, sum density/24 = {d.sum()/24:.1f}")
    print(f"  observed/predicted overall ratio = {a.sum()/(d.sum()/24):.3f}"
          "   [1.0 = the naive n^3/24p^2 heuristic is exactly right]")

    def split(name, mask):
        m = mask.astype(bool)
        if m.sum() == 0 or (~m).sum() == 0:
            return
        # compare OBSERVED/EXPECTED, not raw means: the two classes have
        # different p-distributions, so raw means are not comparable.
        oe1 = a[m].sum() / max(d[m].sum() / 24, 1e-12)
        oe0 = a[~m].sum() / max(d[~m].sum() / 24, 1e-12)
        print(f"  {name:<28} TRUE : N={m.sum():>4} sumN_sp={a[m].sum():>5.0f} "
              f"exp={d[m].sum()/24:>7.1f} O/E={oe1:>6.3f}   |   "
              f"FALSE: N={(~m).sum():>4} sumN_sp={a[~m].sum():>5.0f} "
              f"exp={d[~m].sum()/24:>7.1f} O/E={oe0:>6.3f}")

    print("\n  --- LEADING HYPOTHESIS: 3 | p-1 ---")
    split("3 | p-1", np.array([r["three"] for r in rows]))
    print("\n  --- other congruence / factorisation candidates ---")
    split("p = 1 mod 12", np.array([r["p_mod_12"] == 1 for r in rows]))
    split("5 | p-1", np.array([r["five"] for r in rows]))
    split("v2(p-1) > v2(n)", np.array([r["v2"] > int(math.log2(r["n"])) for r in rows]))
    split("k=(p-1)/n even", np.array([r["k"] % 2 == 0 for r in rows]))
    split("k=(p-1)/n divisible by 3", np.array([r["k"] % 3 == 0 for r in rows]))
    split("omega(p-1) >= 4", np.array([r["omega"] >= 4 for r in rows]))
    split("lpf(p-1) < sqrt(p)", np.array([r["lpf"] ** 2 < r["p"] for r in rows]))

    print("\n  --- SIZE of p relative to n (the density hypothesis) ---")
    print(f"  {'p range':<24}{'#primes':>9}{'sum N_sp':>10}{'expected':>10}{'O/E':>8}"
          f"{'max N_sp':>10}")
    edges = [(0, 1.0), (1.0, 1.15), (1.15, 1.25), (1.25, 1.4), (1.4, 1.5),
             (1.5, 1.75), (1.75, 2.01)]
    for lo, hi in edges:
        m = np.array([lo <= math.log(r["p"]) / math.log(r["n"]) < hi for r in rows])
        if m.sum() == 0:
            continue
        e = d[m].sum() / 24
        print(f"  n^{lo:.2f} <= p < n^{hi:.2f}     {m.sum():>9}{a[m].sum():>10.0f}"
              f"{e:>10.1f}{a[m].sum()/max(e,1e-12):>8.3f}{a[m].max():>10.0f}")

    print("\n  --- HEAVY TAIL: primes whose N_sp most exceeds the density prediction ---")
    exc = [(r["N_sp"] - r["dens"] / 24, r) for r in rows if r["N_sp"] > 0]
    exc.sort(key=lambda t: -t[0])
    print(f"  {'n':>6}{'p':>10}{'p/n':>8}{'N_sp':>6}{'pred':>8}{'excess':>9}"
          f"{'3|p-1':>7}{'p mod 12':>9}{'k':>6}")
    for _, r in exc[:25]:
        print(f"  {r['n']:>6}{r['p']:>10}{r['p']/r['n']:>8.2f}{r['N_sp']:>6}"
              f"{r['dens']/24:>8.3f}{r['N_sp']-r['dens']/24:>9.3f}"
              f"{'yes' if r['three'] else 'no':>7}{r['p_mod_12']:>9}{r['k']:>6}")
    print(f"\n  # of (n,p) with N_sp > 0 : {len(exc)} / {len(rows)}")
    print(f"  max N_sp over the whole sweep: {a.max():.0f}")

    print("\n  --- distribution of N_sp, and Poisson comparison ---")
    hist = np.bincount(np.array([r['N_sp'] for r in rows]))
    print(f"  histogram of N_sp: {hist.tolist()}")
    lam = d.sum() / 24 / len(rows)
    print(f"  mean density-predicted rate lambda = {lam:.4f}; "
          f"Poisson(lambda) would give {len(rows)*lam*math.exp(-lam):.1f} ones, "
          f"observed {hist[1] if len(hist) > 1 else 0}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("A", "all"):
        stageA()
        stageA2()
    if which in ("B", "C", "all"):
        data = stageB(out=f"{SCRATCH}/nsp_sweep.json")
        stageC(data)
