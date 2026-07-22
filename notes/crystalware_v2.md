# Crystalware v2: one chemistry, many phases

*2026-07-22, orchestrator. Rethink of the one-crystalware unification (machine_design.md
Addendum) under the heterostructure principle (Neumann-table thread). The v1 monolith
claim is REFINED, not retracted: unify the CHEMISTRY, engineer the PHASES. The silicon
precedent: a chip is mostly one element — crystalline Si computes, amorphous SiO2 (same
atoms + oxygen) insulates, dopants store, metal moves. One chemistry, phase-engineered.*

## The realization that forces the rethink

The stack's components do NOT all want to be crystals:
- The NTT/code/fold layers want MAXIMAL symmetry (crystal phase: soundness by selection
  rules, folding by group structure).
- The hash/transcript layers want symmetry MAXIMALLY BROKEN (glass phase: any residual
  invariant is a distinguisher — cipher_hash_design.md). Poseidon over F_p is exactly
  VITRIFIED CRYSTAL: same atoms (field ops, MDS = circulant = character-diagonal), with
  round constants as the QUENCHING AGENT that amorphizes the symmetry. The v1 "one
  crystalware" monolith already contained a glass — unnamed.
So v1's truth was chemistry-monolithism, not phase-monolithism.

## The six principles of crystalware v2

1. ONE CHEMISTRY (the monolith survives here): stay in F_p (BabyBear) wherever possible.
   Bonds (linear maps) are cheap within a chemistry; crossing chemistries (F_p <-> GF(2)
   bit decomposition) pays the band-gap/bridge tax, and no norm map crosses
   characteristics (staircase theorem). One datapath, one ALU.
2. TWO PHASES, DELIBERATE: crystal phase for everything verified/folded (code, NTT,
   decimation tower, Diamantane press); glass phase for everything that must mix/hide
   (Poseidon rounds, FS transcript). Round constants = quenching agent; the BCLR/G3
   audit certifies the glass is truly amorphous (no invariant crystallinity survives).
   Phase boundaries are IN-chemistry: free.
3. EPITAXY for the probe layer: the extension F_{p^5} = x^5-2 grown lattice-matched on
   the base (contains F_p as sublattice) — the birefringent medium for challenges;
   never a second chemistry.
4. ONE PASSIVATION SURFACE: exactly one boolean layer (SHA/Keccak Merkle roots, EVM
   bytes) at the outermost boundary — the world speaks bits. Pay the cross-chemistry
   transduction tax ONCE, at the surface, never in the bulk. Inner recursive layers
   stay in-chemistry (Poseidon commitments).
5. TRANSDUCERS ARE PIEZO ELEMENTS: bit-decomposition/range-check/lookup gadgets are the
   stack's piezoelectric class — converters between incompatible representation
   energies. Like piezo crystals: indispensable at interfaces, never structural. Budget
   them like I/O pins, not like logic.
6. DEFECT + LOAD ENGINEERING (carried over): setup discriminator inspection; condensate
   index; inverter-drive load-matched schedule per layer; interleave manifold as the
   mode multiplexer with proved isolation.

## The v2 block diagram (delta from v1)

Unchanged: field, domain, tower, press, casing topology, cooling loop. Changed: (a) the
hash is now NAMED as the glass phase with its quenching-agent audit obligation; (b) the
casing is bimaterial — in-chemistry glass (Poseidon) for all interior/recursive layers,
boolean passivation (SHA-class) only at the world-facing skin; (c) transducer gadgets
reclassified as surface piezo elements with an explicit budget; (d) the Neumann-table
workflow's deliverable to be folded in as the architecture's periodic table [PENDING].

## One-line v2

Crystalware v2 is silicon's own strategy lifted to arithmetic: one chemistry for the
whole machine, with the crystal phase certifying, the glass phase concealing, an
epitaxial probe layer, piezo transducers only at the pins, and a single passivated
surface facing the boolean world.

## Addendum (dialogue): the five jobs of glass — hashes in the crystalware

THE CONCENTRATION PRINCIPLE [load-bearing]: the arithmetic core is unconditional
(counting theorems + C1); the hash is the ONLY component resting on a computational
assumption. The machine's entire cryptographic burden concentrates in its glass. Deployed
soundness = min(core, shell). Corollary: Diamantane uses NO hash at all — the static
artifact is assumption-free; only interaction needs glass. Crystal alone compresses;
crystal + glass proves.

The five jobs, each with different requirements:
1. CASING (Merkle binding): collision resistance. Quantum pricing per quantum_core_audit:
   preimage Grover-exact 2-lambda; collision BHT query-model 3-lambda vs cost-model
   2-lambda (operative recommendation 2-lambda).
2. QUENCH (Fiat-Shamir): transcript -> challenges. Needs round-by-round soundness (the
   no-metastable-states condition); grinding barrier log2(B) bits, insulation zeta as
   PoW; energy-barrier PROP measured 0.92 bits/doubling.
3. IN-CHEMISTRY GLASS (Poseidon2-class): the recursion-cheap glass made of crystal atoms.
   Design tension named: arithmetization-friendliness pulls the glass TOWARD structure;
   algebraic (Groebner) cryptanalysis is precisely an attempted RE-CRYSTALLIZATION of
   the glass. Security margin = distance from re-crystallization. Audit obligations:
   BCLR/G3 invariant check (round constants truly quench — no residual crystallinity),
   flat-spectrum criteria (max Bragg peak minimized).
4. PASSIVATION (SHA/Keccak skin): the world-facing Boolean glass — conservative, decades
   of cryptanalysis, EVM-native; bridge tax paid exactly once at the surface.
5. PROVENANCE (nothing-up-my-sleeve): hashing as the ceremony that quenches PARAMETER
   choice (constants from public seeds; salt = per-instance quenching of the input
   distribution, addendum 2 of cipher_hash_design).

Why concentration is good engineering: all cryptographic risk in one small, swappable,
intensively audited component. If a glass ever falls, swap the glass; the crystal —
theorems, code, tower — is untouched. All the faith in one gasket, and the gasket is
replaceable.

## Clarification (dialogue): is the PHASE the FOLD? No. Can both phases be on one crystal? Yes.
User asked "so the phase is the fold? and this can be on the same crystal?" Disentangling
(anti-conflation discipline):

- PHASE vs FOLD are DIFFERENT CATEGORIES. A PHASE is a STATE (ordered crystal / disordered
  glass). The FOLD is an OPERATION (decimation mu_n -> mu_{n/2}, one norm-map / RG step,
  G4). A state is not an operation.
- The FOLD acts WITHIN the crystal phase and PRESERVES it: a low-degree codeword folds to a
  lower-degree codeword — still crystalline, symmetry-preserving coarse-graining (confirmed
  by the time-crystal audit's "symmetry-PRESERVING" finding). The fold does NOT make glass.
- What MAKES the glass phase is a DIFFERENT operation: VITRIFICATION = the Poseidon round =
  MDS (diffusion) + nonlinear S-box x^5 + round constants (confusion). That amorphizes the
  symmetry. Fold = coarse-graining (stays crystal); vitrification = amorphizing (crystal ->
  glass). Do not equate them.
- The ONE legitimate deep link [GROUNDED, subtle]: the crystal phase is the FOLD's RG FIXED
  POINT — low-degree structure is what stays invariant under folding (G4 reading). So the
  fold DEFINES/reveals the phase as its invariant; it is not itself the phase. A glass does
  not fold to a clean lower glass — non-invariance under the fold is a signature of the
  disordered phase.

- "CAN BOTH BE ON THE SAME CRYSTAL?" YES — this is the crystalware-v2 thesis. Both phases
  are built from the SAME field arithmetic over the SAME F_p: the NTT/code (crystal) and
  Poseidon (glass) are the SAME atoms in different arrangement — same chemistry, phase-
  engineered (like crystalline Si and amorphous SiO2 sharing silicon). One datapath runs
  both. Deployed reality: BabyBear + Poseidon2 on one field. So yes, one crystal (one
  chemistry) carries both the ordered and the disordered phase; the fold operates on the
  ordered phase, vitrification produces the disordered one, and the machine alternates them.
