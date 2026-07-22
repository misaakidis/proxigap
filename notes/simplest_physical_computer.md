# The simplest physical (optical) computer to demonstrate the concept

*2026-07-22, orchestrator. User: simplest buildable physical computer; memory can stay on
the PC; custom lasers OK. Plus: the real crystal for the holographic domain. Honest, tagged.*

## The real crystal for the holographic domain — two senses, both answered
- PHYSICAL holographic recording medium (a real MATERIAL, for optical holograms):
  PHOTOREFRACTIVE crystals, canonically LITHIUM NIOBATE (LiNbO3); also barium titanate
  (BaTiO3) and the sillenites Bi12SiO20 / Bi12GeO20 (BSO/BGO). [VERIFIED / standard]. They
  MUST be NON-centrosymmetric (acentric) — the photorefractive/electro-optic effect
  requires it (the light-writability selection rule, crystals_per_component_rethink.md).
  LiNbO3 is THE workhorse. (Turing-complete-holographic survey running; may add the
  computing-substrate detail.)
- OUR MACHINE'S algebraic "crystal" for the holographic (CODE) domain: mu_n / the cyclotomic
  lattice Z[zeta_n] (the mapping verdict, crystal_theory_and_component_mapping.md) —
  CENTROSYMMETRIC, exact. NOTE the tension we already proved: light-writable (acentric) and
  certification-grade (centrosymmetric) are MUTUALLY EXCLUSIVE by symmetry => the physical
  holographic crystal (LiNbO3, acentric) and our machine's crystal (mu_n, centric) are
  DIFFERENT crystals. For a COMPUTING (not certifying) holographic demo you want the
  physical one: LiNbO3.
- BUT the SIMPLEST demo needs NO crystal at all (see below): a fixed mask or an LCD suffices;
  the photorefractive crystal is only for REWRITABLE / ADAPTIVE holograms.

## The simplest physical computer — a hybrid optical linear-primitive + PC
Concept to demonstrate: PHYSICAL LIGHT computes the linear core (matrix-vector multiply /
Fourier transform) in one shot, at the speed of light, in parallel. The PC holds MEMORY +
CONTROL + NONLINEARITY (allowed: "memory can stay on the PC"). This hybrid is the standard,
honest shape of every real optical-computing demo (optics = linear algebra; electronics =
the rest).

TIER 0 - absolute simplest concept demo (~$30, an afternoon):
  laser pointer -> input pattern on a printed TRANSPARENCY (the fixed "data x matrix") ->
  a LENS -> phone CAMERA at the focal plane -> PC reads it.
  Shows: the lens computes the 2-D Fourier transform / a fixed matmul in one shot. Fixed
  program (the transparency). No crystal, no SLM.

TIER 1 - the sweet spot: a PROGRAMMABLE optical vector-matrix multiplier (~$100-200):
  laser -> collimator -> INPUT SLM (a repurposed projector LCD or a DMD, PC-driven = the
  input vector / weights) -> LENS (fan-in) -> WEIGHT mask or 2nd SLM -> DETECTOR ARRAY /
  camera (PC-read = the output vector).
  This is Goodman's optical vector-matrix multiplier (1978) [VERIFIED classic]. The PC
  drives inputs, reads outputs, applies the NONLINEARITY, stores state, and LOOPS => a
  hybrid opto-electronic computer that runs, e.g., one neural-net layer per optical shot.
  Iterate (optical matmul + PC nonlinearity + PC memory) = a working computer whose linear
  core is light.

TIER 2 - adaptive/holographic (needs the crystal): replace the fixed weight mask with a
  LiNbO3 photorefractive crystal recording REWRITABLE holograms (learned/adaptive weights).
  The "holographic" version. More complex; only if you want in-crystal learning.

## Honest scope
- This is a HYBRID (opto-electronic) computer: light does the linear primitive; the PC does
  memory + control + nonlinearity. It DEMONSTRATES "physical light computes"; it is NOT
  all-optical and NOT Turing-complete BY ITSELF (Turing-completeness comes from the
  PC-in-the-loop, or, all-optically, needs the nonlinearity+feedback the survey investigates).
- ANALOG => approximate (~8 bit), and CERTIFY-FREE by the user's choice ("certify comes
  second"). Perfect for a computing demo; exact/certify is the separate later layer.
- CUSTOM LASERS help (coherence, wavelength, a VCSEL ARRAY as a parallel input vector) but
  are NOT needed for Tier 0/1 — a laser pointer works for the concept.

## One line
Simplest: a laser + an input SLM (repurposed LCD, PC-driven) + a lens + a camera = a
programmable optical vector-matrix multiplier (Goodman 1978); the PC holds memory,
nonlinearity, and control, and light does the matmul in one shot at the speed of light. No
crystal needed for the demo; the real holographic crystal (for rewritable weights) is
lithium niobate (LiNbO3, photorefractive, acentric) — a DIFFERENT crystal from our
machine's centrosymmetric mu_n, because light-writable and certification-grade are mutually
exclusive by symmetry.
