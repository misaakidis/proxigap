#!/usr/bin/env python3
r"""
delsarte_lp_vs_packing.py
=========================
THE ONE LIVE ITEM: does LP DUALITY beat our best proved bound?

Six technique categories from the crystallography audit are closed; the survivor is
Cohn-Elkies / Delsarte LP duality, a reciprocal-space positivity method.  This script
runs it, exactly, against the corpus's best unconditional bound.

THE STRUCTURAL POINT THAT MAKES IT CONCRETE.  Members of one syndrome fibre are the
agreement sets of DISTINCT Reed-Solomon codewords of degree < k, and two distinct such
codewords agree on at most k - 1 points.  So for M, M' in a fibre,

    |M cap M'| <= k - 1 = m - w - 1,   hence   i := |M \ M'| = m - |M cap M'| >= w + 1.

THE FIBRE IS THEREFORE A BINARY CONSTANT-WEIGHT CODE of length n, weight m, and minimum
Johnson distance d = w + 1 (Hamming distance 2(w+1)).  Consequently

    Lambda_max  <=  A(n, 2(w+1), m).

(Note this beats the BCH route by a factor of two: BCH on the cyclic code with zeros at
zeta^1..zeta^w gives only |supp c| >= w+1, i.e. i >= ceil((w+1)/2).  The agreement
argument is the stronger one and is what the corpus already uses.)

AND OUR PACKING BOUND IS EXACTLY THE JOHNSON BOUND FOR THAT CODE.  The standard
constant-weight Johnson bound A(n, 2*delta, m) <= C(n, m-delta+1)/C(m, m-delta+1) at
delta = w+1 reads C(n, m-w)/C(m, m-w) -- which is WorstCase.lambdaMax_mul_choose_le'
verbatim.  So "does LP beat the packing bound" is precisely "does Delsarte beat Johnson
here", a completely standard question with a completely standard answer procedure.

THE DELSARTE LP IN THE JOHNSON SCHEME J(n,m).  Relations i = |M \ M'|, i = 0..m.
    valencies      v_i   = C(m,i) C(n-m,i)
    eigenvalues    P_k(i) = sum_j (-1)^j C(i,j) C(m-i, k-j) C(n-m-i, k-j)   [Eberlein]
    multiplicities mu_k  = C(n,k) - C(n,k-1)
    dual eigenvalues     Q_k(i) = mu_k * P_i(k) / v_i
LP:   maximise 1 + sum_{i >= d} a_i
      subject to a_i >= 0  and  mu_k + sum_{i >= d} a_i Q_k(i) >= 0  for k = 1..m.

VALIDATION FIRST, against published constant-weight numbers, before any of it is believed.

BIT-GAIN ON harith: ZERO unless the LP strictly beats the packing bound at some cell.
"""
import json, math, os, sys
import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    """Binomial with the combinatorial convention C(a,b) = 0 outside 0 <= b <= a.
    Needed because the Eberlein polynomial is summed over a range where the arguments
    go negative and those terms must vanish rather than raise."""
    if a < 0 or b < 0 or b > a:
        return 0
    return math.comb(a, b)


def eberlein(n, m, k, i):
    """P_k(i) for the Johnson scheme J(n,m)."""
    return sum((-1) ** j * C(i, j) * C(m - i, k - j) * C(n - m - i, k - j)
               for j in range(k + 1))


def delsarte_lp(n, m, d):
    """Delsarte LP upper bound on A(n, 2d, m): constant weight m, min |M\\M'| >= d."""
    if d > m:
        return 1.0
    # relations of J(n,m) run i = 0..min(m, n-m); beyond that v_i = 0 and the relation
    # does not exist, so those columns must be EXCLUDED, not zeroed.
    imax = min(m, n - m)
    if d > imax:
        return 1.0
    idx = list(range(d, imax + 1))
    if not idx:
        return 1.0
    v = [C(m, i) * C(n - m, i) for i in range(imax + 1)]
    mu = [C(n, k) - (C(n, k - 1) if k >= 1 else 0) for k in range(imax + 1)]
    # constraint k: mu_k + sum_i a_i Q_k(i) >= 0   ->   -sum_i a_i Q_k(i) <= mu_k
    A_ub, b_ub = [], []
    for k in range(1, imax + 1):
        row = [-(mu[k] * eberlein(n, m, i, k) / v[i]) for i in idx]
        A_ub.append(row); b_ub.append(float(mu[k]))
    res = linprog(c=[-1.0] * len(idx), A_ub=np.array(A_ub, dtype=float),
                  b_ub=np.array(b_ub, dtype=float),
                  bounds=[(0, None)] * len(idx), method="highs")
    if not res.success:
        return float("nan")
    return 1.0 + float(-res.fun)


def johnson_packing(n, m, d):
    """The corpus's packing bound at delta = d, in BOTH forms, taking the better.
    Direct (WorstCase.lambdaMax_mul_choose_le'):        C(n, t)/C(m, t),  t = m-d+1.
    Complementary (lambdaMax_mul_choose_le_compl, via   C(n, t')/C(n-m, t'), t' = n-m-d+1,
    Duality.lambdaMax_compl).  Comparing LP against the DIRECT form alone would overstate
    the LP's gain, because most of the improvement at m > n/2 is just complementation --
    which the corpus already proves."""
    best = float("inf")
    t = m - d + 1
    if t >= 1 and t <= m:
        best = min(best, C(n, t) / C(m, t))
    t2 = n - m - d + 1
    if t2 >= 1 and t2 <= n - m:
        best = min(best, C(n, t2) / C(n - m, t2))
    return best


def main():
    print(__doc__)
    print("=" * 100)
    print("VALIDATION against published A(n, 2d, m) -- LP must be >= the true value")
    print("=" * 100)
    known = [(8, 4, 2, 14), (10, 5, 2, 36), (9, 3, 2, 12), (12, 6, 2, 132),
             (11, 5, 2, 66), (13, 4, 2, 65), (16, 6, 3, 112)]
    print(f"{'n':>4} {'m':>4} {'d':>3} {'A known':>9} {'LP bound':>11} {'Johnson':>11} {'ok':>5}")
    for n, m, d, a in known:
        lp = delsarte_lp(n, m, d); jb = johnson_packing(n, m, d)
        ok = (lp >= a - 1e-6)
        print(f"{n:>4} {m:>4} {d:>3} {a:>9} {lp:>11.3f} {jb:>11.3f} {'YES' if ok else '*** NO ***':>5}")
    print("  (LP must be an UPPER bound, so LP >= A for every published value)")

    # ------------------------------------------------------------------ our cells
    print()
    print("=" * 100)
    print("OUR CELLS.  fibre = constant-weight code, n, m, min |M\\M'| >= d = w+1")
    print("=" * 100)
    src = os.path.join(HERE, "hunt_the_extremal_family.json")
    rows = json.load(open(src))["part1"]
    seen, out = set(), []
    print(f"{'n':>4} {'m':>4} {'w':>3} {'d':>3} {'Lam_max':>9} {'PACKING':>13} "
          f"{'DELSARTE LP':>13} {'LP/pack':>9} {'LP beats?':>10}")
    for r in sorted(rows, key=lambda r: (r["n"], r["m"], r["w"])):
        n, m, w = r["n"], r["m"], r["w"]
        key = (n, m, w)
        lam = max(r["N0"], r["maxnz"])
        d = w + 1
        if d > m: continue
        if key in seen:
            # keep the largest observed Lambda_max over primes for this cell
            for o in out:
                if (o["n"], o["m"], o["w"]) == key:
                    o["lam"] = max(o["lam"], lam)
            continue
        seen.add(key)
        pack = johnson_packing(n, m, d)
        lp = delsarte_lp(n, m, d)
        out.append(dict(n=n, m=m, w=w, d=d, lam=lam, pack=pack, lp=lp))
    for o in out:
        ratio = o["lp"] / o["pack"] if o["pack"] not in (0, float("inf")) else float("nan")
        beats = o["lp"] < o["pack"] - 1e-9
        print(f"{o['n']:>4} {o['m']:>4} {o['w']:>3} {o['d']:>3} {o['lam']:>9} "
              f"{o['pack']:>13.4g} {o['lp']:>13.4g} {ratio:>9.4f} "
              f"{'*** YES ***' if beats else 'no':>10}")
        sys.stdout.flush()

    nb = sum(1 for o in out if o["lp"] < o["pack"] - 1e-9)
    print(f"\n  cells: {len(out)}   LP strictly beats packing: {nb}")
    if nb:
        best = min(out, key=lambda o: o["lp"] / o["pack"])
        print(f"  best improvement: n={best['n']} m={best['m']} w={best['w']}  "
              f"packing {best['pack']:.4g} -> LP {best['lp']:.4g}  "
              f"(factor {best['pack']/best['lp']:.3f}),  true Lambda_max {best['lam']}")
    print(f"  slack of the WINNING bound over truth: "
          f"{min(min(o['lp'], o['pack'])/max(o['lam'],1) for o in out):.3f} "
          f"to {max(min(o['lp'], o['pack'])/max(o['lam'],1) for o in out):.4g}")
    with open(os.path.join(HERE, "delsarte_lp_vs_packing.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote delsarte_lp_vs_packing.json")


if __name__ == "__main__":
    main()
