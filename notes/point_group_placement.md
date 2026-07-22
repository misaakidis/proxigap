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

## 3. The restriction-theorem analogy: information crystals as "forbidden" objects [the punchline — DEMOTED to analogy]

**[CORRECTED per CORRECTION_only_math_certifies.md]** The heading's old claim, "information
crystals are FORBIDDEN objects," and its use as the anchor for "the machine is necessarily
informational," are a PUN and are demoted here to an analogy. The crystallographic restriction
theorem governs the *spatial* rotational symmetry compatible with a *periodic Euclidean
lattice* (translational symmetry). The 2^k our machine needs is the *algebraic* order of a
root of unity in F_p — it exists iff 2^k | p−1, i.e. **v₂(p−1) ≥ k** (a 2-power-smooth /
FFT-friendly prime). These are unrelated objects: μ_n is a set of field elements, not a
periodic spatial lattice, so no restriction theorem bears on it, and there is nothing
"forbidden" about it. The honest statement is v₂(p−1) ≥ k, never the spatial-restriction pun.

The analogy, kept for pedagogy: embedding μ_n as a regular n-gon in the complex picture gives
it point group C_n, and physical crystals cap at 6-fold rotational symmetry (the restriction
theorem), whereas the *arithmetic* "order" here runs to k = 27+ (BabyBear: v₂(p−1) = 27). The
nearest physical kin one can point to are QUASICRYSTALS, which carry 5/8/10/12-fold orders in
matter as projections of higher-dimensional lattices. The parallel — "physical order caps at
6, arithmetic order does not, and the C_{2^k} representation is the FFT" — is evocative and
true *as an isomorphism of the multiplicative group μ_n ≅ Z/2^k with the FFT*, but it is NOT a
theorem that anything is forbidden to matter: the NTT is computed mod p on ordinary silicon,
and no physical crystal-symmetry fact constrains whether the machine is realizable. Every
physical demonstrator (the bench) displays only PROJECTIONS of the *complex-plane picture* of
the crystal — pedagogy, not a physical impossibility. [analogy; "forbidden/projection" reading
SUGGESTIVE, not EXACT]

## 4. Naming policy consequence

Appendix B symmetry entries use canonical class symbols: base crystal = C_{2^k}
(cyclic, centrosymmetric-in-2D); circle crystal = D_{2^k} (dihedral); piezoelectric
branch = the antipode-free mixed-radix classes; the 432 caveat quoted wherever the
selection rule is stated.

## Addendum (dialogue): class 432 — the non-centrosymmetric non-piezoelectric

432 (Schoenflies O) = the pure rotation group of the cube/octahedron, order 24, chiral
(no inversion, no mirrors, no improper operations at all). Why piezoelectricity still
vanishes [textbook group theory]: the piezo tensor lives in (polar vector) x (symmetric
strain). In O the polar vector transforms as T1 while symmetric strain decomposes as
A1+E+T2; the products T1xA1, T1xE, T1xT2 contain NO invariant A1 component — zero
independent piezo constants. The rep mismatch does what inversion does elsewhere.
Contrast 23 (T) and -43m (Td, e.g. GaAs): same cubic family, also inversionless, but
their rep structure leaves exactly one invariant (d14) — both ARE piezoelectric. And 432
remains chiral and optically active: it responds to light's handedness but not to squeeze.

Lessons for the corpus:
1. AUDIT RULE: absence of the antipode is NECESSARY, not SUFFICIENT, for odd response.
   The corpus claim "genuine piezoelectricity only on mixed-radix cube-triples" must be
   checked by the FULL invariant computation (Neumann properly: decompose the response
   tensor under the ENTIRE symmetry group of the domain), not by the inversion test
   alone — a cube-triple domain might carry other symmetries that annihilate the odd
   channel on their own. Flagged as a required check before the selection-rule prose is
   finalized. [ACTION for paper/sequel]
2. SECURITY READING: a channel can be closed by the COMBINATION of symmetries none of
   which individually forbids it — and an auditor testing only for the standard
   protective symmetry (the center) will wrongly report the channel open. Protection
   assembled from pure rotations alone = defense in depth by group composition.
3. The rarity note: 432 materials are uncommon (beta-Mn the standard example) — the
   class is a thin exceptional stratum, our "exceptional object" pattern appearing in
   the classification itself.
