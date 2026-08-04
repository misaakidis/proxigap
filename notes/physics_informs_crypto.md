# How the instrument arsenal informs cryptography — and whether
# sporadics-from-the-configuration means "not safe anyway"

Orchestrator note (2026-08-04, user: "how do hamiltonians,
harmonics, signal processing, crystallography, spectrography,
quantum computing inform cryptography? can we claim that the
sporadics come directly from the configuration and therefore are
not safe anyway?"). Companion to the two invention briefs; feeds
R185 (after R183, so the invention verdicts exist first). [OK] =
own-knowledge until scanned. Not banked.

## 1. Six informants, each an attack class or a security mechanism

1. HAMILTONIANS → VERIFICATION IS ENERGY MEASUREMENT. The model's
   H is diagonal (R119/R124: Q diagonal, no kinetic term), so
   checking = measuring energy; the queued syndrome-probe audit is
   literally an energy audit of the verifier. The attack-side
   import: ANNEALING/adiabatic search for collisions meets the
   banked condensation structure (R85: harith IS condensation) —
   the same barrier that kills our second-moment proof route is
   the landscape an annealer must cross. "Security from
   condensation" is a HEURISTIC, not a theorem — price it as
   such; but the alignment (prover's wall = attacker's landscape)
   is a real structural observation to adjudicate.
2. HARMONICS + SIGNAL PROCESSING → THE PRONY BOUNDARY (the
   section's centerpiece). A t-sparse signal is uniquely
   recoverable from 2t consecutive spectral samples
   (Prony/matrix-pencil [OK]; the super-resolution/Prony scan,
   task #65's note, EXISTS — consult it). So if q ≥ 2t the band
   syndromes uniquely decode: NO collisions, the proximity hash
   is injective on weight-t configurations BY CLASSICAL THEOREM.
   Sporadics can exist only BELOW the threshold, q < 2t:
   **the sporadic sector is the sub-Nyquist / super-resolution-
   failure regime, and harith is a statement about exactly the
   regime where classical recovery provably fails.** The hash's
   parameter dial has a sharp classical boundary; the conjecture
   governs the far side of it.
3. CRYSTALLOGRAPHY → THE PHASE PROBLEM AS ATTACK TEMPLATE. R98/
   R99 banked the phase-problem naming and the Sayre adjudication
   (consult, don't restate): intensity-only data loses phases,
   and direct methods recover them by EXPLOITING SPARSITY — the
   exact template for attacks on any commitment that leaks
   intensities. Import: what a commitment may reveal of the
   spectrum's magnitudes is bounded by the direct-methods
   machinery; the powder≠decoherence fence travels.
4. SPECTROGRAPHY → SIDE CHANNELS. A spectral leak reveals SHELL
   OCCUPANCY — and the shell partition is a significance ordering
   (the graded-significance coding of invention round one), so
   spectral side channels leak exactly the most significant
   content first. The instrument suite's own readouts double as
   the attacker's observables; adjudicate as a design constraint.
5. QUANTUM COMPUTING → THE DIVISION SHARPENS TO A POINT. Shor is
   period-finding via the QFT, and the QFT over ℤ/2^v IS the
   crystal's own transform — the fold tower is the radix-2
   structure of that circuit [OK]. So: **the crystal's own
   transform is the quantum weapon that kills the interior's
   secrets (DLOG, factoring — the Frobenius-freedom family),
   while the cusp survives because transparency was never a
   secret: hash/FRI primitives are the post-quantum family
   [OK].** Consult R35's banked Shor round first. HONEST TENSION,
   stated: the misfit registry carries scalable-QC as a soft
   future switch (the model soft-doubts what deployed crypto
   threat-models assume) — the two postures must be stated
   together, not resolved silently.
6. THE WALLS' DIRECTION, for all of the above: the three walls
   block ANALYSIS shortcuts (symmetry, second moment,
   totals/split) — they bind the PROVER. An ATTACKER needs a
   CONSTRUCTIVE route (find/sample a collision), which the walls
   do not address. The asymmetry must be explicit in every
   security sentence the invention rounds produce.

## 2. "Sporadics come from the configuration, therefore not safe"
##    — the claim adjudicated

The premise is TRUE and banked: sporadics are points of an
explicit algebraic system (the sporadic variety; R184e's report:
the Lang–Weil/Katz machinery is the identified lane). Nothing
random generates them; they are determined by the configuration
algebra. But the conclusion inverts twice:
- DETERMINISM ≠ INSECURITY. Every cryptographic object is
  deterministic given its inputs; security is computational
  inaccessibility, not ontological randomness. The precise form
  of "not safe": the proximity hash is unsafe iff the sporadic
  variety at the prize cell is EFFICIENTLY SAMPLEABLE /
  PARAMETRIZABLE. No parametrization is known; the walls neither
  provide nor preclude one (§1.6).
- AND THE CONJECTURE FLIPS THE SIGN ENTIRELY: harith asserts
  band rigidity at the knife-edge — the vacuum is unique, the
  classified family is everything. If harith is TRUE, collisions
  beyond the classified family DO NOT EXIST at the prize cell:
  **safety by emptiness — collision-freeness as a theorem, the
  strongest security statement there is, needing no hardness
  assumption at all.** If harith is FALSE, sporadics exist there
  and their findability is the variety-sampling question above.
- One sentence for the user's claim: **"from the configuration"
  is right; "therefore not safe" is exactly backwards if the
  conjecture holds — the hash's security IS the conjecture, in
  the strongest possible sense (emptiness, not hardness), and in
  the conjecture's failure mode the question becomes the honest
  open one (variety sampling), not a known break.**
- Fences: at census cells sporadics EXIST and are enumerable —
  any deployed use below knife-edge parameters must state its
  cell's census status; the counting law governs every phrasing
  (this is family B's application face, zero bits toward the
  prize); no security claim without the conditionality stated.

## For R185 (after R183)

(a) ADJUDICATE the six informants (§1): each lands as an attack
class, a security mechanism, or a design constraint, with the
consult-backwards duties named (task #65's Prony scan, R98/R99,
R35, R85) and the Prony-boundary claim (§1.2) verified with the
actual q, t inequalities at census cells vs the prize cell —
state where each sits relative to 2t. (b) BANK the Prony-boundary
placement if it verifies: sporadics = sub-threshold coincidences;
q ≥ 2t ⟹ injectivity by classical theorem; the conjecture
governs the sub-threshold regime only. (c) BANK the walls'-
direction asymmetry (§1.6): walls bind the prover, not the
attacker — one sentence, load-bearing for every invention
verdict. (d) ADJUDICATE §2 as the round's centerpiece: the
sporadics-from-configuration claim — premise true, conclusion
inverted; safety-by-emptiness conditional on harith; the
failure-mode question typed (variety sampling — count-type
fences from R184 travel); the census-cell deployment fence.
(e) The quantum tension (§1.5) stated as a registry cross-
reference, not resolved. (f) Fences: verdict lines; counting law
explicit; no unconditional security claims; nothing feeds
BIT-GAIN; append-only §R185; corpus tools only, lint 0; explicit
pathspecs; standard trailer.
