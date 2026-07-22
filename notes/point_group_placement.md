# Placing the information crystal in the canonical point-group classification

*2026-07-22, orchestrator, from the Wikipedia crystallographic-point-group article (user-
directed) read this session. Physics-wins naming: Schoenflies / Hermann-Mauguin adopted
for all Appendix B symmetry talk. Tags [EXACT]/[SUGGESTIVE].*

## 1. Canonical facts adopted [VERIFIED at source]

32 crystallographic point groups in 3D across 7 crystal systems; 11 centrosymmetric
(Laue) classes; 21 non-centrosymmetric, of which 20 are piezoelectric — the exception is
432, non-centrosymmetric yet non-piezoelectric. Crystallographic restriction theorem:
Euclidean lattices admit only 1-, 2-, 3-, 4-, 6-fold rotations. (The workflow's D11
"20-of-21" is now anchored; and 432 is the standing warning that "no inversion => piezo"
is not exact — our selection-rule prose must keep that care.)

## 2. The point group of our crystals [EXACT, with a G3 refinement]

Embed mu_n as the regular n-gon. Dilations x -> lambda*x are the rotations: the base
crystal's point group is the CYCLIC class C_n (Schoenflies), n = 2^k. Two consequences:
- In 2D, inversion IS the half-turn: -1 = rotation by n/2, an element of C_n whenever n
  is even. So "centrosymmetric because -1 in mu_n" reads canonically: the antipode C_2
  sits INSIDE the rotation class for every 2-power n — centrosymmetry for free, without
  any mirror. Mixed-radix/odd-part domains (cube-triple cosets) can lack the antipode:
  non-centrosymmetric classes, the piezoelectric branch. [EXACT]
- The mirror x -> x^{-1} (conjugation) is NOT in the base group; it arrives only with
  the quadratic twist: the circle crystal's class is DIHEDRAL D_n. The f=2 twist ADDS
  the mirror — Circle STARKs are literally the dihedral upgrade of our cyclic class.
  [EXACT, matches circle_ecfft_domains.md's "G3 enlarged"]

## 3. The restriction theorem: information crystals are FORBIDDEN objects [the punchline]

Physical crystals cap at 6-fold rotational symmetry — the restriction theorem. Our
crystals carry 2^k-fold symmetry, k up to 27+: forbidden for any Euclidean lattice in
any physical dimension 2 or 3. The nearest physical kin are QUASICRYSTALS, which smuggle
forbidden orders (5, 8, 10, 12) into matter as projections of higher-dimensional
lattices. Information crystals evade the restriction absolutely, because their ambient
space is F_p, not R^3 — arithmetic imposes no restriction theorem; symmetry order is
bounded only by p-1. And the forbidden symmetry IS the computational power: the C_{2^k}
rotation group is the FFT. Matter caps at 6; information does not. Every physical
demonstrator (the bench) can therefore only display PROJECTIONS of the crystal — the
quasicrystal's trick, run in reverse. [EXACT theorem contrast; "projection" reading
SUGGESTIVE]

## 4. Naming policy consequence

Appendix B symmetry entries use canonical class symbols: base crystal = C_{2^k}
(cyclic, centrosymmetric-in-2D); circle crystal = D_{2^k} (dihedral); piezoelectric
branch = the antipode-free mixed-radix classes; the 432 caveat quoted wherever the
selection rule is stated.
