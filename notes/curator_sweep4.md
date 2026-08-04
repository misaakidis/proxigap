# Curator sweep 4 — the R184.1→R225 era

*2026-08-04. Bounded sweep: edge-linking for the new era, scope-stamp propagation,
full view rebuild, hygiene report. Ledger edits through the corpus MCP tools only; no
statement edited, no ROUTES/DEEP file touched. Lint gated on the printed **count**
before every commit.*

---

## 1. Era, measured

| | sweep 3 | now |
|---|---|---|
| claims | 604 | **659** |
| edges | 369 | **479** |
| registry objects | 16 | 16 |
| off-registry objects | 1 (`syndrome`) | **4** |
| new-era claims fully isolated | — | **3 → 0** |

54 new claims and 1 changed row. **The reasoner has been linking its own work well** —
only 3 of 54 arrived isolated, against 91 of 169 in the previous era. That is a real
improvement in banking discipline and it is worth saying so.

---

## 2. Edges added — 10 net

Every edge grounded in text the *source statement* actually cites, verified by reading the
citing passage rather than matching a round number.

| from | to | kind |
|---|---|---|
| R205 depth-reader | R157 accessible+ledger | `needs` |
| R206 one-ledger | R157 accessible+ledger | `needs` |
| R214 equipartition | R157 accessible+ledger | `needs` |
| R215 recurrence-splits | R157 accessible+ledger | `needs` |
| R219 combs-saturate | R125 crystal-xi | `needs` |
| R199 falling-is-infall † | R157 accessible+ledger | `needs` |
| R193+R194 precondition-test † | R125 crystal-xi | `bounds` |
| R193+R194 precondition-test † | R176e error-taxonomy | `needs` |
| R210 forced-zero-probes † | R220 H-is-not-kinetic | `bounds` |

† = one of the three previously-isolated rows. **All three now sit in the graph.**

### One edge was re-typed *and re-directed*

I first added `R220 --needs--> R210`, which took the lint count 0 → 1 (rule 3: THM resting
on MEASURED without `emp_flag`). Setting the flag would have been wrong twice over:

- R220 does not *rest* on the measurement — it uses R210 as an **exhibit**, and says so:
  *"R210's MEASURED CONTRAST IS THE EXHIBIT WITH ITS FENCES INTACT"*, while recording that
  *"the joint-power reading is REGISTERED AND NOT BANKED"*.
- The dependency runs the **other way**: R210's fences (a zero-cost localising filter,
  explicitly *not* a soundness improvement, defeated by an adaptive adversary at 8 linear
  conditions per layer) **bound what R220 may read off the exhibit**.

Re-typed as `R210 --bounds--> R220`. Lint back to 0, the isolated row gains an outbound
edge, and the recorded relation is the true one. This is the third sweep running in which a
`needs` edge from a THM onto a MEASURED row turned out to be the wrong *kind* rather than a
missing flag.

### R43 is cited but has no banked claim

R211 and R219 both cite R43 substantively — R211 quotes it at length (*"THE SOLENOID IS THE
WRONG COMPLETION … the inverse limit of OUR tower is Z_2"*), which is exactly the
provenance the R178b4 fix turns on. **There is no R43 claim in the ledger to link to.**
Reported, not invented; if R43's solenoid result is load-bearing it should be banked.

---

## 3. Scope-stamp propagation — 24 flagged, all in prose

Six stamped/corrected rows tracked: R159 constancy, R177(c) zero/n=16 scope, R184
first-orderness, R184 valuation gap, the R178b4 solenoid provenance fix, and R212's
sign-subtlety scope correction.

**Inbound edges: clean, 8 of 8.** Every edge pointing at a stamped row carries the stamp,
scope or correction in its `under` text.

**Inbound prose: 24 claims cite a stamped round with no edge to the stamped row.** This is
the same surface that hid P-ODD, and it is the whole finding of this section. Report-only:

| cites | claims |
|---|---|
| **R159** (12) | `SPACE.NEVER.WARPS`, `THE.EMERGENCE.STACK.HAS.FOUR.SHELVES`, `THE.DARK.PHENOMENON.IS.HALF.DEFINED`, `THE.ODD.SECTOR.IS.A.UNIT.TORSOR`, `ADMISSIBILITY.IS.THE.PAIRINGS`, `SPINORIAL.IS.A.CORPUS.COINAGE`, `TERNARY.SPANNING.IS.FALSE`, `THE.SPORADIC.IWASAWA.CLUSTER`, `THE.WALLS.ARE.THE.SPEC`, `THE.FOLD.IS.EXACTLY.THE.MYHILL.NERODE`, `PREDICTION.P.ODD.HAS.FIRED`, `THE.WRAPPING.IS.AN.INTEGER.1408` |
| **R177** (6) | `THE.ODD.SECTOR.CAPSTONE.SURVIVES`, `THE.VOLCANO.RHYME.IS.PRICED.NEGATIVE`, `THE.FOLD.IS.THE.UNIQUE.EQUIVARIANT.BLOCKING`, `THE.TWIST.IS.A.UNIT`, `THE.FOLD.IS.EXACTLY.THE.MYHILL.NERODE`, `PREDICTION.P.ODD.HAS.FIRED` |
| **R178** (5) | `ORNSTEIN.IS.REDUNDANT`, `RECURRENCE.SPLITS.MAXIMALLY`, `THE.RAY.AND.THE.TREE`, `THE.TWO.INFINITIES.DISAGREE`, `ADMISSIBILITY.IS.THE.PAIRINGS` |
| **R184** (5) | `THE.E2.DISPLACEMENT.HALF.DISSOLVES`, `THE.EPS.RESPONSE.IS.THE.SUPPORT.SPECTRUM.LAW`, `THE.THABIT.AND.PIERPONT.MEMBERSHIPS`, `THE.WRAPPING.IS.AN.INTEGER.1408`, `PREDICTION.P.ODD.HAS.FIRED` |
| **R212** (1) | `EQUIPARTITION.WITHOUT.ERGODICITY` |

Worth the reasoner's attention first: `THE.ODD.SECTOR.IS.A.UNIT.TORSOR` (re-implements
R159's spec and reproduces its published counts) and `ADMISSIBILITY.IS.THE.PAIRINGS`
(cites both R159 and the R178b4-corrected row). Both were flagged in sweep 3 and are still
unedged.

---

## 4. Views — rebuilt, and one finding about why they look clean

All seven regenerated: `SPINE`, `ATLAS`, `CLUSTERS`, `NEGATIVE`, `FRONTIER` (`build.py`),
`INVENTORY` (`inventory.py`), `TIMELINE` (`timeline.py` — 955 commits, 57 corrections, 5%).

**No view was orphaned at HEAD.** Verified by rebuilding from the HEAD ledger *before*
applying this sweep's edits: the tree came back clean.

**And this sweep's 10 edges changed no view either — which is a finding, not a null result.**
`build.py`'s ATLAS link column renders only four of the eight edge kinds:

```python
if e["kind"] in ("identity", "definition", "equivalence", "analogy")
```

`needs`, `bounds`, `implies` and `measures` are **invisible in every generated view**. So
the corpus's dependency backbone — `needs` is the most common kind — has no rendered
surface anywhere. Two consequences worth routing:

1. A reader working from the views cannot see what any claim rests on.
2. "Views look in sync" is weak evidence that linking work landed; only the ledger shows it.

This plausibly contributes to the propagation failures this role keeps finding (P-ODD, and
§3's 24 rows): the information exists in `ledger.json` and is rendered nowhere.

`TIMELINE.md` is the only file with a diff this sweep, and it moves because git history moved.

---

## 5. Hygiene — report only

**A. Registry drift is growing: 1 → 4 off-registry objects.**

| object | claims | note |
|---|---|---|
| `syndrome` | **31** | flagged in sweep 3 at 28; still unregistered, still growing |
| `band` | 5 | new this era |
| `corpus` | 1 | new |
| `protocol` | 1 | new |

38 claims now sit outside the 16-object registry and get no glossed atlas page. `syndrome`
and `band` both look like genuine objects rather than typos; the Stage-1 discipline
(read the rows, write a gloss and a LENS note) applies.

**B. Isolation: 275 of 659 claims fully isolated**, 24 of them REFUTED (isolated by
design). **New-era isolated is now 0.** The backlog is historical, not incoming.

**C. Restatement families: 32 candidates**, found by flagging claims whose opening 1400
characters contain restatement/consolidation language (`is a lens`, `already banked`,
`restatement`, `consolidat…`). This is a *keyword* proxy, not similarity detection — the
real test is statement-body similarity, which remains not-done (same caveat as sweep 3).
Listed in the raw scan; the five consolidation-failure rows the brief mentions are inside
this set but I could not isolate them without an adjudication I am not authorised to make.

**D. Statuses: no anomalies.** THM 319, DERIV 148, MEASURED 136, REFUTED 35, OPEN 17,
EMP 2, PROVED 2. 8 tombstoned ids; **zero** live support-edges into tombstones.

---

## 6. Recurring procedure

Same shape as the prediction registry's, three commands:

```bash
python3 corpus/build.py --lint | tail -1      # GATE ON THE COUNT, not the exit code
python3 -c "import json;d=json.load(open('corpus/ledger.json'));
print(len(d['claims']), sum(len(v.get('edges',[])) for v in d['claims'].values()))"
git diff --stat corpus/views/                 # after build.py + inventory.py + timeline.py
```

Then the two audits that actually find things:

- **Citation-vs-edge gap**: for each new claim, extract `R\d+` from its statement, map each
  to its banked claim by statement prefix (`^R(\d+)`), and list cited rounds with no edge.
- **Stamp propagation**: for each stamped row, search *statements* for its round number and
  subtract the set that already has an edge. Edges are the easy half; prose is where the
  failures live.

---

## 7. What this sweep did not do

- **No statement-body similarity detection** — §5C is a keyword proxy.
- **No registry additions** — `syndrome`, `band`, `corpus`, `protocol` are content calls.
- **No adjudication** of the 24 flagged prose citations, and no R43 claim minted.
