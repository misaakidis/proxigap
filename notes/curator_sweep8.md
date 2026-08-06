# Curator sweep 8 — the R282→R290 era

*2026-08-06. Bounded sweep: edge-linking for the nine rounds landed since sweep 7, with the
correction chain (R284/R287/R283 ← R288/R289) given explicit graph structure; isolation
check, lint gate, view rebuild, hygiene report. Ledger edits through the corpus MCP tools
only; no statement edited, no claim added, no other notes file touched. Lint gated on the
printed **count** before the commit.*

Window: R282 (`b7ee544`) through R290 (`10a5972`); instruments `bce9929` (ForcedSupport.lean),
`099f115`, `524d065`, `b95a65b`, `f5c31d6`; notes `467e633`, `5a081f0`, `1431201`.

---

## 1. Era, measured

| | end of sweep 7 | after this sweep |
|---|---|---|
| claims | 762 | **775** |
| edges | 769 (796 on arrival) | **830** |
| fully isolated claims | 259 | **258** |
| new-era (R282+) rows isolated | — (0 on arrival) | **0** |

13 new rows. **The reasoner arrived with new-era isolation already at zero** — every R282+
row carried at least one outbound edge before this sweep, and the typing rules were applied
unprompted (R282's Lean row, R284, R285, R286, R287, R288, R289, R290 all carry
reasoner-added `definition` edges onto MEASURED antecedents). What was missing was **depth
and direction**: decisive quoted antecedents with no edge, and — the sweep's structural
finding — a correction chain that existed in prose but not in the graph.

---

## 2. Edges added — 34 (25 `needs`, 6 `definition`, 3 `bounds`)

### 2a. The correction chain — the sweep's main duty

R288 invalidated a figure used in R284 and inherited by R287; R289 minted the inheritance
rule from that chain; R283 shared the binomial but its verdict was unaffected. **In prose all
of this was already recorded — R283, R284 and R287 each carry a correction banner in their
`fence`/`note` fields (verified: all three name R288 and/or R289).** In the *graph* it was
almost entirely absent: **R287 had zero inbound edges**, so a reader traversing the ledger
reached it from nowhere and could leave it without meeting the correction.

| from | to | kind |
|---|---|---|
| R288 suppression-ledger | R287 distinct-value | `bounds` |
| R288 suppression-ledger | R284 annealed-overcount | `bounds` |
| R288 suppression-ledger | R283 large-sieve | `bounds` |
| R289 inheritance-rule | R284 annealed-overcount | `needs` |
| R289 inheritance-rule | R287 distinct-value | `needs` |
| R289 inheritance-rule | R247 norm-ledger (the defining row) | `needs` |
| R289 inheritance-rule | R249 q>1-ledger (the sibling rule) | `needs` |

**Why `bounds` and not `supersede`/`refute`** — the instrument question the brief asked. The
`supersede` tool restatuses a row and marks it dead; `refute` marks it false. Neither is what
happened:

- **R284's** mechanism, its (16,4) q=1 computation and its named missing obstruction (a bound
  on V) all **stand**; what is withdrawn is its *prize-scale reading* — R288c: "R284's
  mechanism is real and its scope is q = 1; its prize-scale reading is withdrawn".
- **R287's** measured growth law (V ~ M^b, b = 0.63 / 0.33), its refutation of reading (ii)
  and its UNUSABLE regrade all **stand**; only the extrapolation *baseline* was wrong.
- **R283's** conclusion is explicitly "UNAFFECTED and strengthened".

Superseding any of the three would discard live content to record a number — the exact error
R275g named ("superseding it would discard a proof to record a number"). `bounds` is the
conventional instrument in this role since sweep 4: *the target's verdict stands; what may be
read off it is bounded*. Each `under` carries the corrected figure, the direction of the
error, and an explicit list of what survives untouched.

Note the **paired edge** on R284: the pre-existing reasoner `needs` (R288 rests on R284's
mechanism) now sits beside a curator `bounds` (R288 limits what may be read off it). Two
relations, two edges — the graph should not have to choose.

R289's rule also gains its two roots: **R247**, the defining row the rule says must be
returned to, and **R249**, the sibling it distinguishes itself from ("staleness and
misdefinition are different faults with the same remedy shape").

### 2b. R282 — the forced-support lemma and LEH (5)

| from | to | kind |
|---|---|---|
| R282b/c forced-support (THM) | R247 norm-ledger (MEASURED) | `definition` |
| R282b/c forced-support (THM) | R279 unit-part (MEASURED) | `definition` |
| R282a/d LEH-typing | R247 norm-ledger | `needs` |
| R282a/d LEH-typing | R85 second-moment-circular | `needs` |
| R282a/d LEH-typing | R275 (32,4)-dead-exhausted | `needs` |

Both THM→MEASURED edges are `definition` **by the standing rule** — the reduction *restates*
R247's equivalence and R279's H4 is *its principal-ideal instance*; neither is a load-bearing
premise the theorem rests on. (Both rows carry `emp_flag`, so `needs` would have passed lint;
the rule is semantic, not a lint workaround, and typing them `needs` would have misdescribed
the relation.) LEH's E2 verdict roots on R85's banked circular wall — the reason E2 types as
harith-in-costume.

### 2c. R283–R287 (10)

| from | to | kind |
|---|---|---|
| R283 large-sieve | R89 half-is-a-prime-count | `needs` |
| R283 large-sieve | R84 near-flip-exponent | `needs` |
| R283 large-sieve | R247 norm-ledger | `needs` |
| R284 annealed-overcount | R247 norm-ledger | `needs` |
| R284 annealed-overcount | R281 cliff-gap-atlas | `needs` |
| R285 witness-portraits | R277 gamma-gauge-dial | `needs` |
| R286 LEH-toy | R269 absence-grading-rule | `needs` |
| R286 LEH-toy | R285 witness-portraits | `needs` |
| R286 LEH-toy | R246 crash-bracket | `needs` |
| R287 distinct-value | R279 unit-part | `needs` |
| R287 distinct-value | R85 second-moment-circular | `needs` |

R283's Parseval degeneration is its consolidating leg ("it IS R89's Parseval identity");
R284's union-bound mechanism exists only because R247's list is fixed and finite; R285's
minted per-orbit invariance rule roots on the prior art it distinguishes itself from (R277
*applied* orbit-constancy without stating the obligation); R286's gate is R269's banked
mu ≥ 3.00 rule — the row's own point that the gate "cuts AGAINST the builder's own registered
verdict" — and its repair-2 warrant is R246's super-Poisson block structure.

### 2d. R288's zero-priced ledger and R290 (12)

| from | to | kind |
|---|---|---|
| R288 suppression-ledger | R281 cliff-gap budget | `needs` |
| R288 suppression-ledger | R279 17-floor | `needs` |
| R288 suppression-ledger | R270 char ≥ n+1 | `needs` |
| R288 suppression-ledger | R84 near-flips | `needs` |
| R290a S(P)-refuted (THM) | R249 q>1-ledger (MEASURED) | `definition` |
| R290a S(P)-refuted (THM) | R275 (32,4)-dead (MEASURED) | `definition` |
| R290a S(P)-refuted (THM) | R212 admissibility-density | `definition` |
| R290a S(P)-refuted | R282 forced-support | `needs` |
| R290c AGR-expelled | R247 norm-ledger | `needs` |
| R290c AGR-expelled | R289 inheritance-rule | `needs` |
| R290c AGR-expelled | R182 sketch-twin/Prony | `needs` |

R288's ledger prices seven banked facts at **0 bits each**; a zero price is still a
dependency, and the double-counting audit (R279's floor is correlated with R282's divisibility
half; R281's budget and R287's law both bound V) is recorded in the `under`s so no future
round adds them. R290a's three `definition` edges are premises quoted as banked standards
(the lattice-index typing, the q-monotonicity, the re-derived density). **R290c's edges point
at the destination and the prior art, never at the expelled analogy.**

### 2e. Refusals honoured — four, plus one the linter would have caught

Per the brief, refused relations were **not** edged: R283's large-sieve bridge, R290's sparse
-interpolation/AGR analogy, R290's S(P) frame, R285's witness-signal. One further case is
worth recording because it is a *structural* protection rather than a judgement call: R283
cites `NEG.LARGESIEVE.TJ` as the row whose death it extends to a second place. That row is
**REFUTED**, and the linter forbids `needs`/`definition`/`bounds`/`implies`/`identity`/
`equivalence` edges onto a REFUTED claim as support (rule 2). No edge was added and none
should be — the relation "this is that row's second death" is not support, and the linter's
rule exists exactly to keep refutations from acquiring dependents. Recorded, not worked around.

---

## 3. Isolation

**New-era (R282+) isolation is 0** and was 0 on arrival — the first window in this role's
record where the reasoner left nothing stranded. Every R282+ row now carries outbound edges
(2 to 10 each), and inbound coverage improved from 6 of 13 rows to 8 of 13; the five with no
inbound are the window's terminal rows (R282's attainment characterization, R286, both R290
rows), which is expected for the most recent rounds.

Corpus-wide fully-isolated is **unchanged at 258**: every target of this sweep's 34 edges
already sat in the graph, so no historical row was pulled in. Nothing became newly isolated.

---

## 4. Lint

`lint_ledger` → **0 problems at 775 claims**, count-gated, run before the first edge and after
the last; `python3 corpus/build.py --lint` agrees. No operation raised a problem, including
the two THM-source `definition` batches and the three `bounds` corrections.

---

## 5. Serialization leak — the fix did NOT fully hold: 3 of 13, regressing at R289

| window | rows leaking |
|---|---|
| R269–R273 (sweep 7) | 14 / 14 |
| R274–R281 (sweep 7) | 0 / 12 |
| **R282–R288 (this sweep)** | **0 / 10** |
| **R289–R290 (this sweep)** | **3 / 3** |

The write-path fix held for **twenty-two consecutive rows** (R274 through R288) and then
regressed at the window's last two rounds: R289's row leaks in `statement` (swallowing its
`status` tag), and **both** R290 rows leak in `fence`. Rate for this era: **3 / 13**. The text
is complete and correct in every case; what is lost is separate addressability of the
post-statement fields. Report-only — repairing them means hand-editing `ledger.json`, which is
outside this role's constraints. Worth the builder's attention that the regression is recent
and its boundary is exact, which usually means a specific write path rather than drift.

---

## 6. Pycache — the root cause is NOT the `.pyc`, and the fix cannot work as applied

**Verdict: the fix did not survive, and this sweep can say why with more precision than the
last two.**

Verified state at the start of this sweep, before any edit: `corpus/__pycache__/build.cpython-311.pyc`
was **absent** (deleted as the brief describes) and `corpus/build.py` had a fresh mtime
(touched). Then the MCP writes ran, and **ATLAS.md came out stripped again — 0 typed-link
rows against 352 at HEAD**, a 391-line diff, exactly as in sweeps 5–7.

That rules out the on-disk `.pyc` as the cause. `mcp_server.py` does `import build` **at
process start-up**; the module object then lives in `sys.modules` for the life of the process.
Deleting the compiled file and touching the source affect only the *next* import — they cannot
evict a module already resident in a running interpreter. So:

- deleting the `.pyc` is correct but **inert while the server is up**;
- the file "returning after a container revert" is the same server re-importing and
  re-caching, not a second bug;
- notably, `build.cpython-311.pyc` did **not** reappear during this sweep even after several
  `python3 corpus/build.py` runs — because running a file as `__main__` never writes a cache
  entry. Only an `import` does, i.e. only the server.

**The only fix is restarting the MCP server process** (or having `mcp_server.py` reload the
module before generating). Until then the standing mitigation holds and is now four sweeps
old: *every sweep must end with a source rebuild, or it commits stripped views.* Source
integrity re-verified this sweep (`build.py` md5 matches HEAD; the eight-kind link filter
present), all seven views rebuilt from source after the final write, typed-link rows restored
to 352 with the new `bounds` edges rendering (`≤` cells on R284/R287/R283 confirmed in the
diff).

---

## 7. What this sweep did not do

- No claims added; no statement, status, supersession or refutation touched (BIT-GAIN not
  applicable). One proposal for the reasoner, recorded not acted on: **R282's attainment row,
  R286 and both R290 rows have no inbound edges**, which is normal for terminal rounds but
  worth a glance when R291+ lands — the attainment characterization in particular is a
  measured result that later prize-lane rows will want to cite.
- No edge on a refused relation, an expelled analogy, or a resemblance.
- No edge onto the REFUTED `NEG.LARGESIEVE.TJ` row (§2e).
- No `__pycache__` deleted and no server restarted — diagnosed and reported (§6).
- `experiments/` and `Proxigap/` untouched; the live builders' files (`pmax_crossing.py` and
  the cofactor study) were left alone and are not in this commit.
