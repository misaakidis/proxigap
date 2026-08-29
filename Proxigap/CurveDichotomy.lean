/-
Proxigap: the curve (higher-arity) dichotomy.

Generalizes the pointwise line dichotomy (`eq_and_zero_of_two_challenges`
in `Proxigap.LineDecoding`) from lines `{f₀ + γ·f₁}` to power curves
`{f₀ + γ·f₁ + ⋯ + γ^ℓ·f_ℓ}` (the family `ℱ_curves` of [ABF26] §1, and the
batching of ℓ+1 words the prize lecture flags for arities > 2, where the
relation theorem needs `d·n + 1` collinear witnesses in place of `n + 1`).

Core fact (`curve_dichotomy`): if a codeword `c` agrees with the
curve at a fixed coordinate `x` for `ℓ + 1` DISTINCT challenges, then the
value equation is a degree-`≤ ℓ` polynomial in the challenge with `ℓ + 1`
roots, hence identically zero — so every higher generator vanishes at `x`
(`f_j x = 0` for `1 ≤ j`) and `c x = f₀ x`.  For `ℓ = 1` this is exactly the
line dichotomy.

Standard axioms only; the polynomial-root input is
`Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero'`.
-/
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.BigOperators

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F]

/-- The curve value `∑_{j=0}^{ℓ} γ^j · f_j x` at a coordinate, as the
evaluation of the coefficient polynomial `∑ j, C (f j x) * X^j`. -/
theorem curveVal_eq_eval (ℓ : ℕ) (f : Fin (ℓ + 1) → F) (γ : F) :
    ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * f j
      = (∑ j : Fin (ℓ + 1), C (f j) * X ^ (j : ℕ)).eval γ := by
  rw [eval_finsetSum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [eval_mul, eval_C, eval_pow, eval_X, mul_comm]

/-- The coefficient polynomial has degree at most `ℓ`. -/
theorem curvePoly_natDegree_le (ℓ : ℕ) (f : Fin (ℓ + 1) → F) :
    (∑ j : Fin (ℓ + 1), C (f j) * X ^ (j : ℕ)).natDegree ≤ ℓ := by
  refine natDegree_sum_le_of_forall_le _ _ fun j _ => ?_
  refine le_trans (natDegree_C_mul_le _ _) ?_
  rw [natDegree_X_pow]
  exact Nat.lt_succ_iff.mp j.2

/-- **Curve dichotomy** (pointwise, vanishing form).  Fix a coordinate and a
codeword value `v`.  If, for `ℓ + 1` distinct challenges `γ`, the value `v`
equals the curve value `∑_j γ^j · f_j`, then all higher generators vanish
(`f_j = 0` for `j ≠ 0`) and `v = f₀`.  Generalizes
`eq_and_zero_of_two_challenges` (case `ℓ = 1`). -/
theorem curve_dichotomy (ℓ : ℕ) (f : Fin (ℓ + 1) → F) (v : F)
    (s : Finset F) (hs : ℓ + 1 ≤ s.card)
    (hagr : ∀ γ ∈ s, v = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * f j) :
    (∀ j : Fin (ℓ + 1), j ≠ 0 → f j = 0) ∧ v = f 0 := by
  classical
  -- P(γ) := (∑ j, C (f j) X^j) − C v  vanishes on s and has degree ≤ ℓ < |s|
  set P : F[X] := (∑ j : Fin (ℓ + 1), C (f j) * X ^ (j : ℕ)) - C v with hP
  have hPdeg : P.natDegree < s.card := by
    refine lt_of_le_of_lt ?_ (Nat.lt_of_succ_le hs)
    refine le_trans (natDegree_sub_le _ _) ?_
    simp only [natDegree_C, max_le_iff]
    exact ⟨curvePoly_natDegree_le ℓ f, Nat.zero_le _⟩
  have hPeval : ∀ γ ∈ s, P.eval γ = 0 := by
    intro γ hγ
    rw [hP, eval_sub, eval_C, ← curveVal_eq_eval, ← hagr γ hγ, sub_self]
  have hP0 : P = 0 :=
    eq_zero_of_natDegree_lt_card_of_eval_eq_zero' P s hPeval hPdeg
  -- read off the coefficients of the zero polynomial
  have hcoeff : ∀ j : Fin (ℓ + 1),
      (∑ i : Fin (ℓ + 1), C (f i) * X ^ (i : ℕ)).coeff (j : ℕ) = (C v).coeff (j : ℕ) := by
    intro j
    have : P.coeff (j : ℕ) = 0 := by rw [hP0, coeff_zero]
    rw [hP, coeff_sub, sub_eq_zero] at this
    exact this
  -- the coefficient of X^j in the sum is exactly f j
    -- (proved inline below via `coeff_sum`)
  have hsumcoeff : ∀ j : Fin (ℓ + 1),
      (∑ i : Fin (ℓ + 1), C (f i) * X ^ (i : ℕ)).coeff (j : ℕ) = f j := by
    intro j
    rw [finsetSum_coeff]
    rw [Finset.sum_eq_single j]
    · rw [coeff_C_mul, coeff_X_pow, if_pos rfl, mul_one]
    · intro i _ hij
      rw [coeff_C_mul, coeff_X_pow, if_neg, mul_zero]
      exact fun h => hij (Fin.val_injective h.symm)
    · intro hj; exact absurd (mem_univ j) hj
  refine ⟨fun j hj => ?_, ?_⟩
  · -- for j ≠ 0: coeff of C v at (j:ℕ) is 0, so f j = 0
    have hjpos : (j : ℕ) ≠ 0 := fun h => hj (Fin.ext (by simpa using h))
    have := (hcoeff j).trans (by rw [coeff_C, if_neg hjpos])
    rwa [hsumcoeff j] at this
  · -- j = 0: coeff of C v at 0 is v
    have h0 := hcoeff 0
    rw [hsumcoeff 0] at h0
    simp only [coeff_C, Fin.val_zero, if_pos] at h0
    exact h0.symm

/-- **Curve challenge cap** (the complement of `curve_dichotomy`): if some
higher generator does NOT vanish at a coordinate, then a fixed value `v`
equals the curve value for at most `ℓ` challenges — the value equation is a
nonzero polynomial of degree `≤ ℓ` in the challenge.  Together with
`curve_dichotomy` this is the full curve trichotomy: at each coordinate the
value is hit at `≤ ℓ` challenges, or (fully persistent) at all of them.
Summed over the non-persistent coordinates it yields the curve analogue of
the sporadic challenge cap `Σ_γ spor_γ(c) ≤ ℓ·(n − |Z|)` — the sharp
constant behind a curve version of `bridging_lemma.md` B1. -/
theorem card_agree_challenges_le (ℓ : ℕ) (a : Fin (ℓ + 1) → F) (v : F)
    (j₀ : Fin (ℓ + 1)) (hj₀ : j₀ ≠ 0) (haj₀ : a j₀ ≠ 0)
    (s : Finset F) (hs : ∀ γ ∈ s, v = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * a j) :
    s.card ≤ ℓ := by
  classical
  set P : F[X] := (∑ j : Fin (ℓ + 1), C (a j) * X ^ (j : ℕ)) - C v with hP
  -- P is nonzero: its coefficient at (j₀ : ℕ) ≠ 0 is a j₀ ≠ 0
  have hj₀pos : (j₀ : ℕ) ≠ 0 := fun h => hj₀ (Fin.val_injective (by simpa using h))
  have hcoeffP : P.coeff (j₀ : ℕ) = a j₀ := by
    rw [hP, coeff_sub, coeff_C, if_neg hj₀pos, sub_zero]
    rw [finsetSum_coeff, Finset.sum_eq_single j₀]
    · rw [coeff_C_mul, coeff_X_pow, if_pos rfl, mul_one]
    · intro i _ hij
      rw [coeff_C_mul, coeff_X_pow, if_neg, mul_zero]
      exact fun h => hij (Fin.val_injective h.symm)
    · intro hj; exact absurd (mem_univ j₀) hj
  have hP0 : P ≠ 0 := fun h => haj₀ (by rw [← hcoeffP, h, coeff_zero])
  have hPdeg : P.natDegree ≤ ℓ := by
    refine le_trans (natDegree_sub_le _ _) ?_
    simp only [natDegree_C, max_le_iff]
    exact ⟨curvePoly_natDegree_le ℓ a, Nat.zero_le _⟩
  -- every challenge in s is a root of P
  have hsub : s ⊆ P.roots.toFinset := by
    intro γ hγ
    have heval : P.eval γ = 0 := by
      rw [hP, eval_sub, eval_C, ← curveVal_eq_eval, ← hs γ hγ, sub_self]
    exact Multiset.mem_toFinset.mpr (mem_roots'.mpr ⟨hP0, heval⟩)
  calc s.card ≤ P.roots.toFinset.card := Finset.card_le_card hsub
    _ ≤ Multiset.card P.roots := Multiset.toFinset_card_le _
    _ ≤ P.natDegree := Polynomial.card_roots' P
    _ ≤ ℓ := hPdeg

/-- The `j`-th coefficient of a curve's coefficient polynomial is `f j`.
Extracted from the proof of `curve_dichotomy`, where it appeared inline; it
is the bridge between the polynomial view and the coefficient view, and is
used by every curve counting argument. -/
theorem curvePoly_coeff (ℓ : ℕ) (f : Fin (ℓ + 1) → F) (j : Fin (ℓ + 1)) :
    (∑ i : Fin (ℓ + 1), C (f i) * X ^ (i : ℕ)).coeff (j : ℕ) = f j := by
  rw [finsetSum_coeff, Finset.sum_eq_single j]
  · rw [coeff_C_mul, coeff_X_pow, if_pos rfl, mul_one]
  · intro i _ hij
    rw [coeff_C_mul, coeff_X_pow, if_neg, mul_zero]
    exact fun h => hij (Fin.val_injective h.symm)
  · intro hj; exact absurd (mem_univ j) hj

/-- **Curve root cap** (coefficient-vector form).  A *nonzero* coefficient
vector `a : Fin (ℓ+1) → F` gives a nonzero polynomial of degree `≤ ℓ`, so at
most `ℓ` challenges annihilate the curve value `∑_j γ^j·a_j`.

This is the form the fold–curve challenge bound needs: it asks only that the
whole vector be nonzero, whereas `card_agree_challenges_le` asks for a
nonzero coefficient at an index `j₀ ≠ 0` (and there the constant term is
absorbed into `v`).  For `ℓ = 1` it is "a nonzero affine function of `γ` has
at most one root". -/
theorem card_curve_roots_le (ℓ : ℕ) (a : Fin (ℓ + 1) → F) (ha : a ≠ 0)
    (s : Finset F) (hs : ∀ γ ∈ s, ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * a j = 0) :
    s.card ≤ ℓ := by
  classical
  obtain ⟨j₀, hj₀⟩ : ∃ j₀ : Fin (ℓ + 1), a j₀ ≠ 0 := by
    by_contra h
    refine ha (funext fun j => ?_)
    simp only [Pi.zero_apply]
    exact not_not.mp fun hj => h ⟨j, hj⟩
  set P : F[X] := ∑ j : Fin (ℓ + 1), C (a j) * X ^ (j : ℕ) with hP
  have hP0 : P ≠ 0 := fun h => hj₀ (by
    rw [← curvePoly_coeff ℓ a j₀, ← hP, h, coeff_zero])
  have hPdeg : P.natDegree ≤ ℓ := curvePoly_natDegree_le ℓ a
  have hsub : s ⊆ P.roots.toFinset := by
    intro γ hγ
    have heval : P.eval γ = 0 := by
      rw [hP, ← curveVal_eq_eval]; exact hs γ hγ
    exact Multiset.mem_toFinset.mpr (mem_roots'.mpr ⟨hP0, heval⟩)
  calc s.card ≤ P.roots.toFinset.card := Finset.card_le_card hsub
    _ ≤ Multiset.card P.roots := Multiset.toFinset_card_le _
    _ ≤ P.natDegree := Polynomial.card_roots' P
    _ ≤ ℓ := hPdeg

end Proxigap
