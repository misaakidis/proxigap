# THE PRIZE — ROUND 77: the un-fold, and the prize needs a 1.011-body argument

> **⚠ REFRAMED BY R78.** §1–§3 stand: `F^{-1}` **is** [GCXK25]'s loss, the ladder **is** the un-fold
> orbit of capacity, and a `t`-body argument costs `log₂t` un-folds. But **`t = 1.011` is SLACK, not
> a requirement**: R78 builds an explicit 1-body chain that already lands at the Elias radius to
> within `4.8×10⁻⁷`. The headline sentence "the prize needs a 1.011-body argument" is **withdrawn**
> and replaced by "an argument may be up to 1.1% of a pair more expensive than a first moment and
> still reach Elias." See `notes/PRIZE_PROOF_ROUND78_20260815.md`.
**2026-08-15.** Following the synthesis's direction #1 — attack the metric distortion — makes the
whole ladder one dynamical orbit and turns the Johnson wall into a single number.

> **1. THE FOLD MAP ON RADII IS `F(δ) = 1 − (1−δ)²`, AND ITS INVERSE IS [GCXK25]'S LOSS.**
> The agreement density folds as `α → α²` (R61, verified), so on radii `F(δ) = 1 − (1−δ)²` and
> `F^{-1}(δ) = 1 − √(1−δ)`. **That is exactly the proximity loss in LANDING Thm 5.1's list ⟹ MCA
> reduction.** So the reduction's cost is *one un-fold*, and
> > **`F^{-1}(capacity) = Johnson`, at all four rates, to machine precision.**
>
> **2. THE WHOLE RADII LADDER IS THE UN-FOLD ORBIT OF CAPACITY.** `F^{-j}(1−ρ) = 1 − ρ^{1/2^j}`:
>
> | un-folds `j` | radius | `ρ=1/2` | `ρ=1/4` | `ρ=1/8` | `ρ=1/16` |
> |---|---|---|---|---|---|
> | 0 | capacity | 0.5000000 | 0.7500000 | 0.8750000 | 0.9375000 |
> | **1** | **Johnson** | 0.2928932 | 0.5000000 | 0.6464466 | 0.7500000 |
> | 2 | two folds | 0.1591036 | 0.2928932 | 0.4053964 | 0.5000000 |
>
> **3. AND A `t`-BODY ARGUMENT COSTS EXACTLY `log₂t` UN-FOLDS** (R61's ladder `1−ρ^{1/t}` with
> `t = 2^s`). Pairs cost one; the first moment costs none.
>
> **4. THE BUDGET.** Solving `1 − ρ^{1/2^s} = ` Elias:
>
> | `ρ` | Elias | **un-folds affordable** | **body count `t = 2^s`** | every known technique |
> |---|---|---|---|---|
> | 1/2 | 0.496078605 | **0.016352** | **1.011399** | `t = 2` |
> | 1/4 | 0.746798774 | 0.013302 | 1.009263 | `t = 2` |
> | 1/8 | 0.872844767 | 0.011909 | 1.008289 | `t = 2` |
> | 1/16 | 0.936156801 | 0.011107 | 1.007728 | `t = 2` |
>
> **The prize needs a 1.011-body argument. Everything known is 2-body. The gap is a factor of
> 61–90 in un-fold depth, and that single number is the entire distance from the Johnson wall to
> the prize.**

---

## 1. The identification

R61 established, and verified at 11 600 checks, that `y` is an agreement of the folded pair iff
**both** preimages of `y` are agreements. Hence a generic agreement density `α` folds to `α²`, and
in radius coordinates `δ = 1−α`:

> **`F(δ) = 1 − (1−δ)²`**  (one fold),  **`F^{-1}(δ) = 1 − √(1−δ)`**  (one un-fold).

LANDING Thm 5.1 ([GCXK25] Thm 3) converts a list bound into MCA at the price `δ ↦ 1−√(1−δ)`. **That
map is `F^{-1}`.** So the reduction's proximity loss is not an artefact of its proof — **it is one
un-fold of the domain**, and R59 §6's observation that it sends capacity exactly to Johnson is the
statement `F^{-1}(1−ρ) = 1−√ρ`, verified to machine precision at all four rates.

## 2. The ladder as an orbit

`F^{-j}(1−ρ) = 1 − ρ^{1/2^j}`, so LANDING §4's radii table is the forward orbit of **capacity** under
un-folding: capacity, Johnson, `1−ρ^{1/4}`, …. R61 derived the same ladder from the moment order
`t` with radius `1−ρ^{1/t}`; matching gives

> **`t`-body ⟺ `s = log₂ t` un-folds.**

`t = 1` (the first moment) costs nothing and sits at capacity. `t = 2` (pairs) costs exactly one and
sits at Johnson. `t = 3` — the published `1−ρ^{1/3}` — costs `1.585`, which is why it is *worse*
than Johnson, and why the moment ladder degrades (R-K).

## 3. The budget, and what it says

Every technique in the literature and in this programme is **2-body**: pairs of close points on the
line, pairwise intersections of agreement sets, second moments, the [GCXK25] reduction, R76 §3's
de Bruijn–Erdős dichotomy, the tensegrity SDP's `Σ_{i<j}d(c_i,c_j)`. Each pays exactly one un-fold
and lands on `1−√ρ`. **That is why R-T, R-K and the reduction-loss identity all give the same
constant — they are the same un-fold, three times.**

The prize needs the radius at Elias, which affords `s ≈ 0.0163` un-folds, i.e. **`t ≈ 1.011`**.

> **So the open problem is: find an argument that is barely more than a first moment.** Not a
> cleverer second moment — R-K proves every integer order is Johnson — but something at
> `t = 1.011`: essentially the annealed count, with `1.1%` of a pair's worth of correlation control.

That is the same target R61 §7 named as "fractional `t ∈ (1,2)`", now with a price and a number: not
somewhere in `(1,2)`, but **within `1.2%` of `1`.**

## 4. Where that leaves the routes

- **R76 §2's one-bad-`γ`-per-`S` lemma is `1`-body.** It is a statement about a *single* set `S`
  with no intersection and no pair, so it pays **zero** un-folds. It is currently the only
  sub-2-body ingredient in the programme. **What it lacks is a way to turn a per-`S` statement into
  a bound on the number of `γ`.** That is precisely the gap between `t = 1` and `t = 1.011`.
- **R76 §3's dichotomy is 2-body and pays the full un-fold** — which is exactly why it is vacuous
  (`2δ` exceeds capacity).
- **The corpus's `MILE.NO.COUNTING`** — "no counting argument can decide the window" — is the
  statement that pure `t = 1` is not enough. **Together with §3: the answer lies in the `1.1%`
  between what counting gives and what one pair costs.**

## 5. Fences

§1's fold law `α → α²` is the **generic** statement (R61 §3), exact for typical agreement sets and
false for cosets (`α → α`, R61 §4) — so `F` describes the generic radius transformation, not every
set's. The identification of `F^{-1}` with [GCXK25]'s loss is an identity between two formulas;
whether the reduction's proof *is* an un-fold is an interpretation, and LANDING's statement of
Thm 5.1 was quoted, not read at source. §2's `t`-body ⟺ `log₂t` un-folds equates two derivations
(R61 §5's survival heuristic and this round's radius map) that agree on the formula `1−ρ^{1/t}`;
neither is a proof that a `t`-body argument *must* pay that. **§3's budget is arithmetic on the
Elias radius and is exact; the claim that "every known technique is 2-body" is a classification of
the arguments this programme has examined**, not a theorem about all possible arguments. §4's
description of the one-`γ`-per-`S` lemma as `1`-body is a reading of its proof. **The prize is not
proved.**
