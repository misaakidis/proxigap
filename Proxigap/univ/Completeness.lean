/-
# Proxigap.univ.Completeness — the fold is a contraction, and the crystal is where it isn't

The metric statement that `Proxigap.Domain.FoldNetwork` defers.  That file's header
says, verbatim:

> **No inner product, so "co-isometry" is used loosely.**  `T*/√2` is a genuine
> co-isometry only with respect to a normalized inner product, which needs `ℂ`
> (or at least a square root of `2`). … this file stays over an arbitrary field `F`
> and states nothing metric.  The metric statement belongs with
> `NormBound`/`univ.Hamiltonian`, not here.

This is that statement, over `ℂ`, in the `ℓ²` norm:

```text
        ‖T f‖²  ≤  2 ‖f‖²        with equality  ⟺  f is even
        i.e.   ‖(T/√2) f‖  ≤  ‖f‖ ,  equality iff f ∈ DepthSector 1
```

Following `NormBound`'s convention, **everything is stated squared**, so no `√2`
and no `Real.sqrt` occurs anywhere — the normalization enters only as the literal
`2` on the right-hand side.

## Why this particular inequality

Hofmann–Schneider, *Classical versus quantum completeness* (arXiv:1504.05580v2),
replace unitarity by a **one-sided** consistency criterion.  A background is
*quantum complete* with respect to a free field theory when the Schrödinger wave
functional can be normalised initially and

```text
        ‖Ψ‖²(t)  ≤  ‖Ψ‖²(t₀)      for all t ,
```

their rationale being that "probability can be lost to the background (like for
dissipative systems when the interaction causing the friction is not fully
resolved in the participating degrees of freedom)", while "probability must not be
*gained* from a background which is not resolved in dynamical degrees of freedom".
They cite Helfer (Class. Quantum Grav. **13**, L129, 1996) for the licence to drop
unitarity on dynamical backgrounds.

The corpus's standing statement in this area is a **type refusal** — `FOLD.PARTIAL.ISOMETRY…`
records that asking whether the fold semigroup is self-adjoint "IS NOT WELL-TYPED",
since `T` maps `ℂ[μ_n] → ℂ[μ_{n/2}]` and self-adjointness needs an endomorphism.
Hofmann–Schneider is the observation that self-adjointness is the *wrong* thing to
ask for, and that norm non-increase is the right one.  `foldT_l2Sq_le` below is
exactly that hypothesis, discharged.

## The normalization is not cosmetic here

`FoldNetwork` drops the `√2` on the ground that "`√2` does not change an image".
True for images, and false for this question: the *unnormalized* `T` has
`‖T‖ = √2`, so it **increases** the norm on the even sector — which in
Hofmann–Schneider's own terms is probability *gained* from an unresolved
background, the case they say makes the quantum theory meaningless.  The
normalized `T/√2` is a contraction.  So the factor decides which side of their
criterion the fold falls on, and `foldT_l2Sq_le`'s right-hand `2` is where it lives.

Note also that the ledger carries **two** incompatible conventions at THM status:
`SEVEN.PHENOMENA…` writes the fold as "a CO-ISOMETRY (T\*T = 1 ≠ TT\*)", against
the canonical `T*T = 2·P_even` of R35.  This module commits to the canonical one
(`T f (x²) = f(x) + f(−x)`, i.e. `Domain.AngularMomentum.foldT`) and makes the
factor explicit rather than absorbed.

## What is proved

* `l2Sq` — the squared `ℓ²` norm, `Σ ‖f i‖²`, via `Complex.normSq`.
* `two_mul_normSq_add_sub` — the parallelogram identity in the form used:
  `2(‖a‖² + ‖b‖²) − ‖a + b‖² = ‖a − b‖²`.  The whole proof is this plus summation.
* `filter_sqPt` — the fibre of the squaring map is the antipodal pair `{x, −x}`.
* `l2Sq_eq_sum_fibre` — resummation of `‖f‖²` over fibres of the fold.
* **`foldT_l2Sq_le`** — `‖T f‖² ≤ 2 ‖f‖²`.  The Hofmann–Schneider criterion.
* **`foldT_l2Sq_eq_iff`** — equality holds **iff `f` is even**, so the loss is
  strict off the even sector and exactly zero on it.
* `foldT_l2Sq_div_two_le` — the same inequality written as `‖(T/√2) f‖² ≤ ‖f‖²`.
* **`l2Sq_defect_eq_odd_energy`** — the norm defect is the **Dirichlet energy** of the
  antipodal difference: `2‖f‖² − ‖Tf‖² = Σ_y |f(x_y) − f(−x_y)|²`.  On a totally
  disconnected domain there is no gradient, and this says the fold's arrow is driven
  by exactly the difference operator that replaces one — so the crystal is the
  minimiser of a discrete action, not merely a fixed point.
* **`l2Sq_pullback`**, `card_fibre_powPt` — the **iterated** form, stated via
  `FoldNetwork.pullback` to dodge `T`'s changing type: a function pulled back from
  radial depth `k` has norm exactly `2^k` times its source's, so depth `k` means `k`
  lossless folds.
* `isEvenFn_iff_foldO_eq_zero`, **`foldT_l2Sq_eq_iff_mem_depthSector_one`** — the
  bridge to the radial filtration: the equality locus is exactly `DepthSector 1`,
  radial depth `≥ 1`.  This is what ties the metric statement to
  `FOLDNETWORK.FILTRATION.THM`'s coordinate.

## Scope — read this before quoting the module

* **One fold step only.**  The tower iteration (`‖T^k f‖²` antitone in `k`, constant
  iff `f` is stationary, i.e. iff `f` is a crystal) is **not** proved here: `T`
  changes type at each level, so iterating needs the tower machinery, and doing it
  properly is a separate piece of work.  The single-step equality characterization
  is what makes the iterated statement plausible; it is not the iterated statement.
* **No claim about `harith`.**  Like `univ/Bulk.lean`, this is exact bookkeeping
  about one fold step.
* **No physics is claimed.**  That the Hofmann–Schneider criterion is *satisfied*
  (after normalization) is a fact about this operator.  Whether the crystal is
  therefore "quantum complete" in their sense additionally requires their
  foliation and singularity structure, and in particular a specified root of the
  Bruhat–Tits subtree — which `PREDICTIONS.md` records as **FRONTIER**, not banked.
  Nothing here closes that.
* **Analysis quarantine**: this module mentions `ℂ`, so it is a deliberate addition
  to `UNIV_ALLOWLIST` in `corpus/lint_analysis_quarantine.py`, per that script's
  own instruction that a new analytic module "is a lint failure until the allowlist
  is edited deliberately".

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.AngularMomentum
import Proxigap.Domain.FoldNetwork

namespace Proxigap.univ

open Finset Proxigap.Domain

/-! ## 1. The squared `ℓ²` norm -/

/-- The squared `ℓ²` norm of a complex-valued function on a finite index type.
Stated with `Complex.normSq` so that no `Real.sqrt` ever appears, matching
`Domain.NormBound`'s convention. -/
noncomputable def l2Sq {ι : Type*} [Fintype ι] (f : ι → ℂ) : ℝ :=
  ∑ i, Complex.normSq (f i)

theorem l2Sq_nonneg {ι : Type*} [Fintype ι] (f : ι → ℂ) : 0 ≤ l2Sq f :=
  Finset.sum_nonneg fun _ _ => Complex.normSq_nonneg _

/-- **The parallelogram identity**, in the form the contraction bound uses:
the defect in `‖a + b‖² ≤ 2(‖a‖² + ‖b‖²)` is exactly `‖a − b‖²`. -/
theorem two_mul_normSq_add_sub (a b : ℂ) :
    2 * (Complex.normSq a + Complex.normSq b) - Complex.normSq (a + b)
      = Complex.normSq (a - b) := by
  simp only [Complex.normSq_apply, Complex.add_re, Complex.add_im, Complex.sub_re,
    Complex.sub_im]
  ring

theorem normSq_add_le (a b : ℂ) :
    Complex.normSq (a + b) ≤ 2 * (Complex.normSq a + Complex.normSq b) := by
  have h := two_mul_normSq_add_sub a b
  have hnn : 0 ≤ Complex.normSq (a - b) := Complex.normSq_nonneg _
  linarith

theorem normSq_add_eq_iff (a b : ℂ) :
    Complex.normSq (a + b) = 2 * (Complex.normSq a + Complex.normSq b) ↔ a = b := by
  have h := two_mul_normSq_add_sub a b
  constructor
  · intro heq
    have h0 : Complex.normSq (a - b) = 0 := by linarith
    exact sub_eq_zero.mp (Complex.normSq_eq_zero.mp h0)
  · intro hab
    subst hab
    have h0 : Complex.normSq (a - a) = 0 := by simp
    linarith

/-! ## 2. Fibres of the fold, and resummation -/

variable (D : Smooth ℂ) (hv : 1 ≤ D.v)

/-- **The fibre of the squaring map is the antipodal pair.**  This is the
2-to-1-ness of the fold, in the form needed to resum. -/
theorem filter_sqPt (y : ↥(D.powImage 2)) :
    Finset.univ.filter (fun x : ↥D.pts => D.sqPt hv x = y)
      = {D.rep hv y, D.negPt hv (D.rep hv y)} := by
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
    Finset.mem_singleton]
  constructor
  · intro hx
    have hsq : ((x : ↥D.pts) : ℂ) ^ 2 = ((D.rep hv y : ↥D.pts) : ℂ) ^ 2 := by
      rw [D.rep_sq hv y, ← D.coe_sqPt hv x, hx]
    exact D.eq_or_eq_negPt hv hsq
  · rintro (rfl | rfl)
    · exact D.sqPt_rep hv y
    · rw [D.sqPt_negPt]; exact D.sqPt_rep hv y

/-- Resumming `‖f‖²` over the fibres of the fold: each fibre contributes its
antipodal pair. -/
theorem l2Sq_eq_sum_fibre (f : ↥D.pts → ℂ) :
    l2Sq f = ∑ y : ↥(D.powImage 2),
      (Complex.normSq (f (D.rep hv y)) + Complex.normSq (f (D.negPt hv (D.rep hv y)))) := by
  rw [l2Sq, ← Finset.sum_fiberwise_of_maps_to
    (g := D.sqPt hv) (t := (Finset.univ : Finset ↥(D.powImage 2)))
    (fun x _ => Finset.mem_univ _)]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [filter_sqPt D hv y, Finset.sum_pair (D.negPt_ne hv (D.rep hv y)).symm]

/-! ## 3. The contraction bound -/

/-- `f` is **even**: invariant under the antipodal involution `x ↦ −x`.  This is
the fold's non-vanishing sector. -/
def IsEvenFn (f : ↥D.pts → ℂ) : Prop := ∀ x : ↥D.pts, f (D.negPt hv x) = f x

/-- **The Hofmann–Schneider criterion for the fold.**  `‖T f‖² ≤ 2 ‖f‖²`, i.e.
the normalized fold `T/√2` does not increase the `ℓ²` norm. -/
theorem foldT_l2Sq_le (f : ↥D.pts → ℂ) :
    l2Sq (D.foldT hv f) ≤ 2 * l2Sq f := by
  rw [l2Sq_eq_sum_fibre D hv f, l2Sq, Finset.mul_sum]
  refine Finset.sum_le_sum fun y _ => ?_
  rw [D.foldT_eq hv f (D.rep_sq hv y)]
  exact normSq_add_le _ _

/-- **The norm defect is the Dirichlet energy of the odd part.**  The fold's loss is
exactly the summed squared *slope* across each antipodal fibre — so the dissipation
is a discrete Dirichlet energy, and the crystal (zero slope) is its minimiser.  On a
totally disconnected domain there is no gradient; the antipodal difference is what
replaces it, and this identity says the fold's arrow is driven by precisely that. -/
theorem l2Sq_defect_eq_odd_energy (f : ↥D.pts → ℂ) :
    2 * l2Sq f - l2Sq (D.foldT hv f)
      = ∑ y : ↥(D.powImage 2),
          Complex.normSq (f (D.rep hv y) - f (D.negPt hv (D.rep hv y))) := by
  rw [l2Sq_eq_sum_fibre D hv f, l2Sq, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [D.foldT_eq hv f (D.rep_sq hv y)]
  exact two_mul_normSq_add_sub _ _

/-- The same bound written as `‖(T/√2) f‖² ≤ ‖f‖²`. -/
theorem foldT_l2Sq_div_two_le (f : ↥D.pts → ℂ) :
    l2Sq (D.foldT hv f) / 2 ≤ l2Sq f := by
  have := foldT_l2Sq_le D hv f
  linarith

/-- **The equality locus is exactly the even sector.**  So the fold loses norm
strictly off the even functions and loses none on them — the dichotomy
Hofmann–Schneider's criterion distinguishes (their stable versus decaying ground
state). -/
theorem foldT_l2Sq_eq_iff (f : ↥D.pts → ℂ) :
    l2Sq (D.foldT hv f) = 2 * l2Sq f ↔ IsEvenFn D hv f := by
  rw [l2Sq_eq_sum_fibre D hv f, l2Sq, Finset.mul_sum]
  rw [Finset.sum_eq_sum_iff_of_le (fun y _ => by
    rw [D.foldT_eq hv f (D.rep_sq hv y)]; exact normSq_add_le _ _)]
  constructor
  · intro h
    unfold IsEvenFn
    intro x
    -- Pull the fibrewise statement back to an arbitrary point of the domain.
    have hy := h (D.sqPt hv x) (Finset.mem_univ _)
    rw [D.foldT_eq hv f (D.rep_sq hv (D.sqPt hv x))] at hy
    have hpair := (normSq_add_eq_iff _ _).mp hy
    have hsq : ((x : ↥D.pts) : ℂ) ^ 2
        = ((D.rep hv (D.sqPt hv x) : ↥D.pts) : ℂ) ^ 2 := by
      rw [D.rep_sq hv (D.sqPt hv x), D.coe_sqPt hv x]
    rcases D.eq_or_eq_negPt hv hsq with hx | hx
    · rw [hx]; exact hpair.symm
    · rw [hx, D.negPt_negPt]; exact hpair
  · intro heven y _
    unfold IsEvenFn at heven
    rw [D.foldT_eq hv f (D.rep_sq hv y), heven (D.rep hv y)]
    exact (normSq_add_eq_iff _ _).mpr rfl

/-! ## 3b. The iterated statement, via the pullback

Iterating `T` directly is awkward — it changes type at every level — so the
`k`-fold statement is made instead about `FoldNetwork.pullback`, which is the
`k`-fold *adjoint* fold and whose type is fixed.  The content is the same and is
sharper: a boundary function visible at radial depth `k` has its norm scaled by
**exactly** `2^k` relative to the function it is pulled back from — no loss at any
of the `k` steps.  Since `DepthSector k` is exactly the image of the pullback
(`mem_depthSector_iff_exists_pullback`), this is the iterated form of
`foldT_l2Sq_eq_iff`: depth `k` ⟹ `k` lossless folds. -/

/-- The fibre of the radial projection `x ↦ x^(2^k)`, transported to the subtype. -/
theorem card_fibre_powPt {k : ℕ} (hk : k ≤ D.v) (y : ↥(D.powImage (2 ^ k))) :
    (Finset.univ.filter (fun x : ↥D.pts => D.powPt k hk x = y)).card = 2 ^ k := by
  classical
  rw [show (Finset.univ.filter (fun x : ↥D.pts => D.powPt k hk x = y)).card
      = (D.pts.filter (fun x : ℂ => x ^ (2 ^ k) = (y : ℂ))).card from ?_]
  · exact D.card_fibre_powImage (D.two_pow_dvd_n hk) (pow_pos two_pos k) _ y.2
  · refine Finset.card_bij (fun x _ => (x : ℂ)) (fun x hx => ?_) (fun x _ x' _ hxx => ?_)
      (fun b hb => ?_)
    · refine Finset.mem_filter.mpr ⟨x.2, ?_⟩
      have h2 : ((D.powPt k hk x : ↥(D.powImage (2 ^ k))) : ℂ) = (y : ℂ) :=
        congrArg (fun z : ↥(D.powImage (2 ^ k)) => (z : ℂ)) (Finset.mem_filter.mp hx).2
      rwa [D.coe_powPt k hk x] at h2
    · exact Subtype.ext hxx
    · obtain ⟨hb1, hb2⟩ := Finset.mem_filter.mp hb
      refine ⟨⟨b, hb1⟩, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Subtype.ext ?_⟩, rfl⟩
      rw [D.coe_powPt k hk ⟨b, hb1⟩]
      exact hb2

/-- **The iterated isometry.**  A function pulled back from radial depth `k` has
norm exactly `2^k` times its source's: the normalized fold `T/√2` is an isometry on
`DepthSector k` for all `k` at once, so a depth-`k` function survives `k` folds
losslessly.  This is the statement Argument 2's premise needed. -/
theorem l2Sq_pullback {k : ℕ} (hk : k ≤ D.v) (g : ↥(D.powImage (2 ^ k)) → ℂ) :
    l2Sq (D.pullback k hk g) = 2 ^ k * l2Sq g := by
  classical
  rw [l2Sq, l2Sq, Finset.mul_sum,
    ← Finset.sum_fiberwise_of_maps_to (g := D.powPt k hk)
      (t := (Finset.univ : Finset ↥(D.powImage (2 ^ k)))) (fun x _ => Finset.mem_univ _)]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [Finset.sum_congr rfl (g := fun _ => Complex.normSq (g y)) (fun x hx => by
    rw [Proxigap.Domain.Smooth.pullback, (Finset.mem_filter.mp hx).2]),
    Finset.sum_const, card_fibre_powPt D hk y, nsmul_eq_mul]
  push_cast
  ring

/-! ## 4. The bridge to the radial filtration

`Domain.FoldNetwork` identifies radial depth with the `v₂` filtration and proves
`DepthSector 1 = ker (foldO)`.  Composing, the equality locus of the contraction
bound is exactly radial depth `≥ 1`. -/

/-- The even functions are exactly the kernel of the odd half of the fold. -/
theorem isEvenFn_iff_foldO_eq_zero (f : ↥D.pts → ℂ) :
    IsEvenFn D hv f ↔ D.foldO hv f = 0 := by
  unfold IsEvenFn
  constructor
  · intro heven
    funext y
    rw [D.foldO_eq hv f (D.rep_sq hv y), heven (D.rep hv y), sub_self, zero_div]
    rfl
  · intro hzero x
    have hy : D.foldO hv f (D.sqPt hv x) = 0 := by rw [hzero]; rfl
    rw [D.foldO_eq hv f (D.coe_sqPt hv x).symm] at hy
    have hx0 : ((x : ↥D.pts) : ℂ) ≠ 0 := D.ne_zero_of_mem x.2
    have hden : (2 : ℂ) * ((x : ↥D.pts) : ℂ) ≠ 0 := by
      exact mul_ne_zero two_ne_zero hx0
    have := div_eq_zero_iff.mp hy
    rcases this with h | h
    · exact (sub_eq_zero.mp h).symm
    · exact absurd h hden

/-- **The metric statement, in radial coordinates.**  The fold is norm-preserving
exactly on radial depth `≥ 1`, and strictly contracting elsewhere. -/
theorem foldT_l2Sq_eq_iff_mem_depthSector_one (f : ↥D.pts → ℂ) :
    l2Sq (D.foldT hv f) = 2 * l2Sq f ↔ f ∈ D.DepthSector 1 := by
  rw [foldT_l2Sq_eq_iff D hv f, isEvenFn_iff_foldO_eq_zero D hv f,
    ← D.mem_depthSector_one_iff_foldO_eq_zero hv f]

end Proxigap.univ
