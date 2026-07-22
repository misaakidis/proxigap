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
