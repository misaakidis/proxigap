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
python3 corpus/build.py            # regenerate views
python3 corpus/build.py --lint     # every invariant; exit 1 on violation
python3 corpus/build.py --anchors  # also verify pinned anchors (slow)
python3 corpus/batch.py where      # the cursor: mode, watermark, counts
```

The MCP server (`.mcp.json` registers it) exposes 32 tools. Start with **`ask`** —
it returns a *position*, not a list of hits: what is known, its standing, what it
rests on, **what contradicts it, what is closed nearby, and whether the literature
was searched.** Those last three are what separate it from grep.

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
`SCHEMA.md` — generated from `corpuslib.py`, so it cannot drift from the linter.
`LOG.md` — what each batch decided, and why. The corrections are the interesting part.
`STATE.json` — the cursor. Backfill complete; mode is now `incremental`.
`graph/` — the store. `views/` — generated, never hand-edited.

## Adding new work

The backfill is done, so new commits are processed **forward** from
`incremental.watermark` to the new HEAD — correct precisely *because* the history
is banked: a new retraction applies to a node that already exists.
