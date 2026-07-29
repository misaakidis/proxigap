/-
# Proxigap.Domain.PhasePlane — R22's beyond-Johnson point, and where the chain breaks

R22 finds that R15's ungated criterion fires for every `δ ≤ 0.459224 = 1.568×`
Johnson at `L = 256`, and asks for the full chain to be re-instantiated there:
R15 criterion → `RigidPair` → Anchored ceiling → `Dictionary` transfer →
list-size bound.

**It does not compose, and the breaks are not at the link R22 flagged.**  Two
links are missing, both decisive, and both are reported here rather than papered
over.  What *does* compose is recorded below: the parameter arithmetic at the new
point is clean and small, and the conditional composition is exact.

## The parameters at `(δ, L) = (0.4592, 256)`, `n = 2^20`, `ρ = ½`

```text
   q  = 42782            D = d0(q) = 2^16 = 65536        B = n/D = 16
   m  = δn = 481506      D ∤ m  (481506 = 7·65536 + 22754)  ⟹ ANCHORED branch forced
   j  = ⌊m/D⌋ = 7        ceiling = C(B−1, j) + 1 = C(15,7) + 1 = 6436
```

Everything here is small: unlike the prize instance (`C(127,64)`), the ceiling at
the beyond-Johnson point is an explicit six-thousand-and-change, and every step of
the block arithmetic is `decide`-able.  `blockParams_beyondJohnson` records it.

## BREAK 1 — the archimedean norm bound is not a theorem

`orbit_rigid_of_norm_lt_split` fires on `hsize : |sepRes …| < p^{M k}`.  R22
discharges this by the estimate

```text
        |N(x_1)|  ≤  (2√t)^{φ(n)}          (Parseval / AM–GM over ℂ)
```

**That bound does not exist in the corpus.**  What exists is
`HistogramStability.explicitBound`, which is a `Finset.sup` of the *actual*
resultants over a family — a computed maximum, not an a-priori estimate.  There is
no proved upper bound on `|sepRes n f|` in terms of `t` at all.

`NormBound.natAbs_sepRes_le_of_prod_le` now supplies the **algebraic half** — the
exact identity `|sepRes n f| = ∏_u ‖f(u)‖` over `ℂ` — so the residue of BREAK 1 is
purely analytic (Parseval + AM–GM on that product) with no algebra left in it.
The break is **not** repaired: nothing here is yet unconditional.

This is not a formality, because the region is *exactly* as wide as the sharpness
of that bound.  With the crude bound `(2t)^{φ(n)}` in place of `(2√t)^{φ(n)}` the
constant becomes `1 + log₂t ≈ 19.88` instead of `1 + ½log₂t ≈ 10.44`, and the
firing condition `φ(n)·c < L·q/2` reads `10.4×10⁶ < 5.5×10⁶` — **false**.  So the
crude bound does not merely weaken the region, it **empties it**: nothing fires,
at any `δ`.  Formalizing `(2√t)^{φ(n)}` means the resultant-as-product-over-
primitive-roots formula over `ℂ` plus Parseval, which is a real analytic module
and is the single highest-value missing piece for this claim.

## BREAK 2 — `Dictionary` gives fibre ≤ list, and the deliverable needs list ≤ fibre

R22's caveat 1 names `Dictionary.card_fibre_le_listSize` as the transfer.  Its
direction is

```text
        |fibre|  ≤  listSize                    (card_fibre_le_listSize)
```

and the deliverable `listSize ≤ C(B−1,j)+1` needs the **converse**, which
`Dictionary`'s own module docstring states is *not proved and not expected to
follow*.  The obstruction is structural, not a gap at these parameters:
`mem_fibre_iff_agreement` matches the fibre at layer `w` with codewords whose
agreement set has size **exactly** `m = k+w`, while the list at radius
`δ = (n−m)/n` contains every codeword with agreement `≥ m`.  So the honest
relation is a *sum over layers*

```text
        listSize  ≤  Σ_{w' ≤ w} |fibre_{w'}|
```

and each layer carries its own radius, hence its own `q`, hence its own
`D = d0(q)` and its own `B` — the parameter-threading trap, in its sharpest form:
the block scale is not constant along the sum.  A beyond-Johnson *list* bound
therefore needs the ceiling at every layer `w' ≤ w` and a summation argument, not
a re-instantiation of one ceiling.

## What is proved here

* `blockParams_beyondJohnson` — the block arithmetic at the new point, including
  that `D ∤ m` so the anchored branch is forced (`Anchored`'s two-branch law);
* `fibre_le_beyondJohnson` — the composed ceiling **conditional on rigidity**:
  any fibre of subsets of the right shape has at most `C(15,7) = 6435` members;
* `beyond_johnson_conditional` — the full chain with the two breaks named as
  hypotheses, so the shape of the missing work is explicit.

**No unconditional beyond-Johnson claim is made.**  Standard axioms; zero `sorry`;
no `native_decide`.

*corpus: R22.3, R22.4 caveat 1, R15.4, `ANCHORED.RIGIDITY.IMPLIES.PRIZE.THM`.*
-/
import Proxigap.Domain.Anchored
import Proxigap.Domain.Dictionary

namespace Proxigap.Domain

open Finset

namespace PhasePlane

/-- R22's beyond-Johnson band width at `L = 256`, `n = 2^20`, `ρ = ½`. -/
def qBJ : ℕ := 42782

/-- The layer size `m = δn` at that point. -/
def mBJ : ℕ := 481506

/-- The block scale `D = d0(q)`. -/
theorem d0_qBJ : d0 qBJ = 65536 := by
  have hlog : Nat.log 2 qBJ = 15 :=
    Nat.log_eq_of_pow_le_of_lt_pow (by norm_num [qBJ]) (by norm_num [qBJ])
  rw [d0, hlog]
  norm_num

/-- The block count `B = n/D = 16`. -/
theorem blockCount_BJ : (2 ^ 20) / d0 qBJ = 16 := by
  rw [d0_qBJ]; norm_num

/-- **The anchored branch is forced**: `D ∤ m`, so `Anchored`'s two-branch law
lands on `C(B−1, j)` and no purity hypothesis is needed. -/
theorem not_dvd_BJ : ¬ d0 qBJ ∣ mBJ := by
  rw [d0_qBJ, mBJ]
  decide

/-- The full-block budget `j = ⌊m/D⌋ = 7`. -/
theorem jBJ : mBJ / d0 qBJ = 7 := by
  rw [d0_qBJ, mBJ]

/-- **The ceiling at the beyond-Johnson point** — small, unlike the prize's
`C(127,64)`. -/
theorem ceiling_BJ : Nat.choose ((2 ^ 20 / d0 qBJ) - 1) (mBJ / d0 qBJ) + 1 = 6436 := by
  rw [blockCount_BJ, jBJ]
  decide

/-- **THE ANCHORED CEILING AT THE NEW POINT, conditional on rigidity.**

This is the one link that *does* re-instantiate cleanly: `Anchored`'s general
`card_fibre_le_choose_pred_of_not_dvd` applies verbatim with the new block scale
`D = 2^16` and the new layer `m = 481506`, and the anchored branch is forced by
`not_dvd_BJ`.  The prize instance's `2^13 ∤ 520192` and this point's
`2^16 ∤ 481506` are the same fact at different parameters. -/
theorem fibre_le_beyondJohnson {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 7)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = d0 qBJ)
    (hm : ∀ M ∈ Fib, M.card = mBJ) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 16) :
    Fib.card ≤ 6435 := by
  have h := card_fibre_le_choose_pred_of_not_dvd hsub hrig hj hD hm not_dvd_BJ hne
  rw [hB] at h
  exact h.trans (by decide)

/-- **THE CHAIN, with both breaks named.**

`hArch` is BREAK 1 — the archimedean bound `|N(x_1)| ≤ (2√t)^{φ(n)}`, delivered
here in the only form the criterion consumes, namely as the `hsize` input already
evaluated at the parameters.  `hLayer` is BREAK 2 — the list-to-fibre direction,
which `Dictionary` does not provide and which genuinely requires a sum over
layers with a *different* block scale in each.

With both supplied the conclusion is immediate; without them nothing about list
size follows.  Stating it this way makes the remaining work exactly two named
lemmas rather than a re-instantiation. -/
theorem beyond_johnson_conditional {α ι : Type*} [DecidableEq α] [DecidableEq ι]
    {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)} {Λ : ℕ}
    (hArch : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = 7)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = d0 qBJ)
    (hm : ∀ M ∈ Fib, M.card = mBJ) (hne : Fib.Nonempty)
    (hB : (L.image blk).card = 16)
    (hLayer : Λ ≤ Fib.card + 1) :
    Λ ≤ 6436 := by
  have := fibre_le_beyondJohnson hsub hArch hj hD hm hne hB
  omega

end PhasePlane

end Proxigap.Domain
