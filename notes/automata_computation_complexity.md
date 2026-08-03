# Automata, computation, complexity — the band from both
# directions and arrows

Orchestrator note (2026-08-03, user: "queue reasoner an updated
view from automata, computation and complexity. see the band from
both directions and arrows"). Feeds R179 (after R178). This round
also DISCHARGES two standing debts: P5 (the automaton menu item)
and the one item R124's banked text left unreached — quoted
verbatim from the ledger: "Automaton/AIR dynamics is NOT
adjudicated, the one inventory item this round did not reach."
Per the new brief discipline (reasoner_ideas.md rec. 3), banked
text is QUOTED where I have it and marked PARAPHRASE where I do
not. Not banked.

## 1. The two arrows, machine-typed

The direction discipline is now load-bearing (R172's kill was a
direction error: pushforward halves, pullback doubles). Apply it
to computation:

- FORWARD (the fold, pushforward): every configuration has exactly
  ONE image — the machine is DETERMINISTIC. PARAPHRASE of R157
  (verify verbatim): the future is determined, the past ambiguous.
- BACKWARD (the unfold, pullback): every point has TWO preimages —
  the reversed machine is NONDETERMINISTIC, branching 2 per step.
- THE CANDIDATE IDENTITY (the round's sharpest new item):
  determinizing a nondeterministic machine costs the SUBSET
  CONSTRUCTION — an exponential blow-up in states. In-model,
  making the past determinate costs exactly the LEDGER (the erased
  bits; R157's conservation law ACCESSIBLE + LEDGER = log₂C(n,t),
  PARAPHRASE — verify). **Adjudicate: is the determinization
  blow-up the ledger — reversing the arrow priced in states =
  the erased information priced in bits?** If the counts align
  exactly (2 preimages/step vs 1 bit/step at the right granularity)
  this is a stitch; if they misalign, the misalignment is the
  result (R170's ratio-shape precedent).

## 2. The fold as MINIMIZATION (the forward face's name)

The fold merges exactly the antipodal pairs x, x+n/2 — and those
are precisely the points NO SURVIVING TEST SEPARATES: every even
character takes equal values on them (σ-invariance; the even rows
are the tests that survive the step). Quotienting states by
"indistinguishable under all remaining observations" is the
MYHILL–NERODE quotient — automaton MINIMIZATION. **Candidate
placement: the fold is state minimization with respect to the
surviving observables; the odd sector is the distinguishing-test
set the minimization discards.** This composes with the tomography
result (notes/mult_tomography.md): block pairs are IDENTICALLY
ZERO on the odd sector — invisible to the discarded tests — while
sporadics are exactly what the discarded tests saw. Adjudicate
with the fences: minimization vocabulary is a lens; cite R144
(Petz/conditioning) as the information-side twin.

## 3. The band from both directions

- READ DOWN (verifier direction, with the arrow): in tower
  coordinates the band is a PER-LEVEL acceptance condition —
  quoted verbatim from the banked R159 row: "THE STACK IS RIGID
  IFF ROW 1 VANISHES CORRECTLY AT EVERY LEVEL." A condition of the
  form "nothing bad happens at any level" is a SAFETY property in
  the automata-theoretic sense (vs liveness). **Candidate: the
  band, read with the arrow, is a safety automaton on the layer
  stream — the FRI verifier is its acceptance run.** (R39's AIR
  round is the prior art for computation-on-the-machine; consult.)
- READ UP (prover/genesis direction, against the arrow): building
  a band configuration is constraint satisfaction along the
  branching unfold — the prover chooses preimages; a completed
  choice is an ACCEPTING RUN of the nondeterministic machine.
  Sporadic solutions are accepting runs that exist ONLY mod p —
  the char-0 machine rejects, the char-p machine accepts (W_p ⊋ W
  in machine costume). COUNTING LAW EXPLICIT: this is a lens on
  family B; phrase-only, zero bits, until something passes the
  gate.

## 4. The complexity inventory, updated against the walls

The three walls are already complexity statements; quote them, do
not soften them:
- R124 (verbatim from the ledger): "PROVING THE ROUTE WORKS WOULD
  DISPROVE HARITH … RAPID-MIXING-PLUS-CONCENTRATION IMPLIES
  NOT-HARITH … The Jerrum-Sinclair route is NOT a route to proving
  the conjecture, IT IS A CANDIDATE REFUTATION STRATEGY." Also
  banked there: the natural-proofs fence "does not fire" (circuit
  lower bounds vs algorithms — "the two must not be conflated in
  the negative ledger").
- R126 (verbatim): "AN INDEX IS A TOTAL … PROTECTION IS EXACTLY
  WHAT MAKES IT BLIND … THE CRYSTAL HAS NO PROTECTED INDEX THAT
  SEES HARITH -- THERE IS NO BPS SHORTCUT TO THE PRIZE." And the
  closing triple: "THREE SHORTCUT CLASSES, THREE INDEPENDENT
  WALLS -- symmetry, second moment, and totals/split."
- R111 (PARAPHRASE — verify): every symmetry compressor totals
  tens of bits against a ~10^6-order deficit.
Prior computational rounds to consult and re-cite rather than
restate: R74 (complexity in the crystal), R92 (decidable-but-TOWER;
NbE as escape-by-semantic-evaluation), R136 (PIT/HC), R29
(no-complexity-floor, cited inside the frustration row), the NP
note (notes/np_problems_and_succinct_proofs.md).

## 5. The automaton question itself (P5, and R124's unreached item)

What R124 adjudicated was dynamics-as-Markov-layers; what it left
unreached is AUTOMATON/AIR dynamics: a transition FUNCTION on
configurations whose trace the tower certifies. The design law
L0–L6 (R169b/c — quoted status: "THE LAYER REMAINS UNOPENED, WITH
ITS EMPTINESS RULED OUT AT THE GENERATOR LEVEL") now exists;
adjudicate the automaton item AGAINST that law: does a
configuration-dependent local transition rule (R124's converted
constraint from R105's no-symbol: "any added local generator must
be CONFIGURATION-DEPENDENT") satisfy L0/L5/L6, or does the
automaton item die on the same conditions the layer's opening
waits on? Either verdict closes P5 with a reason.

## For R179 (after R178)

(a) BANK the two-arrows machine typing (§1): deterministic
forward / 2-branching backward, with R157 consulted verbatim; then
ADJUDICATE the determinization-cost = ledger identity — exact
alignment or the misalignment as the result. (b) ADJUDICATE the
fold-as-minimization placement (§2): antipodal pairs =
Myhill–Nerode classes of the surviving tests; the odd sector = the
discarded distinguishing set; stitch to R144 and to the
tomography's block-degeneracy theorem; minimization vocabulary
fenced as lens. (c) BANK the band's two readings (§3): safety
automaton down the tower (R159's verbatim row-1 condition; R39
consulted); accepting-runs-mod-p up the tower with the counting
law EXPLICIT (family B lens, zero bits). (d) UPDATE the complexity
inventory (§4): re-cite the three walls verbatim (quotes above,
verify against the ledger); place any new automata-theoretic
phrasing on the correct side of the natural-proofs fence per
R124's non-conflation instruction. (e) CLOSE P5 (§5): adjudicate
automaton/AIR dynamics against L0–L6; either verdict closes the
menu item with a reason — this discharges R124's explicitly
unreached inventory item. (f) Fences: verdict lines throughout;
counting law on every band phrasing; no route claims; nothing
feeds BIT-GAIN without the gate; append-only §R179; corpus tools
only, lint 0; explicit pathspecs; standard trailer.
