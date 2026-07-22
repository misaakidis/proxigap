#!/usr/bin/env python3
r"""
sos6_character_sdp.py
=====================
THE decisive open experiment (sos_status_narrowed.md Sec 6, item 4):
the degree-6 character-truncation Lasserre COUNT SDP at the commissioned cell.

Cell: n=16, mu_16 <= F_p^*, w=3 (constraints = power sums S_1,S_2,S_3),
      m=6, B=4 (=> enabling Lasserre level t = B-1 = 3, moment degree 2t = 6).
      p in {17, 97}: gas ALIVE at 17 (Lambda_max = 5), DEAD-ISH at 97
      (Lambda_max = 3), death NOT capacity-forced.

--------------------------------------------------------------------------
WHAT IS COMPUTED, AND WHY IT IS A GENUINE RELAXATION (gate a).
--------------------------------------------------------------------------
Fix the argmax syndrome z (from sos_level_probe.py). Let

     S = { x in {0,1}^16 : sum_i x_i = 6 ,  S_j(x) = z_j (mod p) , j=1,2,3 }

where S_j(x) = sum_i (a_i^j mod p) * x_i is a LINEAR form in x.  The object of
interest is |S| = the fibre size at z.  Define the (un-normalised) counting
functional  L(q) = sum_{x in S} q(x)  on multilinear polynomials q.  Then
L(1) = |S| is the objective.  We upper-bound |S| by the following SDP; every
constraint is PROVED valid for the true L, so the optimum is >= |S|.

Moments: y_T := L(x^T) = #{ x in S : supp(x) >= T }  (a non-negative integer),
for all T subset [16], |T| <= 2t.  The pseudo-moment vector (y_T) is the
optimisation variable.

Constraints (each proved valid for the TRUE counting L, hence a relaxation):

 (C1) MOMENT PSD:  M_t(L) >= 0, M_t[a,b] = y_{a u b}, |a|,|b| <= t.
      Proof: c^T M_t c = L( (sum_a c_a x^a)^2 ) = sum_{x in S} (...)^2 >= 0.

 (C1') DENSITY ANCHOR (this is what makes L(1) BOUNDED; without it the cone is
      homogeneous and sup L(1) = +inf).  Let U = counting measure on the whole
      weight-6 slice; U(x^T) = C(16-|T|, 6-|T|).  The true density 1_S satisfies
      0 <= 1_S <= 1 pointwise, so U - L is again a non-negative measure (counting
      measure on slice \ S).  Hence its moment matrix is PSD:
            Mbar_t := M_t(U) - M_t(L) >= 0 .
      Proof: U-L is a genuine non-negative measure. []
      Consequence: L(1) <= U(1) = C(16,6) = 8008 (the vacuous ceiling).

 (C2) SLICE localising equality (exact real polynomial sum_i x_i - 6 vanishes on S):
            sum_{i not in a} y_{a u i} = (6 - |a|) y_a ,  |a| <= 2t-1 .
      Proof: every x in S has weight exactly 6. []

 (C3) NON-NEGATIVITY of counts:  y_T >= 0 for all |T| <= 2t.
      Proof: y_T is a count. []   (Tightening; also implied on the diagonal.)

 (C4) SYNDROME via PRODUCT-OF-LIFTS minimal polynomials (the mod-p content;
      this is the "products of constraint factors" channel of
      positivity_fourth_class Sec 1, realised EXACTLY and over R).
      For coordinate j let V_j = { v in Z : v = z_j (mod p),  Smin_j <= v <= Smax_j }
      be the residue-correct achievable values of the linear form S_j on the
      weight-6 slice (Smin_j, Smax_j = sum of the 6 smallest / largest reduced
      coefficients a_i^j mod p).  Define the real polynomial
            P_j(x) = prod_{v in V_j} ( S_j(x) - v ) ,   deg_x P_j = |V_j| =: d_j .
      For every x in S, S_j(x) is an integer in [Smin_j,Smax_j] congruent to z_j
      mod p, hence S_j(x) in V_j, hence one factor vanishes: P_j(x) = 0.  So P_j
      vanishes on ALL of S (indeed on every weight-6 x with correct j-syndrome),
      and for any monomial x^a:
            L( P_j * x^a ) = 0   for all |a| <= 2t - d_j .
      Proof: P_j(x) x^a(x) = 0 for every x in S. []
      NOTE ON VALIDITY / FAIRNESS: V_j depends only on (the reduced coefficient
      multiset of coordinate j, z_j, the slice weight) -- a TEMPLATE property of
      the code, NOT on the fibre partition or on |S|.  This is the strongest
      degree-<=2t real vanishing family derivable from the PRODUCT box
      V_1 x V_2 x V_3 (whose vanishing ideal is <P_1,P_2,P_3>).  It is NOT the
      corpus's "integrality encoding" (free real y_j, provably vacuous): here the
      lift is pinned to the DISCRETE residue class, so P_j is a genuine arithmetic
      constraint that is blind neither to p nor to lift-merging (it unions over
      all achievable lifts of coordinate j).  The only coupling of the three
      coordinates is through the PSD moment matrix -- that coupling is exactly the
      "positivity does arithmetic work" that the experiment tests.

READ-OUT: constrained value at p=97 dropping toward the true-count scale while
p=17 stays near the vacuous ceiling = first sighting of a positivity-based
arithmetic bound.  No drop = the last unexcluded class is quiet on this channel.
Non-localisation [THM] predicts levels t=1,2 VACUOUS (value = ceiling); a drop
only at t=3 = enabling degree 2(B-1) is the clean signature.

DIAGNOSTIC (bracketing, clearly labelled "ORACLE"): the same SDP with the FULL
degree-<=2t vanishing ideal of S (computed from brute force) -- upper bound on
what ANY degree-2t certificate could achieve.  This "cheats" (uses membership of
S) and is reported only to bracket the template-fair value, never as headline.

NEW FILE. Does not modify repo files. Scratch dir only for logs.
"""
import itertools, sys, time, json
from math import comb
import numpy as np

# ----------------------------------------------------------------------------
# domain / syndrome (conventions REUSED from sos_level_probe.py)
# ----------------------------------------------------------------------------
def domain(p, n):
    assert (p - 1) % n == 0, f"n={n} must divide p-1={p-1}"
    for g0 in range(2, p):
        g = pow(g0, (p - 1) // n, p)
        order = 1; y = g
        while y != 1:
            y = (y * g) % p; order += 1
        if order == n:
            pts = [pow(g, i, p) for i in range(n)]
            assert len(set(pts)) == n
            return g, pts
    raise RuntimeError("no generator of order n")

def syndrome(subset, pts, p, w):
    s = [0] * w
    for i in subset:
        a = pts[i]; ap = a
        for j in range(w):
            s[j] = (s[j] + ap) % p
            ap = (ap * a) % p
    return tuple(s)

def reduced_coeffs(pts, p, w):
    """c[j][i] = a_i^{j+1} mod p in {0..p-1}."""
    return [[pow(a, j, p) for a in pts] for j in range(1, w + 1)]

# ----------------------------------------------------------------------------
# multilinear polynomials over the boolean cube (x_i^2 = x_i)
#   represented as dict: frozenset(support) -> float coefficient
# ----------------------------------------------------------------------------
def ml_mul_linear(poly, lincoeffs):
    """multiply multilinear poly by linear form sum_i lincoeffs[i] x_i (reduce squares)."""
    out = {}
    for T, c in poly.items():
        for i, b in enumerate(lincoeffs):
            if b == 0:
                continue
            key = T if i in T else (T | {i})
            out[key] = out.get(key, 0.0) + c * b
    return out

def ml_add_const(poly, const):
    out = dict(poly)
    out[frozenset()] = out.get(frozenset(), 0.0) + const
    return out

def minimal_poly(lincoeffs, Vj):
    """P_j = prod_{v in Vj} (S_j - v), S_j = sum lincoeffs[i] x_i, multilinear-reduced."""
    poly = {frozenset(): 1.0}
    for v in Vj:
        step = ml_mul_linear(poly, lincoeffs)          # S_j * poly
        for T, c in poly.items():                       # - v * poly
            step[T] = step.get(T, 0.0) - v * c
        poly = step
    return {frozenset(T): c for T, c in poly.items() if abs(c) > 1e-9}

# ----------------------------------------------------------------------------
# brute-force ground truth
# ----------------------------------------------------------------------------
def ground_truth(p, n, m, w):
    g, pts = domain(p, n)
    fibres = {}
    for M in itertools.combinations(range(n), m):
        z = syndrome(M, pts, p, w)
        fibres.setdefault(z, []).append(M)
    Lmax = max(len(v) for v in fibres.values())
    zmax = [z for z, v in fibres.items() if len(v) == Lmax]
    return dict(g=g, pts=pts, fibres=fibres, Lmax=Lmax, zmax=sorted(zmax))

# ----------------------------------------------------------------------------
# build & solve the SDP
# ----------------------------------------------------------------------------
def monomials_upto(n, deg):
    ms = []
    for k in range(deg + 1):
        for c in itertools.combinations(range(n), k):
            ms.append(frozenset(c))
    return ms

def build_and_solve(p, n, m, w, z, level, pts, coeffs,
                    use_syndrome=True, oracle_S=None, anchor_psd=True,
                    solver="SCS", eps=1e-6, verbose=False, max_iters=200000):
    """
    level = t. Moment matrix over multilinear monomials of degree <= t.
    use_syndrome: include family (C4).  oracle_S: if given (list of frozenset
      supports of the true fibre), also impose the FULL degree-<=2t vanishing
      ideal of S (diagnostic 'oracle').
    Returns dict with value, status, timing, diagnostics.
    """
    import cvxpy as cp
    t = level
    twod = 2 * t
    # ---- moment index set: all |T| <= 2t
    all_T = monomials_upto(n, twod)
    idx = {T: k for k, T in enumerate(all_T)}
    NY = len(all_T)
    y = cp.Variable(NY, name="y")

    # ---- moment-matrix monomial basis |a| <= t
    basis = monomials_upto(n, t)
    Nb = len(basis)

    # constant slice moments U(x^T) = C(n-|T|, m-|T|)
    def Uconst(T):
        k = len(T)
        return comb(n - k, m - k) if m - k >= 0 else 0

    # ---- build selection so that vec(M) = Psel @ y  (M[r,c] = y[idx[br u bc]])
    import scipy.sparse as sp
    rows = []; cols = []; data = []
    Uvec = np.zeros(Nb * Nb)
    for r, br in enumerate(basis):
        for c, bc in enumerate(basis):
            u = br | bc
            rows.append(r * Nb + c); cols.append(idx[u]); data.append(1.0)
            Uvec[r * Nb + c] = Uconst(u)
    Psel = sp.csr_matrix((data, (rows, cols)), shape=(Nb * Nb, NY))
    Mexpr = cp.reshape(Psel @ y, (Nb, Nb), order="C")
    Umat = Uvec.reshape(Nb, Nb)

    cons = []
    # (C1) moment PSD
    cons.append(Mexpr >> 0)
    # (C1') anchor: U - L is a non-negative measure.
    #   Full form: its moment matrix Mbar = M(U) - M(L) >> 0 (second PSD cone).
    #   Scalar form (always valid & cheap): its diagonal >= 0, i.e.
    #       y_T <= U(x^T) = C(n-|T|, m-|T|)  for every |T| <= 2t.
    #   The scalar form alone already makes L(1) bounded (<= 8008); the full
    #   PSD form is a tightening.  Both are proved valid for the true counting L.
    Uy = np.array([comb(n - len(T), m - len(T)) if m - len(T) >= 0 else 0
                   for T in all_T], dtype=float)
    cons.append(y <= Uy)                     # scalar anchor (always)
    if anchor_psd:
        cons.append((Umat - Mexpr) >> 0)     # full anchor PSD cone (tightening)
    # (C3) non-negativity of all counts
    cons.append(y >= 0)
    # objective normalisation: y_empty is the value
    e0 = idx[frozenset()]

    # ---- all EQUALITY constraints are homogeneous (== 0); build them as sparse
    #      rows of a single matrix Aeq for fast canonicalisation.
    erows = []; ecols = []; edata = []; nrow = 0
    def add_row(coeff_map):
        nonlocal nrow
        for T, c in coeff_map.items():
            if abs(c) < 1e-12:
                continue
            erows.append(nrow); ecols.append(idx[T]); edata.append(c)
        nrow += 1

    # (C2) slice localising equalities, |a| <= 2t-1:
    #   sum_{i not in a} y_{a u i} - (6-|a|) y_a = 0
    for a in monomials_upto(n, twod - 1):
        cm = {}
        for i in range(n):
            if i in a:
                continue
            u = a | {i}
            cm[u] = cm.get(u, 0.0) + 1.0
        cm[a] = cm.get(a, 0.0) - (m - len(a))
        add_row(cm)

    # (C4) syndrome product-of-lifts localising equalities: L(P_j x^a) = 0
    dj_list = []
    if use_syndrome:
        for j in range(w):
            lincoeffs = coeffs[j]
            srt = sorted(lincoeffs)
            Smin = sum(srt[:m]); Smax = sum(srt[-m:])
            Vj = [v for v in range(Smin, Smax + 1) if v % p == z[j]]
            Pj = minimal_poly(lincoeffs, Vj)      # dict frozenset->coeff
            dj = max(len(T) for T in Pj)          # = |Vj|
            dj_list.append(len(Vj))
            scale = max(abs(c) for c in Pj.values())   # condition the row
            for a in monomials_upto(n, twod - dj):
                cm = {}
                for T, cc in Pj.items():
                    u = T | a
                    cm[u] = cm.get(u, 0.0) + cc / scale
                add_row(cm)

    if nrow > 0:
        Aeq = sp.csr_matrix((edata, (erows, ecols)), shape=(nrow, NY))
        cons.append(Aeq @ y == 0)

    # (oracle) FULL degree-<=2t vanishing ideal of S: L supported on S.
    # Equivalent, and numerically cleaner: pin y_T = #{x in S : supp(x) >= T}
    # up to the global scale? No -- that would fix the value. Instead impose the
    # exact linear relations: for the true measure the moment vector lies in the
    # cone spanned by the point-evaluation vectors {(x^T)_T : x in S}. We impose
    # y in span_{>=0}? That's just L>=0 measure on S. Simplest correct oracle:
    # add L(g)=0 for a spanning set g of the degree-<=2t vanishing ideal of S.
    # We generate that ideal's constraints as: y must be orthogonal to every
    # vector w with sum_{x in S} w.(x^T)=... -- implemented by requiring
    # y = A @ mu, mu>=0, A[:,k] = point-eval vector of the k-th member of S.
    if oracle_S is not None:
        mu = cp.Variable(len(oracle_S), nonneg=True)
        Acol = np.zeros((NY, len(oracle_S)))
        for k, supp in enumerate(oracle_S):
            for ti, T in enumerate(all_T):
                Acol[ti, k] = 1.0 if T <= supp else 0.0
        cons.append(y == Acol @ mu)

    prob = cp.Problem(cp.Maximize(y[e0]), cons)
    t0 = time.time()
    kw = dict(verbose=verbose)
    if solver == "SCS":
        kw.update(eps=eps, max_iters=max_iters)
    try:
        prob.solve(solver=solver, **kw)
    except Exception as ex:
        return dict(value=None, status=f"EXC:{ex}", time=time.time() - t0,
                    Nb=Nb, NY=NY, dj=dj_list)
    val = None if y.value is None else float(y[e0].value)
    return dict(value=val, status=prob.status, time=time.time() - t0,
                Nb=Nb, NY=NY, dj=dj_list, ncons=len(cons))
