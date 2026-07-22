# Representing a hidden periodic function; what its crystal is

*2026-07-22, orchestrator. Follows shor_in_crystal_form.md. User: how to represent a
hidden periodic function, and what is its crystal? EXACT (Dirac comb + Poisson summation +
hidden-subgroup are all standard). Tags per admissibility rule.*

## The representation
f(x) = a^x mod N, period r = ord_N(a). To represent it as a crystal:
1. EVALUATION SUPERPOSITION: build sum_x |x>|a^x mod N> over x in {0..2^k-1}.
2. MEASURE THE VALUE REGISTER: the first register collapses to the pre-image of one
   value = an arithmetic progression x_0, x_0+r, x_0+2r, ... = a DIRAC COMB (periodic
   train of impulses) supported on the COSET x_0 + rZ.
So the hidden periodic function is REPRESENTED as a Dirac comb over a coset of the hidden
subgroup rZ. Classically you cannot HOLD this comb (exponential support); quantumly it is
polynomial qubits — that gap is the whole quantum advantage.

## Its crystal [EXACT]
THE CRYSTAL IS THE DIRAC COMB of period r — Sha_r(x) = sum_n delta(x - nr) — the canonical
model of a 1-D ideal crystal (a perfect periodic lattice of scatterers). Three equivalent
faces:
- REAL-SPACE LATTICE: the hidden subgroup rZ ⊂ Z (shifted by x_0). Finding the crystal =
  finding rZ = the Hidden Subgroup Problem. r is the lattice constant.
- MOTIF / UNIT-CELL CONTENTS: the r values a^0..a^{r-1} = the cyclic orbit <a> ⊂ Z_N^* (an
  r-element multiplicative crystal). The function IS the homomorphism Z -> Z_N^* with
  kernel rZ and image <a>.
- RECIPROCAL LATTICE: the QFT/diffraction of Sha_r is (1/r) Sha_{1/r} — a comb with
  spacing 1/r. This is POISSON SUMMATION: periodization in real space <=> sampling at 1/r
  in frequency space. Bragg peaks at multiples of 1/r reveal r. Crystal<->reciprocal
  duality IS why diffraction finds the period.

ONE LINE: the hidden periodic function is a DIRAC COMB (period r) = a hidden sublattice rZ
with motif <a>; you represent it as an evaluation superposition collapsed to that comb, and
diffraction (QFT) reads its reciprocal comb (spacing 1/r) to expose r.

## Contrast with OUR crystal mu_n [GROUNDED]
Same species (a cyclic group / 1-D lattice), opposite epistemics + opposite representability:
- mu_n: KNOWN order n (chosen, 2-power-smooth), EXPLICITLY representable (poly-size list of
  roots of unity). We never diffract to FIND the period — we use the fold (known
  factorization of n). Our comb's spacing is public.
- rZ / <a>: UNKNOWN order r, representable ONLY as a quantum superposition (exp support).
  Diffraction is REQUIRED to find the hidden lattice constant.
So "hidden periodic crystal" = our own crystal with (a) its lattice constant made secret and
(b) its representation forced into superposition because the domain is exponential. The
order-knowledge toggle (squaring trinity) is exactly "is the comb's spacing public?".

## Honest fence
Dirac comb = crystal, Poisson summation = reciprocal duality, HSP = finding the sublattice:
all EXACT/standard. The only non-classical ingredient is representing the exponential comb
in poly qubits (superposition) — the substrate, per can_we_do_shor.md. Our machine holds
explicit polynomial combs and needs none of it.
