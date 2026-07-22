# What crystals teach about cryptography and security

*2026-07-22, orchestrator. Companion to crystal_lessons_optimality.md; Appendix B source.
Same admissibility rule: each lesson stands on a theorem or measurement, or is flagged
heuristic. Canon terms per Amendments 5-6.*

1. **Hardness is long-range order; cheating is a global deformation.** Crystal hardness =
   deformation must break many bonds coherently. Norm rigidity [THM]: any deviation pays a
   full log p at every decimation step — no local cheap cheat. Worst-case list decoding =
   hardness against ALL cutting directions.
2. **Cleavage planes: structured objects have structured attack surfaces.** Diamond cleaves
   on {111}; the crystal's attack surfaces are the folding fibres, and G1/[THM
   classification] enumerates them ALL. Security comes not from absence of weak directions
   but from their complete classification: "nothing hides in the fibres" because the fibres
   are known. (Interactive reading = Crystalline soundness; static = Diamantane losslessness.)
3. **Defects are weak keys; inspect at setup.** Exceptional primes = a weak-key class:
   inevitable, sparse, classified, bounded (amended C1). The resultant discriminator is a
   cheap setup-time inspection certificate — Crystalline SHOULD run it on the chosen prime,
   the cryptographic analogue of quality control. Precedents: DES weak keys, invalid-curve
   checks.
4. **Neumann's principle = unconditional channel elimination.** Centrosymmetry (−1 ∈ μ_n)
   annihilates odd cross-response identically (G3, selection rule): entire adversarial
   channels do not exist, by symmetry rather than by computational assumption.
5. **Self-averaging IS the worst-case-to-average-case reduction.** Glass = the adversary's
   sample matters; crystal = worst prime ≈ average prime up to classified exceptions (C1;
   capacity law [MEASURED] quenched = annealed). Lattice cryptography's celebrated feature
   (Ajtai's worst-to-average reduction, hence NIST's CRYSTALS-Kyber/Dilithium, named for
   algebraic lattices) is exactly the self-averaging of a crystal. C1 plays that role for
   μ_n: our residue conjecture is the μ_n-analogue of the property PQ cryptography is
   built on.
6. **Bulk vs surface under quantum attack.** PQ lens [note]: the quantum discount lands on
   the shell (hash commitments, Grover on queries) — the surface; the arithmetic core — the
   bulk — is a counting fact, information-theoretic, quantum-immune. Crystals: surface
   phenomena vs bulk properties.
7. **[ANALOGY-PRECISE + PROP] Fiat–Shamir is a quench.** Replacing live (annealed,
   fresh-per-round) verifier randomness with hash-frozen (quenched) randomness is a quench.
   Developed in `fiat_shamir_quench.md`. The danger is **not** an automatic glass: it is a
   **best-of-B ground-state search** (GRINDING / STATE-RESTORATION) in the frozen landscape,
   an **energy barrier of height log₂B bits** — the exact reading of the FS soundness bound
   `ε_FS ≤ B·ε_RBR + O(B²/2^κ)` (Block–Garreta) [VERIFIED]. **Round-by-round soundness** is the
   **no-metastable-state (Lyapunov/monotone) condition**: "doomed" prefixes stay doomed under
   every prover move (RBR ⟺ state-restoration soundness, Holmgren [VERIFIED]); when it fails you
   get a real glass (KRS "How to Prove False Statements", FS-of-GKR [VERIFIED]). Full dictionary
   table (11 rows, [VERIFIED] citations) in `fiat_shamir_quench.md` §2. **The C1 parallel is
   structural but the operation differs** — C1 is typical-over-primes (nature chooses, average);
   FS is worst-case-over-states (adversary chooses, max), so the FS no-glass certificate is RBR,
   not self-averaging (§4). EXP 1 measures the barrier: 0.92 bits lost per doubling of B (pred.
   1.0). **Appendix B admissible** (cited security-lens analogy); nothing new to the paper body.
