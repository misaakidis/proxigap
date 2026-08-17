"""ROUND 191 -- globalizing 190-A: the cold-side reduction (Lemma 191-A) and the geodesic law.

(1) LEMMA 191-A.  In the dispersion family, G(c)^{-1} = G(1/c) (same eigenvectors, inverted
    eigenvalues), Poisson gives F(c,t) = t^{-h/2} F(1/c, 1/t), and STABILITY (all sublattice
    covolumes >= 1) is self-dual.  Hence 189-B for stable c at t is equivalent to 189-B at 1/t:
    WLOG t >= 1, where the local margin psi(1/t) >= 1/2.
    Caveat tested here: the lambda_1-only constraint is NOT self-dual (counterexamples counted).

(2) GEODESIC LAW (test).  Along c(s) = c^s from the cube, is phi(s) = log F(c^s) monotone
    decreasing on [0,1] for stable c?  If yes, 189-B reduces to the correlation inequality
        D(c) = E_{G(c)}[ sum_k log(c_k) c_k q_k(x) ] >= 0   for stable c
    ("the Gibbs measure pays net positive attention to the stiff modes").
"""
import math
import numpy as np
from itertools import product

rng = np.random.default_rng(11)


def negacirc(c):
    h = 2 * len(c)
    G = np.zeros((h, h))
    for j in range(h):
        for l in range(h):
            G[j, l] = (2.0 / h) * sum(ck * math.cos(math.pi * (2 * k + 1) * (j - l) / h)
                                      for k, ck in enumerate(c))
    return G


def run(h, box, nsamp, spread, t=1.0):
    half = h // 2
    M = np.array(list(product(range(-box, box + 1), repeat=h)), dtype=np.float64)
    nz = ~np.all(M == 0, axis=1)
    Mnz = M[nz]
    # q_k(x) for all x
    Qk = []
    for k in range(half):
        v = np.exp(1j * math.pi * (2 * k + 1) * np.arange(h) / h)
        z = Mnz @ v
        Qk.append((2.0 / h) * np.abs(z) ** 2)
    Qk = np.stack(Qk)                               # (half, N)
    thI = 1.0 + np.exp(-math.pi * t * Qk.sum(0)).sum()

    lam_dual_fail = geo_viol = dsign_fail = tested = 0
    pairs_ok = pairs_tested = pair_viol = 0
    for _ in range(nsamp):
        lc = rng.normal(0, spread, half)
        lc -= lc.mean()
        c = np.exp(lc)
        cost = np.tensordot(c, Qk, 1)
        if cost.min() < 1 - 1e-9:
            continue
        tested += 1
        # (1) lambda_1-only self-duality?
        costd = np.tensordot(1.0 / c, Qk, 1)
        if costd.min() < 1 - 1e-9:
            lam_dual_fail += 1
        else:
            pairs_tested += 1
            Fd = 1.0 + np.exp(-math.pi * t * costd).sum()
            Fc = 1.0 + np.exp(-math.pi * t * cost).sum()
            if Fc + Fd > 2 * thI + 1e-9:
                pair_viol += 1
        # (2) geodesic monotonicity of phi(s), s in [0,1]
        prev = None
        mono = True
        for s in np.linspace(0, 1, 11):
            cs = np.exp(s * lc)
            f = math.log(1.0 + np.exp(-math.pi * t * np.tensordot(cs, Qk, 1)).sum())
            if prev is not None and f > prev + 1e-12:
                mono = False
            prev = f
        if not mono:
            geo_viol += 1
        # derivative sign at s = 1: D(c) = E[sum log(c_k) c_k q_k] >= 0 ?
        w = np.exp(-math.pi * t * cost)
        Z = 1.0 + w.sum()
        D = (np.tensordot(lc * c, Qk, 1) * w).sum() / Z
        if D < -1e-12:
            dsign_fail += 1
    print(f"h={h} spread={spread}: {tested} stable c;  "
          f"lambda1-only dual FAILS: {lam_dual_fail} ({100*lam_dual_fail/max(tested,1):.0f}%);  "
          f"geodesic monotonicity violations: {geo_viol};  D(c) < 0: {dsign_fail};  "
          f"dual-pair F(c)+F(1/c) > 2F(I): {pair_viol}/{pairs_tested}")


if __name__ == "__main__":
    for spread in (0.3, 0.7, 1.1):
        run(4, 4, 3000, spread)
    for spread in (0.3, 0.6):
        run(8, 2, 400, spread)
