# The corpus — plan, schema, and resumable methodology

*HEAD `5940b46`, 3661 commits, genesis `d083cd1b` (2026-07-19).
Scope: the whole program, all domains, HEAD → genesis. Fresh start; v1 is deleted and lives
only in git history (last present at `076d3bb7`, under `corpus/bk/`).*

---

## Part 0 — If you are resuming

> ### **Read this entire document, every time, before doing any work.**
>
> Not this page — **all of it**. It is ~900 lines and costs a few minutes once per context; the
> failure it prevents is the expensive one. Every rule here exists because something specific went
> wrong, and a resuming context that reads only the checklist will keep the letter of the
> procedure while losing the reason — which is exactly how v1 drifted into 938 claims that lint
> clean and cannot be trusted. The parts that look like background (Part I on how v1 failed, Part
> III on the gates) are the parts that stop you repeating it.

Then, and only then, the operational loop:

1. `cat corpus/STATE.json` → `last_processed_commit`, `phase`, `next_coherence_sweep_after_batch`.
2. `tail -60 corpus/LOG.md` → what the previous batches decided, and why.
3. Load `graph/domains.json`, `regimes.json`, `objects.json`, `concepts.json` **in full**. They are
   budgeted to stay loadable; this is what stops a fresh context inventing a second name for
   something that already exists.
4. Next batch = the commits immediately *older* than `last_processed_commit`, up to the batch bound
   in Part VI.
5. For each substantive commit: read the **commit message**, gather candidates, then **confront
   each against its neighbourhood before writing anything** (Gate 4). Bank / attest / close /
   quarantine, with edges.
6. `python3 corpus/build.py --lint` must pass. Then commit, rewrite `STATE.json`, append to
   `LOG.md`.

**Reading budget.** Read the *commit message*, not the note — they are dense, structured
abstracts, and 2145 notes is not affordable. Provenance at write time is `{commit, date, file}`;
the **anchor is pinned lazily** (`pin_anchor`) at the moment you actually reason about a claim,
because that grep is only worth paying then. Open a note in full only when the message is unclear,
two commits appear to disagree, or something is contested. `read_depth` records which happened, so
a claim never read in context is never mistaken for one that was.

**The five refusals, which are the whole discipline.** Do not bank a claim whose object is not
registered. Do not bank on a commit message's authority. Do not re-run a computation. Do not mint
a second node for something already banked — attest instead. Do not resolve a contradiction you
cannot source; quarantine both.

**When in doubt, quarantine.** A smaller trustworthy corpus beats a larger uncertain one, and one
confident wrong row destroys more value than fifty quarantined ones.

**The registries are open.** If a topic does not fit an existing domain, regime, object or
concept, *register a new one* — the initial list was seeded from the HEAD documents and cannot
anticipate 3661 commits of material. Budgets are advisory: they exist only so the registries stay
small enough to reload every batch. The one guard is against re-minting something that already
exists under a different name, and `register` checks that for you.

---

## Part I — What went wrong before, in one paragraph

v1 was 938 claims, 16 objects, 1015 edges, and it lints clean. It had no temporal field of any
kind, so *"has anything since overturned this?"* could not be asked mechanically — it holds 37
REFUTED against a history containing 237 retractions and 732 refutations. Provenance pointed at
working-tree paths and line numbers, which rot. 304 of its 938 claims were fully isolated, and
there was no node for a **domain** or a **concept**, so the program's unification thesis was
structurally unrepresentable. Objects were bare strings with no type signature, which is how `δ*`
came to be banked as an MCA threshold when it is a list-side threshold — a factor of 2^128.8, one
bit more than the prize's entire allowance. Statements were unbounded prose.

Everything below is designed against those six failures **and** against the two risks that
remain even after they are fixed, which are the subject of Parts III and V.

---

## Part II — The two structural fixes

### 1. Provenance is a commit and a file blob

```yaml
provenance:
  - commit: 5940b46
    date:   2026-08-20
    file:   notes/....md
    anchor: "E_T(z) = prod (1 - zeta^{2a} z^2)"   # OPTIONAL, pinned lazily
```

`commit` + `file` are required and are already immutable: the tuple names a frozen blob, so it
cannot rot, and commit order is a total order, so the time axis is free.

**The `anchor` is optional and pinned lazily.** Verifying one costs a
`git show <commit>:<file> | grep -F` — cheap individually, but not worth paying across thousands
of rows written from commit messages. Pin it (`pin_anchor`, or `build.py --anchors`) at the moment
you actually reason about the claim, which is when the extra precision earns its cost. Until then
the tuple still pins *which blob* the claim came from.

> **An anchor, when pinned, must resolve in a file blob — never in a commit message.** A commit
> message is evidence that something was *asserted*; the note is the artifact.

Multiple tuples per claim are the normal case: the same result re-derived in three commits is
**one claim with three attestations, never three claims**.

No round numbers. Rounds are a session artifact — 415 numbers over 442 commits, with gaps and
collisions, and thousands of commits carry none.

### 2a. Granularity: the MATH ledger is fine-grained, the claim ledger is not

Two different rules, because the two layers have different natural atoms.

**Formulas stay fine-grained.** An identity is genuinely atomic — it has its own
`holds_when`, its own symbols, its own derivation, and it either holds or does not.
Splitting `M.reciprocity` from `M.pinned_count` costs nothing and gains a graph you can
actually walk. Expect a few hundred.

**Claims are coarse: one per FINDING, not one per sentence.** A claim earns a node only
if it changes what you would *do* — a route closed, a scope narrowed, an operational
conclusion reversed. Restating the same finding from a second angle is an **attestation**
to the existing claim, not a new one.

The failure mode is real and I walked into it: batch 1 minted 16 claims from 10 commits,
which extrapolates to thousands and reproduces the pile the corpus replaces. Four of them
— *Johnson is a rung-Θ(n) theorem*, *infinity is exhausted not weak*, *the square root is
a price*, *ours is quantitative and Johnson's is not* — are **one finding**: at capacity
the archimedean place is exhausted. The distinctions between them belong in the formulas
(`M.johnson_nonvacuous`, `M.expected_overlap`) and the edges, not in four sibling nodes.

**Working target: at most one claim per content commit, and usually zero** — a typical
commit contributes formulas plus attestations. If a batch of 25 commits produces more
than a handful of new claims, the granularity has slipped; consolidate before moving on.

### 2b. Claims are small; integration lives in the graph

One assertion, **≤ 3 sentences, ≤ 400 characters**, enforced. No summary field, no narrative
field, nothing to write a paragraph into. A claim that only makes sense alongside four others
says so with four typed edges, not four sentences of context.

This is not only about size. In v1 the prose grew *precisely where the edges should have* — it
had unbounded statements and 32% fully isolated claims at the same time. Capping the prose forces
the connection to be made as structure, which is the thing that can then be queried.

---

## Part III — Why the corpus will not just re-bank the old mistakes

This is the real risk and it deserves a mechanism, not a promise. **Provenance establishes that a
claim was made. It says nothing about whether it is true.** A commit message is a self-report
written by whoever was mid-thought at the time; the program's worst errors — targeting the wrong
object, an incomplete understanding stated confidently — were all committed in exactly that voice.
Five gates, in order.

### Gate 0 — read the commit message; anchor in the note

Reading all 2145 notes is not affordable and would not be a good use of the budget even if it
were. So the working rule is:

1. **Read the commit message.** These are dense — already structured abstracts, often several
   hundred words with labelled sub-results. This is the content source.
2. **Record `{commit, date, file}`.** Do not grep. The tuple already pins the blob.
3. **Open the note, and pin the anchor, when you need to reason** — the message is unclear, two
   commits appear to disagree, something is contested, or the claim is load-bearing enough that
   its exact wording matters. That is where the whole reading budget should go, and it is a small
   fraction of the commits.

The original concern is handled honestly rather than by reading everything: commit prose is where
overconfidence lives, so each node records **`read_depth`** — `COMMIT` (mined from the message) or
`NOTE` (the note was read in context). `ask` surfaces the distinction, and the linter notices when
a `PROVED`/`THM` node is still at `COMMIT` depth. A claim never read in context is therefore never
mistaken for one that was — and upgrading is a deliberate act, done for the claims that earn it.

> The rule that does not bend: **an anchor that resolves only in a commit message is rejected.**
> A commit message is a self-report; the note is the artifact.

### Gate 1 — the object gate: no claim without a defined object

A claim cannot be written until its object exists in `graph/objects.json` with a type signature
and a `defined_at` citation. The citation is **graded, not gated** (Part IIIc §3): a hard
"formal definition or nothing" rule would quarantine most of a program whose objects were built
up informally across 2145 notes, and a gate that blocks everything gets quietly relaxed.

```yaml
id: O.delta_star.LD
signature:
  of: [n, rho]
  returns: "radius, as a fraction of n"
  NOT: "the MCA threshold — that is O.delta_star.MCA and is strictly smaller"
defined_at: {commit: ..., file: ..., anchor: ...}     # required
definition_quality: FORMAL                            # FORMAL | WORKING | INFERRED
kin: [O.delta_star.MCA]
separation: "2^128.8 at rate 1/2 on the level-4096 coset family"
```

If no citation at all can be found, the claim does not enter the graph — it goes to
`quarantine.json` with the question that would resolve it. If only a usage can be found, the
object is registered `INFERRED` and **every claim about it is flagged**, because that is where
wrong-object errors will be hiding.

This is aimed squarely at "we were targeting the wrong object". In v1 objects were minted as bare
strings on the fly, so a wrong-object claim entered silently and was caught by hand months later.
Here, minting an object is a deliberate act with a citation, and the `NOT:` line makes the
confusable neighbour explicit at the point of definition.

### Gate 2 — the HEAD-spine gate: adjudicate against current understanding, not against the commit

The traversal does not ask *"was this commit right?"* — that question has no reliable answer from
inside the commit. It asks **"does this survive what the program now understands?"**

So the first work is to build the reference frame from the HEAD tree — `LANDING_DIGITAL.md`,
`STATE.md`, `THE_REDUCTION.md`, `INSIGHTS.md`, `INTUITIONS.md` and the newest synthesis documents
— because those *are* the program's current best understanding, already corrected. That gives the
spine: the live objects, the live concepts, the live results.

Every earlier commit is then adjudicated against the spine, with four outcomes:

| outcome | action |
|---|---|
| **consistent with the spine** | add a provenance tuple to the existing claim, or mint if genuinely new content |
| **contradicts the spine** | closed route: `REFUTED` / `SUPERSEDED`, both commits recorded. Never live |
| **the spine's ancestor** | the earlier, weaker form of a live claim → `SUPERSEDED`, chained to its successor |
| **orthogonal — a topic the spine does not cover** | **the dangerous case.** See below |

The orthogonal case is where wrong information actually enters, because there is nothing to check
it against. The rule: bank it only if its object passes Gate 1 *and* it is self-contained *and*
nothing later contradicts it. Otherwise → quarantine. Being explicit about this case is the
honest answer; pretending the spine covers everything is how v1 got its confident wrong rows.

### Gate 3 — record the verification, or admit there is none

Two axes, never collapsed into one:

- `status` — what kind of thing it is: `THM` · `PROVED` · `MEASURED` · `DERIV` · `CONJ` · `OPEN`
- `standing` — whether it currently stands: `LIVE` · `SUPERSEDED` · `REFUTED` · `TERMINAL` ·
  **`UNVERIFIED`**

and a required `verified_how` naming the concrete check **that the repo already contains**, cited
to its commit: *"Lean, 0 sorry"* · *"re-derived independently at 3 commits"* · *"measured, n=32,
267 primes, against annealed null (b297d36)"* · **`"none — asserted once, not rechecked"`**.

`verified_how` reports history; it is never a check performed while building the corpus. The
corpus systematises what the program did — it does not re-execute it, and it does not produce new
results.

`UNVERIFIED` claims are visible, searchable, and **may never be used as support** — the linter
refuses the edge. This is what lets the corpus hold the program's less-settled material without
that material silently becoming load-bearing. v1's equivalent failure mode (a `MEASURED` premise
carried downstream as though proved) was its own most common lint violation.

### Gate 4 — confrontation: no claim is added without being reasoned against its neighbours

A candidate is never written straight in. Before minting, retrieve its **neighbourhood** — every
existing claim sharing its object, sharing a concept, or overlapping its statement — and reason
about the candidate *against that set*, explicitly, in the batch log:

| finding | action |
|---|---|
| **contradicts** a live claim | resolve or quarantine. Never bank both silently |
| **implied by** an existing claim | do not mint — it is a restatement. Add a provenance tuple |
| **implies** or strengthens an existing claim | mint, and edge `implies` / `supersedes` to it |
| **conditions** an existing claim (adds a hypothesis, narrows scope) | mint, edge `refines` |
| **consistent and genuinely new** | mint, with the edges the confrontation just revealed |

Contradictions are **recorded, not silently resolved**: a `contradicts` edge is a first-class
edge. Resolution needs a reason — later commit, stronger `verified_how`, or an explicit
retraction — and that reason goes in `killed_by`. Where no reason is available, *both* go to
quarantine and the question is written down. Two live claims that contradict each other is a lint
error, so this cannot be deferred by accident.

> **The confrontation and the edge-drawing are the same act.** Asking "what does this contradict,
> imply, restate, or refine?" is how a claim gets verified *and* how it gets connected. v1
> separated them, did the first informally and the second not at all, and ended with 32% of its
> claims isolated. Doing them together means a claim cannot enter without being both checked and
> attached — and the graph gets denser exactly where the reasoning was hardest.

Cost is bounded: the neighbourhood is a query against a registry-indexed store, not a re-read of
the corpus, and by construction it is small — that is what the object and concept registries are
for.

### The quarantine is a feature

`graph/quarantine.json` holds what could not be adjudicated: unpinnable object, unclear whether
superseded, contradicts something but unclear which side is right. Each entry carries the
question that would settle it. **A smaller trustworthy corpus beats a larger uncertain one** —
the point of this rebuild is that you can trust a query's answer without re-reading the notes,
and one confident wrong row destroys more value than fifty quarantined ones.

---

## Part IIIb — The mathematics as a graph

Claims are statements *about* the program. The identities, equations and relations are the
program's actual content and they are **a different kind of node with a different edge
structure** — a formula is reusable machinery: it specializes, substitutes, composes, inverts.
Storing it as a string inside a claim would duplicate the master identity across every claim that
uses it, which is the double-counting failure in another costume.

### The `FORMULA` node

```yaml
id: M.answer_point
kind: IDENTITY              # DEFINITION | IDENTITY | EQUATION | INEQUALITY |
                            # RECURRENCE | ASYMPTOTIC | GENERATING-FUNCTION
expr:  "delta* = (n - kappa - 2)/n"        # ASCII, greppable — the repo's own idiom
latex: "\\delta^\\ast = \\frac{n-\\kappa-2}{n}"
symbols:                    # every free symbol declared and bound
  delta*: O.delta_star.LD
  n:      {role: parameter, range: "n = 2^k"}
  kappa:  {role: parameter, range: "kappa = n/2^t"}
holds_when: "smooth domain mu_n, n | |F^x|; pigeonhole C(n,s) < |F| for the CA reduction"
status: PROVED
standing: LIVE
verified_how: "three independent derivations; attack side explicit at every rate"
provenance: [{commit: ..., file: LANDING_DIGITAL.md, anchor: "delta^\\ast = ..."}]
canonical: true
```

**`holds_when` is mandatory.** An identity without its domain of validity is exactly how wrong
mathematics propagates — mechanically, through substitution, which is worse than a wrong claim
because nobody re-reads it. `δ*` being banked at the wrong scope was a scope error; identity
scope errors are the same disease with a faster vector.

**Symbols are bound, not free text.** Each symbol resolves to an `OBJECT` id or is declared a
parameter with a range. This catches the same-letter-different-object collision, which this repo
genuinely has — two distinct objects called *condensate*, *fold depth* used two ways.

### Edges between formulas

`specializes` / `generalizes` (set or free a parameter) · `equivalent-to` (algebraically equal,
proved) · `derives-from` (carrying `via:` a `CONCEPT`) · `substitutes-into` (this fills that
slot) · `implies` · `limit-of` / `asymptotic-to` · `contradicts`.

And across layers: a `CLAIM` **states** a `FORMULA`; a formula's derivation **uses** a `CONCEPT`;
its symbols **bind** to `OBJECT`s. A formula may exist with no claim (pure machinery — Kummer,
Newton polygon) and a claim may exist with no formula.

### Derivation steps are first-class, provenance-bearing, and refutable

A derivation is still a path — but **each hop is an assertion in its own right**, made at a
particular commit, and it can be wrong on its own. This repo has the canonical example: R410's
margin was withdrawn at R411 because *"the scheduled mean overlap IS the Johnson threshold
identically, so R410's margin was a dropped term."* Both endpoints were fine. **The step was
wrong.** A structure that only records "B follows from A" cannot represent that, and cannot
retract it.

So a `derives-from` edge carries the same apparatus a node does:

```yaml
from: M.window_moment_exact
to:   M.answer_point
via:  [C.linear_geometry]           # the CONCEPT(s) the step used
introduces_hypothesis: "rate 1/2; C(n,s) < |F|"
provenance: [{commit: ..., file: ..., anchor: "..."}]   # WHERE THE STEP WAS MADE
standing: LIVE                       # LIVE | REFUTED | SUPERSEDED | UNVERIFIED
verified_how: "re-derived independently at 3 commits; checked at n=32 in 919279f"
killed_by: -                         # commit, when REFUTED
```

Two consequences worth stating plainly:

**A formula can be `LIVE` while a step to it is `REFUTED`.** That is the correct-result-broken-proof
situation, it is common here, and a corpus that cannot express it forces a false choice between
keeping a bad proof and discarding a good result.

**Refuting a step propagates to the conclusion's standing, mechanically.** If a formula's *only*
surviving derivation path contains a refuted step, the formula is automatically downgraded —
`PROVED` → `CONJ`, `standing` → `UNVERIFIED` — and flagged. This is the exact failure v1's own
audit named: *"the corpus catches its own errors and the catch does not propagate."* Here the
catch propagates because the graph, not a person, does the propagating.

The path is still reconstructed by walking, so there is no separate derivation node to drift out
of agreement with its own edges. `derivation(M.x)` returns the chain with every step's concept,
provenance, and standing.

### Formulas are wrong as often as claims, and get the same machinery

`status` (`DEFINITION` / `THM` / `PROVED` / `MEASURED` / `DERIV` / `CONJ`) and `standing`
(`LIVE` / `SUPERSEDED` / `REFUTED` / `TERMINAL` / `UNVERIFIED`) are separate axes for formulas
exactly as for claims, with `verified_how` required and `killed_by` naming the commit.

- A **refuted** formula keeps its id forever as a tombstone naming what replaced it. A wrong
  identity that gets silently deleted is the single most dangerous thing in a corpus like this,
  because it will be rederived and re-cited; a wrong identity that is *visible and marked* stays
  dead. Same rule as claims: visible everywhere, citable nowhere.
- **Superseded** formulas chain to their successor — the corrected constant, the added
  hypothesis, the sharpened bound. This repo corrects constants constantly (the census
  re-pricings, the `h_max` target moving four times), and each is a supersession, not a deletion.
- No `LIVE` formula may `substitutes-into` or `derives-from` a `REFUTED`, `SUPERSEDED`, or
  `UNVERIFIED` one. The linter refuses the edge, which is what stops a retracted constant
  travelling downstream.

**A formula's `provenance` is where it was *stated*; its derivation edges are where it was
*derived*.** Those are different commits and both are recorded — the second is what your question
was about, and it is the one that lets you ask *how did we get here, and does that path still
hold?*

### The independence check — the payoff of doing it this way

`LANDING_DIGITAL` §2 states the answer point three ways — `δ* = (n−κ−2)/n` ⟺ `s = κ+2` ⟺ `a = 2`
— and gives three derivations: linear geometry, tree, spectrum. That pattern is everywhere in this
program, and it is precisely where v1 failed: *"eight independent routes"* that all stopped at the
same bound because they were not eight routes.

In a formula graph, independence stops being a judgement call and becomes **computable**:

> Two derivation paths to the same formula are **independent** iff they share no intermediate
> formula and no `CONCEPT` — and a path counts only if every step in it is `LIVE`.

So `independence(M.answer_point)` is a query. It answers *"is this genuinely triple-confirmed, or
is it one argument in three costumes?"* — which is the question that most often decides whether a
result is as solid as it reads. Equivalent restatements (`⟺` chains) are linked by `equivalent-to`
with exactly one form marked `canonical: true`, so restatement can never be mistaken for
confirmation.

### Keeping the mathematics correct

Beyond `holds_when` and symbol binding:

- **Evidence is recorded, never reproduced.** The corpus does not re-run computations. It records
  **what was already computed, where, and in what context** — see *Evidence records* below.
- **Type consistency.** An identity equating a count to a probability, or a radius to an integer
  index, is a type error caught by the symbol bindings — a reading check, not a run.
- **Same confrontation as claims (Gate 4).** Before a formula is added, retrieve every formula
  sharing a symbol or object and reason against it: is this a specialization of one already
  banked? An equivalent restatement? A contradiction?

### Evidence records — the context is the asset, not the number

The corpus is an **index of the evidence**, not a generator of it. A computation's value here is
its *context*: what it measured, against what null, at what scale, and what it concluded. A bare
verdict without those is unusable, and re-running is both wasteful and a way to accidentally bank
new results under the guise of systematisation.

```yaml
evidence:
  - kind: COMPUTATION
    commit: b297d36                       # the script and its result ride in this commit
    file:   experiments/prize_round18_sporadic_census_20260815.py
    measures: "N_sp — non-antipodal zero-sum subsets of mu_n'"
    null:     "annealed 2^{n'}/p"
    scale:    "n' = 8, 16, 32; 129 / 167 / 267 admissible primes"
    verdict:  "ratio 0.000 / 0.53 / 0.996 — annealed model exact by n' = 32"
```

`null` and `scale` are the two fields v1 got most right and they are kept verbatim: nearly every
measurement failure in this program traced to the *null*, not the data — the wrong-null "lower
half of window" signal, the `k=3` threshold clean at 30 primes per cell and dissolved at 400, the
`1/p²` "Fermat maximiser". A measurement recorded without its null is a measurement that will
mislead someone later.

Where **no computational evidence exists in the repo**, that is recorded honestly —
`verified_how: "none — asserted once, no computation in repo"` — and, if the identity looks
cheaply checkable, a `QUESTION` says so with the script that would do it. **Whether to run it is
your call, not the corpus's.** The corpus's job is to make sure you know exactly which commit and
which script to reach for.

Budget ~250 formulas. Views: an identity index by object, and the derivation DAG per headline
result with independent paths marked.

---

## Part IIIc — Schema decisions that are easy to get wrong

### 1. If it can be written as an equation, it is a FORMULA — not a claim about a formula

The dangerous ambiguity: is *"δ\* = (n−κ−2)/n is the answer point [PROVED]"* a claim, or a
formula? If both, every formula grows a shadow claim and the corpus doubles for nothing.

**Rule.** A `FORMULA` carries a `status`, so *the formula node with `status: PROVED` is already
the whole statement.* No claim is minted for it. `CLAIM` is reserved for assertions **not
reducible to an equation**: scope and closure statements (*"the attack side is finished at every
rate"*), negative results about techniques, program-level facts, interpretations.

A claim `states` a formula only when it says something the formula does not — e.g. that it is the
*only* remaining obligation, or that it is what a competing approach fails to reach.

### 2. `REGIME` — a named parameter setting, because scope errors are this program's signature

`holds_when` as free text is unqueryable, and scope is exactly where this program's errors live.
`LANDING_DIGITAL` §2 warns in its own voice: *"the reduction … is a pigeonhole needing C(n,s) <
|F|. In the application's parameter range this holds at rate 1/2 and not below; treat it as a
hypothesis, not a footnote."* The history carries the same lesson — *"rate scope flagged (collapse
pigeonhole only at rate 1/2)"*.

```yaml
id: G.prize
name: "the prize instance"
params: {n: "2^20", field: "2^256", eps_star: "2^-128", rate: "1/2", kappa: 524288}
parent: G.rate_half
```

Regimes nest (`G.general` ⊃ `G.smooth_domain` ⊃ `G.rate_half` ⊃ `G.prize`). Every formula and
claim declares `holds_in: [G.…]` alongside its free-text `holds_when`. Two queries this unlocks
and nothing else does: *"what do we know at the prize instance?"* and *"which results are being
used outside the regime they were proved in?"* — the second is a lint check.

### 3. Object definitions are graded, not gated

A hard "no claim without a formal definition" gate would quarantine most of a program whose
objects were built up informally across 2145 notes — and a gate that blocks everything gets
quietly relaxed, which is worse than one that grades. So `defined_at` cites the best available
statement, with:

`definition_quality: FORMAL` (a real definition) · `WORKING` (a usable characterisation) ·
`INFERRED` (reconstructed from usage — **flags every claim about it**).

`INFERRED` objects are visible in a view of their own. That is where wrong-object errors will be
hiding, and naming them beats pretending the registry is clean.

### 4. Literature is banked by **subject**, one record per question asked

There are 35+ literature sweeps here and the `[NOT FOUND]` verdicts are the valuable half: each is
evidence that a tool *does not exist* — what a referee asks, and what the next person re-searches
from scratch.

**One record per review, keyed by subject.** The sweep is not decomposed into per-reference or
per-question rows — that would be copying the note rather than indexing it, and the note is
already in the repo with provenance pointing at it. What the corpus owes you is the ability to
find the review by what it was *about*, and to see its verdict without opening it.

```yaml
# graph/literature.json
id:      L.subgroup_energy_bounds
about:   [C.hua_inequality, C.decoupling, O.subgroup_energy]   # REQUIRED — the retrieval key
scope:   "Do subgroup analogues of Hua / VMVT / EC-along-mu_{2^v} / FF Bourgain-Demeter exist?"
verdict: MIXED                       # FOUND | NOT-FOUND | PARTIAL | MIXED
summary: "MM partially FOUND; subgroup Hua, tower-EC and FF BD-decoupling all absent."
as_of:   2026-08-18                  # REQUIRED — a negative decays
provenance: [{commit: ..., file: notes/lit_sweep24_....md, anchor: "..."}]
```

Three rules:

- **`about` is required and is the index.** The next person searches by subject — *"has anyone
  bounded this energy on a subgroup?"* — never by sweep number. Sweep numbers are session
  artifacts, exactly like round numbers. This is v1's one genuinely good retrieval decision (its
  negative ledger was keyed by technique name so a literature search would hit it), applied to
  literature.
- **`verdict: MIXED` exists so a split result is not flattened.** `lit_sweep24` reached four
  different verdicts; collapsing it to a single `NOT-FOUND` would bury the partial FOUND. The
  summary carries the split in one sentence; the note carries the detail.
- **`as_of` is required, because a negative is perishable.** *"No such theorem exists"* is a claim
  about a date. A `NOT-FOUND` from 2026-07 is weaker evidence than the same verdict from last
  week, and without the date it silently hardens into fact.

A `NOT-FOUND` also attaches to the `QUESTION` it was searching on behalf of, as support for that
question being *genuinely open* rather than merely unsolved here — the difference between a gap in
the program and a gap in the field. That is 35 notes' worth of accumulated search effort that
currently has no index at all.

### 5. `payoff` restored; `volatility` derived, not stored

`payoff` — what the result *buys* (`104 → 74` queries at 100 bits; `15–27%` recovery of the
factor 2) — is the only field that indexes mathematics by consequence, and with prose citing ids
a corrected number propagates by construction. Kept, optional.

`volatility` was v1's other good idea (*"a claim that has reversed three times is different
evidence from one that has never moved, even at identical status"*) but it was **stored**, so it
drifted. Here it is **computed**: the length of the supersession chain behind a node. Sort the
frontier by it descending and you get the list of things not to build on yet.

### 6. Deductive edges carry provenance; organisational edges do not

Generalising the derivation-step decision: **any edge asserting a deduction is itself an
assertion that can be wrong**, so `derives-from`, `implies`, `bounds`, `equivalent-to` and
`contradicts` require `provenance` + `standing` + `verified_how`. Organisational edges — `about`,
`lives-in`, `states`, `uses` — do not; they are filing, not reasoning.

### 7. Required core vs optional enrichment

Every required field is a tax paid a thousand times. The required core is deliberately small, and
a batch may move at core speed; enrichment happens in the sweeps.

| | required at write time | enrichment |
|---|---|---|
| `CLAIM` | `statement`, `status`, `standing`, `object`, `domains`, `provenance`, `verified_how` | `concepts`, `payoff`, `holds_in`, `precise` |
| `FORMULA` | `expr`, `kind`, `status`, `standing`, `holds_when`, `symbols`, `provenance`, `verified_how` | `latex`, `holds_in`, `payoff`, `canonical` |
| `step` | `from`, `to`, `via`, `provenance`, `standing` | `introduces_hypothesis`, `verified_how` |
| `OBJECT` | `signature`, `defined_at`, `definition_quality` | `NOT`, `kin`, `separation` |

Nothing else is mandatory. If a batch cannot fill a required field, the item goes to quarantine —
that is the field's purpose.

---

## Part IV — Schema

| type | id | notes |
|---|---|---|
| `DOMAIN` | `D.statmech` | a scientific field. Closed set, budget ~12 |
| `REGIME` | `G.prize` | a named parameter setting; nests. Budget ~15 |
| `OBJECT` | `O.delta_star.LD` | typed, with graded `defined_at`. Budget ~80 |
| `CONCEPT` | `C.fold` | a reusable mechanism/technique/idea, **including literature techniques that were tried**. Budget ~100 |
| `FORMULA` | `M.answer_point` | an identity/equation/relation. Typed symbols, mandatory `holds_when`. Budget ~250 |
| `CLAIM` | `K.<domain>.<slug>` | the atom |
| `BRIDGE` | `B.<domA>.<domB>.<slug>` | typed cross-domain link |
| `QUESTION` | `Q.<slug>` | open obligation + what would settle it + what it buys |

Claim fields: `statement` (≤3 sentences/400 chars) · `precise` (formula, optional) · `status` ·
`standing` · `verified_how` · `object` · `domains[]` · `concepts[]` · `provenance[]` ·
`scale`+`null` (required when `MEASURED`) · `edges[]` · `killed_by` (required when `REFUTED`/
`SUPERSEDED`).

**Bridge types** — `ISOMORPHISM` (proved identification) and `SPECIALIZATION` (hypotheses inline)
may carry deduction; `SHARED-MECHANISM` is intuition only and must name the shared `CONCEPT`;
`ANALOGY` is decoration, requires a `fence`, and is **barred from every proof path**.

**Not in the corpus:** Lean modules (self-contained; `Proxigap/` is its own artifact) and
experiment scripts (they ride in the same commit as the note, so provenance already reaches them).
Either may be cited in an `evidence` record with its context — what it measured, the null, the
scale, the verdict — and neither gets nodes. **Nothing is re-run.**

### Linter invariants

1. Every provenance tuple names a real commit and a file present at it. A pinned `anchor` must
   appear verbatim in that blob (`--anchors`); an unpinned one is a notice, not an error.
2. Every claim's `object` is registered and has a `defined_at`; every claim has ≥1 `domain`.
   **Zero orphans.**
3. `statement` ≤ 3 sentences and ≤ 400 chars.
4. `MEASURED` requires an `evidence` record carrying `null`, `scale` and `verdict`, cited to a
   commit; every claim and formula requires `verified_how`. The linter checks that these are
   *present and sourced*, never by executing anything.
5. No support edge onto `REFUTED`, `SUPERSEDED`, `TERMINAL`, or **`UNVERIFIED`**.
6. No `ANALOGY` bridge on a proof path.
7. `object` type-compatible with what the statement measures (kin check).
8. Supersession chains acyclic; every non-head names its successor and its killing commit.
9. Near-duplicate detection: a new claim with high statement overlap against an existing one is
   **refused**, with the candidates reported (see Part V).
10. **Two `LIVE` claims may not contradict each other.** A `contradicts` edge between two live
    claims is an error; one must be closed with a reason, or both quarantined.
11. Every `FORMULA` has a non-empty `holds_when` and every free symbol is bound to an `OBJECT` or
    declared a parameter with a range.
12. `equivalent-to` clusters have exactly one `canonical: true` member, and equivalent forms may
    never be counted as independent confirmation of each other.
13. Every `derives-from` edge has its own `provenance`, `via`, `standing` and `verified_how`.
14. **Propagation:** a formula whose every derivation path contains a non-`LIVE` step may not
    hold `PROVED`/`THM` status. The linter downgrades and flags it rather than waiting to be told.
15. No `LIVE` node derives from, substitutes into, or is supported by a `REFUTED`, `SUPERSEDED`,
    or `UNVERIFIED` one.
16. **Regime containment:** a node may not be used as support outside the regime it holds in,
    unless an edge states the widening and carries its own provenance. *(the scope error this
    program makes most often)*
17. Every deductive edge (`derives-from`, `implies`, `bounds`, `equivalent-to`, `contradicts`)
    carries `provenance` and `standing`.
18. Registry budgets not exceeded without an explicit consolidation pass.

---

## Part V — Staying consistent across context resets

The traversal is long and will cross many context boundaries. Drift is the expected failure, so
none of the defences may rely on my remembering anything.

**1. The registries are the shared memory, and they are small on purpose.**
`domains.json` + `objects.json` + `concepts.json` are budgeted (~12 / ~80 / ~100) so they can be
**read in full at the start of every batch**. That is the anchor. If a registry outgrows its
budget, that is the signal to consolidate — not to keep growing. A registry too large to reload
is a registry that will fork.

**2. Duplicate prevention is a tool, not a memory.** `add_claim` computes statement overlap
against every existing claim and **refuses** on a near-match, returning the candidates so the
right action (add a provenance tuple to the existing claim) is the easy one. This is the single
most important anti-drift mechanism, because re-minting under a new name is what a fresh context
does by default.

**3. Objects and concepts are append-mostly and renaming is a migration.** A rename touches every
claim referencing it and is done by a script with a lint run, never by hand. v1's
`delta_star` / `delta star` / `fold` / `the fold` split is exactly what happens without this.

**4. A decision log, not just counters.** `corpus/LOG.md` gets a short entry per batch: what was
banked, what was quarantined and why, what was renamed or consolidated, what contradiction was
found. The next context reads the last few entries and inherits the reasoning, not just the
totals. Counters tell you where you are; the log tells you what the previous batches decided.

**5. Coherence sweeps every 10 batches.** A pass that mints nothing and only checks: contradictory
live claims, objects that should be merged, statements that have drifted above the cap, claims
whose `standing` is stale given later commits, quarantine entries now resolvable. Logged like any
other batch.

**6. `STATE.json` is rewritten after every batch.** A fresh session reads `PLAN.md`, `STATE.json`,
the last few `LOG.md` entries, and the three registries — and resumes with nothing else.

```json
{
  "head_at_start": "5940b46",
  "last_processed_commit": null,
  "commits_processed": 0,
  "commits_remaining": 3661,
  "batch_size": 25,
  "phase": "0-scaffold",
  "counts": {"claims": 0, "objects": 0, "concepts": 0, "domains": 0,
             "bridges": 0, "questions": 0, "quarantined": 0, "closed": 0},
  "saturation": {"new_claims_last_batch": null, "consecutive_dry_batches": 0},
  "next_coherence_sweep_after_batch": 10
}
```

---

## Part VI — Procedure

### Phase 0 — scaffold
Schema, sharded store, linter, MCP server with the invariants enforced at write time.

### Phase 1 — the spine, from the HEAD tree
Read the current-understanding documents (`LANDING_DIGITAL.md`, `STATE.md`, `THE_REDUCTION.md`,
`INSIGHTS.md`, `INTUITIONS.md`, newest synthesis docs). Seed `domains`, `objects`, `concepts` with
definitions cited to commits, and bank the **live formulas** — the answer point, the master
identity, the fold recursion, the census bounds — with their `holds_when` and symbol bindings.
Then the live spine claims. **This is the reference frame for everything that follows** (Gate 2),
so it is done carefully and reviewed before the traversal starts.

The formulas come before the claims deliberately: `LANDING_DIGITAL` opens by fixing the objects
and then states the mathematics, and a claim whose formula is not yet pinned is a claim whose
object is not yet pinned (Gate 1).

### Phase 2 — traverse, HEAD → genesis
`git rev-list HEAD`, descending, **25 commits per batch**, ~146 batches. Two speeds: full read for
commits that add or rewrite a note; commit-body skim for WIP, experiment-only, `tex/`-only and
figure-only commits (2298 of 3661 commits touch only 1–2 files).

Per substantive commit: read the note → for each assertion apply Gates 0–3 → **confront it against
its neighbourhood (Gate 4)** → bank, attest, close, or quarantine, with the edges the
confrontation revealed → lint → commit → update `STATE.json` and `LOG.md`.

A batch is therefore not "read 25 commits and write down what they said". It is: gather the
candidates, then reason over them against the existing graph before any of them is written.
Drawing the edges is the work, not the afterthought — a claim banked without edges will not be
found again, and that was v1's 32%.

### Phase 3 — sweeps
Bridges, contradictions, quarantine resolution, views.

### Batch size is bounded by work, not by commit count

"25 commits" is a ceiling, not a quota. A batch ends at **whichever comes first**: 25 commits, or
8 substantive notes read, or the lint/commit cycle taking more context than the reading did.
Two-thirds of commits are skims, so a typical batch will hit the commit ceiling; a dense stretch
of the history will hit the note ceiling and that is correct behaviour, not slippage. Record which
bound ended the batch in `LOG.md` — a run of note-bounded batches means the stretch is rich and
worth slowing down for.

### The checkpoint after batch 10 — is this working?

The first ~10 batches cover the newest ~250 commits, which is the highest-value material in the
repository and the part you most need queryable. **Stop there and assess before continuing**, on
evidence rather than intent:

- Does `ask` answer a real research question better than grepping the notes? If not, the schema is
  wrong and 136 more batches will not fix it.
- What fraction went to quarantine? Very high means the gates are too strict; near zero means they
  are not biting and wrong rows are entering.
- Are the registry budgets holding, or is the object count already past 80?
- New claims per batch — still climbing, or already flattening?

This is a genuine decision point, including the option of stopping the traversal early and
declaring the recent-history corpus the deliverable. 3661 commits is a long way to go on an
untested design, and the checkpoint is what keeps the cost proportional to the value.

### If the spine turns out to be wrong

The HEAD spine is the reference frame (Gate 2), so an error in it propagates to every judgement
made against it. It will happen — the HEAD documents are themselves the program's latest
understanding, not its final one.

Protocol, because doing this ad hoc is how a knowledge base becomes incoherent:

1. **Never edit a spine node silently.** Supersede it, with the commit that showed it wrong.
2. **Log it as a `SPINE-REVISION`** in `LOG.md`, naming what changed and which part of the spine
   it touched.
3. **Re-check what was judged against the changed part.** `downstream(node)` returns the claims
   whose adjudication used it; each is re-examined, not assumed still correct.
4. If the revision affects a registered object's signature, **every claim about that object is
   re-checked**, since that is a wrong-object error at the root.

A spine revision is expected, maybe several times. What must not happen is a spine revision that
leaves earlier judgements standing on the old frame without anyone noticing.

### Why backwards
Every correction is read before the thing it corrects, so a wrong claim is never banked and later
repaired — it is never banked. Forward traversal has the opposite property, and forward traversal
is what produced v1.

### Retraction index — an aid, not a gate
A scripted harvest of retraction language across commit bodies (~3100 hits: `RETRACT`, `WITHDRAW`,
`CORRECT`, `REFUT`, `SUPERSED`, `was wrong`) is available on demand as
`graph/retractions.json`, useful for orienting in an unfamiliar stretch of history. It is **not**
a prerequisite: starting from HEAD, the spine already encodes the corrections that survived, and
Gate 2 is the real check. Build it when it earns its keep.

---

## Part VIb — One commit, worked end to end

Real material, so the shape is unambiguous. Commit `5940b46` adds
`notes/PRIZE_PROOF_ROUND429_20260820.md`, whose §429-E reads:

```
E_T(z) = ∏_{a∈A} (1 + ζ^a z)(1 − ζ^a z) = ∏_{a∈A} (1 − ζ^{2a} z²)
… so e_j(T) = 0 for every odd j — exactly and automatically.
And 416-A already gives ℱ_j = ∅ for every even j. So a cell-closed T
de-coheres at every surviving pencil at once, and there are
C(128, 63) = C(128, 65) = 2^124.1491 of them: the crystal.
```

**Gate 0.** Worked here at `read_depth: NOTE` with anchors pinned, because this is the spine and
its exact wording is the reference frame for everything else. A typical traversal commit is mined
from its message at `read_depth: COMMIT` with `{commit, date, file}` only.

**Gate 1.** Objects touched: `O.E_T` (the generating polynomial of the error support),
`O.crystal`, `O.census`. Each must already carry a signature and `defined_at`. `O.crystal` is the
interesting one — the same commit *identifies* it with the cell-closed stratum, so its
registry entry needs `definition_quality` set honestly and its `NOT:` line kept accurate.

**Gate 2.** This is HEAD, so it *is* the spine; it needs no adjudication, but it fixes the frame
that rounds 428 and earlier will be judged against.

**Two formulas, not two claims** (Part IIIc §1 — these are equations, so no shadow claims):

```yaml
- id: M.cell_closed_even
  kind: IDENTITY
  expr: "E_T(z) = prod_{a in A} (1 - zeta^{2a} z^2)   [T cell-closed]"
  symbols: {E_T: O.E_T, A: {role: index set, range: "cells of T"}, zeta: {role: root of unity, range: "mu_256"}}
  holds_when: "T a union of complete cells; zeta^{a+128} = -zeta^a"
  holds_in: [G.prize]
  status: PROVED
  standing: LIVE
  verified_how: "two lines, elementary; stated and proved in the note"
  provenance: [{commit: 5940b46, date: 2026-08-20,
                file: notes/PRIZE_PROOF_ROUND429_20260820.md,
                anchor: "E_T(z)  =  ∏_{a∈A} (1 + ζ^a z)(1 − ζ^a z)"}]

- id: M.crystal_census
  kind: IDENTITY
  expr: "|crystal| = C(128,63) = C(128,65) = 2^124.1491"
  holds_when: "n = 2^20, rate 1/2, m = n - s = 126"
  holds_in: [G.prize]
  status: PROVED
  standing: LIVE
  provenance: [{commit: 5940b46, ..., anchor: "C(128, 63) = C(128, 65) = 2^124.1491"}]
```

**One derivation step, carrying its own provenance and standing:**

```yaml
- from: [M.cell_closed_even, M.pencil_kill_416A]
  to:   M.crystal_census
  via:  [C.kummer, C.parity_split]
  standing: LIVE
  verified_how: "the note's two-line argument; 416-A verified at n=32 in 919279f"
  provenance: [{commit: 5940b46, ..., anchor: "de-coheres at **every"}]
```

**One claim** — because it is *not* reducible to an equation:

```yaml
- id: K.coding.census_is_tight
  statement: "The 2^124.15 census is tight, not an over-estimate: that many configurations
              genuinely de-cohere, so no argument can push the bound below it."
  status: PROVED
  standing: LIVE
  object: O.census
  domains: [D.coding]
  holds_in: [G.prize]
  verified_how: "follows from M.cell_closed_even; stated as a boxed consequence in the note"
  states: M.crystal_census
  provenance: [{commit: 5940b46, ..., anchor: "No argument can reduce the census below"}]
```

**Gate 4, the confrontation.** Neighbourhood = everything on `O.crystal` and `O.census`. The
earlier census claims from rounds 400 and 417 are **superseded, not refuted** — they were
over-estimates of a quantity now known exactly — so each chains to `M.crystal_census` with the
killing commit recorded. Had any of them been banked as a *bound* rather than an estimate, it
would instead be a live `bounds` edge. That distinction is the entire job.

**Net for this commit:** 2 formulas, 1 step, 1 claim, ~3 supersessions, 0 quarantined. A rich
commit; most will yield less.

---

## Part VII — On disk

```
corpus/
  PLAN.md         this document
  SCHEMA.md       normative field reference
  STATE.json      the cursor
  LOG.md          per-batch decision log
  graph/
    domains.json  regimes.json  objects.json  concepts.json
    formulas/<area>.json    the mathematics: identities, equations, relations
    literature.json         lit records, indexed by subject
    bridges.json  questions.json  quarantine.json
    claims/<domain>.json
    retractions.json        (optional, on demand)
  build.py        views + --lint
  mcp_server.py   invariants enforced at write time
  views/          generated
```

## Part VIII — MCP surface

### `ask` — what a good answer looks like

This is the point of the whole exercise, so its answer shape is a design decision, not an
implementation detail. A search box returns hits; a knowledge base returns a **position**. For any
query, `ask` returns:

1. **The direct hits** — claims and formulas, each with `status`, `standing`, and the regime it
   holds in. Never a hit without its standing: an answer that does not say *"this is UNVERIFIED"*
   is worse than no answer.
2. **What they rest on** — the derivation chain or supporting claims, one level, with any
   non-`LIVE` step flagged.
3. **What contradicts or bounds them** — including anything currently in quarantine on the same
   subject, because *"we are not sure"* is a legitimate and important answer.
4. **What is closed nearby** — `REFUTED` and `TERMINAL` neighbours, so the reply says *"that was
   tried, here is where it died"* rather than silently omitting it.
5. **Whether the literature was searched** — the `about`-keyed review, its verdict and `as_of`.
6. **Provenance** — commits and files for everything above.

Items 3, 4 and 5 are what separate this from grep. The corpus's most valuable answers are
*"no — and here is the commit that killed it"* and *"nobody knows, and here is the search that
established that as of August"*.

### The tools

`ask` (the RAG entry point: free text → claims, objects, concepts, bridges, closed routes, ranked,
with provenance) · `search_claims` · `get_claim` · `add_claim` (with duplicate refusal) ·
`update_claim` · `add_link` · `remove_link` · `supersede` · `refute` · `quarantine` ·
`resolve_claim` · `object_forms` · `domain_map` · `regime` (everything holding at a parameter
setting, and everything used outside the regime it was proved in) · `concept` · `bridges` ·
`provenance` ·
`at_commit` · `contradictions` · `frontier` · `negative_ledger` · `literature`
(has this been searched for, what was the verdict, and how old is it) · `lint_ledger`.

For the mathematics: `add_formula` · `get_formula` · `search_formulas` (by symbol, object, or
expression fragment) · `identities_for` (every relation involving an object) · `add_step` /
`refute_step` (a derivation hop, with its own provenance and standing) · `derivation` (the chain
to a formula — every step's concept, commit, and standing) · `independence` (are the live paths
genuinely independent, or restatements) · `downstream` (what breaks if this step or formula
falls) · `specializations` · `substitute`.
