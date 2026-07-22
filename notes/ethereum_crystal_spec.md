# The Ethereum crystal — deployment specification from the theory

*2026-07-22, orchestrator. Answers "what should the Ethereum crystal be like?" by reading
the corpus's results against Ethereum's requirements (consensus soundness, PQ migration,
light clients, decentralized proving, data availability sampling). Every clause cites its
source note. Canon terms.*

## Requirements peculiar to Ethereum

R1 Consensus-grade, adversarial soundness (worst-case, not average-case). R2 Post-quantum
(the planned hash-based migration away from KZG/BLS). R3 Verification on minimal hardware.
R4 Decentralized proving on commodity CPUs. R5 Data availability sampling (DAS): linear
erasure encoding, local sampling, high-churn updates. R6 Long-lived, trust-minimized
parameters (no trusted setup, nothing-up-my-sleeve). R7 Recursion-friendliness.

## The specification

1. **Crystal system: pure 2-power multiplicative, centrosymmetric.** Keep -1 in μ_n:
   the selection rule annihilates odd cross-response identically (G3) — consensus should
   not buy symmetry protection back with estimates. Avoid the additive branch (G2: defect
   forms N^Θ(m)); the circle system is admissible but sits at the degenerate Frobenius
   (circle_ecfft_domains.md) and buys nothing here.
2. **Base field: BabyBear (2^31 − 2^27 + 1).** Unique ≤31-bit prime of fast shape with
   v2 ≥ 27 (exhaustive, field_search_artifacts.md); domains to 2^27 cover blobs and
   blocks; 4-lane SIMD serves R4; matches the ecosystem's converged practice (Plonky3) so
   the theory ratifies rather than fragments. Diamantane outputs 1.85-2.05x smaller than
   Goldilocks. For DAS-scale domains beyond BabyBear's melting admissibility at
   (2^24, 2^12): the 34-bit Solinas 129·2^27 + 1.
3. **Probe field: the quintic binomial extension x^5 − 2**, giving ~2^155 challenge space
   for 128-bit targets; data/probe split per SESSION captures §2 (nested, not disjoint;
   ~4x faster than a native wide field). Single-field tower — the staircase is proven
   net-negative (field_staircase.md).
4. **Soundness ledger (R1):** unconditional worst-case backbone = norm rigidity + v=1 law
   + cluster theorem past Johnson in the fold sector (prize envelopes at corrected margins
   81-84 bits inside the challenge box); the residue is C1 with its classified,
   provably-bounded defect family. Anti-drift rule: every consensus soundness claim cites
   a numbered theorem or C1, nothing else.
5. **PQ posture (R2):** hash shell (Poseidon2/SHA-256) takes the Grover discount — set
   κ = 2x target; grinding insulation per the energy-barrier accounting
   (fiat_shamir_quench.md); the arithmetic core is a counting fact and cannot
   quantum-melt (pq_security_lens.md, inverter_and_helium.md).
6. **DAS primitive (R5): Diamantane as the post-quantum DAS layer.** Its supersolid
   character is exactly DAS's requirement profile: rigid committed syndrome lattice
   (sampling soundness) + frictionless O(log n) updates (blob churn) + it IS an erasure
   decoder (Prony/BM local recovery); melting curve = the sampling-sufficiency threshold.
   This replaces KZG's role without pairings or trusted setup.
7. **Efficiency (R3, R7): inverter scheduling.** Load-matched per-layer query and
   grinding-insulation schedule (the computable open design in inverter_and_helium.md
   addendum; STIR/WHIR-class savings), recursion over the same base field.
8. **Parameter hygiene (R6):** nothing-up-my-sleeve provenance + disguise-ceiling gate +
   resultant discriminator at setup — O(1) cost, decisive defender asymmetry
   (adversarial_parameter_mining.md); BabyBear/Goldilocks provably above the ceiling.

## One-line summary

The Ethereum crystal is a centrosymmetric pure 2-power BabyBear crystal probed from the
quintic extension, its consensus soundness carried by worst-case theorems plus the
classified-defect conjecture, its DAS layer a Diamantane supersolid, its schedule
load-matched, its parameters inspected at birth — the theory's every deployment result,
composed.
