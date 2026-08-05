# Curator sweep 7 — the R269→R281 era

*2026-08-05. Bounded sweep: edge-linking for the thirteen rounds landed since sweep 6,
isolation check, lint gate, view rebuild, hygiene report. Ledger edits through the corpus MCP
tools only; no statement edited, no claim added, no other notes file touched. Lint gated on
the printed **count** before the commit.*

Window: R269 (`aaf90fe`) through R281 (`87a734d`); instruments d6c89b9, c7aa184, 29dd29e,
3708b2f, 26bd453, c694ccb, de2f058, 2dbe28d; notes bee37c2, 87379aa, 3edf8b8, 6d29b59,
aeb12f3.

---

## 1. Era, measured

| | end of sweep 6 | after this sweep |
|---|---|---|
| claims | 735 | **762** |
| edges | 681 (717 on arrival) | **769** |
| fully isolated claims | 262 | **259** |
| new-era (R269+) rows isolated | — (3 on arrival) | **0** |

27 new claims: 26 round-tagged rows plus **`SVN.FINITE.THM`** (the machine-checked finite
Stone-von Neumann theorem, banked without a round prefix — the same id-shape that produced
sweep 6's scanner-artifact finding; it now carries two inbound edges). The reasoner's own
linking is now *typed* as well as present: this era's rows arrived already using the
`definition`-for-standards rule (R274, R275, R276, R277, R278, R279, R280, R281 all carry
reasoner-added `definition` edges). What the sweep supplied was again depth — the decisive
quoted antecedent without an edge — plus the three isolated rows.

---

## 2. Edges added — 52 (42 `needs`, 6 `definition`, 3 `bounds`, 1 `implies`)

Every edge grounded in text the **source statement actually cites**, verified in both rows
before typing. The two banked edge-typing rules were applied throughout and are called out
where they bit.

### R269 — witness density / the grading rule / the decision fact (7)

| from | to | kind |
|---|---|---|
| R269a-c witness-density | R252 death-transfer | `needs` |
| R269a-c witness-density | R251 ideal-ledger-dies | `needs` |
| R269a-c witness-density | R249 q>1-ledger | `needs` |
| R269d/f grading-rule | R252 death-transfer | `needs` |
| R269d/f grading-rule | R269a-c witness-density | `needs` |
| R269e/g decision-fact | R251 ideal-ledger-dies | `needs` |
| R269e/g decision-fact | R252 death-transfer | `needs` |

The gate's owning rows (R252's densities and sampled figures are *consumed*, not just
reproduced; R251's D-frozen control; R249's mission-1 anchors). The grading rule's authority
IS its untuned reproduction of R252's two verdicts; its Table-A bracket caveat imports R269c.
The decision fact computes 2.89x against R252's banked population and cites R251's deaths
as theorem-deaths its own X values may not weaken. R246's census reproduction was left as a
gate-only re-cite (no further use in any leg) — recorded here, not edged.

### R270 — second quantization / the exchange sign / the two expulsions (5)

| from | to | kind |
|---|---|---|
| R270a/f second-quantization † | R198 hard-core-not-Pauli | `needs` |
| R270a/f second-quantization † | R243 brightness-expires | `needs` |
| R270a/f second-quantization † | R241 invariance-matrix | `needs` |
| R270b exchange-sign | R145 states-are-UConf | `needs` |
| R270c/d/e suppression/characteristic | R266 pencil-theorem | `implies` |

† = isolated on arrival. R198's fence travels whole (the naming is not new vocabulary);
the organize test's content is the identity with R243's banked bright counts; the
conservation law is R241's banked line re-verified. R145's topological cause "stands alone".
The one `implies`: R270(4)'s sharpening — char(F_p) ≥ n+1 means admissibility implies
R266's hypotheses, so the pencil theorem is unconditional at every admissible instance;
no content of R266 changes, so neither `bounds` nor `supersede` would have been honest.
**No edge for the suppression-law resemblance** — R270 itself types it an EXPULSION under
R261a, and the registry rule applies to edges.

### R271 — the Slater unit / NCG / odd-d (7)

| from | to | kind |
|---|---|---|
| R271a-c slater (THM) | R270 suppression/characteristic (MEASURED) | `definition` |
| R271a-c slater (THM) | R198 hard-core-not-Pauli | `needs` |
| R271d/e ncg | R44 axiom-set-under-axiomatised | `needs` |
| R271d/e ncg | R270 second-quantization | `needs` |
| R271d/e ncg | SVN.FINITE.THM | `definition` |
| R271d/e ncg | A3-is-a-ceiling (Maslov kill) | `needs` |
| R271f/g odd-d | R60.5 symplectic-frame | `needs` |
| R271f/g odd-d | R270 second-quantization | `needs` |

**The typing rule fired exactly where R266/R271's twice-burned pattern predicts:** the
Slater row is a THM and its contrast/emptiness legs cite R270's MEASURED row — typed
`definition`, never `needs`; lint stayed 0. NCG's relocation is R44's sentence applied
("pays R44's price in R44's own words") — the archimedean rows sweep 6 first connected now
carry this era's strongest test of R267's closure. The Maslov clause lands on the
`A3.IS.A.CEILING` row (the killed identification's banked home — another non-prefixed id;
R271 cites it as "R100"). The Weil naming sits on SVN.FINITE.THM as vocabulary
(`definition`).

### R272 — Connes distance / Wick (2)

| from | to | kind |
|---|---|---|
| R272a connes-distance | R116 phenomena row | `definition` |
| R272b wick-fails | SVN.FINITE.THM | `needs` |

The R116 adjacency is scoped to Phenomenon 2 ONLY and may not revive the killed import —
`definition` (grade anchor), with the fence in the under. The m-point law's composition
input (i) is SVN.FINITE.THM's `pow_mul_pow`, cited not minted.

### R273 — the third book / the sorting / the dark phenomena (9)

| from | to | kind |
|---|---|---|
| R273a third-pacing-book | R267 3D-closes | `needs` |
| R273a third-pacing-book | R167c Coulomb-is-rendering | `needs` |
| R273b/c phenomena-sorting † | R260 acoustic-no-referent | `needs` |
| R273b/c phenomena-sorting † | R263 small-universe | `needs` |
| R273b/c phenomena-sorting † | R261d continuity-is-the-band | `needs` |
| R273b/c phenomena-sorting † | R214 restatement/scope tests | `needs` |
| R273d-f dark-ratio | R162 dark-phenomenon-half-defined | `needs` |
| R273d-f dark-ratio | R167c Coulomb (statics fence) | `needs` |
| R273d-f dark-ratio | R165 awaiting-rendering-maps class | `needs` |

The refused Class H's two halves each get their grounding edge (a debt and a no-referent may
not be merged — the edge pair *records the distinction*); Class C and Class D root on their
pricing rows; the dark rows land on the verbatim-quoted refusals and the class they join.

### R274–R275 — the joint-d constraint / the (32,4) q=4 close (4)

| from | to | kind |
|---|---|---|
| R274 d-overdetermined | R267 3D-closes | `needs` |
| R275a-e dead-exhausted | R269e/g decision-fact | `bounds` |
| R275a-e dead-exhausted | R251 ideal-ledger-dies | `needs` |
| R275f q-death-pattern | R252 death-transfer | `bounds` |

The two `bounds` are corrections that leave the target's verdict standing: R275's
direction-word fix (Burnside gives a LOWER bound; exact 11,505,022) and exact-rational
threshold onto R269e/g, and the {t-1,t} pattern refutation onto R252's headline — R252's
witness proofs stand, "superseding it would discard a proof to record a number".

### R276–R277 — no entanglement holography / the gamma sweep (7)

| from | to | kind |
|---|---|---|
| R276 no-entanglement-holography | R116 propagator kill | `needs` |
| R276 no-entanglement-holography | R211 Ornstein (naming fence) | `needs` |
| R277a/b/d/e/g gamma-gauge-dial | R253 no-Garden-of-Eden | `definition` |
| R277a/b/d/e/g gamma-gauge-dial | R265b two-stage | `needs` |
| R277a/b/d/e/g gamma-gauge-dial | R170a values-refusal row | `bounds` |
| R277c ker-form-line | R253 no-Garden-of-Eden | `definition` |
| R277f gauge-trap † | R277 gamma-gauge-dial | `needs` |

Both R277→R253 edges are `definition` by the banked rule: the gate *reproduces* R253's
measured form line, and the ker-form row *proves* it — a derivation citing a MEASURED
statement takes `definition`, never `needs`. The third `bounds` is the reasoner's own
public correction ("R170's values refusal is NOT standing in front of anything" — derived,
not assumed). The gauge-trap method row (isolated on arrival) is placed on the sweep whose
(16,4)/p=17 cell instantiates it.

### R278–R281 — degeneracy frame / unit part / zeta+Ramanujan / cliff-gap (11)

| from | to | kind |
|---|---|---|
| R278 degeneracy-frame | R214 restatement test | `needs` |
| R278 degeneracy-frame | #163/R112 eps-crash row | `needs` |
| R279 unit-part | R191 Thabit/Pierpont (commissioning) | `needs` |
| R279 unit-part | R271 slater (H1's theorem) | `needs` |
| R280 shell-basis | R70 hierarchical-eigenspaces | `needs` |
| R280 shell-basis | R89 half-is-a-prime-count | `needs` |
| R280 shell-basis | R137 tree-has-no-Ihara-zeta | `needs` |
| R280d two-zetas | R97 discriminant/residue package | `needs` |
| R280d two-zetas | R130 finite-Basel | `needs` |
| R281 cliff-gap-atlas | R279 unit-part (null rule) | `definition` |

R278's eps-fragility composition rests on the measured crash-to-zero (the
`CONDENSATION.CONFIRMED.COUNT.CRASHES` row — #163/R112's banked home, another non-prefixed
id). **R279's own text draws no edge to R173 ("a RESEMBLANCE CITE and no edge is drawn") and
this sweep honours it** — recorded in the R191 edge's under. The R280 R-P edges ground the
**refusal**, not the refused bridge: R89 and R137 are the rows whose banked text the refusal
quotes; no edge names or represents the Ramanujan-Petersson parent. R281→R279 is the null
rule's first scope determination (`definition`).

---

## 3. Isolation — new-era zero; five rows placed

**New-era (R269+) isolation is 0.** The three rows that arrived isolated — R270's
second-quantization row, R273's phenomena-sorting row, R277's gauge-trap method row — all
now carry edges in both directions or outbound. Corpus-wide fully-isolated fell 262 → 259
(at 27 more claims): placed were the three above plus two historical rows pulled in as
targets, `HIERARCHICAL.EIGENSPACES` (R70) and `FINITE.BASEL.VANISHES` (R130). No row became
newly isolated.

---

## 4. Lint

`lint_ledger` → **0 problems at 762 claims**, gated on the printed count, run before the
first edge and after the last; `python3 corpus/build.py --lint` agrees. The THM-source edges
(R271 slater) and the `implies`/`bounds` typings raised nothing at any point.

## 5. Views — the pycache fix does NOT hold in this container

The coordinator's brief states the stale-`build.pyc` issue was fixed at the root this window.
**Verified against the committed views: in this session's container it is not fixed.** Every
MCP ledger write during this sweep again regenerated `ATLAS.md` with the pre-fix four-kind
filter — the typed-link column went from 291 entries at HEAD to 0 in the working tree — and
`corpus/__pycache__/build.cpython-311.pyc` is still dated **Jul 28**, with the MCP server
process holding the stale module from start-up. Either the fix landed in a different
environment or this server predates it; the on-disk `build.py` source is correct (the
3899a3b eight-kind filter is present) and a source rebuild restores the column (302 typed
links after this sweep's edges). All seven views were rebuilt from source after the final
write. **Same recommendation as sweeps 5 and 6, now three sweeps old: restart the MCP server
process (or delete the stale `.pyc`) — until then, every sweep must end with a source
rebuild or it will silently commit stripped views.**

## 6. Serialization leak — rate answered: it worsened, then stopped

Sweep 6 found 6 of 15 rows leaking. This era: **14 of 26 round-tagged rows leak, and the
boundary is exact — every row of R269–R273 (14/14, all in the `statement` field, swallowing
form/null/payoff/scale/fence into the statement text) and none of R274–R281 (0/12).** The
write-path bug's fix evidently landed between R273 and R274 and has held for eight
consecutive rounds. The R269–R273 rows join the historical backlog (~80 rows); their text is
complete but their post-statement fields are not separately addressable. Report-only.

## 7. Hygiene notes

- **Non-prefixed ids keep hiding banked antecedents** (sweep 6's lesson, four more instances
  this sweep): R271's "R100" Maslov verdict lives in `A3.IS.A.CEILING.NOT.A.MASLOV.INDEX`;
  R278's "#163/R112" crash lives in `CONDENSATION.CONFIRMED.COUNT.CRASHES.TO.EXACTLY.ZERO`;
  R277's "R170" values refusal lives in `THE.LADDER.EXCLUDES.INVERTED.ORDERING`;
  `SVN.FINITE.THM` itself is a new-era claim invisible to the round-prefix scanner. All four
  were found by statement-body search and edged. R45, R59, R71, R106, R123, R124 citations
  were checked and left unedged (supporting re-cites, or covered transitively).
- **Registry discipline held again**: the era's objects are all registered or the sweep-5-era
  descriptive strings (`the norm ledger`, `the fold`, `the sporadic sector`, `the rendering
  map`, `the tower`, `method`) — no new one-off object strings minted; `syndrome` (31) and
  `band` (5) unchanged.
- **Refusals honoured in the graph**: no edge for R270's suppression-law expulsion, R279's
  R173 resemblance, R280's R-P bridge, or R268's "two onlys" (still absent). The refused
  relations exist in the corpus only as prose verdicts, which is where they belong.

## 8. What this sweep did not do

- No claims added; no statement, status, or supersession touched (BIT-GAIN not applicable).
- No `__pycache__` deleted, no server restarted (§5) — reported for the third sweep running.
- No edge on resemblance or on a refused bridge.
- The R269–R273 leak rows were not repaired — the write-path fix is upstream's; repairing
  fields by hand-editing ledger.json is outside this role's constraints.
