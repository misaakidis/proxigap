/-
Depth collapse of the FRI fold on polynomial cosets.

The algebraic core of the condensate-certified-FRI detector
(`notes/direction_condensate_certified_fri.md`, iteration 4;
`properties_of_V.md` P5): for any word of the form `X^m + T` with
`deg T < m` and `4 ∣ m` — by the locator correspondence this includes
every extremal fiber word of every sector — two FRI folds send the
challenge-dependent part below degree `m/4`.  Consequently the twice-folded
word differs across challenge pairs `(γ₁, γ₂)` by a polynomial of degree
`< m/4`, i.e. by a codeword of any Reed–Solomon code of dimension `≥ m/4`:
the twice-folded distance to such a code is challenge-INDEPENDENT.
Generic words have challenge-varying folds (measured strictly positive
variance, `experiments/tower_detector.py`), so the exact-zero fold variance
is a detector for the entire degree-`≤ m` coset family, sector-blind.

`fold γ P` is the algebraic (coefficient-level) FRI fold: if
`P(x) = P_e(x²) + x·P_o(x²)` then `fold γ P = P_e + γ·P_o`.
-/
import Proxigap.Basic

open Polynomial Finset

namespace Proxigap

variable {F : Type*} [Field F]

/-- The algebraic FRI fold: `(fold γ P).coeff i = P.coeff (2i) + γ * P.coeff (2i+1)`.
If `P(x) = P_e(x²) + x·P_o(x²)` this is `P_e + γ·P_o`. -/
noncomputable def fold (γ : F) (P : F[X]) : F[X] :=
  ∑ i ∈ range (P.natDegree + 1),
    monomial i (P.coeff (2 * i) + γ * P.coeff (2 * i + 1))

@[simp] lemma fold_coeff (γ : F) (P : F[X]) (i : ℕ) :
    (fold γ P).coeff i = P.coeff (2 * i) + γ * P.coeff (2 * i + 1) := by
  unfold fold
  rw [finsetSum_coeff]
  rcases Nat.lt_or_ge i (P.natDegree + 1) with hi | hi
  · rw [Finset.sum_eq_single i]
    · simp
    · intro j _ hj
      simp [coeff_monomial, hj]
    · intro h
      exact absurd (mem_range.mpr hi) h
  · have hi' : P.natDegree < i := by omega
    have h2i : P.natDegree < 2 * i := lt_of_lt_of_le hi' (by omega)
    rw [P.coeff_eq_zero_of_natDegree_lt h2i,
        P.coeff_eq_zero_of_natDegree_lt (lt_of_lt_of_le h2i (by omega))]
    have hz : ∀ j ∈ range (P.natDegree + 1),
        ((monomial j (P.coeff (2 * j) + γ * P.coeff (2 * j + 1)) : F[X])).coeff i
          = 0 := by
      intro j hj
      have hji : j ≠ i := by
        have := mem_range.mp hj
        omega
      simp [coeff_monomial, hji]
    rw [Finset.sum_eq_zero hz]
    ring

/-- The evaluation identity tying the algebraic fold to the protocol fold:
`P(x) + P(-x) + γ·(P(x) − P(-x))/x = 2·(fold γ P)(x²)` — cleared of
denominators as `(P(x) + P(-x))·x + γ·(P(x) − P(-x)) = 2·x·(fold γ P)(x²)`,
valid at every `x` including `0`. -/
lemma fold_eval (γ : F) (P : F[X]) (x : F) :
    (P.eval x + P.eval (-x)) * x + γ * (P.eval x - P.eval (-x)) =
      2 * x * (fold γ P).eval (x ^ 2) := by
  classical
  -- both sides are additive in `P`; reduce to monomials via `P.sum` induction
  induction P using Polynomial.induction_on' with
  | add p q hp hq =>
    have hfold : ∀ y : F, (fold γ (p + q)).eval y =
        (fold γ p).eval y + (fold γ q).eval y := by
      intro y
      have hcoeff : fold γ (p + q) = fold γ p + fold γ q := by
        ext i
        simp [fold_coeff]
        ring
      simp [hcoeff]
    simp only [eval_add, hfold]
    linear_combination hp + hq
  | monomial n a =>
    have hfold : fold γ (monomial n a) =
        if n % 2 = 0 then monomial (n / 2) a else γ • monomial (n / 2) a := by
      ext i
      rcases Nat.even_or_odd n with he | ho
      · obtain ⟨t, ht⟩ := he
        have hn2 : n % 2 = 0 := by omega
        have hnd : n / 2 = t := by omega
        simp only [fold_coeff, hn2, if_true, coeff_monomial, hnd]
        by_cases hit : t = i
        · have h1 : n = 2 * i := by omega
          have h2 : n ≠ 2 * i + 1 := by omega
          rw [if_pos h1, if_neg h2, if_pos hit]
          ring
        · have h1 : n ≠ 2 * i := by omega
          have h2 : n ≠ 2 * i + 1 := by omega
          rw [if_neg h1, if_neg h2, if_neg hit]
          ring
      · obtain ⟨t, ht⟩ := ho
        have hn2 : n % 2 ≠ 0 := by omega
        have hnd : n / 2 = t := by omega
        simp only [fold_coeff, hn2, if_false, coeff_smul, coeff_monomial, hnd,
          smul_eq_mul]
        by_cases hit : t = i
        · have h1 : n ≠ 2 * i := by omega
          have h2 : n = 2 * i + 1 := by omega
          rw [if_neg h1, if_pos h2, if_pos hit]
          ring
        · have h1 : n ≠ 2 * i := by omega
          have h2 : n ≠ 2 * i + 1 := by omega
          rw [if_neg h1, if_neg h2, if_neg hit]
          ring
    rcases Nat.even_or_odd n with he | ho
    · obtain ⟨t, ht⟩ := he
      have hn2 : n % 2 = 0 := by omega
      have hnd : n / 2 = t := by omega
      rw [hfold]
      simp only [hn2, if_true, hnd, eval_monomial]
      have hx : (-x) ^ n = x ^ n := by
        rw [neg_pow, ht]
        simp
      have hsq : (x ^ 2) ^ t = x ^ n := by
        rw [← pow_mul, ht]
        ring_nf
      rw [hx, hsq]
      ring
    · obtain ⟨t, ht⟩ := ho
      have hn2 : n % 2 ≠ 0 := by omega
      have hnd : n / 2 = t := by omega
      rw [hfold]
      simp only [hn2, if_false, hnd, eval_smul, eval_monomial, smul_eq_mul]
      have hx : (-x) ^ n = -(x ^ n) := by
        rw [ht, neg_pow]
        simp [pow_succ, pow_mul]
      have hsq : x * (x ^ 2) ^ t = x ^ n := by
        rw [← pow_mul, ht]
        ring
      rw [hx, ← hsq]
      ring

lemma fold_natDegree_le (γ : F) (P : F[X]) :
    (fold γ P).natDegree ≤ P.natDegree / 2 := by
  refine natDegree_le_iff_coeff_eq_zero.mpr fun i hi => ?_
  have h1 : P.natDegree < 2 * i := by omega
  rw [fold_coeff, P.coeff_eq_zero_of_natDegree_lt h1,
      P.coeff_eq_zero_of_natDegree_lt (by omega)]
  ring

/-- **Depth collapse.** For `4 ∣ m` and any tail `T` of degree `< m`, the
twice-folded polynomial of `X^m + T` differs across any two challenge pairs
by a polynomial of degree `< m/4`: all challenge dependence has dropped
below the level-2 code degree.  (The leading term folds to `X^(m/4)`
challenge-independently; every other monomial lands at degree `≤ (m-1)/4 <
m/4`.)  Hence the twice-folded distance to any code containing the
degree-`< m/4` polynomials is the same for every `(γ₁, γ₂)`. -/
theorem depth_collapse (m : ℕ) (hm : 4 ∣ m) (T : F[X]) (hT : T.natDegree < m)
    (γ₁ γ₂ δ₁ δ₂ : F) :
    (fold γ₂ (fold γ₁ (X ^ m + T)) - fold δ₂ (fold δ₁ (X ^ m + T))).degree <
      (m / 4 : ℕ) := by
  refine degree_lt_iff_coeff_zero _ _ |>.mpr fun i hi => ?_
  have hi' : m / 4 ≤ i := by exact_mod_cast Nat.cast_le.mp hi
  obtain ⟨q, hq⟩ := hm
  -- coefficient of the double fold at i, expanded twice
  have key : ∀ γ δ : F, (fold δ (fold γ (X ^ m + T))).coeff i =
      (X ^ m + T : F[X]).coeff (4 * i) + γ * (X ^ m + T : F[X]).coeff (4 * i + 1)
      + δ * ((X ^ m + T : F[X]).coeff (4 * i + 2)
        + γ * (X ^ m + T : F[X]).coeff (4 * i + 3)) := by
    intro γ δ
    rw [fold_coeff, fold_coeff, fold_coeff]
    ring_nf
  -- T contributes nothing at indices ≥ 4i ≥ m
  have hTz : ∀ j, 4 * i ≤ j → (T : F[X]).coeff j = 0 := fun j hj =>
    T.coeff_eq_zero_of_natDegree_lt (by omega)
  -- X^m contributes only at 4i = m, identically for both challenge pairs
  have hXz : ∀ j, ((X : F[X]) ^ m).coeff j = if j = m then 1 else 0 :=
    fun j => coeff_X_pow m j
  rw [coeff_sub, key γ₁ γ₂, key δ₁ δ₂]
  simp only [coeff_add, hTz (4 * i) (le_refl _), hTz (4 * i + 1) (by omega),
    hTz (4 * i + 2) (by omega), hTz (4 * i + 3) (by omega),
    hXz (4 * i), hXz (4 * i + 1), hXz (4 * i + 2), hXz (4 * i + 3)]
  have h1 : 4 * i + 1 ≠ m := by omega
  have h2 : 4 * i + 2 ≠ m := by omega
  have h3 : 4 * i + 3 ≠ m := by omega
  simp only [if_neg h1, if_neg h2, if_neg h3]
  ring

end Proxigap
