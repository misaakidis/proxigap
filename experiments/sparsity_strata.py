#!/usr/bin/env python3
"""Sparsity-stratified decomposition of the (V) energies R_k.

Sweep #13 validation (notes/lit_sweep13_growing_w_monodromy_V.md SV) surfaced
one concrete partial route to (V): OSV Remark 1.3 gives pointwise Weil-type
savings depending on the SPARSITY r (#monomials of the phase), not the degree.
If the R_k mass of Sum_xi |P(xi)|^{2k} lives in the DENSE strata (all xi_j != 0),
the (V) burden provably localizes to dense xi (equidistribution territory),
while sparse strata are volume-suppressed and OSV-priced.

Object:  P(xi) = Sum_{a in mu_s} e_p(xi_1 a + ... + xi_w a^w),
         R_k   = (1/p^w) Sum_{xi} |P(xi)|^{2k},
         D_k   = #multiset-diagonal pairs (exact, via k!^2 [t^k] (Sum t^m/m!^2)^s),
         N_k   = s^{2k}/p^w  (the xi=0 term of R_k, exactly).
Strata:  support(xi) = set of nonzero coordinates; r = |support|.

PREDICTIONS (registered before first run):
  P1: dense stratum (r = w) carries >= 80% of R_k - N_k for k <= w+1, all domains.
  P2 (w=2): global max_{xi != 0} |P| lies on the FOLD AXIS, support {2}
      (element-sum analogue of the subset_spectrum.py w=2 finding).
  P3: sparse share of (R_k - N_k) grows with k; for w=2 it crosses 10% by k=6
      in at least one domain (driven by the fold-axis max); for w=3 the axis
      strata stay < 10% through k=6.
  P4 (w=3): global max_{xi != 0} |P| sits in the DENSE stratum r=3
      (matching subset_spectrum.py: w>=3 maximizer is full-support).
  P5 (exact identity, asserted): for even s, P(0, xi_2) = 2*Sum_{b in mu_{s/2}}
      e_p(xi_2 b) -- the fold axis IS the once-folded subgroup sum.

Domains: (p,s,w) = (41,20,2), (97,32,2), (163,18,2) [s ~ sqrt p], (73,24,3), (37,36,3).
"""

import itertools
import math
from fractions import Fraction

import numpy as np


def primitive_root(p):
    fac = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            fac.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise ValueError


def subgroup(p, s):
    g = primitive_root(p)
    zeta = pow(g, (p - 1) // s, p)
    els = sorted({pow(zeta, i, p) for i in range(s)})
    assert len(els) == s
    return els


def diagonal_Dk(s, K):
    """D_k = k!^2 [t^k] (sum_m t^m/m!^2)^s, exact."""
    base = [Fraction(1, math.factorial(m) ** 2) for m in range(K + 1)]
    poly = [Fraction(1)] + [Fraction(0)] * K
    for _ in range(s):
        new = [Fraction(0)] * (K + 1)
        for i, ci in enumerate(poly):
            if ci == 0:
                continue
            for j in range(K + 1 - i):
                new[i + j] += ci * base[j]
        poly = new
    return [float(poly[k] * math.factorial(k) ** 2) for k in range(K + 1)]


def P_grid(p, s, w):
    """P over all xi in F_p^w, shape (p,)*w."""
    els = subgroup(p, s)
    x = np.arange(p)
    mats = []
    for j in range(1, w + 1):
        # E_j[a_idx, xi_j] = e_p(xi_j * a^j)
        aj = np.array([pow(a, j, p) for a in els])
        mats.append(np.exp(2j * np.pi * np.outer(aj, x) / p))
    if w == 2:
        return mats[0].T @ mats[1]
    if w == 3:
        return np.einsum("ap,aq,ar->pqr", mats[0], mats[1], mats[2])
    raise ValueError


def run(p, s, w, K=6):
    print(f"\n=== mu_{s} / F_{p}, w={w}  (s/sqrt(p) = {s/math.sqrt(p):.2f}, "
          f"d=(p-1)/s={(p-1)//s}) ===")
    P = P_grid(p, s, w)
    absP = np.abs(P)

    # P5: fold-axis exact identity (w>=2, even s)
    if s % 2 == 0:
        half = subgroup(p, s // 2)
        x = np.arange(p)
        fold = 2 * np.exp(2j * np.pi * np.outer(x, half) / p).sum(axis=1)
        if w == 2:
            axis = P[0, :]
        else:
            axis = P[0, :, 0]
        assert np.allclose(axis, fold, atol=1e-8), "P5 FAIL"
        print("P5 fold-axis identity P(0,xi_2,0..) = 2*sum_{mu_{s/2}}: PASS")

    # strata masks by support
    idx = np.indices((p,) * w)
    nz = [idx[j] != 0 for j in range(w)]
    strata = {}
    for sup in itertools.product([0, 1], repeat=w):
        m = np.ones((p,) * w, dtype=bool)
        for j, bit in enumerate(sup):
            m &= nz[j] if bit else ~nz[j]
        strata[sup] = m

    Dk = diagonal_Dk(s, K)
    Nk = [s ** (2 * k) / p ** w for k in range(K + 1)]

    # global max off xi=0
    absP_off = absP.copy()
    absP_off[(0,) * w] = 0
    arg = np.unravel_index(np.argmax(absP_off), absP.shape)
    argsup = tuple(int(c != 0) for c in arg)
    print(f"global max |P| off 0: {absP_off.max():.2f} at support "
          f"{[j+1 for j,b in enumerate(argsup) if b]} "
          f"(w*sqrt(p)={w*math.sqrt(p):.1f}, s={s})")

    hdr = "k    R_k          R/(D+N)  " + "".join(
        f"{'{'+','.join(str(j+1) for j,b in enumerate(sup) if b)+'}':>12}"
        for sup in strata if any(sup))
    print(hdr + "   [share of R_k - N_k]")
    cross = None
    for k in range(1, K + 1):
        p2k = absP ** (2 * k)
        Rk = p2k.sum() / p ** w
        denom = Rk - Nk[k]
        shares = {}
        for sup, m in strata.items():
            if not any(sup):
                continue
            shares[sup] = (p2k[m].sum() / p ** w) / denom if denom > 0 else 0.0
        sparse_share = sum(v for sup, v in shares.items() if sum(sup) < w)
        if cross is None and sparse_share > 0.10:
            cross = k
        row = f"{k}    {Rk:<12.4g} {Rk/(Dk[k]+Nk[k]):>7.3f}  " + "".join(
            f"{shares[sup]:>12.4f}" for sup in strata if any(sup))
        print(row)
    print(f"sparse-strata share crosses 10% at k* = {cross}")
    # per-stratum max
    for sup, m in strata.items():
        if not any(sup):
            continue
        lbl = "{" + ",".join(str(j + 1) for j, b in enumerate(sup) if b) + "}"
        print(f"  stratum {lbl:>8}: vol {m.sum()/p**w:9.3e}  max|P| {absP[m].max():8.2f}"
              f"  mean|P|^2 {(absP[m]**2).mean():8.2f}")


if __name__ == "__main__":
    for (p, s, w) in [(41, 20, 2), (97, 32, 2), (163, 18, 2),
                      (73, 24, 3), (37, 36, 3)]:
        assert (p - 1) % s == 0
        run(p, s, w)
