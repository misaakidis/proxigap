# APPROACH — where the corpus actually stands, and what to do next

*Amendment to `PLAN.md`, written 2026-09-05 against `origin/main` `c426586`.
`PLAN.md` is still the methodology and its reasoning is intact. This document
records what the first build produced when measured, and the four changes that
follow from the measurement.*

---

## Part 0 — If you are resuming, read only this

1. `PLAN.md` Part 0, then this Part 0, then `STATE.json`, then the tail of `LOG.md`.
2. The registries in full: `graph/domains.json`, `regimes.json`, `objects.json`, `concepts.json`.
3. **Before writing anything about a subject, call `dossier` on it.** That is the new step, and
   it is the one that stops the same mechanism being re-derived under a second name.
4. **Read the note, never the commit message**: `python3 corpus/batch.py read <sha>`.
   `body` shows the message and now says, above it, that it is a pointer.
5. Pin the anchor while you have the blob open: `python3 corpus/batch.py anchor <sha> <file> <text>`.

The five refusals of `PLAN.md` stand unchanged. This adds a sixth:
**do not bank about a subject before reading its dossier**, because the corpus's own history
says the duplicate is the default outcome, not the unlucky one.

And a seventh, added in gap-backfill batch 42 after it was violated:
**never write a node id that already exists.** Mint through `corpuslib.mint()`, which refuses
an occupied id and prints the incumbent's `expr` and `standing` so the collision can be read.
The failure it was written against: a *weight floor* refuted in the odd-tower lane was banked
under `M.weight_floor`, an id already held — LIVE, PROVED — by the ideal-lattice minimum
`w >= p^{2/d}`, with two nodes resting on it. Invariant 15 caught the wreck one step later, but
only because the survivors happened to be support edges. A collision is almost never a mistake
in the id: it is two objects sharing a name, which is this programme's signature error, and the
correct response is to bank the newcomer under its own id and mint a `K.*` claim recording that
the name is overloaded.

---

## Part I — What the first build produced, measured

The v2 corpus was built to `PLAN.md` in 19 batches, reached genesis, and lints clean at 0
problems. It was also, until this session, **on an unmerged branch**
(`claude/admiring-edison-khsnq3`, tip `4e67f3a1`), so `corpus/` on `main` held `PLAN.md` and
nothing else and the registered MCP server had no script to run. PR #5 merged that branch at
`bdd0790` — the plan — and the 43 commits that built the corpus came after and were never
merged. That is a delivery failure, not a design failure, and it is fixed first because
everything else is invisible without it.

Then the measurements. Each is a number, not an impression.

### 1. Gate 0 was violated at scale — 148 of 226 load-bearing nodes

| | |
|---|---|
| claims at `read_depth: COMMIT` | **73 of 92** |
| formulas at `read_depth: COMMIT` | **101 of 134** |
| PROVED/THM nodes mined from a commit message | **148** |
| provenance tuples with no `anchor` | **241 of 383** |

`PLAN.md` Part III opens with *"the commit is a pointer, never a source"* and calls it the
single largest slice of the risk. Two thirds of the corpus was mined from commit messages
anyway. Blaming the discipline is the wrong reading — **the toolchain had no other option**.
`batch.py` offered `next` (subjects) and `body` (the message). There was no command that showed
a note. The gate was written into the plan and out of the tools, and the tools won.

And unanchored provenance is not a cosmetic gap: linter invariant 1, the one that makes
provenance unrottable, verifies that the anchor resolves in the file blob. On 241 tuples there
is nothing to verify.

Improvement 2 already showed what reading costs and buys: of the three nodes it upgraded,
**reading changed the content in all three**, and one — `M.parseval_bound` — turned out to
carry an unnoticed payoff, *N₁₆ ≤ 2^93.7·√(1+Θ_off)*, twenty-two bits below the packing bound.
That was found by opening one note. There are 145 more at that depth.

### 2. The truncation was in the presentation layer, and it was total

The store held every statement whole. Everything that read the store cut it:

```
build.py     statement[:110] and [:90]   ATLAS, FRONTIER, NEGATIVE
             expr[:90] scope[:80] what[:80] why_closed[:50] asks[:110]
             buys[:60] verified_how[:60] quarantine subject/why/question[:70]
mcp_server   ask text[:160]/[:200], closed-route why[:200],
             literature summary[:150], quarantine subject[:80]
corpuslib    near_duplicates candidates[:120]
```

Twenty sites. So a human reading `views/` and a fresh session calling `ask` both saw an
abbreviation, mid-word, and neither was told. The last one is the worst: the near-duplicate
refusal is `PLAN.md` Part V.2's *"single most important anti-drift mechanism"*, and it showed
the candidate it wanted you to recognise with the end cut off.

The cap that keeps a claim readable is `STATEMENT_MAX_CHARS = 400`, enforced at write time. A
reader-side slice is a second, silent cap stacked on top of it.

### 3. Coverage is thin, and thin unevenly

| | banked | `PLAN.md` budget |
|---|---|---|
| objects | **27** | ~80 |
| concepts | 78 | ~100 |
| formulas | **134** | ~250 |
| claims | 92 | — |
| steps | 91 | — |

92 claims over 3669 commits. Eleven domains, of which `D.coding` holds 46 claims and `D.padic`
and `D.quantum` hold one each. **49 of 78 concepts have two or fewer nodes attached.** Four
objects — `O.code`, `O.eps_star`, `O.grain`, `O.line` — have exactly one.

The corpus already knew part of this: its own lint notice reports *2026-07 swept at 1.7% of
2206 commits* and warns that absence there is UNSEARCHED, not absent. What it could not report
is the same gap **per subject**, and that is the gap this amendment closes (Part II.3).

### 4. 714 commits are entirely unbanked, and they are the newest ones

`incremental.watermark` is `bdd0790` (2026-08-20). `origin/main` is `c426586` (2026-09-05).
**714 commits in between: 565 in August, 149 in September, 0.0% swept.** They contain the O
lane end to end — the boolean chart, the syzygy module, the 656-member census — and the
material that is currently the program's frontier: `§§77-79`, *SAFETY(3) IS PROVED*, the
refutations at the prime 3, and `§80`'s general rung. None of it is in the corpus, so the
corpus cannot presently answer a question about the program's own current position.

### 5. Duplication is the observed default, and the repo says so in its own voice

`994777cb` (O020): *"Seventh duplication of the session, caught only when 'chirality' was
first grepped."* Seven, in one session, caught once, by a grep that happened to occur. This is
the failure the user names as *"many times we reinvent things with the same or equivalent
framing"*, and it is not a discipline problem either — nothing assembled what was already known
about a subject, so the cheapest path to an answer was to derive it again.

---

## Part II — Four changes

Three are already made. The fourth is the traversal decision.

### 1. The presentation layer may not truncate, and the linter enforces it *(done)*

All 20 sites render the whole field. `corpuslib.presentation_truncation()` scans `build.py`,
`mcp_server.py`, `corpuslib.py` and `batch.py` for a slice on any of 27 text fields, and
`lint()` reports each as a **problem**, not a notice. It caught three sites the manual pass
missed, which is the argument for having it.

### 2. The note is made the cheap option *(done)*

```
batch.py read <sha>                    the note text this commit added or changed, in
                                       full — whole blob if new, 12-line-context diff if
                                       modified, and an explicit "NO NOTE FILES, do not
                                       bank the message instead" when there is none
batch.py anchor <sha> <file> <text>    verify an anchor resolves in that blob; print the
                                       verbatim line to paste
batch.py body <sha>                    unchanged, but now prints the Gate 0 warning first
```

`read` classifies files: prose (`.md`, `.txt`, `.tex`) is a source; experiment scripts and Lean
modules are named and explicitly marked *cite in an `evidence` record, never mine for claims* —
which is `PLAN.md`'s own rule, now visible at the moment of reading rather than in a document
read once.

`anchor` exists because 241 tuples went unpinned for a mechanical reason: an anchor must be
verbatim, and getting it verbatim by hand out of a 30k-character note is fiddly enough to skip.

### 3. `dossier` — the subject-keyed view, with the unread remainder named *(done)*

The material about one object lived in nine claim shards, eight formula shards, `steps.json`,
`bridges.json`, `literature.json`, `questions.json` and `quarantine.json`. Nothing assembled it.

`corpuslib.dossier(g, id)` returns the assembled file — live, closed and why, the derivation
steps that touch it, its bridges, its open questions, whether the literature was searched — as
`build.py --dossier <id>`, as the generated `views/DOSSIERS.md` (105 entries), and as an MCP
tool to be called **before** deriving anything about a subject.

Its second half is what makes it honest. `unbanked_mentions()` greps the HEAD tree for the
subject's aliases and subtracts the files the corpus already cites, so every dossier ends with
what it has *not* read:

| subject | banked nodes | mentions in files the corpus does not cite |
|---|---|---|
| `C.fold` | 5 | **8385** across 1470 files |
| `O.crystal` | 37 | **5566** across 918 files |
| `O.rung` | 13 | **5348** across 845 files |
| `O.TIV` | 11 | **508** across 113 files |

Those numbers are the reading list, ranked by density, and they are the closest thing to a
progress bar this work can have. *Absence from a dossier is UNSEARCHED, not absent* — the rule
`coverage()` applies to time, applied to subject.

### 4. The 714-commit gap is a **backfill**, walked backwards — not a forward increment

`STATE.json` currently says new commits are processed *forward*, oldest-first, and gives the
reason: the history is already banked, so a new retraction lands on a node that already exists.
**That reasoning is sound for a small increment and wrong for this one.**

It holds when the increment is short enough that the retraction and the thing it retracts are
read in the same sitting. Over 714 commits it fails on its own terms, and the commit subjects
say so before a single note is opened:

- `994777cb` O020 — *correction: O018's chirality formula RE-DERIVES SAFETY.md S059's banked [T]* — retracts a commit two steps earlier
- `d55071b8` O021 — *one physics transfer is WITHDRAWN*
- `a7ceb913` O024 — *what I called TIV is a SYMMETRY, NOT a culprit* — reverses O023's reading
- `1452003` — *the pre-§77 harnesses still print the superseded fence line*
- `30aa4173` O025 — the canonical document rewritten *to state only what stands*
- `§§74-75` — *the chain after the refutations*, two refutations at the prime 3

Processed forward, each of those is a claim banked and then repaired. `PLAN.md` Part VI already
ruled on this: *"Every correction is read before the thing it corrects, so a wrong claim is
never banked and later repaired — it is never banked. Forward traversal has the opposite
property, and forward traversal is what produced v1."* The gap is a second backfill and gets
the second backfill's traversal.

**Concretely:** `backfill.cursor` → `c426586`, `backfill.target` → `bdd0790`, walk down. Forward
mode resumes only once the gap is closed, and `STATE.json` should carry the rule that decides
it: **an increment over ~50 commits is a backfill and is walked backwards.**

---

## Part III — The order of work, and what each phase is worth

Five phases. Each has an exit test that is a number, so "is this working?" is answerable
without re-reading the notes.

### P1 — land and repair the workflow *(done this session)*

Corpus merged onto the working branch; truncation removed and linted; `read`, `anchor` and
`dossier` added; `DOSSIERS.md` generated. Exit test: `build.py --lint` at 0 problems with the
truncation invariant live. **Met.**

### P2 — the 714-commit gap, backwards, note-first *(DONE — batches 20–51)*



~29 batches at the `PLAN.md` ceiling. Highest value in the repository and 0.0% swept: it is
both the program's current position and the material the final paper is written from. Read
`SAFETY.md`, `SAFETY_CHAIN.md`, `THE_BOOLEAN_CHART.md` and `notes/PRIZE_PROOF_O026_*.md` as
blobs at their commits — not the working-tree copies, which are the merged result of every
correction and lose the order the backwards walk exists to preserve.

Expect this stretch to be formula-dense: `§77`'s mass bound `(|T|−2)² ≤ 9δ`, the mod-2 mass
law, the half-split eliminations `(3,3) (3,7) (7,3) (4,6) (6,4) (5,5)`, `§80`'s general rung.
Every one is an equation with a domain of validity, which is a `FORMULA` with `holds_when`, not
a claim about a formula (`PLAN.md` Part IIIc §1).

**Checkpoint after 5 batches**, on the `PLAN.md` Part VI questions, plus one this build earns:
*what fraction of new nodes are at `read_depth: NOTE` with a pinned anchor?* If that is not
near 1, the `read`/`anchor` tools have not changed the behaviour and the problem is not tooling.

Exit test: watermark at `bdd0790`, 2026-08 and 2026-09 out of the sampling warning.

**Result, measured.** 714 of 714 commits swept in 32 batches. The graph went from
`{claims 174, formulas 449, objects 42, concepts 139, literature 14, closed 44}`
to `{claims 260, formulas 522, objects 43, concepts 145, literature 68,
questions 20, closed 48}`. Lint clean at 0 problems with `--anchors` at every
batch bound.

**What the backwards order actually bought** — five findings a forward sweep
would have missed, each recorded with its node:

1. `M.answer_point_general` — `δ* = 1 − ρ − a*/n` with `a*−1 = n/log₂|F|`. The
   corpus held `δ* = (n−κ−2)/n`, i.e. `a* = 2`. Different numbers at `n = 2^20`.
   Read newest-first, the general law arrives already knowing the instance, so
   it was banked as a `generalizes` edge instead of a collision.
2. `K.lattice.three_objects_are_called_the_weight_floor` — the third object is
   dated **two days before** the note that established the first two. A forward
   sweep banks the count of two and stops looking.
3. `M.base_constant_bracket` (REFUTED) — a floor of `0.82`, "proved-modulo",
   that the exact value `log₂3/2 = 0.79248` violates. The two numbers are six
   rounds and two documents apart.
4. `K.coding.gaps_are_not_local_properties` — [GG25] §5's obstruction, retracted
   by its own §6. Forward, the obstruction is banked and the retraction never
   met.
5. `K.method.a_commit_said_retracted_while_it_banked` — two commits titled
   "r524 retracted" whose diffs bank the attack. Gate 0 as a receipt rather than
   an argument.

**And two cross-lane confirmations**, both between nodes that do not cite each
other: `M.instance_density`'s `0.79 < 0.9408` against
`M.lit.low_density_threshold` (the literature entry that says both rounds
compare against that number and neither cites it), and
`K.coding.the_certificate_map_expands` against
`K.lattice.the_sis_regime_is_inverted` — the same counting inversion, four days
and two lanes apart.

**The precedent.** `K.method.backwards_systematization_is_prior_art`: this method
was run once before in this repository, on a 22-commit window, with the same
rationale — *supersession recorded only in prose does not propagate* — after an
audit found a corrected constant still living in six paper-facing files. This
corpus is that method at the scale of the whole history.

### P3 — the Gate 0 repair sweep *(in progress)*

The 148 message-mined PROVED/THM nodes, ranked by transitive `downstream` count — repair what
is load-bearing first, which is the ranking improvement 2 used and it was right. For each: open
the note, pin the anchor, and **expect the content to change**, because it did in all three
cases tried so far. Nodes with no downstream and no citation can stay at `COMMIT` depth
provided the linter keeps flagging them; the notice is the honest record, and clearing it by
relabelling rather than reading would be the one unrecoverable mistake available here.

Exit test: 0 message-mined nodes among those with downstream ≥ 1; unanchored tuples under 50.

**Progress.** 148 → 117 message-mined nodes; 241 → 208 unanchored tuples. Repaired **by note,
not by node** — one note read in full repairs every node citing it, which is five to eight at a
time in the dense clusters (R419, R423, R424, R425, R427).

**What the repair actually changes.** The formulas the first backfill mined were, so far,
*accurate*. What the commit messages did not carry were the **consequences**, and those are what
a paper is made of — eight banked so far, including `K.coding.more_soundness_is_easier`
(demanding more security shrinks the allowance and pushes the whole capacity regime below
`n_clean`, so *weakening `ε*` is what creates the open problem*) and
`K.coding.safety_cannot_be_domain_only_for_all_primes` (modulo the place where the entire digital
machinery lives, all admissible primes are the same element).

**The defect the sweep found, and the invariant that now prevents it.** Thirteen nodes, one edge,
four steps and one bridge were provenanced to `corpus/views/ATLAS.md` — a file whose own second
line reads *"Generated by `corpus/build.py`. Do not edit."* They cited the **superseded v1
corpus's rendering of the v1 graph**: the chain to an external source was not weak, it was absent,
and the graph they were mined from is the one this rebuild exists because it failed. Every one of
those tuples *resolved* — file present, commit real, anchor would have matched — so nothing short
of reading the cited file could have found it.

`corpuslib.is_self_citation` now makes provenance into the `corpus/` subtree an **error**, and it
found **19** sites where a hand pass over the node table had found 14. All nineteen are
re-provenanced to primary notes, Lean modules and experiments, verified at `c426586`.

The rule is the whole subtree, not just `views/`, and it has no exemption list — an exemption list
is how this comes back. It refused this session's own first attempt to record the finding as a
claim sourced to `APPROACH.md`, and the claim was dropped rather than the rule bent: **the graph
does not get to hold a statement it cannot source.** The finding lives here and in `LOG.md`
instead, which is where methodology belongs.


### P4 — the dossier saturation sweep, subject by subject

The pass that answers *"a complete image of all info related to objects, topics, mechanisms"*,
and the one that cannot be done commit-first — commit order is the right **adjudication** order
and the wrong **retrieval** key. For each registered object and concept, take the top uncited
files from its dossier by mention density, read them, and bank, attest or quarantine. Then
register the objects that turn up unregistered, which is what closes 27 → ~80.

Ranked by density, so the 1114-mention `Proxigap/Domain/ROUTES.md` is the first thing read for
`C.fold` rather than the 1470th. Progress is the falling unbanked count per subject, recorded
per batch.

This is also where **`payoff`** gets filled — 128 LIVE formulas have none, and it is the only
field that indexes mathematics by consequence, which is precisely what a paper needs.

Exit test: no registered subject with a four-digit unbanked count; objects near budget;
`≤2 nodes attached` concepts down from 49.

### P5 — derivations, independence, and the paper views

91 steps for 134 formulas is a thin DAG, and `independence()` — the query that decides whether
a headline result is genuinely triple-confirmed or one argument in three costumes — is only as
good as the steps under it. `PLAN.md` names the deferred case explicitly: the three derivations
of the answer point (linear geometry, tree, spectrum) were never entered as separate steps, so
the program's most-cited independence claim is currently unchecked by the mechanism built to
check it.

Then the views the paper is written from: the derivation DAG per headline result with
independent paths marked; everything live at `G.prize`; and the negative ledger, which is the
half a referee asks for.

Exit test: `independence()` returns a sourced answer for every headline result, and each
`equivalent-to` cluster has exactly one `canonical: true`.

---

## Part IV — Two open schema questions, flagged not decided

**1. Is a *thread of work* a node?** The user asks for objects, **topics** and mechanisms.
Objects are `OBJECT` and mechanisms are `CONCEPT`. "Topic" mostly lands on `CONCEPT` too, and
`dossier` assembles it either way — but a thread like *the safety chain* or *the antipodal law*
is not a mechanism and not an object, and it is currently representable only as the set of
claims that happen to share concepts. A `THREAD` node would fix that. It would also be the
closest thing in this schema to a round number, which `PLAN.md` bars for good reasons, and the
distinction — a thread is a subject, a round is a session artifact — is real but thin. **Not
minted. Decide before P4**, since P4 is where the absence would bite.

**2. Should `CONCEPT` carry provenance?** Concepts hold `name` and `gloss` and nothing else —
no `defined_at`, no `definition_quality`. `OBJECT` carries a graded citation precisely because
undefined objects are where wrong-object errors hide, and the same argument applies to a
mechanism used across domains. 78 concepts × one citation is a real cost. **Recommend: grade
concepts on first use in P4, not as a bulk migration** — the same lazy-pinning rule the corpus
already applies to anchors.

---

## Part V — What has not changed

`PLAN.md` is not superseded. Its five gates, its two structural fixes, its treatment of
mathematics as a graph with refutable steps, and its judgement that backwards is the only safe
direction were all correct, and the parts of the build that followed them are the parts that
worked — the formula ledger is the strongest thing in the corpus, and `independence` as a
computable query is the right idea awaiting the steps to run on.

What failed was the distance between the plan and the tools. Every measurement in Part I is a
place where `PLAN.md` stated a rule and nothing in the repository made the rule the cheap path:
Gate 0 with no `read` command, unrottable provenance with no `anchor` command, a
duplicate-refusal message that truncated the duplicate, and a subject-keyed knowledge base with
no subject-keyed view. The four changes in Part II are all of that one shape, and the test of
whether they took is P2's checkpoint: **new nodes at `NOTE` depth with pinned anchors, as a
fraction.** If the tools were the cause, that fraction is near 1. If it is not, the cause is
somewhere this document has not looked.
