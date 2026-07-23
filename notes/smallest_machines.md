# Smallest machines (the minimality axis, at every level of the storyline)

*2026-07-23, machine-algebra thread. The user raised Shannon's 1956 question — the
smallest universal Turing machine, and the state↔symbol exchange. This note runs the
minimality axis through every level of the three-movement storyline. Citation pass by a
verification agent (strings and curve entries per its verdicts). Tags as usual;
sequel/Appendix-B grade.*

## 0. The point in one paragraph

Shannon's question ("how small can a universal machine be?") and Shannon's answer-shape
(a TRADEOFF: states exchange for symbols) both recur at every level we have built. The
Turing level has the state×symbol frontier (Minsky's 7×4; Rogozhin's curve; and the
honesty flag that the very smallest claims — Rule 110, Wolfram's (2,3) — buy their size
by WEAKENING the universality notion). The crystal level has the CA minimality lineage
(von Neumann's 29 states → Codd's 8 → Banks → Rule 110 on the 1D lattice). The von
Neumann level has the one-instruction computer (SUBLEQ: a single instruction is
Turing-complete). The crystallic level has the arithmetization-minimal CPUs (TinyRAM,
Cairo) — where Shannon's exchange REAPPEARS EXACTLY as the AIR width ↔ constraint-degree
↔ trace-length tradeoffs — and the verifying side has Freivalds' O(n²) matrix check as
the minimal certified computation. And the holographic level's atom was already
minimal: the ⟦5,1,3⟧ seed of HaPPY is the SMALLEST quantum code correcting an arbitrary
single-qubit error (a perfect code — it saturates the quantum Hamming bound) — the same
tensor we showed is also the LAST qubit perfect tensor. The atoms of our machine were
found by minimality searches in five different fields; the sequel can set the table.

## 1. The Turing level [VERIFIED lit; entries per the pass]

- Shannon: 2 states suffice (with enough symbols), 2 symbols suffice (with enough
  states), ONE state is impossible, and states exchange for symbols (Shannon, "A
  Universal Turing Machine with Two Internal States," Automata Studies, Ann. Math.
  Studies 34, Princeton 1956, 157–165).
- Minsky's 7-state 4-symbol UTM via 2-tag systems (Proc. Symp. Pure Math. 5, AMS 1962,
  229–238). Rogozhin's original seven-machine curve (TCS 168, 1996): (24,2), (10,3),
  (7,4), (5,5), (4,6), (3,10), (2,18). The CURRENT smallest standard-universal
  frontier (Neary–Woods improvements at four points; their survey TCS 410, 2009,
  443–450): **(15,2), (9,3), (6,4), (5,5), (4,6), (3,9), (2,18)**.
- THE HONESTY FLAG [load-bearing]: the smallest records depend on the universality
  DEFINITION. Standard universality (finite input, blank background) vs WEAK
  universality (infinite ultimately-periodic background): Rule 110 (Cook, Complex
  Systems 15, 2004, 1–40) and Wolfram's (2,3) machine (Smith, prize 2007; published
  Complex Systems 29(1), 2020; weak model AND publicly disputed by Pratt) are weakly
  universal. "Smallest" claims must state their universality notion — the same
  discipline as our tags: a smaller machine under a weaker definition is a DIFFERENT
  record, not a better one.

## 2. The crystal level (computers on lattices) [VERIFIED lit]

Minimality on the lattice is the CA lineage: von Neumann's 29-state
construction-and-computation-universal CA (1966) → Codd's 8-state reduction
(*Cellular Automata*, Academic Press 1968) → Banks (MIT thesis/MAC-TR-81, 1971): a
2-state von-Neumann-neighborhood CA that is COMPUTATION-universal (gates/wires on an
infinite prepared background — the weak-flavored caveat again) and a 4-state
rotation-symmetric CA that is strongly (construction) universal → the 1D floor, Rule
110 (2 states, radius 1, weakly universal). Langton's loops (Physica D 10, 1984,
135–144; 8 states) mark the other boundary: self-REPRODUCTION without universality —
dropping the universality demand buys enormous smallness. (Same honesty flag as §1,
in lattice form.)

## 3. The von Neumann level [VERIFIED lit]

The smallest stored-program architecture: the one-instruction-set computer — SUBLEQ
(subtract-and-branch), Turing-complete with a SINGLE instruction (URISC:
Mavaddat–Parhami, 1988). The instruction-set ↔ program-length exchange is Shannon's
state↔symbol exchange wearing the architecture costume: shrink the opcode alphabet,
pay in code length. [Exchange reading: FRAMING.]

## 4. The crystallic level (ours)

- The smallest arithmetization-friendly universal CPUs are a real, named lineage:
  TinyRAM (Ben-Sasson–Chiesa–Genkin–Tromer–Virza, CRYPTO 2013) — an ISA designed to
  MINIMIZE the arithmetized transition relation — and Cairo (ePrint 2021/1063), whose
  design goal is a minimal Turing-complete STARK-friendly CPU. The size measure is no
  longer states×symbols but (trace WIDTH w) × (constraint DEGREE d) × (trace LENGTH T)
  — and the Shannon exchange reappears exactly: AIR design trades width against degree
  against length (add columns to reduce degree; fold steps to trade length for width).
  [The tradeoff itself: industry-standard practice, stated in the Cairo/ethSTARK
  design literature — FOLKLORE-grade as a general theorem; no canonical "Shannon
  exchange for AIRs" paper exists, GAP-adjacent.]
- The verifying side's smallest machine: Freivalds' probabilistic matrix-product check
  (1977) — O(n²) verification of an n×n product, the ur-example of certified
  computation, and canon's own first step for the compute–certify hybrid
  (rethink_and_ideas.md #3: Freivalds over F_p of the quantization).
- Our spine constrains the smallest DOMAIN: the machine's crystal needs n = 2^k | p−1
  (f = 1) with the antipode (n even) and enough 2-adic depth for the fold tower — the
  smallest full-featured information crystal is small-n μ_n on an FFT-friendly prime;
  the smallest with a quasicrystal sibling is n = 8 (the φ(n)=4 trio). [EXACT per
  earlier notes.]

## 5. The holographic level [VERIFIED lit + this session's converse]

The HaPPY seed ⟦5,1,3⟧ is the SMALLEST quantum code correcting an arbitrary
single-qubit error — a perfect quantum code, saturating the quantum Hamming bound
(Laflamme–Miquel–Paz–Zurek, "Perfect Quantum Error Correcting Code," PRL 77, 198–201
(1996); Bennett–DiVincenzo–Smolin–Wootters, PRA 54, 3824–3851 (1996); found
independently by both groups). Combined with this session's converse (qubit AME stops at 6 legs):
the pentagon tensor is simultaneously the SMALLEST single-error-correcting quantum
code and the LAST qubit perfect tensor — minimal and maximal at once. The holographic
machine's atom sits at a doubly extremal point.

## 6. The closing table (Appendix-B panel candidate)

| level | smallest atom | found by |
|---|---|---|
| memory (algebra) | the flip-flop U₃ (3 elements) | Krohn–Rhodes 1965 |
| Turing machine | 7×4 standard / (2,3) weak — definition-dependent | Shannon's question, 1956→ |
| lattice computer | Rule 110 (2 states, weak) | Cook 2004 |
| stored-program ISA | SUBLEQ (1 instruction) | URISC 1988 |
| arithmetized CPU | TinyRAM / Cairo (minimal AIR) | 2013 / 2021 |
| certified computation | Freivalds' check (O(n²)) | 1977 |
| quantum protection | ⟦5,1,3⟧ (perfect; also the last qubit perfect tensor) | 1996 |

One line: *every organ of the machine has a known smallest atom, each found by a
minimality search in a different field — and Shannon's exchange (trade one resource
axis for another, universality invariant) is the shape all these frontiers share.*
[FRAMING; the table's entries are individually VERIFIED lit.]

## References introduced by this note (all agent-verified, exact)

Shannon, Automata Studies 34, Princeton (1956) 157–165 · Minsky, Proc. Symp. Pure
Math. 5, AMS (1962) 229–238 · Rogozhin, TCS 168 (1996) 215–240 · Neary & Woods, TCS
410 (2009) 443–450 [current standard frontier (15,2),(9,3),(6,4),(5,5),(4,6),(3,9),
(2,18)] · Cook, Complex Systems 15 (2004) 1–40 · Smith, Complex Systems 29(1) (2020)
[weak; Pratt dispute noted] · Codd, *Cellular Automata*, Academic Press (1968) · Banks,
MIT MAC-TR-81 (1971) · Langton, Physica D 10 (1984) 135–144 · Mavaddat & Parhami,
IJEEE 25(4) (1988) 327–334 [URISC/SUBLEQ] · Ben-Sasson–Chiesa–Genkin–Tromer–Virza,
CRYPTO 2013, LNCS 8043, 90–108, ePrint 2013/507 [TinyRAM] · Freivalds, Proc. IFIP
Congress 1977, 839–842 · Laflamme–Miquel–Paz–Zurek, PRL 77, 198–201 (1996);
Bennett–DiVincenzo–Smolin–Wootters, PRA 54, 3824–3851 (1996) · corpus:
von_neumann_algebra_map.md (U₃, KR), physical_crystal_of_the_domain.md,
ads_cft_connection.md addendum.
