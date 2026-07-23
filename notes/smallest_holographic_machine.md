# The smallest holographic machine, and the minimal quasicrystal experiment

*2026-07-23, machine-algebra thread, answering the user's double question. Part A is
BUILT and MEASURED this round (experiments/smallest_holographic_machine.py, all
assertions pass). Part B's experimental claims carry a citation pass (strings per the
verification agent). Tags as usual.*

## PART A — The smallest holographic machine we can build [MEASURED]

We built it. Every organ present, every parameter minimal:

| organ | minimal instance |
|---|---|
| field | F_17, p = 17 = Φ_8(2) |
| crystal (code domain) | μ_8 = ⟨2⟩ — the quasicrystal-sibling domain, f = 1 |
| record M (temporal lattice) | μ_4 = ⟨4⟩, four rows |
| CA (program) | one register, x_{t+1} = x_t² — the fold AS the program |
| hologram | LDE of the trace onto μ_8, rate 1/2: trace [3,9,13,16] → [3,15,9,15,13,13,16,15] |
| vitreous organ (quench) | SHA-256 Merkle roots + Fiat–Shamir challenges |
| certifying organ | composition quotient Q = (f(4x) − f(x)²)/Z + FRI tower 8 → 4 → 2 → 1 |
| ports | diffraction queries (exercised exhaustively AND sampled; tamper caught) |

**Measured proof: 23 field elements (4.09 bits each, ≈ 94 bits of field data) + 5
commitment roots; 2 commitments, 3 fold layers.** The honest line ships with it:
structurally complete, cryptographically toy — at rate 1/2 one query catches a cheat
with probability ~1/2, and a 4-bit field makes Fiat–Shamir grindable in microseconds.
This is the hydrogen atom of holographic machines: the anatomy, not the armor.

**Why the smallness is honest pedagogy and not a capability:** trust grows back along
exactly the axes our theorems price — log p per decimation step (norm rigidity [THM]),
the proximity gap per query, n for capacity. The smallest machine is where all three
meters read zero; the paper's content is the pricing of the climb out.

**The constellation on (8, 17)** [EXACT facts, decorative — no unity claim]: 17 =
Φ_8(2) = N(2 − ζ_8) (why 2 generates μ_8 mod 17); 17 ≡ 1 mod 8 (f = 1: complete
splitting — the whole octagon visible); and 17 + 12√2 = (1+√2)⁴ (Pell: 17² − 2·12² = 1
— asserted in the script), so the machine's prime is simultaneously the norm of the
shifted domain generator and the integer shadow of the fourth power of the
Ammann–Beenker inflation unit. The smallest machine's prime is woven into ℤ[ζ_8] three
ways.

**Quantum context** [VERIFIED lit]: the smallest holographic-code object is a single
pentagon — the ⟦5,1,3⟧ seed (smallest single-error quantum code, last qubit perfect
tensor; smallest_machines.md §5) — and it has been physically realized twice over:
NMR (Knill–Laflamme–Martinez–Negrevergne, PRL 86, 5811 (2001), crotonic acid) and
superconducting qubits (Gong et al., Natl. Sci. Rev. 9, nwab011 (2022)). The smallest UNIVERSAL
holographic processor is Steinberg et al.'s two-seed heterogeneous construction
(Steane ⟦7,1,3⟧ + QRM ⟦15,1,3⟧ layers) — unbuilt. So: smallest holographic memory =
5 qubits, built; smallest holographic processor = a 2025 preprint, not yet matter;
smallest holographic CERTIFIER = 23 field elements on (8,17), built this morning in
~250 lines.

## PART B — Minimizing the quasicrystal in an experiment

**The fence first [load-bearing, VERIFIED]:** no finite experiment contains "a
quasicrystal." Any finite patch of the Ammann–Beenker tiling also occurs in PERIODIC
approximants — obtained by replacing √2 with its continued-fraction convergents 1/1,
3/2, 7/5, 17/12, 41/29, … (Duneau–Mosseri–Oguey, J. Phys. A 22, 4549 (1989); the
numerators are half-companion Pell numbers, the denominators Pell numbers proper) —
and the arrow decoration that FORCES aperiodicity is inferable only from the infinite
tiling (Baake–Grimm; Jagannathan et al. 2024). Aperiodicity is a property of the
GENERATIVE RULE (the window, the four beams), never of a patch. "Minimize the quasicrystal" therefore means: choose which
quasicrystalline PROPERTY to witness, then minimize ITS witness:

1. **The forbidden star (8-fold diffraction).** Smallest witness: a single vertex star
   — tens of sites — whose far field shows eightfold peaks. Platforms, smallest first:
   a 4-beam holographic exposure (one shot, Mao et al. 2006 method); femtosecond
   waveguide arrays; tweezer atoms (a Penrose-geometry array of 225 atoms already
   exists — Holman et al. 2025, geometry-only); the 4-beam optical lattice (the
   potential is quasiperiodic globally from the first photon).
2. **Self-similarity (one inflation step).** Smallest witness: a patch plus its
   σ-inflated image — two generations of tiles; the measurable is the scale factor
   1+√2. (Matter-wave diffraction saw the self-similarity spectrally with a small
   cloud — Viebahn 2019.)
3. **The phason (internal-space handle).** Smallest witness: the ELEMENTARY FLIP —
   EXACTLY THREE TILES (one square + two 45°-rhombi in a hexagon, cyclically
   permuted), equivalently ONE interior vertex hopping between its two allowed
   positions in the 4D lift; this single move is the ergodic elementary step of the
   octagonal random-tiling ensemble (Destainville, PRL 88, 030601 (2002); Jagannathan
   et al. 2024). Single-digit atom counts in tweezers; and phasonic drive is
   demonstrated hardware on eightfold optical lattices (Neely/Yale 2026). The reading
   writes itself [FRAMING, one line]: a two-position vertex is the quasicrystal's own
   flip-flop — the elementary flip is one phason hop in the parent, the geometric
   sibling of toggling one bit.
4. **The parent's rank (the 4D walk).** Arguably the minimal QUANTUM witness: one
   coherent atom's short-time diffraction dynamics is already a continuous-time
   quantum walk on ℤ⁴ (Viebahn 2019, their own language) — a single particle
   witnesses the rank of ℤ[ζ_8].
5. **Many-body properties (localization, Bose glass, inherited Chern response).** No
   minimal version exists — these are thermodynamic/asymptotic claims needing 10³+
   sites [honest negative].

**The pairing line [FRAMING, sequel demo idea]:** the minimal machine (Part A) and the
minimal quasicrystal witness (one star, one flip, one inflation) are the two smallest
shadows of the SAME ℤ[ζ_8]. A tabletop pairing — a four-beam octagonal exposure next
to the 23-element proof — would put both shadows of one parent on one bench: the
smallest matter that carries our symmetry, beside the smallest machine that certifies
with it.

## References introduced by this note (all agent-verified, exact)

Knill–Laflamme–Martinez–Negrevergne, PRL 86, 5811–5814 (2001) [NMR ⟦5,1,3⟧] · Gong et
al., Natl. Sci. Rev. 9, nwab011 (2022) [superconducting ⟦5,1,3⟧] · Destainville, PRL
88, 030601 (2002) [3-tile elementary flip, ergodic move of the octagonal ensemble;
NOT Tang PRL 64, 2390 — that is 3D icosahedral, mis-citation fenced] · Jagannathan et
al., Israel J. Chem. (2024), arXiv:2308.07701 [AB properties + square approximants] ·
Henley, in *Quasicrystals: The State of the Art* (1991) [random tilings] ·
Duneau–Mosseri–Oguey, J. Phys. A 22, 4549–4564 (1989) [Pell-convergent approximants] ·
Baake & Grimm (2013) [repetitivity; arrow forcing] · Pell arithmetic verified in-script
((1+√2)⁴ = 17+12√2; 17²−2·12²=1) · corpus: smallest_machines.md,
physical_crystal_of_the_domain.md (+ addendum), quantum_capabilities_shadow_simulator.md,
names_and_the_quasicrystal_sibling.md · experiments/smallest_holographic_machine.py
[MEASURED, all assertions pass].
