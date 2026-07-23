#!/usr/bin/env python3
"""MAIN-TERM identification for the k=3 non-paired bilinear form S_NP.

Builds on kappa3_autocorrelation_sheaf.md + kappa3_autocorr_numerics.md (dense-line S_NP,
measured |S_NP| = c d^{3.97} p^{3.00}, sign stably NEGATIVE, F4: bias-dominated, per-tau mean
~ d^2 p^3) and newmath_gross_koblitz_snp.md (S_NP in Z, = ±p·U, U a p-adic unit).

TASK: derive an exact main-term candidate M(d,p) for the SYSTEMATIC NEGATIVE BIAS that carries
S_NP, decide whether it is a computable arithmetic quantity, and adjudicate the k=3 joint half of
Layer-2.  Conventions = kappa3_autocorr_measure.py (dense t-line, ordered J in (Z/d)^3).

DERIVED EXACT IDENTITIES (machine-verified below):
  * T_j(t) = sum_m e(jm/d) U_m(t),   U_m(t) = sum_{a: ind(a)=m mod d} psi(a + t a^2)   (coset sum).
  * AGG  = d^5 sum_m sum_{t!=0} |U_m(t)|^6           (the mu_s-coset Vinogradov SIXTH MOMENT).
  * AGG  = d^5 [ p sum_m P_m - sum_m |eta_m|^6 ],   eta_m = U_m(0) = Gauss period,
           P_m = sum_{a,b in C_m^3: sum a^2 = sum b^2} psi(sum a - sum b)   (1-constraint count).
  * PAIRED = sum_t ( 6 P1^3 - 9 P1 P2 + 4 P3 ),  Pk(t) = sum_j |T_j(t)|^{2k}   (Newton-Girard;
           the coefficients 6,-9,4 are the ORDERED-permutation-multiplicity numbers of (Z/d)^3).
  * S_NP = AGG - PAIRED.

THE "-s OVERCOUNT ANALOG" (task's candidate mechanism):
  k=2 grid template (verify_monodromy_w2_twist.py Q3): in the FULL-GRID convention every non-paired
  sum-resonant F_4 = -(p-1) EXACTLY (0-dimensional, no cohomology), so
        S_NP^{grid,k=2} = -(p-1) * #{non-paired sum-resonant pairs} = -(p-1) d (d-1)^2   [EXACT].
  The permutation-diagonal count of P_m is the k=3 analog:  perm3(s) = 6 s^3 - 9 s^2 + 4 s
  (cf. perm2(s) = 2 s^2 - s = the R_2 "-s" overcount).  Candidate main-term COMPONENT:
        M_str = d^5 [ p * sum_m Struct_m - sum_m |eta_m|^6 ] - PAIRED,
  Struct_m = sum_{a,b in C_m^3 : multiset{a_i^2}=multiset{b_j^2}} psi(sum a - sum b)  (square-diag;
  a computable Gauss-period combination, leading form 6 (s + eta'_m)^3, eta'_m = sum_{C_m} psi(-2a)).

REGISTERED QUESTION (before first run): is S_NP - M_str  (a) << d^4 p^3 [main term captured],
  (b) still ~ d^4 p^3 [re-encodes], or (c) intermediate?  Report residual scaling law + R^2.
"""
import argparse, itertools, math
from collections import defaultdict
import numpy as np


# ---------------------------------------------------------------- exact engine (dense t-line)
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
    g = primitive_root(p)
    tt = np.arange(p - 1)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    a2 = (a * a) % p
    base = np.exp(2j * np.pi * a / p)
    rho = np.exp(2j * np.pi * np.outer(np.arange(d), tt) / d)
    weighted = rho * base[None, :]
    tj = np.empty((d, p - 1), dtype=np.complex128)
    tline = np.arange(1, p)
    for lo in range(0, p - 1, chunk):
        tc = tline[lo:lo + chunk]
        quad = np.exp(2j * np.pi * np.outer(tc, a2) / p)
        tj[:, lo:lo + chunk] = weighted @ quad.T
    return tj, g, a, a2


def shift_autocorr(tj):
    d = tj.shape[0]
    A = np.empty_like(tj)
    for u in range(d):
        A[u] = (tj * np.conj(np.roll(tj, -u, axis=0))).sum(axis=0)
    return A


def triple_cube(A):
    d = A.shape[0]
    C = np.empty((d, d, d), dtype=np.complex128)
    At = A.T.copy()
    for t1 in range(d):
        C[t1] = (A * A[t1][None, :]) @ At
    return C


def d_cube(W):
    d = W.shape[0]
    D = np.empty((d, d, d), dtype=np.float64)
    Wt = W.T.copy()
    for j in range(d):
        D[j] = (W * W[j][None, :]) @ Wt
    return D


def perm_mult(d):
    j = np.arange(d)
    e12 = (j[:, None, None] == j[None, :, None])
    e13 = (j[:, None, None] == j[None, None, :])
    e23 = (j[None, :, None] == j[None, None, :])
    n = np.full((d, d, d), 6, dtype=np.int64)
    n[e12 | e13 | e23] = 3
    n[e12 & e13] = 1
    return n


def locus_arrays(t1, t2, d):
    t3 = (-t1 - t2) % d
    loc = set()
    r = range(d)
    if t3 == 0 and t1 != 0:
        loc.update(((x, (x + t1) % d, y) for x in r for y in r))
    if t2 == 0 and t1 != 0:
        loc.update(((x, y, (x + t1) % d) for x in r for y in r))
    if t1 == 0 and t2 != 0:
        loc.update(((y, x, (x + t2) % d) for x in r for y in r))
    loc.update(((x, (x + t1) % d, (x + t1 + t2) % d) for x in r))
    loc.update(((x, (x - t2) % d, (x + t1) % d) for x in r))
    if not loc:
        return None
    idx = np.array(sorted(loc), dtype=np.int64)
    return idx[:, 0], idx[:, 1], idx[:, 2]


def snp_exact(p, d):
    tj, g, a, a2 = build_line_kernel(p, d)
    A = shift_autocorr(tj)
    W = np.abs(tj) ** 2
    C = triple_cube(A)
    D = d_cube(W)
    nJ = perm_mult(d)
    PAIRED = float((nJ * D).sum())
    Vm = np.fft.fft(tj, axis=0)
    AGG = float((np.abs(Vm) ** 6).sum() / d)
    j1, j2 = np.meshgrid(np.arange(d), np.arange(d), indexing="ij")
    j3 = (-j1 - j2) % d
    Csub = C[j1, j2, j3]
    P = np.zeros((d, d))
    P[0, 0] = D.sum()
    for t1 in range(d):
        for t2 in range(d):
            if t1 == 0 and t2 == 0:
                continue
            ia, ib, ic = locus_arrays(t1, t2, d)
            P[t1, t2] = D[ia, ib, ic].sum()
    Cnp = Csub - P
    nz = np.ones((d, d), dtype=bool); nz[0, 0] = False
    S_NP = float(Cnp[nz].sum().real)
    return S_NP, AGG, PAIRED, tj, g, a, a2


def coset_sums(p, d, g, a, a2):
    n = p - 1
    idx = np.arange(n) % d
    tvals = np.arange(p)
    lin = np.exp(2j * np.pi * a / p)
    quad = np.exp(2j * np.pi * np.outer(tvals, a2) / p)
    contrib = lin[None, :] * quad
    U = np.zeros((d, p), dtype=np.complex128)
    for m in range(d):
        U[m] = contrib[:, idx == m].sum(axis=1)
    return U


# ------------------------------------------------------- square-multiset diagonal Struct_m (k=3)
def struct3(p, d, g):
    n = p - 1
    a_of = np.array([pow(g, i, p) for i in range(n)], dtype=np.int64)
    coset = np.arange(n) % d
    sq = (a_of * a_of) % p
    psi = np.exp(2j * np.pi * a_of / p)
    Struct = np.zeros(d, dtype=complex)
    for m in range(d):
        w = np.where(coset == m)[0]
        sqs = sq[w]; ps = psi[w]; sm = len(w)
        acc = defaultdict(complex)
        for i1 in range(sm):
            p1 = ps[i1]; q1 = int(sqs[i1])
            for i2 in range(sm):
                p2 = p1 * ps[i2]; q2 = int(sqs[i2])
                for i3 in range(sm):
                    acc[tuple(sorted((q1, q2, int(sqs[i3]))))] += p2 * ps[i3]
        Struct[m] = sum((v * np.conj(v)).real for v in acc.values())
    return Struct.real


# ------------------------------------------------------------------ grid convention (2-constraint)
def grid_snp_k(p, d, k):
    """S_NP in the FULL-GRID convention (xi in F_p^2), order k. Returns S_NP, and for k=2 the
       exact closed form -(p-1) d (d-1)^2 * p^2 (unnormalized) for cross-check."""
    n = p - 1
    g = primitive_root(p)
    a = np.array([pow(g, i, p) for i in range(n)], dtype=np.int64)
    xg = np.arange(p)
    E1 = np.exp(2j * np.pi * np.outer(a, xg) / p)
    E2 = np.exp(2j * np.pi * np.outer((a * a) % p, xg) / p)
    T = np.empty((d, p * p), dtype=np.complex128)
    for j in range(d):
        w = np.exp(2j * np.pi * j * np.arange(n) / d)
        T[j] = (E1.T @ (w[:, None] * E2)).ravel()
    # aggregate = sum over sum-resonant pairs = sum_sigma ||W_sigma||^2 ; paired via perm mult
    from itertools import product
    G = {}
    for J in product(range(d), repeat=k):
        gg = np.ones(p * p, dtype=complex)
        for j in J:
            gg = gg * T[j]
        G[J] = gg
    # AGG_grid = sum_{sum-res} <G_J,G_K>
    sectors = defaultdict(lambda: np.zeros(p * p, dtype=complex))
    for J, gg in G.items():
        sectors[sum(J) % d] += gg
    AGG = float(sum((np.abs(v) ** 2).sum() for v in sectors.values()).real)
    # PAIRED = sum_J n(J) ||G_J||^2
    def nperm(J):
        from math import factorial
        cnt = defaultdict(int)
        for x in J:
            cnt[x] += 1
        den = 1
        for c in cnt.values():
            den *= factorial(c)
        return factorial(k) // den
    PAIRED = float(sum(nperm(J) * (np.abs(G[J]) ** 2).sum() for J in G).real)
    S = AGG - PAIRED
    return S


# ------------------------------------------------------------------------------------ analysis
def fitlaw(rows, key, sub=None):
    pts = []
    for r in rows:
        y = r[key] if sub is None else (r['S_NP'] - r[sub])
        if abs(y) > 0:
            pts.append((math.log(r['d']), math.log(r['p']), math.log(abs(y))))
    if len(pts) < 4:
        return None
    X = np.array([[x, y, 1.0] for x, y, _ in pts]); Y = np.array([z for _, _, z in pts])
    coef, _, _, _ = np.linalg.lstsq(X, Y, rcond=None); pred = X @ coef
    r2 = 1 - ((Y - pred) ** 2).sum() / ((Y - Y.mean()) ** 2).sum()
    return coef[0], coef[1], r2


CRIT = [(41, 5), (73, 9), (89, 11), (97, 8), (97, 12), (113, 14), (137, 17), (151, 15),
        (157, 13), (193, 12), (193, 16), (233, 29), (241, 20), (257, 16), (281, 20),
        (313, 26), (337, 21), (401, 20), (433, 24), (577, 24), (601, 30), (641, 32),
        (761, 38), (881, 40)]
FIXED_D = [(241, 24), (337, 24), (433, 24), (577, 24), (673, 24), (769, 24), (937, 24)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap-struct", type=int, default=40, help="max s for Struct brute (k=3)")
    args = ap.parse_args()

    print("=" * 92)
    print("PART 1  -- exact-identity certificate (dense t-line)")
    print("=" * 92)
    for (p, d) in [(41, 5), (97, 8), (113, 14)]:
        S_NP, AGG, PAIRED, tj, g, a, a2 = snp_exact(p, d)
        U = coset_sums(p, d, g, a, a2)
        s = (p - 1) // d
        AGG_U = float((d ** 5 * (np.abs(U[:, 1:]) ** 6).sum()).real)
        # AGG = d^5[p sum P_m - sum|eta|^6];  P_m via 6th moment: p P_m = sum_{t!=0}|U|^6 + |eta|^6
        eta = U[:, 0]
        E6 = float((np.abs(eta) ** 6).sum().real)
        P1 = (np.abs(tj) ** 2).sum(axis=0); P2 = (np.abs(tj) ** 4).sum(axis=0)
        P3 = (np.abs(tj) ** 6).sum(axis=0)
        PAIRED_NG = float((6 * P1 ** 3 - 9 * P1 * P2 + 4 * P3).sum())
        print(f" p={p:>4} d={d:>3} s={s:>3}: AGG==d^5 sum|U|^6 rel={abs(AGG-AGG_U)/AGG:.1e} | "
              f"PAIRED==sum(6P1^3-9P1P2+4P3) rel={abs(PAIRED-PAIRED_NG)/PAIRED:.1e} | "
              f"perm3(s)=6s^3-9s^2+4s={6*s**3-9*s**2+4*s}")
    print()
    print("PART 2  -- the '-s overcount' TEMPLATE:  grid convention, EXACT closed forms")
    print("  k=2:  S_NP^grid = -(p-1) d (d-1)^2 * p^2   (every non-paired F_4 = -(p-1), no cohomology)")
    for (p, d) in [(41, 5), (73, 9), (97, 8)]:
        S2g = grid_snp_k(p, d, 2)
        cf = -(p - 1) * d * (d - 1) ** 2 * p ** 2
        print(f"    p={p:>3} d={d}: S_NP^grid,k2 = {S2g:.6e}  vs  -(p-1)d(d-1)^2 p^2 = {cf:.6e}  "
              f"rel={abs(S2g-cf)/abs(cf):.1e}")
    print("  k=3:  S_NP^grid = p^2 * (twisted Vinogradov count);  measure |S|/(d^4 p^4.5):")
    for (p, d) in [(41, 5), (73, 9), (97, 8), (97, 12)]:
        S3g = grid_snp_k(p, d, 3)
        print(f"    p={p:>3} d={d}: S_NP^grid,k3 = {S3g:.4e}   |S|/(d^4 p^4.5) = "
              f"{abs(S3g)/(d**4*p**4.5):.4f}  sign={'NEG' if S3g<0 else 'POS'}")
    print()
    print("=" * 92)
    print("PART 3  -- dense-line S_NP: main-term candidate M_str and residual  (the campaign object)")
    print("=" * 92)
    rows = []
    print(f"{'p':>4}{'d':>3}{'s':>4}{'sp':>3}{'rho':>6}  {'S_NP':>12} {'M_str':>12} "
          f"{'resid':>12}  {'S/d4p3':>8}{'M/d4p3':>8}{'r/d4p3':>8}{'capt%':>7}")
    for (p, d) in CRIT + FIXED_D:
        if (p - 1) % d:
            continue
        s = (p - 1) // d
        if s > args.cap_struct:
            continue
        S_NP, AGG, PAIRED, tj, g, a, a2 = snp_exact(p, d)
        U = coset_sums(p, d, g, a, a2)
        E6 = float((np.abs(U[:, 0]) ** 6).sum().real)
        Str = struct3(p, d, g)
        M_str = float((d ** 5 * (p * Str.sum() - E6)).real) - PAIRED
        resid = S_NP - M_str
        d4p3 = d ** 4 * p ** 3
        rho = s / math.sqrt(p)
        capt = 100 * (1 - abs(resid) / abs(S_NP))
        rows.append(dict(p=p, d=d, s=s, rho=rho, S_NP=S_NP, M_str=M_str, resid=resid))
        print(f"{p:>4}{d:>3}{s:>4}{s%2:>3}{rho:>6.2f}  {S_NP:>12.3e} {M_str:>12.3e} "
              f"{resid:>12.3e}  {S_NP/d4p3:>8.3f}{M_str/d4p3:>8.3f}{resid/d4p3:>8.3f}{capt:>7.1f}")

    print("\n-- scaling fits  log|X| = a log d + b log p + c  (crit p-exponent = a/2 + b) --")
    for lab, key, sub in [("S_NP", "S_NP", None), ("M_str", "M_str", None),
                          ("residual S_NP-M_str", None, "M_str")]:
        f = fitlaw(rows, key if key else "S_NP", sub)
        if f:
            a, b, r2 = f
            print(f"   {lab:22s}: d^{a:5.2f} p^{b:5.2f}  R^2={r2:.3f}  crit-p-exp={a/2+b:5.2f}")

    # KEY (|.|/d^4 p^3) trend on the critical band (rho in [0.7,1.4]) vs p
    band = sorted([r for r in rows if 0.7 <= r['rho'] <= 1.5], key=lambda r: r['p'])
    print("\n-- KEY = |X|/(d^4 p^3) on critical band (does residual shrink? = main-term capture) --")
    print(f"   {'p':>5}{'d':>4}{'rho':>6}  {'KEY(S_NP)':>10}{'KEY(resid)':>11}  {'|resid/S|':>10}")
    for r in band:
        d4p3 = r['d'] ** 4 * r['p'] ** 3
        print(f"   {r['p']:>5}{r['d']:>4}{r['rho']:>6.2f}  {abs(r['S_NP'])/d4p3:>10.4f}"
              f"{abs(r['resid'])/d4p3:>11.4f}  {abs(r['resid']/r['S_NP']):>10.3f}")

    # arithmetic law c(s): converged c per s (largest-p in each fixed-s family from CRIT)
    print("\n-- arithmetic coefficient c = S_NP/(d^4 p^3): dependence on s (mod 3 structure) --")
    by_s = defaultdict(list)
    for r in rows:
        by_s[r['s']].append(r['S_NP'] / (r['d'] ** 4 * r['p'] ** 3))
    for s in sorted(by_s):
        vals = by_s[s]
        print(f"   s={s:>3} (3|s: {'Y' if s % 3 == 0 else 'n'}):  c = {np.mean(vals):+.3f} "
              f"+- {np.std(vals):.3f}  (n={len(vals)})")


if __name__ == "__main__":
    main()
