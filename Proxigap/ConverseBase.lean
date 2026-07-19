/-
Proxigap: Lam–Leung at the prime 2 — the base lemma of the converse.

`notes/converse_condensate_2power.md` proves the converse of `Condensate.lean`'s
half (a): on `s = 2^v`, `p_1 = … = p_w = 0` forces μ_d-invariance with `d` the
least power of 2 exceeding `w`.  That proof rests on one classical input, and
**this module is that input**:

> For `s = 2^v` and `c : ℕ → ℤ`,
> `∑_{k<s} c_k ζ^k = 0  ↔  c_k = c_{k+s/2}` for all `k < s/2`.

Equivalently (`neg_mem_of_sum_eq_zero`, the form the induction consumes): a set
of `s`-th roots of unity summing to zero is stable under negation.

This is the **single-prime** case of Lam–Leung.  The proof is elementary given
cyclotomic irreducibility: `ζ^(s/2) = -1` folds the sum onto `ζ^0,…,ζ^(s/2−1)`,
and a shorter-than-minimal-degree combination of powers must vanish coefficient-
wise.  The hard multi-prime theory (Lam–Leung proper, Conway–Jones) is **not**
used — that is exactly the dividend of a 2-power domain.

Mathlib has no Lam–Leung and no theory of vanishing sums of roots of unity
(confirmed by search), so this is built from `cyclotomic_eq_minpoly_rat`,
`degree_cyclotomic` and `minpoly.dvd`.

**Scope.**  This is the base lemma only.  The induction on fold depth that turns
it into the converse is *not* formalized here; see the note.  Standard axioms.
Targeted imports (this repo OOMs on `import Mathlib`).  Not root-wired.
-/
import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.Data.Nat.Totient

namespace Proxigap.Converse

open Polynomial Finset

variable {K : Type*} [Field K] [CharZero K]

/-- For `ζ` a primitive `2^(v+1)`-th root of unity, `ζ^(2^v) = -1`. -/
theorem pow_eq_neg_one {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1))) :
    ζ ^ (2 ^ v) = -1 :=
  (hζ.pow (by positivity) (by rw [pow_succ])).eq_neg_one_of_two_right

/-- The minimal polynomial of a primitive `2^(v+1)`-th root has degree `2^v = φ(2^(v+1))`. -/
theorem natDegree_minpoly {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1))) :
    (minpoly ℚ ζ).natDegree = 2 ^ v := by
  rw [← cyclotomic_eq_minpoly_rat hζ (by positivity), natDegree_cyclotomic,
    Nat.totient_prime_pow Nat.prime_two (Nat.succ_pos v)]
  simp

/-- **Short combinations are trivial.**  A vanishing combination of `ζ^0, …, ζ^(2^v−1)`
with rational (here integer) coefficients has all coefficients zero, because its
length is below the degree of the minimal polynomial. -/
theorem coeff_eq_zero_of_sum_eq_zero {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1)))
    (a : ℕ → ℤ) (h : ∑ k ∈ range (2 ^ v), (a k : K) * ζ ^ k = 0) :
    ∀ k < 2 ^ v, a k = 0 := by
  set P : ℚ[X] := ∑ k ∈ range (2 ^ v), C ((a k : ℚ)) * X ^ k with hP
  have haev : aeval ζ P = 0 := by
    rw [hP, map_sum]
    simpa using h
  have hdvd : minpoly ℚ ζ ∣ P := minpoly.dvd ℚ ζ haev
  have hdegP : P.degree < ((2 ^ v : ℕ) : WithBot ℕ) := by
    rw [hP]
    refine lt_of_le_of_lt (degree_sum_le _ _) ?_
    refine (Finset.sup_lt_iff (by exact_mod_cast WithBot.bot_lt_coe _)).mpr ?_
    intro k hk
    refine lt_of_le_of_lt (degree_C_mul_X_pow_le _ _) ?_
    exact_mod_cast mem_range.mp hk
  have hdegM : (minpoly ℚ ζ).degree = ((2 ^ v : ℕ) : WithBot ℕ) := by
    rw [← cyclotomic_eq_minpoly_rat hζ (by positivity), degree_cyclotomic,
      Nat.totient_prime_pow Nat.prime_two (Nat.succ_pos v)]
    simp
  have hPzero : P = 0 :=
    eq_zero_of_dvd_of_degree_lt hdvd (by rw [hdegM]; exact hdegP)
  intro k hk
  have : P.coeff k = (a k : ℚ) := by
    rw [hP, finsetSum_coeff]
    simp [coeff_X_pow, mem_range.mpr hk]
  rw [hPzero, coeff_zero] at this
  exact_mod_cast this.symm

/-- **Base lemma (Lam–Leung at the prime 2).**  A combination of `2^(v+1)`-th roots of
unity vanishes exactly when its coefficient vector is invariant under the half-shift. -/
theorem vanishing_iff {v : ℕ} {ζ : K} (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1))) (c : ℕ → ℤ) :
    ∑ k ∈ range (2 ^ (v + 1)), (c k : K) * ζ ^ k = 0 ↔ ∀ k < 2 ^ v, c k = c (k + 2 ^ v) := by
  have hsplit : ∑ k ∈ range (2 ^ (v + 1)), (c k : K) * ζ ^ k
      = ∑ k ∈ range (2 ^ v), ((c k : K) - (c (k + 2 ^ v) : K)) * ζ ^ k := by
    have h2 : 2 ^ (v + 1) = 2 ^ v + 2 ^ v := by ring
    rw [h2, Finset.sum_range_add]
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k hk => ?_
    have : ζ ^ (2 ^ v + k) = -ζ ^ k := by
      rw [pow_add, pow_eq_neg_one hζ, neg_one_mul]
    rw [this, add_comm k (2 ^ v)]
    ring
  rw [hsplit]
  constructor
  · intro h k hk
    have := coeff_eq_zero_of_sum_eq_zero hζ (fun k => c k - c (k + 2 ^ v)) (by
      simpa using h) k hk
    omega
  · intro h
    refine Finset.sum_eq_zero fun k hk => ?_
    rw [h k (mem_range.mp hk)]
    ring



section Mul
variable {v : ℕ} {ζ : K}

/-- **Base lemma, multiplicative form.**  A set of `2^(v+1)`-th roots of unity whose
elements sum to zero is stable under negation.  This is the form the induction of
`notes/converse_condensate_2power.md` consumes. -/
theorem neg_mem_of_sum_eq_zero (hζ : IsPrimitiveRoot ζ (2 ^ (v + 1)))
    {M : Finset K} (hM : ∀ a ∈ M, a ^ (2 ^ (v + 1)) = 1) (h : ∑ a ∈ M, a = 0) :
    ∀ a ∈ M, -a ∈ M := by
  classical
  set s := 2 ^ (v + 1) with hs
  set c : ℕ → ℤ := fun k => if ζ ^ k ∈ M then 1 else 0 with hc
  set T := (range s).filter (fun k => ζ ^ k ∈ M) with hT
  have hinj : ∀ x ∈ range s, ∀ y ∈ range s, ζ ^ x = ζ ^ y → x = y := by
    intro x hx y hy hxy
    exact hζ.pow_inj (mem_range.mp hx) (mem_range.mp hy) hxy
  have himg : T.image (fun k => ζ ^ k) = M := by
    ext a
    simp only [mem_image, hT, mem_filter, mem_range]
    constructor
    · rintro ⟨k, ⟨-, hk⟩, rfl⟩; exact hk
    · intro ha
      obtain ⟨m, hm, rfl⟩ := hζ.eq_pow_of_pow_eq_one (hM a ha)
      exact ⟨m, ⟨hm, ha⟩, rfl⟩
  have hsum : ∑ k ∈ range s, (c k : K) * ζ ^ k = ∑ a ∈ M, a := by
    rw [← himg, Finset.sum_image (fun x hx y hy => hinj x (mem_filter.mp hx).1 y
      (mem_filter.mp hy).1)]
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun k _ => ?_
    by_cases hk : ζ ^ k ∈ M <;> simp [hc, hk]
  have hper := (vanishing_iff hζ c).mp (by rw [hsum]; exact h)
  intro a ha
  obtain ⟨m, hm, rfl⟩ := hζ.eq_pow_of_pow_eq_one (hM a ha)
  have hneg : ζ ^ (2 ^ v) = -1 := pow_eq_neg_one hζ
  rcases lt_or_ge m (2 ^ v) with hlt | hge
  · have h1 : c m = 1 := by simp [hc, ha]
    have h2 : c (m + 2 ^ v) = 1 := by rw [← hper m hlt]; exact h1
    have : ζ ^ (m + 2 ^ v) ∈ M := by
      by_contra hcon; simp [hc, hcon] at h2
    rwa [pow_add, hneg, mul_neg_one] at this
  · obtain ⟨m', rfl⟩ : ∃ m', m = m' + 2 ^ v := ⟨m - 2 ^ v, by omega⟩
    have hm' : m' < 2 ^ v := by
      rw [hs] at hm; rw [pow_succ] at hm; omega
    have h2 : c (m' + 2 ^ v) = 1 := by simp [hc, ha]
    have h1 : c m' = 1 := by rw [hper m' hm']; exact h2
    have hmem : ζ ^ m' ∈ M := by by_contra hcon; simp [hc, hcon] at h1
    rwa [pow_add, hneg, mul_neg_one, neg_neg]

end Mul

end Proxigap.Converse
