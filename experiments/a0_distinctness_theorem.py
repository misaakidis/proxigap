#!/usr/bin/env python3
"""A0(5) as a THEOREM: pairwise distinctness of {F_j} up to rank-1 twist.

F_j = the t-line sheaf of T_j(t) = Sum_{a in F_p^*} rho^j(a) psi(a + t a^2),
rank 2, geom. irreducible (A0 E1), det F_j = L_{rho^{2j}} (x) W with W = the
j-INDEPENDENT wild factor L_{psi(-1/4t)} (A0 E4).  We prove: for j != j' (mod d),
F_j is NOT geometrically isomorphic to F_{j'} (x) L for any rank-1 L.  This is the
load-bearing Goursat-Kolchin-Ribet hypothesis (A0(5), previously only measured).

PROOF, in three machine-checked layers + one classical bound:

  Step A  (determinant reduction -- pure algebra).  F_j ~= F_{j'} (x) L forces
    (det) L^{(x)2} ~= L_{rho^{2(j-j')}}, so L is TAME KUMMER with chi_L in
    { rho^m, rho^m . eta },  m := j-j',  eta = quadratic character.  Two candidates.

  Layer 1  (exact, verified ~1e-13).  With chi one candidate, and using
    Sum_{t!=0} chi_bar(t) psi(t v) = chi(v) g(chi_bar)  (v != 0):
        D_chi(j,j') := Sum_{t!=0} T_j(t) conj(T_{j'}(t)) conj(chi(t)) = g(chi_bar) . B,
        B := Sum_{a,b in F_p^*} rho^j(a) rho^{-j'}(b) psi(a-b) chi(a^2 - b^2).

  Layer 2  (exact, verified ~1e-12).  Substitute a = r b.  Because chi^2 = rho^{2m}
    for BOTH candidates (eta^2 = 1), the b-sum is a Gauss sum and
        B = g(nu) . J,   nu := rho^{3m},
        J := Sum_{r != 0} rho^j(r) . chi(r+1) . [chi . nu_bar](r-1).

  Layer 3  (classical Weil/Schmidt bound).  J is a one-variable sum of three
    Kummer characters at the distinct points r = 0, -1, +1, with character product
        rho^j . chi . chi.nu_bar = rho^j . chi^2 . rho^{-3m} = rho^{j + 2m - 3m}
        = rho^{j - m} = rho^{j'}  != 1   (j' != 0 mod d).
    Nontrivial product => Weil: |J| <= 2 sqrt(p),  UNIFORMLY in d.

  Conclusion.  |D_chi| = |g(chi_bar)| . |g(nu)| . |J| = sqrt(p).sqrt(p).|J|
                       = p |J| <= 2 p^{3/2}.
    An isomorphism F_j ~= F_{j'} (x) L_chi would instead force
        |D_chi| = |Sum_{t!=0} |T_{j'}(t)|^2| = p(p-1) ~ p^2   (the sheaf norm).
    Since 2 p^{3/2} < p(p-1) for p >= 7, NO such isomorphism exists.  QED.

  Two boundary cases, both harmless:
    (i) nu = rho^{3m} trivial (only when the order of rho^m divides 3, i.e. 3|d
        and m in {d/3, 2d/3}): the b-sum is Sum_{b!=0} psi(b(r-1)) = -1, so
        B = -Sum_r rho^j(r) chi(r^2-1), a TWO-Kummer Weil sum => |B| <= 2 sqrt(p)
        => |D_chi| <= 2 p, even smaller.  (Tested at d=9 below.)
    (ii) chi = rho^m . eta trivial (only the eta-candidate at m = d/2, d even,
        since rho^{d/2} = eta): then L is the TRIVIAL twist and the question is
        the untwisted F_j ~= F_{j'}, settled by A0(2): the plain cross-moment
        |Sum_t T_j conj(T_{j'})| = p^{3/2} exactly.  The g(chi_bar) factorization
        needs chi nontrivial, so this candidate is routed to A0(2) below.
    Either way |D_chi| = o(p^2): non-iso.
"""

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


class Fam:
    def __init__(self, p, d):
        assert (p - 1) % d == 0
        self.p, self.d, self.s = p, d, (p - 1) // d
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.a = a
        self.psi_a = np.exp(2j * np.pi * a / p)
        t = np.arange(p)
        self.E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        self.cache = {}

    def T(self, j):
        j %= self.d
        if j not in self.cache:
            rho = np.exp(2j * np.pi * j * self.ind[self.a] / self.d)
            self.cache[j] = self.E2 @ (rho * self.psi_a)
        return self.cache[j]  # T_j(t), t = 0..p-1

    def K(self, c, v):
        """Kummer character of index c mod (p-1) on array/scalar v; 0 where v==0."""
        v = np.asarray(v) % self.p
        out = np.zeros(v.shape, dtype=complex)
        nz = v != 0
        out[nz] = np.exp(2j * np.pi * c * self.ind[v[nz]] / (self.p - 1))
        return out

    def gauss_c(self, c):
        return complex((self.K(c, self.a) * self.psi_a).sum())


def verify(p, d):
    F = Fam(p, d)
    s = F.s
    a = F.a
    A, Bcol = a.reshape(-1, 1), a.reshape(1, -1)
    psi_diff = np.exp(2j * np.pi * ((A - Bcol) % p) / p)
    sq = (A * A - Bcol * Bcol) % p

    p15, norm = p ** 1.5, p * (p - 1)
    err_L1 = err_L2 = 0.0
    maxD15 = maxJ = maxNorm = 0.0
    prod_ok = True
    for j in range(1, d):
        for jp in range(1, d):
            if (j - jp) % d == 0:
                continue
            m = (j - jp) % d
            for use_eta in (False, True):
                c = (m * s) % (p - 1)
                if use_eta:
                    c = (c + (p - 1) // 2) % (p - 1)
                # D_chi (raw, over t != 0) -- always valid, the object we bound
                chi_t = F.K(c, np.arange(p))
                D = complex((F.T(j) * F.T(jp).conj() * chi_t.conj())[1:].sum())
                maxD15 = max(maxD15, abs(D) / p15)
                maxNorm = max(maxNorm, abs(D) / norm)
                if c % (p - 1) == 0:
                    # chi trivial: this candidate is the UNTWISTED question
                    # F_j ~= F_{j'}?  -- settled by A0(2): |Sum_t T_j conj(T_{j'})|
                    # = p^{3/2} exactly.  The g(chi_bar) factorization does not
                    # apply (needs chi nontrivial); nothing to check here.
                    continue
                # Layer 1: B = D / g(chi_bar)
                B = complex((F.K(j * s, A) * F.K((-jp * s) % (p - 1), Bcol)
                             * psi_diff * F.K(c, sq)).sum())
                gcb = F.gauss_c((-c) % (p - 1))
                err_L1 = max(err_L1, abs(D - gcb * B))
                # Layer 2: B = g(nu) J
                nu_c = (3 * m * s) % (p - 1)
                gnu = F.gauss_c(nu_c)
                fac_rm1 = (c - nu_c) % (p - 1)      # chi . nu_bar  on (r-1)
                J = complex((F.K(j * s, a) * F.K(c, a + 1) * F.K(fac_rm1, a - 1)).sum())
                if nu_c % (p - 1) != 0:
                    err_L2 = max(err_L2, abs(B - gnu * J))
                    maxJ = max(maxJ, abs(J) / np.sqrt(p))
                # character product rho^{j'} check (Layer 3 licence)
                prod_c = (j * s + c + fac_rm1) % (p - 1)
                if prod_c != (jp * s) % (p - 1):
                    prod_ok = False
    print(f"=== p={p:4d} d={d:2d} s={s:3d} ===")
    print(f"  Layer1  max|D - g(chibar)B|          = {err_L1:.2e}")
    print(f"  Layer2  max|B - g(nu)J| (nu nontriv) = {err_L2:.2e}")
    print(f"  Layer3  prod chi_i == rho^(j') ?     = {prod_ok}   (licenses Weil)")
    print(f"          max |J|/sqrt(p)              = {maxJ:.3f}   (Weil <= 2)")
    print(f"  bound   max |D_chi|/p^1.5            = {maxD15:.3f}   (<= 2, THEOREM)")
    print(f"  vs iso  max |D_chi|/p(p-1)           = {maxNorm:.4f}  (iso needs ~1)")
    return err_L1, err_L2, maxJ, maxD15, prod_ok


if __name__ == "__main__":
    cases = [(41, 8), (73, 8), (89, 8), (97, 16), (113, 8),
             (37, 9), (109, 9)]   # last two: 3 | d, exercises the degenerate nu
    E1 = E2 = Jm = D15 = 0.0
    allprod = True
    for p, d in cases:
        e1, e2, jm, d15, pk = verify(p, d)
        E1, E2, Jm, D15 = max(E1, e1), max(E2, e2), max(Jm, jm), max(D15, d15)
        allprod = allprod and pk
    print("\n" + "=" * 60)
    print(f"OVERALL Layer1 err = {E1:.2e}   Layer2 err = {E2:.2e}")
    print(f"OVERALL char-product = rho^(j') : {allprod}")
    print(f"OVERALL max|J|/sqrt(p) = {Jm:.3f} (<2 Weil) ;  max|D|/p^1.5 = {D15:.3f}")
    print("Since max|D_chi|/p^1.5 is bounded << p^{1/2}=|norm/p^{3/2}|, no")
    print("rank-1-twist isomorphism exists: A0(5) holds, uniformly in d. QED.")
    print("=" * 60)
