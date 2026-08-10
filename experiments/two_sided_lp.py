#!/usr/bin/env python3
"""
THE TWO-SIDED LP  (Delsarte + MDS-dual-weight constraints) for a coset of RS[n,k] over F_q.

PRIMAL (normalised b_w = B_w / N,  N = q^k):
    maximise   sum_{w<=d} b_w
    s.t.       sum_w b_w = 1                                   (i)
               sum_w b_w K_j(w) = 0        for 1 <= j <= k     (ii)
               |sum_w b_w K_j(w)| <= A_j^perp   for j > k      (iii)
               b >= 0
    K_j(w) = sum_i (-1)^i (q-1)^{j-i} C(w,i) C(n-w,j-i)        (q-ary Krawtchouk)
    A_j^perp = C(n,j)(q-1) sum_{i=0}^{j-k-1} (-1)^i C(j-1,i) q^{j-k-1-i}   (MDS [n,n-k,k+1])

DUAL:
    minimise   nu_0 + sum_{j>k} A_j^perp |nu_j|
    s.t.       F(w) := sum_j nu_j K_j(w) >= 1_{w<=d}   for all w in {0..n}
    (nu_1..nu_k are free and cost nothing -- the "free-frequency lemma".)

Everything is solved in exact Fraction arithmetic by a two-phase simplex with Bland's rule.
A float cross-check via scipy.optimize.linprog is also provided.

Agent's work.  Not vouched by the orchestrator.
"""

import sys, json, argparse
from fractions import Fraction
from math import comb, log2


# ----------------------------------------------------------------------------- scheme data

def krawtchouk_table(n, q):
    """K[j][w], exact integers, j,w in 0..n."""
    K = [[0] * (n + 1) for _ in range(n + 1)]
    for j in range(n + 1):
        for w in range(n + 1):
            s = 0
            for i in range(0, j + 1):
                if i > w or j - i > n - w:
                    continue
                s += (-1) ** i * (q - 1) ** (j - i) * comb(w, i) * comb(n - w, j - i)
            K[j][w] = s
    return K


def mds_dual_weights(n, k, q):
    """A_j^perp for the MDS dual [n, n-k, k+1]. A[0]=1, A[j]=0 for 1<=j<=k."""
    A = [0] * (n + 1)
    A[0] = 1
    for j in range(k + 1, n + 1):
        s = 0
        for i in range(0, j - k):
            s += (-1) ** i * comb(j - 1, i) * q ** (j - k - 1 - i)
        A[j] = comb(n, j) * (q - 1) * s
    return A


def check_scheme(n, k, q, K, A):
    """Sanity: sum_j A_j = q^{n-k}; Krawtchouk orthogonality; A_j >= 0."""
    out = {}
    out["sum_A_eq_q^(n-k)"] = (sum(A) == q ** (n - k))
    out["A_nonneg"] = all(a >= 0 for a in A)
    # orthogonality on a couple of pairs
    ok = True
    for i in (0, 1, min(2, n)):
        for j in (0, 1, min(3, n)):
            lhs = sum(comb(n, w) * (q - 1) ** w * K[i][w] * K[j][w] for w in range(n + 1))
            rhs = q ** n * comb(n, i) * (q - 1) ** i if i == j else 0
            ok = ok and (lhs == rhs)
    out["orthogonality"] = ok
    return out


# ----------------------------------------------------------------------------- exact simplex

class Unbounded(Exception):
    pass


class Infeasible(Exception):
    pass


def simplex_exact(A, b, c, verbose=False):
    """
    max c.x  s.t.  A x = b,  x >= 0,  b >= 0 componentwise.   A: list of rows (Fractions/ints).
    Returns (opt_value, x, y) with y the optimal dual (y.b = opt, y^T A_j >= c_j).
    Uses artificial variables kept in the tableau so that the artificial block equals B^{-1}.
    """
    m = len(A)
    nvar = len(A[0])
    F = Fraction
    # tableau: m rows x (nvar + m + 1)
    T = []
    for i in range(m):
        row = [F(A[i][j]) for j in range(nvar)] + [F(0)] * m + [F(b[i])]
        row[nvar + i] = F(1)
        assert row[-1] >= 0, "b must be nonnegative"
        T.append(row)
    basis = [nvar + i for i in range(m)]
    ncol = nvar + m

    def reduced_costs(cost, allowed):
        # r_j = sum_i cost[basis[i]] * T[i][j] - cost[j]
        r = [F(0)] * ncol
        cb = [cost[basis[i]] for i in range(m)]
        for j in allowed:
            s = F(0)
            for i in range(m):
                if cb[i] != 0 and T[i][j] != 0:
                    s += cb[i] * T[i][j]
            r[j] = s - cost[j]
        return r

    def pivot(pr, pc):
        pv = T[pr][pc]
        T[pr] = [x / pv for x in T[pr]]
        for i in range(m):
            if i != pr and T[i][pc] != 0:
                f = T[i][pc]
                Ti, Tp = T[i], T[pr]
                T[i] = [Ti[j] - f * Tp[j] for j in range(ncol + 1)]
        basis[pr] = pc

    def run(cost, allowed):
        it = 0
        while True:
            it += 1
            if it > 200000:
                raise RuntimeError("simplex iteration limit")
            r = reduced_costs(cost, allowed)
            # Bland: smallest index with negative reduced cost
            enter = -1
            for j in allowed:
                if r[j] < 0:
                    enter = j
                    break
            if enter < 0:
                return
            # ratio test, Bland tie-break on smallest basis variable index
            best = None
            for i in range(m):
                if T[i][enter] > 0:
                    ratio = T[i][-1] / T[i][enter]
                    key = (ratio, basis[i])
                    if best is None or key < best[0]:
                        best = (key, i)
            if best is None:
                raise Unbounded()
            pivot(best[1], enter)

    # ---- phase 1: max -(sum of artificials)
    cost1 = [F(0)] * nvar + [F(-1)] * m
    allowed_all = list(range(ncol))
    run(cost1, allowed_all)
    p1 = sum(cost1[basis[i]] * T[i][-1] for i in range(m))
    if p1 < 0:
        raise Infeasible()

    # ---- phase 2: max c, artificials forbidden to enter
    cost2 = [F(x) for x in c] + [F(0)] * m
    allowed2 = list(range(nvar))
    run(cost2, allowed2)

    x = [F(0)] * nvar
    for i in range(m):
        if basis[i] < nvar:
            x[basis[i]] = T[i][-1]
    opt = sum(cost2[basis[i]] * T[i][-1] for i in range(m))
    # duals: y_i = sum_r cost[basis[r]] * T[r][nvar+i]
    y = []
    for i in range(m):
        s = F(0)
        for rr in range(m):
            cb = cost2[basis[rr]]
            if cb != 0 and T[rr][nvar + i] != 0:
                s += cb * T[rr][nvar + i]
        y.append(s)
    return opt, x, y


# ----------------------------------------------------------------------------- LP assembly

def build_lp(n, k, q, d, K, A, two_sided=True):
    """
    variables: b_0..b_n  then slacks (one per (iii) inequality row).
    rows: (i); (ii) j=1..k; (iii)+ and (iii)- for j=k+1..n.
    Returns A_rows, b_rhs, c, row_labels.
    """
    nb = n + 1
    ineq = []
    if two_sided:
        for j in range(k + 1, n + 1):
            ineq.append((j, +1))
            ineq.append((j, -1))
    ns = len(ineq)
    nvar = nb + ns
    rows, rhs, labels = [], [], []

    r = [1] * nb + [0] * ns
    rows.append(r); rhs.append(1); labels.append(("i", 0, 0))

    for j in range(1, k + 1):
        r = [K[j][w] for w in range(nb)] + [0] * ns
        rows.append(r); rhs.append(0); labels.append(("ii", j, 0))

    for s, (j, sg) in enumerate(ineq):
        r = [sg * K[j][w] for w in range(nb)] + [0] * ns
        r[nb + s] = 1
        rows.append(r); rhs.append(A[j]); labels.append(("iii", j, sg))

    c = [1 if w <= d else 0 for w in range(nb)] + [0] * ns
    return rows, rhs, c, labels


def solve_cell(n, k, q, d, K, A, two_sided=True):
    rows, rhs, c, labels = build_lp(n, k, q, d, K, A, two_sided)
    opt, x, y = simplex_exact(rows, rhs, c)
    nb = n + 1
    b = x[:nb]
    # duals -> nu
    nu = [Fraction(0)] * (n + 1)
    dual_cost = Fraction(0)
    for idx, (kind, j, sg) in enumerate(labels):
        if kind == "i":
            nu[0] += y[idx]
            dual_cost += y[idx]
        elif kind == "ii":
            nu[j] += y[idx]
        else:
            nu[j] += sg * y[idx]
            dual_cost += y[idx] * A[j]
    F = [sum(nu[j] * K[j][w] for j in range(n + 1)) for w in range(n + 1)]
    bhat = [sum(b[w] * K[j][w] for w in range(nb)) for j in range(n + 1)]
    return dict(opt=opt, b=b, nu=nu, F=F, bhat=bhat, y=y, labels=labels, dual_cost=dual_cost)


# ----------------------------------------------------------------------------- float control

def solve_cell_float(n, k, q, d, K, A, two_sided=True):
    """scipy linprog on row-normalised data (row j divided by K_j(0))."""
    import numpy as np
    from scipy.optimize import linprog
    nb = n + 1
    Aeq, beq = [], []
    Aeq.append([1.0] * nb); beq.append(1.0)
    for j in range(1, k + 1):
        s = float(K[j][0])
        Aeq.append([K[j][w] / s for w in range(nb)]); beq.append(0.0)
    Aub, bub = [], []
    if two_sided:
        for j in range(k + 1, n + 1):
            s = float(K[j][0])
            Aub.append([K[j][w] / s for w in range(nb)]); bub.append(A[j] / s)
            Aub.append([-K[j][w] / s for w in range(nb)]); bub.append(A[j] / s)
    cvec = [-1.0 if w <= d else 0.0 for w in range(nb)]
    res = linprog(cvec, A_ub=(Aub or None), b_ub=(bub or None),
                  A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nb, method="highs")
    if not res.success:
        return None
    return -res.fun, list(res.x)


# ----------------------------------------------------------------------------- benchmarks

def annealed_norm(n, q, d):
    """annealed / N = sum_{w<=d} C(n,w)(q-1)^w / q^n  (exact Fraction)."""
    return Fraction(sum(comb(n, w) * (q - 1) ** w for w in range(d + 1)), q ** n)


def construction_count(n, k, d):
    """
    Coset-family (staircase) count.  rho = k/n; radius delta_u = 1 - rho - 1/u with u | n dyadic.
    Lambda_u = C(u/2 - 1, rho*u/2)   [ORCH_the_coset_staircase.md sec.1, ORCH_the_descent.md sec.2]
    Returns (u, count) for the largest dyadic u | n with n(1-rho-1/u) <= d, else (None, 1).
    """
    rho = Fraction(k, n)
    best = (None, 1)
    u = 2
    while u <= n:
        if n % u == 0:
            du = n * (1 - rho - Fraction(1, u))
            if du == int(du) and int(du) <= d:
                m = int(rho * u / 2)
                if 2 * m == rho * u and u // 2 - 1 >= m >= 0:
                    best = (u, comb(u // 2 - 1, m))
        u *= 2
    return best


def lg(x):
    if x == 0:
        return float("-inf")
    return log2(float(x)) if not isinstance(x, Fraction) else (
        float(x.numerator.bit_length() - x.denominator.bit_length())
        if False else _lgfrac(x))


def _lgfrac(x):
    from math import log2 as _l
    num, den = x.numerator, x.denominator
    if num == 0:
        return float("-inf")
    # exact-ish log2 of a big fraction
    sh = num.bit_length() - den.bit_length()
    r = Fraction(num, den) / Fraction(2) ** sh if sh != 0 else Fraction(num, den)
    return sh + _l(float(r))


# ----------------------------------------------------------------------------- driver

def run_cell(n, k, q, ds=None, do_float=True, brute=None, verbose=True):
    K = krawtchouk_table(n, q)
    A = mds_dual_weights(n, k, q)
    chk = check_scheme(n, k, q, K, A)
    N = q ** k
    if ds is None:
        ds = list(range(n + 1))
    out = {"n": n, "k": k, "q": q, "N": N, "checks": chk, "rows": []}
    if verbose:
        print(f"### CELL n={n} k={k} q={q}  N=q^k=2^{lg(N):.4f}   scheme checks: {chk}")
        print(f"    dynamic range of K: max|K_j(w)| = 2^{lg(max(abs(K[j][w]) for j in range(n+1) for w in range(n+1))):.2f}")
        print(f"    A_j^perp: " + ", ".join(f"A_{j}=2^{lg(A[j]):.2f}" for j in range(k + 1, n + 1)))
    for d in ds:
        r2 = solve_cell(n, k, q, d, K, A, two_sided=True)
        r1 = solve_cell(n, k, q, d, K, A, two_sided=False)
        ann = annealed_norm(n, q, d)
        u, cons = construction_count(n, k, d)
        rec = {
            "d": d,
            "lp2_norm": str(r2["opt"]), "lp2_log2": lg(r2["opt"] * N),
            "lp1_norm": str(r1["opt"]), "lp1_log2": lg(r1["opt"] * N),
            "annealed_log2": lg(ann * N),
            "u": u, "construction": cons, "construction_log2": lg(cons),
            "b": [str(v) for v in r2["b"]],
            "nu": [str(v) for v in r2["nu"]],
            "F": [str(v) for v in r2["F"]],
            "bhat": [str(v) for v in r2["bhat"]],
            "one_sided_over_half": float(r1["opt"] * 2),
        }
        if do_float:
            f2 = solve_cell_float(n, k, q, d, K, A, True)
            rec["lp2_float"] = None if f2 is None else f2[0]
        if brute is not None and d < len(brute):
            rec["brute"] = brute[d]
        out["rows"].append(rec)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--ds", type=str, default="")
    ap.add_argument("--out", type=str, default="")
    ap.add_argument("--nofloat", action="store_true")
    args = ap.parse_args()
    ds = [int(x) for x in args.ds.split(",")] if args.ds else None
    res = run_cell(args.n, args.k, args.q, ds, do_float=not args.nofloat)
    for r in res["rows"]:
        print(f"d={r['d']:3d}  log2LP2={r['lp2_log2']:12.5f}  log2LP1={r['lp1_log2']:12.5f}"
              f"  log2ann={r['annealed_log2']:12.5f}  cons(u={r['u']})={r['construction']}"
              f"  float={r.get('lp2_float')}")
    if args.out:
        with open(args.out, "w") as f:
            json.dump(res, f, indent=1)
        print("wrote", args.out)
