# Different crystal group per function — two registers, opposite economics

*2026-07-22, orchestrator. User proposal: change the crystal GROUP => different properties
=> use a different group for gates / memory / communication. Correct — and it is the
Neumann-heterostructure principle. But it splits into two registers with OPPOSITE
economics; the anti-pun rule (CORRECTION_only_math_certifies.md) forbids transferring facts
between them. Tags per admissibility rule.*

## Register A — PHYSICAL hardware (geometric crystallography, Neumann tensors) [GROUNDED]
Different POINT GROUPS => different response tensors (Neumann's principle) => different
functions. This is real and CHEAP: a chip already IS a heterostructure of groups —
silicon (O_h) computes, quartz (32) clocks, ferroelectric (C_4v) stores, superconductor
(broken U(1)) buses. Choose the group per function; interfaces are engineered (epitaxy,
bonding). The Neumann table (symmetry_class_computer.md) is exactly this. VERDICT: yes,
change the group per function, cheaply — this is how physical computers are built.

## Register B — ALGEBRAIC machine (F_p, roots of unity, the theoretical crystallic machine)
Here the "group" is the ALGEBRAIC automorphism group of the domain (G3: dilations x
complement-duality; the cyclic/dihedral/mixed-radix structure), NOT a spatial point group.
ANTI-PUN: do not import a geometric-crystallography fact (restriction theorem, tensor
vanishing) to the algebraic group — that was refutation #1.
Economics INVERT: crossing to a genuinely different algebraic group (different
characteristic / field) pays the GRAIN-BOUNDARY TAX — the staircase theorem says no norm
map crosses characteristics (field_staircase.md), so a transducer (bit-decomposition) is
forced. EXPENSIVE. Therefore the algebraic machine differentiates functions NOT by
different groups but by:
- TWO PHASES within one group: crystal phase certifies/computes-algebra, glass phase
  conceals/hashes (crystalware_v2). This is the machine's real "different property per
  function" lever — same group, two phases.
- NESTED sub-groups (cheap group-variation, no crossing): cyclic C_{2^k} base for DATA +
  dihedral extension F_{p^k} for CHALLENGES (the split design). This IS "different group
  per function" done by NESTING (cheap), not crossing (expensive). And the circle/ECFFT
  domains are genuinely different groups (p+1 side, isogeny) for genuinely different
  domains — used when you deliberately want that domain, at the crossing cost.

## The honest design principle
- PHYSICAL: heterostructure of point groups, one per function, cheap engineered interfaces.
- ALGEBRAIC: prefer ONE group; get "different properties per function" from the CRYSTAL/GLASS
  PHASE split and from NESTED base/extension subgroups; pay to cross to a different group
  (mixed-radix, circle, different characteristic) only when you deliberately want that
  domain's distinct structure.
- The two registers RHYME (symmetry determines what is possible) but are DISTINCT mechanisms:
  Neumann (point group -> response tensor) vs G1-G4 (automorphism group -> characters/
  soundness). Never transfer a fact between them.

## Mapping consequence (feeds the component->crystal mapping)
Gates/arithmetic: crystal phase, base cyclic group (algebraic); physically a semiconductor.
Memory/commit: crystal phase, the trace/temporal-lattice; physically ferroelectric/PCM.
Randomness/challenges: nested dihedral EXTENSION (algebraic); physically a QRNG.
Concealment/hash: GLASS phase, same group vitrified (algebraic); physically amorphous.
Communication: the network layer (algebraic packets); physically superconductor/optical bus.
