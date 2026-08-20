# Decision log

*One entry per batch. Counters live in `STATE.json`; this file records what was
**decided** and why, so a resuming context inherits the reasoning and not just
the totals.*

---

## Phase 0 — scaffold — 2026-08-20

Built `corpuslib.py` (schema + store + invariants), `build.py` (views, `--lint`,
`--anchors`, `--schema`), `mcp_server.py` (29 tools, invariants enforced at write
time by apply → lint → revert).

**The schema is defined in code, and `SCHEMA.md` is generated from it**
(`build.py --schema`), so the document cannot drift from the rules the linter
actually runs. v1 had a hand-written schema and a separate linter.

Store sharded: `graph/claims/<domain>.json`, `graph/formulas/<area>.json`,
registries as single small files. v1's 5 MB single `ledger.json` meant every
write rewrote everything.

## Phase 1 — the spine, from the HEAD tree — 2026-08-20

Seeded from `LANDING_DIGITAL.md` at `bfc20210`, read in full at
`read_depth: NOTE` with every anchor pinned and verified — justified here and
nowhere else, because this is the reference frame every later commit is judged
against (Gate 2).

**Banked:** 6 domains, 4 regimes, 15 objects, 14 concepts, 27 formulas, 7
derivation steps, 20 claims, 3 questions, 4 bridges. Lints clean with
`--anchors`.

### Decisions worth inheriting

**The linter caught 17 orphan claims in my own seeding.** That is v1's exact
failure mode — 304 of 938 isolated — caught at write time rather than a year
later. Fixing it was the real work of the phase, and it is the reason Gate 4
merges confrontation with edge-drawing: the edges do not get drawn as an
afterthought because the lint will not pass without them.

**`M.answer_point_rung` is deliberately `canonical: false`.** `δ* = (n−κ−2)/n`,
`s = κ+2` and `a = 2` are one statement in three costumes. `independence()`
returns *"single path"* for the restatement, which is the correct answer and the
thing v1 could not represent. The three genuine derivations (linear geometry,
tree, spectrum) are not yet entered as steps — they are described but not
written out in the source, so entering them would be inventing structure. That
is the honest gap; see deferred.

**`O.delta_star` carries a `NOT:` line** naming the confusion that cost v1 a
factor of 2^128.8. There is currently only one `δ*` object because
`LANDING_DIGITAL` uses only the capacity sense; the list-side/MCA split will be
registered as `kin` when the traversal reaches the material that distinguishes
them.

**`B.coding_lattice.ntru` is a fenced ANALOGY, banked precisely because it is
wrong.** `LANDING_DIGITAL` explicitly kills the NTRU reading (rank-1 ideal vs
rank-2 module, so overstretched-NTRU and CDPR do not transfer). A wrong bridge
that is deleted gets re-invented; one that is recorded and fenced stays dead.

**`O.programme` is registered `WORKING`**, not `FORMAL` — it carries the method
rules (R1–R3) and the state claim. Honest label for a node that is a container
rather than a mathematical object.

### Deferred

- The three derivations of the answer point are stated but not written out at
  the source; entering them as steps needs the notes behind §2.
- `M.pinned_count` is `MEASURED` with the converse open (R418-F) — already a
  `QUESTION`, `Q.pinned_converse`.
- Objects for the post-§10 material (`TIV` is in; the Keystone's `rho(C)`,
  `A(C)`, the horizon cell-set are referenced but not yet registered).
- `STATE.md`, `THE_REDUCTION.md`, `INSIGHTS.md`, `INTUITIONS.md` not yet mined;
  `LANDING_DIGITAL` alone was enough to fix the frame.

### Open question for the user

The spine is the reference frame for all ~146 later batches. **If it is wrong,
everything downstream inherits the error** — so it is worth your review before
the traversal starts. `corpus/views/MATH.md` and `ATLAS.md` are the readable
forms.
