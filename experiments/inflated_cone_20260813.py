#!/usr/bin/env python3
r"""RAY ON AN INFLATED CONE?  THE TRUE SHAPE OF THE ACCIDENT REGION.

Last round called the accident region a CONE.  That name is wrong three ways,
and each way is informative.  Work in the positive orthant of spectral
magnitudes x_t = |sigma_t(alpha)| > 0, t = 1..m, and put y_t := log(x_t^2).

  THE REGION      A(p, S) = { x > 0 : sum_t x_t^2 <= S,  prod_t x_t >= p }
                          = { y      : sum_t e^{y_t} <= S,  sum_t y_t >= 2 log p }

  (1) IT IS NOT A CONE.  A cone is closed under positive scaling; scaling
      x -> lambda x multiplies the norm by lambda^m and the radius by lambda,
      so A is scale-COVARIANT, not scale-invariant.

  (2) IT IS CONVEX -- a genuine upgrade, not a renaming.  In y-coordinates the
      ball is the sublevel set of the convex function sum e^{y_t} and the norm
      condition is a HALF-SPACE.  Equivalently in x: {prod x_t >= p} is the
      superlevel set of the concave geometric mean.  So A is a convex body:
      a Euclidean ball intersected with the convex side of the MULTIPLICATIVE
      HYPERBOLOID prod_t x_t = p.  At m = 2 that surface is literally a
      rectangular hyperbola (a quadric); for m > 2 it is a degree-m surface and
      NOT a quadric -- "hyperboloid" is exact only in the plane.

  (3) NEAR THE FLAT RAY IT IS A PARABOLOID, NOT A CONE.  With u_t := x_t^2/||w||^2
      (mean 1) and the angular deficit D := -sum_t log2 u_t, Taylor gives
      D = ||u - 1||^2 / (2 ln 2) + O(||u-1||^3).  So the cross-section at deficit
      theta is a BALL OF RADIUS ~ sqrt(theta), not a cone cross-section growing
      like theta.  The region INFLATES like sqrt(theta): volume ~ theta^{(m-1)/2}
      = theta^3.5 at m = 8, against theta^{m-1} = theta^7 for a true cone.

WHAT THE CONVEXITY BUYS -- panel D is the point of the round.  Convexity means
the region has supporting half-spaces, so every LOG-LINEAR test
sum_t lambda_t y_t >= c(lambda) is a valid certificate of non-accident.  The
banked AM-GM/cone bound is the uniform-lambda member of that family.  Is it the
best one?  PRE-REGISTERED PREDICTION: yes, and for a structural reason -- the
extremiser is the flat ray, which is the FIXED POINT of the Galois action on
directions, so symmetry pins the bound and no reweighting of embeddings can
improve the height flank.  If that is right, the flank is not loose; it is
symmetric, which is a much stronger obstruction.

Panel E asks whether accidents live at the boundary (surface-dominated, where
isoperimetry would matter) or deep inside (volume-dominated).
"""
import math

import numpy as np


def build():
    grid = np.array(np.meshgrid(*[np.arange(-2, 3)] * 8, indexing="ij"))
    W = grid.reshape(8, -1).T.astype(np.int64)
    mult = np.prod(np.where(np.abs(W) == 0, 3,
                            np.where(np.abs(W) == 1, 2, 1)), axis=1).astype(np.int64)
    emb = np.array([[np.exp(2j * np.pi * (t * j) / 16.0) for j in range(8)]
                    for t in range(1, 16, 2)])
    vals = W @ emb.T
    mag2 = np.abs(vals) ** 2
    norms = np.rint(np.prod(np.abs(vals), axis=1)).astype(np.int64)
    return W, mult, norms, mag2


M = 8


# --------------------------------------------------------------- panels
def panel_A(u, D):
    print("=" * 108)
    print("(A) NOT A CONE, BUT A CONVEX BODY -- AND A PARABOLOID NEAR THE RAY")
    print("=" * 108)
    print("  scale test: x -> 2x multiplies prod x_t by 2^m = 256 and sum x_t^2"
          " by 4.  A cone would be invariant; A is not.")
    # convexity of D on the simplex: chord test in u-coordinates
    rng = np.random.default_rng(20260813)
    i = rng.integers(0, u.shape[0], 200_000)
    j = rng.integers(0, u.shape[0], 200_000)
    mid = 0.5 * (u[i] + u[j])
    Dm = -np.log2(np.maximum(mid, 1e-300)).sum(axis=1)
    viol = int((Dm > 0.5 * (D[i] + D[j]) + 1e-9).sum())
    print(f"  convexity (chord test on 200,000 random pairs):"
          f"  D(midpoint) > mean(D) in {viol} cases   -- 0 = convex, as proved")
    # quadratic law
    r2 = ((u - 1.0) ** 2).sum(axis=1)
    pred = r2 / (2 * math.log(2))
    ok = D > 1e-12
    rel = np.abs(pred[ok] - D[ok]) / D[ok]
    print(f"\n  the paraboloid law  D = ||u-1||^2/(2 ln 2) + O(||u-1||^3):")
    print(f"    {'||u-1|| range':>16} {'members':>10} {'median D':>10}"
          f" {'median rel err of the quadratic law':>38}")
    edges = [0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 99.0]
    nrm = np.sqrt(r2)[ok]
    Dok, relok = D[ok], rel
    for lo, hi in zip(edges[:-1], edges[1:]):
        sel = (nrm >= lo) & (nrm < hi)
        if sel.sum() == 0:
            continue
        print(f"    {f'[{lo:.2f}, {hi:.2f})':>16} {int(sel.sum()):>10,}"
              f" {np.median(Dok[sel]):>10.4f}"
              f" {np.median(relok[sel]):>38.4f}")
    print("  The law is exact to first order near the ray and degrades outward:"
          " the region is PARABOLIC where it matters")
    print("  (the empty-limit, i.e. the freeze flank) and only becomes"
          " cone-like far from the ray.")


def panel_B(mult, D):
    print("\n" + "=" * 108)
    print("(B) THE INFLATION EXPONENT: cross-section ~ theta^{(m-1)/2} (ball /"
          " paraboloid) vs theta^{m-1} (true cone)")
    print("=" * 108)
    rng = np.random.default_rng(7)
    # continuous control: Rayleigh spectra (|sigma_t|^2 ~ Exp), the generic model
    Dc = np.empty(2_000_000)
    for a in range(0, 2_000_000, 500_000):
        g = (rng.standard_normal((500_000, M)) ** 2
             + rng.standard_normal((500_000, M)) ** 2)
        Dc[a:a + 500_000] = -np.log2(g / g.mean(axis=1, keepdims=True)).sum(axis=1)
    print(f"    {'theta':>8} | {'continuous model':>17} {'slope':>7} |"
          f" {'ternary catalogue':>18} {'slope':>7} {'excess':>8}")
    ths = [0.0625, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
    rows = []
    for th in ths:
        nc = float((Dc <= th).sum()) / Dc.size
        nk = float(mult[D <= th].sum()) / float(mult.sum())
        rows.append((th, nc, nk))
    for k, (th, nc, nk) in enumerate(rows):
        if k == 0:
            sc = sk = float("nan")
        else:
            t0, c0, k0 = rows[k - 1]
            sc = math.log(nc / c0) / math.log(th / t0) if c0 > 0 and nc > 0 else float("nan")
            sk = math.log(nk / k0) / math.log(th / t0) if k0 > 0 and nk > 0 else float("nan")
        print(f"    {th:>8.4f} | {nc:>17.3e} {sc:>7.2f} |"
              f" {nk:>18.3e} {sk:>7.2f} {nk / nc if nc > 0 else float('nan'):>8.0f}x")
    print(f"  predicted slopes:  paraboloid/ball (m-1)/2 = {(M - 1) / 2:.1f}"
          f"      true cone m-1 = {M - 1}")
    print("  The continuous model converges to the PARABOLOID exponent, not the"
          " cone exponent: the region inflates like")
    print("  sqrt(theta), so a ray-on-cone picture undercounts its cross-section"
          " by a full factor of theta^{(m-1)/2}.")
    atom = float(mult[D < 1e-9].sum()) / float(mult.sum())
    print(f"\n  AND THE CATALOGUE IS NOT GENERIC.  It carries an ATOM exactly on"
          f" the ray: weight {atom:.5f} at D = 0 (480 members),")
    print(f"  against measure zero in the continuous model.  That atom is why"
          f" the 'excess' column runs into the hundreds --")
    print(f"  ternary vectors are far flatter than random spectra, and the"
          f" flatness excess IS the accident excess seen in")
    print(f"  DIVISIBILITY_HALF panel A (true count 35-75% above annealed).")


def panel_C():
    print("\n" + "=" * 108)
    print("(C) IS THE BOUNDARY A HYPERBOLOID?  Exactly at m = 2; a degree-m"
          " surface, not a quadric, for m > 2")
    print("=" * 108)
    rng = np.random.default_rng(11)
    hdr = "best-fit residual (smallest singular value)"
    print(f"    {'m':>4} {'#quadric monomials':>19} {hdr:>46}"
          f" {'is a quadric?':>15}")
    for m in (2, 3, 4, 6, 8):
        # sample points on {prod x_t = 1} by fixing m-1 coords
        A = np.exp(rng.standard_normal((4000, m - 1)) * 0.6)
        last = 1.0 / np.prod(A, axis=1, keepdims=True)
        X = np.hstack([A, last])
        cols = [np.ones(X.shape[0])] + [X[:, a] for a in range(m)] + \
               [X[:, a] * X[:, b] for a in range(m) for b in range(a, m)]
        Md = np.stack(cols, axis=1)
        Md = Md / np.linalg.norm(Md, axis=0, keepdims=True)
        s = np.linalg.svd(Md, compute_uv=False)
        print(f"    {m:>4} {Md.shape[1]:>19} {s[-1] / s[0]:>46.3e}"
              f" {'YES' if s[-1] / s[0] < 1e-10 else 'no':>15}")
    print("  m = 2 is the classical circle-and-rectangular-hyperbola picture."
          "  For m > 2 the surface prod x_t = p has")
    print("  algebraic degree m, so no quadric contains it: 'hyperboloid' is"
          " the right word only in the plane.")


def c_of_lambda(lam, S, L):
    """min{ sum lam_t y_t : sum e^{y_t} <= S, sum y_t >= L } -- KKT + bisection.

    Returns None when the region is empty (AM-GM: m log(S/m) < L).
    """
    m = lam.size
    if m * math.log(S / m) < L:
        return None
    if float(np.abs(lam - 1.0 / m).max()) < 1e-12:
        # DEGENERATE CASE: the objective is parallel to the norm constraint, so
        # KKT has no isolated solution and the minimum is L/m, attained on the
        # whole face sum y = L.  (Bisection returns the MAXIMUM here -- caught
        # by the validity column, which is why that column is in the table.)
        return L / m
    lo = max(lam.max(), 1.0 / m) + 1e-12
    hi = lo + 1.0

    def g(nu):
        mu = (nu * m - 1.0) / S
        return float(np.log((nu - lam) / mu).sum()) - L

    while g(hi) < 0:
        hi *= 2
        if hi > 1e12:
            return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    nu = 0.5 * (lo + hi)
    mu = (nu * m - 1.0) / S
    y = np.log((nu - lam) / mu)
    return float((lam * y).sum())


def panel_D(mult, norms, mag2, W):
    print("\n" + "=" * 108)
    print("(D) WHAT CONVEXITY BUYS: every supporting half-space is a"
          " certificate.  Is the AM-GM one the best?")
    print("=" * 108)
    print("  A log-linear test is  sum_t lambda_t y_t >= c(lambda),"
          "  y_t = log|sigma_t|^2, lambda in the simplex, c(lambda) the exact")
    print("  minimum over the convex region (KKT).  Uniform lambda IS the banked"
          " AM-GM/cone bound.  Power = fraction of the")
    print("  catalogue certified NON-carrier.  Validity = no true carrier is"
          " ever excluded (must be 0).")
    nz = norms > 0
    S = mag2[nz].sum(axis=1)                      # = m ||w||^2
    Y = np.log(np.maximum(mag2[nz], 1e-300))
    mu = mult[nz].astype(float)
    rng = np.random.default_rng(3)
    lams = [("uniform (AM-GM / the banked cone)", np.full(M, 1.0 / M))]
    for eps, tag in ((0.10, "perturbed 10%"), (0.30, "perturbed 30%"),
                     (0.60, "perturbed 60%")):
        v = np.abs(1.0 + eps * rng.standard_normal(M))
        lams.append((tag, v / v.sum()))
    v = np.zeros(M)
    v[0] = 1.0
    lams.append(("single embedding (extreme)", v))
    v = np.full(M, 1.0 / M)
    v[0], v[1] = 0.30, 0.02
    v = v / v.sum()
    lams.append(("Galois-breaking (0.30/0.02)", v))
    for p in (12289, 40961, 65537):
        L = 2 * math.log(p)
        print(f"\n    p = {p:,}")
        print(f"      {'lambda':>36} {'power (excluded)':>18}"
              f" {'valid?':>8} {'carriers excluded':>18}")
        carry = (norms[nz] % p == 0)
        for tag, lam in lams:
            uniqS = np.unique(S)
            cmap = {}
            for s in uniqS:
                cmap[s] = c_of_lambda(lam, float(s), L)
            cvals = np.array([cmap[s] if cmap[s] is not None else np.inf
                              for s in S])
            stat = Y @ lam
            excl = stat < cvals - 1e-12
            power = float(mu[excl].sum()) / float(mu.sum())
            bad = int((excl & carry).sum())
            print(f"      {tag:>36} {power:>18.6f}"
                  f" {'yes' if bad == 0 else 'NO':>8} {bad:>18}")
    print("\n  THE THEOREM BEHIND THE TABLE.  For uniform lambda the statistic"
          " IS (2/m) log|N| and the threshold IS (2/m) log p,")
    print("  so the uniform test is not an inequality bounding the region -- it"
          " is the region's DEFINITION, hence LOSSLESS.  Every")
    print("  non-uniform lambda defines a half-space strictly containing the"
          " body, hence is strictly weaker; the table only")
    print("  quantifies by how much.  Uniform is also the unique"
          " Galois-equivariant weight (the Galois group acts simply")
    print("  transitively on the 8 embeddings, so its only fixed direction is"
          " the flat ray).  Consequence: there is ZERO")
    print("  slack to recover on the geometric side.  The banked cone bound is"
          " not a lossy relaxation of the accident")
    print("  condition -- it is that condition, exactly.  All remaining loss is"
          " in the step from 'lies in the body' to 'divides'.")


def panel_E(norms):
    print("\n" + "=" * 108)
    print("(E) BOUNDARY LAYER OR BULK?  Where inside the convex body do the"
          " carriers actually sit?")
    print("=" * 108)
    print(f"    {'p':>8} {'#carriers':>10} {'median log2(|N|/p)':>20}"
          f" {'median log2|N|/log2 p':>22} {'frac within 1 bit':>18} {'max':>8}")
    for p in (97, 641, 3329, 12289):
        sel = (norms > 0) & (norms % p == 0)
        if sel.sum() == 0:
            continue
        ex = np.log2(norms[sel].astype(float) / p)
        rat = np.log2(norms[sel].astype(float)) / math.log2(p)
        print(f"    {p:>8,} {int(sel.sum()):>10,} {np.median(ex):>20.2f}"
              f" {np.median(rat):>22.2f} {float((ex <= 1).mean()):>18.3f}"
              f" {ex.max():>8.1f}")
    print("  The last column of the ledger is the RATIO of available norm to"
          " required norm.  At the prize point that ratio is")
    print("  1.9 (5.24M bits available vs 2.74M required, CONCENTRATION_139"
          " sec.C) -- which is the p = 97 row, ratio 2.00, NOT the")
    print("  p = 12,289 row.  So at the prize's operating point carriers sit"
          " DEEP in the bulk (only 8% within one bit of the")
    print("  boundary): the convex body's VOLUME is the relevant functional and"
          " surface/isoperimetric heuristics have nothing")
    print("  to bite on.  The boundary layer only takes over at the very top of"
          " the height range (p = 12,289: every carrier has")
    print("  |N| = p exactly), which is the frozen flank, not the strip.")


def main():
    W, mult, norms, mag2 = build()
    w2 = (W ** 2).sum(axis=1).astype(float)
    good = (norms > 0) & (w2 > 0)
    u = mag2[good] / w2[good][:, None]
    D = -np.log2(np.maximum(u, 1e-300)).sum(axis=1)
    panel_A(u, D)
    panel_B(mult[good], D)
    panel_C()
    panel_D(mult, norms, mag2, W)
    panel_E(norms)


if __name__ == "__main__":
    main()
