#!/usr/bin/env python3
"""A0: monodromy identification for the family F_j (t-line sheaves of
T_j(t) = Sum_a rho^j(a) psi(a + t a^2)), via Katz's diophantine criteria.

Structure (paper derivation): F_j = FT_psi(N_j), N_j = [2]_*(L_{rho^j} (x)
L_psi) — N_j has rank 2, tame at 0, Swan_infty = 1 (breaks 1/2). So F_j is
rank 2 on G_m (rank drop to 1 at t=0: T_j(0) = g(rho^j)), pure weight 1,
wild at infinity. The GKR obligations (lit_sweep16_validation_fkm_fit.md)
need: (i) each F_j irreducible; (ii) pairwise non-isomorphic incl. up to
rank-1 twist; (iii) monodromy SL2-type (adjoint-irreducible), NOT dihedral;
(iv) determinant character (the sheaf-side selection rule).  All four are
moment computations with off-diagonals on the SAME fixed quadrics as
Theorems 1/C — no new geometry.

PREDICTIONS (registered; exact identities then Weil-II-bounded remainders):
  E1 (2nd moment, EXACT): Sum_{t in F_p} |T_j(t)|^2 = p(p-1) - rho^j(-1) p
      for every j != 0 — so <|tr|^2> = 1 - O(1/p): each F_j IRREDUCIBLE
      (Katz diophantine criterion), uniformly in d.
  E2 (cross-moment, EXACT): for j != j' (mod d),
      Sum_t T_j(t) conj(T_{j'}(t)) = p * rho^j(-1) rho^{j'-j}(-2) g(rho^{j-j'})
      — |cross| = p^{3/2} exactly: F_j and F_{j'} share NO common component.
  E3 (4th moment): Sum_t |T_j|^4 = p[2(p-1)^2 - (p-1) + W_j], with
      |W_j|/p^{3/2} <= 3 for ALL j (same fixed-quadric Weil II as Thm 1's W,
      twist order irrelevant to the conductor) — so M_4(j) -> 2: by Larsen,
      adjoint-irreducible (SL_2-type or exceptional-finite; dihedral M_4 = 3
      EXCLUDED — in particular the eta-slot j = d/2 is NOT Salie-dihedral).
  E4 (determinant): det(Frob_t | F_j) = (T_j(t)^2 - T_j^(2)(t))/2 (T^(2) =
      the F_{p^2} sum at the same t) has |det| = p and det(t)/det(1) IS a
      multiplicative character of t; fitted exponent e(j) is AFFINE in j
      (det F_j = Kummer character rho^{2j} x fixed) — the sheaf-side origin
      of the torus selection rule.
  E5 (no hidden rank-1-twist isomorphisms): for j != j', over ALL
      multiplicative twists chi and both orientations t -> +-t,
      max_chi |Sum_t T_j(t) conj(T_{j'}(sigma t)) chi(t)| / p^{3/2} <= 2.0,
      EXCEPT the conjugation family (sigma = -1, j' = d - j) where the
      correlation is a NORM (~p^2/...): the known special involution.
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


class Fam:
    def __init__(self, p, d):
        self.p, self.d = p, d
        g = primitive_root(p)
        self.g = g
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

    def rho_j(self, j):
        return np.exp(2j * np.pi * j * self.ind[self.a] / self.d)

    def T(self, j):
        j %= self.d
        if j not in self.cache:
            self.cache[j] = self.E2 @ (self.rho_j(j) * self.psi_a)
        return self.cache[j]

    def rho_of(self, j, v):
        v %= self.p
        return np.exp(2j * np.pi * j * self.ind[v] / self.d) if v else 0

    def gauss(self, j):
        return (self.rho_j(j) * self.psi_a).sum()

    def T2_frob(self, j):
        """T_j^{(2)}(t) = Frobenius-squared trace: F_{p^2} sum at t in F_p."""
        p, d = self.p, self.d
        c = next(cc for cc in range(2, p) if pow(cc, (p - 1) // 2, p) == p - 1)
        out = np.zeros(p, dtype=complex)
        for x0 in range(p):
            for x1 in range(p):
                if x0 == 0 and x1 == 0:
                    continue
                nrm = (x0 * x0 - c * x1 * x1) % p
                w = np.exp(2j * np.pi * j * self.ind[nrm] / d)
                # a = x0 + x1*sqrt(c); a^2 = (x0^2+c x1^2) + 2x0x1 sqrt(c)
                sq0 = (x0 * x0 + c * x1 * x1) % p
                tr_a = 2 * x0 % p
                tr_a2 = 2 * sq0 % p
                t = np.arange(p)
                out += w * np.exp(2j * np.pi * ((tr_a + t * tr_a2) % p) / p)
        return out


def run(p, d, jlist):
    F = Fam(p, d)
    print(f"\n=== p={p}, d={d} ===")
    # E1
    err1 = 0
    for j in jlist:
        lhs = (np.abs(F.T(j)) ** 2).sum()
        rhs = p * (p - 1) - F.rho_of(j, p - 1) * p
        err1 = max(err1, abs(lhs - rhs))
    print(f"E1 second moment exact: max err {err1:.2e}  "
          f"(<|tr|^2> -> 1: irreducible, all j)")
    # E2
    err2 = 0
    for j in jlist:
        for jp in jlist:
            if (j - jp) % d == 0:
                continue
            lhs = (F.T(j) * F.T(jp).conj()).sum()
            rhs = p * F.rho_of(j, p - 1) * F.rho_of(jp - j, (-2) % p) \
                * F.gauss(j - jp)
            err2 = max(err2, abs(lhs - rhs) / p ** 1.5)
    print(f"E2 cross-moment exact: max rel err {err2:.2e}  "
          f"(|cross| = p^1.5: no shared component)")
    # E3
    worst = 0
    for j in jlist:
        m4 = (np.abs(F.T(j)) ** 4).sum()
        Wj = m4 / p - (2 * (p - 1) ** 2 - (p - 1))
        worst = max(worst, abs(Wj) / p ** 1.5)
    print(f"E3 fourth moment: max |W_off|/p^1.5 = {worst:.3f}  "
          f"(M_4 -> 2: adjoint-irreducible, NOT dihedral, all j incl. d/2)")
    # E4 determinant (small p only — T2_frob is O(p^3)).
    # Lefschetz signs: T_j = -tr(Frob|H^1_c), T_j^(2) = -tr(Frob^2|H^1_c),
    # so alpha^2+beta^2 = -T^(2) and det = alpha*beta = (T^2 + T^(2))/2.
    if p <= 149:
        for j in jlist[:3]:
            det = (F.T(j) ** 2 + F.T2_frob(j)) / 2
            mags = np.abs(det[1:]) / p
            ok_mag = np.allclose(mags, 1, atol=1e-6)
            # fit det(t)/det(1) to a character
            ratios = det[1:] / det[1]
            best = None
            for e in range(p - 1):
                ch = np.exp(2j * np.pi * e *
                            (F.ind[np.arange(1, p)] - F.ind[1]) / (p - 1))
                dev = np.abs(ratios - ch).max()
                if best is None or dev < best[1]:
                    best = (e, dev)
            print(f"E4 j={j}: |det|=p {ok_mag}; det character exponent "
                  f"e={best[0]} (dev {best[1]:.1e}); "
                  f"2j(p-1)/d mod (p-1) = {(2 * j * (p - 1) // d) % (p - 1)}")
    # E5 rank-1-twist scan
    mx, mx_conj = 0, 0
    tv = np.arange(1, p)
    for j in jlist:
        for jp in jlist:
            if (j - jp) % d == 0:
                continue
            for sig in (1, -1):
                Tj = F.T(j)[1:]
                Tjp = F.T(jp)[(sig * tv) % p]
                base = Tj * Tjp.conj()
                # all multiplicative twists at once via FFT over index
                order = np.argsort(F.ind[tv])
                spec = np.abs(np.fft.fft(base[order]))
                val = spec.max() / p ** 1.5
                if sig == -1 and (jp + j) % d == 0:
                    mx_conj = max(mx_conj, val)
                else:
                    mx = max(mx, val)
    print(f"E5 rank-1-twist correlations: max (generic) = {mx:.3f} "
          f"(predict <= 2.0); conjugation family (sigma=-1, j'=d-j) = "
          f"{mx_conj:.3f} (norm-scale, the known involution)")


if __name__ == "__main__":
    run(101, 4, [1, 2, 3])
    run(113, 8, [1, 2, 3, 4, 5])
    run(1009, 28, [1, 2, 5, 9, 14, 20])
    run(4093, 62, [1, 3, 7, 31, 45])
