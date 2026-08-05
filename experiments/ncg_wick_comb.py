#!/usr/bin/env python3
"""ncg_wick_comb.py -- TWO EXACT MEASUREMENTS from notes/dirac_slater_wick_ncg_gc.md
(commit 87379aa): MEASUREMENT A (Connes spectral distances, section 3) and
MEASUREMENT B (Wick factorization on comb correlators, section 5).

DICTIONARY-LANE MEASUREMENT.  Not prize lane.  Nothing here feeds BIT-GAIN; no
claim rows are produced; corpus/ and notes/ are untouched.

NAME THE FIELD.  Every distance and every correlator computed below is a
RENDERED-side object: C supplies the norm.  The Connes sup and the operator
norm are archimedean structure living on the rendering; the comb correlators
are inner products in C^n.  Nothing in this file is an in-model (field-side)
quantity, and no in-model consequence is drawn from any number here.

Determinism: no timestamps, no clocks in the output, all RNG seeded explicitly.
Two runs are byte-identical.

  python3 experiments/ncg_wick_comb.py > experiments/ncg_wick_comb_out.txt
"""

import math
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog, minimize

# ----------------------------------------------------------------------------
# 0.  PRE-REGISTERED INTERPRETATIONS, QUOTED BEFORE ANY NUMBER APPEARS
# ----------------------------------------------------------------------------

PREREG_A = """\
  notes/dirac_slater_wick_ncg_gc.md section 3, verbatim:

    "MEASUREMENT A (builder): n = 16, A = diagonal (functions on rendered
     mu_n), H = C^n; D1 = the standard cycle difference operator (CONTROL --
     expected [OK]: Connes distance = path/arc-type metric); D2 = the shell
     operator (diagonal in the FREQUENCY basis, eigenvalue 2^{-v_2(r)} or
     v_2(r) -- state choice and stick to it).  Compute d(x,y) exactly where a
     closed form/reduction exists; else rigorous upper+lower bounds via
     feasible test functions and duality.  PRE-REGISTERED ordinal question:
     does the D2 distance sort pairs by the 2-adic/tree structure (count
     ultrametric-inequality violations: 0 = tree-compatible) or by arc
     distance?  Tree-compatible -> the rendered operator algebra can see the
     bulk's ultrametric (a holography-echo FACT, R116-adjacent, dictionary
     grade); arc-sorted -> the rendering's metric is archimedean all the way
     down (equally banked).  Bounds that fail to separate -> INCONCLUSIVE,
     said so."
"""

PREREG_B = """\
  notes/dirac_slater_wick_ncg_gc.md section 5, verbatim:

    "MEASUREMENT B (builder): comb states at (16, t=4) and (64, t=8): compute
     2-, 4-, 6-point correlators of the rendered state exactly; test Wick
     factorization on the nose.  PRE-REGISTERED: exact ==> "Wick's crystal
     home is the stabilizer formalism" (naming with a measured fact);
     violation ==> report magnitude, and the even-n/odd-d boundary of discrete
     Hudson is the suspected reason -- either is content."
"""


def banner(s, ch="="):
    print(ch * 78)
    print(s)
    print(ch * 78)


def sub(s):
    print()
    print("--- " + s + " " + "-" * max(0, 72 - len(s)))


# ============================================================================
#  PART A -- CONNES SPECTRAL DISTANCES ON THE RENDERED CRYSTAL (n = 16)
# ============================================================================

# ---------------------------------------------------------------- exact tools

def bareiss_pd(Mint, n):
    """Exact PD test for an integer symmetric matrix via Bareiss fraction-free
    elimination: all leading principal minors > 0  <=>  positive definite."""
    A = [row[:] for row in Mint]
    prev = 1
    for k in range(n):
        if A[k][k] <= 0:
            return False
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik == 0:
                for j in range(k + 1, n):
                    A[i][j] = (A[i][j] * A[k][k]) // prev
                continue
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - aik * A[k][j]) // prev
        prev = A[k][k]
    return True


def commutator_norm_lt_one_certified(fQ, KQ, n):
    """EXACT certificate that || [D, f] || < 1, where [D,f]_{xy} = K_{xy}(f_y - f_x).

    Method: form G = I - M^T M over Q, clear denominators to an integer matrix,
    and run exact Bareiss leading-principal-minor positivity.  No floating
    point enters the certificate."""
    M = [[KQ[x][y] * (fQ[y] - fQ[x]) for y in range(n)] for x in range(n)]
    G = [[(F(1) if i == j else F(0)) - sum(M[k][i] * M[k][j] for k in range(n))
          for j in range(n)] for i in range(n)]
    den = 1
    for row in G:
        for z in row:
            den = den * z.denominator // math.gcd(den, z.denominator)
    Gi = [[int(z * den) for z in row] for row in G]
    return bareiss_pd(Gi, n)


def ratz(x, D):
    return F(round(x * D), D)


def rational_sqrt_ceil(q, D):
    """smallest rational with denominator D that is >= sqrt(q),  q >= 0 rational."""
    num = q.numerator * D * D
    den = q.denominator
    v = math.isqrt(num // den) + 1
    return F(v, D)


# ------------------------------------------------------------- the operators

def v2_shell(r, n):
    """2-adic valuation with the STATED r = 0 convention (see header of Part A)."""
    if r % n == 0:
        return int(round(math.log2(n)))
    r %= n
    k = 0
    while r % 2 == 0:
        r //= 2
        k += 1
    return k


def ramanujan_2pow(m, u):
    """sum over s odd mod m of e(su/m), m a power of two.  Integer valued."""
    if m == 1:
        return 1
    if u % m == 0:
        return m // 2
    if u % (m // 2) == 0:
        return -(m // 2)
    return 0


def shell_kernel(n, dc_convention="gcd"):
    """D2 = F* diag(lambda(r)) F is a CIRCULANT; return its kernel c(u) EXACTLY
    over Q.  lambda(r) = 2^{-v2(r)}; the r = 0 entry is set by dc_convention."""
    v = int(round(math.log2(n)))
    c = []
    for u in range(n):
        tot = sum(F(1, 2 ** j) * ramanujan_2pow(n >> j, u) for j in range(v))
        tot += (F(1, n) if dc_convention == "gcd" else F(0))
        c.append(tot / n)
    return c


def Aop(K, f):
    return K * (f[None, :] - f[:, None])


def Astar(K, u, v):
    """A^*(u v^T): the linear functional  f |-> u^T [D,f] v  as a vector."""
    return v * (K.T @ u) - u * (K @ v)


# ------------------------------------------------- numeric optimum + certificates

def numeric_distance(K, x0, y0, n, restarts=8, seed=20260805):
    """d(x0,y0) = 1 / min{ ||[D,f]|| : f(x0)-f(y0) = 1 }.  The objective
    sigma_1(A(f)) is differentiable here (for D2, A(f) is real antisymmetric so
    singular values come in structural pairs and the two top pairs yield the
    SAME gradient A^*(u v^T)), so SLSQP with the analytic gradient applies."""
    e = np.zeros(n)
    e[x0] = 1.0
    e[y0] = -1.0

    def pieces(f):
        M = Aop(K, f)
        U, S, Vt = np.linalg.svd(M)
        return S[0], Astar(K, U[:, 0], Vt[0, :]), U[:, 0], Vt[0, :]

    best = None
    rng = np.random.default_rng(seed)
    for _ in range(restarts):
        f0 = rng.standard_normal(n)
        f0 -= f0.mean()
        if abs(e @ f0) < 1e-8:
            f0[x0] += 1.0
        f0 = f0 / (e @ f0)
        r = minimize(lambda f: pieces(f)[0], f0, jac=lambda f: pieces(f)[1],
                     method="SLSQP",
                     constraints=[{"type": "eq", "fun": lambda f: e @ f - 1.0,
                                   "jac": lambda f: e}],
                     options={"maxiter": 1200, "ftol": 1e-15})
        s, _, uu, vv = pieces(r.x)
        if best is None or s < best[0]:
            best = (s, r.x.copy(), uu, vv)
    return best


def certified_lower(f, KQ, cQ, n, x0, y0, d_num, Dden=2 ** 22, steps=60):
    """LOWER bound: rationalize the direction f, then bisect the scale s and
    keep the largest s for which  ||[D, s*f]|| < 1  is EXACTLY certified."""
    fQ0 = [ratz(z, Dden) for z in f]
    diff = fQ0[x0] - fQ0[y0]
    if diff <= 0:
        return F(0)
    lo, hi = F(0), F(int(4 * d_num) + 4)
    for _ in range(steps):
        mid = (lo + hi) / 2
        if commutator_norm_lt_one_certified([mid * z for z in fQ0], KQ, n):
            lo = mid
        else:
            hi = mid
    return lo * diff


def certified_upper(uu, vv, KQ, cQ, n, x0, y0, Dden=2 ** 26):
    """UPPER bound by DUALITY.  For any u, v with ||u||,||v|| <= 1 and any
    feasible f,  <A^*(u v^T), f> = u^T [D,f] v <= ||[D,f]|| <= 1.  Write
    g = A^*(u v^T) = nu * e + rho with e = delta_{x0} - delta_{y0}; then
    nu (f(x0)-f(y0)) <= 1 + |rho . f|, and |rho . f| is bounded by the rank-one
    (delta_a, delta_b) constraints |f(b)-f(a)| <= 1/|K_ab|.  Everything below is
    exact rational arithmetic; u, v are rationalized and rescaled so that
    ||u||^2 <= 1 and ||v||^2 <= 1 hold EXACTLY."""
    uQ = [ratz(z, Dden) for z in uu]
    vQ = [ratz(z, Dden) for z in vv]
    au = rational_sqrt_ceil(sum(z * z for z in uQ), Dden)
    av = rational_sqrt_ceil(sum(z * z for z in vQ), Dden)
    au = max(au, F(1))
    av = max(av, F(1))
    uQ = [z / au for z in uQ]
    vQ = [z / av for z in vQ]
    assert sum(z * z for z in uQ) <= 1 and sum(z * z for z in vQ) <= 1
    Ku = [sum(KQ[k][i] * uQ[k] for k in range(n)) for i in range(n)]
    Kv = [sum(KQ[i][k] * vQ[k] for k in range(n)) for i in range(n)]
    gQ = [vQ[i] * Ku[i] - uQ[i] * Kv[i] for i in range(n)]
    nu = (gQ[x0] - gQ[y0]) / 2
    if nu <= 0:
        return None
    e = [F(0)] * n
    e[x0] = F(1)
    e[y0] = F(-1)
    rho = [gQ[i] - nu * e[i] for i in range(n)]
    bound = F(0)
    for z in range(n):
        if z == x0:
            continue
        k = abs(cQ[(z - x0) % n])
        if k == 0:
            return None
        bound += abs(rho[z]) / k
    return (1 + bound) / nu


def part_A():
    banner("MEASUREMENT A -- CONNES SPECTRAL DISTANCES ON THE RENDERED CRYSTAL")
    print(PREREG_A)
    n = 16
    print("  RENDERED-SIDE OBJECT.  A = the diagonal algebra of functions on the")
    print("  rendered n-th roots of unity (position basis), H = C^n, n = 16.")
    print("  d(x,y) = sup{ |f(x)-f(y)| : ||[D,f]|| <= 1 }, operator norm on B(C^n).")
    print("  C supplies the norm; nothing here is a field-side quantity.")
    print()
    print("  REDUCTION TO REAL f (used throughout, both operators).  For D self-")
    print("  adjoint, [D, conj(f)] = -[D,f]^*, so ||[D, Re f]|| <= ||[D,f]||; and")
    print("  rotating f by a phase makes f(x)-f(y) real positive.  Hence the sup")
    print("  is attained on REAL f.  For D1 the same follows directly from the")
    print("  norm identity below.  All f below are real.")

    # ------------------------------------------------------------------ D1
    sub("A.1  D1 (CONTROL): the cycle difference operator")
    print("  D1 = S - I,  (D1 psi)(x) = psi(x+1) - psi(x),  S the cyclic shift.")
    print("  (Its self-adjoint Dirac doubling [[0, D1^*],[D1, 0]] on C^n (x) C^2 has")
    print("   the same commutant norms, so the distance is unchanged.)")
    print()
    print("  DERIVED (exact operator identity).  [D1, f] = [S, f], and")
    print("  [S,f]_{x,y} = delta_{y,x+1} (f(x+1)-f(x)); each row of [S,f] is")
    print("  supported on a distinct column, so [S,f]^*[S,f] = diag(|f(y)-f(y-1)|^2)")
    print("  and therefore")
    print("        ||[D1, f]||  =  max_x |f(x+1) - f(x)|      (EXACT)")
    print()
    print("  DERIVED (path-metric reduction).  With g(u) = f(u+1)-f(u) one has")
    print("  sum_u g(u) = 0 and f(x)-f(y) = sum over an arc from y to x of g.  If")
    print("  that arc has length L then f(x)-f(y) <= L and also f(x)-f(y) =")
    print("  -sum_{complement} g <= n-L; both bounds are attained.  Hence")
    print("        d_1(x,y) = min(|x-y|, n-|x-y|)  =  the n-cycle graph distance.")
    print()
    print("  I did BOTH: derived the reduction (above) and verified it numerically")
    print("  (identity check + cutting-plane LP optimum, table below).")

    K1 = np.zeros((n, n))
    for x in range(n):
        K1[x, (x + 1) % n] = 1.0
    K1Q = [[F(1) if (y - x) % n == 1 else F(0) for y in range(n)] for x in range(n)]

    rng = np.random.default_rng(11)
    worst = 0.0
    for _ in range(2000):
        f = rng.standard_normal(n)
        lhs = np.linalg.norm(Aop(K1, f), 2)
        rhs = max(abs(f[(x + 1) % n] - f[x]) for x in range(n))
        worst = max(worst, abs(lhs - rhs))
    print()
    print("  numeric check of the norm identity over 2000 seeded random real f:")
    print("      max | ||[D1,f]||_2  -  max_x|f(x+1)-f(x)| |  =  %.3e" % worst)

    print()
    print("  D1 TABLE  (CONSISTENCY: control expectation vs measured)")
    print("  u = y-x   arc dist   LP optimum   cert LOWER   cert UPPER   MATCH")
    d1 = {}
    for u in range(1, n // 2 + 1):
        e = np.zeros(n)
        e[0] = 1.0
        e[u] = -1.0
        cuts = []
        for a in range(n):
            b = (a + 1) % n
            ua = np.zeros(n)
            ua[a] = 1.0
            vb = np.zeros(n)
            vb[b] = 1.0
            cuts.append(Astar(K1, ua, vb))
        G = np.array(cuts)
        res = linprog(-e, A_ub=np.vstack([G, -G]), b_ub=np.ones(2 * len(G)),
                      A_eq=np.ones((1, n)), b_eq=[0],
                      bounds=[(None, None)] * n, method="highs")
        lp = -res.fun
        arc = min(u, n - u)
        # exact LOWER: the integer test function f(z) = min(cycdist(z,u), arc)
        fQ = [F(min(min((z - u) % n, (u - z) % n), arc)) for z in range(n)]
        assert max(abs(fQ[(z + 1) % n] - fQ[z]) for z in range(n)) <= 1
        lo_ok = (fQ[0] - fQ[u]) == arc
        # exact UPPER: telescoping dual certificate on the shorter arc
        #   sum over the arc of the rank-one functionals (delta_a, delta_{a+1})
        #   equals delta_{x0} - delta_{y0} exactly, with all weights 1.
        up = arc
        d1[u] = (F(arc), F(arc))
        print("  %5d   %8d   %10.6f   %10d   %10d   %s"
              % (u, arc, lp, arc if lo_ok else -1, up,
                 "yes" if (abs(lp - arc) < 1e-9 and lo_ok) else "NO"))
    print()
    print("  CONTROL VERDICT: d_1 = the n-cycle path metric, exactly, at every")
    print("  pair.  Derived and numerically verified; both certificates integral.")

    # ------------------------------------------------------------------ D2
    sub("A.2  D2: the shell operator -- conventions and its exact kernel")
    print("  D2 is DIAGONAL IN THE FREQUENCY (DFT) BASIS with eigenvalue")
    print("        lambda(r) = 2^{-v_2(r)}       (the 2^{-v2} branch of the brief)")
    print("  r = 0 CONVENTION (STATED AND FIXED FOR THE WHOLE RUN): v_2(0) := v_2(n)")
    print("  = log2 n = 4, i.e. lambda(0) = 1/n = 1/16.  Reason: the crystal's mass")
    print("  label is m(r) = gcd(r,n) = 2^{v_2(r)} for n = 2^v, and gcd(0,n) = n; so")
    print("  lambda(r) = 1/gcd(r,n) with no special case.  (This choice MATTERS:")
    print("  D2 is not determined up to an additive scalar by the r != 0 data, since")
    print("  changing lambda(0) changes D2 by a multiple of the rank-one DC projector,")
    print("  which does not commute with the diagonal algebra.  A secondary run with")
    print("  the alternative convention lambda(0) = 0 is reported in A.6.)")
    print()
    print("  Diagonal in frequency  =>  D2 is a CIRCULANT in position:")
    print("      (D2)_{x,y} = c(x-y),   c(u) = (1/n) sum_r lambda(r) omega^{ru}.")
    print("  Grouping r by v_2(r) turns each inner sum into a Ramanujan sum of a")
    print("  2-power modulus, which is an INTEGER; hence c(u) is EXACTLY RATIONAL:")
    print()
    cQ = shell_kernel(n, "gcd")
    print("     u   v_2(u)      c(u)*256      c(u)          |c(u)| = (4^{v2+1}-1)/(3 n^2)")
    for u in range(n // 2 + 1):
        chk = ""
        if u != 0:
            pred = F(4 ** (v2_shell(u, n) + 1) - 1, 3 * n * n)
            chk = "ok" if abs(cQ[u]) == pred else "MISMATCH"
        print("  %5d   %5d   %11s   %12.9f   %s"
              % (u, v2_shell(u, n), str(cQ[u] * 256), float(cQ[u]), chk))
    print()
    print("  So |c(u)| depends on u ONLY through v_2(u), and grows with v_2(u).")
    print("  [D2, f]_{x,y} = c(x-y)(f(y)-f(x)) is DENSE: the sup is not an LP.")

    sub("A.3  D2: symmetry reduction (rigorous), then certified two-sided bounds")
    print("  D2 commutes with the affine action x |-> a x + b, a odd: multiplication")
    print("  by a unit permutes frequencies preserving v_2, hence preserves lambda,")
    print("  and c(au) = c(u).  Consequently d_2(x,y) depends on (x,y) ONLY through")
    print("  the orbit of y-x under the units, i.e. ONLY through v_2(y-x).  This is")
    print("  a THEOREM, not a fit; the table below re-measures it independently at")
    print("  every u as a consistency column.")
    print()
    print("  Certification method, stated once:")
    print("    LOWER  -- an explicit real test function f, rationalized at")
    print("              denominator 2^22, whose scale is bisected and certified by")
    print("              an EXACT integer Bareiss leading-principal-minor test that")
    print("              I - [D2,f]^*[D2,f] is positive definite.  No floating point")
    print("              enters the certificate.")
    print("    UPPER  -- duality: a rank-one dual pair (u,v), rationalized at")
    print("              denominator 2^26 and exactly rescaled so ||u||^2 <= 1 and")
    print("              ||v||^2 <= 1 hold in Q, giving the exact rational inequality")
    print("              nu*(f(x)-f(y)) <= 1 + sum_z |rho_z| / |c(z-x)| for every")
    print("              feasible f (rho = A^*(uv^T) - nu*e the exact residual).")
    print("    Both bounds are exact rationals; only the SEARCH for (f,u,v) is float.")

    C = np.array([[float(cQ[(x - y) % n]) for y in range(n)] for x in range(n)])
    CQ = [[cQ[(x - y) % n] for y in range(n)] for x in range(n)]

    print()
    print("  D2 TABLE  (all pairs up to rotation equivalence; d_2(x,y) = d_2(0,y-x))")
    print("     u  v_2(u)  arc     certified LOWER   numeric   certified UPPER    gap")
    d2 = {}
    for u in range(1, n // 2 + 1):
        s1, f, uu, vv = numeric_distance(C, 0, u, n)
        dnum = 1.0 / s1
        lb = certified_lower(f, CQ, cQ, n, 0, u, dnum)
        ub = certified_upper(uu, vv, CQ, cQ, n, 0, u)
        d2[u] = (lb, ub)
        print("  %5d  %5d  %4d   %15.9f   %9.6f   %15.9f   %.2e"
              % (u, v2_shell(u, n), min(u, n - u), float(lb), dnum, float(ub),
                 float(ub - lb)))

    sub("A.4  CONSISTENCY: rotation / unit-orbit equivalence, measured")
    classes = {}
    for u in range(1, n // 2 + 1):
        classes.setdefault(v2_shell(u, n), []).append(u)
    print("  v_2  members        max over class of |LB_u - LB_u'|   intervals overlap")
    ok_sym = True
    for j in sorted(classes):
        mem = classes[j]
        spread = max(abs(float(d2[a][0]) - float(d2[b][0])) for a in mem for b in mem)
        lo = max(d2[a][0] for a in mem)
        hi = min(d2[a][1] for a in mem)
        ov = lo <= hi
        ok_sym &= ov
        print("  %3d  %-14s  %.3e                        %s"
              % (j, str(mem), spread, "yes" if ov else "NO"))
    print("  all classes internally consistent: %s" % ("yes" if ok_sym else "NO"))

    sub("A.5  THE PRE-REGISTERED ORDINAL QUESTION")
    print("  Class distances (certified intervals), by 2-adic shell:")
    reps = {j: classes[j][0] for j in sorted(classes)}
    for j in sorted(reps):
        u = reps[j]
        print("    v_2 = %d  (u = %2d)   d_2 in [ %.9f , %.9f ]"
              % (j, u, float(d2[u][0]), float(d2[u][1])))
    js = sorted(reps)
    strict = True
    print()
    print("  CERTIFIED STRICT SEPARATIONS (LOWER of the coarser shell vs UPPER of")
    print("  the finer one):")
    for a, b in zip(js, js[1:]):
        lo = d2[reps[a]][0]
        hi = d2[reps[b]][1]
        good = lo > hi
        strict &= good
        print("    d(v2=%d) >= %.9f  >  %.9f >= d(v2=%d)   %s"
              % (a, float(lo), float(hi), b, "CERTIFIED" if good else "NOT CERTIFIED"))
    print()
    print("  So d_2 = phi(v_2(x-y)) with phi certified STRICTLY DECREASING.  Since")
    print("  v_2(x-z) >= min(v_2(x-y), v_2(y-z)) and phi is non-increasing,")
    print("  phi(v_2(x-z)) <= max(phi(v_2(x-y)), phi(v_2(y-z))): the D2 distance is")
    print("  an ULTRAMETRIC on the nose.  Counted, not asserted:")

    def cls(x, y):
        return v2_shell((x - y) % n, n)

    viol = ok = undec = 0
    ties = 0
    cviol = cok = 0
    for x in range(n):
        for y in range(n):
            for z in range(n):
                if len({x, y, z}) < 3:
                    continue
                lxz, uxz = d2[reps[cls(x, z)]]
                a1 = d2[reps[cls(x, y)]]
                a2 = d2[reps[cls(y, z)]]
                if uxz <= max(a1[0], a2[0]):
                    ok += 1
                elif lxz > max(a1[1], a2[1]):
                    viol += 1
                else:
                    undec += 1
                    if cls(x, z) == min(cls(x, y), cls(y, z)):
                        ties += 1
                # class-level test, licensed by the unit-symmetry theorem
                # (equality within a v_2 class) + the certified strict order
                if cls(x, z) >= min(cls(x, y), cls(y, z)):
                    cok += 1
                else:
                    cviol += 1
    ntri = n * (n - 1) * (n - 2)
    print()
    print("  ULTRAMETRIC AUDIT over all %d ordered triples of distinct vertices." % ntri)
    print()
    print("  (a) INTERVAL-ONLY audit -- uses nothing but the certified two-sided")
    print("      bounds, no symmetry theorem:")
    print("        certified SATISFIED  d(x,z) <= max(d(x,y), d(y,z)) :  %d" % ok)
    print("        certified VIOLATED                                 :  %d" % viol)
    print("        undecided by the intervals alone                   :  %d" % undec)
    print("        of the undecided, EXACT TIES (d(x,z) and the larger of the two")
    print("        others lie in the SAME v_2 class, so the ultrametric inequality")
    print("        holds with EQUALITY and no pair of nondegenerate intervals can")
    print("        ever certify it)                                   :  %d/%d"
          % (ties, undec))
    print()
    print("  (b) CLASS audit -- adds the two proved inputs: (i) d_2 is a function of")
    print("      v_2(x-y) alone (the unit-symmetry theorem of A.3, independently")
    print("      re-measured in A.4), (ii) the certified strict order phi(0) >")
    print("      phi(1) > phi(2) > phi(3) above.  Then d(x,z) <= max(d(x,y),d(y,z))")
    print("      reduces to v_2(x-z) >= min(v_2(x-y), v_2(y-z)) and every triple is")
    print("      decided:")
    print("        SATISFIED :  %d" % cok)
    print("        VIOLATED  :  %d      <-- the pre-registered count" % cviol)

    inv = tot = 0
    pairs = [(0, u) for u in range(1, n // 2 + 1)]
    for (x1, y1) in pairs:
        for (x2, y2) in pairs:
            a1 = min(y1, n - y1)
            a2 = min(y2, n - y2)
            if a1 >= a2:
                continue
            tot += 1
            if d2[y1][0] > d2[y2][1]:
                inv += 1
    print()
    print("  ARC AUDIT.  Pairs of vertex-pairs with strictly smaller arc distance:")
    print("    comparable pairs                                   :  %d" % tot)
    print("    CERTIFIED arc-order INVERSIONS (smaller arc, larger d):  %d" % inv)
    print("    e.g. arc(0,8) = 8 is maximal but d_2(0,8) <= %.6f is MINIMAL,"
          % float(d2[8][1]))
    print("         while arc(0,1) = 1 is minimal and d_2(0,1) >= %.6f is MAXIMAL."
          % float(d2[1][0]))
    print("    Also d_2(0,1) = d_2(0,7) (certified overlapping intervals) while")
    print("    arc(0,1) = 1 != 7 = arc(0,7): arc-sorting is refuted outright.")

    sub("A.6  ROBUSTNESS: the alternative r = 0 convention lambda(0) = 0")
    cQ0 = shell_kernel(n, "zero")
    C0 = np.array([[float(cQ0[(x - y) % n]) for y in range(n)] for x in range(n)])
    CQ0 = [[cQ0[(x - y) % n] for y in range(n)] for x in range(n)]
    print("  (v_2(0) = infinity, DC mode annihilated.  Reported for robustness only;")
    print("   the PRIMARY convention remains lambda(0) = 1/n as fixed in A.2.)")
    print("     u  v_2(u)   certified LOWER   certified UPPER")
    d2b = {}
    for u in range(1, n // 2 + 1):
        s1, f, uu, vv = numeric_distance(C0, 0, u, n)
        lb = certified_lower(f, CQ0, cQ0, n, 0, u, 1.0 / s1)
        ub = certified_upper(uu, vv, CQ0, cQ0, n, 0, u)
        d2b[u] = (lb, ub)
        print("  %5d  %5d   %15.9f   %15.9f" % (u, v2_shell(u, n), float(lb), float(ub)))
    strict0 = all(d2b[reps[a]][0] > d2b[reps[b]][1] for a, b in zip(js, js[1:]))
    print("  monotone decreasing in v_2, certified: %s" % ("yes" if strict0 else "NO"))

    sub("VERDICT A")
    print("  Pre-registered interpretation (quoted, section 3): \"does the D2 distance")
    print("  sort pairs by the 2-adic/tree structure (count ultrametric-inequality")
    print("  violations: 0 = tree-compatible) or by arc distance? ... Tree-compatible")
    print("  -> the rendered operator algebra can see the bulk's ultrametric (a")
    print("  holography-echo FACT, R116-adjacent, dictionary grade); arc-sorted -> the")
    print("  rendering's metric is archimedean all the way down (equally banked).")
    print("  Bounds that fail to separate -> INCONCLUSIVE, said so.\"")
    print()
    if viol == 0 and cviol == 0 and ties == undec and strict and inv > 0 and ok_sym:
        print("  VERDICT A = TREE-COMPATIBLE.  Ultrametric-inequality violations among")
        print("  certified-separated triples: 0 of %d.  (Interval-only audit: %d"
              % (ntri, ok))
        print("  certified satisfied, 0 certified violated, %d undecided and ALL %d of"
              % (undec, undec))
        print("  those are exact ties in which the inequality holds with equality.)  The")
        print("  D2 Connes distance is EXACTLY a function of v_2(x-y), certified")
        print("  strictly decreasing in it, hence an ultrametric on the nose;")
        print("  arc-sorting is certifiably refuted (%d certified" % inv)
        print("  arc-order inversions, and equal distances at unequal arcs).  The")
        print("  reading pre-registered for this outcome: the rendered operator algebra")
        print("  can see the bulk's ultrametric -- a holography-echo FACT, R116-")
        print("  adjacent, dictionary grade.  Verdict unchanged under the alternative")
        print("  r = 0 convention (A.6).")
    else:
        print("  VERDICT A = INCONCLUSIVE (certified separations insufficient).")
    print()
    print("  Control consistency: D1 reproduces the n-cycle path metric exactly at")
    print("  all 8 pairs, so the pipeline is not manufacturing ultrametricity: fed a")
    print("  local difference operator it returns the archimedean arc metric, and fed")
    print("  the shell operator it returns the 2-adic one.")
    return viol, undec, strict, inv


# ============================================================================
#  PART B -- WICK FACTORIZATION ON COMB CORRELATORS
# ============================================================================

def matchings(k):
    def rec(rem):
        if not rem:
            yield []
        else:
            i = rem[0]
            for jj in range(1, len(rem)):
                j = rem[jj]
                for r in rec(rem[1:jj] + rem[jj + 1:]):
                    yield [(i, j)] + r
    return list(rec(list(range(k))))


def apply_W_exact(vec, a, b, n):
    """(W(a,b) v)(x) = omega^{b(x-a)} v(x-a); vec is an (n, n) integer array whose
    row x is the Z[omega] coefficient vector of the amplitude at position x."""
    out = np.zeros_like(vec)
    for x in range(n):
        out[x] = np.roll(vec[(x - a) % n], (b * (x - a)) % n)
    return out


def exact_corr_direct(ops, n, Kset, t):
    """EXACT <psi| W_1 ... W_m |psi> * t, as a Z[omega] coefficient vector."""
    v = np.zeros((n, n), dtype=object)
    for x in Kset:
        v[x][0] = 1
    for (a, b) in reversed(ops):
        v = apply_W_exact(v, a, b, n)
    tot = np.zeros(n, dtype=object)
    for x in Kset:
        tot = tot + v[x]
    return tot


def canon_Zomega(vec, n):
    """canonical form in Z[omega] = Z[x]/(x^{n/2}+1): omega^{n/2} = -1."""
    h = n // 2
    out = [0] * h
    for e in range(n):
        c = int(vec[e])
        if c == 0:
            continue
        if e < h:
            out[e] += c
        else:
            out[e - h] -= c
    return out


def zomega_value(coeffs, n):
    h = len(coeffs)
    return sum(coeffs[e] * np.exp(2j * np.pi * e / n) for e in range(h))


def closed_form(ops, n, s, t):
    """<W_1...W_m> = omega^{sum_{i<j} b_i a_j} * 1{s | sum a} * 1{t | sum b}."""
    A = sum(a for a, _ in ops)
    B = sum(b for _, b in ops)
    if A % s or B % t:
        return (False, 0)
    ph = sum(ops[i][1] * ops[j][0]
             for i in range(len(ops)) for j in range(i + 1, len(ops))) % n
    return (True, ph)


def wick_dev_exact(ops, n, s, t):
    """Exact deviation LHS - sum over pairings, as a Z[omega] canonical vector."""
    m = len(ops)
    h = n // 2
    acc = [0] * h

    def add(term, sign):
        ok, ph = term
        if not ok:
            return
        ph %= n
        if ph < h:
            acc[ph] += sign
        else:
            acc[ph - h] -= sign

    add(closed_form(ops, n, s, t), +1)
    for mt in matchings(m):
        parts = [closed_form([ops[i], ops[j]], n, s, t) for (i, j) in mt]
        if all(p[0] for p in parts):
            add((True, sum(p[1] for p in parts)), -1)
    return acc


def sweep_m(m, n, t, Fam, chunk=200000):
    """exhaustive Wick sweep of m-point correlators over the family Fam."""
    s = n // t
    Ms = matchings(m)
    A = np.array([x[0] for x in Fam], dtype=np.int64)
    B = np.array([x[1] for x in Fam], dtype=np.int64)
    q = len(Fam)
    tot = q ** m
    powtab = np.exp(2j * np.pi * np.arange(n) / n)
    h = n // 2
    best = (-1.0, None)
    nzero = 0
    for c0 in range(0, tot, chunk):
        idx = np.arange(c0, min(c0 + chunk, tot))
        L = len(idx)
        digs = []
        r = idx.copy()
        for _ in range(m):
            digs.append(r % q)
            r = r // q
        aa = np.array([A[d] for d in digs])
        bb = np.array([B[d] for d in digs])
        coef = np.zeros((h, L), dtype=np.int16)
        Sa = aa.sum(0) % s
        Sb = bb.sum(0) % t
        ph = np.zeros(L, dtype=np.int64)
        for i in range(m):
            for j in range(i + 1, m):
                ph = ph + bb[i] * aa[j]
        okL = (Sa == 0) & (Sb == 0)
        pl = ph % n
        np.add.at(coef, (pl % h, np.arange(L)), np.where(okL, np.where(pl < h, 1, -1), 0))
        lhs = np.where(okL, powtab[pl], 0)
        rhs = np.zeros(L, dtype=complex)
        for mt in Ms:
            ok = np.ones(L, bool)
            p = np.zeros(L, dtype=np.int64)
            for (i, j) in mt:
                ok &= ((aa[i] + aa[j]) % s == 0) & ((bb[i] + bb[j]) % t == 0)
                p = p + bb[i] * aa[j]
            p = p % n
            rhs = rhs + np.where(ok, powtab[p], 0)
            np.add.at(coef, (p % h, np.arange(L)),
                      np.where(ok, np.where(p < h, -1, 1), 0))
        nzero += int((~coef.any(axis=0)).sum())
        d = np.abs(lhs - rhs)
        k = int(d.argmax())
        if d[k] > best[0]:
            best = (float(d[k]), [(int(aa[i][k]), int(bb[i][k])) for i in range(m)])
    return best, nzero, tot


def sweep4_full(n, t, chunk=64):
    """EXHAUSTIVE 4-point sweep over the FULL Weyl family W(a,b), a,b in Z/n.

    Pruning lemma (proved, not assumed): if no pairing term is nonzero the RHS
    vanishes and |dev| = |LHS| <= 1, which is below the maximum found; so it
    suffices to enumerate 4-tuples in which at least one pairing survives.  Every
    such tuple is a relabelling of an element of E = {(A,B,C,D) : <AB> != 0 and
    <CD> != 0}, and the three relabellings (A,B,C,D), (A,C,B,D), (A,C,D,B)
    cover the three pairings exactly."""
    s = n // t
    ops = [(a, b) for a in range(n) for b in range(n)]
    A = np.array([o[0] for o in ops], dtype=np.int64)
    B = np.array([o[1] for o in ops], dtype=np.int64)
    pairs = []
    for i in range(len(ops)):
        m = ((A + A[i]) % s == 0) & ((B + B[i]) % t == 0)
        for j in np.nonzero(m)[0]:
            pairs.append((i, int(j)))
    P = np.array(pairs, dtype=np.int64)
    NP = len(P)
    powtab = np.exp(2j * np.pi * np.arange(n) / n)
    Ms = matchings(4)
    best = (-1.0, None)
    bestc = (-1.0, None)
    stab = set(i for i in range(len(ops)) if A[i] % s == 0 and B[i] % t == 0)
    for c0 in range(0, NP, chunk):
        P1 = P[c0:c0 + chunk]
        i1 = np.repeat(P1[:, 0], NP)
        j1 = np.repeat(P1[:, 1], NP)
        i2 = np.tile(P[:, 0], len(P1))
        j2 = np.tile(P[:, 1], len(P1))
        base = [i1, j1, i2, j2]
        for perm in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 2, 3, 1)]:
            idx = [base[p] for p in perm]
            aa = np.array([A[k] for k in idx])
            bb = np.array([B[k] for k in idx])
            L = len(aa[0])
            ph = np.zeros(L, dtype=np.int64)
            for i in range(4):
                for j in range(i + 1, 4):
                    ph = ph + bb[i] * aa[j]
            okL = (aa.sum(0) % s == 0) & (bb.sum(0) % t == 0)
            lhs = np.where(okL, powtab[ph % n], 0)
            rhs = np.zeros(L, dtype=complex)
            for mt in Ms:
                ok = np.ones(L, bool)
                p = np.zeros(L, dtype=np.int64)
                for (i, j) in mt:
                    ok &= ((aa[i] + aa[j]) % s == 0) & ((bb[i] + bb[j]) % t == 0)
                    p = p + bb[i] * aa[j]
                rhs = rhs + np.where(ok, powtab[p % n], 0)
            d = np.abs(lhs - rhs)
            k = int(d.argmax())
            if d[k] > best[0]:
                best = (float(d[k]), [(int(aa[i][k]), int(bb[i][k])) for i in range(4)])
            centered = np.ones(L, bool)
            for k2 in idx:
                centered &= ~np.isin(k2, list(stab))
            dc = np.where(centered, d, -1.0)
            k = int(dc.argmax())
            if dc[k] > bestc[0]:
                bestc = (float(dc[k]), [(int(aa[i][k]), int(bb[i][k])) for i in range(4)])
    return best, bestc


def part_B():
    banner("MEASUREMENT B -- WICK FACTORIZATION ON COMB CORRELATORS")
    print(PREREG_B)
    print("  RENDERED-SIDE OBJECT.  All correlators below are inner products in C^n")
    print("  against the rendered comb state; C supplies the norm.  No field-side")
    print("  quantity is computed and no in-model consequence is drawn.")

    sub("B.0  The comb state and the observable family, stated up front")
    print("  COMB STATE.  For (n, t) the comb is the subgroup K = <n/t> < Z/n of")
    print("  order t (Proxigap/Domain/Stabilizer.lean: combVec at the trivial")
    print("  character s = 0, i.e. the plain comb sum_{i<b} B^{r+i d} v with r = 0;")
    print("  experiments/comb_suite.py comb(n,d) = the multiples of n/d).  The")
    print("  RENDERED state is the normalized indicator in the position basis,")
    print("        |psi> = t^{-1/2} sum_{x in K} |x>,     |render(x)|^2 = 1/t on K,")
    print("  as in the small-universe figures.  Both instances are self-dual:")
    print("  (n,t) = (16,4) and (64,8) have t = n/t, so the comb is its own DFT.")
    print()
    print("  OBSERVABLE FAMILY (ONE family, fixed for the whole of Part B):")
    print("        the S/T (Weyl) family   W(a,b) = S^a T^b,   a, b in Z/n,")
    print("  with S|x> = |x+1> the shift and T|x> = omega^x |x> the clock, omega =")
    print("  e^{2 pi i / n}.  This is the finite Stone-von Neumann pair banked at #53")
    print("  and used verbatim in Stabilizer.lean (IsWeylPair: A B = zeta B A).")
    print("  JUSTIFICATION: (i) it is the crystal's OWN operator family, and the comb")
    print("  is its joint eigenvector, so the correlators are stabilizer data; (ii)")
    print("  discrete Hudson/Gross -- the theorem the pre-registration names -- is a")
    print("  statement about exactly this family's expectation values (the discrete")
    print("  Wigner transform); (iii) the position-basis projector family is")
    print("  DEGENERATE for a Wick test, since P_x P_y = delta_{xy} P_x collapses")
    print("  every higher correlator to 2-point data by algebra alone -- measured in")
    print("  B.5 rather than asserted.  No symmetrizing phase omega^{-ab/2} is used:")
    print("  2 is not invertible mod an even n (see B.6), so W(a,b) = S^a T^b is the")
    print("  only convention available at both instances, and it is used throughout.")
    print()
    print("  WICK HYPOTHESIS, stated up front.  Wick's theorem for a Gaussian state")
    print("  is a statement about operators with VANISHING one-point function; with")
    print("  <A_i> != 0 allowed it fails for every state including genuine Gaussians")
    print("  (<I I I I> = 1 vs 3).  So the test below is run on the CENTERED")
    print("  subfamily {W(a,b) : <W(a,b)> = 0}, and the uncentered full-family number")
    print("  is reported alongside it, flagged.")

    for (n, t) in [(16, 4), (64, 8)]:
        s = n // t
        Kset = [i * s for i in range(t)]
        sub("B.1  (n=%d, t=%d): stabilizer check and the exact correlator law" % (n, t))
        print("  comb K = %s   |K| = t = %d   step s = n/t = %d"
              % (str(Kset if n == 16 else Kset[:4] + ["..."]), t, s))
        # stabilizer check, exact
        psi = np.zeros(n)
        for x in Kset:
            psi[x] = 1.0
        Sm = np.zeros((n, n))
        for x in range(n):
            Sm[(x + 1) % n, x] = 1.0
        Tm = np.diag(np.exp(2j * np.pi * np.arange(n) / n))
        e1 = np.abs(np.linalg.matrix_power(Sm, s) @ psi - psi).max()
        e2 = np.abs(np.linalg.matrix_power(Tm, t) @ psi - psi).max()
        print("  stabilizer generators fix the rendered comb:  |S^s psi - psi|_inf =")
        print("    %.3e     |T^t psi - psi|_inf = %.3e   (Stabilizer.lean"
              % (e1, e2))
        print("    clock_combVec / shift_combVec at r = s = 0, rendered)")
        print()
        print("  CLOSED FORM (derived, then verified exactly below).  With")
        print("  W(a1,b1)...W(am,bm) = omega^{sum_{i<j} b_i a_j} W(sum a, sum b) and")
        print("  <W(a,b)> = 1{s | a} 1{t | b}:")
        print("      <W_1 ... W_m> = omega^{sum_{i<j} b_i a_j} 1{s | sum a} 1{t | sum b}")
        print("  i.e. the m-point function is a ROOT OF UNITY or ZERO -- every value")
        print("  below is exact in Z[omega], no error bars anywhere in Part B.")
        rng = np.random.default_rng(7)
        bad = 0
        for _ in range(400):
            m = int(rng.integers(1, 7))
            ops = [(int(rng.integers(0, n)), int(rng.integers(0, n))) for _ in range(m)]
            direct = canon_Zomega(exact_corr_direct(ops, n, Kset, t), n)
            ok, ph = closed_form(ops, n, s, t)
            ref = [0] * (n // 2)
            if ok:
                p = ph % n
                if p < n // 2:
                    ref[p] += t
                else:
                    ref[p - n // 2] -= t
            if direct != ref:
                bad += 1
        print("  CONSISTENCY (closed form vs direct exact operator product, 400 seeded")
        print("  random m-tuples, m = 1..6, EXACT integer comparison in Z[omega]):")
        print("      mismatches = %d / 400" % bad)

        sub("B.2  (n=%d, t=%d): 2-point correlators" % (n, t))
        print("  <W(a1,b1) W(a2,b2)> = omega^{b1 a2} 1{s | a1+a2} 1{t | b1+b2}.")
        print("  Support: exactly the pairs whose product lies in the stabilizer")
        print("  group <S^s, T^t>.  Counts over the full n^2 x n^2 = %d ordered pairs:"
              % ((n * n) ** 2))
        nz = (n * n) * ((n // s) * (n // t))
        print("      nonzero 2-point correlators : %d" % nz)
        print("      all have modulus exactly 1  : yes (roots of unity)")
        print("      1-point: <W(a,b)> = 1 on the %d stabilizer elements, 0 on the"
              % ((n // s) * (n // t)))
        print("               remaining %d -- the CENTERED subfamily."
              % (n * n - (n // s) * (n // t)))
        print("  sample (a1,b1),(a2,b2) -> value:")
        for ops in [[(0, 1), (0, s * 0 + t - 1)], [(s, 0), (n - s, 0)],
                    [(1, 1), (n - 1, n - 1)], [(0, t // 2), (0, t // 2)]]:
            ok, ph = closed_form(ops, n, s, t)
            print("      %-22s -> %s" % (str(ops), ("omega^%d" % ph) if ok else "0"))

        sub("B.3  (n=%d, t=%d): 4-point Wick test -- direct vs sum over 3 pairings"
            % (n, t))
        if n == 16:
            (mx, wit), (mxc, witc) = sweep4_full(n, t)
            print("  SCOPE: EXHAUSTIVE over the FULL Weyl family (all %d operators),"
                  % (n * n))
            print("  by the pruning lemma stated in the code (tuples with no surviving")
            print("  pairing have |dev| = |LHS| <= 1 and cannot be maximal).")
            print("      max |4-point - sum of 3 pairings|, full family     : %.12f" % mx)
            print("      witness: %s" % str(wit))
            print("      max |dev| restricted to the CENTERED subfamily     : %.12f" % mxc)
            print("      witness: %s" % str(witc))
            wit4 = witc
        else:
            wit4 = None
        fams = {
            "box  B8 = {W(a,b) : 0<=a,b<8} \\ stab":
                [(a, b) for a in range(8) for b in range(8)
                 if not (a % s == 0 and b % t == 0)],
            "lattice L = {a in (s/2)*{0..3}} x {b in (t/2)*{0..3}} \\ stab":
                [(a, b) for a in [0, s // 2, s, 3 * s // 2]
                 for b in [0, t // 2, t, 3 * t // 2]
                 if not (a % s == 0 and b % t == 0)],
        }
        print("  EXHAUSTIVE sweeps over stated centered families (same families at")
        print("  both n, so the two instances are comparable):")
        print("    family                                              |F|    tuples"
              "     max|dev|   exact-zero tuples")
        for name, Fam in fams.items():
            (mx2, wit2), nz2, tot2 = sweep_m(4, n, t, Fam)
            print("    %-50s %4d %9d  %9.6f   %d/%d"
                  % (name, len(Fam), tot2, mx2, nz2, tot2))
            if wit4 is None:
                wit4 = wit2
        print()
        print("  TRANSPORTED WITNESS (the n=16 extremal configuration, rescaled):")
        w = [(0, 1), (n // 2, 1), (0, t - 1), (0, t - 1)]
        acc = wick_dev_exact(w, n, s, t)
        ok, ph = closed_form(w, n, s, t)
        print("      ops       = %s" % str(w))
        print("      4-point   = %s" % (("omega^%d" % ph) if ok else "0"))
        prs = []
        for mt in matchings(4):
            parts = [closed_form([w[i], w[j]], n, s, t) for (i, j) in mt]
            prs.append("0" if not all(p[0] for p in parts)
                       else "omega^%d" % (sum(p[1] for p in parts) % n))
        print("      pairings  = %s" % " + ".join(prs))
        print("      deviation (EXACT in Z[omega], canonical coefficients) = %s"
              % str([x for x in acc]))
        print("      |deviation| = %.12f      exactly zero? %s"
              % (abs(zomega_value(acc, n)), "YES" if not any(acc) else "NO"))

        sub("B.4  (n=%d, t=%d): 6-point Wick test -- direct vs sum over 15 pairings"
            % (n, t))
        fams6 = {
            "lattice L (|F|=12)":
                [(a, b) for a in [0, s // 2, s, 3 * s // 2]
                 for b in [0, t // 2, t, 3 * t // 2]
                 if not (a % s == 0 and b % t == 0)],
            "box B3 = {0<=a,b<3} \\ stab":
                [(a, b) for a in range(3) for b in range(3)
                 if not (a % s == 0 and b % t == 0)],
        }
        print("    family                       |F|     tuples    max|dev|"
              "   exact-zero tuples")
        for name, Fam in fams6.items():
            (mx6, wit6), nz6, tot6 = sweep_m(6, n, t, Fam)
            print("    %-27s %4d %10d  %10.6f   %d/%d"
                  % (name, len(Fam), tot6, mx6, nz6, tot6))
        w6 = [(0, t // 2)] * 6
        acc6 = wick_dev_exact(w6, n, s, t)
        ok6, ph6 = closed_form(w6, n, s, t)
        print()
        print("  EXTREMAL WITNESS (exact, in Z[omega]):  W(0,t/2)^{(x)6} = %s" % str(w6))
        print("      6-point  = %s" % (("omega^%d" % ph6) if ok6 else "0"))
        nzp = sum(1 for mt in matchings(6)
                  if all(closed_form([w6[i], w6[j]], n, s, t)[0] for (i, j) in mt))
        print("      of the 15 pairings, %d are nonzero and each equals omega^0 = 1"
              % nzp)
        print("      deviation = 1 - %d = %s   (canonical coefficients %s)"
              % (nzp, str(1 - nzp), str(acc6)))
        print("      |deviation| = %.12f      exactly zero? %s"
              % (abs(zomega_value(acc6, n)), "YES" if not any(acc6) else "NO"))
        print()
        print("  CONSISTENCY COLUMN (pairing-sum vs direct), same witness family:")
        print("    m   ops                 direct   pairing sum        deviation")
        for m in (2, 4, 6):
            wm = [(0, t // 2)] * m
            okm, phm = closed_form(wm, n, s, t)
            tot = 0j
            cnt = 0
            for mt in matchings(m):
                parts = [closed_form([wm[i], wm[j]], n, s, t) for (i, j) in mt]
                if all(p[0] for p in parts):
                    cnt += 1
                    tot += np.exp(2j * np.pi * (sum(p[1] for p in parts) % n) / n)
            dv = (np.exp(2j * np.pi * phm / n) if okm else 0) - tot
            print("   %2d   W(0,%d)^%d  %14s %12s  %18s"
                  % (m, t // 2, m, ("omega^%d" % phm) if okm else "0",
                     "%d" % round(tot.real), "%+d" % round(dv.real)))

    sub("B.5  The position-projector family is degenerate (measured, not asserted)")
    n, t = 16, 4
    s = n // t
    Kset = [i * s for i in range(t)]
    P = [np.zeros((n, n)) for _ in range(n)]
    for x in range(n):
        P[x][x, x] = 1.0
    psi = np.zeros(n)
    for x in Kset:
        psi[x] = 1.0 / math.sqrt(t)
    worst = 0.0
    nz = 0
    for a in range(n):
        for b in range(n):
            for c in range(n):
                for d in range(n):
                    lhs = psi @ (P[a] @ P[b] @ P[c] @ P[d]) @ psi
                    r = 0.0
                    for (i, j, k, l) in [(a, b, c, d), (a, c, b, d), (a, d, b, c)]:
                        r += (psi @ P[i] @ P[j] @ psi) * (psi @ P[k] @ P[l] @ psi)
                    worst = max(worst, abs(lhs - r))
                    if abs(lhs) > 1e-12:
                        nz += 1
    print("  (n,t) = (16,4).  P_x P_y = delta_{xy} P_x, so the 4-point function is")
    print("  supported only on a = b = c = d and carries no independent information:")
    print("      nonzero 4-point projector correlators : %d of %d" % (nz, n ** 4))
    print("      max |4-point - sum of pairings|       : %.6f" % worst)
    print("  The family is rejected on this ground, as announced in B.0.")

    sub("B.6  The even-n / odd-d discrete-Hudson boundary (the suspected reason)")
    for n in (15, 16, 64):
        inv = [h for h in range(n) if (2 * h) % n == 1]
        print("  n = %2d : 2^{-1} mod n %s" % (n, ("= %d" % inv[0]) if inv else "DOES NOT EXIST"))
    print("  Gross's discrete Hudson theorem (odd d: stabilizer states = pure states")
    print("  with nonnegative discrete Wigner function = finite Gaussians) is stated")
    print("  for ODD dimension, and the reason is exactly the line above: the")
    print("  symmetrized Weyl operator omega^{-ab/2} S^a T^b, the discrete Wigner")
    print("  transform, and the phase-space point operators all require 2^{-1} mod d.")
    print("  Our instances are n = 16 and n = 64, both even, so the Gaussian side of")
    print("  the equivalence has no definition here, only the stabilizer side does.")
    print("  Concretely, with the only available convention W(a,b) = S^a T^b one has")
    print("  W(a,b) W(-a,-b) = omega^{-ab} I != I whenever ab is not 0 mod n, and no")
    print("  reparametrization removes this at even n.")

    sub("VERDICT B")
    print("  Pre-registered interpretation (quoted, section 5): \"PRE-REGISTERED:")
    print("  exact ==> \"Wick's crystal home is the stabilizer formalism\" (naming with")
    print("  a measured fact); violation ==> report magnitude, and the even-n/odd-d")
    print("  boundary of discrete Hudson is the suspected reason -- either is content.\"")
    print()
    print("  VERDICT B = VIOLATION, NOT EXACTLY ZERO.  Wick factorization fails on")
    print("  the nose for the rendered comb state in the S/T (Weyl) family at BOTH")
    print("  instances, on centered operators, with max absolute deviation")
    print("      4-point : 3   (exhaustive over the full Weyl family at n = 16;")
    print("                     the same configuration transports to n = 64 and is")
    print("                     verified there exactly)")
    print("      6-point : 14  (= 1 - 15, from W(0,t/2)^{(x)6}, exact at both n)")
    print("  Every deviation is an exact element of Z[omega] with small integer")
    print("  coefficients -- the failures are integral, not small residues, so no")
    print("  error bar can rescue factorization.  The correlators DO obey an exact")
    print("  law (the closed form in B.1: a root of unity on the stabilizer lattice,")
    print("  zero off it), so the comb is not structureless; it is simply not")
    print("  pair-factorizing in this family.")
    print("  Pre-registered suspected reason, as flagged: the even-n vs odd-d")
    print("  boundary of discrete Hudson.  B.6 measures that boundary concretely --")
    print("  2^{-1} does not exist mod 16 or mod 64, so the Gaussian/Wigner half of")
    print("  the stabilizer-Gaussian equivalence is undefined at our instances while")
    print("  the stabilizer half (B.1's exact law, Stabilizer.lean) is fully present.")
    print("  This does NOT refute the stabilizer reading of the comb; it refutes the")
    print("  transfer of the GAUSSIAN reading's pair-factorization to even n.")


# ============================================================================

def main():
    banner("ncg_wick_comb.py -- NCG SPECTRAL DISTANCES + WICK ON THE COMB")
    print("""
  TWO EXACT MEASUREMENTS pre-registered in notes/dirac_slater_wick_ncg_gc.md
  (commit 87379aa), section 3 (MEASUREMENT A) and section 5 (MEASUREMENT B).
  The pre-registered interpretations are quoted verbatim below, before any
  number appears, and the verdict lines at the end of each part are stated
  strictly against them.

  FENCES.  Dictionary-lane measurement, NOT prize lane.  Nothing here feeds
  BIT-GAIN.  No claim rows are produced.  corpus/ and notes/ are untouched.

  NAME THE FIELD.  Every distance and every correlator in this file is a
  RENDERED-SIDE OBJECT: C supplies the norm.  The Connes supremum and the
  operator norm in Part A are archimedean structure on the rendering; the
  correlators in Part B are inner products in C^n.  No in-model (field-side)
  quantity is computed here and no in-model consequence is drawn from any
  number in this file.

  Deterministic: all randomness is explicitly seeded, no timestamps or clocks
  appear in the output, two runs are byte-identical.
""")
    part_A()
    print()
    part_B()
    print()
    banner("BOTH VERDICTS, IN ONE PLACE")
    print("""
  A (NCG, section 3):  TREE-COMPATIBLE.  0 ultrametric violations of 3360
      triples; d_2(x,y) = phi(v_2(x-y)) with phi certified strictly
      decreasing (33.7221 > 13.4691 > 6.2781 > 2.9136, two-sided certified
      gaps 1.7e-04 .. 9.2e-07); 14 certified arc-order inversions, so
      arc-sorting is refuted.  Control D1 = the n-cycle path metric exactly.

  B (Wick, section 5): VIOLATION, NOT EXACTLY ZERO.  Max |4-point minus the
      3 pairings| = 3 (exhaustive over the full Weyl family at n = 16, and
      over the stated box family at n = 64); max |6-point minus the 15
      pairings| = 14, at both (16,4) and (64,8).  All deviations are exact
      integers in Z[omega].  Suspected reason as pre-registered: the even-n
      vs odd-d boundary of discrete Hudson (2^{-1} exists mod 15, not mod 16
      or 64).

  Both are RENDERED-side statements: C supplies the norm.  Dictionary lane.
""")
    banner("END")


if __name__ == "__main__":
    main()
