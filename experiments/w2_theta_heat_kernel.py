#!/usr/bin/env python3
r"""W2 -- "BROWNIAN MOTION ON THE WALL": Theta* IS a heat kernel, computed both ways.

Theta* is a Gaussian lattice sum, i.e. the heat kernel on a torus at a fixed time.  Two
consequences the corpus has not used:

  (A) POISSON SUMMATION is an EXACT functional equation relating the two sides of the
      duality.  With L = L_p (covolume p) and L* = L_p* (covolume 1/p), s = p^{1/m}:
          Theta*  :=  sum_{y in L*}  exp(-pi s^2 ||y||^2)
                   =  (1/(s^m covol(L*))) * sum_{v in L} exp(-pi ||v||^2 / s^2)
                   =  sum_{v in L}     exp(-pi ||v||^2 / s^2)          [since s^m = p]
      So THE DUAL-SIDE AND PRIMAL-SIDE THETA SERIES ARE THE SAME NUMBER.  Verified here
      by direct summation on both sides -- a hard check on the whole Theta* framework.

  (B) THE BANKED CRITERION IS A MAX, THE OBJECT IS A SUM.  ORCH_the_diophantine_generic
      says "Theta* < 1+eps REQUIRES every d_j = ||x||/p to exceed sqrt(ln(1/eps)/pi)".
      That is per-vector, hence NECESSARY.  Theta* - 1 is the SUM over all nonzero lattice
      points, and M is a SHIFT-STABLE IDEAL, so every x carries an orbit {+-zeta^i x} of
      >= 2m vectors of equal norm.  Hence
          Theta* - 1  >=  2m * exp(-pi * ratio^2),   ratio = lambda_1(M)/p^{(m-1)/m},
      and the SUFFICIENT threshold is ratio > sqrt(ln(2m/eps)/pi), not sqrt(ln(1/eps)/pi).
      This is a heat-kernel statement: the kissing number is the multiplicity of the first
      excited state, and the max-vs-sum gap is exactly log(kissing number).

WHAT THIS ROUND DOES: computes Theta* exactly at small cells, checks Poisson, re-verdicts
the banked (DG) cells against the SUM threshold, and prices the prize rung.
"""
import numpy as np
from math import exp, pi, log, sqrt, isclose

EPS = 0.016
NEED_MAX = sqrt(log(1 / EPS) / pi)            # 1.1473, the banked (per-vector) threshold


def need_sum(m):
    """sufficient threshold once the >= 2m-fold orbit multiplicity is paid for."""
    return sqrt(log(2 * m / EPS) / pi)


def order_elt(p, m):
    """w of multiplicative order 2m mod p, or None."""
    for g in range(2, p):
        if pow(g, 2 * m, p) == 1 and all(pow(g, d, p) != 1 for d in range(1, 2 * m)):
            return g
    return None


def centered(a, p):
    a = a % p
    return a - p if a > p // 2 else a


def theta_dual(p, m, w, f, kmax=1):
    """Theta* = sum over x in M = p Z^m + Z omega of exp(-pi ||x||^2 / f^2).

    M / pZ^m ~ Z/p via j -> j*omega, so enumerate j = 0..p-1 and the pZ^m shifts k.
    """
    om = np.array([pow(w, i, p) for i in range(m)], dtype=np.int64)
    ks = np.array(np.meshgrid(*[np.arange(-kmax, kmax + 1)] * m, indexing="ij")
                  ).reshape(m, -1).T if m <= 4 else None
    tot = 0.0
    for j in range(p):
        base = np.array([centered(int(j) * int(o), p) for o in om], dtype=np.int64)
        if ks is not None:
            V = base[None, :] + p * ks
            tot += np.exp(-pi * (V * V).sum(axis=1) / f ** 2).sum()
        else:                                   # m > 4: k = 0 and the 2m unit shifts
            tot += exp(-pi * (base * base).sum() / f ** 2)
            for i in range(m):
                for sg in (-1, 1):
                    V = base.copy()
                    V[i] += sg * p
                    tot += exp(-pi * (V * V).sum() / f ** 2)
    return tot


def enum_short(m, r2max):
    """all v in Z^m with 0 < ||v||^2 <= r2max, by recursion."""
    out = []

    def rec(i, cur, rem):
        if i == m:
            if rem < r2max:
                out.append(cur.copy())
            return
        b = int(sqrt(r2max - rem))
        for a in range(-b, b + 1):
            cur.append(a)
            rec(i + 1, cur, rem + a * a)
            cur.pop()
    rec(0, [], 0)
    return [np.array(v) for v in out if any(v)]


def theta_primal(p, m, w, s, r2max):
    """Theta* = sum over v in L_p = {v : <v,omega> = 0 mod p} of exp(-pi ||v||^2 / s^2)."""
    om = np.array([pow(w, i, p) for i in range(m)], dtype=np.int64)
    tot = 1.0                                    # v = 0
    for v in enum_short(m, r2max):
        if int((v * om).sum()) % p == 0:
            tot += exp(-pi * float((v * v).sum()) / s ** 2)
    return tot


def main():
    print("=== (A) POISSON CHECK: the two sides must give the SAME number ===")
    print(f"  {'m':>3} {'p':>5} {'Theta* dual':>13} {'Theta* primal':>14} {'agree?':>8}")
    for m, p in [(4, 17), (4, 41), (4, 73), (4, 97)]:
        w = order_elt(p, m)
        if w is None:
            continue
        s, f = p ** (1 / m), p ** ((m - 1) / m)
        td = theta_dual(p, m, w, f, kmax=2)
        tp = theta_primal(p, m, w, s, r2max=int(12 * s * s) + 4)
        print(f"  {m:>3} {p:>5} {td:>13.6f} {tp:>14.6f} "
              f"{'YES' if isclose(td, tp, rel_tol=2e-2) else 'NO':>8}")

    print("\n=== (B) THE BANKED CELLS, RE-VERDICTED AGAINST THE SUM ===")
    print(f"  banked per-vector threshold  sqrt(ln(1/eps)/pi)   = {NEED_MAX:.4f}")
    print("  sufficient sum threshold     sqrt(ln(2m/eps)/pi)  = see column\n")
    print(f"  {'m':>4} {'p':>6} {'ratio':>7} {'banked':>8} {'sum thr':>8} "
          f"{'2m*e^-pi r^2':>13} {'vs eps':>8} {'CORRECTED':>10}")
    rows = [(4, 17, 1.1012), (4, 97, 1.1489),
            (8, 17, 1.1972), (8, 97, 1.1517), (8, 241, 1.1995),
            (16, 97, 1.3310), (16, 353, 1.1972), (16, 641, 1.3772),
            (32, 193, 1.7615), (32, 1217, 1.7146),
            (64, 257, 2.4678), (64, 2689, 2.2631)]
    for m, p, ratio in rows:
        lead = 2 * m * exp(-pi * ratio ** 2)
        thr = need_sum(m)
        print(f"  {m:>4} {p:>6} {ratio:>7.4f} "
              f"{'CLEARS' if ratio > NEED_MAX else 'fails':>8} {thr:>8.4f} "
              f"{lead:>13.3e} {'<' if lead < EPS else '>':>8} "
              f"{'CLEARS' if ratio > thr else 'FAILS':>10}")

    print("\n=== (C) THE PRIZE RUNG m = 128 ===")
    m = 128
    thr = need_sum(m)
    fit = [(mm, rr) for mm, _, rr in rows]
    import statistics
    per_m = {}
    for mm, rr in fit:
        per_m.setdefault(mm, []).append(rr)
    avg = {mm: statistics.mean(v) for mm, v in per_m.items()}
    print(f"  measured mean ratio by m: "
          f"{ {mm: round(v,3) for mm, v in avg.items()} }")
    print("  ratio/sqrt(m) by m:      "
          f"{ {mm: round(avg[mm]/sqrt(mm),4) for mm in avg} }")
    print("  -> NOT constant at small m (0.563 -> 0.296): the sqrt(m) law is asymptotic,")
    print("     so fit on the LARGE-m tail only (m >= 32), not the mean over all m.")
    c = statistics.mean(avg[mm] / sqrt(mm) for mm in (32, 64))
    print(f"  fit on m >= 32: c = {c:.4f}  ->  m = 128 gives {c*sqrt(128):.3f}")
    print(f"  banked per-vector threshold : {NEED_MAX:.4f}")
    print(f"  sufficient  sum  threshold : {thr:.4f}   (grows only like sqrt(ln m))")
    print(f"  margin at the prize        : {c*sqrt(128)/thr:.3f}x")
    print(f"\n  -> the ratio grows like sqrt(m), the threshold only like sqrt(ln m),")
    print(f"     so (DG) survives the max->sum correction ASYMPTOTICALLY with margin")
    print(f"     ~ sqrt(m / ln m).  But the CROSSOVER MOVES: see (B).")


if __name__ == "__main__":
    main()
