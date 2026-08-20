# The corpus organisation system

*Proposed 2026-07-26. Scope: everything feeding paper sections `00`–`13` (through
`13-self-averaging-conjecture`) — "the part until SA". Content past SA (sections `20`+,
`32-crystalware`) is recorded when encountered but not actively swept.*

---

## 0. Why the existing artifacts are not enough

Five organising files already exist and each solves a different problem, none of them this one:

| file | unit | what it does | why it is not the answer |
|---|---|---|---|
| `notes/CORPUS.md` | file | reading map, one line per note | built for the 680/Track-A/monodromy era; ~250 of 749 notes; no status, no supersession |
| `notes/RESULTS.md` | result | flat status-tagged ledger by track | compiled 2026-07-20; six days and ~40 commits stale; no edges between results |
| `objects.md` | object | glossary of objects and edges | identity only — does not say which formulation is which, or what is current |
| `notes/FLAGSHIP_PROOF_LEDGER.md` | claim | the load-bearing claims with prices | curated subset; not a complete index |
| `notes/GAP_LEDGER.md` | gap | the structural mismatches | negative only |

The gap between them is the same gap in all five: **the unit of organisation is the file, and
the unit of truth is the claim.** A note contains six claims at four different statuses, two of
which were later corrected by a different note. No file-level index can represent that.

---

## 1. The primitive — CLAIM, not file

```yaml
id: SA.RED.ORBIT              # namespace.track.slug — stable, citable, never reused
statement: "Exc(p) ≤ (9/2)·T(p)·n²"
status: THM                   # see §2
object: Exc                   # key into the object registry (§3)
form: orbit-count             # WHICH formulation of that object this is
home: notes/PROOF_PATH_conj_SA.md#L318
code: [experiments/c1_T_orbit_count.py]
lean: -
edges:
  - {to: SA.TARGET, kind: implies, under: "sup T/n < ∞"}
  - {to: SA.RED.KCLASS, kind: identity}
supersedes: [SA.RED.T1]       # the earlier "T = O(1)" obligation
terminal: false               # true = TRUE but leads nowhere (keep, mark, don't chase)
fence: -                      # analogy guard, see §4
```

A claim is written once, at its home, and referenced by id everywhere else. Prose cites
`SA.RED.ORBIT`, never "the orbit bound (see the proof path note, §4c, but note the correction
in §4)".

---

## 2. Status — six values, and the three buckets that matter

| status | meaning |
|---|---|
| `THM` | machine-checked in Lean, or paper-rigorous with no known gap |
| `PROVED` | paper-rigorous, not formalised |
| `MEASURED` | computed/observed at stated scale; not proved |
| `EMP` | measured *and being used as if proved somewhere* — a flag, not a status |
| `DERIV` | heuristic derivation or reduction with an unrigorous step |
| `OPEN` | unresolved obligation |
| `REFUTED` | asserted at some point, then disproved |

**The three buckets** — this is the distinction the whole system exists to make, and it is a
three-way split, not the two-way one it is usually described as:

1. **LIVE** — true *and* load-bearing. Appears in the spine.
2. **TERMINAL** — true, verified, and leads nowhere. `terminal: true`. **Kept in full**, shown
   greyed in the atlas, indexed by *technique* in the negative ledger so nobody re-derives it.
   This corpus's terminal findings are among its most expensive assets (the Pauli/spin mapping
   is exact and useless; weighted homogeneity substitutes exactly and relocates the obstruction;
   Boyd–Lawton verified on the cascade spectrum).
3. **REFUTED** — false. Removed from the atlas and the spine entirely; survives **only** in the
   negative ledger, with the refutation and its date, so it is never re-cited as support.

> Terminal ≠ refuted. Collapsing them loses the corpus's best defence against re-work, and
> keeping refuted claims in the atlas is how a corrected mistake gets cited as live.

---

## 3. The object registry — "same object, different formula"

The single highest-value axis in this corpus, because its central difficulty is that one object
has many faces and the faces are *not* all equivalent in the same way.

Each object gets one page. Rows are formulations; the link column is typed:

| symbol | meaning | may appear in a proof tree? |
|---|---|---|
| `=` | exact identity, proved | yes |
| `≡` | reformulation by definition / change of variables | yes |
| `≅` | proved equivalence **under stated hypotheses** — hypotheses printed inline | yes, with hypotheses |
| `~` | analogy, rhyme, shared slogan | **no** — decoration only, must carry a `fence` |

Typing the link is the enforcement mechanism for the corpus's own `[NO-BRIDGE]` / `[RHYME]` /
`[PUN GUARD]` discipline. An `~` edge in a proof tree is a lint error, not a judgement call.

---

## 4. Fences

`fence:` records why a cross-domain reading is decoration: `NO-BRIDGE`, `RHYME`, `ANALOGY`,
`PUN-GUARD`, `TERMINOLOGY-COLLISION`. Terminology collisions get first-class treatment because
this corpus has real ones (two different objects both called *condensate*; *fold depth* used two
ways). The registry stores collisions as an explicit pair so the linter can flag reuse.

---

## 5. Supersession — how "keep the latest version" becomes mechanical

`supersedes: [ids]` forms chains. Views render **only chain heads**. History is reachable but
never displayed by default, and — importantly — a superseded claim keeps its id forever, so an
old note citing `SA.RED.T1` resolves to a tombstone that names its successor rather than to
nothing.

Correction density here is high enough that this must be mechanical: the corpus's own measured
retraction rate on confident claims is ~50%, and several corrections in the last week are
corrections *of corrections* (the `h_max` target moved 2 → n/3-when-3|n → 2 → probably-3; the
`T` obligation moved O(1) → O(n)). A hand-maintained "current state" note cannot track that; a
supersession chain can, and it makes the reversal history itself readable, which is evidence
about the research process rather than noise.

---

## 6. The five views — all generated, never hand-edited

| view | question it answers | form |
|---|---|---|
| `views/SPINE.md` | does the chain from the field to the conjecture hold, and where is it weakest? | mermaid DAG, nodes coloured by status, dashed = conditional |
| `views/ATLAS.md` | what *is* this object, in all its formulations, and which links are real? | one table per object, typed links |
| `views/CLUSTERS.md` | where does a given theme live, with its notes and code? | mermaid mindmap |
| `views/NEGATIVE.md` | has this technique already been tried, and why did it stop? | table keyed by **technique name**, so a literature search hits it |
| `views/FRONTIER.md` | what is actually open right now? | the `OPEN` claims and nothing else |

The negative ledger is keyed by technique rather than by date or by note, because its job is to
be hit by the *next* person's search. "Littlewood–Offord", "Amoroso–Dvornicich", "SOS/SDP",
"gcd/BCZ", "Mahler/Lehmer depletion" are the lookup keys that matter.

---

## 7. Six fields that are not obvious but earn their place

These came out of looking at *how this corpus actually fails*, rather than from general
knowledge-management practice. Each one makes a specific recurring failure mode visible.

### 7.1 `form_kind` — because "another formulation" means two different things

The atlas as described in §3 quietly conflates two relations, and the corpus has been bitten by
the conflation:

| `form_kind` | meaning | example |
|---|---|---|
| `LENS` | the *same* theorem in another vocabulary — no new content | `v₂` as `𝔽₂` root multiplicity / Newton polygon / Lucas submask / bit-automaton / Reed–Müller downset: **five lenses, one theorem** |
| `COMPONENT` | a *piece* of the object, related by an identity | `R_3 = D_3 + Exc` — a decomposition, not a rephrasing |
| `SPECIALISATION` | the object under an extra hypothesis | `h_max = n/3` exactly when `3 ∣ n` |
| `DUAL` | Fourier/adjoint face of the same object | the gas and the sheaf as Fourier duals |

Five lenses on one theorem is one result. Five components is five results. Counting lenses as
independent support is double-counting, and it is how "eight independent routes" can all stop at
the same bound without that being a coincidence — they are not eight routes.

### 7.2 `volatility` — how many times this claim's value has moved

Not decoration. `h_max`'s target moved four times (`2` → `n/3` when `3∣n` → `2` → probably `3`);
the `T` obligation moved twice (`O(1)` → `O(n)`). A claim that has reversed three times is
different evidence from one that has never moved, even at identical status. Sort the frontier by
volatility descending and you get the list of things not to build on yet.

### 7.3 `null` — the model a measurement is being compared against

Nearly every measurement failure in this corpus traces to the *null*, not the data: the
"lower half of window" signal was an artifact of the wrong null; the `k=3` on/off threshold was
clean at 30 primes per cell and dissolved at 400; the "Fermat maximiser" pattern was a `1/p²`
bias; the raw-`Exc` maximiser and the clustering maximiser disagree at half the sizes. So a
`MEASURED` claim carries:

```yaml
null: "Poisson baseline C(M,2)/p², M = C(n+2,3)"
sample: "400 primes/cell, n = 32,64,128"
```

and a measurement with no declared null is a lint error. This single field would have caught
three of the last month's retractions before they were written down.

### 7.4 `scale` — the evidential weight, in uniform units

`6162 cases`, `0/800`, `494 primes / five octaves`, `2 seeds at n=64`, `30/30 hot primes at
n=128`. Uniform recording makes thin evidence visible at a glance; right now "verified" reads
the same whether it rests on 6162 cases or on two seeds.

### 7.5 `BYPASS` as a claim type — the route-around, priced

The corpus keeps asking "can we avoid this?" and the answers are decision-relevant in a way
proof steps are not. They deserve their own node type and their own view, each with its price:

| bypass | price | status |
|---|---|---|
| scope the paper to the unconditional sector | surrenders the headline number — the fold line *is* the payoff | available, not free |
| take Jo's general past-Johnson boundary | gives up the arithmetic surplus, i.e. the contribution | available, not free |
| certify per prime instead of proving | not available — `Exc` is `Θ(n³)` *output size*, so certification is the same mathematics | closed |
| change the code/domain | untested | open |

A "how do we get out of this" view is the one a reader with a deadline actually wants.

### 7.6 `payoff` — the engineering consequence, attached to the mathematics

Some claims carry a concrete deployment number (`104 → 74` queries at 100 bits; `15–27%`
recovery of the factor 2; empty-vs-nonempty strip per host). Nothing currently indexes
mathematics *by what it buys*, which means a correction to a number (the `~25–30%` → `15–27%`
recovery fix) has no mechanical way to propagate to every note quoting it. With `payoff:` on the
claim and prose citing the id, it propagates by construction.

### 7.7 `LIT` nodes — and `[NOT FOUND]` as a positive result

Thirty-three literature sweeps is a major asset that no current view exposes. The `[NOT FOUND]`
verdicts are the valuable half: each is evidence that a tool does not exist, which is exactly
what a referee will ask and exactly what the next person will re-search. A `LIT` node stores the
query, the verdict, and the date, and joins to the claim it was searching on behalf of.

---

## 8. Invariants a linter can check

1. No `~` edge inside a proof tree (fence violation).
2. No claim cites a `REFUTED` id as support.
3. Every `MEASURED` claim used as a premise by a `THM` claim is flagged `EMP` — the corpus's
   single most common failure mode, and the one that produced the T4 and orbit-package problems.
4. Every claim has a `home` that exists, and every `code` path resolves.
5. Supersession chains are acyclic and every non-head has a successor.
6. Terminology collisions are not silently reused.
7. No **live** claim leans on a `SUPERSEDED` one. `add_link` refuses to create such an edge, but
   `supersede` can strand edges that already exist — so `supersede` retargets them automatically
   and reports what it moved, and the linter catches any that predate that behaviour. This is the
   single invariant that most directly attacks the corpus's observed failure mode: a correction
   recorded in one place that never reaches what depended on it. When it was first switched on it
   found **eight** stranded edges immediately.
8. A claim's `home` must **contain** it, not merely exist. `home_anchor` stores a verbatim
   substring checked against the file. Path-existence alone is too weak — a row can point at a
   real note that says nothing about the claim, and this check caught exactly that on its first
   use.

Invariant 3 is the important one. It is exactly the check that catches "measured on 30 hot
primes at one `n`" being carried downstream as though it were proved.
