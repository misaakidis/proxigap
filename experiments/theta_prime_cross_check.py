#!/usr/bin/env python3
r"""
theta_prime_cross_check.py
==========================
TRYING SCHRIJVER'S SDP -- and reporting honestly what level of it is reachable.

Schrijver's semidefinite bound for constant-weight codes is the LEVEL-2 (triple) SDP over
the TERWILLIGER ALGEBRA of the Johnson scheme.  Its strength over Delsarte comes precisely
from constraining TRIPLES of codewords rather than pairs.  The LEVEL-1 SDP -- the Lovasz
theta-prime, theta'(H) -- provably CANNOT beat Delsarte here: for a graph whose
automorphism group is transitive and generates an association scheme, theta' EQUALS the
Delsarte LP bound.  Our allowed-distance graph is a union of Johnson relations with Sym(n)
acting transitively, so it is exactly that case.

SO LEVEL 1 IS NOT AN IMPROVEMENT -- BUT IT IS AN INDEPENDENT CHECK, AND THAT IS WORTH
RUNNING.  The Delsarte numbers in arithmetic_restricted_lp.py come from scheme eigenvalues
(Eberlein polynomials, multiplicities, an LP in |relations| variables).  theta' comes from
a completely different route: build the EXPLICIT graph on all C(n,m) weight-m subsets and
solve a |V| x |V| semidefinite program.  Shared bugs are very unlikely.  Agreement
validates both; disagreement finds a bug -- which matters, since this thread has already
produced three errors caught only by cross-checks.

    theta'(H) = max sum_ij X_ij  s.t.  X psd,  tr X = 1,  X >= 0 entrywise,
                                       X_ij = 0 whenever {i,j} is an edge of H.

We want the largest set of weight-m subsets pairwise at an ALLOWED distance -- a CLIQUE in
the allowed-graph G, i.e. an independent set in H = complement(G).  So Lambda_max <=
alpha(H) <= theta'(H).

Solved with SCS in a scratch virtualenv (no SDP solver is present in the project env).
Validated first on two graphs with known theta: C_5 (theta = sqrt 5) and Petersen
(theta = 4).

WHAT THIS DOES NOT DO: it does not implement Schrijver's level-2 bound.  That needs the
Terwilliger block-diagonalisation, and -- the part that actually matters for us -- an
exact PSD certificate rather than an exact rational LP witness, which is materially harder
than the LP certification already done.  Scope stated rather than skipped.

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
import scs

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g
    raise RuntimeError


# ---------------------------------------------------------------- theta' via SCS
def _svec_index(N):
    """SCS packs the PSD cone as the scaled LOWER triangle, column by column."""
    idx, k = {}, 0
    for j in range(N):
        for i in range(j, N):
            idx[(i, j)] = k; k += 1
    return idx, k


def theta_prime(N, forbidden, eps=1e-9):
    """theta'(H) for H on N vertices with edge set `forbidden` (pairs i<j)."""
    idx, d = _svec_index(N)
    r2 = math.sqrt(2.0)
    # objective: maximise sum_ij X_ij  ->  minimise -(sum diag + sqrt2 * sum offdiag_svec)
    c = np.zeros(d)
    for (i, j), k in idx.items():
        c[k] = -1.0 if i == j else -r2
    rows, cols, vals, b = [], [], [], []
    r = 0
    # equality: tr X = 1
    for i in range(N):
        rows.append(r); cols.append(idx[(i, i)]); vals.append(1.0)
    b.append(1.0); r += 1
    # equalities: X_ij = 0 on edges of H
    for (i, j) in forbidden:
        a, bb = max(i, j), min(i, j)
        rows.append(r); cols.append(idx[(a, bb)]); vals.append(1.0)
        b.append(0.0); r += 1
    n_eq = r
    # nonneg cone: X_ij >= 0 for every entry  ->  -x + s = 0, s >= 0
    for (i, j), k in idx.items():
        rows.append(r); cols.append(k); vals.append(-1.0)
        b.append(0.0); r += 1
    n_l = d
    # psd cone: -x + s = 0, s in S+
    for k in range(d):
        rows.append(r); cols.append(k); vals.append(-1.0)
        b.append(0.0); r += 1
    A = sp.csc_matrix((vals, (rows, cols)), shape=(r, d))
    sol = scs.SCS({"A": A, "b": np.array(b), "c": c},
                  {"z": n_eq, "l": n_l, "s": [N]},
                  eps_abs=eps, eps_rel=eps, max_iters=200000, verbose=False).solve()
    if sol["info"]["status_val"] not in (1, 2):
        return None
    return -sol["info"]["pobj"]


def main():
    print(__doc__)
    print("=" * 100)
    print("VALIDATION of the theta' solver")
    print("=" * 100)
    c5 = [(i, (i + 1) % 5) for i in range(5)]
    t = theta_prime(5, [(min(a, b), max(a, b)) for a, b in c5])
    print(f"  C_5      : theta' = {t:.6f}   expected sqrt(5) = {math.sqrt(5):.6f}   "
          f"{'OK' if abs(t - math.sqrt(5)) < 1e-4 else '*** MISMATCH ***'}")
    pe = [(0,1),(1,2),(2,3),(3,4),(4,0),(5,7),(7,9),(9,6),(6,8),(8,5),
          (0,5),(1,6),(2,7),(3,8),(4,9)]
    t = theta_prime(10, [(min(a, b), max(a, b)) for a, b in pe])
    print(f"  Petersen : theta' = {t:.6f}   expected 4                  "
          f"{'OK' if abs(t - 4) < 1e-4 else '*** MISMATCH ***'}")

    print()
    print("=" * 100)
    print("CROSS-CHECK: theta' on the explicit graph vs the arithmetic-restricted LP")
    print("=" * 100)
    arith = {(r["n"], r["m"], r["w"]): r
             for r in json.load(open(os.path.join(HERE, "arithmetic_restricted_lp.json")))}
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>6} {'|V|':>6} {'allowed':>18} "
          f"{'LP (arith)':>11} {'theta prime':>12} {'agree?':>8} {'truth@p':>8}")
    out = []
    for (n, m, w), rec in sorted(arith.items()):
        V = C(n, m)
        if V > 400:                       # keep the SDP honest-sized
            continue
        p = rec["p"]
        z = pow(primitive_root(p), (p - 1) // n, p)
        subs = list(itertools.combinations(range(n), m))
        S = [set(s) for s in subs]
        allowed = set(rec["allowed"])
        forb = [(i, j) for i in range(V) for j in range(i + 1, V)
                if len(S[i] - S[j]) not in allowed]
        t = theta_prime(V, forb)
        if t is None:
            print(f"{n:>4} {m:>4} {w:>3} {p:>6} {V:>6} {'':>18} {rec['arith']:>11} "
                  f"{'SOLVER FAIL':>12} {'-':>8} {rec['truth']:>8}")
            continue
        agree = abs(t - rec["arith"]) < max(0.02, 0.002 * rec["arith"])
        print(f"{n:>4} {m:>4} {w:>3} {p:>6} {V:>6} {str(sorted(allowed)):>18} "
              f"{rec['arith']:>11} {t:>12.4f} {'YES' if agree else '*** NO ***':>8} "
              f"{rec['truth']:>8}")
        out.append(dict(n=n, m=m, w=w, p=p, V=V, lp=rec["arith"], theta=t,
                        agree=bool(agree), truth=rec["truth"]))
        sys.stdout.flush()
    ok = sum(1 for o in out if o["agree"])
    print(f"\n  cells compared: {len(out)}   agree: {ok}   disagree: {len(out)-ok}")
    print("  (theory predicts EQUALITY: theta' = Delsarte LP for a scheme graph, so any")
    print("   disagreement is a bug in one of the two independent implementations)")
    with open(os.path.join(HERE, "theta_prime_cross_check.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote theta_prime_cross_check.json")


if __name__ == "__main__":
    main()
