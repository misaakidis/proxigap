# Rethink of recent directions + ranked ideas

*2026-07-22, orchestrator. High-level synthesis after the optics/materials/tensor arc and
the re-anchoring. Honest, ranked; the point is to separate the ideas worth real work from
the ones that were only beautiful framing.*

## What the recent arc actually taught (the meta-lesson)
The materials/physics/optics exploration was GENERATIVE but kept needing correction
(supersolid, photorefractive, only-math-certifies, time-crystal, instant-LLM, the 2^k pun,
"we built a graphene processor", "holographic machine"). The ALGEBRAIC core never needed
correcting. Net: the contribution is the SOUNDNESS MATH; everything physical is analogy/
demonstration. The exploration's real yield is (a) a few EXACT bridges, (b) two genuine
open syntheses, (c) a disciplined analogy ledger, (d) clarified SCOPE (paper vs sequel).

## RANKED IDEAS

### 1. [STRONG, ours, grounded] Elevate f = ord_n(p) (THE ROOT / residue degree) to the ORGANIZING QUANTITY
Everything real threads through the residue degree f = ord_n(p): the list-decoding gain and
the "missing log n" (delineation); deployment (FFT-friendly <=> f=1 <=> complete splitting
<=> n|p-1); AND the exact cross-field bridges (Kyber = incomplete NTT = f=2; Circle STARKs =
f=2 conjugation twist). Idea: make f = ord_n(p) the spine of the paper's structural story —
one quantity governs the theorem, the deployment, and where our codes appear in other
fields. This is honest (all grounded) and gives Part I a single organizing thread.

### 2. [OPEN, real MATH] Re-derive/strengthen the proximity-gap bounds via the perfect-tensor structure
"Our codes ARE perfect tensors" (MDS=perfect-tensor, exact). Perfect-tensor / AME machinery
(tensor networks, holographic codes) has its own distance/entanglement theory. Idea: can the
list-decoding / proximity-gap bounds (Lambda_max) be RE-DERIVED or TIGHTENED using the
tensor-network structure of RS-as-perfect-tensors? If yes, a genuine new proof route (not
analogy) borrowing holographic-code math for classical list decoding. First step: express
Lambda_max in perfect-tensor language and check against a known bound.

### 3. [OPEN, genuine synthesis] Verified APPROXIMATE computation (the compute-certify hybrid, made concrete)
The honest open question: certify an APPROXIMATE computation (optical/analog matmul to
tolerance eps) with an EXACT F_p proof of a QUANTIZED version. Soundness statement for
approximate/quantized compute (Freivalds over F_p of the quantization). Novelty: verified
ANALOG/optical ML inference — light computes fast, crystal certifies the quantized result.
This is where the whole optics thread and our machine genuinely meet. First step: state the
soundness theorem for "C is within eps of A*B" via a random F_p projection of the fixed-point
quantization.

### 4. [GROUNDED, deployable, modest-novel] The exceptional-prime SETUP-INSPECTION as a protocol
We have the resultant discriminator (predictive 5/5), the disguise ceiling, and
nothing-up-my-sleeve provenance (mining study). Idea: package "how to certify your STARK
field carries no planted defect" as a concrete deployable protocol (provenance + ceiling
gate + discriminator, O(1) cost). A small, real, actionable contribution to STARK field
hygiene — grounded, honest, and nobody has it as a named check.

### 5. [META, valuable] Lock the SCOPE the exploration clarified
PAPER = the soundness math (proximity gaps past Johnson, C1, the two artifacts) + the EXACT
bridges (Kyber f=2, AME/MDS/RS perfect tensors) + a tagged analogy ledger (Appendix B).
SEQUEL = "The crystallic machine / a materials science of information" (the Neumann table,
the machine, optics, the whole physics frame), clearly separated. The recent arc's real
service was mapping exactly what belongs where. Decide and freeze this.

### Flagged (framing/pending, not top-tier)
6. [framing] Melting curve = the code's BIRTHDAY BOUND; the proximity GAP = the onset is
   SHARP (a phase transition, stronger than a generic birthday bound). A communication hook
   linking our headline to crypto's most familiar number; needs the sharpness stated
   rigorously to be more than a slogan.
7. [pending, Appendix grade] Neumann-table-for-computing as the Nye x Beyond-Silicon
   composition (agent checking novelty + the invariant-subspace character formula).
8. [candidate] The residual-entropy (Pauling ice) reading of list size — a reformulation to
   test, possibly numerology (flagged in implications note).

## The 3 I would actually pursue
1 (f=ord_n(p) as the spine) — costs nothing, strengthens the paper now.
3 (verified approximate computation) — the one genuinely new synthesis that is ours + open.
4 (setup-inspection protocol) — small, real, deployable, honest.
Everything else is exposition, analogy, or sequel.

### Added 2026-07-23 (ratified by the user), sequel ledger:
9. [OPEN, well-posed, ours-to-ask] Does f = ord_n(p) govern transversal-T availability
   (CSS-T / triorthogonality weight-divisibility conditions) for CSS codes built from
   evaluation codes on μ_n? Rationale: the cyclic-code divisibility theory (McEliece,
   Discrete Math. 3, 1972: weights divisible by p^{λ−1}) is computed via Gauss sums whose
   valuations Stickelberger gives as base-p digit sums, and its combinatorics is organized
   by the p-Frobenius orbits mod n — the same ⟨p⟩-orbit data f summarizes. If yes, one
   arithmetic invariant (f) would control both the list-decoding gain (delineation THM)
   and magic-gate availability on the same domain. Sequel-grade; no answer claimed. Full
   derivation context: heterogeneous_holographic_vs_our_crystals.md §3. (Collision guard:
   the divisibility theory's "cyclotomic cosets" = q-Frobenius orbits, NOT our
   μ_{d₀}-cosets.)
