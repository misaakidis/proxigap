# Graphene nano-plasmonic quantum SWAP gates — what they change in the dictionary

*2026-07-22, orchestrator, user-directed reading. Sources: Calafell et al., "Quantum
computing with graphene plasmons," npj Quantum Information 5:37 (2019) — single-plasmon
qubits in graphene nanoribbons, sqrt-SWAP via strong two-plasmon absorption, quantum-Zeno
protection, room temperature, ~100s-nm footprint, above fault-tolerance fidelities
[claims per abstract/summary]; and THz plasmonic SWAP/Fredkin gates in graphene
nanoribbon waveguides (Optics Communications 2020) — classical plasmonic logic with
measured extinction >20.92 dB, crosstalk < -21.38 dB, insertion loss < 6.45 dB.*

## What falls, what stands (against machine_design Addenda 2-3)

- FALLS — "photons don't interact": graphene's third-order nonlinearity is strong enough
  for single-plasmon-level interaction. The missing nonlinearity for universal optical
  logic exists in the marginal crystal.
- FALLS — footprint/diffraction: plasmons confine light far below the free-space
  wavelength; gates at hundreds of nanometers. Light married to a crystal escapes the
  lens's size floor.
- STANDS — exactness: these are qubit gates over complex amplitudes (or classical THz
  switches); still no F_p arithmetic, the continuum wall is untouched.

## The redemption of the marginal crystal

Graphene's gaplessness — the very property that makes it protect nothing
(superconductor_lessons.md §5) — is why its plasmons are strong, long-lived, and
hugely nonlinear. Division of labor, now three-way:
GAPPED crystals CERTIFY (diamond, mu_n); GAPLESS crystals INTERACT (graphene, the
computing layer); GLASSES REMEMBER approximately (the LLM). The machine wants all three
phases in their right places.

## Two new dictionary entries

1. ZENO PROTECTION = the third way to kill a channel. The sqrt-SWAP is protected by
   strong two-plasmon absorption freezing evolution away from the failure mode —
   a channel forbidden by ENGINEERED DISSIPATION. Taxonomy of forbidden channels now:
   by symmetry (our selection rule — free, exact), by gap (superconductor/rigidity —
   thermodynamic), by Zeno/dissipation (engineered, approximate). Verifier-as-watchdog
   has a physical cousin: protection by being watched.
2. CROSSTALK BUDGETS: hardware SWAP gates quote crosstalk (-21 dB); our interleave
   manifold PROVES its no-cross-talk spec (MCA) exactly. The comparison line for the
   sequel: mathematics is the only fabrication process with -infinity dB crosstalk.

## For the bench

The SWAP/butterfly primitive exists physically at room temperature with no cryogenics —
consistent with the bench's constraints. A plasmonic swap would be the physical
incarnation of the butterfly exchange (the fold doublet x <-> -x); the sqrt-SWAP is the
entangling half-butterfly. Feasibility tier: research-grade (single-plasmon sources/
detectors are the hard part), not COTS.

## Dialogue addendum: "can we use graphene instead?" (of the memory crystal) — no; but yes for the walls

Context: user asked whether graphene can replace the photorefractive/holographic memory
crystal (the KV-cache carrier). Answer splits cleanly along the three-phase doctrine.

AS MEMORY — NO [grounded: gapless = no protected state].
A stored bit needs a GAP: two stable states separated by an energy barrier (the FeRAM
double-well, the PCM crystal/glass, the coercive field). Graphene is GAPLESS (Dirac point,
no barrier) — it cannot hold a stable state; nothing pins a bit. The Neumann table
(symmetry_class_computer.md) is explicit: gapless Dirac materials are the INTERACT block,
never STORE/PROTECT. Using graphene as the memory crystal contradicts what memory IS.
(Caveat: graphene CAN be gapped — bilayer+field, nanoribbons, magic-angle flat bands —
but then you have traded away the gaplessness that made it valuable; that is a different
material by function, and its stored-state quality is inferior to purpose-built
ferroelectric/PCM/holographic memory.)

AS THE MISSING PIECE — YES, this is graphene's correct slot [grounded: graphene_plasmonic
_gates.md]. The optical forward pass has two walls the static weight-glass cannot cross,
and graphene answers BOTH:
- WALL 1, inter-layer NONLINEARITY (the activation): a graphene SATURABLE ABSORBER is an
  optical threshold nonlinearity — the optical activation function between weight-glass
  layers. Real, deployed tech (graphene saturable absorbers mode-lock lasers).
- WALL 2, dynamic INTERACTION (attention's photon-photon coupling): graphene plasmonic
  nonlinear gates give single-plasmon-level interaction — the coupling linear optics
  lacks (Calafell et al.).
So the machine wants: GAPPED/holographic crystal = MEMORY (keeps state), STATIC glass =
WEIGHTS, GRAPHENE = the NONLINEAR/INTERACT layer between them (activation + attention),
crystal = CERTIFIER. Graphene is not an alternative to the memory; it is the interaction
phase the three-phase doctrine already assigned it. "Instead" is the wrong word — graphene
does the job the memory crystal cannot, not the job it does.
