# The middle strata: there aren't any — symmetry is not the mechanism, and
# Λ_max/annealed → 1 in the field size

*The attack on the prize's open half, and it produced a clean refutation of my own
prediction. Three things. **(1) A reformulation**: `Λ_max` is the maximum number of
weight-`≤δn` vectors in a coset of `C`, and the annealed count is the average over cosets.
**(2) A no-go with a reason**: Johnson **is** the pairwise-intersection packing bound —
both the primal and dual double-counts return `δ ≥ 1−√ρ` exactly, and triple intersections
add nothing — so no moment method fed only "agreement `≤ k−1`" can ever pass Johnson. The
improvement must be algebraic. **(3) The algebraic candidate, tested and refuted.** For a
smooth domain RS is cyclic, so `ℤ/n` acts on cosets and they stratify by stabilizer order —
combs have large stabilizer, generic centers trivial. The crystal picture predicts the
maximal lists sit at symmetric cosets.*

> **They do not. In 5/5 cells, at every radius, the generic (trivial-stabilizer) stratum
> already attains `Λ_max`.** And at capacity `Λ_max/annealed` **decreases toward 1 as `q`
> grows** — `1.194 → 1.128 → 1.076` at `q = 13, 19, 31` — so the quenched maximum is
> asymptotically the annealed mean.

Scripts `experiments/middle_strata.py`, `experiments/middle_strata_battery.py`; data
`notes/data_middle_strata.txt`, `notes/data_middle_strata_battery.txt`. Exhaustive over
**all** `q^{n−k}` cosets at every cell.

---

## 1. The reformulation

For a center `w`, `c ↦ e = w − c` is a bijection from `Λ(w,δ)` to the weight-`≤t` vectors of
the coset `w + C` (`t = δn`), since `e − e' = c' − c ∈ C`. Hence

> **`Λ_max = max_{cosets} #{e : wt(e) ≤ t}`**, and **annealed `= Vol_q(t,n)/q^{n−k}`** is the
> average of the same quantity. The prize is the max-vs-average question for coset weight
> distributions of an MDS code.

## 2. Why combinatorics stops at Johnson — and it is exact, not approximate

Distinct `e, e'` in a coset have `wt(e−e') ≥ n−k+1`, so
`|supp(e) ∩ supp(e')| ≤ 2t − (n−k+1)`. Double-counting the supports with `d_i = #{e : i ∈ supp}`
and convexity (`Σ_i C(d_i,2) ≥ n·C(Lt/n,2)`):

`n−k+1 ≤ 2t − t²/n` ⟺ `1−ρ ≤ δ(2−δ)` ⟺ **`δ ≥ 1−√ρ`** — the Johnson radius, exactly.

The agreement-side double-count (`|A_c ∩ A_{c'}| ≤ k−1`) gives the same threshold and the
same constant `L < (1−δ)/((1−δ)²−ρ)`. **Triple intersections add nothing**: three distinct
codewords agreeing on a common set still only give `|∩| ≤ k−1`, because two of them would
otherwise coincide there.

> **Johnson is the pairwise packing bound.** Any bound derived from "pairwise agreement
> `≤ k−1`" alone — any moment method, any LP over that relaxation — returns `1−√ρ`. This is
> the code-side twin of the program's standing pattern (`ACC.DESIGN`: Delsarte LP *is*
> Theorem 73): **structure the relaxation already encodes cannot produce more than it.**

## 3. The algebraic candidate: cyclic symmetry, and the stratification

For `ℒ = μ_n`, RS is **cyclic**: with `ê_j = Σ_i e_i x_i^{−j}`, `c ∈ C ⟺ ĉ_j = 0` for
`j = k..n−1`, so the syndrome is `s = (ĉ_k,…,ĉ_{n−1})` and the shift `i ↦ i+1` acts by
`s_j ↦ g^{−j}s_j` — **it permutes cosets**. Stratify by stabilizer order: trivial = generic,
large = comb-like. This is the middle-strata coordinate, and it makes a falsifiable
prediction.

## 4. The measurement — and the refutation

Exhaustive, all cosets, cyclic **and** full (shift ⋊ multiplier) stabilizers:

| cell | `ρ` | `t` | annealed | `Λ_max` | max/mean | stab @ argmax | **max on generic** |
|---|---|---|---|---|---|---|---|
| `F₁₃, μ₆, 3` | .500 | 3 | 16.75 | 20 | **1.194** | [1,3] | **20** |
| `F₁₉, μ₆, 3` | .500 | 3 | 17.73 | 20 | **1.128** | [1,3] | **20** |
| `F₃₁, μ₆, 3` | .500 | 3 | 18.59 | 20 | **1.076** | [1,3] | **20** |
| `F₁₇, μ₈, 4` | .500 | 4 | 57.76 | 70 | **1.212** | [1,2,4] | **70** |
| `F₁₇, μ₈, 4` | .500 | **3** | 2.83 | 7 | 2.470 | **[1] only** | **7** |
| `F₁₇, μ₈, 5` | .625 | 3 | 48.17 | 56 | **1.162** | **[1] only** | **56** |
| `F₁₇, μ₈, 6` | .750 | 2 | 25.25 | 28 | **1.109** | [1,2] | **28** |

> **`max|generic = Λ_max` in every cell at every radius.** The trivial-stabilizer stratum
> already achieves the maximum; at two cells — including `t = 3` at `(17,8,4)`, which is
> *beyond Johnson* — the argmax is trivial-stabilizer **only**. **Symmetry is not the
> mechanism.** There is no middle stratum to interpolate: the generic stratum is everything.

Two corroborating details. The fully symmetric coset (stabilizer `n`) is `C` itself and has
`Λ = 1` — minimum distance `n−k+1 > t`, so it is the *worst* center, not the best. And at
`(17,8,4)` the comb family supplies only `C(3,2) = 3` codewords at `t = 3`, against a
measured `Λ_max = 7`: **the crystal construction is beaten by generic configurations already
at `n = 8`.**

## 5. The positive finding: `Λ_max/annealed → 1` in `q`

At fixed `(n,k)` and capacity radius, the ratio **falls monotonically with field size**:
`1.194 (q=13) → 1.128 (q=19) → 1.076 (q=31)`. The beyond-capacity rows where
`mean < 1` show the opposite trend, but that is an artifact — `max ≥ 1` whenever any coset is
occupied, forcing `ratio ≥ 1/mean`, which grows with `q` for trivial reasons.

> Where the annealed count is large — which is the regime the prize's radius sits in — the
> quenched maximum is the annealed mean **times a constant that tends to 1 as `q → ∞`.**
> At `q ≈ 2^{252}` that constant is indistinguishable from 1.

This is the third independent line pointing the same way: `ACC.CONCENTRATION` (covering
probability is Poisson), the MDS hard-sphere argument (pair correlations cap at `(k−1)/n`),
and now the coset-weight maximum itself. **`δ*` is the annealed radius**, i.e. the **gas**
radius of `ACC.PHASE`, and the crystal is a lower-bound construction that stops mattering
once the annealed count exceeds it — which at the prize it does, by `2^{15,461}` against the
comb's `2^{123}`.

## 6. Standing

**Proved [P]:** the coset reformulation; Johnson `=` the pairwise packing bound in both
double-counts, with triple intersections adding nothing; the cyclic action on cosets and the
stabilizer stratification.

**Measured [M]:** exhaustive over all cosets at 6 cells; `max|generic = Λ_max` at every cell
and radius; `Λ_max/annealed` = 1.194/1.128/1.076 at `q` = 13/19/31; the symmetric coset has
`Λ = 1`; the comb gives 3 against a measured max of 7 at `(17,8,4,t=3)`.

**REFUTED — my own prediction:** that maximal lists are carried by symmetric (comb-like)
cosets. They are not, at any tested cell. The crystal picture is correct as a *construction*
and wrong as a *mechanism for the maximum*.

**Not claimed:** that this settles the prize (`n ≤ 8` against `2^{20}`, and the trend in `q`
is three points at one `(n,k)`); that `Λ_max/annealed → 1` is proved (it is measured, and the
`n`-dependence is untested — the comb shows the ratio *can* exceed 1 substantially at large
`n` and small radius, which is exactly the crystal phase).

> **UPGRADE (`ORCH_the_mds_coset_identity.md`, same session).** The second half of that
> "Not claimed" is now **proved at the capacity radius `t = r = n−k`**, and by a
> conservation law rather than a measurement: every coset of every MDS code satisfies
> `Σ_{e, wt(e)≤r} C(n−wt(e), r−wt(e)) = C(n,r)`, whence `Λ_max(r) ≤ C(n,r)` and
> `1 ≤ Λ_max/annealed ≤ C(n,r)q^r/Vol_q(r,n) = 1 + Θ(r/q)` — **`1 + 2^{−233}` at the
> prize**, for all `n`, all `q`, all rates. The closed form reproduces the measured
> `1.194/1.128/1.076` to three decimals, so **the `q`-trend of §5 was never a trend: it is
> `1 + Θ(r/q)` exactly**, and the `n`-dependence is `+log₂ r` against `−log₂ q`. What
> remains open is strictly the **sub-capacity** band `t < r`, where the identity is loose
> and the packing bound is the better constraint.

**What this changes for the attack.** The "middle strata" programme is retired: there is no
partially-crystalline stratum carrying the maximum, so no interpolation inequality is needed.
The open problem is cleaner than I framed it — **bound the maximum coset weight-count of an
MDS code above its mean**, with no symmetry to exploit and no combinatorial route past
Johnson. That is a max-vs-mean question about coset weight distributions, and it is the same
genre as the wall itself: the fourth appearance of "the truth is the mean, and the proof
needs the max."
