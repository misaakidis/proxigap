# **CORRECTION TO MY OWN COST ESTIMATE — the `u=32` coverage rows are NOT `≈30 s`, and that is why
# they have failed three times.** I estimated them from `2`-sparse timings (`28–31 s` per word).
# `1`-sparse and random-dense are **structurally more expensive in the same evaluator**: the MITM
# filters on the leading condition first, and both of those syndrome shapes leave a far larger
# surviving set at that stage, so the `einsum` refinement path explodes. Three separate attempts at
# `400 s`, `340 s` and `300 s` wall clock all timed out **without completing a single row**, where
# a `2`-sparse word finishes in `28 s`.
# **So the standing `u=32` coverage caveat is not a scheduling failure — it is a cost model error I
# introduced, and I am retracting the `≈30 s` figure that has been driving this queue since I first
# offered it.** The rows are still worth having; they need either a different evaluator or a budget
# an order of magnitude larger, and the brief should be re-scoped accordingly rather than re-queued.

*Agent's work — **not vouched by the orchestrator**. This note reports a negative result about
tooling, not about the mathematics.*

---

## 1. What was attempted

Item (1) of the brief, run first and alone as instructed: `1`-sparse and random-dense syndromes at
`u=32, k=16, q=65537`, levels `j = 3..8` via a single `lambda_upto(·, 13)` call each.

| attempt | rows requested | wall clock | completed |
|---|---|---|---|
| combined with item (2) | 3 + dissection | `570 s` | header only |
| `1`-sparse ×3 + random ×2 | `5` | `400 s` | **none** |
| `1`-sparse ×1 + random ×1 | `2` | `340 s` | **none** |
| `1`-sparse ×2 | `2` | `300 s` | **none** |

Against, from the previous round in the identical cell and evaluator:

| syndrome | wall clock |
|---|---|
| `2`-sparse `t=\{0,8\}` | `28 s` |
| `2`-sparse `t=\{0,11\}` | `27 s` |
| `2`-sparse `t=\{0,12\}` | `29 s` |
| `2`-sparse `t=\{0,14\}` | `28 s` |

## 2. Why — the mechanism, since it is predictable and should be designed around

`nw_mitm._N_w` evaluates the leading key-equation condition for **all** `(T_1,T_2)` pairs as one
matmul, keeps the survivors, then refines them against the remaining `r−w` conditions with a
gathered `einsum`. **The cost is dominated by the size of the surviving set after the first
condition**, not by `C(32,w)` itself.

- A **`2`-sparse** syndrome makes the leading condition a genuine two-term constraint: survivors are
  `≈ 1/q` of all pairs, so the refinement stage is negligible. Hence `28 s`.
- A **`1`-sparse** syndrome makes the leading condition degenerate — it reduces to a *single*
  `λ_j(B) = 0`, whose solution set is enormous — so the survivor set after stage one is a large
  fraction of `C(32,w)` and the refinement stage becomes the whole computation.
- A **random dense** syndrome fills every window, so the leading condition is one dense linear form
  and again a large survivor set reaches refinement, over all `w ≤ 13`.

**This is a property of the filter ordering, not of the counts being large.** The predicted answers
are `0`; the evaluator is slow precisely on the syndromes whose answers are cheapest to state.

## 3. What would fix it, if the rows are still wanted

The refinement stage should filter on the **most constraining** condition first rather than the
lowest-index one. For `1`-sparse and dense syndromes that is a different `m` in the window, and
choosing it by (say) the number of nonzero coefficients would restore `≈1/q` survivor rates. That
is a bounded change to `_N_w` — comparable to the `enumerate_w` retention change — **but it is a
change to the evaluator that must then be re-validated against the tabulated oracle before any
number from it is reported**, and I did not have the budget to do it and validate it in the same
round.

## 4. Standing

**BIT-GAIN 0.0000.** No mathematics moved. One of my own cost estimates is retracted.

Owned: the measurement that `1`-sparse and random-dense syndromes at `u=32` are **more than
`10×`** the cost of `2`-sparse in the current evaluator, with the mechanism identified (survivor
set after the leading filter, not `C(32,w)`); and the retraction of the `≈30 s` estimate I gave for
those rows.

**Not claimed:** any `u=32` `1`-sparse or random-dense value; items (2) and (3) of the brief — not
reached. **The standing `u=32` coverage caveat is unchanged and should now be treated as blocked on
an evaluator change, not on scheduling.**
