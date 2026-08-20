# The corpus — plan, schema, and resumable methodology

*HEAD `5940b46`, 3661 commits, genesis `d083cd1b` (2026-07-19). Scope: **the whole program, all
domains, HEAD → genesis.** v1 is parked unmodified in `corpus/bk/`.*

---

## Part I — Why v1 failed

v1 was 938 claims, 16 objects, 1015 edges. It was well engineered and it lints clean, so the
failure is in the design. Six causes, each tied to a symptom.

**Claims went stale and wrong — because there was no time axis.** v1's claim record has 27 fields
and not one is temporal: no commit, no date. So *"has anything since overturned this?"* could not
be asked mechanically, only re-derived by reading — which is what a ledger exists to avoid. The
result is measurable: v1 holds **37 REFUTED and 9 supersessions**, against a history whose commit
bodies contain **237 retractions, 145 withdrawals, 732 refutations, 86 supersessions**. The
retraction record was always in git; the ledger never joined to it.

**Provenance pointed at mutable files.** `home: notes/X.md#L318` names a working-tree path. Notes
get rewritten; the line moves; the anchor rots silently. v1 added a `home_anchor` substring check
to compensate, which catches a *missing* anchor but still cannot say *when* the claim was true.

**The graph is barely a graph.** 440 of 938 claims (47%) have no outgoing edge; **304 (32%) are
fully isolated** — no edge in, no edge out. 61% of all edges are one kind (`needs`).

**No domain layer, no concept layer.** The schema had `object`, a free-text `track` (30 values, 89
nulls) and `cluster`. There was no node for a *field* — coding theory, statistical physics,
quantum, lattice crypto, arithmetic geometry, p-adic analysis, information theory — and none for a
*concept or mechanism*; `technique` was a string on 374 rows, not a citable node. This program's
thesis is that these fields are one object seen from different sides. In v1 that thesis is
structurally unrepresentable: there was nothing to draw the connection between.

**Objects were bare strings, so wrong-object errors were invisible.** 16 registered objects but 25+
distinct `object` values in use, including near-duplicates (`delta_star` / `delta star`, `fold` /
`the fold`). `corpus/bk/PROPOSAL_object_registry_normalization.md` diagnosed this on 2026-07-30 and
was never executed. Worse, nothing was typed: `δ*` was banked as an MCA threshold when it is a
**list-side** threshold — a factor of 2^128.8, one bit more than the prize's entire allowance —
and `OPEN.SPORADIC.N256` was posed for the wrong object outright. Both were caught by hand, in a
note, months later.

**Statements were unbounded prose.** No length discipline; one `lean` field is a 900-character
paragraph with a refutation buried inside it. The claim and the discussion of the claim became the
same object.

*And the scope froze:* declared as "paper sections 00–13", last written 2026-08-19. The whole
recent frontier — LANDING_DIGITAL, the digital theorem, the pencil kill, the carry law, the
crystal identification, the collapse to (n, ρ) = (256, 1/2) — is absent.

---

## Part II — Design

### 1. Provenance is a commit and a file. Nothing else is bookkeeping.

Every claim carries one or more provenance tuples:

```yaml
provenance:
  - commit: 5940b46          # immutable, verifiable: git cat-file -e
    date:   2026-08-20
    file:   notes/....md     # verifiable: git show 5940b46:notes/....md
    anchor: "E_T(z) = prod (1 - zeta^{2a} z^2)"   # verbatim, must appear in that blob
```

Three properties follow, and they are the whole point:

- **It cannot rot.** The tuple names a blob that is frozen forever. A later rewrite of the note
  does not invalidate it; it just means the claim needs a *new* tuple.
- **It gives the time axis for free.** Commit order is a total order. "Is anything after
  `5940b46` retracting this?" is a query, not a judgement.
- **It is checkable without reading.** `git show <commit>:<file> | grep -F <anchor>` is the
  verification, and the linter runs it.

Multiple tuples on one claim are the norm, not the exception: the same result re-derived in three
commits is **one claim with three attestations**, never three claims. That is the mechanical fix
for v1's lens double-counting.

> No round numbers anywhere. Rounds are a session artifact — 415 numbers over 442 commits, with
> gaps and collisions, and thousands of commits carry none. Commits and files are what the
> repository actually guarantees.

### 2. Claims are small. Integration lives in the graph.

A claim is **one assertion, at most three sentences**. Hard cap enforced by the linter. If it
needs a paragraph, it is either two claims or it is a claim plus discussion — and the discussion
stays in the note, which the provenance already points at.

There is no summary field, no narrative field, no synthesis field. **The systematization is the
edges.** A claim that only makes sense alongside four others says so with four typed edges, not
with four sentences of context. This is what makes the corpus queryable rather than re-readable.

| field | rule |
|---|---|
| `statement` | ≤ 3 sentences, ≤ 400 chars, one assertion, no hedging prose |
| `precise` | the formula/inequality verbatim, optional, no prose |
| `status` | see below |
| `object` | required, must be a registered `OBJECT` id |
| `domains` | required, ≥1 registered `DOMAIN` id |
| `concepts` | registered `CONCEPT` ids used |
| `provenance` | required, ≥1 tuple |
| `scale`, `null` | required when `status: MEASURED` |
| `edges` | typed, see below |
| `killed_by` | required when `REFUTED` / `SUPERSEDED`: the commit that did it |

### 3. Node types

| type | id | what it is |
|---|---|---|
| `DOMAIN` | `D.statmech` | a scientific field the program touches. Closed set, ~12 |
| `OBJECT` | `O.delta_star.LD` | a mathematical object, **with a type signature**. Registry |
| `CONCEPT` | `C.fold`, `C.annealed_null` | a reusable mechanism/technique/idea. Registry |
| `CLAIM` | `K.<domain>.<slug>` | one assertion. The atom |
| `BRIDGE` | `B.<domA>.<domB>.<slug>` | a typed cross-domain link |
| `QUESTION` | `Q.<slug>` | an open obligation + what would settle it + what it buys |

`REFUTED` and `TERMINAL` are **statuses on a claim**, not a separate store — a closed route stays
on the map with its killing commit attached, visible everywhere and citable nowhere.

`BRIDGE` and `CONCEPT` are the node types v1 lacked, and they are the ones that carry the
unification work this program is actually about.

### 4. Objects carry type signatures

```yaml
id: O.delta_star.LD
name: "δ* (list-decoding)"
signature:
  of: [n, rho]
  returns: "radius, as a fraction of n"
  NOT: "the MCA threshold — that is O.delta_star.MCA and is strictly smaller"
kin: [O.delta_star.MCA]
separation: "2^128.8 at rate 1/2 on the level-4096 coset family"
```

The `NOT:` line is the field v1 lacked. A claim declares `object: O.delta_star.LD`; the linter
refuses one whose statement measures a kin object instead. This is the check that would have
caught both known wrong-object errors at write time.

### 5. Bridges are typed, and only some may carry deduction

| type | in a proof path? |
|---|---|
| `ISOMORPHISM` | yes — proved identification across domains |
| `SPECIALIZATION` | yes, hypotheses printed inline |
| `SHARED-MECHANISM` | intuition only; must name the shared `CONCEPT` |
| `ANALOGY` | **no** — decoration; requires a `fence` saying why |

### 6. Status

`THM` (Lean-checked or paper-rigorous, no known gap) · `PROVED` (rigorous, not formalised) ·
`MEASURED` (computed at stated scale, with a stated null) · `DERIV` (heuristic step) ·
`OPEN` · `TERMINAL` (true, verified, leads nowhere — cite freely, never build on) ·
`REFUTED` (false — visible everywhere, citable nowhere) · `SUPERSEDED` (names its successor).

### 7. Linter invariants

1. Every provenance tuple verifies: commit exists, file exists at that commit, anchor appears in
   that blob.
2. **No commit later than a claim's newest provenance retracts it** — checked against the
   retraction index (Part III step 1). *The v1 killer, now mechanical.*
3. Every claim has ≥1 registered `object` and ≥1 registered `domain`. **Zero orphans.**
4. `statement` ≤ 3 sentences and ≤ 400 chars.
5. `MEASURED` without `null` and `scale` is an error.
6. No support edge onto `REFUTED`, `TERMINAL`, or `SUPERSEDED`.
7. No `ANALOGY` bridge on a proof path.
8. `object` must be type-compatible with what the statement measures (kin check).
9. Supersession chains acyclic; every non-head names its successor and its killing commit.
10. A restatement attaches as an extra provenance tuple, never as a new claim.

---

## Part III — Methodology (resumable)

### Step 1 (once, mechanical) — build the retraction index

One pass over all 3661 commit bodies, scripted, no judgement. Extract every sentence carrying
retraction language (`RETRACT`, `WITHDRAW`, `CORRECT`, `REFUT`, `SUPERSED`, `was wrong`,
`self-correct` — ~3100 hits) into `corpus/graph/retractions.json`:

```json
{"commit": "b22c356", "date": "...", "text": "410-D withdrawn: the scheduled mean overlap IS the Johnson threshold identically", "targets_text": "..."}
```

Built **first**, before any claim is written, so invariant 2 is enforceable from the first batch.
Its entries are raw text — matching them to claims is the curator's job during traversal, and each
match is recorded as `killed_by`.

### Step 2 — traverse commits, newest → oldest

`git rev-list HEAD` descending. **Batch = 25 commits.** ~146 batches.

Most commits are small: 2298 of 3661 touch 1–2 files, 868 touch 3–5. Two speeds:

- **Full read** — a commit that adds or substantially rewrites a `.md` note. The note is the
  content; read it, mine it.
- **Skim** — WIP, experiment-only, `tex/`-only, figure-only commits. Read the commit body only.
  Harvest any retraction language and any number that pins a claim; move on.

For each substantive commit:

1. Read the commit body (these are dense — they read as abstracts) and the file(s) it touched.
2. For each assertion in it, ask: **is it still true given everything already processed** — which,
   going backwards, is *everything later*?
   - **retracted later** (the index knows) → record as `REFUTED`/`SUPERSEDED` with `killed_by`, or
     attach the killing commit to the existing claim. Never bank it live.
   - **survives, new** → mint a claim. ≤3 sentences. Register any new object/concept/domain/bridge.
   - **survives, already banked** → add a provenance tuple to the existing claim. Do not mint.
   - **open** → `QUESTION`, unless something later settled it.
3. Draw the edges — to objects, domains, concepts, and to other claims. *This is the work.* A
   claim banked without edges is a claim that will not be found again.
4. Lint. Commit. Update `STATE.json`.

### Step 3 — why backwards is right, and not stylistic

Going HEAD → genesis, **every correction is read before the thing it corrects.** A wrong claim is
therefore never banked and later repaired — it is never banked. It goes straight in as closed,
with its killer already in hand. Forward traversal has the opposite property, and forward
traversal is what produced v1.

The 16 root `SYNTHESIS_*.md` documents are pre-digested range summaries. Each is read as the prior
for the commit range it covers, when the traversal reaches it.

### Step 4 — the cursor: `corpus/STATE.json`

Rewritten after **every** batch. A fresh session reads `PLAN.md` + `STATE.json` and resumes with no
other context.

```json
{
  "head_at_start": "5940b46",
  "last_processed_commit": "5940b46",
  "commits_processed": 0,
  "commits_remaining": 3661,
  "batch_size": 25,
  "counts": {"claims": 0, "objects": 0, "concepts": 0, "domains": 0, "bridges": 0, "questions": 0, "refuted": 0},
  "saturation": {"new_claims_last_batch": null, "consecutive_dry_batches": 0},
  "open_contradictions": [],
  "deferred": []
}
```

### Step 5 — saturation

Expect claims to accumulate fast near HEAD and flatten sharply going back: the early history's
value is mostly closed routes and provenance for results already banked. When a batch of 25 yields
**0 new claims and 0 new bridges**, log it. After three consecutive dry batches, switch to
*provenance-and-negatives-only* mode for the remainder, which is several times faster.

### Step 6 — v1 is a candidate list, not an import

v1's 938 claims live in `corpus/bk/ledger.json` and **nothing is imported wholesale**. A v1 claim
enters only by being re-attested against a commit during traversal. Its 37 REFUTED rows and 4
terminology collisions are worth consulting directly — v1 was right about those.

---

## Part IV — On disk

```
corpus/
  PLAN.md                 this document — methodology, resumable
  SCHEMA.md               normative field and invariant reference
  STATE.json              the cursor
  graph/
    domains.json          ~12
    objects.json          registry, with type signatures
    concepts.json         registry
    bridges.json
    questions.json
    claims/<domain>.json  sharded by domain
    retractions.json      built once in step 1
  build.py                regenerates views; --lint runs the invariants
  mcp_server.py           extended; invariants enforced at write time
  views/                  generated, never hand-edited
  bk/                     v1, frozen, unmodified
```

Sharded deliberately: v1's `ledger.json` was a single 5 MB file, so every write rewrote it and
every read loaded all of it. A batch here touches 2–3 small files.

## Part V — MCP surface

All twelve v1 tools are kept — write-time invariant enforcement is v1's best property and the
reason it lints clean. Retargeted at the new schema, plus:

| tool | question |
|---|---|
| `ask` | **the RAG entry point** — free text → claims + objects + concepts + bridges + closed routes, ranked, with provenance |
| `domain_map` | what does the program say about *statistical physics* / *lattices* / *quantum*? |
| `concept` | where does *the fold* / *the annealed null* appear, across every domain? |
| `bridges` | what connects domain X to domain Y — proved, or decoration? |
| `provenance` | which commits attest this claim, and has anything later touched it? |
| `at_commit` | what did commit `<sha>` assert? |
| `contradictions` | which live claims disagree? |

## Part VI — Sequencing

| phase | work |
|---|---|
| 0 | schema, sharded store, linter, extended MCP server |
| 1 | retraction index over all 3661 commits (mechanical, one shot) |
| 2 | domain / object / concept registries seeded from the first few batches + the 16 synthesis docs |
| 3 | **backwards traversal, HEAD → genesis**, 25 commits per batch, committing each |
| 4 | bridge sweep, contradiction sweep, views |

Phase 1 before phase 3 is deliberate: with every retraction extracted up front, the
"nothing later kills this" invariant is enforceable from the very first claim written.
