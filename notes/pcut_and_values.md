# P-CUT and VALUES — builder batch B1/B2

**Status: instrument report.** Runs §5 of `notes/exactly_the_cut_walls_lever.md`. Counting
law active: lens on family B, no route claim, no interpretation beyond the tables. No
`corpus/`, `ROUTES` or `DEEP` edits — R184 adjudicates.

```bash
cd experiments && python3 pcut_and_values.py > pcut_and_values_out.txt   # ~50 s
```

Pairs, classifier and the level norm are **ported** from
`r159_level_valuation_signature.py` (the port is the one validated earlier against R159's
published 168 block / 4520 sporadic at n=16, t=6, q=2, p=97).

## A. The identity's bookkeeping — CONFIRMED first-order at q = 2

Computed two ways per sporadic pair: `v_p(N_0)` from the exact integer norm, against the
number of odd rows whose `F_p` value vanishes.

| cell | sporadic pairs | (v_p(N_0), #vanishing odd rows) | mismatches |
|---|---|---|---|
| n=16 t=6 q=2 p=97 | 4 520 | {(1, 1): 4520} | **0** |
| n=16 t=8 q=2 p=97 | 11 504 | {(1, 1): 11504} | **0** |
| n=16 t=6 q=2 p=193 | 696 | {(1, 1): 696} | **0** |

16 720 pairs, zero failures: at these cells every vanishing row is first order and exactly
one odd row vanishes, so `v_p(N_0) = 1`. This is R159's "valuation exactly 1" and R177's
"zero surplus vanishing" as the single fact the brief says they are.

## B1. P-CUT — the verdict is a SPLIT, and the split is informative

**Feasibility first.** An exhaustive census needs #differences ≫ `p^q`. At n = 16 the
disjoint differences number ~2.6e6 and the smallest admissible prime is **p = 17**, so `p^q`
= 289, 4913, 83 521, 1.4e6, 2.4e7 for q = 2…6. **q ≤ 5 is exhaustively testable; q = 8 is
out of reach at any admissible cell** (n = 32 forces p ≥ 97, giving `p^8` = 7.8e15). The
commissioned q = 8 point is therefore **not delivered**; the prediction is instead tested at
q = 2, 3, 4, 5, which varies the odd-row count 1, 2, 2, 3.

At **n = 16, p = 17**, exhaustive over disjoint differences:

| q | odd rows in window (predicted valuation) | sporadic | measured valuations | verdict |
|---|---|---|---|---|
| 2 | 1 | 8 992 | {1: 5240, 2: 3192, 3: 544, 4: 16} | MISS (upward) |
| 3 | 2 | 488 | {2: 392, 3: 96} | MISS (upward) |
| 4 | 2 | 40 | **{2: 40}** | **HIT** |
| 5 | 3 | 0 | — | no sporadic differences exist |

**The diagnostic** — `(v_p(N_0), #odd rows that actually vanish)` — separates the two ways a
miss can happen:

* q = 2: {(1,1): 5240, (2,1): 392, (2,2): 2800, (3,1): 32, (3,2): 192, (3,3): 320, (4,3): 16}
  — **632 mismatches**, i.e. genuine **higher-order vanishing** (a single row vanishing to
  order ≥ 2), plus 3 664 surplus vanishing rows.
* q = 3: 16 mismatches, 80 surplus rows. q = 4: **0 mismatches, 0 surplus**.

**The verdict, stated neutrally.**
1. **The lower bound holds everywhere.** In every window at every cell the valuation is
   **never below** the number of odd window rows. The window's odd rows are independent
   conditions; there is no collapse.
2. **"Exactly, zero spread" holds where R159/R177 measured it** (p = 97, 193 at q = 2:
   16 720 pairs, all valuation 1) **and at q = 4 (p = 17: 40/40 at valuation 2)**, and fails
   at p = 17 for q = 2, 3 — always upward.
3. The failure mode is *both* branches the brief named: surplus vanishing **and** higher-order
   vanishing, the latter being a genuine violation of the first-order simplification (not of
   the identity itself, which is a definition of the norm).
4. **Scope caveat that matters for pricing:** p = 17 with n = 16 is the degenerate cell
   `n = p − 1`, where `mu_n` is the *entire* group `F_p^*`. It is the only admissible cell
   where the q ≥ 3 census is exhaustive, and it is also the cell where surplus and
   higher-order vanishing are abundant. Whether the q = 2 spread at p = 17 is a small-p
   effect or a `n = p−1` effect is **not separated by this run**.

## B2. VALUES — out-of-window odd rows

For each sporadic difference, the values `g(zeta^r)` at odd rows outside the window.

| cell | distinct differences | surplus vanishing | chi-square (distinct) | unconditioned null |
|---|---|---|---|---|
| n=16 t=6 q=2 p=97 | 264 (from 4 520 pairs) | **0 of 31 640** | **10.86** → consistent | 8.16 |
| n=16 t=8 q=2 p=97 | 288 (from 11 504 pairs) | **0 of 80 528** | **12.38** → consistent | 10.57 |
| n=32 t=8 q=2 p=193 | 228 144 | 16 544 of 3 422 160 (0.48%) | 38.17 → deviates | 11.41 |

Three things must be said with the numbers.

* **A confound I had to remove.** Computed over all pair instances the chi-square is 688 and
  1301 at the n = 16 cells — "deviates" by a mile. That is an artefact: the census repeats
  differences (4 520 pairs carry only **264** distinct differences), so the values are not
  independent. On distinct differences the same data gives **10.86 and 12.38, consistent with
  uniform**. The all-instances numbers are reported in the output as confounded.
* **Even the distinct-difference statistic is descriptive, not calibrated**: the 7 (resp. 15)
  values of one difference are not mutually independent, so the 15-d.o.f. critical value is
  indicative only. The n = 32 figure (38.17 on 3.4M values from 228k differences) is a mild
  deviation under a statistic whose null distribution is not exactly chi-square here.
* **Surplus vanishing is not universal.** Zero at both n = 16 cells — reproducing R177's
  0/16 024 — but at n = 32 it occurs at **0.48%**, against the chance rate `1/193 = 0.52%`.
  R177's zero-surplus rigidity is, on this data, an **n = 16 phenomenon**, and at n = 32 the
  out-of-window rows vanish at essentially the rate coincidence predicts.

**On the conditional null, stated honestly as required.** At these cells the set "random
pairs conditioned on in-window vanishing" *is* the enumerated population — block ∪ sporadic
is exactly the set of differences with in-window vanishing, and the census is exhaustive — so
a rejection-sampled conditional null samples the very population being measured and cannot
discriminate. It was run anyway to price it: 31, 28 and 4 acceptances in 200 000 trials
(acceptance 1.6e-4, 1.4e-4, 2.0e-5 against the predicted `p^-q` = 1.06e-4, 1.06e-4, 2.7e-5).
The two references that do discriminate — the unconditioned matched null and exact uniformity
on `F_p^*` — are both tabulated. Blocks are identically zero on the odd rows (my earlier
one-line argument) and serve as the control.

## Summary for R184

* **A:** the identity's bookkeeping is confirmed first-order at three q = 2 cells, 16 720
  pairs, zero mismatches.
* **B1 P-CUT:** lower bound HIT everywhere (valuation never below the odd-window-row count);
  "exactly, zero spread" HIT at q = 4 and at the p = 97/193 q = 2 cells, MISS upward at
  p = 17 for q = 2, 3 with both surplus **and** higher-order vanishing present; q = 5 has no
  sporadic differences; q = 8 is infeasible by census and is not delivered.
* **B2:** out-of-window values consistent with uniform at n = 16 once the repetition confound
  is removed, mildly deviating at n = 32; surplus vanishing zero at n = 16 and at the chance
  rate at n = 32.
