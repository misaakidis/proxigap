# arXiv:2512.00607 — holographic geometry of deterministic computation

*2026-07-24. Source read: arXiv abs/html v2; dependency
`arXiv:2508.14831`; comparison source read: Williams, STOC 2025,
`arXiv:2502.17779`. Scope: relevance to the quantum/holographic-machine
thread, not validation of the claimed complexity breakthrough.*

## Verdict first — [NO-BRIDGE] with a title-neighbour warning

**Logan Nye, “On the Holographic Geometry of Deterministic Computation”
(arXiv:2512.00607v2, 2025)** is a *classical deterministic-computation*
paper. It redescribes a claimed `TIME[t] ⊆ SPACE[O(√t)]` simulator as a
spacetime DAG whose interval summaries form an `O(√t)` active “holographic
screen.” It contains no quantum states, entanglement, QEC, RS/FRI, MDS/perfect
tensors, Mahadev primitives, or entangled-prover protocol.

The holography is therefore the generic **boundary-summary / replay**
metaphor, not the corpus's RS/MDS/QEC bridge. It does not alter any quantum
capability, soundness, or holographic-code claim. **Do not cite it as support
for AdS/CFT, quantum holography, quantum certification, or the crystal
machine.**

There is a neighbouring-name risk only: it occupies the same broad
“holographic computation/machine” vocabulary, so it reinforces the existing
advice to scope *Holographic Machines* explicitly as the corpus's
commit/quench/fold-certifier anatomy, not as a universal claim about all
holographic computation. This is not a collision with the established
holographic-QEC literature and needs no title change by itself.

## What it claims

1. For a deterministic multitape TM run of length `t`, partition time into
   blocks, summarize each interval by entry/exit control/head data plus a
   bounded interface window, and arrange summaries in a balanced computation
   tree.
2. Given an interval summary and time index, an asserted **Algebraic Replay
   Engine** regenerates an internal configuration. Consequently the paper
   states `K(C_τ | summary, τ)=O(1)` and likewise constant conditional
   Kolmogorov complexity for the whole interval history given its summary.
   This is conditional decompression, not an unconditional compression bound.
3. By calling the stored summaries plus replay window an active holographic
   screen, it reformulates the asserted simulation as a one-dimensional
   computational “area law” of `O(√t)`. A `d`-dimensional
   `O(V^{d/(d+1)})` extension is explicitly conjectural.

The paper says its technical input is the author's separate manuscript
**“TIME[t] ⊆ SPACE[O(√t)] via Tree Height Compression”**
(`arXiv:2508.14831`); the 2512 paper proves only the geometric /
Kolmogorov-language consequences conditional on that input.

## Status fence

- **Established prior art:** Ryan Williams, *Simulating Time With Square-Root
  Space* (STOC 2025; `arXiv:2502.17779`) proves
  `TIME[t] ⊆ SPACE[O(√(t log t))]` for multitape TMs, via implicitly defined
  Tree Evaluation and Cook--Mertz. This is the verified benchmark.
- **Not established here:** Nye's removal of the `√log t` factor is an
  unrefereed, author-dependent claim. This probe did not validate its height
  compression / replay proof; treating `O(√t)` as settled would be premature.
- The 2512 paper's “bulk vacuum” statement is a direct conditional
  Kolmogorov-complexity observation once an exact replay algorithm and its
  boundary summary are granted. It supplies no lower bound, minimality claim,
  quantum area law, or physical holography theorem.

## Corpus adjudication

| Corpus thread | relation | tag |
|---|---|---|
| `machine_quantum_capabilities.md` | no quantum resource or verification mechanism | **[NO-BRIDGE]** |
| `mahadev_inversion_probe.md` | no trapdoor/claw-free, dual-mode, or measurement-binding primitive | **[NO-BRIDGE]** |
| `quantum_diamantane.md` | no coherent isometry, QEC, or RS construction | **[NO-BRIDGE]** |
| `bell_soundness.md`, entangled FRI | no provers, nonlocal game, or entanglement | **[NO-BRIDGE]** |
| `ads_cft_connection.md` | shared boundary/bulk rhetoric only; no RS/MDS/AME/erasure bridge | **[GROUNDED rhyme]** |
| `hologram_memory_or_processor.md` | a classical summary/replay representation, not holographic-QEC logic | **[GROUNDED rhyme]** |
| “Holographic Machines” naming | adjacent generic usage; scope wording already protects the corpus | **[COLLISION with our title/claims: low]** |

**Disposition:** notes-only. No update to `machine_quantum_capabilities.md`
§G or the quantum synthesis: that ledger concerns actual quantum capabilities
and admitted technical bridges, neither of which this paper provides.

## Sources

1. Logan Nye, *On the Holographic Geometry of Deterministic Computation*,
   arXiv:2512.00607v2 (2025), abs/html read.
2. Logan Nye, *TIME[t] ⊆ SPACE[O(√t)] via Tree Height Compression*,
   arXiv:2508.14831 (2025), dependency read; unrefereed claim.
3. Ryan Williams, *Simulating Time With Square-Root Space*, STOC 2025,
   arXiv:2502.17779, Theorem 1.1 read.
