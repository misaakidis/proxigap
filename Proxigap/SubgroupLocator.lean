/-
Proxigap: the subgroup mechanism for error locators (direction note
`notes/DIRECTION_FIVE_STATEMENTS_20261020.md`, Statement 4, "Subgroup mechanism `[P]`").

Setting: any field `F` containing a primitive `M`-th root of unity `ζ`.  The coset `c·μ_M` of a
nonzero `c` is `{ζ^i c : i < M}`; an error set `T` that is a union of such cosets has a locator in
`F[X^M]`:

* `prod_coset` — one coset: `∏_{i<M} (X − ζ^i c) = X^M − c^M`;
* `locator_cosetUnion` — a disjoint union of cosets (`0 ∉ R`, `c ↦ c^M` injective on the
  representatives `R`): `σ_T = expand M (σ_{T^M})`, the locator of the quotient set
  `T^M = {c^M : c ∈ R}` with `X` replaced by `X^M`;
* `coeff_locator_cosetUnion` — hence `[X^j] σ_T = 0` unless `M ∣ j`, and `[X^{Mm}] σ_T = [X^m] σ_{T^M}`
  (the problem transported to the quotient circle);
* `esymm_cosetUnion_eq_zero` — equivalently `e_j(T) = 0` unless `M ∣ j`.

Standard axioms, no `sorry`.
-/
import Proxigap.Locator
import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.RingTheory.Polynomial.Vieta

namespace Proxigap.SubgroupLocator

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-- The coset `c·μ_M = {ζ^i c : i < M}`. -/
def coset (ζ c : F) (M : ℕ) : Finset F := (range M).image fun i => ζ ^ i * c

omit [DecidableEq F] in
/-- One coset: `∏_{i<M} (X − ζ^i c) = X^M − c^M`. -/
theorem prod_coset {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (hM : 0 < M) (c : F) :
    ∏ i ∈ range M, (X - C (ζ ^ i * c)) = X ^ M - C (c ^ M) := by
  have hmon : (X ^ M - C (c ^ M) : F[X]).Monic := monic_X_pow_sub_C _ hM.ne'
  have hroots : (X ^ M - C (c ^ M) : F[X]).roots =
      (Multiset.range M).map (fun i => ζ ^ i * c) := hζ.nthRoots_eq (α := c) rfl
  have hcard : Multiset.card (X ^ M - C (c ^ M) : F[X]).roots =
      (X ^ M - C (c ^ M) : F[X]).natDegree := by
    rw [hroots, Multiset.card_map, Multiset.card_range, natDegree_X_pow_sub_C]
  have h := prod_multiset_X_sub_C_of_monic_of_roots_card_eq hmon hcard
  rw [hroots, Multiset.map_map] at h
  rw [← h, Finset.prod_eq_multiset_prod, Finset.range_val]
  rfl

omit [DecidableEq F] in
theorem coset_inj {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) {c : F} (hc : c ≠ 0) :
    Set.InjOn (fun i => ζ ^ i * c) (range M : Set ℕ) := by
  intro i hi j hj hij
  exact hζ.pow_inj (by simpa using hi) (by simpa using hj) (mul_right_cancel₀ hc hij)

/-- The locator of one coset. -/
theorem locator_coset {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (hM : 0 < M) {c : F}
    (hc : c ≠ 0) : locator (coset ζ c M) = X ^ M - C (c ^ M) := by
  rw [locator, coset, prod_image (coset_inj hζ hc), prod_coset hζ hM c]

omit [DecidableEq F] in
/-- Every point of the coset `c·μ_M` has `M`-th power `c^M`. -/
theorem pow_eq_of_mem_coset {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) {c y : F}
    [DecidableEq F] (hy : y ∈ coset ζ c M) : y ^ M = c ^ M := by
  obtain ⟨i, -, rfl⟩ := mem_image.mp hy
  rw [mul_pow, ← pow_mul, mul_comm i M, pow_mul, hζ.pow_eq_one, one_pow, one_mul]

/-- Cosets with distinct `M`-th powers of their representatives are disjoint. -/
theorem pairwiseDisjoint_coset {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (R : Finset F)
    (hinj : Set.InjOn (fun c : F => c ^ M) R) :
    Set.PairwiseDisjoint (R : Set F) fun c => coset ζ c M := by
  intro c hc c' hc' hne
  rw [Function.onFun, Finset.disjoint_left]
  intro y hy hy'
  exact hne (hinj hc hc' ((pow_eq_of_mem_coset hζ hy).symm.trans (pow_eq_of_mem_coset hζ hy')))

/-- **The subgroup mechanism.**  The locator of a union of `μ_M`-cosets is a polynomial in `X^M`:
`σ_T = expand M (σ_{T^M})`, where `T^M = {c^M : c ∈ R}` is the quotient set. -/
theorem locator_cosetUnion {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (hM : 0 < M)
    (R : Finset F) (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R) :
    locator (R.biUnion fun c => coset ζ c M) =
      expand F M (locator (R.image fun c => c ^ M)) := by
  rw [locator, prod_biUnion (pairwiseDisjoint_coset hζ R hinj), locator, prod_image hinj,
    map_prod]
  refine prod_congr rfl fun c hc => ?_
  have hc0 : c ≠ 0 := fun h => h0 (h ▸ hc)
  rw [← locator, locator_coset hζ hM hc0, map_sub, expand_X, expand_C]

/-- Coefficients: `[X^j] σ_T = [X^{j/M}] σ_{T^M}` if `M ∣ j`, and `0` otherwise. -/
theorem coeff_locator_cosetUnion {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (hM : 0 < M)
    (R : Finset F) (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R) (j : ℕ) :
    (locator (R.biUnion fun c => coset ζ c M)).coeff j =
      if M ∣ j then (locator (R.image fun c => c ^ M)).coeff (j / M) else 0 := by
  rw [locator_cosetUnion hζ hM R h0 hinj, coeff_expand hM]

/-- `[X^j] σ_T = 0` unless `M ∣ j`. -/
theorem coeff_locator_cosetUnion_eq_zero {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M)
    (hM : 0 < M) (R : Finset F) (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R)
    {j : ℕ} (hj : ¬ M ∣ j) : (locator (R.biUnion fun c => coset ζ c M)).coeff j = 0 := by
  rw [coeff_locator_cosetUnion hζ hM R h0 hinj, if_neg hj]

/-- `[X^{Mm}] σ_T = [X^m] σ_{T^M}`: the quotient circle. -/
theorem coeff_locator_cosetUnion_mul {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M)
    (hM : 0 < M) (R : Finset F) (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R)
    (m : ℕ) : (locator (R.biUnion fun c => coset ζ c M)).coeff (M * m) =
      (locator (R.image fun c => c ^ M)).coeff m := by
  rw [coeff_locator_cosetUnion hζ hM R h0 hinj, if_pos (dvd_mul_right M m),
    Nat.mul_div_cancel_left m hM]

/-- A union of `|R|` disjoint cosets has `M·|R|` points. -/
theorem card_cosetUnion {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (R : Finset F)
    (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R) :
    (R.biUnion fun c => coset ζ c M).card = M * R.card := by
  rw [card_biUnion (pairwiseDisjoint_coset hζ R hinj), mul_comm, ← smul_eq_mul,
    ← sum_const]
  refine sum_congr rfl fun c hc => ?_
  have hc0 : c ≠ 0 := fun h => h0 (h ▸ hc)
  rw [coset, card_image_of_injOn (coset_inj hζ hc0), card_range]

/-- **Elementary symmetric functions of a coset union**: `e_j(T) = 0` unless `M ∣ j`. -/
theorem esymm_cosetUnion_eq_zero {ζ : F} {M : ℕ} (hζ : IsPrimitiveRoot ζ M) (hM : 0 < M)
    (R : Finset F) (h0 : (0 : F) ∉ R) (hinj : Set.InjOn (fun c : F => c ^ M) R)
    {j : ℕ} (hj : ¬ M ∣ j) : (R.biUnion fun c => coset ζ c M).val.esymm j = 0 := by
  set T := R.biUnion fun c => coset ζ c M with hT
  have hcard : T.card = M * R.card := card_cosetUnion hζ R h0 hinj
  by_cases hjt : j ≤ T.card
  · have hk : T.card - j ≤ Multiset.card T.val := by simp
    have hc := Multiset.prod_X_sub_C_coeff T.val hk
    have hsub : Multiset.card T.val - (T.card - j) = j := by
      simp only [Finset.card_val]; omega
    rw [hsub] at hc
    have hloc : (T.val.map fun t => X - C t).prod = locator T := by
      rw [locator, Finset.prod_eq_multiset_prod]
    rw [hloc, hT, coeff_locator_cosetUnion_eq_zero hζ hM R h0 hinj] at hc
    · rcases mul_eq_zero.mp hc.symm with h | h
      · exact absurd h (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))
      · exact h
    · intro hdvd
      apply hj
      have h1 : M ∣ T.card := hcard ▸ dvd_mul_right M R.card
      have h2 := Nat.dvd_sub h1 hdvd
      rwa [Nat.sub_sub_self hjt] at h2
  · rw [not_le] at hjt
    rw [Multiset.esymm, Multiset.powersetCard_eq_empty _ (by simpa using hjt)]
    simp

end Proxigap.SubgroupLocator
