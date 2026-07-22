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

## Reconciliation (dialogue): "a crystal you shine light through, get the response, keep state"
The user's target vision, answered honestly in both registers:
- IN MATTER, the dream machine has a NAME and a history: the photorefractive holographic
  processor (Psaltis-era optical computing; modern passive form = diffractive networks).
  Light writes holograms (state), a reference beam reads out (response), the structured
  medium computes in one pass. REAL, built in labs — and it lost to silicon on the walls
  we catalogued: slow/destructive/volatile state, ~8-bit analog precision, no exactness,
  hence no certifiability. Each clause of the vision is individually real in matter; the
  conjunction is what physics rations.
- IN ALGEBRA, the sentence is LITERALLY TRUE of our machine, clause by clause:
  the machine IS a crystal (mu_n, the code — exact crystals in the algebraic-lattice
  sense); "shine light through" = evaluate characters / sample the committed word (the
  diffraction reading is exact algebra); "get the response" = the openings at the sampled
  points; "keep state" = the committed trace — perfect, permanent, incorruptible memory.
  The dream machine exists EXACTLY, with "light" = characters, in F_p.
- WHERE THE TWO MEET: the Freivalds bridge — the algebraic crystal spot-checking the
  optical one with random probes — is the one place the physical dream and the exact
  machine touch. The paper builds the exact one; the outlook names its physical shadow.

## Placement (dialogue): photorefractive holographic processors in the modular machine

WHAT THEY ACTUALLY COMPUTE [real, Psaltis-era + modern]:
1. Vector-matrix multiply: angularly-multiplexed volume gratings store a weight matrix;
   an input beam diffracts into the weighted superposition — analog matmul in one pass.
2. Correlation / matched filtering (VanderLugt, joint-transform correlators): shine an
   image, get correlation peaks against stored templates — pattern recognition.
3. Associative recall: partial/noisy input retrieves the closest stored pattern
   (phase-conjugate resonators; Hopfield-in-light) — content-addressable memory.
4. Novelty filtering (four-wave mixing): output = what CHANGED vs the stored steady state.
5. Reconfigurable interconnects: holographic gratings as rewritable optical wiring.
6. Adaptive weights: the crystal LEARNS by exposure (photorefractive plasticity).

WHICH MODULES OF OUR MACHINE THEY ARE (modular, different crystals per component):
- The ANALOG LINEAR-ALGEBRA ACCELERATOR (weight-glass slot): #1 — the MLP/matmul module,
  approximate, behind the Freivalds spot-check boundary.
- The APPROXIMATE ASSOCIATIVE MEMORY / CAM module: #2-3 — this is their TRUEST slot: the
  glass-processor row ("glasses remember approximately"), the physical proto-LLM.
- The CHANGE DETECTOR (interrupt/profiler row): #4.
- The REWRITABLE ROUTING module (MOVE row): #5.
- The MESOPHASE/adaptive-weights slot (attention-adjacent): #6.
- NOT the certify (needs exact F_p), NOT the exact store (destructive read, volatility —
  memory workflow verdict), NOT the clock.

THE SELECTION-RULE PAYOFF [grounded, Neumann earning its keep]: the photorefractive
effect REQUIRES a linear electro-optic coefficient => NON-centrosymmetric host (LiNbO3,
BSO — all acentric). So light-writable memory is FORBIDDEN to the centrosymmetric
protect-class and mandatory to the responsive branch: the same symmetry split that
protects our certify-class crystals makes them unwritable-by-light, and vice versa.
Protection and light-writability are mutually exclusive BY SYMMETRY — a crystal cannot
both be odd-dead (inert, certification-grade) and photorefractive (responsive,
memory-grade). The modular machine's "different crystals for different components" is
therefore not a preference but a selection rule.

STRUCTURE NOTE: the photorefractive is a CRYSTAL HOST carrying GLASS CONTENT — the
hologram is a written quasi-random index modulation inside an ordered acentric lattice
(same host/content pattern as NV-diamond: ordered host, information-bearing defect
content). Ordered container, disordered payload.
