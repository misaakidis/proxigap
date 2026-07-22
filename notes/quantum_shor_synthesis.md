# The crystallic machine and Shor: one synthesis (paper quantum section)

*2026-07-22, orchestrator. Consolidates can_we_do_shor.md, shor_in_crystal_form.md,
hidden_periodic_crystal.md, encryption_and_factorization.md, and the squaring trinity
(implications note) into one paper-ready story. Tags per admissibility rule.*

## The thesis (one paragraph)
The crystallic machine and Shor's algorithm build the SAME kind of crystal (a 1-D cyclic
lattice / Dirac comb) and read it the SAME way (diffraction = the Fourier/number-theoretic
transform). They differ in exactly two respects: (1) our lattice constant is PUBLIC and
chosen; Shor's is a HIDDEN secret to be found; (2) our crystal is polynomial-size and
classically explicit; Shor's is exponential and holdable only as a quantum superposition.
The machine's post-quantum security is precisely that it HIDES NO lattice constant for
Shor to diffract: Shor finds hidden periods, and ours is printed on the box.

## The three exact identities [EXACT]
1. NTT = QFT: both are the DFT on a cyclic group; ours classical/exact over F_p, Shor's
   quantum over C. Same transform.
2. Diffraction = Fourier: a periodic structure's diffraction pattern IS its Fourier
   transform (Fraunhofer/X-ray); the reciprocal comb (spacing 1/r) exposes the period r.
   Both our verifier and Shor "diffract" — read Bragg peaks / character coefficients.
3. Hidden periodic function = Dirac comb = hidden sublattice rZ with motif <a>; a 1-D
   line group; only genuine physical property = diffraction (a grating of spacing r).

## The order-knowledge axis (the squaring/exponentiation thread) [GROUNDED framing]
The role of the GROUP ORDER's epistemic status organizes the whole picture:
- KNOWN smooth order (n | p-1, factored into 2s): squaring x->x^2 is the FOLD — it halves
  the domain, compresses SPACE, and is fast because the order lets you shortcut. Our
  machine.
- UNKNOWN order (RSA/class group): iterated squaring g->g^{2^t} cannot be shortcut (that
  needs the order = the factorization) => it METERS TIME. The VDF.
- Shor FINDS the unknown order by diffraction => it BREAKS the unknown-order assumption.
  [VERIFY-AT-SUBMISSION: Shor's order-finding breaks RSA-group VDFs; and quantum HSP /
  Hallgren break CLASS-GROUP unknown-order assumptions too — confirm the class-group case
  at source before asserting in the paper.]
So one endomorphism (squaring) + the order's epistemic status spans: fast fold (known),
slow delay (unknown-classical), broken delay (unknown-quantum). Honest tag: an organizing
FRAMING, not a single theorem; the fold is one squaring, the VDF is iterated — the shared
content is squaring + the decisive role of order-knowledge.

## What this gives the paper
- The quantum section states the Shor relationship in the paper's OWN vocabulary: same
  crystal, same diffraction, opposite epistemics; PQ security = no hidden lattice constant.
- The "same sword, no secret to cut, no quantum arm" line (can_we_do_shor.md).
- The outlook can note the order-knowledge axis linking fold / VDF / Shor (with the
  class-group caveat verified).
- Honest scope preserved: the model and transform are standard; the machine's novelty is
  the smooth-domain SOUNDNESS math (Part I), not the transform it shares with Shor.
