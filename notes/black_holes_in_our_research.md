# What are black holes in our research?

*2026-07-23, machine-algebra thread, answering the user. Prior corpus usage: none (grep:
"black hole" appears only in this session's two notes). The dictionary meaning is fixed
by the holographic-code literature verified this session (information_gravity_in_
crystals.md §2); this note states what that meaning DOES and DOES NOT pick out in our
own research. Citation pass: all references below CONFIRMED by a verification agent
(one attribution caveat noted). Tags as usual; sequel/Appendix-B grade.*

## 0. One-paragraph answer

In the verified dictionary, a black hole is a HIGH-RATE REGION: remove bulk tensors,
freed legs become horizon microstates, entropy grows with area — protection traded for
capacity; mass = information density. In our research black holes appear in exactly
three honest senses, and none of them is an object we build: (1) **the avoided phase** —
the black-hole move (raise rate, pack information, give up protection) is the design
anti-goal our theorems quantify; our codes are the flat, low-rate vacuum blocks, and a
proximity gap is a certified guarantee that the prover stayed in the vacuum phase;
(2) **an extremality rhyme** — black holes saturate the Bekenstein bound as MDS codes
saturate Singleton and perfect tensors saturate every-bipartition entanglement: the same
extremal shape with opposite orientation (the perfect tensor keeps the isometry, the
black hole deletes it); (3) **the quench** — the one organ doing black-hole-STYLE
physics: engineered scrambling, with a real theorem-grade literature bridge between
scrambling and cryptography (Brakerski, CRYPTO 2023). Exceptional primes are NOT black
holes (they are impurities: extra structure, anomalously LOW entropy), the gas phase is
thermal (already named), and the melting curve is NOT to be renamed "horizon."

## 1. The dictionary (fixed, verified)

HaPPY §6: a black hole = central tensor(s) removed; the freed legs are horizon
microstate degrees of freedom (≈ 4.9 bits per removed pentagon); entropy scales with
horizon area; Steinberg et al. (arXiv:2504.10386) reuse the same move as their
finite-rate "black hole" deformation to pack more logical qubits. Black hole = maximal
information density = protection traded for capacity. [VERIFIED lit]

## 2. BH-1: the avoided phase (what our theorems are about, seen gravitationally)

- The black-hole axis is the RATE axis. Our machine's distance from the black-hole limit
  is the blowup [μ_n : ⟨g⟩] = 1/rate (the code crystal strictly larger than the trace
  crystal). Low rate = wide vacuum margin.
- What our mathematics contributes, in this language [FRAMING over THM]: the
  quantitative account of how much protection survives at a given information density —
  the melting curve, Λ_max, and the proximity-gap chain are the "how far from collapse"
  laws of the flat phase. The certifying organ exists to PROVE the black-hole trade was
  never made: proximity testing literally checks the prover's word stayed close to the
  low-rate code.
- FENCES (all standing): do NOT rename the melting curve a "horizon" — it has its
  canonical thermodynamic name (condensate/gas, birthday-bound rhyme), and a third name
  would be pure pun surface [SUGGESTIVE at most, not promoted]. RT ↔ Λ_max stays
  [NUMEROLOGY]. The wedge/ghost retraction stands (erasure ≠ error): "list decoding
  beyond Johnson = inside the horizon" is the retracted category slip in gravity
  costume. Λ_max is an ERROR quantity; black-hole entropy is a RATE quantity.

## 3. BH-2: the extremality rhyme [FRAMING over VERIFIED lit]

Three saturators of information bounds:
- Black holes ATTAIN the Bekenstein bound S ≤ 2πER (Bekenstein, PRD 23, 287 (1981) —
  the paper states black holes "actually attain it"); entropy S = A/4 (proportionality:
  Bekenstein, PRD 7, 2333 (1973); the exact 1/4 coefficient is Hawking, CMP 43, 199
  (1975) — co-cite both, per verification).
- MDS codes attain Singleton (d = n − k + 1).
- Perfect tensors attain maximal entanglement across EVERY bipartition (AME).
Same extremal shape; OPPOSITE orientation: the MDS/AME object saturates while remaining
an isometry (protection intact — it tiles the vacuum), the black hole saturates by
deleting the isometry (freed legs, no protection). This is the same "same object,
opposite property" pattern as our RS-erasure-vs-list fence, one level up.

## 4. BH-3: the quench is the machine's engineered scrambler [ANALOGY, hooked to
verified lit and to corpus canon]

- Corpus hook (already canon): cipher_hash_design.md — the glass-maker recipe is
  ALTERNATION: "spread (crystal), scramble (quench), repeat" — diffusion = the linear
  MDS/NTT layer, confusion = the nonlinear quench layer, rounds = quench-and-spread
  cycles until no crystallinity survives (Poseidon's MDS + power-map rounds).
- The black-hole side of the same shape [VERIFIED lit]: black holes are conjectured the
  FASTEST scramblers in nature, t_* ~ β log S (Sekino–Susskind, JHEP 10 (2008) 065,
  arXiv:0808.2096); an OLD black hole returns deposited information almost immediately
  to a collector holding the early radiation (Hayden–Preskill, JHEP 09 (2007) 120,
  arXiv:0708.4025); the unitarity bookkeeping is the Page curve (Page, PRL 71, 1291 and
  PRL 71, 3743 (1993)).
- The theorem-grade bridge between scrambling and cryptography EXISTS in the quantum
  setting [VERIFIED lit]: Brakerski, "Black-Hole Radiation Decoding is Quantum
  Cryptography," CRYPTO 2023, arXiv:2211.05491 — existential equivalence between
  hardness of decoding Hawking radiation and quantum-cryptographic primitives
  (commitment, OT, EFI pairs). Lineage: Harlow–Hayden, JHEP 06 (2013) 085 (decoding is
  computationally hard); Aaronson, arXiv:1607.05256 (hardness from one-way functions);
  Kim–Tang–Preskill, JHEP 06 (2020) 031 (radiation as pseudorandom); Bouland–Fefferman–
  Vazirani, ITCS 2020, arXiv:1910.14646 (pseudorandomness vs complexity=volume — whose
  NO-BRIDGE status for IOP/SNARK purposes in our ledger is unchanged).
- PHRASING GUARD [per verification]: "black holes are nature's hash functions" is NOT a
  literature-backed phrase — the rigorous statements use one-way functions /
  pseudorandom states / crypto primitives. Say "scrambler," cite the above; never "hash
  function" as physics.
- FENCE: no information-LOSS reading. The modern lesson is unitarity (Page curve); the
  quench is deterministic compression-and-hiding, not loss. And our machine "proves/
  conceals (not encrypts)" — the opacity story stays as written.

## 5. What black holes are NOT in our research

- **Exceptional primes are anti-black-holes**: impurities with EXTRA structure and
  anomalously LOW entropy (planted-defect-like order), the opposite of a maximal-entropy
  object. They already have their name (exceptional prime / defect spectrum).
- **The gas phase** past the melting curve is THERMAL (Poisson, capacity law) — call it
  gas, not radiation.
- **The melting curve is not a horizon** (§2 fence).
- Nothing in the paper's soundness math changes; this note is ledger material.

## 6. One line

In the holographic dictionary our research is vacuum physics with a certified
no-black-hole guarantee: the theorems say how much protection the flat crystal keeps,
the verifier checks nobody traded it for capacity, and the only black-hole physics on
board is the quench — an engineered fast scrambler, with the scrambling↔cryptography
bridge now a real theorem elsewhere in the literature (Brakerski 2023), cited, not
claimed.

## References introduced by this note (agent-verified)

Bekenstein, PRD 7, 2333 (1973) + Hawking, CMP 43, 199 (1975) [S = A/4, co-cite] ·
Bekenstein, PRD 23, 287 (1981) [bound, attained by black holes] · Sekino & Susskind,
JHEP 10 (2008) 065, arXiv:0808.2096 · Hayden & Preskill, JHEP 09 (2007) 120,
arXiv:0708.4025 · Page, PRL 71, 1291 (1993) and PRL 71, 3743 (1993) · Harlow & Hayden,
JHEP 06 (2013) 085, arXiv:1301.4504 · Aaronson, arXiv:1607.05256 · Kim–Tang–Preskill,
JHEP 06 (2020) 031, arXiv:2003.05451 · Bouland–Fefferman–Vazirani, ITCS 2020,
arXiv:1910.14646 · Brakerski, CRYPTO 2023, arXiv:2211.05491.
