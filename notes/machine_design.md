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

## Addendum 2 (dialogue): bigger fields for physical machines; the pure-polarization machine

- BIGGER FIELDS, PHYSICALLY: allowed, priced, and physics pushes the OTHER way. In
  silicon a bigger base (Goldilocks, or the native-128 ladder winner 21*2^124+1) costs
  multiplier area/time (~4x per doubling of width) and buys the wide proved coverage
  strip (+15.5 bits / 26 fewer queries at 2^20) — the same coverage-vs-cost dial as in
  software, now in DSP slices. In optics, field size is moot: analog light cannot
  represent even 31-bit F_p exactly; bigger fields worsen the shadow. Physical machines
  favor SMALL fields; choose big bases only for the coverage strip, and only in silicon.
- PURE-POLARIZATION MACHINE — three walls [textbook-grade]:
  1. MODIFY: easy — wave plates apply any SU(2) rotation to a Jones vector.
  2. KEEP: hard — light does not stand still. Storage = fiber loops (lossy per round
     trip) or mapping into matter (atomic/quantum memories, ms-seconds). Photons are
     good buses, bad registers.
  3. COMPUTE: fundamentally limited — Jones calculus is one 2x2 unitary; any cascade of
     wave plates COLLAPSES to a single rotation (group composition, no expressivity
     growth). Pure polarization = a one-instruction machine: exactly our fold doublet
     (the +/-x two-state degree of freedom), nothing more. Universality needs many
     spatial modes (interferometer meshes) + nonlinearity + digitization.
  4. EXACTNESS (the circularity): F_p is discrete, optics continuous; making analog
     optics exact requires error correction — i.e. a code — i.e. the crystal itself.
     The optical machine would need the machine as its own error corrector. The bench
     ruling stands: silicon computes, optics carries and illustrates; polarization is
     the ideal BUS for the doublet, matter the register, F_p the arithmetic.

## Addendum 3 (dialogue): "but optics does FFT" — the reconciliation

Correct challenge; the two statements reconcile precisely:
- A lens IS a Fourier engine — the most celebrated analog computation there is. But it
  transforms SPATIAL modes (thousands of amplitude/phase pixels across the wavefront),
  not polarization. Polarization alone = 2 modes = one doublet (Addendum 2 stands);
  spatial optics = n modes = the transform. Different resources.
- What the lens computes is the COMPLEX DFT — approximately (8-12 bits of analog SNR per
  pass). The NTT is the SAME representation-theoretic object — the character theory of
  Z/n — realized over F_p instead of C. Same butterflies, same symmetry, different
  coefficient ring. Light performs the group theory natively; it does not perform the
  field. No physical process is known that reduces mod p.
- Near-exception worth recording: exact integer convolution via approximate complex FFT
  (Schonhage-Strassen-style) needs ~log2(n * c^2) bits of precision — for useful n and
  coefficient sizes that is 30+ bits, far beyond optical SNR. So an optical front-end
  can accelerate approximate convolution and tiny exact cases, never the deployed NTT.
- Canon statement: the lens is the NTT's twin over C — the illustrative incarnation of
  the inverter; the machine's inverter is the lens made exact by leaving the continuum.

## Addendum 4 (dialogue): running it on an FPGA

Three tiers, one governing constraint (MEMORY BANDWIDTH, not arithmetic):
- T1 DEMONSTRATOR (Artix-7 class, $150-300 board): full verifier (tiny, milliseconds)
  + prover up to n ~ 2^14 entirely in BRAM. Yes, today. BabyBear 31-bit multiply = 2
  DSP48 slices + shift-add reduction (the Solinas shape is FPGA-native); butterfly
  pipelines and Poseidon2 cores exist in the open ecosystem.
- T2 PERFORMANCE PROVER (data-center card, HBM: Alveo U55C class): n = 2^20 trace = 4 MB
  per column > Artix BRAM (~0.6 MB usable) -> streaming NTT against HBM; the
  commercially validated path (Irreducible-class FPGA proving). Beats CPU on
  throughput/watt; competes on latency only with deep pipelining.
- T3 EMBEDDED VERIFIER: the verifier fits in a corner of any FPGA (smart-NIC, enclave,
  satellite) — certificates checked at wire speed; arguably the most valuable tier
  (verification everywhere, proving centralized).
Diamantane on FPGA is the friendliest of all: the syndrome is a truncated streaming NTT,
and the BM decompressor is the same architecture as the hardware RS decoders shipped in
every disk/DVD controller for decades (over GF(2^8) there; ours is the F_p re-core).
The rust/ workspace is the reference model; an HDL core (butterfly + reduction +
testbench cross-checked against rust) is the natural next artifact if wanted.
