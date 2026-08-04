# Prediction registry — the standing pre-registration audit

*Curator, 2026-08-04. Born from R186's finding: the pre-registered prediction **P-ODD** was
falsified by a measurement made two rounds earlier for an unrelated purpose, and nothing in
the dependency graph surfaced it. This registry exists so that failure mode is caught
mechanically instead of by luck.*

**No prediction below is adjudicated here.** FIRED and TENSION rows are flagged with their
evidence for the reasoner to dispose of. P-ODD is included as the worked example — it is
already adjudicated (R186) and serves as the validation row for the method.

**Counts: 41 predictions catalogued — 4 FIRED, 3 TENSION, 5 CLEAN, 1 untested-but-testable,
28 untestable in-corpus.** Two of the four FIRED rows (A1, A5) are new findings from this
audit; the other two were already adjudicated.

---

## 0. Method, and why it does not use the edge graph

The P-ODD failure mode is that **a falsifier measured by an unrelated round never reaches
the prediction through edges** — the measuring round has no reason to link to a prediction
it was not testing. So this audit checks the **measurement surface** directly:

- **Sources of predictions**: `Proxigap/Domain/PREDICTIONS.md` (the canonical A–I families,
  39 rows) plus named codes `P-XXX` in `ledger.json` statements (2 real, 1 false positive).
- **Measurement surface**: 136 files in `experiments/` matching `results_*` or `*_out.txt`,
  plus every `MEASURED` claim in the ledger. Distinct primes appearing in `n=…, p=…`
  contexts: **20** — `17, 41, 73, 97, 113, 193, 241, 257, 337, 353, 449, 577, 769, 1153,
  4993, 12289, 65537, 106753, 1000193, 10000481` (and more in 4-tuple form).
- **The test**: for each prediction that quantifies over cells, compare the cells its
  *registering* round tested against cells measured *anywhere else* in the corpus.

Two structural cautions found while building this:

1. **`PREDICTIONS.md` is append-only.** A row's original `Status:` line stays put and updates
   are appended below it as `STATUS UPDATE (date):`. Grepping for `Status:` and stopping at
   the first hit reports stale state. Only A4 carries such an update.
2. **`H7` and `H8` are not predictions** — they are long running logs (25 and 250+ status
   lines). Do not parse them as registry rows.

---

## 1. FIRED — evidence in the corpus, listed for the reasoner

### P-ODD — *validation row, already adjudicated (R186)*

| field | value |
|---|---|
| registered | `THE.ODD.SECTOR.CAPSTONE.SURVIVES…` (R176) |
| quantifies over | "any cell R159 did not test" — R159 tested p ∈ {97, 193} |
| clause | (a) level-0 valuation of sporadic pairs constant 1, zero spread; (b) char-p-only excess absorbed by exactly one fold |
| fired by | R184.1 measuring **p = 17**, then verified independently in R186 |
| evidence | at (16,4,2,97) the valuation multiset is `{1: 216}` — constant. At (16,4,2,17) it is `{1: 3784, 2: 1152, 3: 64}` — spread. |
| status | **FIRED, adjudicated.** Odd-sector lens is tautology-only; R177's block-degeneracy theorem explicitly unaffected. |

This row is the method's proof of concept: the falsifying cell existed, in committed data,
measured by a round with an unrelated purpose, and no edge connected it.

### P-CUT — already adjudicated (R184.1)

Registered in `THE.VALUATION.GAP.AND.THE.INCREMENT.LEMMA…`. Adjudicated with a **mixed**
result: EXACT HIT at q = 4 (p = 17, 40/40 at valuation 2) and at the p = 97/193 q = 2 cells;
**MISS UPWARD at p = 17 for q = 2 and 3**; q = 5 vacuous; q = 8 infeasible and undelivered.
Recorded here for completeness — the reasoner has already disposed of it.

### A5 — **NEW FINDING. Frenkel line = A < 1 everywhere**

> "sporadic_frac = 0 ⟺ annealed count < 1, at every instance and prime.
> Source: R35's resolution (20/20). **Status: OPEN** (each census extends the trial)."

**The forward direction is violated at four cells, and the violating data was independently
re-derived by a round that was not testing A5.**

The registering evidence (`FRENKEL.LINE.IS.THE.COLLAPSE.CRITERION`) states the bracket
explicitly: *"the largest A among the collapsed cells is 0.0957 … the smallest A among the
uncollapsed cells is 28.89 — a factor of 302 … WITH NO CELL INSIDE THE GAP."*

The #139 feasibility slice (task #172 item 3) and R149's audit of it measure collapsed cells
**four orders of magnitude above that bracket**:

| cell | true sporadic count | annealed E at the crash | A5 requires |
|---|---|---|---|
| n = 16, t = 8 | **0** | 9.86 | < 1 |
| n = 32, t = 8 | **0** | 4200 | < 1 |
| n = 64, t = 4 | **0** | 866 | < 1 |
| n = 128 | **0** | log₂E = 13.17 | < 1 |

R149 re-derived every one of these from the raw per-prime data with
`max |E_stored − E_recomputed| = 0 EXACTLY` in exact rationals at n = 16, 32, 64, 128 — so
the numbers are not a summary-table artifact.

R149 additionally finds the collapse is **not monotone** at n = 16: the raw series is
`N = 688, 128, 0, 32, 0, 0, 0, 0, 0, 0` across p = 17, 97, 241, 577, 1297, … — the count
hits zero at p = 241 and **returns to 32 at p = 577**. A biconditional with a threshold
cannot hold across a non-monotone series.

**Evidence files**: `experiments/results_r139_feasibility_slice.md/.json`; ledger claims
`CONDENSATION.CONFIRMED.COUNT.CRASHES.TO.EXACTLY.ZERO…` and
`CONDENSATION.CONFIRMED.AT.FOUR.N…`.

**Not adjudicated here.** The reasoner should decide whether A5 dies, narrows to a regime, or
whether `sporadic_frac` and the slice's `count` are not the same observable — that last
possibility is the one thing that would save it and it should be checked first.

### A1 — **NEW FINDING (stale row). Anchored classification exactness**

> "Λ_max = C(B−1, ⌊t/D⌋) + 1 with the two-branch fibre law, at every chain instance (n,q,p).
> **Status: OPEN (26/26 so far; each new cell is a fresh trial)**."

**This was refuted by R71 and the registry row was never updated.** The banked claim
`A1.CEILING.FALSIFIED.CENSUS.DEGENERATE.AT.T.OVER.D.EQUALS.ONE` says A1 is *"FALSE AS
STATED, BY A CHAR-0 COUNT"*, gives the repaired law `C(B, ⌊t/D⌋)`, and — the sharper point —
finds the **26/26 validation was degenerate**: every one of the 19 checkpoint cells had
`t/D = 1` exactly, where the two candidate laws coincide.

So the row's own confidence statement is the thing R71 refuted. The repaired law was later
measured on the discriminating slice (task #57, `A1.REPAIRED.LAW.HOLDS…`): 7/10 exact, 3/10
above prediction, 0/10 for the old formula.

**Action for the reasoner**: append a `STATUS UPDATE` to A1 recording the refutation, the
repair, and the degeneracy — the file's append-only convention is already in use at A4.

---

## 2. TENSION — trigger condition arguably met, needs a ruling

| id | tension | evidence |
|---|---|---|
| **A3** | Row reads *"the deepest band shell is half-occupied in EVERY chain instance … Status: OPEN"*, but R71 killed the l = 12 signature **as decorative** and narrowed A3 to *"a prediction about q, not about saturation — that scope must now be carried."* The row does not carry it. | `A1.CEILING.FALSIFIED…` item (6) |
| **G2** | Trigger is *"one census cell violating the anchored law beyond slack … at any (n,q,p)"*. R71 supplied exactly that for A1-as-stated, and task #57 found 3/10 cells measuring **above** the repaired prediction (1884 and 1852 vs 1820; 2144 vs 2016). Whether that is "beyond slack" is the adjudication. | `A1.REPAIRED.LAW.HOLDS…` |
| **G3** | Trigger is *"a prime where the crystal structure genuinely differs (p-dependence of the law)"*. There is a real measurement surface: #167 found 155 vs 331 types at the **same n, different p**; R112 found prime-to-prime noise. R112 explicitly killed reading that noise as a transition type, calling it *"ordinary instance-to-instance arithmetic fluctuation"* — so this may already be disposed of, but G3's row does not say so. | `Q2.BREAKS.THE.EXACT.TWO.TYPE…`, R112's claim |

---

## 3. CLEAN — checked against the measurement surface, no conflict

| id | why clean |
|---|---|
| **A2** | Anchored-argmax quantifier; the one q ≥ 3 anomaly (v5_q4_t8 p=97 near-tie) is **already named in the row** as the registered exception class. |
| **A4** | ε-biased crystal suppression — **CONFIRMED**, and the row carries its `STATUS UPDATE (2026-07-30)`. The only A-row whose status is current. |
| **F1** | Donoho–Stark equality shape — already fired *and recorded as fired*; the row exists explicitly as "the registry's proof that entries here can lose". |
| **F2** | H1's "and no others" clause — fired on contact with Pizzi–Knolle–Nunnenkamp (2021), recorded, and sharpened to H1′. |
| **G4** | Invoice violation; its `TRIAL PENDING: the ε-biased census (#62)` **has run** and produced no violation (the dichotomy dissolved, A4 confirmed). Outcome clean; the row's "pending" wording is stale but harmless. |

---

## 4. Untested but testable in-corpus (1)

**C2 — clean-prime audit table.** *"Status: OPEN (auditor script pending)."* The deployed
primes it names (Goldilocks, BabyBear, KoalaBear, M31, Falcon's 12289) are partly covered by
the measurement surface already — `12289` and `65537` both appear in committed outputs. A
cheap pass could discharge or fire this without new computation.

---

## 5. Untestable in-corpus (28)

Not a criticism of these rows — they are predictions about the **external world** or about
future events, and no corpus measurement can fire them. Listed so future audits skip them:

- **B1, B2, B3** — negative-form claims about physics/mathematics at large.
- **C1, C3** — about future deployed systems and out-of-domain sampling.
- **D1, D2** — machine-learning and Floquet-platform predictions.
- **G1, G5, G6, G7, G8, G9** — programme-level falsifiers (a harith counterexample, a
  form-restriction violation, hypercomputation, …). Standing, and correctly so.
- **H1–H6** — laboratory predictions for chain platforms.
- **I1–I9** — explanatory "why" entries; these are *postdictions/explanations*, not
  falsifiable forward predictions, and arguably do not belong in a prediction registry at
  all. Flagged as a taxonomy question, not a finding.

**Excluded as a false positive**: `P-ADIC`, which is the phrase "p-adic Teichmüller" in
`PADIC.HODGE.COMPARES.THE.WRONG.PLACES…`, not a prediction code. Case-sensitivity matters
when grepping `P-[A-Z]+` — a case-insensitive pattern matches "p-adic" everywhere.

---

## 6. Recurring procedure — how to re-run this cheaply

The expensive part is done once (building the registry). Incremental re-runs are three greps
and one comparison.

**Step 1 — refresh the prediction list.** New predictions enter in exactly two places:

```
grep -nE '^[A-Z][0-9]+\. \*\*' Proxigap/Domain/PREDICTIONS.md      # canonical rows
grep -oE '\bP-[A-Z][A-Z0-9]+\b' corpus/ledger.json | sort -u        # CASE-SENSITIVE
grep -icE 'pre-registered|registered prediction|kill-switch' corpus/ledger.json
```

Compare against §1–§5 above; only new ids need work. As of this audit: 39 canonical rows,
2 real named codes.

**Step 2 — refresh the measurement surface.** Measurements accumulate in exactly two places:

```
ls experiments/results_* experiments/*_out.txt | wc -l              # was 136
python3 - <<'EOF'
import json
d=json.load(open('corpus/ledger.json'))['claims']
print(sum(1 for v in d.values() if v['status']=='MEASURED'))
EOF
```

If neither count has moved, **no prediction can have fired** and the audit is done.

**Step 3 — the cell diff, which is the whole trick.** For each FIRED-capable prediction
(the A-family, C2, G2, G3, and any named code), extract the cells its registering round
tested, then extract every cell in the new measurement files, and look at the difference.
The primes are the cheapest discriminator:

```
grep -ohE '\bp\s*=\s*[0-9]{2,8}' experiments/results_* experiments/*_out.txt \
  | grep -oE '[0-9]+' | sort -un
```

A prediction registered on p ∈ {97, 193} and a surface containing p ∈ {17, 241, 577, …} is
the P-ODD signature. **That single comparison would have caught P-ODD, A1 and A5.**

**Step 4 — record, do not adjudicate.** Append new FIRED/TENSION rows here with file +
numbers and hand them to the reasoner. The curator's job ends at the evidence.

**Cost**: steps 1–2 are seconds and answer "is there anything to do?" in most sweeps. Step 3
is minutes and only runs when step 2 shows growth.

---

## 7. Two things this audit did *not* do

- **No statement-level duplicate detection.** Predictions restated in different words across
  rounds would not be matched by id or code. R176 found restatement families exist; the same
  risk applies here.
- **No adjudication.** A5 in particular has one live escape (that `sporadic_frac` and the
  slice's `count` may not be the same observable) which must be checked before the row is
  declared dead. That check belongs to the reasoner, not here.
