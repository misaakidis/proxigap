#!/usr/bin/env python3
r"""ATTACKING THE GAUSS-CIRCLE ANGLE: which classical counting theory is ours,
and how many bits does it actually buy?

Last round flagged the Gauss circle problem as "real contact -- same wall, older
name".  This round tests that and CORRECTS IT.  Three things get settled:

(A) WHICH CLASSICAL PROBLEM IS OURS.  The accident body is a ball intersected
    with the convex side of the MULTIPLICATIVE HYPERBOLOID prod_t x_t >= p.
    A sphere has curvature bounded below; a multiplicative hyperboloid is
    asymptotically FLAT in the coordinate directions.  Flat directions are the
    signature of the DIVISOR problem, not the circle problem: at m = 2 the
    region {xy <= T} is literally Dirichlet's divisor region, and at general m
    it is Piltz's D_m.  Counting algebraic integers by norm is Landau's ideal
    theorem.  So the honest names are PILTZ / LANDAU, and the panel converts
    each classical error exponent into BITS OF RELATIVE ACCURACY at our two
    scales, against the 128 bits the prize demands.

(B) THE DISCRETE-VS-CONTINUOUS DISCREPANCY, MEASURED.  "Lattice points vs
    volume" for us is "sign patterns vs Gaussian coefficients".  Measured as a
    Kolmogorov-Smirnov distance between the law of log|N(alpha_w)| under
    Rademacher w and under matched Gaussian w, across m = 4..64.
    PRE-REGISTERED: the discrepancy decays like m^{-1/2} (Berry-Esseen), i.e.
    POLYNOMIALLY IN THE DIMENSION and not at all in the volume 2^m.

(C) THE OMEGA SIDE (Hardy-Landau).  In the circle problem the error term is
    provably LARGE because r(n) spikes on numbers with many representations.
    The analogue here: does a single configuration serve many primes at once,
    and are those the flat/on-the-ray ones?  Measured with a SIZE-MATCHED
    control, since bigger norms trivially have more prime factors.
    PRE-REGISTERED: flat configurations carry an excess of distinct primes,
    which would be an explicit mechanism for cross-prime correlation -- the
    Omega-side resonance, and a lower-bound mechanism the prize needs
    two-sidedly.
"""
import math

import numpy as np


# ------------------------------------------------------------------ panel A
def panel_A():
    print("=" * 110)
    print("(A) WHICH CLASSICAL COUNTING THEORY IS OURS -- and how many bits of"
          " relative accuracy does each buy?")
    print("=" * 110)
    print("  The binding boundary is prod_t x_t = p, which is asymptotically"
          " FLAT in the coordinate directions.  Flat directions")
    print("  are the divisor problem's signature, not the circle problem's:"
          " at m = 2, {x1 x2 <= T} IS Dirichlet's divisor region.")
    print("  CORRECTION to INFLATED_CONE sec.5, which named this the Gauss"
          " circle problem: the sphere half is Gauss circle, but")
    print("  the BINDING half -- the one panel E showed the carriers sit"
          " against -- is PILTZ / LANDAU.\n")
    scales = [("census (N = 16)", 8, math.log2(614656)),
              ("prize point", 2 ** 20, 5.24e6)]
    print(f"    {'scale':>16} {'d = m':>9} {'log2 x':>11} |"
          f" {'Gauss circle':>13} {'Landau ideals':>14} {'Piltz valid?':>28}")
    for tag, d, lgx in scales:
        # Gauss circle, ball, d >= 5 (sharp): N(R) = c R^d + Theta(R^{d-2}),
        # relative error R^{-2}; R = sqrt(d) in lattice units for {+-1}^d.
        gauss_bits = math.log2(d)                       # = 2 log2 sqrt(d)
        # Landau: #ideals of norm <= x = rho x + O(x^{1 - 2/(d+1)}),
        # relative error x^{-2/(d+1)}.
        landau_bits = (2.0 / (d + 1)) * lgx
        # Piltz D_k(x) ~ x P_{k-1}(log x) needs k = o(log x / log log x).
        lnx = lgx * math.log(2)
        crit = lnx / math.log(lnx)
        print(f"    {tag:>16} {d:>9,} {lgx:>11,.0f} |"
              f" {gauss_bits:>10.1f} bits {landau_bits:>11.1f} bits"
              f" {f'k = {d:,} vs limit {crit:,.0f}':>28}")
    print("\n  REQUIRED: 128 bits (eps* = 2^-128).  Best classical exponent at"
          " the prize point: 20 bits (Gauss circle, applied")
    print("  optimistically to a body that is not a ball) and 10 bits"
          " (Landau).  Short by 108 and 118 bits respectively.")
    print("  Piltz is not merely weak, it is INAPPLICABLE: its asymptotic needs"
          " k = o(log x / log log x) and we sit ABOVE that")
    print("  line at BOTH scales -- by 1.6x at the census and 4.4x at the"
          " prize.  That the two scales are on the same side of")
    print("  the line is the one piece of good news here: the census is"
          " regime-faithful to the prize for this question.")
    print("\n  The shape of the wall, in one line: every classical counting"
          " theorem delivers relative accuracy vol^{-Theta(1/d)},")
    print("  and our instances have log(vol) = Theta(d), so vol^{-Theta(1/d)}"
          " = e^{-Theta(1)} -- a CONSTANT FACTOR, never a")
    print("  power saving.  The classical machinery is dimensionally exhausted"
          " before it starts.")


# ------------------------------------------------------------------ panel B
def logabsnorm(Wm, emb):
    v = Wm @ emb.T
    return np.log(np.maximum(np.abs(v), 1e-300)).sum(axis=1)


def panel_B():
    print("\n" + "=" * 110)
    print("(B) THE DISCRETE-VS-CONTINUOUS DISCREPANCY: sign patterns vs"
          " Gaussian coefficients, measured across dimension")
    print("=" * 110)
    print("  KS distance between the law of log|N(alpha_w)| for w in {+-1}^m"
          " (the lattice points) and for w uniform on the")
    print("  SAME SPHERE ||w|| = sqrt(m) (the volume).  Matching the radius is"
          " mandatory: an unconstrained Gaussian fluctuates")
    print("  in ||w|| by a relative sqrt(2/m), which alone shifts log|N| by"
          " Theta(sqrt(m)) and would swamp the discrepancy we")
    print("  are trying to measure.  With the radius matched this is exactly"
          " 'cube vertices vs sphere' at fixed radius, i.e.")
    print("  the accident body's own cross-section -- the honest analogue of"
          " |N(R) - vol| / vol.")
    rng = np.random.default_rng(20260813)
    print(f"    {'m':>5} {'samples':>10} {'KS distance':>13}"
          f" {'local slope':>12} {'KS * vol^{2/(d+1)}':>20}")
    ks_rows = []
    for m in (4, 8, 16, 32, 64, 128):
        ns = 400_000 if m <= 64 else 120_000
        N = 2 * m
        emb = np.array([[np.exp(2j * np.pi * (t * j) / N) for j in range(m)]
                        for t in range(1, N, 2)])
        a = logabsnorm(rng.integers(0, 2, (ns, m)).astype(float) * 2 - 1, emb)
        gs = rng.standard_normal((ns, m))
        gs *= math.sqrt(m) / np.linalg.norm(gs, axis=1, keepdims=True)
        b = logabsnorm(gs, emb)
        a.sort()
        b.sort()
        grid = np.linspace(min(a[0], b[0]), max(a[-1], b[-1]), 4000)
        ks = float(np.max(np.abs(np.searchsorted(a, grid) / ns
                                 - np.searchsorted(b, grid) / ns)))
        sl = (math.log(ks / ks_rows[-1][1]) / math.log(2.0)
              if ks_rows else float("nan"))
        ks_rows.append((m, ks))
        vol_corr = ks * 2.0 ** (m * 2.0 / (m + 1))
        print(f"    {m:>5} {ns:>10,} {ks:>13.5f} {sl:>12.2f}"
              f" {vol_corr:>20.3f}")
    slopes = [abs(math.log(ks_rows[i][1] / ks_rows[i - 1][1]) / math.log(2))
              for i in range(1, len(ks_rows))]
    best = max(slopes)
    print(f"\n  PRE-REGISTRATION (B) SAID Berry-Esseen, m^(-1/2).  The measured"
          f" decay is FASTER and not a clean power: local")
    print(f"  slopes run {min(slopes):.2f} to {best:.2f}.  The speed-up is"
          f" structural -- both the cube and the sphere have vanishing")
    print(f"  odd moments, so the leading Berry-Esseen term cancels and the"
          f" discrepancy starts at the next order.")
    print(f"  The 'KS * vol^(2/(d+1))' column is not flat, so the volume is NOT"
          f" the governing variable; the dimension is.")
    print(f"\n  Taking the MOST FAVOURABLE observed rate, m^(-{best:.2f}), and"
          f" extrapolating to m = 2^20 gives"
          f" {best * 20:.0f} bits of")
    print(f"  relative accuracy against the 128 required -- short by"
          f" {128 - best * 20:.0f} bits.  Same wall as panel A, different road,")
    print(f"  and the conclusion survives a factor-3 error in the exponent.")
    tail = 0.5 * (slopes[-1] + slopes[-2])
    print(f"  (The 39 bits is deliberately generous: the TAIL slopes, m = 64 and"
          f" 128, settle near -{tail:.2f}, which would give")
    print(f"  only {tail * 20:.0f} bits.  Either way the gap to 128 is the"
          f" headline.)")


# ------------------------------------------------------------------ panel C
def build16():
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


def omega_table(limit):
    spf = np.zeros(limit + 1, dtype=np.int64)
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == 0:
            spf[i * i::i] = np.where(spf[i * i::i] == 0, i, spf[i * i::i])
    om = np.zeros(limit + 1, dtype=np.int16)
    for v in range(2, limit + 1):
        n, c, last = v, 0, 0
        while n > 1:
            q = int(spf[n]) or n
            if q != last:
                c += 1
                last = q
            n //= q
        om[v] = c
    return om


def panel_C():
    print("\n" + "=" * 110)
    print("(C) THE OMEGA SIDE: does one configuration serve many primes,"
          " and are those the flat ones?  (size-matched)")
    print("=" * 110)
    W, mult, norms, mag2 = build16()
    w2 = (W ** 2).sum(axis=1).astype(float)
    good = (norms > 0) & (w2 > 0)
    u = mag2[good] / w2[good][:, None]
    D = -np.log2(np.maximum(u, 1e-300)).sum(axis=1)
    Nv = norms[good]
    mu = mult[good].astype(float)
    om = omega_table(int(Nv.max()))
    w_omega = om[Nv].astype(float)          # distinct primes served by this w
    lg = np.log2(Nv.astype(float))

    # size-matched control: mean omega per fine log2-norm bin
    bins = np.clip((lg / 0.25).astype(int), 0, None)
    nb = bins.max() + 1
    tot = np.bincount(bins, weights=mu, minlength=nb)
    sm = np.bincount(bins, weights=mu * w_omega, minlength=nb)
    binmean = np.divide(sm, tot, out=np.zeros(nb), where=tot > 0)
    expected = binmean[bins]                # what omega "should" be at this size

    print(f"    {'deficit D':>16} {'weight':>14} {'mean log2|N|':>13}"
          f" {'mean omega':>11} {'size-matched exp.':>18} {'excess':>9}")
    edges = [0.0, 1e-9, 1.0, 2.0, 4.0, 8.0, 16.0, 1e9]
    labels = ["exactly on ray", "(0, 1]", "(1, 2]", "(2, 4]", "(4, 8]",
              "(8, 16]", "> 16"]
    for (lo, hi), lab in zip(zip(edges[:-1], edges[1:]), labels):
        sel = (D >= lo) & (D <= hi) if lo == 0.0 else (D > lo) & (D <= hi)
        if lo == 0.0:
            sel = D < 1e-9
        wsum = float(mu[sel].sum())
        if wsum == 0:
            continue
        obs = float((mu[sel] * w_omega[sel]).sum()) / wsum
        exp = float((mu[sel] * expected[sel]).sum()) / wsum
        print(f"    {lab:>16} {wsum:>14,.0f}"
              f" {float((mu[sel] * lg[sel]).sum()) / wsum:>13.2f}"
              f" {obs:>11.3f} {exp:>18.3f} {obs - exp:>+9.3f}")
    print("  'omega' = number of DISTINCT primes dividing N(alpha_w) = number"
          " of primes this one configuration serves.")
    print("  'size-matched exp.' removes the trivial effect that bigger norms"
          " have more prime factors: it is the mean omega")
    print("  over all catalogue members of the same log2|N| (0.25-bit bins).")

    # size-matched permutation null for the excess column
    rng = np.random.default_rng(5)
    order_bin = np.argsort(bins, kind="stable")
    sd_null = []
    sel_ray = D < 1e-9
    for _ in range(200):
        sh = w_omega.copy()
        idx = order_bin
        starts = np.searchsorted(bins[idx], np.arange(nb))
        ends = np.searchsorted(bins[idx], np.arange(nb), side="right")
        for a0, b0 in zip(starts, ends):
            if b0 - a0 > 1:
                blk = idx[a0:b0]
                sh[blk] = w_omega[rng.permutation(blk)]
        wsum = float(mu[sel_ray].sum())
        sd_null.append(float((mu[sel_ray] * sh[sel_ray]).sum()) / wsum
                       - float((mu[sel_ray] * expected[sel_ray]).sum()) / wsum)
    sd = float(np.std(sd_null))
    obs_ray = (float((mu[sel_ray] * w_omega[sel_ray]).sum())
               - float((mu[sel_ray] * expected[sel_ray]).sum())) / float(mu[sel_ray].sum())
    print(f"\n  size-matched permutation null for the ray bin (200 shuffles):"
          f" sd = {sd:.4f}, observed excess = {obs_ray:+.4f}"
          f"  ({obs_ray / sd:+.1f} sigma)")

    print(f"\n  the resonance ledger -- how concentrated is the service?"
          f"  (null = the same omegas reshuffled within size bins)")
    def ledger(vals):
        order = np.argsort(-vals)
        cw = np.cumsum(mu[order] * vals[order]) / float((mu * vals).sum())
        cm = np.cumsum(mu[order]) / float(mu.sum())
        return cm, cw
    cm, cw = ledger(w_omega)
    shuf = w_omega[rng.permutation(w_omega.size)]
    cm2, cw2 = ledger(shuf)
    for frac in (0.01, 0.05, 0.10, 0.25, 0.50):
        i = min(int(np.searchsorted(cm, frac)), cw.size - 1)
        j = min(int(np.searchsorted(cm2, frac)), cw2.size - 1)
        print(f"    top {100 * frac:>5.1f}% by omega carry {100 * cw[i]:>6.2f}%"
              f" of all prime-service     (null: {100 * cw2[j]:>6.2f}%)")
    print("  The null is a FULL reshuffle, so it retains the omega histogram and"
          " destroys any structure.  Observed vs null is the")
    print("  whole test: any excess over the diagonal that the null reproduces"
          " is pure dispersion of omega, not resonance.")

    print("\n  VERDICT ON (C): the pre-registered Hardy-Landau resonance is"
          " ABSENT, and the pre-registration was backwards.")
    print("  The exactly-on-ray atom is a LOW-RADIUS object (mean log2|N| ="
          " 6.93 against 13.01 just off the ray): the flat")
    print("  ternary vectors are the near-monomial ones, whose norms are tiny."
          "  They therefore serve FEWER primes than")
    print("  size-matched typical, not more.  This RETRACTS the causal clause"
          " in INFLATED_CONE sec.2, which called the ray atom")
    print("  'the geometric source of the accident excess'.  The atom is real"
          " and the flatness excess is real, but the atom is")
    print("  not where the accidents come from.  What is left as a candidate is"
          " the NEAR-ray band at large radius -- the (0,1]")
    print("  row, the only one with a positive excess and the largest mean norm"
          " in the table.")


def main():
    panel_A()
    panel_B()
    panel_C()


if __name__ == "__main__":
    main()
