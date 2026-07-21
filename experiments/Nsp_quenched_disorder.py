#!/usr/bin/env python3
"""
Nsp_quenched_disorder.py -- typical vs worst case, extreme-value behaviour, and
scale-invariance of the p-anomaly for N_sp(n, m=4).

Motivation.  The exhaustive sweep (Nsp_small_prime_regime.py) showed N_sp = 0 for
all but 10 of 1158 (n,p) pairs, so hypothesis tests on N_sp itself have almost no
power: the whole pooled signal is carried by 3 primes.  The fix is to work where
N_sp is LARGE, i.e. at high density

      rho(n,p) := n^3 / (24 p^2)          [the heuristic scale for N_sp]

and to test arithmetic hypotheses on the RATIO N_sp/rho, which is O(1) there.

(D)  high-density census: every (n,p) with rho >= 0.5, v = 5..18.  Reports
     N_sp/rho and tests 3|p-1, v2(p-1)-v, small factors of p-1, Fermat-ness,
     all at MATCHED density (the ratio already divides density out).

(E)  TOWER COHERENCE (the sharpest discriminator).  Fix primes p = 1 mod 2^16.
     Each such p is admissible at n = 2^13..2^16, with rho dropping by 8 per
     level.  If "bad prime" is an arithmetic property of p, the ratio N_sp/rho
     must persist DOWN THE TOWER for the same p.  If it is noise, it will not.

(F)  typical vs worst: max, mean, median of N_sp over an explicitly stated prime
     measure, as a function of n; plus the derived extreme-value law.

Usage: python3 experiments/Nsp_quenched_disorder.py [D|E|F|all]
"""
import sys, math, json
from collections import defaultdict

import numpy as np
from sympy import isprime, factorint

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import nsp_m4, smallest_primes_1_mod_n

SCRATCH = ("/tmp/claude-1000/-home-marios-source-proxigap/"
           "3d7131ea-18f8-4c82-8e7f-ca88a2937155/scratchpad")


def rho(n, p):
    return n ** 3 / (24.0 * p ** 2)


def feats(p, n, v):
    f = factorint(p - 1)
    return {"three": int((p - 1) % 3 == 0),
            "v2_excess": f.get(2, 0) - v,
            "five": int((p - 1) % 5 == 0),
            "seven": int((p - 1) % 7 == 0),
            "smallest_odd_pf": min([q for q in f if q != 2], default=0),
            "omega": len(f), "lpf": max(f),
            "fermat_like": int(p == n + 1),
            "k": (p - 1) // n}


# ------------------------------------------------------------------ (D)

def stageD(vlo=5, vhi=18, rho_min=0.5, out=None):
    print("=" * 100)
    print(f"(D)  HIGH-DENSITY CENSUS: all (n=2^v, p=1 mod n) with rho = n^3/24p^2 >= {rho_min}")
    print(f"     v = {vlo}..{vhi}.  This is EVERY such pair -- exhaustive, no sampling.")
    print("=" * 100)
    rows = []
    for v in range(vlo, vhi + 1):
        n = 1 << v
        # rho >= rho_min  <=>  p <= sqrt(n^3/(24 rho_min))
        pmax = int(math.sqrt(n ** 3 / (24 * rho_min)))
        ps = [k * n + 1 for k in range(1, pmax // n + 2)
              if k * n + 1 <= pmax and isprime(k * n + 1)]
        for p in ps:
            nsp, T, _ = nsp_m4(p, n)
            r = rho(n, p)
            d = {"n": n, "v": v, "p": p, "N_sp": nsp, "T": T, "rho": r,
                 "ratio": nsp / r, "bound": (n - 3) / 12,
                 "frac_of_bound": nsp / ((n - 3) / 12)}
            d.update(feats(p, n, v))
            rows.append(d)
    print(f"{'n':>7}{'p':>10}{'p/n':>8}{'rho':>10}{'N_sp':>7}{'ratio':>8}"
          f"{'T/2n':>7}{'%bound':>8}{'3|p-1':>7}{'v2exc':>7}{'k':>7}")
    for d in rows:
        print(f"{d['n']:>7}{d['p']:>10}{d['p']/d['n']:>8.2f}{d['rho']:>10.2f}"
              f"{d['N_sp']:>7}{d['ratio']:>8.3f}{d['T']/(2*d['n']):>7.3f}"
              f"{100*d['frac_of_bound']:>7.1f}%{'yes' if d['three'] else 'no':>7}"
              f"{d['v2_excess']:>7}{d['k']:>7}")

    a = np.array([d["N_sp"] for d in rows], float)
    r = np.array([d["rho"] for d in rows], float)
    print(f"\n  sample size: {len(rows)} (n,p) pairs;  sum N_sp = {a.sum():.0f}, "
          f"sum rho = {r.sum():.1f},  global O/E = {a.sum()/r.sum():.4f}")
    hi = np.array([d["rho"] >= 5 for d in rows])
    if hi.sum():
        rr = a[hi] / r[hi]
        print(f"  restricted to rho >= 5 ({int(hi.sum())} pairs): ratio "
              f"mean={rr.mean():.3f} sd={rr.std():.3f} min={rr.min():.3f} max={rr.max():.3f}")

    print("\n  --- arithmetic hypothesis tests, at matched density (weighted O/E) ---")
    print(f"  {'hypothesis':<28}{'TRUE: #':>8}{'sumN':>7}{'exp':>9}{'O/E':>7}"
          f"{'  |  FALSE: #':>14}{'sumN':>7}{'exp':>9}{'O/E':>7}{'  z':>7}")

    def test(name, mask):
        m = np.array(mask, bool)
        if m.sum() == 0 or (~m).sum() == 0:
            print(f"  {name:<28}  (degenerate: all on one side)")
            return
        e1, e0 = r[m].sum(), r[~m].sum()
        o1, o0 = a[m].sum(), a[~m].sum()
        # Poisson z-score for the TRUE class against its own density expectation
        z = (o1 - e1) / math.sqrt(max(e1, 1e-9))
        print(f"  {name:<28}{int(m.sum()):>8}{o1:>7.0f}{e1:>9.1f}{o1/max(e1,1e-9):>7.3f}"
              f"{int((~m).sum()):>14}{o0:>7.0f}{e0:>9.1f}{o0/max(e0,1e-9):>7.3f}{z:>7.2f}")

    test("3 | p-1   [LEADING]", [d["three"] for d in rows])
    test("v2(p-1) > v  (extra 2s)", [d["v2_excess"] > 0 for d in rows])
    test("v2(p-1) >= v+2", [d["v2_excess"] >= 2 for d in rows])
    test("5 | p-1", [d["five"] for d in rows])
    test("7 | p-1", [d["seven"] for d in rows])
    test("p = n+1 (Fermat)", [d["fermat_like"] for d in rows])
    test("k = (p-1)/n odd", [d["k"] % 2 == 1 for d in rows])
    test("omega(p-1) >= 3", [d["omega"] >= 3 for d in rows])
    test("p-1 has odd factor <= 5", [0 < d["smallest_odd_pf"] <= 5 for d in rows])

    print("\n  NOTE: the Poisson z-score treats N_sp as a sum of independent rare")
    print("  events, which it is NOT at high rho (T is capped at 2n).  Read z as a")
    print("  rough scale only; the ratio column is the meaningful statistic.")
    if out:
        with open(out, "w") as fh:
            json.dump(rows, fh)
        print(f"\n  written to {out}")
    return rows


# ------------------------------------------------------------------ (E)

def stageE(vtop=16, nlevels=4, npr=24):
    print("\n" + "=" * 100)
    print("(E)  TOWER COHERENCE -- does the SAME prime stay anomalous as n varies?")
    print("=" * 100)
    ntop = 1 << vtop
    # primes p = 1 mod 2^vtop, smallest ones (so rho is large at the top level)
    ps = smallest_primes_1_mod_n(ntop, npr)
    levels = [1 << (vtop - j) for j in range(nlevels)]
    print(f"  primes p = 1 mod {ntop}; levels n = {levels}")
    print(f"  rho drops by 8x per level down the tower.\n")
    hdr = f"{'p':>12}{'3|p-1':>7}"
    for n in levels:
        hdr += f"{'n=' + str(n):>22}"
    print(hdr)
    print(" " * 19 + ("".join(f"{'N_sp':>8}{'rho':>8}{'rat':>6}" for _ in levels)))
    tab = defaultdict(dict)
    for p in ps:
        line = f"{p:>12}{'yes' if (p-1) % 3 == 0 else 'no':>7}"
        for n in levels:
            nsp, T, _ = nsp_m4(p, n)
            rr = rho(n, p)
            tab[p][n] = (nsp, rr, nsp / rr if rr > 0 else float("nan"))
            line += f"{nsp:>8}{rr:>8.2f}{nsp/rr:>6.2f}"
        print(line)

    print("\n  --- correlation of the ratio N_sp/rho ACROSS LEVELS, per prime ---")
    print("  (if 'bad prime' is arithmetic, ratios at different n must correlate)")
    for i in range(len(levels) - 1):
        n1, n2 = levels[i], levels[i + 1]
        x = np.array([tab[p][n1][2] for p in ps])
        y = np.array([tab[p][n2][2] for p in ps])
        ok = np.isfinite(x) & np.isfinite(y)
        if ok.sum() > 2 and x[ok].std() > 0 and y[ok].std() > 0:
            c = np.corrcoef(x[ok], y[ok])[0, 1]
        else:
            c = float("nan")
        print(f"   corr( ratio at n={n1:>6}, ratio at n={n2:>6} ) = {c:>7.3f}"
              f"   [N={int(ok.sum())}]")
    # top level vs bottom level
    x = np.array([tab[p][levels[0]][2] for p in ps])
    y = np.array([tab[p][levels[-1]][2] for p in ps])
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() > 2 and x[ok].std() > 0 and y[ok].std() > 0:
        print(f"   corr( ratio at n={levels[0]}, ratio at n={levels[-1]} ) = "
              f"{np.corrcoef(x[ok], y[ok])[0,1]:>7.3f}   [N={int(ok.sum())}]")

    print("\n  --- 3|p-1 at the TOP level only (highest rho, best signal-to-noise) ---")
    n0 = levels[0]
    t3 = np.array([(p - 1) % 3 == 0 for p in ps])
    o = np.array([tab[p][n0][0] for p in ps], float)
    e = np.array([tab[p][n0][1] for p in ps], float)
    for lab, m in (("3 | p-1", t3), ("3 nmid p-1", ~t3)):
        if m.sum():
            print(f"   {lab:<12} #={int(m.sum()):>3}  sum N_sp={o[m].sum():>8.0f}  "
                  f"sum rho={e[m].sum():>8.1f}  O/E={o[m].sum()/max(e[m].sum(),1e-9):>6.3f}")
    return tab


# ------------------------------------------------------------------ (F)

def stageF(vs=(5, 6, 7, 8, 9, 10, 11, 12), Xmul=64):
    print("\n" + "=" * 100)
    print("(F)  TYPICAL vs WORST, over an EXPLICITLY STATED prime measure")
    print("=" * 100)
    print(f"  measure: ALL primes p = 1 mod n with n < p <= {Xmul}*n^1.5 "
          "(exhaustive within that window).")
    print("  NOTE: mean/median depend entirely on the window; max does not "
          "(it is at p_min).")
    print(f"\n{'n':>7}{'#p':>6}{'max':>7}{'mean':>9}{'median':>8}{'max/mean':>10}"
          f"{'p_min':>10}{'rho(p_min)':>12}{'bound (n-3)/12':>16}")
    res = []
    for v in vs:
        n = 1 << v
        X = int(Xmul * n ** 1.5)
        ps = [k * n + 1 for k in range(1, X // n + 1) if isprime(k * n + 1)]
        a = np.array([nsp_m4(p, n)[0] for p in ps], float)
        mx, mn, md = a.max(), a.mean(), np.median(a)
        pmin = ps[0]
        res.append((n, mx, mn, len(ps)))
        print(f"{n:>7}{len(ps):>6}{mx:>7.0f}{mn:>9.4f}{md:>8.1f}"
              f"{(mx/mn if mn > 0 else float('inf')):>10.1f}{pmin:>10}"
              f"{rho(n, pmin):>12.2f}{(n-3)/12:>16.1f}")
    print("\n  max/mean GROWS with n  ==>  N_sp is NOT self-averaging over p.")
    print("  Derived extreme-value law (from the verified density law + prime counting):")
    print("    N_sp(n,p) ~ n^3/24p^2  ==>  over p uniform in [n, X],")
    print("    P(N_sp >= t) ~ (n^1.5/sqrt(24 t))/X  ~  C(n,X) * t^{-1/2}")
    print("    i.e. POWER LAW, Frechet index 1/2, but HARD-TRUNCATED at")
    print("    t_max = min( rho(n, p_min(n)), (n-3)/12 )  [the latter a THEOREM].")
    return res


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("D", "all"):
        stageD(out=f"{SCRATCH}/nsp_highdensity.json")
    if which in ("E", "all"):
        stageE()
    if which in ("F", "all"):
        stageF()
