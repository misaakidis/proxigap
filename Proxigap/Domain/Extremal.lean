/-
# Proxigap.Domain.Extremal — the shape of a list that saturates the bound

Read geometrically, the whole lower-end story is **spherical**.  Put the received
word at the centre and normalise:

```text
        μ  =  (n − e)/n   the agreement with f          — a cosine
        κ/n =  (k−1)/n    the agreement between codewords — a cosine
```

The list is a set of points inside a **cone** of half-angle `arccos μ` about `f`,
pairwise separated by at least the minimum-distance angle.  That is a spherical
code in a cap, the Johnson bound is Rankin's bound for it, and the step
`Σ_x N(x)² ≥ S²/n` in `Coupling.lean` is exactly Rankin's `‖Σ vᵢ‖² ≥ 0` — the
Gram matrix being positive semidefinite.  `no_additive_gain_moves_johnson`'s sign
change `m² = n·κ` is the cone-angle condition `μ² = κ/n`: the half-angle at which
the cap stops forcing a bound, which is Rankin's `1 + 1/ε` blowing up as `ε → 0`.

## What the equality case says

Rankin is *attained*, by a regular simplex — `‖Σ vᵢ‖² = 0` means the points are
balanced about the centre.  That is why no metric argument improves Johnson, and
it says something concrete about a list that would witness the grand challenge.

Here the balance condition is visible without any inner-product space, because
`sum_sq_add_le`'s proof was termwise: `(N − q)(N − q − 1) ≥ 0` for **integers**.
Equality in the sum therefore forces equality in every term, and

```text
        N(x) ∈ {q, q+1}   for every x ∈ μ_n ,       q = ⌊S/n⌋ ,
```

`sum_sq_add_eq_iff` — an **iff**, so this characterises the extremal
configurations exactly.  `card_covMult_succ` pins the split: precisely
`r = S − qn` points of the domain are covered `q+1` times and the rest `q` times.
An extremal list covers the evaluation domain **as evenly as the integers allow**.
The simplex, over `μ_n`.

## Why this explains the measurement

`experiments/coupling_facet_gain.py` found the integral facet worth one codeword
and zero grid steps, and this is the reason.  The floor gain over Cauchy–Schwarz
is `r(1 − r/n)`, which **vanishes exactly when `r = 0`** — and `r = 0` is, by
`covMult_constant_iff`, precisely the perfectly balanced configuration.  So the
sharpening is worth most where the extremum is not, and nothing where it is.  The
adversary sits at the one point the floor cannot see.

## What it buys, and what it does not

It is not a bound; it is a **necessary condition on the extremum**, and that is
the first positive structural statement about the lower end in this directory —
everything else there is a no-go.  To beat Johnson it now suffices to rule out
balanced configurations, and balance is an *arithmetic* condition on `μ_n`:
`n ∣ S`, with the covering multiplicity constant.

That is also exactly the shape of the known adversary.  KKH's agreement sets are
unions of **whole cosets** `g^j·μ_d`, which cover every point of `μ_n` the same
number of times — constant `N`, `r = 0`.  So the family that defeats the
geometric bound (`BlockPacking.global_le_block_of_proportional`, with equality)
is the family this theorem predicts.  Whether `RS[F, μ_n, k]` admits balanced
configurations *beyond* those is the higher-order MDS question `Cocycle.lean` and
`Ladder.lean` both arrive at.  This module does not answer it.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Cocycle

namespace Proxigap.Domain

open Finset

/-! ## 1. The equality case of the integral bound -/

section Integral

variable {ι : Type*} [Fintype ι]

omit [Fintype ι] in
/-- The termwise slack: `(N − q)(N − q − 1) ≥ 0`, and it is `0` exactly on the two
consecutive integers `q` and `q+1`. -/
theorem slack_nonneg (a q : ℕ) : 0 ≤ ((a : ℤ) - q) * ((a : ℤ) - q - 1) := by
  rcases le_or_gt (a : ℤ) (q : ℤ) with h1 | h1
  · nlinarith
  · have h2 : (q : ℤ) + 1 ≤ (a : ℤ) := h1
    nlinarith

omit [Fintype ι] in
theorem slack_eq_zero_iff (a q : ℕ) :
    ((a : ℤ) - q) * ((a : ℤ) - q - 1) = 0 ↔ a = q ∨ a = q + 1 := by
  rw [mul_eq_zero, sub_eq_zero, sub_eq_zero]
  constructor
  · rintro (h | h)
    · exact Or.inl (by exact_mod_cast h)
    · refine Or.inr ?_
      have : (a : ℤ) = (q : ℤ) + 1 := by linarith
      exact_mod_cast this
  · rintro (rfl | rfl)
    · exact Or.inl rfl
    · exact Or.inr (by push_cast; ring)

/-- **The extremal configurations, exactly.**

`sum_sq_add_le` is proved termwise from `(N − q)(N − q − 1) ≥ 0`, so its equality
case is termwise too:

```text
        (2q+1)·Σ N  =  Σ N²  +  n·q(q+1)      ⟺      ∀ x,  N(x) ∈ {q, q+1} .
```

Geometrically this is Rankin's equality case — the balanced (simplex)
configuration — with the balance forced to be integral. -/
theorem sum_sq_add_eq_iff (N : ι → ℕ) (q : ℕ) :
    (2 * q + 1) * (∑ x, N x) = (∑ x, N x ^ 2) + Fintype.card ι * (q * (q + 1))
      ↔ ∀ x, N x = q ∨ N x = q + 1 := by
  classical
  have hZ : ∑ x, (((N x : ℤ) - q) * ((N x : ℤ) - q - 1))
      = (∑ x, ((N x : ℤ)) ^ 2) + (Fintype.card ι : ℤ) * ((q : ℤ) * ((q : ℤ) + 1))
        - (2 * (q : ℤ) + 1) * (∑ x, ((N x : ℤ))) := by
    have hexp : ∀ x : ι, ((N x : ℤ) - q) * ((N x : ℤ) - q - 1)
        = ((N x : ℤ) ^ 2 + (q : ℤ) * ((q : ℤ) + 1)) - (2 * (q : ℤ) + 1) * (N x : ℤ) := by
      intro x; ring
    rw [Finset.sum_congr rfl (fun x _ => hexp x), Finset.sum_sub_distrib,
      Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
      ← Finset.mul_sum]
  have hcast : ((2 * q + 1) * (∑ x, N x) = (∑ x, N x ^ 2) + Fintype.card ι * (q * (q + 1)))
      ↔ ∑ x, (((N x : ℤ) - q) * ((N x : ℤ) - q - 1)) = 0 := by
    rw [hZ]
    constructor
    · intro h
      have h' : ((2 * q + 1) * (∑ x, N x) : ℤ)
          = ((∑ x, N x ^ 2 : ℕ) : ℤ) + (Fintype.card ι : ℤ) * ((q : ℤ) * ((q : ℤ) + 1)) := by
        exact_mod_cast h
      push_cast at h'
      linarith
    · intro h
      have h' : (2 * (q : ℤ) + 1) * (∑ x, ((N x : ℤ)))
          = (∑ x, ((N x : ℤ)) ^ 2) + (Fintype.card ι : ℤ) * ((q : ℤ) * ((q : ℤ) + 1)) := by
        linarith
      have : ((2 * q + 1) * (∑ x, N x) : ℤ)
          = (((∑ x, N x ^ 2) + Fintype.card ι * (q * (q + 1)) : ℕ) : ℤ) := by
        push_cast
        linarith [h']
      exact_mod_cast this
  rw [hcast]
  constructor
  · intro hzero x
    have := (Finset.sum_eq_zero_iff_of_nonneg
      (fun x (_ : x ∈ (univ : Finset ι)) => slack_nonneg (N x) q)).mp hzero x (mem_univ x)
    exact (slack_eq_zero_iff (N x) q).mp this
  · intro hall
    exact Finset.sum_eq_zero fun x _ => (slack_eq_zero_iff (N x) q).mpr (hall x)

/-! ## 2. How the extremal configuration splits -/

/-- **Exactly `S − qn` points are covered `q+1` times.**  An extremal list covers
the evaluation domain as evenly as the integers allow. -/
theorem card_covMult_succ (N : ι → ℕ) (q : ℕ) (hall : ∀ x, N x = q ∨ N x = q + 1) :
    (univ.filter fun x => N x = q + 1).card + q * Fintype.card ι = ∑ x, N x := by
  classical
  have hsplit : ∑ x, N x
      = ∑ x ∈ univ.filter (fun x => N x = q + 1), N x
        + ∑ x ∈ univ.filter (fun x => ¬ N x = q + 1), N x :=
    (Finset.sum_filter_add_sum_filter_not _ _ _).symm
  have h1 : ∑ x ∈ univ.filter (fun x => N x = q + 1), N x
      = (univ.filter fun x => N x = q + 1).card * (q + 1) := by
    rw [Finset.sum_congr rfl fun x hx => (Finset.mem_filter.mp hx).2,
      Finset.sum_const, smul_eq_mul]
  have h2 : ∑ x ∈ univ.filter (fun x => ¬ N x = q + 1), N x
      = (univ.filter fun x => ¬ N x = q + 1).card * q := by
    refine (Finset.sum_congr rfl fun x hx => ?_).trans
      (by rw [Finset.sum_const, smul_eq_mul])
    rcases hall x with h | h
    · exact h
    · exact absurd h (Finset.mem_filter.mp hx).2
  have hcards : (univ.filter fun x => N x = q + 1).card
      + (univ.filter fun x => ¬ N x = q + 1).card = Fintype.card ι := by
    rw [Finset.card_filter_add_card_filter_not, Finset.card_univ]
  rw [hsplit, h1, h2, ← hcards]
  ring

/-- **Perfect balance is a divisibility condition.**  The covering multiplicity is
*constant* exactly when the domain size divides the total agreement — and that is
precisely where the integral sharpening of `Coupling.lean` gains nothing, since
its advantage over Cauchy–Schwarz is `r(1 − r/n)` with `r = S − qn`. -/
theorem covMult_constant_iff (N : ι → ℕ) (q : ℕ) (hall : ∀ x, N x = q ∨ N x = q + 1) :
    (∀ x, N x = q) ↔ ∑ x, N x = q * Fintype.card ι := by
  classical
  have hcard := card_covMult_succ N q hall
  constructor
  · intro h
    rw [← hcard]
    have : (univ.filter fun x => N x = q + 1) = ∅ := by
      refine Finset.filter_eq_empty_iff.mpr fun x _ => ?_
      rw [h x]; omega
    rw [this, Finset.card_empty, zero_add]
  · intro h x
    by_contra hx
    have hmem : x ∈ univ.filter fun y => N y = q + 1 := by
      refine Finset.mem_filter.mpr ⟨mem_univ x, ?_⟩
      rcases hall x with h' | h'
      · exact absurd h' hx
      · exact h'
    have hpos : 0 < (univ.filter fun y => N y = q + 1).card :=
      Finset.card_pos.mpr ⟨x, hmem⟩
    obtain ⟨M, hM⟩ : ∃ M, q * Fintype.card ι = M := ⟨_, rfl⟩
    rw [hM] at hcard h
    omega

end Integral

/-! ## 3. On the domain: what a saturating list looks like -/

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F]
variable (D : Smooth F) [Fintype F]
variable {α : Type*} [DecidableEq α] [Fintype α]

omit [Fintype F] [Fintype α] in
/-- **The shape of a list that saturates the coupling facet.**

If the integral bound of `Coupling.lean` is attained, every point of the
evaluation domain is covered `q` or `q+1` times by the list's agreement sets.
Combined with `card_covMult_succ`, the split is forced: `S − q·n` points at `q+1`
and the rest at `q`.

This is the necessary condition an adversary's list must satisfy, and it is
arithmetic — a divisibility statement about `μ_n` — rather than metric.  It is
also the shape of the known adversary: whole-coset agreement sets cover `μ_n`
uniformly. -/
theorem covMult_of_saturating (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) (q : ℕ)
    (heq : (2 * q + 1) * (∑ x, D.covMult Λ f x)
      = (∑ x, D.covMult Λ f x ^ 2) + D.n * (q * (q + 1))) :
    ∀ x, D.covMult Λ f x = q ∨ D.covMult Λ f x = q + 1 := by
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  refine (sum_sq_add_eq_iff (D.covMult Λ f) q).mp ?_
  rw [hcardι]
  exact heq

omit [Fintype F] [Fintype α] in
/-- **A saturating list covers the domain uniformly iff `n` divides the total
agreement.**  `Σ_x N(x) = Σ_{c ∈ Λ} |agree(f,c)|` by `sum_covMult`, so this is a
divisibility condition on the list's total agreement with the received word. -/
theorem covMult_constant_iff_dvd (Λ : Finset (↥D.pts → α)) (f : ↥D.pts → α) (q : ℕ)
    (hall : ∀ x, D.covMult Λ f x = q ∨ D.covMult Λ f x = q + 1) :
    (∀ x, D.covMult Λ f x = q) ↔ ∑ c ∈ Λ, (D.agreementSet f c).card = q * D.n := by
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  rw [← D.sum_covMult Λ f, ← hcardι]
  exact covMult_constant_iff (D.covMult Λ f) q hall

end Smooth

end Proxigap.Domain
