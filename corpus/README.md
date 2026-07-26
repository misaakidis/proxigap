# corpus/ — the claim graph

The corpus is 749 notes, 41 root documents, 552 experiment scripts and a Lean formalization.
Five hand-maintained index files already exist and all five drift, because each indexes *files*
while the thing that needs indexing is *claims*.

This directory holds the claim graph instead, plus the code that keeps it honest.

| file | role |
|---|---|
| `SCHEMA.md` | the design: what a claim is, the three buckets, typed links, the fields and why each exists |
| `ledger.json` | **the single source of truth.** One record per claim |
| `build.py` | regenerates the claim views; `--lint` runs the invariants |
| `inventory.py` | regenerates `views/INVENTORY.md` from `inventory.psv` — the exhaustive file layer |
| `timeline.py` | regenerates `views/TIMELINE.md` from git history — the process axis |
| `mcp_server.py` | MCP server exposing the graph as tools, with the invariants enforced at write time |
| `views/` | **generated — never edit.** `SPINE`, `ATLAS`, `CLUSTERS`, `NEGATIVE`, `FRONTIER`, `INVENTORY`, `TIMELINE` |

## Use

```bash
python3 corpus/build.py            # regenerate the claim views
python3 corpus/inventory.py        # regenerate the file inventory
python3 corpus/timeline.py         # regenerate the process timeline
python3 corpus/build.py --lint     # invariants only; exit 1 on violation
```

Register the MCP server in `.mcp.json`:

```json
{"mcpServers": {"proxigap-corpus": {"command": "python3", "args": ["corpus/mcp_server.py"]}}}
```

## Why the server rather than an agent maintaining markdown

An agent asked "what is the current status of `h_max`?" will re-read the notes and re-derive an
answer. That answer drifts between sessions, and in a corpus with a measured ~50% retraction
rate on confident claims and several corrections-of-corrections, it drifts *wrong* — the
`h_max` target has moved four times and the `T` obligation twice.

The server makes the graph the authority instead of the model's reading of it:

- `resolve_claim` — hand it any id, including a stale one, and it returns the id to cite today.
  This replaces re-reading notes to work out what is current.
- `add_link` — **refuses** an analogy edge without a fence, an edge onto a `REFUTED` claim, and
  an edge onto a superseded id. The corpus's recurring failure mode (a `[RHYME]` drifting into a
  proof tree, a corrected claim being re-cited as support) becomes a rejected write rather than
  something a reviewer has to notice.
- `refute` — marks a claim false *and reports every claim that was resting on it*, so a
  refutation propagates instead of stranding its dependents.
- `object_forms` — returns all formulations of an object and warns how many are mere `LENS`es on
  the same content. Counting five lenses as five results is how "eight independent routes" can
  all stop at the same bound without that being a coincidence.
- `negative_ledger` — "has this technique been tried?", keyed by technique name, separating
  `REFUTED` (false, never cite) from `TERMINAL` (true, verified, leads nowhere — cite freely,
  don't build on it).

The invariants live in `build.lint()` and both the server and the CLI run the same code, so
there is one definition of well-formed rather than a convention.

## Closed routes stay on the map

Refuted and superseded claims are **not** removed. A closed route is a result —
it is the record that stops the next person spending a week rediscovering it —
so it appears in `SPINE` as a dashed dead-end branch, in `ATLAS` marked
`✗ do not retry`, and in `INVENTORY` marked in place beside the live work it was
an attempt at.

The rule is **visible everywhere, citable nowhere**: the linter refuses any
support edge onto a refuted claim, and `add_link` rejects the write. Deleting a
dead formulation is how it gets rediscovered; marking it is how it stays dead.

## Why the timeline is a view and not a footnote

`timeline.py` measures the working rhythm from git: a correction lands every
**2 commits**, and the rate roughly doubles in the second half of the run. That
is not trivia — it is the empirical case for everything above. At any moment a
large fraction of the newest claims are about to be revised, so a hand-written
"current state" note is stale on arrival, and the newest results are the *least*
settled rather than the most.

## Scope

Sections `00`–`13` of `tex/main.tex` — the part through `13-self-averaging-conjecture`. Post-SA
material (sections `20`+, `32-crystalware`) is recorded when encountered but not swept.

## Relationship to the existing indexes

Not a replacement — a different unit. `objects.md` stays canonical for object *identity*,
`notes/CORPUS.md` for reading order, `notes/RESULTS.md` for the track-by-track history,
`notes/FLAGSHIP_PROOF_LEDGER.md` for the curated load-bearing set. Those are all frozen between
2026-07-18 and 2026-07-20 and none of them mentions `Conj:SA`; the ledger is what tracks the
live frontier and, more importantly, what tracks *supersession*.
