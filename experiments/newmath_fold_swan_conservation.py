#!/usr/bin/env python3
"""NEWMATH ATTEMPT B: fold-equivariant trace tests — Swan/H^1 conservation under [2].

Objects. T_j(t) = Sum_{a in F_p^x} rho^j(a) psi(a + t a^2), rho of order d | p-1
(the Gauss-pair / A0 family, conventions of experiments/a0_monodromy_family.py and
experiments/frobenius_weight_test.py).  The fold is [2]: x -> x^2 on G_m (tame for
p odd).  Folded trace U_j(t) = Sum_{s^2 = t} T_j(s) = trace of [2]_* F_j.

The claims under test (registered BEFORE first run):

  S0 (calibration, banked identities):
      A0(1): Sum_{t in F_p} |T_j(t)|^2 = p(p-1) - rho^j(-1) p     (to 1e-6 rel)
      trace identity (V_minus1_distinctness): conj(T_j(-t)) = rho^{-j}(-1) T_{-j}(t)
      r=2 analog of A0(1) over F_{p^2} with rho~ = rho o Norm:
      Sum_{t in F_{p^2}} |T2_j(t)|^2 = q(q-1) - q,  q = p^2   (N(-1)=1).

  S1 (fold L^2 bookkeeping — EXACT algebra, failure = code bug):
      Sum_t |U_j(t)|^2 = Sum_s |T_j(s)|^2 + X_j - |T_j(0)|^2,
      X_j := Sum_{s in F_p} T_j(s) conj(T_j(-s)).
      (The fold conserves the L^2 mass exactly, splitting it into the unfolded
      diagonal + the [-1]-cross pairing: the trace-level face of
      H^i_c(G_m, [2]_* F) = H^i_c(G_m, F).)

  S2 (cross-term scale = the [-1]-cross pairing has NO invariant/main term and
      few eigenvalues; derived: no p^2 term since det obstruction W^2 != 1
      [A0(4)]; h^1(F_j tensor F_{-j}) = Sw_0 + Sw_oo = 3 + 1 = 4):
      0.02 <= |X_j| / p^{3/2} <= 4.5 across the whole (p, d, j) grid, and the
      log|X_j| vs log p slope is <= 1.65 (i.e. no p^2 component: a slope -> 2
      would refute [-1]-distinctness at the trace level).
  S2' (CORRECTION, derived after the first run exposed exact zeros and the
      exact value 2p at p ≡ 1 mod 16, d=4 — the first run FALSIFIED the
      registered lower bound 0.02, honestly recorded): X_j is EXACT, by
      orthogonality in t (the t-sum enforces the torus a^2 + b^2 = 0):
        X_j = -p (rho^{-j}(i) + rho^{-j}(-i))   if p ≡ 1 (mod 4),  i^2 = -1,
        X_j = 0                                  if p ≡ 3 (mod 4).
      So the k=1 fold cross-term is WEIGHT <= 2 exactly (elementary, below
      Deligne scale) — same mechanism as the A0(1)/(2) exact identities; the
      "no p^2 term" structural half of S2 stands, and is now exact.  Machine
      check: |X_j + p(rho^{-j}(i)+rho^{-j}(-i))| <= 1e-6 across the grid.

  S3 (fold-piece non-conspiracy at k=2, r=1 — the 16 sign patterns):
      P_sigma := Sum_{s in F_p^x} T(s1 s) T(s2 s) conj(T(s3 s)) conj(T(s4 s)),
      sigma in {+-1}^4, s_i = sigma_i.  Sheaf: the pairing of the two fold pieces
      {F, [-1]^*F} in 4-fold tensors.  Predicted MAIN patterns = multiset match
      {s1,s2} == {s3,s4}: 6 of 16, exponent_1 = log|P|/log p in [2.85, 3.35] at
      p >= 97.  Predicted ERROR patterns (10 of 16): exponent_1 <= 2.75 at
      p >= 97.  (Derived: no common constituent, W-wild det obstruction; a main
      term in a mismatched pattern = a CONSPIRACY of the fold pieces = fold loss.)

  S4 (r=2 Frobenius amplification of the error patterns — cancellation-proof,
      house method of frobenius_weight_test.py):
      exponent_2 = log|P^{(2)}_sigma| / (2 log p) <= 2.75 for all 10 error
      patterns (p in the r=2 set).  A hidden weight-6 (p^3) conspiracy component
      would be amplified to exponent_2 -> 3.

RESULTS (recorded after runs — see notes/newmath_fold_equivariant.md §5):
  S0 PASS (A0(1) rel err <= 6e-15; trace identity <= 2e-13; r=2 calibration
     Sum|T2|^2 = q(q-1)-q exact to <= 4e-16 at p = 29, 41, 53).
  S1 PASS to machine precision (max rel err ~ 4e-16 — exact algebra).
  S2 as registered: FALSIFIED in the lower bound (exact zeros at p ≡ 5 mod 8,
     d=4, j odd), PASSED in the structural upper half (no p^2 term).
  S2' (the correction) PASS: X_j = -p(rho^{-j}(i)+rho^{-j}(-i)) verified to
     <= 2e-9 absolute across the entire grid, including the exact-zero cells
     and the |X| = 2p cells (p ≡ 1 mod 16, d=4).  Weight <= 2, exact.
  S3 PASS at p >= 97: main patterns exponent_1 in [2.98, 3.14]; error
     patterns max exponent_1 = 2.66 (sep >= +0.33; the sub-threshold p=61
     domains show err up to 2.77, sep +0.20 — recorded, not scored).
  S4 PASS: max error-pattern exponent_2 = 2.58 < 2.75 (p = 29, 41, 53) — no
     weight-6 conspiracy; the two fold pieces {F, [-1]^*F} stay jointly
     non-conspiring in all 10 mismatched 4-fold patterns, eigenvalue-level.
"""

import math

import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def ind_table(p):
    g = primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        ind[x] = k
        x = x * g % p
    return ind


def t_table(p, d, j):
    """T_j(t) for all t in F_p, via the a^2-bucket + DFT (O(p log p))."""
    ind = ind_table(p)
    a = np.arange(1, p, dtype=np.int64)
    rho = np.exp(2j * np.pi * j * ind[a] / d)
    psi = np.exp(2j * np.pi * a / p)
    c = np.zeros(p, dtype=np.complex128)
    np.add.at(c, (a * a) % p, rho * psi)
    # T(t) = Sum_m c[m] e^{+2 pi i t m / p}
    return p * np.fft.ifft(c)


def t2_table(p, d, j):
    """T_j^{(2)}(t) for all t in F_{p^2} = F_p[w]/(w^2-c), rho~ = rho o Norm.

    Returns a (p, p) array indexed by t = t0 + t1 w."""
    ind = ind_table(p)
    cnr = next(cc for cc in range(2, p) if pow(cc, (p - 1) // 2, p) == p - 1)
    A0, A1 = np.meshgrid(np.arange(p, dtype=np.int64),
                         np.arange(p, dtype=np.int64), indexing="ij")
    mask = ~((A0 == 0) & (A1 == 0))
    A0f, A1f = A0[mask], A1[mask]
    Nrm = (A0f * A0f - cnr * A1f * A1f) % p          # in F_p^x
    Tr = (2 * A0f) % p
    sq0 = (A0f * A0f + cnr * A1f * A1f) % p          # a^2 = sq0 + sq1 w
    sq1 = (2 * A0f * A1f) % p
    val = np.exp(2j * np.pi * j * ind[Nrm] / d) * np.exp(2j * np.pi * Tr / p)
    c = np.zeros((p, p), dtype=np.complex128)
    np.add.at(c.ravel(), sq0 * p + sq1, val)
    # T2(t0,t1) = Sum_m c[m0,m1] psi(Tr(t m)) = Sum c[m0,m1]
    #             e^{2 pi i (t0 * 2 m0 + t1 * 2 c m1)/p}  -> remap + ifft2
    r0 = (2 * np.arange(p)) % p
    r1 = (2 * cnr * np.arange(p)) % p
    cp = np.zeros((p, p), dtype=np.complex128)
    cp[np.ix_(r0, r1)] = c
    return p * p * np.fft.ifft2(cp)


def neg_index(p):
    return (-np.arange(p)) % p


PATTERNS = [(s1, s2, s3, s4) for s1 in (1, -1) for s2 in (1, -1)
            for s3 in (1, -1) for s4 in (1, -1)]


def pattern_class(sig):
    return "MAIN" if sorted(sig[:2]) == sorted(sig[2:]) else "err "


def pattern_sums_r1(T, p):
    """P_sigma over s in F_p^x for all 16 sigma."""
    Tn = T[neg_index(p)]
    out = {}
    for sig in PATTERNS:
        f1 = T if sig[0] == 1 else Tn
        f2 = T if sig[1] == 1 else Tn
        f3 = T if sig[2] == 1 else Tn
        f4 = T if sig[3] == 1 else Tn
        prod = f1 * f2 * f3.conj() * f4.conj()
        out[sig] = prod[1:].sum()          # exclude s = 0
    return out


def pattern_sums_r2(T2, p):
    v = T2.ravel()
    ni = neg_index(p)
    vn = T2[np.ix_(ni, ni)].ravel()
    out = {}
    for sig in PATTERNS:
        f1 = v if sig[0] == 1 else vn
        f2 = v if sig[1] == 1 else vn
        f3 = v if sig[2] == 1 else vn
        f4 = v if sig[3] == 1 else vn
        prod = f1 * f2 * f3.conj() * f4.conj()
        out[sig] = prod.sum() - prod[0]    # exclude s = 0 (index (0,0))
    return out


def run_r1(p, d, jlist):
    print(f"\n=== r=1: p={p}, d={d}  (p^1.5={p**1.5:.4g}) ===")
    ind = ind_table(p)
    xrows = []
    for j in jlist:
        T = t_table(p, d, j)
        Tm = t_table(p, d, (-j) % d)
        rho_m1 = np.exp(2j * np.pi * j * ind[p - 1] / d)   # rho^j(-1)
        # --- S0: A0(1)
        s2 = np.vdot(T, T).real
        pred = p * (p - 1) - rho_m1.real * p
        e_a01 = abs(s2 - pred) / abs(pred)
        # --- S0: trace identity conj(T_j(-t)) = rho^{-j}(-1) T_{-j}(t)
        lhs = T[neg_index(p)].conj()
        rhs = np.conj(rho_m1) * Tm
        e_tr = np.max(np.abs(lhs - rhs)) / math.sqrt(p)
        # --- S1: fold L^2 bookkeeping
        U = np.zeros(p, dtype=np.complex128)
        for s in range(p):
            U[(s * s) % p] += T[s]
        X = (T * T[neg_index(p)].conj()).sum()
        lhs1 = np.vdot(U, U).real
        rhs1 = np.vdot(T, T).real + X.real - abs(T[0]) ** 2
        e_fold = abs(lhs1 - rhs1) / abs(lhs1)
        # --- S2 / S2': exact evaluation X_j = -p(rho^{-j}(i)+rho^{-j}(-i))
        xn = abs(X) / p ** 1.5
        if (p - 1) % 4 == 0:
            ii = pow(primitive_root(p), (p - 1) // 4, p)   # a square root of -1
            pred_x = -p * (np.exp(-2j * np.pi * j * ind[ii] / d)
                           + np.exp(-2j * np.pi * j * ind[(p - ii) % p] / d))
        else:
            pred_x = 0.0
        e_x = abs(X - pred_x)
        xrows.append((p, d, j, xn, e_x))
        print(f"  j={j}: A0(1) rel err {e_a01:.1e} | trace-id err {e_tr:.1e} "
              f"| fold-L2 rel err {e_fold:.1e} | |X|/p^1.5 = {xn:.3f} "
              f"| S2' exact-eval err {e_x:.1e}")
        # --- S3 (only report once per (p,d), j = first)
        if j == jlist[0]:
            lp = math.log(p)
            sums = pattern_sums_r1(T, p)
            mains, errs = [], []
            for sig, v in sums.items():
                e1 = math.log(max(abs(v), 1e-12)) / lp
                (mains if pattern_class(sig) == "MAIN" else errs).append(e1)
            print(f"  S3 j={j}: main exp1 [{min(mains):.2f},{max(mains):.2f}] "
                  f"| err exp1 max {max(errs):.2f} "
                  f"(sep {min(mains) - max(errs):+.2f})")
    return xrows


def run_r2(p, d, j):
    print(f"\n=== r=2: p={p}, d={d}, j={j} (q=p^2={p*p}) ===")
    T2 = t2_table(p, d, j)
    q = p * p
    s2 = np.vdot(T2.ravel(), T2.ravel()).real
    pred = q * (q - 1) - q                     # rho~(-1) = rho(N(-1)) = 1
    print(f"  S0b: Sum|T2|^2 = {s2:.6g} vs q(q-1)-q = {pred} "
          f"(rel err {abs(s2 - pred) / pred:.1e})")
    lp = math.log(p)
    sums = pattern_sums_r2(T2, p)
    worst = 0.0
    for sig, v in sums.items():
        e2 = math.log(max(abs(v), 1e-12)) / (2 * lp)
        tag = pattern_class(sig)
        if tag != "MAIN":
            worst = max(worst, e2)
        print(f"    {tag} sigma={''.join('+' if s == 1 else '-' for s in sig)}"
              f"  exp_2 = {e2:5.2f}")
    print(f"  S4: max error-pattern exponent_2 = {worst:.2f} "
          f"(PASS iff <= 2.75)")
    return worst


if __name__ == "__main__":
    # r=1 grid: d=4 across p; one d=6 domain
    xall = []
    for p in (29, 41, 61, 97, 113, 149, 193, 241):
        xall += run_r1(p, 4, [1, 2, 3])
    xall += run_r1(97, 6, [1, 2])
    xall += run_r1(61, 6, [1, 2])
    # S2/S2' summary: registered range vs the exact evaluation
    print("\n=== S2 / S2' summary ===")
    xs = np.array([r[3] for r in xall])
    ex = np.array([r[4] for r in xall])
    nz = sum(1 for r in xall if r[3] < 1e-9)
    print(f"  |X|/p^1.5 range over grid: [{xs.min():.3f}, {xs.max():.3f}] "
          f"(registered [0.02, 4.5]: lower bound FALSIFIED by {nz} exact "
          f"zeros — recorded)")
    print(f"  S2' exact evaluation X_j = -p(rho^-j(i)+rho^-j(-i)): max abs "
          f"err {ex.max():.1e} over {len(xall)} cells "
          f"({'PASS' if ex.max() < 1e-6 else 'FAIL'}) — weight <= 2, exact; "
          f"no p^2 term (structural S2 upper half PASSES, now exactly)")
    # r=2 amplification
    w = 0.0
    for p in (29, 41, 53):
        w = max(w, run_r2(p, 4, 1))
    print(f"\nS4 overall: max error exponent_2 = {w:.2f} (PASS iff <= 2.75)")
