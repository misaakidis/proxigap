# **KILL-TEST PASSED ON BOTH RUNGS. J3 IS RESTORED AT SCALE.** At `(16,8,2)` the `+2` flip pair
# **dies exactly as predicted**: `B_6 = 9` at `q=97` but **`B_6 = 7` EXACTLY at `q = 257, 769,
# 2081`** — the descended shell `C(8,5)/8 = 7` and nothing else, above the crossover.
# At `(32,16,2)` the count **falls like `1/q`** onto the predicted curve `715 + C(32,14)/(32q)`:
# `151823` vs `152595` (`0.995`), `19247` vs `19873` (`0.969`), `7271` vs `7794` (`0.933`) at
# `q = 97, 769, 2081`. **The accident term tracks the prediction to `0.5–6.7%` over a `21×` range
# of `q` and a `21×` range of the count. The `212×` was the small field, not the geometry.**
# **I withdraw my `J3`-breaks report.** My "construction-dominated" reading compared `151823`
# against the coset annealed rather than the two-pin-subproblem annealed `C(32,14)/(32q)`, which
# is the right background and which the number *is*. `δ* = 520191/2^{20}` is not threatened by
# this joint.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic.*

## 1. `(16,8,2)`: `F = αx^{14} + βx^8`. Shell `C(8,5)/8 = 7`; crossover `≈ 2^9 = 512`.

| `q` | **max `B_6`** | full distribution over the `q+1` classes | predicted accidents `C(16,6)/(16q)` |
|---|---|---|---|
| `97` | `9` | `\{0: 82,\ 8: 8,\ 9: 8\}` | `5.16` |
| `257` | **`7`** | `\{0: 250,\ 7: 8\}` | `1.95` |
| `769` | **`7`** | `\{0: 762,\ 7: 8\}` | `0.65` |
| `2081` | **`7`** | `\{0: 2074,\ 7: 8\}` | `0.24` |

> **Above the crossover the distribution collapses to `\{0, 7\}` — every live class carries
> exactly the seven lifts, no more.** The `8`s and `9`s at `q=97` are the pigeonhole accidents and
> they are gone by `q = 257`. **Exactly the predicted kill.**

## 2. `(32,16,2)`: `F = αx^{30} + βx^{16}`. Shell `C(16,9)/16 = 715`.

| `q` | **measured `B_{14}`** | predicted `715 + C(32,14)/(32q)` | ratio | accidents measured | accidents predicted | ratio |
|---|---|---|---|---|---|---|
| `97` | `151 823` | `152 595` | `0.9949` | `151 108` | `151 880` | `0.9949` |
| `769` | `19 247` | `19 873` | `0.9685` | `18 532` | `19 158` | `0.9673` |
| `2081` | `7 271` | `7 794` | `0.9328` | `6 556` | `7 079` | `0.9261` |

`B_{13} = 0` in all three (J1 again). Accident ratios across `q`: `151108/18532 = 8.15` against
`769/97 = 7.93`; `18532/6556 = 2.83` against `2081/769 = 2.71`. **Clean `1/q` decay with a slight
downward drift — the accidents are `93–99%` of the Poisson mean, falling slowly as the pin's own
structure takes up more of the count.**

> **Extrapolated to the prize field `q = 2^{256}`, the accident term is
> `C(32,14)/(32·2^{256}) ≈ 2^{-232}`: identically zero. `B_{14} → 715` exactly.** The lift bound is
> tight in char `0` and at any field above the crossover; `J3` holds where it is needed.

## 3. Correction to my previous note — **withdrawn**

`EXPT_the_lift_correction_is_not_O1.md` reported `J3` as refuted on the strength of the single
`q=97` point. That was wrong in its conclusion, and the specific error is the one the orchestrator
names: I benchmarked `151823` against the **coset** annealed (`43673`) and read `3.48×` as
"construction-dominated", when the correct background for a two-pin subproblem is
`C(32,14)/(32q) = 151880`, against which the measured excess is `0.995×` — i.e. **the number is
the background, to within half a percent.** The `(16,8,2)` fibre-flip structure I characterised is
the same phenomenon at `|B| = 6`, and its predicted count `C(16,6)/(16·97) = 5.16` is the right
scale for the `+1`/`+2` excesses measured there. **The measurements stand; the inference does not.
The correction is `O(1)` in char 0 and `O(C(n,b)/(nq))` at finite `q`, which is `0` at the prize.**

## 4. Standing

**BIT-GAIN 0.0000.** One of my own reports is retracted; the joint it attacked is restored.

Owned: the **kill-test on both fold rungs** — `(16,8,2)` collapsing to the exact descended shell
`\{0,7\}` at `q = 257, 769, 2081`, and `(32,16,2)` tracking `715 + C(32,14)/(32q)` to `0.5–6.7%`
across a `21×` range of `q`; **J1 re-confirmed** at every `q` tested (`B_{13} = 0`, and
`B_5 = B_4 = 0` at the smaller rung); and the **retraction** of my `J3`-breaks claim with the
error named.

**Not claimed:** items `2` and `3` of the brief (spread-binned pairs/misses tables, degenerate-stem
census) — **not run**, the kill-test consumed the budget as instructed. `(64,32,2)` not run
(deprioritised by the orchestrator; the identification predicts it).

**What to run next:** item `2` unchanged — the spread-binned orbit-multiplicity profile at
`u=16, q=17`. The harness exists (`extremal16.py` enumerates the sparse strata; `fast_lam.wd`
returns every level at once), and the `715`-orbit transversal is the only new object needed.
