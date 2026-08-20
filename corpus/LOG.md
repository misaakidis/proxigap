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

---

## Batch 1 — `5940b46` (R429) → `e7b8671` (R420) — 2026-08-20

18 commits: 8 were this corpus's own work (skipped — no program content), 10
carried mathematics. All at `read_depth: COMMIT`, anchors unpinned.

**Banked:** +16 formulas, +16 claims, +11 steps, +4 objects, +6 concepts, +1
literature record. Totals 47 / 36 / 18.

### SPINE-REVISION 1 — `G.prize` was wrong

`G.prize` carried `n = 2^20, kappa = 524288`. **Both wrong.** I imported them
from the `mu_{2^20}` KKH coset family in an older synthesis note, not from this
program's prize instance, and `LANDING_DIGITAL` never states them.

Two independent sources settle it at **n = 256**: R429's pinned dictionary
(ambient ring `Z[zeta_256]`, `m = n - s = 126`, `v(2) = 128`, so `kappa = 128`,
`s = 130`, rung `a = 2`), and R424's octave theorem (the undecided band is one
octave wide and contains exactly one power of two, 256 — with 128 provably clean
and 512 provably unsafe).

Corrected, with the old values recorded in the regime's `note`. Nothing had yet
been adjudicated against the wrong values, so no downstream re-check was needed —
this is the cheapest a spine revision will ever be, and it is the argument for
finding them early.

*This is the wrong-object failure mode appearing in my own work within one batch,
and being caught by the traversal. Exactly what Gate 2 is for.*

### Decisions worth inheriting

**`M.crystal_count` gained a hypothesis it did not have in the spine.** R424-D:
*"X is the rung-2 census ONLY"* — at rung `a` there are `a-1` conditions, and
above the ceiling capacity moves to a larger rung whose census was never
computed. That is why Johnson, a rung-Θ(n) theorem, is untouched. Recorded as
`K.coding.rung2_census_only` and as the step's `introduces_hypothesis`.
`LANDING_DIGITAL` does not say this; the traversal supplied it.

**A pending supersession, deferred.** R425-D corrects the dirt demand from
`N_0 <= 2^26.5` to `N_0 <= 6` — a 24-bit tightening, because the old figure was
computed against the *ladder* census and the right one is the *crystal*. The
commit names three victims still carrying the old figure: **R386, R400, R412**.
None is banked yet (all older). `M.dirt_bound` records the supersession in its
`holds_when`; when the traversal reaches those rounds, close them against it. See
`STATE.json` → `deferred`.

**`M.ladder_exponent` and `M.log_D` are `canonical: false`** — they are the log
forms of `M.ladder_count` and `M.D_ratio` already in the spine. Same content, and
`independence()` must not read them as separate confirmation.

**First literature record.** `L.prime_power_tiling` — Newman 1977,
Coven–Meyerowitz T1/T2, Sands classify vanishing sums at `n = p^k` by a sequence
of digit choices, *the same ladder shape as the fold*. R426 flags it as a pointer
**the campaign has not connected**. Banked by subject, verdict FOUND.

**Two claims that are load-bearing and worth reading properly later:**
`K.coding.no_purely_digital_eps_bound` (the blindness lemma — digital supplies
the numerator of an error bound and never the denominator) and
`K.coding.eps_ca_is_the_pigeonhole` (which makes the whole census campaign forced
rather than chosen). Both at `COMMIT` depth.

**Nine orphans again**, fixed in the same batch. The pattern is now clear: claims
mined from a commit message arrive without their edges, and drawing them is where
the reasoning actually happens.
