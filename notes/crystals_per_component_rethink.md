# Rethink: crystals per component — each GROUP is a CALCULUS; the time crystal is the clock

*2026-07-22, orchestrator. Consolidates crystal_theory_and_component_mapping.md (008949d),
group_per_function_two_registers.md, crystalware_v2.md, the time-crystal audits. User frame:
"different crystal groups have different calculus/properties/utility/fields, and the time
crystal runs it." The frame is RIGHT with two honest refinements. Tags per admissibility.*

## The correct axis: a GROUP is a CALCULUS
Each algebraic structure supplies a different ARITHMETIC (calculus) => a different function.
This is the real, exact content (algebraic-lattice sense, per the mapping note — NOT
geometric crystallography). Per structure:

| Structure (group/field) | Its calculus | Component it provides | Tag |
|---|---|---|---|
| Cyclic C_n = mu_n (n=2^k | p-1) | the DFT/NTT: convolution <-> pointwise; time = xg | DOMAIN + TRANSFORM + clock-index | EXACT |
| Cyclotomic lattice Z[zeta_n] (char-0 shadow) | ideal arithmetic; rank phi(n); the code's rigidity | the CODE / list-decoding / soundness | EXACT (= CRYSTALS-Kyber ring) |
| Dihedral D_n (mirror/conjugation; circle, F_{p^2}) | adds conjugation, norm, trace to base | EXTENSION / challenges / probe | EXACT |
| F_p, three faces | additive=linear algebra; multiplicative=roots of unity/FFT; polynomial=the certify | ALU / domain / certify | EXACT |
| Mixed-radix (cube-triples) | non-centrosymmetric, responsive (piezo-like) | alternative domains (defect-rich) | GROUNDED-ANALOGY |
| Additive/subspace (Binius, char 2) | bit-native calculus | binary-field machine (N^Theta(m) defects) | EXACT-contrast (different machine) |

Design law (two registers, never cross-transferred): PHYSICAL hardware picks a POINT GROUP
per function (Neumann, cheap heterostructure); the ALGEBRAIC machine prefers ONE field and
gets different calculi from (a) the crystal/glass PHASE split and (b) NESTED base/extension
subgroups — crossing to a truly different field pays the grain-boundary tax.

## "The time crystal runs it" — the honest, defensible reading
NOT the compute engine (a DTC is the driven RESPONSE, not the driver; DTCs do not compute —
verified). But there IS a real "runs it" role, and it is the CLOCK:
- What "runs" a computation is the CLOCK that advances the steps (t -> t+1). In the machine,
  time = multiplication by g; the engine is the transition function applied each tick.
- In the THEORETICAL machine the clock is ALGEBRAIC and EXACT — each step is exactly xg,
  guaranteed by arithmetic, no physical clock, no drift, so NO time crystal is needed or
  present. [EXACT]
- In a PHYSICAL/analog realization the clock could DRIFT — and there a DTC is the IDEAL
  clock substrate: a subharmonic robust to O(1) perturbation, self-correcting, the
  incorruptible metronome. So "the time crystal runs it" = it provides the PROTECTED TIME
  STEPS that advance a physical realization — the metronome, not the arithmetic. [GROUNDED-
  ANALOGY, physical-hardware register only]
- Its OTHER real role (best-supported) is STORE: the period-doubled protected phase = a
  robust bit / quantum memory (demonstrated). So a time crystal in a physical crystallic
  computer is a robust CLOCK and a robust MEMORY — never the compute/certify engine.

## The rethought one-paragraph picture
The crystallic computer is one FIELD carrying many CALCULI. The cyclic group gives the
transform; its cyclotomic shadow gives the code and its soundness; the dihedral extension
gives the challenges; the field's three faces give arithmetic, domain, and certify; the
crystal and glass PHASES of that one field give compute-and-certify vs conceal. Different
"groups" = different calculi, obtained cheaply by phase and nesting within one field, or
expensively by crossing fields. The ENGINE that advances it is algebraic (the transition,
clocked by xg) and needs no time crystal; a physical realization could use a time crystal
as its incorruptible CLOCK and as protected MEMORY — its two honest jobs, neither of which
is computing. The exactness lives in the algebra (cyclic group, cyclotomic lattice, norm
map); every geometric/point-group/time-crystal reading is the analogy layer, tagged.
