# The machine: components and graph

*2026-07-22, orchestrator. Design capture; figure at tex/figures/fig_machine_graph.mmd.
Every component is a settled dictionary entry with its grounding note; edge classes:
solid = data flow, dashed = control/randomness/certification.*

Components (grounding in parentheses):
- Defect inspector — setup-time provenance + disguise-ceiling gate + resultant
  discriminator (adversarial_parameter_mining.md; rust inspect_field).
- DC link — Montgomery representation at entry/exit; the lubricated interface
  (machine_fluids_and_water.md).
- Inverter (NTT) — DC coefficients ⇄ AC phasors on μ_n; harmonic bank = two-adicity
  (inverter_and_helium.md; Prony/aliasing grounding).
- Clock — the time base t ↦ g·t; AIR translation invariance (air_spacetime_crystal.md).
- Crystal μ_n — the centrosymmetric workpiece (G1/G3; selection rule).
- Interleave manifold — m-channel polarization multiplexing with the no-cross-talk
  theorem (polarization_processing.md §2; free MCA interleaving).
- Polarizing beam splitter — the fold: even/odd doublet recombined at analyzer angle γ
  (polarization_processing.md §1; G4 decimation step).
- Diamantane press — per-layer compressor: syndrome + condensate index; supersolid
  update port (Amendment 5; rust diamantane).
- Melting-curve gauge — admissibility: unique-decoding budget, clean failure below
  (norm rigidity [THM]; rust AboveMeltingCurve).
- Extension reservoir — F_{p^k}, the birefringent working-fluid supply; heat capacity
  k·log p (field_search_artifacts.md; polarization §3).
- Refrigerant loop — challenges absorb adversarial entropy, expelled into transcript
  (machine_fluids_and_water.md; query accounting).
- Inverter drive — load-matched per-layer query/insulation schedule (inverter addendum;
  STIR/WHIR precedent; OPEN optimization).
- Insulation — grinding barrier ζ bits (fiat_shamir_quench.md energy-barrier PROP).
- Quench unit — Fiat–Shamir; RBR soundness = no metastable states
  (fiat_shamir_quench.md).
- Casing — Merkle/SHA-256 hash shell; the only Grover-discounted component
  (pq_security_lens.md).
- Sampling ports — diffraction queries; fold-consistency + path checks
  (physical_zkvm_crystals.md; rust crystalline).
- Verifier — the crystallographer; accepts iff no defect surfaces at any sampled angle.

Static reading (Diamantane alone): IN → plant → crystal → press → decompression, gauge
green — losslessness. Interactive reading (Crystalline): the full cooled, cased, quenched
loop — soundness. One machine, two duty cycles ("one guarantee read twice").

## Addendum (dialogue): light-checking, the field, and the one-crystalware stack

- LIGHT-CHECKING, two senses kept distinct: (math, EXACT) the verifier's queries ARE
  shining character-light at the committed object — sampling its diffraction pattern;
  soundness = a defect always scatters into some sampled angle. (physics, bounded) the
  bench's optics certify the SUBSTRATE, not the execution: SHG-silence certifies the
  diamond's centrosymmetry; execution correctness is certified only by the mathematical
  diffraction (the FPGA-computed queries). The "where physics stops being math" boundary
  passes exactly between these.
- THE FIELD: BabyBear p = 2^31 - 2^27 + 1 (unique by exhaustive search), challenges from
  the quintic binomial extension x^5 - 2; physical light remains an analog shadow —
  arithmetic lives in F_p only.
- ONE CRYSTALWARE [the unification]: on a single substrate (one field, one domain family
  mu_n, one character basis) run: the program (crystal ISA), the hash (Poseidon-class =
  a crystal-native program), the commitment casing (Merkle over that hash), the
  compressor (Diamantane), the prover (Crystalline), the transcript (FS over the same
  hash). One datapath in silicon. Recursion is the proof that the unification closes:
  the verifier is itself a crystal-native program, so the machine processes its own
  certificates natively — self-applicability realized on one substrate. This is where
  deployed practice converged (Plonky3-class stacks: BabyBear + Poseidon2 throughout);
  the crystal frame supplies the reason it HAD to converge there.
