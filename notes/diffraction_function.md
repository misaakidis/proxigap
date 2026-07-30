# The diffraction function of the code crystal

Orchestrator derivation (user-requested, 2026-07-30): one exact
function on the whole crystal exhibiting the diffraction band case, the
ultrametric layer, and the information representation. All ingredients
banked; two small pieces left for the formalizer (#158). Adjudication
of any over-claim: reasoner, next round.

## Setup

(G,R,H) as in CodeCrystal.lean: G finite abelian, H ≤ G, band R ⊆ Ĝ,
admissibility R ∩ H^⊥ = ∅. Configuration c: G → {0,1}, t points,
ĉ(χ) = Σ_y c(y)χ(y) ∈ ℤ[ζ] — exact.

## The function

  D_c(χ) = |ĉ(χ)|² = ĉ(χ)·ĉ(χ̄)   (real cyclotomic INTEGER values)

One function on Ĝ. No floats anywhere.

## Theorem A — Bragg support (the crystal case)

If c = Σ_{s∈S} 1_{H+s} (S = the information word in a transversal ≅
G/H), then by subgroup_char_sum (banked, machine-checked):

  ĉ(χ) = (Σ_{h∈H} χ(h)) · Ŝ(χ) = |H|·Ŝ(χ) on H^⊥, 0 off H^⊥,

hence D_c(χ) = |H|²·|Ŝ(χ)|² on H^⊥ and 0 elsewhere. Bragg peaks
exactly on the annihilator; peak weights = the DFT intensity of the
MESSAGE (H^⊥ ≅ dual of G/H). THE CRYSTAL DIFFRACTS ITS OWN INFORMATION
WORD — the information representation is not appended to the function,
it EQUALS the peak values.

COROLLARY (the dark band): admissibility ⟹ D_c ≡ 0 on R. This is
bandSilent_of_admissible verbatim (machine-checked, CodeCrystal.lean).

## Theorem B — the ultrametric layer (powder diffraction)

D_c is Galois-equivariant (D_c(χ^σ) = D_c(χ)^σ), so the orbit sum

  P_c(l) = Σ_{shell(χ)=l} D_c(χ)   (l = 0..12 at the census instances)

is Galois-invariant, hence a RATIONAL INTEGER — an exact function on
the 13-shell ultrametric ball tree. P_c aggregates the banked rowEnergy
(rowEnergy_coprime: = 2t per coprime row); its total is pinned by
Parseval (Σ_χ D_c(χ) = n·t, plus t² at the trivial character bookkept
per convention); the fold telescopes it exactly (R94's level-energy
identity). GALOIS AVERAGING IS POWDER AVERAGING: P_c is the
crystallographer's orientation-averaged pattern, and it is the radial/
place-2/solved layer.

## Theorem C — the same function exhibits the wall

P_c does NOT determine D_c: R92's exact witnesses give configurations
with IDENTICAL powder patterns and |sepRes| differing by a factor 49
(n=8, profile [6,2,2,0]). Same powder, different single-crystal phases.
So in one object:

  - admissible crystal ⟹ dark band       [PROVEN, Theorem A]
  - harith = the CONVERSE: dark band (+ correct occupancy) ⟹ crystal
  - i.e. THE EXTINCTION RULES HAVE NO FALSE POSITIVES — no
    diffuse-scattering configuration fakes the dark band
  - the free data = the Galois phases = the single-crystal information
    the powder average destroys = the lateral axis = the phase problem.

harith is the crystal's PHASE PROBLEM: the intensity data the checks
see (band values, powder pattern) leave the phases free, and the open
question is whether phase freedom ever assembles an impostor. This
composes with: R91 (no angles at place 2 — the phases are archimedean
data), R92 (radial data misses them, THM), R94 (the log layer above
Parseval), capstone #5 (checks cannot certify no-false-positives).

## Status of the pieces

- subgroup_char_sum, bandSilent_of_admissible: machine-checked (banked).
- Theorem A's Bragg factorization + Theorem B's powder rationality:
  small Lean extensions — formalizer task #158.
- Theorem C: assembled from R92's THM + banked witnesses; no new claim.
- Over-claim check for the reasoner: "harith = phase problem" is a
  NAMING of banked content (the lateral axis in crystallographic
  vocabulary), not a new reduction; the crystallographic phase-problem
  literature (phase retrieval, Patterson methods) is a VOCAB/CONTENT
  question for a future scan if wanted.
