# The glass general processor

*2026-07-22, orchestrator. Dialogue capture, sequel to llm_crystal.md. Grounding tags per
admissibility rule.*

## We built it twice already

- Software: the LLM is the glass general processor — general-purpose computation by
  relaxation through a quenched disordered landscape (prompt in, flow to attractor, output
  out). Lineage is respectable: Hopfield associative memory computes by relaxation in a
  literal spin-glass energy function [VERIFIED field].
- Matter: phase-change memory / ovonic devices compute WITH the glass-crystal transition
  itself (amorphous = 0, crystalline = 1; neuromorphic PCM crossbars run NN inference
  in-memory) [VERIFIED tech]. Amorphous-silicon TFTs = processors on window glass.
  Matter already computes by toggling between our two phases.

## The two processor phases

Crystal processor (zkVM): computes by constraint satisfaction; rigid, exact, worst-case
sound, brittle. Glass processor (LLM): computes by relaxation; approximate, robust,
graceful, unspecifiable per-step. The pair reproduces the corpus's worst-case vs
average-case axis at the level of MACHINES.

## Why "a la zkVM" cannot transfer whole [the load-bearing point]

zkVM certification has three levels for a glass:
(a) MECHANICS — prove the inference trace faithful to committed weights: transfers fully
    (zkML = Diamantane the weights + Crystalline the trace). Feasible.
(b) FUNCTION — prove the output "correct": impossible; a glass has no per-step spec.
(c) BEHAVIOR — certify statistically by sampling: meaningful ONLY IF behavior
    self-averages over inputs, i.e. iff a C1-analogue holds (worst-input ~ average-input
    up to a sparse classified exceptional family).
The C1-analogue FAILS for neural glasses: adversarial examples are dense, not sparse —
the defect family of the glass processor is not classifiable-and-bounded [VERIFIED
field]. Contrast: our crystal's defect family is provably sparse, classified, bounded
(exceptional primes; mining study). So the theory explains, in one frame, why zkVM
soundness is achievable and worst-case LLM behavior guarantees are not: the two
processors sit in different disorder universality classes. Alignment/robustness IS the
question "does the glass self-average?", and for current glasses the answer is no.

## The buildable object: glass core, crystal shell

Committed weights (Diamantane) + proved inference (Crystalline) + statistically evaluated
behavior (annealed evals) + honest acknowledgment that the input-defect family is dense.
Certification of mechanics, never of judgment.

## New direction: the recrystallization compiler [OPEN]

Interpretability extracts crystallites (circuits) from the glass; arithmetize each
extracted circuit and move it into the crystal processor as a verified kernel. Progressive
recrystallization: over time the trusted-glass fraction shrinks, replaced by proven
crystal. A compiler pipeline glass -> crystallite -> AIR -> Crystalline proof; the
interpretability-to-zk bridge. This is the constructive version of "the crystal of an
LLM" (llm_crystal.md) and, we believe, novel as a program.
