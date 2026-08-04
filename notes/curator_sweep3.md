# Curator sweep 3 — R171–R184.1 window

*2026-08-04. Bounded sweep: edge-linking for the R171–R184.1 claims, scope-stamp
propagation check, full view rebuild, hygiene report. Ledger edits made through the
corpus MCP tools only; no statement was edited, no ROUTES/DEEP file touched.*

---

## 1. Window, established from the round commits

The `home_anchor` fields in this window are content phrases, not round labels, so
grepping anchors for `R1nn` mis-assigns rows (it matches *cited* rounds inside the
anchor text). The window was instead derived by diffing `ledger.json` at each round
commit against its parent:

| round | commit | claims added |
|---|---|---|
| R171 | `208ef19` | 2 |
| R172 | `7429464` | 2 |
| R173 | `9f72dc7` | 1 |
| R174 | `175fcd7` | 2 |
| R175 | `15d94f3` | 2 |
| R176 | `ee2cb57` | 2 |
| R177 | `d03087c` | 2 |
| R178 | `71b3e0b` | 2 |
| R184 | `5db71c6` | 2 |
| R184.1 | `a2c6c1b` | 0 added, **4 changed** (the scope stamps) |

**17 claims added, 4 stamped.** Note the brief's estimate of "~40 claims" for the
window is high; the R171–R184.1 rounds are 17. The ledger did grow by ~169 claims
since the last curator sweep, but the bulk is outside this window (see §4E).

---

## 2. Edges added — 11 net

Every edge is grounded in a round the *source statement actually cites*; cited rounds
were extracted per claim rather than assumed.

| from | to | kind |
|---|---|---|
| R184a/b valuation identity | R159 marker-row | `measures` |
| R184c/d/e valuation gap | R159 marker-row | `needs` |
| R184c/d/e valuation gap | R177(c) sporadics-vanish | `needs` |
| R178a/b/c genus-one | R155 layer decomposition | `bounds` |
| R178a/b/c genus-one | R175 dissipation-without-cascade | `needs` |
| R178e/f/g volcano priced | R173 numerator/Galois-even | `needs` |
| R176 capstone audit | R159 marker-row | `bounds` |
| R176 capstone audit | R173 numerator/Galois-even | `bounds` |
| R176 capstone audit | R172 angular momentum | `bounds` |
| R176e error taxonomy | R175 interaction-layer debts | `bounds` |
| R173 numerator | R134 why-408 | `identity` |

### Three edges were retyped, not flagged

My first pass typed three of these `needs`, which took lint from 0 to 3 — rule (3),
a `THM` resting on a `MEASURED` premise without `emp_flag`. **Setting the flag would
have been the wrong repair in all three cases**, because each source *re-derives or
corrects* its target rather than leaning on it:

- **R173 → R134**: R173 opens by *re-deriving* `(1+√2)^8 = 577 + 408√2` ("R134's banked
  identity, re-derived here"), then splits it by the Galois involution. Retyped `identity`.
- **R178a → R155**: R178b3 names R155's layer-label recurrence "the one thing that looks
  periodic and is not" — the kill rests on R178's *own* cardinality check (`n/2^k` strictly
  decreasing at v = 4, 6, 10, 20) and its own nilpotency measurement. Retyped `bounds`.
- **R184a → R159**: R184a states it verifies by exact integer arithmetic on `Z[x]/(x^{n/2}+1)`,
  "CONFIRMING R159 **INDEPENDENTLY OF ITS OWN PIPELINE**" (4520/4520 and 11504/11504 sporadic
  pairs at `v_p(N_0)=1`; block pairs at `N_0=0`, 168/168 and 423/423). An `emp_flag` here would
  have asserted the theorem leans on the measurement, inverting what the round did. Retyped `measures`.

Lint is 0 after retyping.

### One suggested link was NOT made

The brief proposed that **R178's periodization kill links R157/R139**. Neither round is
cited anywhere in R178a's statement — its antecedents are R43, R44, R46, R155, R174, R175.
No edge was invented; the two that the statement does support (R155, R175) were added instead.

---

## 3. Scope-stamp propagation — 7 flagged for the reasoner

R184.1 stamped four rows. What it changed, per row:

| stamped row | fields changed by `a2c6c1b` |
|---|---|
| R159 constancy | `note` |
| R177(c) zero | `note` |
| R184 first-orderness | `note`, `edges` |
| R184 valuation gap | `note`, `statement`, `edges` |

**Inbound *edges*: clean.** Every edge pointing at a stamped row is either one added in
this sweep (each carries an explicit stamp warning in its `under`) or the reasoner's own
R184a→R177(c) edge, whose `under` already explains the demotion. Zero pre-stamp-form edges.

**Inbound *prose*: 7 claims cite a stamped round in their statement with no edge to it.**
Edges are only half the propagation surface; these are the actual risk. **Listed, not
rewritten** — the reasoner should decide whether each citation survives its stamp:

| claim | cites | what it leans on |
|---|---|---|
| `SPACE.NEVER.WARPS…` | R159 | "R159 ALREADY MEASURED THE CONSEQUENCE OF THIS EXACT SHAPE, finding the valuation already concentrated in that one level" |
| `THE.EMERGENCE.STACK.HAS.FOUR.SHELVES…` | R159 | "the same object R160's corollary named and R159 measured as a null" |
| `THE.DARK.PHENOMENON.IS.HALF.DEFINED…` | R159 | "exactly as R159's vanishing-sums naming did" |
| `THE.ODD.SECTOR.CAPSTONE.SURVIVES…` | R177 | (already edged to R159; the R177 citation is unedged) |
| `THE.ODD.SECTOR.IS.A.UNIT.TORSOR…` | R159 | "the classifier is RE-IMPLEMENTED FROM R159's SPEC … returns R159's published counts exactly" |
| `THE.VOLCANO.RHYME.IS.PRICED.NEGATIVE…` | R177 | "R177's CORRECTION CONSTRAINS THIS VERBATIM" |
| `ADMISSIBILITY.IS.THE.PAIRINGS…` | R159 | "R159 banks that 'the sporadic sector IS the char-p-only weights'" |

The two worth looking at first are `THE.ODD.SECTOR.IS.A.UNIT.TORSOR` (re-implements R159's
spec and matches its counts — so an R159 scope change propagates directly into it) and
`SPACE.NEVER.WARPS` (leans on R159's constancy, which is precisely what R184.1 stamped).

---

## 4. Hygiene report — findings only, nothing fixed

**A. Registry drift: one off-registry object, 28 claims.** `syndrome` is used as an
`object` by 28 claims but is not in the 16-object registry, so those rows get no glossed
atlas page. This is the first drift since the registry was closed at 100% coverage; it
looks like a genuine new object (the `Exc`/moment/NSP/short-vector cluster) rather than a
typo, so the fix is probably to **register it**, not retarget the rows — but that is a
content call and the same Stage-1 discipline should apply (read the rows, write a gloss
and a LENS note).

**B. New-era isolation: 91 of 169 new claims are fully isolated** (no inbound, no
outbound) — THM 49, MEASURED 29, DERIV 11, REFUTED 2. The REFUTED two are isolated by
design. The rest is a real gap, but it is *outside* this sweep's window and mostly belongs
to the large non-R171–R184 block; linking it needs the same read-the-statement discipline
used here and should be scoped as its own pass.

**C. Status-shaped anomalies: none actionable.** OPEN 17, EMP-status-or-flag 34, REFUTED
35, tombstoned ids 8. Three live claims carry an edge into a tombstone and **all three are
legitimate**: `SA.TARGET.REDUCED → SA.TARGET` is the supersessor's own back-edge (lint-exempt
by design), and `CALIB.INTERVAL → SA.TARGET`, `V.K3.ARTIFACT → V.K3.DICHOTOMY` are both
`measures`, a non-support kind that rule (2b) correctly ignores. No stale status found.

**D. Duplicate-shaped claims: none detected in the new era.** Tested by id-token Jaccard
over all pairs of the 169 new claims at threshold 0.34 — **zero pairs**. R176's restatement
families are a *statement-level* phenomenon (the same content re-argued under a new
heading), which id tokens will not catch; detecting those needs statement-body similarity
and is a bigger job than this sweep's budget. Recorded as not-done rather than as clean.

**E. Object spread of the 169 new claims**: crystal 71, programme 29, `syndrome` 28,
Lambda_max 22, harith 9, fold 8, prize 2.

---

## 5. Views

All seven views regenerated (`SPINE`, `ATLAS`, `CLUSTERS`, `NEGATIVE`, `FRONTIER`,
`INVENTORY`, `TIMELINE`).

**Answer to the question asked: no view changed beyond the two syncs already committed.**
Verified by rebuilding from the HEAD ledger *before* applying this sweep's edits — the
working tree came back clean, so `29b4d96` (NEGATIVE) and `f3bc4a2` (FRONTIER) had already
closed the orphaning. After this sweep's 11 edges, the only view that changes is `ATLAS.md`.

Lint 0 at 604 claims before every commit.
