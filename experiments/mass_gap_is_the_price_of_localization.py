#!/usr/bin/env python3
"""The model's internal mass gap: what it is, its mechanism, and where it collapses.

QUESTION ASKED: how does the model explain that quantum particles have positive mass
while classical waves travel at c?

FENCE FIRST.  R101 explicitly REFUSED identifying harith with the Yang-Mills mass gap
-- "same shape, DIFFERENT MECHANISM ... neither prize helps the other instrumentally"
(banked in ASSEMBLED.MODEL.IS.A.SOUND.DICTIONARY.WITH.A.TWO.OF.SIX.CENTRE, C6).
Nothing here resurrects that identification; the results below SUPPORT the refusal by
exhibiting the model's mechanism explicitly, and it is a coding-theoretic rigidity
theorem, not confinement.  "Mass gap" below means one internal quantity and nothing
more:  GAP(n,q) := min { H(M) : H(M) > 0 },  H(M) = sum_{r=1}^{q} |p_r(M)|^2.

THE ANSWER, in the two-axis language.

  CLASSICAL WAVE = RADIAL.  The fold moves one shell per tick, which is the maximal
  propagation rate -- the banked "light cones are balls", "causal order is the
  divisibility order".  On the crystal it costs nothing: H = 0, and the fold is
  norm-preserving there (univ/Completeness.foldT_l2Sq_eq_iff_mem_depthSector_one).
  So the massless wave is a SPREAD object moving radially, free of charge.

  PARTICLE = ANGULAR LOCALIZATION, AND IT COSTS q.  To be dark you must be a FULL
  BLOCK: support >= d0(q) > q (Vanishing.Ew_block_eq_zero for existence,
  Crystal.lean's rigidity for the converse in char 0).  Anything more localized than a
  block MUST appear in the band.  And a single point appears in all q rows with unit
  modulus each, since |x| = 1 on mu_n, so

        H({x}) = q      exactly, for every point x and every q.

  MASS IS THEREFORE THE ENERGETIC PRICE OF LOCALIZATION, and the gap is enforced by
  block-rigidity -- which is this model's uncertainty principle
  (Domain/SelfDual.card_blockSupport_mul_card_fourierSupport: |supp| * |supp Fourier|
  = n, so frequency-invisibility forces position-spread).  The wave is spread hence
  dark hence free; the particle is localized hence bright hence massive.

THE TWIST, and it is the interesting half.  That story makes the LIGHTEST thing a
particle only when q is large relative to n.  Exhaustively at n = 8, 16:

    large q/n : GAP = q, attained by single POINTS and by their COMPLEMENTS (holes),
                which carry equal energy because E_w(M^c) = -E_w(M) (Duality) -- a
                particle/antiparticle pair of equal mass, for free.
    small q/n : GAP << q, and it is attained by EXTENDED NEAR-DARK configurations of
                support 5-15, not by points.  THE GAS IS LIGHTER THAN ANY PARTICLE.

At n = 16, q = 2 the gap is 0.110 against a single-point mass of 2 -- a factor 18.
The prize sits at q/n ~ 2^-8, deep in the small-q regime, so THERE THE LIGHTEST
EXCITATION IS NOT A PARTICLE AT ALL.  Bounding GAP(n,q) below as n grows at fixed q/n
is a harith-SHAPED problem and is left open here; per R101 it is not identified with
harith, still less with Yang-Mills.  The corpus's own scan already flagged the
structural parallel -- "the lattice-proven/continuum-open structure ... parallel to our
small-n-computable/prize-open shape" (notes/axiomatic_qft_scan.md sec 4d) -- and
structural parallel is all it is.
"""

import numpy as np


def d0(q):
    """Least 2-power exceeding q."""
    d = 1
    while d <= q:
        d *= 2
    return d


def energy(idx, pts, q):
    return sum(abs(sum(pts[i] ** r for i in idx)) ** 2 for r in range(1, q + 1))


def scan(n, qs):
    pts = np.exp(2j * np.pi / n) ** np.arange(n)
    print(f"\nn = {n}   (exhaustive over all {2**n} configurations)")
    print(f"   {'q':>3} {'d0(q)':>6} {'GAP':>10} {'mass of a point':>16} {'GAP==q':>7}"
          f" {'|argmin|':>9} {'min dark support':>17}")
    for q in qs:
        rows = []
        for mask in range(1, 1 << n):
            idx = [i for i in range(n) if mask >> i & 1]
            rows.append((energy(idx, pts, q), len(idx)))
        dark = [t for h, t in rows if h < 1e-9]
        live = sorted([(h, t) for h, t in rows if h >= 1e-9])
        gap, argsz = live[0]
        pt = energy([0], pts, q)
        print(f"   {q:>3} {d0(q):>6} {gap:>10.4f} {pt:>16.4f} {str(abs(gap-q)<1e-9):>7}"
              f" {argsz:>9} {min(dark):>17}")
        assert abs(pt - q) < 1e-9, "a single point must have energy exactly q"
        assert min(dark) >= d0(q), "a dark configuration must fill at least one block"


if __name__ == "__main__":
    print(__doc__.split("THE TWIST")[0].strip()[:0] or "", end="")
    print("MASS GAP = min energy over non-dark configurations")
    print("two invariants asserted at every row: H({x}) = q, and dark => support >= d0(q)")
    scan(8, (2, 3, 5, 7))
    scan(16, (2, 3, 5, 7))
    print("\n=> gap == q exactly when q is large relative to n; otherwise the gap is")
    print("   attained by EXTENDED near-dark configurations (the gas), which are")
    print("   LIGHTER than any particle. The prize regime q/n ~ 2^-8 is the latter.")
