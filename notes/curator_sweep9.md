# Curator sweep 9 — the R291→R298 era

*2026-08-07. Bounded sweep: edge-linking for the rounds landed since sweep 8, with the
method-rule sibling cluster and the window's refusals/expulsions given explicit graph
structure; isolation check, lint gate, view rebuild (including a repair of committed views),
hygiene report. Ledger edits through the corpus MCP tools only; no statement edited, no claim
added, no other notes file touched. Lint gated on the printed **count**.*

Window: R291 (`97817e8`) through R297 (`811620b`), **plus R298 (`51a7fc7`), which landed
mid-sweep and is included** per the coordinator's instruction. R299 did not land and is out of
scope. Instruments `139ed3f`, `15997ea`, `dbca214`, `e0f2f68`, `0ac2d42`, `1b18b64`; notes
`edb7aad`, `e308fd5`.

---

## 1. Era, measured

| | end of sweep 8 | after this sweep |
|---|---|---|
| claims | 775 | **787** |
| edges | 830 (844 at sweep-8 close incl. reasoner's) | **883** |
| fully isolated claims | 258 | **257** |
| new-era (R291+) rows isolated | — (0 on arrival) | **0** |

12 new rows across R291–R298. New-era isolation was **0 on arrival for the second window
running** — the reasoner is now reliably linking its own rows outward. What this sweep
supplied was structure the prose had and the graph lacked: the sibling relations among four
new method rules, and the window's corrections and expulsions.

---

## 2. Edges added — 33 (26 `needs`, 4 `definition`, 3 `bounds`)

**Bookkeeping anomaly, stated up front: 29 of the 33 rode into `origin/main` inside the
reasoner's R298 commit (`51a7fc7`), not this one.** The MCP server writes to the live
`corpus/ledger.json`; R298 committed that file mid-sweep and swept up my in-flight edges with
its own. This commit carries the remaining 4 plus the view repair. Same shape as sweep 5 part
1 (11 of 12 edges rode inside the reasoner's R256 commit) — recorded so the count reconciles
against the history, not hidden.

### 2a. The method-rule sibling cluster (10) — and a missing edge kind

This window minted or widened four rules, each explicitly typed as a **sibling** after a
prior-art sweep. **The ledger has no edge kind meaning "distinguished from".** The eight
available kinds are `analogy`, `bounds`, `definition`, `equivalence`, `identity`, `implies`,
`measures`, `needs`; `analogy` is the only one about resemblance and it is inadmissible here
(the registry rule, and these rows are precisely *denials* of sameness). Rather than force a
wrong kind I used this role's standing convention from sweeps 7–8 — **`needs` with the sibling
relation stated in the `under`** — and flagged it inside the edge text itself.

**PROPOSAL (not acted on): add a `distinguishes` edge kind.** Semantics: *A was minted after
examining B and is not nested under it; citing B does not license A's content, and A's
existence is evidence that B did not already cover the case.* It is not `needs` (A does not
rest on B), not `bounds` (A does not limit what B may claim), and not `analogy` (the point is
non-sameness). The corpus already has ten-plus instances — R285→R277, R289→R249, R293e→
SESSION.CORRECTIONS, all four R297d edges — currently mistyped as `needs` by convention. A
`distinguishes` kind would also let a future sweep *count* how often a rule was minted beside
a neighbour rather than under it, which is the shape of the method lane's growth.

| from | to | kind | relation |
|---|---|---|---|
| R293e screening rule | `SESSION.CORRECTIONS` | `needs` | sibling (tools vs experiments) |
| R293e screening rule | R283 large-sieve | `needs` | the sibling rule's worked precedent |
| R293e screening rule | R289 inheritance rule | `needs` | sibling (the distinction R289 made operational) |
| R293e screening rule | R247 norm-ledger | `needs` | the instance ("closes #139 with no census run") |
| R294 cofactor | R287 distinct-value | `needs` | **the widened span obligation** — R287's guard widened in scope, not joined |
| R296d separator prompt | R270 suppression/characteristic | `needs` | **origin** — a promotion, not a mint |
| R296d separator prompt | R295 Wolfram | `needs` | the prospective replay |
| R297d over-merging control | R269 grading rule | `needs` | sibling 1 of 4 (tuning a threshold) |
| R297d over-merging control | R287 distinct-value | `needs` | sibling 2 of 4 (extrapolating a fit) |
| R297d over-merging control | R293e screening rule | `needs` | sibling 3 of 4 (commissioning) |
| R297d over-merging control | R296d separator prompt | `needs` | sibling 4 of 4 (composing predicates) |

The five rules now form a connected cluster in the graph, which is what the prose said and the
ledger did not: *a class must be no larger than its evidence*.

### 2b. Refutations, corrections and expulsions (6)

Sweep 8's failure mode — complete in prose, absent in the graph — was hunted directly.

| from | to | kind | what it records |
|---|---|---|---|
| R294 cofactor | R277 gamma-dial | `bounds` | **R277's separation half REFUTED and repaired in place** |
| R296a linter-refused | R279 unit-part | `bounds` | **R279 EXPELLED from the two-relations case file** |
| R295 Wolfram | R277 gamma-dial | `needs` | the mis-citation R277's fence names |
| R295 Wolfram | R173 numerator/conjugation | `needs` | "the conflation R173 expelled once already" |
| R295 Wolfram | R266 pencil theorem | `needs` | configurations-vs-words, and the erasure/irreducibility crossing |
| R298 citation-prior | R295 Wolfram | `needs` | R295 typed as the exemplar of the modal error kind |

**Instruments and why.** The two `bounds` edges follow sweep 8's convention: the target's own
content stands and only what may be read off it is limited. R294 refutes R277(d)'s
*separation* clause (measured false from c = 15) while R277's *constancy* half — the C1
theorem — is untouched and re-verified by R291; what is withdrawn is the census's
certification, "AN EPISTEMIC LIMIT, NOT A STRUCTURAL MERGING". R296a's expulsion of R279 is
the same shape pointed at class membership: R279's rule stands at full strength, and what is
bounded is the reading that it is an instance of the two-relations universal. Neither is a
`supersede` or a `refute`, because in neither case does a row die.

**Reachability audit, the sweep's duty-2 check.** Every refusal in the window is now reachable
from the rows a reader would arrive at:

- **the coordinator's spectroscopy frame** — checked: **no row exists** (searched the full
  statement corpus for "spectroscop*", zero hits). Killed in consultation, never banked, so
  there is nothing to link and nothing to correct. Correct outcome, recorded.
- **the S(P) frame** — R290 (edged in sweep 8), now also reachable from R294f and R296a.
- **the two-relations linter** — the refusal *is* R296a; reachable from R296d and R298.
- **the Wolfram alignment** — R295, reachable from R296a, R296d and R298.
- **R277's resolution law** — now reachable from R294 (`bounds`) and R295.
- **R279's expulsion** — now reachable from R279 itself via R296a's inbound `bounds`.

### 2c. Remaining antecedents (17)

R291: `definition` → R253 (the pairwise-trivial-intersection that makes FRI sound, reproduced
on words) and → R134 (BBHR18's banked bound, against which excluding γ = 0 is priced at 3n).
R292: → R289 (the rule that caught the round's self-catch), → R284 (the row that would have
prevented it, the reasoner's own), → R212 (the admissibility precondition behind "n/a is not
safe"). R293a: → R269 grading rule (correct-but-never-tune). R294 cofactor: `definition` →
R126 (the banked universal in the cofactor's costume), → R186 (the audit precedent), → R291.
R294f: → R126, R186, R290 (the three clause owners). R296a: → R270 (the decisive test, already
built and never promoted), R186, R290, R294, R295 (case-file entries whose measurements are
quoted). R297a: → R269 grading rule, → R293a (the paired instance of R269f). R298: → R269
grading rule (fourth instance, one charged against the reasoner itself), → R297a.

**Not edged, deliberately:** R296a's case file lists eleven entries over ten rounds; I edged
the five whose measurements the row actually quotes and left the historical roll-call
(R225, R253, R258, R268, R271) unedged. A roll-call is not a dependency web, and turning
every citation in an audit into an edge would make the audit look like a proof tree.

---

## 3. Isolation

**New-era (R291+) isolation is 0**, and was 0 on arrival — second window running. Inbound
coverage improved from 5 of 12 rows to 9 of 12; the three without inbound (R292, R294f,
R297d, R298 — four, of which R298 is the newest) are terminal rows of the most recent rounds.
Corpus-wide fully-isolated is **257**, down one from sweep 8 (the drop is R298's new row
arriving linked); every target of this sweep's edges already sat in the graph, so no
historical row was pulled in. Nothing became newly isolated.

---

## 4. Lint

`lint_ledger` → **0 problems at 787 claims**, count-gated, run after each batch; `python3
corpus/build.py --lint` agrees. The four `definition` edges (two from THM sources) and three
`bounds` raised nothing.

---

## 5. Serialization leak — the regression is total: 12 of 12

| window | rows leaking |
|---|---|
| R269–R273 | 14 / 14 |
| R274–R288 | 0 / 22 |
| R289–R290 (sweep 8) | 3 / 3 |
| **R291–R298 (this sweep)** | **12 / 12, all in `fence`** |

**Yes, the regression is continuing, and it has become total and uniform.** Every row since
R289 leaks, and in this window every leak is in the same field — the `fence` value ends with a
trailing `<parameter name="note">`-style fragment. Twenty-two consecutive clean rows
(R274–R288) show the write path *can* be correct, so this is a specific regression with a
sharp onset at R289, not drift. The text is complete and correct in all twelve; what is lost
is separate addressability of the fields after `fence`. **Report-only** — repairing it means
hand-editing `ledger.json`. Worth the builder's attention that the onset is now dateable to a
single round boundary.

---

## 6. Pycache / reload fix — did NOT take effect this session, and it has now cost a committed round

**Verdict: the reload fix (`e308fd5`) is not active in this container, and the damage is no
longer hypothetical.**

- `corpus/__pycache__/build.cpython-311.pyc` dated **2026-07-28** is **back on disk** (the
  container reverted mid-window, as warned).
- Every MCP write this sweep again produced a stripped `ATLAS.md` — 0 typed-link rows.
- **And this time the corruption was committed.** `51a7fc7` (R298) committed `ATLAS.md` with
  **803 lines changed and 0 typed-link rows**, i.e. the reasoner's own round published views
  with the entire typed-link column stripped. `HEAD:corpus/views/ATLAS.md` had 0 typed links
  when this sweep began; after rebuilding from source it has **364**.

This is exactly the cost sweep 8 predicted ("every sweep must end with a source rebuild, or it
commits stripped views") — the first time a *non-curator* commit has carried the corruption.
Sweep 8's diagnosis stands and is confirmed: the fix is correct but applies **only at the next
server start**, and this session's server predates it. Source integrity re-verified
(`build.py` md5 matches HEAD, eight-kind filter present); all seven views rebuilt from source;
this commit repairs the committed ATLAS as a side effect.

**Standing recommendation, now five sweeps old:** restart the MCP server process. Until a
sweep runs *after* a restart, no one can confirm `e308fd5` works.

---

## 7. The brief-artefact gap (duty 3) — what it means for this role

R298 quantifies it: **16 of 21 recent briefs exist only in spawn messages, coverage 23.8%**,
and "THE DENOMINATOR IS UNRECOVERABLE AT ANY EFFORT". R296 had already stated the structural
half — the two-relations error "is committed in BRIEFS, which the ledger never sees, so a
ledger linter audits rows that have ALREADY separated the relations."

For this role the consequence is precise and worth stating plainly: **I audit a graph whose
most error-prone inputs are structurally invisible to it.** Every row I check has already
survived an adjudication; the errors this window banked — the t/q conflation, the Wolfram
inversion, R277's separation claim, the streak-as-rate — were all *caught* by rounds and
banked as catches. The ledger therefore contains a systematically biased sample of the
program's reasoning: **the corpus never banks the error, only its repair** (R296's own
sentence). Three implications I will carry forward:

1. **Edge-linking cannot detect brief errors, only their absence of trace.** A curator sweep
   measures how well conclusions are connected, never how well they were reached.
2. **The corrections chain is the only visible signal** of upstream error, which is why
   sweeps 8 and 9 both spent their main effort there. Its density is a lower bound on the
   real rate, and R298 shows the true denominator is unrecoverable.
3. **If briefs are committed** (R298's registered remedy), a future sweep could for the first
   time audit inputs rather than outputs. That would change what this role can measure. Until
   then, no isolation or lint number should be read as evidence about reasoning quality —
   only about bookkeeping.

---

## 8. What this sweep did not do

- No claims added; no statement, status, supersession or refutation touched.
- **No new edge kind created** — `distinguishes` is proposed in §2a and not forced into an
  existing kind.
- No edge on a refused relation, an expelled analogy, or a resemblance; no edge onto a REFUTED
  row (sweep 8's `NEG.LARGESIEVE.TJ` case still stands as the precedent).
- No `__pycache__` deleted and no server restarted (§6) — diagnosed and reported for the fifth
  sweep running.
- `experiments/` and `Proxigap/` untouched; the live builders' and reasoner's files are not in
  this commit.
- R299 is out of scope: it had not landed when this sweep closed.
