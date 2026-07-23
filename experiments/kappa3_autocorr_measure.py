#!/usr/bin/env python3
"""kappa=3 SHIFT-VARIABLE autocorrelation of the Gauss-pair family — the KMS second-saving
measurement (lemma_x_strategy_audit.md C.3 / monodromy_layer2_attack.md sec5, sec8).

THE OBSERVABLE THE CORPUS NEVER MEASURED. The direct S_NP measurement (clm_stripe_dense,
layer2_generic_vs_degenerate_NP) aggregates all non-paired twist classes and sits at
threshold KEY = |S_NP|/(d^4 p^3.5) = O(1), no margin. The KMS mechanism (Kowalski-Michel-
Sawin bilinear forms) predicts a SEPARATELY measurable object: the autocorrelation of the
family vs the twist SHIFT tau, whose tau-sum controls the non-paired bilinear form.

OBJECT (dense t-line convention == the corpus threshold convention, clm_stripe_dense.py /
layer2_generic_vs_degenerate_NP.py run_dense; NOT the full-grid F_3 of
verify_monodromy_w2_twist.py — a full-grid cross-check is included, --grid):
  t_j(t)  = Sum_{a in F_p^x} rho^j(a) psi(a + t a^2),  t in {1..p-1},  rho of order d
  G_J(t)  = t_{j1} t_{j2} t_{j3},   J in (Z/d)^3  (ordered tuples)
  <G,G'>  = Sum_t G(t) conj(G'(t))
  C_tau   := Sum_J <G_J, G_{J+tau}>        (tau in (Z/d)^3; the shift autocorrelation)

EXACT FACTORIZATION (derived this session; the reason the measurement scales):
  C_tau = Sum_t A_{tau_1}(t) A_{tau_2}(t) A_{tau_3}(t),
  A_u(t) := Sum_{j in Z/d} t_j(t) conj(t_{j+u}(t))     (pointwise twist-shift autocorr).
  [A_u(t) = d Sum_{m in mu_s, m != 1} Sum_b rho^{-u}(b) psi(b(m-1) + t b^2(m^2-1)) + the
   m=1 term d(p-1)delta_{u=0}: a (s-1)-term family of twisted rank<=2 Weil sums — the
   "autocorrelation sheaf" of the shift variable, conductor O(1) per m-term.]
PAIRED part at shift tau: (J, J+tau) is paired iff J+tau is a permutation of J; then
G_{J+tau} = G_J identically, so P_tau = Sum_{J in locus(tau)} D_J with D_J = ||G_J||^2 >= 0.
locus(tau): identity => tau=0 (all J); transpositions => tau on a WALL (some tau_i = 0,
i.e. tau=(u,-u,0)-type, locus size d^2); 3-cycles => ANY tau with Sum tau = 0, locus size d
each. So C_{tau=0}^{NP} = 0 exactly and every resonant tau carries ~2d paired terms.
S_NP = Sum_{tau in Tau0} (C_tau - P_tau),  Tau0 = {tau : Sum tau_i = 0 mod d}, |Tau0| = d^2.

EXACT IDENTITIES asserted per domain (machine precision, the bookkeeping certificate):
  I1  C_0 = P_0 = strict diagonal = Sum_J D_J
  I2  Sum_{Tau0} C_tau = AGG = (1/d) Sum_m Sum_t |V_m(t)|^6,  V_m = Sum_j e(-2pi i jm/d) t_j
      (the sec8 stripe identity AGG = Sum_sigma ||W_sigma||^2, in Fourier form)
  I3  Sum_tau P_tau = PAIRED = Sum_J n(J) D_J   (n(J) = #distinct permutations of J)
  I4  Sum_{ALL tau in (Z/d)^3} C_tau = Sum_t |Sum_j t_j|^6   (run_dense's `total`)
  I5  direct pair-enumeration check of C_tau, P_tau at (41,5) and (97,8)   [--direct]

REGISTERED QUESTIONS/HYPOTHESES (before first run; per RESEARCH_METHODOLOGY.md sec 3 —
competing hypotheses, not predictions, where the corpus gives no basis to pick):
  R1 (generic-tau level). For NONWALL tau, does |C_tau^NP| sit at the double-sqrt KMS
      scale B1 = d^{3/2} p^{7/2} (sqrt-cancellation over m in A_u AND over t in the
      t-sum: (d sqrt(sp))^3 * sqrt(p) with s=(p-1)/d), i.e. med|C^NP|/B1 = O(1)?
  R2 (degenerate locus). Is the enhanced locus the 3 WALLS {tau_i = 0} (union of three
      order-d subgroups of Tau0, count 3(d-1) = Theta(d), p-independent)? Mechanism: on a
      wall, C_tau = Sum_t |A_u|^2 A_0 with A_0 >= 0 — exact positivity, no oscillation.
      Or do off-wall enhanced tau exist (eqpair (u,u,-2u), half-shifts u=d/2, ...)?
  R3 (aggregate split). S_NP = S_wall + S_gen. H_wall: the O(1) KEY is carried by the
      wall locus (additive/resonant, d^3 p^4-type scaling => KEY_wall ~ sqrt(p)/d, exactly
      O(1) at critical d~sqrt(p)) and S_gen is strictly sub-threshold (<= d^{3.5} p^{3.5},
      margin d^{-1/2}). H_gen: the generic part carries it (a genuine uniform-tau
      threshold saturation). CAVEAT registered: on a wall, Sum_t |A_u|^2 A_0 ~ d^2 p^4 and
      P_tau(transposition locus) ~ d^2 p^4 are the SAME order — the residual C^NP_wall is
      a cancellation between them and cannot be predicted by power counting; MEASURE.
  R4 (tau-cancellation). Does the nonwall sum show sqrt-cancellation in tau
      (|S_gen| ~ sqrt(#nonwall) * rms|C^NP|, coherence exponent ~ 1/2), the literal
      "second Weil saving on the shift variable"?

DOMAINS. In-phase primes (p = 1 mod 8, v2(p-1) >= 3): critical-density family d ~ sqrt(p)
up to p = 4177 (d = 58, 72); fixed d = 24, p in {241..4177}; fixed p = 2161, d in {8..48};
fixed p = 577, d in {8..48}; plus the exact clm_stripe_dense domains for KEY continuity.
Costs: build d p^2 (chunked GEMM), cubes d^3 p — all domains minutes-scale.

RESULTS (measured, first full run 2026-07-23; details in kappa3_autocorr_out.txt and
notes/kappa3_autocorr_numerics.md — verdicts vs the registered questions):
  R1 YES — generic-tau square-root cancellation CONFIRMED at the double-sqrt scale:
     med|C^NP_tau| = (1.2-3.0) * d^1.5 p^3.5 flat across the whole range; measured
     exponents d^{1.29-1.36}, p^{3.40}. A-level r_A = 0.65-0.81 (bounded eff. conductor).
  R2 YES, walls only — the degenerate locus is exactly (a subset of) the 3 wall
     subgroups {tau_i = 0}, count <= 3(d-1) = Theta(d), p-independent; 100% of >5x
     outliers on-wall in all 42 domains; ACTIVATES only for d >~ sqrt(p) (rho <~ 1.1),
     full wall separated at rho = 0.5. No off-wall degenerate tau anywhere.
  R3 DECIDED IN-RANGE — a clean global law BELOW threshold:
        |S_NP| = c * d^3.97 p^3.00   (R^2 = 0.995, 42 domains, p<=4177),  c ~ 5-10,
     i.e. exactly d^4 in d (d^5 excluded by a full ~p at criticality) and a FULL extra
     sqrt(p) below the d^4 p^3.5 threshold. On the critical line d~sqrt(p) (n=28):
     KEY = |S_NP|/(d^4 p^3.5) decays with slope -0.528 in p (0.97 at p=73 -> 0.10-0.14
     at p=4177); KEY_wall slope -0.527, KEY_gen -0.538 — same law for both parts.
     The corpus "KEY=O(1), no margin" was the small-p (<=577) window of this decay.
     S_NP < 0 in 41/42 domains (systematic sign; sole exception (2161,8), rho=5.8).
     S_gen and S_wall comparable at criticality; wall separates only at rho < 1.
  R4 NO for the signed mean, YES for the fluctuation — per-tau signed mean ~ d^2 p^3
     (= S_NP/d^2) is BELOW the per-tau typical |C^NP| ~ d^1.4 p^3.4, so the fluctuating
     part DOES cancel across tau (else S_NP would scale as d^2.4 p^3.4+, contradicting
     the measured d^4 p^3); what survives is a systematic aligned NEGATIVE bias
     (coh_exp 0.6-0.95). The aggregate is bias-dominated, not fluctuation-dominated.
"""

import argparse
import itertools
import math
import sys
import time

import numpy as np


# ----------------------------------------------------------------------------- utilities

def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def build_line_kernel(p, d, chunk=512):
    """t_j(t) for all j in Z/d, t in 1..p-1: shape (d, p-1). clm_stripe_dense convention."""
    g = primitive_root(p)
    tt = np.arange(p - 1)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    a2 = (a * a) % p
    base = np.exp(2j * np.pi * a / p)                       # psi(a)
    rho = np.exp(2j * np.pi * np.outer(np.arange(d), tt) / d)   # rho^j(g^tt)
    weighted = rho * base[None, :]                          # (d, p-1)
    tj = np.empty((d, p - 1), dtype=np.complex128)
    tline = np.arange(1, p)
    for lo in range(0, p - 1, chunk):
        tc = tline[lo:lo + chunk]
        quad = np.exp(2j * np.pi * np.outer(tc, a2) / p)    # (chunk, p-1) psi(t a^2)
        tj[:, lo:lo + chunk] = weighted @ quad.T
    return tj


def shift_autocorr(tj):
    """A[u, t] = Sum_j t_j(t) conj(t_{j+u}(t))."""
    d = tj.shape[0]
    A = np.empty_like(tj)
    for u in range(d):
        A[u] = (tj * np.conj(np.roll(tj, -u, axis=0))).sum(axis=0)
    return A


def triple_cube(A):
    """C[t1,t2,t3] = Sum_t A[t1,t] A[t2,t] A[t3,t]  (chunked GEMM, d^3 n flops)."""
    d = A.shape[0]
    C = np.empty((d, d, d), dtype=np.complex128)
    At = A.T.copy()
    for t1 in range(d):
        C[t1] = (A * A[t1][None, :]) @ At
    return C


def d_cube(W):
    """D[j,k,l] = Sum_t W[j,t] W[k,t] W[l,t] with W = |t_j|^2 (real)."""
    d = W.shape[0]
    D = np.empty((d, d, d), dtype=np.float64)
    Wt = W.T.copy()
    for j in range(d):
        D[j] = (W * W[j][None, :]) @ Wt
    return D


def perm_mult(d):
    """n(J) = number of DISTINCT permutations of the tuple J: 6 / 3 / 1."""
    j = np.arange(d)
    e12 = (j[:, None, None] == j[None, :, None])
    e13 = (j[:, None, None] == j[None, None, :])
    e23 = (j[None, :, None] == j[None, None, :])
    n = np.full((d, d, d), 6, dtype=np.int64)
    two_eq = (e12 | e13 | e23)
    n[two_eq] = 3
    n[e12 & e13] = 1
    return n


def locus_arrays(t1, t2, d):
    """Paired locus {J : J+tau in perms(J)} for tau=(t1,t2,t3), t3=-t1-t2, tau != 0."""
    t3 = (-t1 - t2) % d
    loc = set()
    r = range(d)
    # transpositions (walls)
    if t3 == 0 and t1 != 0:                       # (12): tau=(u,-u,0), J=(x, x+u, y)
        loc.update(((x, (x + t1) % d, y) for x in r for y in r))
    if t2 == 0 and t1 != 0:                       # (13): tau=(u,0,-u), J=(x, y, x+u)
        loc.update(((x, y, (x + t1) % d) for x in r for y in r))
    if t1 == 0 and t2 != 0:                       # (23): tau=(0,u,-u), J=(y, x, x+u)
        loc.update(((y, x, (x + t2) % d) for x in r for y in r))
    # 3-cycles: consistent for every tau in Tau0
    loc.update(((x, (x + t1) % d, (x + t1 + t2) % d) for x in r))
    loc.update(((x, (x - t2) % d, (x + t1) % d) for x in r))
    if not loc:
        return None
    idx = np.array(sorted(loc), dtype=np.int64)
    return idx[:, 0], idx[:, 1], idx[:, 2]


def tau_pattern(t1, t2, t3, d):
    if t1 == 0 or t2 == 0 or t3 == 0:
        return "wall"
    tags = []
    if t1 == t2 or t1 == t3 or t2 == t3:
        tags.append("eqpair")
    if d % 2 == 0 and d // 2 in (t1, t2, t3):
        tags.append("half")
    return "+".join(tags) if tags else "generic"


# ------------------------------------------------------------------------- main analysis

def analyze_domain(p, d, out, direct=False):
    t0 = time.time()
    s = (p - 1) // d
    rho_crit = s / math.sqrt(p)
    tj = build_line_kernel(p, d)
    A = shift_autocorr(tj)
    W = np.abs(tj) ** 2
    C = triple_cube(A)
    D = d_cube(W)
    nJ = perm_mult(d)
    strict = D.sum()
    PAIRED = float((nJ * D).sum())

    # --- identities
    Vm = np.fft.fft(tj, axis=0)                   # V_m(t) = Sum_j t_j e(-2pi i jm/d)
    AGG = float((np.abs(Vm) ** 6).sum() / d)      # I2 rhs
    total_all = float((np.abs(tj.sum(axis=0)) ** 6).sum())   # I4 rhs
    j1, j2 = np.meshgrid(np.arange(d), np.arange(d), indexing="ij")
    j3 = (-j1 - j2) % d
    Csub = C[j1, j2, j3]                          # C_tau on Tau0, shape (d,d) [tau=(t1,t2)]
    i1 = abs(C[0, 0, 0].real - strict) / strict   # part of I1 (P_0 = strict, below)
    i2 = abs(Csub.sum() - AGG) / abs(AGG)
    i4 = abs(C.sum() - total_all) / abs(total_all)

    # --- paired subtraction on Tau0
    P = np.zeros((d, d), dtype=np.float64)
    P[0, 0] = strict                              # tau=0: identity perm, all J
    for t1 in range(d):
        for t2 in range(d):
            if t1 == 0 and t2 == 0:
                continue
            ia, ib, ic = locus_arrays(t1, t2, d)
            P[t1, t2] = D[ia, ib, ic].sum()
    i3 = abs(P.sum() - PAIRED) / PAIRED
    Cnp = Csub - P                                # C_tau^{NP} on Tau0
    i1b = abs(Cnp[0, 0]) / strict                 # I1: C_0^{NP} = 0

    # --- off-sector (non-resonant) leakage: line convention only, grid-exact zero
    S_off = C.sum() - Csub.sum()

    # --- masks and statistics over Tau0 \ {0}
    t3g = j3
    wall = (j1 == 0) | (j2 == 0) | (t3g == 0)
    nz = np.ones((d, d), dtype=bool)
    nz[0, 0] = False
    absC = np.abs(Cnp)
    gen_mask = nz & ~wall
    wall_mask = nz & wall
    n_gen, n_wall = int(gen_mask.sum()), int(wall_mask.sum())
    med_gen = float(np.median(absC[gen_mask])) if n_gen else float("nan")
    max_gen = float(absC[gen_mask].max()) if n_gen else float("nan")
    med_wall = float(np.median(absC[wall_mask])) if n_wall else float("nan")
    max_wall = float(absC[wall_mask].max()) if n_wall else float("nan")

    # degenerate locus: registered rule |C^NP| > 5 * med_gen (and 10x reported too)
    deg5 = nz & (absC > 5 * med_gen)
    deg10 = nz & (absC > 10 * med_gen)
    n_deg5, n_deg5_wall = int(deg5.sum()), int((deg5 & wall).sum())
    n_deg10, n_deg10_wall = int(deg10.sum()), int((deg10 & wall).sum())
    # off-wall outliers, classified
    offw = deg5 & ~wall
    offw_pats = {}
    for a, b in zip(*np.nonzero(offw)):
        pat = tau_pattern(int(a), int(b), int(t3g[a, b]), d)
        offw_pats[pat] = offw_pats.get(pat, 0) + 1

    # top-5 |C^NP| taus with patterns
    flat = [(absC[a, b], int(a), int(b), int(t3g[a, b]))
            for a in range(d) for b in range(d) if nz[a, b]]
    flat.sort(reverse=True)
    top = [(v, (a, b, c), tau_pattern(a, b, c, d)) for v, a, b, c in flat[:5]]

    # --- aggregates
    S_NP = complex(Cnp[nz].sum())
    S_wall = complex(Cnp[wall_mask].sum())
    S_gen = complex(Cnp[gen_mask].sum())
    scale4 = d ** 4 * p ** 3.5
    scale5 = d ** 5 * p ** 3.5
    KEY = abs(S_NP) / scale4
    KEY_w = abs(S_wall) / scale4
    KEY_g = abs(S_gen) / scale4
    # tau-coherence of the generic part
    sum_abs_gen = float(absC[gen_mask].sum())
    rms_gen = float(np.sqrt((absC[gen_mask] ** 2).mean())) if n_gen else float("nan")
    coh = abs(S_gen) / sum_abs_gen if sum_abs_gen > 0 else float("nan")
    coh_exp = (math.log(abs(S_gen) / rms_gen) / math.log(n_gen)
               if n_gen > 1 and abs(S_gen) > 0 else float("nan"))

    # --- A-level (the shift-sheaf itself): generic-u pointwise size vs d*sqrt(s*p)
    absA = np.abs(A[1:])                          # u != 0
    r_A = float(np.median(absA)) / (d * math.sqrt(s * p)) if d > 1 else float("nan")

    # benchmarks
    B1 = d ** 1.5 * p ** 3.5                      # R1 double-sqrt per-tau scale
    r_gen = med_gen / B1 if n_gen else float("nan")
    r_wallmed = med_wall / (d ** 2 * p ** 4) if n_wall else float("nan")

    Sabs = abs(S_NP)
    ok = (i1 < 1e-8 and i1b < 1e-8 and i2 < 1e-8 and i3 < 1e-10 and i4 < 1e-8)
    dt = time.time() - t0
    v2 = (p - 1) & -(p - 1)
    print(f"=== p={p} d={d} s={s} rho=s/sqrt(p)={rho_crit:.3f} v2(p-1)={v2.bit_length()-1} "
          f"[{dt:.1f}s] ===", file=out)
    print(f"  identities I1={i1:.1e}/{i1b:.1e} I2={i2:.1e} I3={i3:.1e} I4={i4:.1e} "
          f"{'PASS' if ok else 'FAIL'}", file=out)
    print(f"  A-level: med|A_u|/(d*sqrt(sp)) = {r_A:.3f}   (u!=0, all t)", file=out)
    print(f"  |C^NP| on Tau0\\0: n_gen={n_gen} n_wall={n_wall}", file=out)
    print(f"    gen : med={med_gen:.4g} max={max_gen:.4g}  med/B1[d^1.5 p^3.5]={r_gen:.4f}",
          file=out)
    print(f"    wall: med={med_wall:.4g} max={max_wall:.4g}  med/(d^2 p^4)={r_wallmed:.4f}"
          f"   wall/gen med ratio={med_wall/med_gen:.2f}", file=out)
    print(f"  DEG locus (>5x med_gen): n={n_deg5} on-wall={n_deg5_wall} "
          f"off-wall={n_deg5 - n_deg5_wall} {offw_pats if offw_pats else ''}   "
          f"[>10x: n={n_deg10} on-wall={n_deg10_wall}]   3(d-1)={3*(d-1)}", file=out)
    print(f"  top-5 |C^NP|: " + "; ".join(f"tau={t} {pat} {v:.3g}" for v, t, pat in top),
          file=out)
    print(f"  S_NP={S_NP.real:.6g}{S_NP.imag:+.2g}i  KEY=|S_NP|/d^4p^3.5={KEY:.4f} "
          f"(/d^5: {abs(S_NP)/scale5:.5f})", file=out)
    print(f"    S_wall={S_wall.real:.6g}  KEY_wall={KEY_w:.4f}   "
          f"S_gen={S_gen.real:.6g}{S_gen.imag:+.2g}i  KEY_gen={KEY_g:.4f}", file=out)
    print(f"    gen tau-coherence |S_gen|/Sum|C|={coh:.4f}  "
          f"coh_exp=log(|S_gen|/rms)/log(n_gen)={coh_exp:.3f}  (0.5=sqrt-cancel, 1=coherent)",
          file=out)
    print(f"    off-sector leakage |S_off|/|S_NP| = {abs(S_off)/max(abs(S_NP),1e-30):.3f} "
          f"(line convention only)", file=out)
    out.flush()
    return dict(p=p, d=d, s=s, rho=rho_crit, med_gen=med_gen, med_wall=med_wall,
                max_gen=max_gen, r_A=r_A, r_gen=r_gen, KEY=KEY, KEY_w=KEY_w, KEY_g=KEY_g,
                Sw=S_wall.real, Sg=abs(S_gen), Sabs=Sabs, Ssign=S_NP.real < 0,
                n_deg5=n_deg5, n_deg5_wall=n_deg5_wall, coh_exp=coh_exp, ok=ok)


# ------------------------------------------------------- direct (brute-force) verification

def direct_check(p, d, out):
    """I5: brute-force pair enumeration vs the factorized C_tau, P_tau, S_NP."""
    print(f"--- DIRECT CHECK p={p} d={d} (brute force over d^6 ordered pairs) ---", file=out)
    tj = build_line_kernel(p, d)
    A = shift_autocorr(tj)
    C = triple_cube(A)
    gJ = {J: tj[J[0]] * tj[J[1]] * tj[J[2]] for J in itertools.product(range(d), repeat=3)}
    Cdir = np.zeros((d, d, d), dtype=np.complex128)
    Pdir = np.zeros((d, d, d), dtype=np.float64)
    for J in gJ:
        for Jp in gJ:
            tau = tuple((Jp[i] - J[i]) % d for i in range(3))
            v = np.vdot(gJ[Jp], gJ[J])            # Sum_t g_J conj(g_Jp)
            Cdir[tau] += v
            if any(all((J[i] - perm[i]) % d == 0 for i in range(3))
                   for perm in itertools.permutations(Jp)):
                Pdir[tau] += v.real
    errC = np.abs(C - Cdir).max() / np.abs(Cdir).max()
    # factorized P on Tau0
    Pfac = np.zeros((d, d), dtype=np.float64)
    W = np.abs(tj) ** 2
    D = d_cube(W)
    Pfac[0, 0] = D.sum()
    for t1 in range(d):
        for t2 in range(d):
            if (t1, t2) != (0, 0):
                ia, ib, ic = locus_arrays(t1, t2, d)
                Pfac[t1, t2] = D[ia, ib, ic].sum()
    j1, j2 = np.meshgrid(np.arange(d), np.arange(d), indexing="ij")
    Pdir_sub = Pdir[j1, j2, (-j1 - j2) % d]
    errP = np.abs(Pfac - Pdir_sub).max() / max(Pdir_sub.max(), 1e-30)
    # paired lives only on Tau0?
    off_paired = Pdir.sum() - Pdir_sub.sum()
    # clm_stripe-style S_NP
    AGG = float((np.abs(np.fft.fft(tj, axis=0)) ** 6).sum() / d)
    PAIRED = float((perm_mult(d) * D).sum())
    S_clm = AGG - PAIRED
    Csub = C[j1, j2, (-j1 - j2) % d]
    S_fac = (Csub - Pfac).sum().real
    print(f"  max rel err C_tau (factorized vs direct) = {errC:.2e}", file=out)
    print(f"  max rel err P_tau (locus vs direct)      = {errP:.2e}", file=out)
    print(f"  paired mass off Tau0 (must be 0)          = {off_paired:.2e}", file=out)
    print(f"  S_NP factorized={S_fac:.8g} vs AGG-PAIRED={S_clm:.8g} "
          f"rel={abs(S_fac-S_clm)/abs(S_clm):.2e}", file=out)
    ok = errC < 1e-9 and errP < 1e-9 and abs(S_fac - S_clm) / abs(S_clm) < 1e-9
    print(f"  I5 {'PASS' if ok else 'FAIL'}", file=out)
    out.flush()
    return ok


# ------------------------------------------------------------- full-grid F_3 cross-check

def grid_check(p, d, out):
    """Full xi-grid convention (verify_monodromy_w2_twist): T_j(xi), xi in F_p^2.
    Confirms (i) exact Q4 selection (off-sector C_tau = 0), (ii) the same tau-profile
    (wall enhancement) in the exact-F_3 convention."""
    t0 = time.time()
    s = (p - 1) // d
    g = primitive_root(p)
    tt = np.arange(p - 1)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    xg = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(a, xg) / p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, xg) / p)
    T = np.empty((d, p * p), dtype=np.complex128)
    for j in range(d):
        w = np.exp(2j * np.pi * j * tt / d)
        T[j] = (E1.T @ (w[:, None] * E2)).ravel()
    A = shift_autocorr(T)
    C = triple_cube(A)
    W = np.abs(T) ** 2
    D = d_cube(W)
    j1, j2 = np.meshgrid(np.arange(d), np.arange(d), indexing="ij")
    j3 = (-j1 - j2) % d
    Csub = C[j1, j2, j3]
    off = C.sum() - Csub.sum()
    P = np.zeros((d, d), dtype=np.float64)
    P[0, 0] = D.sum()
    for t1 in range(d):
        for t2 in range(d):
            if (t1, t2) != (0, 0):
                ia, ib, ic = locus_arrays(t1, t2, d)
                P[t1, t2] = D[ia, ib, ic].sum()
    Cnp = Csub - P
    wall = (j1 == 0) | (j2 == 0) | (j3 == 0)
    nz = np.ones((d, d), dtype=bool)
    nz[0, 0] = False
    absC = np.abs(Cnp)
    med_gen = float(np.median(absC[nz & ~wall]))
    med_wall = float(np.median(absC[nz & wall]))
    S_NP = complex(Cnp[nz].sum())
    n_deg5 = int((nz & (absC > 5 * med_gen)).sum())
    n_deg5_wall = int((nz & wall & (absC > 5 * med_gen)).sum())
    sc4, sc5 = d ** 4 * p ** 4.5, d ** 5 * p ** 4.5
    print(f"--- GRID (full F_3, unnormalized Sum_xi) p={p} d={d} s={s} "
          f"[{time.time()-t0:.1f}s] ---", file=out)
    print(f"  Q4 off-sector: |Sum C_offsector|/|Sum C_Tau0| = "
          f"{abs(off)/abs(Csub.sum()):.2e}  (exact-zero expected)", file=out)
    print(f"  med|C^NP| gen={med_gen:.4g} wall={med_wall:.4g} ratio={med_wall/med_gen:.2f}",
          file=out)
    print(f"  DEG(>5x med_gen): n={n_deg5} on-wall={n_deg5_wall}   3(d-1)={3*(d-1)}",
          file=out)
    print(f"  S_NP={S_NP.real:.6g}{S_NP.imag:+.2g}i  |S_NP|/(d^4 p^4.5)={abs(S_NP)/sc4:.4f}"
          f"  /(d^5 p^4.5)={abs(S_NP)/sc5:.5f}", file=out)
    out.flush()


# ------------------------------------------------------------------------------- domains

CRITICAL = [(41, 5), (41, 8), (73, 9), (97, 8), (97, 12), (113, 8), (113, 14),
            (157, 13), (193, 12), (193, 16), (241, 10), (257, 16), (337, 14),
            (433, 18), (577, 24), (1153, 32), (1153, 36), (2161, 45),
            (3169, 48), (3169, 66), (4177, 58), (4177, 72)]
FIXED_D24 = [(241, 24), (337, 24), (433, 24), (577, 24), (1009, 24), (2161, 24),
             (3169, 24), (4177, 24)]
FIXED_P2161 = [(2161, 8), (2161, 12), (2161, 16), (2161, 24), (2161, 30), (2161, 36),
               (2161, 40), (2161, 45), (2161, 48)]
FIXED_P577 = [(577, 8), (577, 12), (577, 16), (577, 24), (577, 32), (577, 36), (577, 48)]
GRID_DOMAINS = [(97, 8), (113, 8), (193, 12), (257, 16)]


def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den


def scaling_tables(rows, out):
    def slope(sel, xkey, ykey):
        pts = [(math.log(r[xkey]), math.log(abs(r[ykey])))
               for r in sel if abs(r[ykey]) > 0]
        return fit(*zip(*pts)) if len(pts) >= 3 else float("nan")

    print("\n================ SCALING FITS ================", file=out)
    for tag, sel, xkey in [
        ("fixed p=2161, vs d", [r for r in rows if r["p"] == 2161], "d"),
        ("fixed p=577,  vs d", [r for r in rows if r["p"] == 577], "d"),
        ("fixed d=24,   vs p", [r for r in rows if r["d"] == 24], "p"),
    ]:
        sel = sorted(sel, key=lambda r: r[xkey])
        if len(sel) < 3:
            continue
        print(f"-- {tag} (n={len(sel)}) --", file=out)
        for yk, lbl in [("med_gen", "med|C^NP|_gen"), ("med_wall", "med|C^NP|_wall"),
                        ("Sg", "|S_gen|"), ("Sw", "S_wall")]:
            print(f"   slope log {lbl:15s} = {slope(sel, xkey, yk):7.3f}", file=out)
    # --- critical-line fit: KEY vs p on the band 0.72 <= rho <= 1.35 (d ~ sqrt(p))
    crit = sorted((r for r in rows if 0.72 <= r["rho"] <= 1.35), key=lambda r: r["p"])
    if len(crit) >= 4:
        print(f"-- critical line d~sqrt(p) (0.72<=rho<=1.35, n={len(crit)}, "
              f"p={crit[0]['p']}..{crit[-1]['p']}) --", file=out)
        for yk, lbl in [("KEY", "KEY  =|S_NP|/d^4p^3.5"), ("KEY_w", "KEY_wall"),
                        ("KEY_g", "KEY_gen")]:
            pts = [(math.log(r["p"]), math.log(r[yk])) for r in crit if r[yk] > 0]
            print(f"   slope log {lbl:22s} vs log p = {fit(*zip(*pts)):7.3f}", file=out)
    # --- global 2-var regression log y = a*log d + b*log p + c over ALL rows
    print("-- global fit  log y = a log d + b log p + c  (all rows) --", file=out)
    for yk, lbl in [("Sabs", "|S_NP|"), ("Sg", "|S_gen|"), ("Sw", "|S_wall|"),
                    ("med_gen", "med|C^NP|_gen"), ("med_wall", "med|C^NP|_wall")]:
        pts = [(math.log(r["d"]), math.log(r["p"]), math.log(abs(r[yk])))
               for r in rows if abs(r[yk]) > 0]
        X = np.array([[x, y, 1.0] for x, y, _ in pts])
        Y = np.array([z for _, _, z in pts])
        coef, res, _, _ = np.linalg.lstsq(X, Y, rcond=None)
        pred = X @ coef
        r2 = 1 - ((Y - pred) ** 2).sum() / ((Y - Y.mean()) ** 2).sum()
        print(f"   {lbl:15s}: a(d)={coef[0]:6.3f}  b(p)={coef[1]:6.3f}  "
              f"R^2={r2:.3f}", file=out)
    nneg = sum(1 for r in rows if r["Ssign"])
    print(f"-- sign census: S_NP.real < 0 in {nneg}/{len(rows)} domains --", file=out)
    print("\n-- per-domain summary (all rows) --", file=out)
    print(f"{'p':>5}{'d':>4}{'rho':>6} {'r_A':>6} {'medgen/B1':>10} {'wall/gen':>9} "
          f"{'nDEG':>5}{'onwall':>7} {'KEY':>7}{'KEY_w':>7}{'KEY_g':>7}{'cohexp':>7}",
          file=out)
    for r in sorted(rows, key=lambda r: (r["p"], r["d"])):
        wg = r["med_wall"] / r["med_gen"] if r["med_gen"] else float("nan")
        print(f"{r['p']:>5}{r['d']:>4}{r['rho']:>6.2f} {r['r_A']:>6.3f} "
              f"{r['r_gen']:>10.4f} {wg:>9.1f} {r['n_deg5']:>5}{r['n_deg5_wall']:>7} "
              f"{r['KEY']:>7.3f}{r['KEY_w']:>7.3f}{r['KEY_g']:>7.3f}{r['coh_exp']:>7.2f}",
              file=out)
    out.flush()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="small domains only (p<=577)")
    ap.add_argument("--no-direct", action="store_true")
    ap.add_argument("--no-grid", action="store_true")
    ap.add_argument("--grid-577", action="store_true", help="add (577,24) full-grid check")
    args = ap.parse_args()
    out = sys.stdout

    print("kappa=3 shift-variable autocorrelation measurement "
          "(dense t-line = corpus S_NP threshold convention)", file=out)
    if not args.no_direct:
        for (p, d) in [(41, 5), (97, 8)]:
            direct_check(p, d, out)

    domains = {}
    for (p, d) in CRITICAL + FIXED_D24 + FIXED_P2161 + FIXED_P577:
        if args.quick and p > 577:
            continue
        domains[(p, d)] = None
    rows = []
    for (p, d) in sorted(domains):
        assert (p - 1) % d == 0
        rows.append(analyze_domain(p, d, out))
    scaling_tables(rows, out)

    if not args.no_grid:
        gd = GRID_DOMAINS + ([(577, 24)] if args.grid_577 else [])
        for (p, d) in gd:
            grid_check(p, d, out)
