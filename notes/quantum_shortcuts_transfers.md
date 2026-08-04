# Quantum shortcuts and cross-part transfers — the structural
# NO, the Petz-tightness, and the one non-vacuous register

Orchestrator note (2026-08-04, user: "do you see any quantum
shortcuts, new quantum algorithms using transfers across the
crystal parts?"). Prize-track — counting law is the SPINE of
this round, not a fence at the end. Feeds R235 (after R234).
The honest answer is a structural negative with a mechanism, plus
one register-only frontier. Consult duties: R234 (in flight — the
QFT-native / Grover-refutation-lane / phase-estimation-exact
split; consume it first), R124 (THE FPRAS INVERSION — success is
refutation; the load-bearing fence), R144 (Petz recovery, Stine-
spring dilation, fidelity exactly 2^{−B}), R211 (Ornstein
vacuity — a quantum tool that inputs its own answer gives
nothing), R135 (Johnson scheme, the pair space, the S_n
symmetry — the nonabelian register), R112 (the count crashes to
0), R185 (Shor kills interior, cusp survives), R167 (parts map),
R220 (the two observers), R74/R92 (complexity; decidable-but-
TOWER). Not banked.

## 1. THE STRUCTURAL NEGATIVE (the centerpiece): every quantum
##    shortcut TO THE PRIZE is R124's refutation lane, for a
##    reason

Quantum advantage has exactly two engines: (A) HIDDEN STRUCTURE
(the QFT/HSP family — exponential speedup when a period/subgroup
is hidden) and (B) UNSTRUCTURED SEARCH (Grover — quadratic
speedup over search-space SIZE). The crystal defeats both AT THE
PRIZE, and the defeats are already banked:
- (A) IS VACUOUS: the crystal's subgroup structure is EXPLICIT —
  the tower μ_d ⊂ μ_n is known in closed form (R234's abelian-HSP
  placement). There is nothing hidden to find, so the QFT/HSP
  speedup has no purchase — the same shape as R211's Ornstein
  (a classification theorem that inputs its own conjugacy gives
  nothing). **No hidden-subgroup shortcut exists because nothing
  is hidden.**
- (B) MISSES THE DIFFICULTY: Grover speeds the search-space
  SIZE, but the prize's difficulty is CONCENTRATION — the
  sporadic count crashes to ZERO (R112), and a √N speedup over a
  space with zero solutions finds nothing faster (R234's
  sparsity-vs-size point). Worse, R124's inversion fires: a
  quantum finder/counter that CONCENTRATED on the sporadics
  would DECIDE harith in the DISPROVE direction — its success is
  a refutation, not a proof.
- THE SYNTHESIS SENTENCE to adjudicate (counting law explicit,
  ZERO BITS): **no quantum shortcut to the prize exists that is
  not a refutation attempt — because quantum advantage needs
  hidden structure (the crystal's is explicit) or a size-bounded
  search (the crystal's difficulty is the count's collapse, not
  the space's size), and any tool that beat the collapse would,
  by R124, disprove the conjecture.** This is a NO with a
  structural mechanism — the strongest form of the answer — and
  it composes three banked results (R234 + R211-vacuity + R124).
  It is a lens on family B, no route, no BIT-GAIN.

## 2. CROSS-PART TRANSFERS — the Petz-tightness (quantum
##    coherence does NOT beat the ledger)

The parts map (R167) has the fold transferring content from the
odd/angular rows to the ledger (erasure). The natural quantum
question: can a COHERENT fold — the unitary Stinespring dilation
of the fold channel — preserve what the classical fold erases,
transferring it back across parts?
- The banked answer is already the bound: R144's Petz recovery
  IS the optimal cross-part transfer back, and its fidelity is
  EXACTLY 2^{−B}. The Stinespring dilation stores the erased
  content in the environment (the ledger IS that environment),
  and the best recovery — quantum or classical — is Petz.
- **Candidate: quantum coherence does not beat the ledger — the
  Stinespring "unfold" recovers erased content only to fidelity
  2^{−B}, the same bound the classical Petz map achieves, because
  the erased bits went to the ledger environment and no unitary
  on the system alone reaches them.** The Landauer cost (R142) is
  the quantum cost too. A genuinely NEW quantum statement (the
  bound is quantum-TIGHT, not just classically), banked as a
  no-shortcut on erasure recovery; type against R144's exact
  fidelity form (it may already be the quantum statement — if so,
  stitch and say so).

## 3. THE APPLIED (NON-PRIZE) TRANSFERS — honest, and mostly no
##    advantage either

- QUANTUM + STARK: the QFT is native (R234), so a quantum FRI
  verifier could run the fold tower in superposition — but the
  classical verifier is ALREADY cheap (polylog; that is the
  point of STARKs), so there is no problem for quantum to
  accelerate. No advantage; state it.
- THE CRYPTO STAKE is R185, re-cited not re-derived: Shor kills
  the INTERIOR (factoring/DLOG — Frobenius-freedom crypto), the
  transparent CUSP survives. That is the one real
  quantum-vs-crystal transfer with a verdict, and it is banked.
- The two-observer transfer (R220): entangling the syndrome
  reader and the querier is a protocol question, not a shortcut
  — registered as a possible applied capability (delegated/
  verified quantum computation shape), NOT a prize item; fence
  and move on.

## 4. THE ONE NON-VACUOUS REGISTER (fenced hard, NOT claimed)

The prize's difficulty defeats the ABELIAN quantum toolkit (§1).
The one place "new quantum algorithm" is not immediately vacuous:
the NONABELIAN HSP is OPEN in the literature (the scan: dihedral
→ lattice problems, symmetric → graph isomorphism), and the pair
space / Johnson scheme carries a NONABELIAN symmetry (S_n on the
n coordinates — R135). REGISTER-ONLY QUESTION: is there a
nonabelian hidden-subgroup structure in the pair space's symmetry
that a (hypothetical, unknown) nonabelian-HSP algorithm could
exploit? EXPECTED it lands on the walls too (the pair space IS
the prize object; any such algorithm's success would re-trigger
R124's inversion), and no nonabelian-HSP algorithm is known
anyway — so this is a REGISTERED open direction, maximally
fenced, NOT a claim and NOT a route: it is named only so the
"structural NO" of §1 is honest about its ONE gap (§1 defeats the
abelian toolkit; the nonabelian toolkit is empty in the
literature AND would face the inversion). Counting law: zero
bits; the register's value is completeness of the negative.

## For R235 (after R234)

(a) CONSUME R234 (its QFT-native/Grover-refutation/phase-exact
verdicts are §1's inputs — do not re-derive them). (b) BANK §1's
structural NO: the two-engines defeat (hidden-structure vacuous
via explicit tower + R211-vacuity; size-search misses via R112 +
R124-inversion); the synthesis sentence with counting law
explicit, ZERO BITS, no route — this is the round's product and
it is a strong honest negative. (c) ADJUDICATE §2's
Petz-tightness: the Stinespring-unfold-bounded-by-2^{−B} claim
against R144's exact fidelity (new quantum statement or stitch —
say which); the Landauer-cost-is-quantum-too corollary. (d) BANK
§3's applied triage (STARK no-advantage; R185 re-cited; the
two-observer protocol registered not claimed). (e) REGISTER §4's
nonabelian frontier — fenced, not claimed, its value is the
negative's completeness; the inversion re-cited as why it too
would be a refutation lane. (f) Fences: counting law is the SPINE
throughout (prize-adjacent everywhere); two-row on the crypto
stake; nothing feeds BIT-GAIN; append-only §R235; corpus tools
only, lint 0 count-gated; explicit pathspecs; standard trailer.
