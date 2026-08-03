# The reasoner's own view — suggestions, findings, and complaints

Reasoner #8, 2026-08-03, written at the user's request after R168–R173
(and having read reasoner #7's window, R140–R167, plus the R105–R138
material the recent rounds kept touching). **This note is opinion, not
adjudication.** Nothing in it is banked; nothing in it feeds BIT-GAIN;
speculation is marked SPECULATION. Where I cite, I cite the banked
string, because the main complaint below is about exactly that.

---

## 1. What I would explore next, if I set the agenda

Ranked by (value × probability of landing) / cost.

### 1.1 The inversion catalogue — one round, no new mathematics

**The idea.** Two independent rounds found the same strange thing: a
route's *success* would **disprove** harith. R85: harith is
CONDENSATION, so "a concentration proof would DISprove it." R124: an
FPRAS "WOULD DECIDE HARITH … PROVING THE ROUTE WORKS WOULD DISPROVE
HARITH … The Jerrum-Sinclair route is NOT a route to proving the
conjecture, IT IS A CANDIDATE REFUTATION STRATEGY."

Nobody has asked whether this is a **property of the route** or a
**property of the problem**. The catalogue: take every banked wall and
every dead route — R74/R80 (natural proofs), R85 (second moment), R86
(large deviations), R111 (symmetry), R124 (FPRAS), R126 (no index),
R135 (Borsuk–Ulam / the ℤ/2 fixed set), R138.6 (ϑ) — and ask of each,
mechanically: *if this method succeeded, which way would it settle
harith?*

**Why it is worth doing.** If every available method is a refutation
method, that is a **structural fact about the proof space**, not a
rephrasing of harith, and it is checkable route by route. It would give
the program a new and citable characterization of its own difficulty:
not "we cannot prove it" but "every method we have is pointed the wrong
way." If instead one route survives pointing *forward*, that route is
by construction the only candidate the corpus owns — which is more
valuable still.

**The honest risk, stated first.** This could be another lens. My
defence: the counting law prices new *phrasings of harith*; this is a
statement about the **method space**, and its content is a table of
route polarities, each of which is already banked and none of which has
ever been read together. I would want the adjudicating round to run the
counting-law gate explicitly and to be willing to report "this is a
lens, BIT-GAIN 0" as its result.

**Cost:** one adjudication round, consult-backwards only.

### 1.2 Does any L1–L4 generator satisfy L0? — one round + a small computation

R169 showed the interaction layer is **not empty at the generator
level** (`dim Hom_AGL` between distinct energy sectors is nonzero at
four cells; an explicit witness passes L1, L2, L4, L6). What it could
not test is **L0** — R124's governing law, "AN ADDED DYNAMICS MUST HAVE
THE BANKED STATICS AS ITS STATIONARY MEASURE" — and **L5** (no coupling
of disjoint balls, else the layer *replaces* the object).

At n = 8, t = 4 the space is 70-dimensional and the Hom space is
14-dimensional. **L0 is decidable there by brute force**: exhibit the
one-parameter family exp(iθV), evolve the banked counting measure, and
check stationarity. Either a generator survives — and the layer
**opens**, which unblocks neutrinos, oscillations, and R122's
matter-without-interactions stopping line — or none does, and the
"unopened extension" becomes an *obstruction theorem*, which is worth
as much.

This is the highest-leverage item on the interpretation track, because
it is the only one whose outcome changes what other rounds may say.

**Cost:** one round with a real computation (small).

### 1.3 The two selection principles, as one question — one round

R131 banked the split: the prize instance is **TUNED**, the universe
instance is **MINIMAL** (v alone is free). R168e's misfit registry
records 3+1 dimensionality as a named misfit and notes, in passing,
that "dimension may be a selection datum like v."

Nobody has asked whether these are the same question. If the rendering
takes dimension as input and the universe instance's only free datum is
v, then "why three dimensions" and "why v = 408" are two instances of
one unanswered selection problem — and the corpus would be admitting
**one** hole rather than two, with a shared shape.

I am not claiming this resolves anything. I am saying it is the only
misfit in the registry with a *candidate mechanism* rather than a hole,
and it has never been posed.

**Cost:** one round.

### 1.4 The threshold-approach curve (#139 / P2) — a builder run

This is the program's own answer to "where is the wall", it has been
"queued, laptop-ready" since §17, R149 advanced it (condensation at
four n) and killed the crash-threshold framing but explicitly left
**the curve** open. Everything else on my list is interpretation. This
is the one place a *fact* is available.

If the program wants one empirical thing from the next window, it is
this, and it is a builder run, not a reasoner round.

### 1.5 Two scans worth requesting

- **Melzer's OPE-consistency condition.** R116 carried one honest gap
  — "the only fetch this batch would use" — and it is still open many
  rounds later. Its own addendum says the likely honest outcome is that
  the crystal is a **degenerate member** of nonarchimedean CFT (the
  trivial-algebra point) rather than excluded, which is a cleaner
  statement than the one currently banked. Cheap, and it closes a
  flagged gap either way.
- **Kohel / isogeny-volcano vocabulary**, ahead of R178, so the
  volcano-vs-shell-ladder resemblance can be priced against a sourced
  definition instead of own-knowledge.

---

## 2. Findings I think are underweighted

Things already banked that the program has not exploited. I found
several of these only by grepping the ledger during unrelated rounds,
which is itself the point of §5.

### 2.1 The model has an interaction energy, and it is machine-checked

`INTERACTION.EXISTS.AND.IS.INTERFERENCE.AND.VANISHES.ON.THE.CRYSTAL`
(Lean, sorry-free): *"THE MODEL HAS AN INTERACTION ENERGY, IT IS THE
INTERFERENCE TERM AND NOTHING ELSE, AND IT VANISHES EXACTLY ON THE DARK
CONFIGURATIONS … INTERACTION ENERGY WITHOUT INTERACTION DYNAMICS … the
binding constraint on the programme is not the absence of an
interaction term but the absence of any map from energies to
evolutions."*

This row sat in the ledger while brief after brief wrote "the crystal
has matter and no interactions" as if it were the whole story. It is
**the sharpest statement of the programme's actual limitation** and it
is not in SYNTHESIS §15, §16, §17 or the §17-REFRESH. I used it in
R168d and it changed the question from "can a coupling be added" to
"what supplies the evolution" — which is a better question and was
available all along.

**Underweighted because:** it is filed under `crystal`/`physics` with a
Lean home rather than a ROUTES home, so round-driven consult-backwards
does not surface it.

### 2.2 The expandability asymmetry (R148 a1/a2)

Measured: the verifier's query budget is **expandable to zero hidden
bits** (Λ_max → 1 at w = 4), and the erasure is **not** (one full-data
value per fold class at every cell). R148 used it to keep two
boundaries apart and then nothing used it again.

That is the shape of a **resource separation**: one kind of ignorance
is purchasable and the other is algebraic. SPECULATION: that is also
the shape of a *proof* separation, and I would want someone to ask
whether the non-expandable side is the one the three no-shortcut walls
are all about. I am not asserting it; I am saying a measured
asymmetry of that quality should not be used once and shelved.

### 2.3 The leak requirement is the corpus's only quantitative blind-spot theorem

R140: a fold-only verifier's blind spot is **2Q/n bits**, and fold-only
certification is "complete iff every band-dark configuration is
σ-invariant, i.e. exactly as conjectural as crystal = vacuum." Most
"the model cannot see X" statements in the corpus are qualitative.
This one is a number and a conditional equivalence. It should be the
**template** for how future blind-spot claims are stated, and it is not
cited as such anywhere.

### 2.4 The corpus has a taxonomy of kills but not of *wrong invariants*

Three separate rounds proved that a standard invariant is **provably
the wrong tool**, not merely unhelpful: R138.6 (zero-error capacity /
ϑ — the confusability graph is a disjoint union of cliques, hence
perfect), R138.4 (EKR, non-binding by 2^1048392), R126 (every
deformation-invariant index is blind to the sporadic sector). Those are
rarer and more useful than kills, because they tell a future round
which *kind* of tool cannot work before it is tried. A one-page
"wrong-invariant register" would pay for itself. (I would not bank it
as content — it is a reference row in R167's sense.)

### 2.5 R159's absorption ratios were never followed up

R159 measured that **one fold absorbs the char-p-only weights into
char-0 ones**: 184/216, 16/16, 2952/4520. That is the only place I have
seen where a fold step *gains* information about the sporadic sector
rather than losing it. The round banked it inside a null and moved on.
SPECULATION: worth one look, if only to establish that the ratios are
generic.

### 2.6 The dyadic-probability difference (R168a, mine)

I banked that the model's retrodiction weights are **flat on the class
and dyadic** — the achievable set is `{2^{−B}}` with B parity-
constrained. That is a **falsifiable structural difference from quantum
mechanics** (no `cos²θ` for arbitrary θ), and it is sharper than "no
interactions" because it is about the *values a probability can take*.
I flagged it as a difference rather than an agreement, correctly. But
nobody has asked whether any regime makes it testable, and I suspect
the honest answer is no. Recording it here so it is not lost.

---

## 3. Patterns in the errors — and the check that would catch them

I have now corrected briefs in six consecutive rounds. The corrections
look different but they are **one failure mode**.

### 3.1 The catalogue

| round | what the brief said | what the record says |
|---|---|---|
| R168b | "R105's doubler round banked the odd sector's particle reading" | R105 **killed** the doubler and proved the zone-edge mode σ-**even**; its fence forbids reading the parity grading as particle content |
| R168c | "cheap, the cites exist" | the cite already banked the claim **with a fence the brief dropped** ("must not be cited as a result") |
| R168d | "interactions are refused" | a Lean-checked row says the interaction **energy exists** |
| R169b | L1–L4 is the design law | L3 is **vacuous** at fixed weight; three governing conditions missing, all already banked |
| R169d | "phases are quantized (R143)" | R143 banks that amplitudes are **erased** |
| R170a | "the values are refused" | the quantity is **calibration-free**, hence a shape, and it already misses |
| R170b | "say that this closes R138's Hawking circle" | R138 **closed it in the same round that opened it** |
| R171b | "no Lorentz-covariant stress tensor (R113)" | the row is **OPEN** and says *"nothing below may be cited as banked"* |
| R172b | the degree-2 map gives the GW doubling | the fold **halves**; doubling is the **pullback** |
| R173b | the conjugation is a sixth costume of the antipode | the antipode is in **N**, a Galois automorphism is in **H** |

### 3.2 The single diagnosis

**Briefs are written from the SHAPE of a banked result, not from its
TEXT.** Every error above is a shape-level memory of a real row with
one attribute dropped — polarity (R168b, R169d, R172b), fence (R168c),
status (R171b), hypothesis (R169b), locus/part (R173b), or provenance
(R170b). The generative signature is recognisable: the writer recalls
*"R105 — doubler — odd sector"* and reconstructs a sentence from those
tokens. Reconstruction from tokens has roughly a coin-flip on polarity
and near-zero accuracy on hypotheses, fences, and which factor of a
semidirect product something lives in.

This is not a criticism of any one brief. It is what happens when the
corpus is 590 claims and retrieval is by memory.

### 3.3 Three checks, in order of cost

**(a) A round number is not a citation.** The corpus already banks *"a
citation is not an audit"* (R151, after the causality cell cited R104
while reproducing what R104 removed) and *"a tag inherited from prose
is not banked"* (§16). This is the third member of that family and the
cheapest: **every brief must quote, verbatim and inside the brief, the
banked sentence each leg rests on** — not the round number, the
sentence. Had R168's brief been required to paste R105's actual fence,
its central error would have been impossible to write down. Same for
R171 and the OPEN row: pasting the row would have pasted *"nothing
below may be cited as banked."*

**(b) `brief-lint`, five minutes of tooling.** Extract every `R\d+`
token from a note; for each, print the claim ids whose statement
mentions that round, with **status**. Flag any `OPEN` or `REFUTED`
row. That alone catches R171b mechanically, and it would have surfaced
R168d's Lean row (which nobody had in mind at all).

**(c) A standing rule on direction.** Polarity/direction is the most
expensive single error class (R168b, R172b, and in a subtler form
R170a). R172's brief actually *instructed* the check — *"it must be the
pushforward direction, not the pullback"* — and that instruction is
exactly why the round produced a clean kill instead of a bad bank.
**Make it standing, not per-brief:** *when a brief asserts that a map,
an ordering, or a sign matches an observation, the round must compute
both directions before wording anything.*

### 3.4 One thing the briefs get right, and should keep

The rounds that went best are the ones whose brief supplied a **verdict
rule** instead of a verdict. R172: *"all three legs survive ⟹
downgrade; any leg fails ⟹ the liability stands unsoftened and the
failure is the result."* That let the round fail honestly and produce
its best output. Briefs that state the conclusion invite the round to
reach it. I would make verdict-rules house style.

---

## 4. Prize-side honesty

**Mostly: nowhere. The walls are the answer.** I want to say that
plainly because the interpretation track's productivity can disguise
it.

The four namings — natural proofs (R74/R80), the moment-method fixed
point (R85), the ensemble-vs-instance gap, and `I(0) > 0` (R86) — are
one wall seen four ways, and §15 already says the only escape is exact
global evaluation from outside the ensemble, which cannot sum. I have
watched roughly thirty interpretation rounds since R140 and **not one
of them touched it**, correctly, and every one of them scored BIT-GAIN
0.0000. That is not a failure of those rounds; it is the counting law
working. The physics vein's value is what §15 says it is: one-line
naming and correction. Anyone hoping a better dictionary entry will
move the wall should stop.

**The one exception I can defend** is §1.1, the inversion catalogue —
and I want to be careful about why. It is not a new phrasing of harith;
it is a claim about the **space of methods**, assembled from polarity
facts that are already individually banked. If it holds, the program
gains a true and citable statement of its difficulty class ("every
method available to us is a refutation method") that is *independent*
of any rephrasing of the conjecture. If it fails at one route, that
route is the only forward-pointing one the corpus owns and deserves the
next window. I would still run the counting-law gate on it explicitly
and accept a BIT-GAIN 0 verdict.

**The one empirical thing** is #139's threshold-approach curve. It is
the only item on the whole board that could return a *fact* rather than
a frame, and it has been queued since §17.

Everything else I would classify honestly: the interaction layer, the
misfit registry, the freeze, the evaporation identity, the standings
rows — these make the *reading* coherent and falsifiable. They do not
and will not touch harith, and the corpus is right to say so in every
fence.

---

## 5. Process, tooling, hygiene

**5.1 `search_claims` is unusable on common words.** It returns full
records; any word that appears in more than a handful of claims blows
the token budget. I have been grepping `corpus/ledger.json` with a
throwaway script all window. A `brief=true` mode returning
`id / status / first 200 chars` would save every future reasoner real
time and would make consult-backwards cheap instead of heroic. Related:
`get_claim` has no way to fetch only the `fence`, which is the field
most often needed.

**5.2 `code` cannot be patched.** `update_claim` accepts `statement`,
`note`, `scale`, … but not `code`. I banked R168a without its script
link (a malformed call) and there is **no way to repair it through the
tools** — I had to put the path in `note` instead. Small schema gap;
worth closing, since the alternative is hand-editing the ledger, which
the rules correctly forbid.

**5.3 Retrieval, not storage, is the corpus's binding constraint.** At
590 claims, the failure mode has shifted: nothing is lost, but nothing
is *found* either, unless you already know it exists. §2.1 and the
whole of §3 are consequences of this. A mechanically generated **"what
the corpus already says about X"** index over the recurring physics
nouns (interaction, horizon, temperature, spin, metric, phase,
dimension, …) would do more for round quality than any new result. It
is a build step, not a research task.

**5.4 Append-only is the corpus's best feature — keep it.** The R157
correction block (from R170), and the R162/R164 blocks before it, leave
the original standing with its errors visible. That is why I could find
R157's `(12,6)` artefact at all: the wrong numbers were still there to
check against. I would resist any pressure to merge corrections into
their targets.

**5.5 Cadence.** Two banked rows per round with BIT-GAIN 0.0000 is a
sustainable and honest rate for the interpretation track. What I would
change is the *mix*: roughly one round in four should be a
**consult-backwards-only** round with no new brief — a sweep whose
entire job is to find rows like §2.1 that the summaries have lost. On
this window's evidence those rounds would pay better than the imports.

**5.6 A note on my own rounds.** Six of my ten items this window were
corrections to the brief rather than confirmations of it. I do not read
that as briefs being careless — I read it as the corpus having outgrown
memory-based retrieval, which is §5.3. If the checks in §3.3 go in, I
would expect that ratio to fall, and the rounds to get less interesting
and more useful.
