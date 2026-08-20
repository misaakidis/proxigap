# Corpus v2 — plan, methodology, and resumable procedure

*Drafted 2026-08-20, at HEAD = `5940b46` (PRIZE ROUND 429), history = 3660 commits,
415 distinct rounds, 2145 notes, 2055 experiment scripts, genesis `d083cd1b` 2026-07-19.*

**Status: PROPOSAL. Awaiting sign-off. Nothing has been built; v1 has been archived only
(`corpus/archive/ledger_v1_20260820.json`, `corpus/archive/SCHEMA_v1.md`).**

---

## Part I — Why v1 failed

v1 is 938 claims, 16 registered objects, 1015 edges, and it lints clean. It is well engineered
and it still failed, so the failure is in the design, not the execution. Seven causes, each tied
to one of the three symptoms you named.

### Symptom: "many claims were later proved wrong"

**1. There is no time axis.** The claim record has 27 fields and not one of them is temporal:
no round, no commit, no date. So the question *"has anything since overturned this?"* cannot be
asked mechanically, only re-derived by reading — which is exactly what the ledger exists to
avoid. The consequence is measurable: the ledger holds **37 REFUTED and 9 supersessions**,
against a history whose commit bodies contain **237 retractions, 145 withdrawals, 732
refutations and 86 supersessions**. The retraction record was always in git. The ledger never
joined to it.

**2. v1 minted its own ID namespace, disconnected from the program's native one.** The program's
atomic unit is the **round-item** — `429-E`, `416-A`, `410-D` — and there are **361 distinct
ones already cross-referenced between commits** ("426-Q's one surviving term", "427-D's
recursion", "406-E corrected", "410-D withdrawn"). v1 minted `SA.RED.ORBIT`, `OBJ.CODE` instead.
So when round 411 says *"410-D withdrawn"*, there is no mechanical path from that sentence to
any ledger row. This is the proximate cause of cause 1.

### Symptom: "no connections between banked claims and domains, or claims and concepts"

**3. The graph is barely a graph.** 938 claims share 1015 edges. **440 claims (47%) have no
outgoing edge; 304 (32%) are fully isolated** — no edge in, no edge out. 61% of all edges are a
single kind (`needs`). A third of the corpus is a pile, not a graph.

**4. There is no domain layer and no concept layer.** The schema has `object`, `track` (30
free-text values, 89 nulls) and `cluster`. There is **no node type for a domain** — coding
theory, statistical physics, quantum, lattice crypto, arithmetic geometry, information theory,
p-adic analysis — and **no node type for a concept or mechanism**; `technique` is a free-text
string on 374 rows, not a citable node. The program's whole thesis is that these domains are
one object seen from different sides. In v1 that thesis is *structurally unrepresentable*: there
is nothing to draw the connection between.

### Symptom: "measuring/stating wrong objects"

**5. The object registry drifted and was never repaired.** 16 registered objects, 25+ distinct
`object` values in use, including near-duplicate strings (`delta_star` / `delta star`, `fold` /
`the fold`) and sentence-valued singletons. The repo's own
`corpus/PROPOSAL_object_registry_normalization.md` diagnosed this on 2026-07-30, found that
`delta_star` and `harith` were **27% of the ledger with no atlas page**, and was never executed.

**6. Objects have no type signature, so wrong-object errors are invisible.** The corpus caught
two by hand and only by hand: `notes/CORPUS_SYNTHESIS_TOWER_GEOMETRY_20260815.md` found
`OPEN.SPORADIC.N256` **posed for the wrong object**, and found `δ*` banked as an MCA threshold
when it is a **list-side** threshold (the two differ by 2^128.8 — one bit more than the prize's
entire allowance). Nothing in the schema could have flagged either, because an object is a
bare string with a gloss, not a typed quantity.

### Symptom: "exploding with huge-in-text statements"

**7. Statements are unbounded prose.** No length discipline. One `lean` field is a
900-character paragraph with a refutation buried inside it. Retrieval degrades and the
distinction between *the claim* and *the discussion of the claim* is lost.

### And: the scope froze far behind the frontier

Declared scope is "paper sections 00–13"; the ledger was last written 2026-08-19 around round
390. **Rounds 390–429 are absent** — `LANDING_DIGITAL`, the first digital theorem, the 416-A
pencil kill, the carry law, the crystal/cell-closed identification, the budget collapse to
(n, ρ) = (256, 1/2). The most load-bearing recent material is precisely the material the corpus
does not have.

---

## Part II — The design

### The one structural idea: separate the RECORD from the SYNTHESIS

v1 had a single layer, in which a row was simultaneously *a historical assertion* and *a
currently-believed fact*. Those two things have opposite maintenance rules, and merging them is
why wrong claims persist.

| | **Layer A — RECORD** | **Layer B — SYNTHESIS** |
|---|---|---|
| unit | round-item (`R429-E`) | live result / object / concept / domain / bridge |
| written | mechanically, from git | by hand, curated |
| mutable | **never** | continuously |
| can be wrong | **no** — it only asserts *"round 429 item E said X on 2026-08-20 in commit 5940b46"*, which is true forever | yes, and that is why it is small, typed, and linted |
| size | ~1500 items, terse | target 250–400 results |
| you query | for provenance | **for everything else** |

A claim can now only be wrong in Layer B. And Layer B is written **only after seeing every later
round** — which is what the backwards traversal guarantees. That is the structural fix.

### Node types

| type | id form | what it is | closed? |
|---|---|---|---|
| `DOMAIN` | `D.PHYSICS.STATMECH` | a scientific field the program touches | yes, ~10–14 |
| `OBJECT` | `O.delta_star` | a mathematical object, **with a type signature** | yes, registry |
| `CONCEPT` | `C.fold`, `C.annealed_null` | a reusable mechanism/technique/idea that is not an object | yes, registry |
| `RESULT` | `R.<domain>.<slug>` | a live statement, ≤280 chars, with a `precise` field | no |
| `RECORD` | `R429-E` | one round-item. immutable | no, append-only |
| `NEGATIVE` | `N.<technique>.<slug>` | a closed route: `REFUTED` (false) or `TERMINAL` (true, dead end) | no |
| `BRIDGE` | `B.<domA>.<domB>.<slug>` | an explicit cross-domain link, **typed** | no |
| `QUESTION` | `Q.<slug>` | an open obligation + what would settle it + what it buys | no |

`BRIDGE` and `CONCEPT` are the two node types v1 lacked entirely, and they are the ones that
carry the unification work — the thing this program is actually about.

### Object type signatures — the fix for "wrong objects"

Every `OBJECT` carries a signature, not just a gloss:

```yaml
id: O.delta_star
name: "δ*"
signature:
  of: [n, rho]              # what it is a function of
  returns: "radius, as a fraction of n"
  NOT: "an MCA threshold"   # explicit negative type — the exact v1 error
variants:                   # distinct quantities that share the name
  - {id: O.delta_star.LD,  gloss: "list-decoding / occupancy-1 threshold"}
  - {id: O.delta_star.MCA, gloss: "MCA threshold; strictly smaller"}
  separation: "2^128.8 at rate 1/2 on the level-4096 coset family (R.corpus.tower_geometry)"
```

A `RESULT` declares `about: O.delta_star.LD`. The linter refuses a result whose statement
measures one variant while claiming another. This is the check that would have caught both
known wrong-object errors.

### Bridge types — the fix for "no connections between domains"

| type | may appear in a proof path? |
|---|---|
| `ISOMORPHISM` | yes — proved identification of two objects across domains |
| `SPECIALIZATION` | yes, with hypotheses printed inline |
| `SHARED-MECHANISM` | yes for intuition, **no** for deduction; must name the shared mechanism as a `CONCEPT` |
| `ANALOGY` | **no** — decoration; requires a `fence` naming why it is decoration |

Every bridge names its two domains, the concept or object that crosses, the record items that
established it, and its price if it is an `ANALOGY` that was once mistaken for more.

### Statement discipline — the fix for text explosion

- `statement` ≤ **280 characters**, one assertion, no discussion. Lint error above the limit.
- `precise` — the formula/inequality, verbatim, no prose.
- `scale` + `null` — mandatory on anything `MEASURED`, as in v1 (this field was v1's best idea).
- Discussion belongs in the note, which the RECORD already points at. The corpus stores the
  claim, never the argument.

### Invariants the linter enforces

1. Every `RESULT` cites ≥1 `RECORD`, and **no later `RECORD` retracts it** — checkable
   because RECORD is totally ordered by round. *(the v1 killer, now mechanical)*
2. Every `RESULT` has ≥1 `about` edge to an `OBJECT` and resolves to ≥1 `DOMAIN`.
   **Zero orphans permitted.** *(kills the 32% isolation)*
3. Every `OBJECT` has a type signature; every `about` edge is type-compatible.
4. `statement` ≤ 280 chars.
5. `MEASURED` without `null` and `scale` is an error.
6. No support edge onto a `REFUTED`, `TERMINAL`, or superseded node.
7. No `ANALOGY` bridge on a proof path.
8. A `RESULT` restating an existing one attaches as an **additional attestation**, never as a new
   result. *(kills lens double-counting: "five lenses on one theorem is one result")*
9. Supersession chains acyclic; every non-head names its successor.
10. Every `NEGATIVE` names the `RECORD` that killed it and the technique key a literature
    search would hit.

---

## Part III — The methodology (the resumable part)

### Unit of traversal: the round, descending

429 → 427 → 426 → … → 1. Non-round commits (WIP, PAPER, SYNTHESIS, CORRECTION) attach to the
nearest preceding round. 415 rounds, batched **10 per pass ≈ 42 passes**.

### Why backwards is the right direction, and not a stylistic choice

Going 429 → 1, **every correction is read before the thing it corrects.** A wrong claim is
therefore never banked and then repaired — it is never banked at all. It goes straight to
`NEGATIVE` with its killer already in hand. Forward traversal has the opposite property, and
forward traversal is what produced v1.

The 16 root `SYNTHESIS_SESSION_*.md` documents are pre-digested range summaries and are read
**first within each batch**, as the batch's prior.

### Per-round procedure

For each round R, newest first:

1. **Record** — `git log` the commit body (already a structured abstract with labelled items
   `R-A`, `R-B`, …). Script-extract every item into `RECORD`. Mechanical; no judgement.
2. **Read** — the note file(s) the commit added (typically 1 file, 100–270 lines).
3. **Adjudicate each item** against everything already processed (which, going backwards, is
   *everything later*):
   - **killed later** → `NEGATIVE` only, citing the killer record. Never a `RESULT`.
   - **survives, new** → mint a `RESULT`.
   - **survives, restates something already banked** → attach as an extra attestation to the
     existing `RESULT`. Do not mint.
   - **open** → `QUESTION`, unless a later round already settled it.
4. **Register** any new `OBJECT` / `CONCEPT` / `DOMAIN` / `BRIDGE`, with signatures.
5. **Lint. Commit. Update `corpus/STATE.json`.**

### The cursor — `corpus/STATE.json`

Written after **every** batch. This is what makes the task survive context loss:

```json
{
  "frontier_round": 429,
  "last_processed_round": 390,
  "batches_done": 4,
  "counts": {"records": 0, "results": 0, "negatives": 0, "bridges": 0, "questions": 0},
  "open_contradictions": [],
  "deferred": [],
  "notes_to_revisit": [],
  "saturation": {"new_results_last_batch": 0, "consecutive_dry_batches": 0}
}
```

A fresh session reads `PLAN_v2.md` + `STATE.json` and resumes at `last_processed_round - 1`
with no other context.

### The saturation rule

Expect `RESULT` count to rise fast over rounds 429–350 and then flatten sharply: the early
history's value is mostly `NEGATIVE` (closed routes) and provenance, not live results. When a
batch of 10 yields **0 new results and 0 new bridges**, record it. Three consecutive dry batches
is the signal to switch the remaining traversal to *negative-and-provenance-only* mode, which is
much faster.

### Phase 0 — mine v1, do not import it

v1's 938 claims are **candidates, not claims**. Each may enter v2 only by being re-attested
against a `RECORD`. Nothing is imported wholesale. The 37 REFUTED and the 4 terminology
collisions transfer directly into `NEGATIVE` (they were right about those). The archived file
stays at `corpus/archive/ledger_v1_20260820.json` permanently.

---

## Part IV — Structure on disk

```
corpus/
  PLAN_v2.md                  this document — the methodology, resumable
  STATE.json                  the cursor
  SCHEMA_v2.md                node types, fields, invariants (normative)
  graph/
    domains.json              ~12 nodes
    objects.json              registry, with type signatures
    concepts.json             registry
    bridges.json
    results/<domain>.json     sharded by domain
    records/r000-099.json …   sharded by round decade  ← append-only
    negative.json
    questions.json
  build.py                    regenerates views; --lint runs the invariants
  mcp_server.py               extended; invariants enforced at write time
  views/                      generated, never hand-edited
  archive/                    v1, frozen
```

**Sharding is deliberate.** v1's `ledger.json` is a single 5 MB file; every write rewrites it and
every read loads all of it. Sharded by domain and round-decade, a batch touches 2–3 small files.

## Part V — The MCP surface

**Keep all twelve v1 tools** — the write-time-invariant discipline is v1's best property and the
reason it lints clean. Extend:

| new tool | question it answers |
|---|---|
| `ask` | **the RAG entry point.** free text → results + objects + concepts + bridges + negative hits, ranked, with provenance |
| `domain_map` | what does this program say about *physics* / *lattices* / *quantum*? |
| `concept` | where does *the fold* / *the annealed null* appear, across every domain? |
| `bridges` | what connects domain X to domain Y, and is the connection proved or decoration? |
| `record` | what did round N actually say, verbatim? |
| `provenance` | which rounds attest this result, and did any later round touch it? |
| `contradictions` | where do two live results disagree? |

---

## Part VI — Effort and sequencing

| phase | work | passes |
|---|---|---|
| 0 | schema v2, sharded store, extended MCP, record extractor, linter | 1 |
| 1 | **RECORD extraction for all 415 rounds** — mechanical, scripted, done in one shot | 1 |
| 2 | domain / object / concept registries seeded from rounds 429–390 + the 16 synthesis docs | 1 |
| 3 | **backwards synthesis, 429 → 1**, 10 rounds per pass, committing each | ~42 |
| 4 | bridge sweep + contradiction sweep + views regeneration | 2 |

Phase 1 first is deliberate: with all 415 rounds' items extracted *before* any adjudication,
invariant 1 ("no later record retracts this") is checkable from the very first batch.

---

## Open questions for sign-off

1. **Scope** — v2 covers the whole program, all domains, genesis→429? (v1's "sections 00–13"
   scope is a large part of why it went stale. Recommend: whole program.)
2. **Extend `corpus/` in place** (one MCP server, v1 archived beside it) — or a fresh `corpus2/`?
   Recommend in place, per your note about keeping the MCP.
3. **Result budget** — target 250–400 live results. Above that, retrieval quality falls and the
   corpus becomes the pile it is meant to replace. Comfortable with that ceiling?
4. **Lean and experiments** — attach as *evidence* on results (`lean:`, `code:`), or given their
   own node type? Recommend evidence fields; 2055 scripts should not become 2055 nodes.
