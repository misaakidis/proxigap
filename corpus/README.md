# corpus — the Proxigap knowledge base

A queryable synthesis of 3669 commits, built by walking the repository backwards
from HEAD to genesis so that **every correction was read before the thing it
corrects**.

| | |
|---|---|
| **claims** | 91 — one per *finding*, ≤3 sentences |
| **formulas** | 133 identities, equations and relations, fine-grained |
| **derivation steps** | 91, each with its own provenance and standing |
| **objects / concepts / domains / regimes** | 27 / 78 / 11 / 4 |
| **bridges** | 27 cross-domain links, 9 of them fenced |
| **literature** | 14 reviews, indexed by subject |
| **closed** | 20 refuted / superseded / terminal, each with its killing commit |

## Use it

```bash
python3 corpus/build.py                 # regenerate views (incl. DOSSIERS.md)
python3 corpus/build.py --lint          # every invariant; exit 1 on violation
python3 corpus/build.py --anchors       # also verify pinned anchors (slow)
python3 corpus/build.py --dossier O.crystal    # everything held about one subject
python3 corpus/batch.py where           # the cursor: mode, target, counts
python3 corpus/batch.py read <sha>      # THE SOURCE: the note this commit changed
python3 corpus/batch.py anchor <sha> <file> <text>    # pin it, verbatim
```

The MCP server (`.mcp.json` registers it) exposes 34 tools. Start with **`ask`** —
it returns a *position*, not a list of hits: what is known, its standing, what it
rests on, **what contradicts it, what is closed nearby, and whether the literature
was searched.** Those last three are what separate it from grep.

Before deriving anything about a subject, call **`dossier`**. It returns the whole
file on one object or mechanism — live, closed and why, the steps that touch it, its
bridges, whether the literature was searched — and ends with how much of the
repository still mentions it that the corpus has **never read**. Absence from a
dossier is UNSEARCHED, not absent, and the unread count is why the same mechanism
keeps getting re-derived under a second name.

For the mathematics: `derivation` walks the chain to a formula with every step's
concept, commit and standing; **`independence`** answers *"is this genuinely
confirmed several ways, or one argument in several costumes?"*; `downstream` says
what breaks if a node falls. For the unification: `concept` shows where one
mechanism appears **across domains**, and `bridges` says whether a cross-domain
link may carry a deduction or is decoration with a fence.

## The rules, in one paragraph

Provenance is a **commit and a file** — never a round number, never a working-tree
path. Claims are coarse (one per finding); the **mathematics ledger is
fine-grained** — the programme's own meta-law is *identities survive, mechanisms
die*. Objects carry type signatures with an explicit `NOT:`, because the earlier
corpus banked `δ*` in the wrong sense and lost a factor of 2^128.8. A derivation
**step** is refutable on its own, and refuting one propagates to its conclusion's
status. Nothing that is REFUTED, SUPERSEDED, TERMINAL or UNVERIFIED may be cited
as support. Evidence is **recorded, never re-run**. When in doubt, quarantine.

## Files

`PLAN.md` — the methodology, and the reasoning behind every rule. **Read it in
full before working on the corpus.**
`APPROACH.md` — what the first build produced when measured, the four changes that
follow, and the phase order. **Read it second.**
`SCHEMA.md` — generated from `corpuslib.py`, so it cannot drift from the linter.
`LOG.md` — what each batch decided, and why. The corrections are the interesting part.
`STATE.json` — the cursor. Backfill complete; mode is now `incremental`.
`graph/` — the store. `views/` — generated, never hand-edited.

## Adding new work

Backwards for anything large, forward only for a short increment. The 2026-07-19 →
2026-08-20 history is banked to genesis; the 714 commits from there to `c426586`
are a **second backfill**, walked newest-first for the same reason as the first:
every correction is read before the thing it corrects. Forward is safe only when
the increment is short enough that a retraction and its victim are read in the same
sitting — under about 50 commits. `STATE.json` carries the rule and the cursor.
