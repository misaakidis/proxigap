/-
# Proxigap.Domain.Locator — a syndrome fibre is a coset of the Reed–Solomon code

`notes/THE_MECHANISM.md`, in one sentence:

> Fixing the syndrome fixes the first `w` power sums, hence (Newton) the top
> `w` coefficients of the locator `σ_M`.  **A fibre is the set of monic
> degree-`m` polynomials with prescribed top `w` coefficients that split
> completely over `μ_n`** — a linear family of dimension `m − w = k` meeting
> the totally-split locus.

This module proves that, as an iff:

```text
    E_w(M) = E_w(M')   ⟺   deg(σ_M − σ_{M'}) < k ,     |M| = |M'| = k + w
```

so the syndrome fibre over `z` is exactly **one coset of the degree-`<k`
polynomials** — one coset of `RS_k` — inside the monic degree-`m` polynomials,
intersected with the completely-split-over-`μ_n` locus.  The "forced vs
accidental" dichotomy is then literally a statement about how a `k`-dimensional
affine family meets an arithmetic locus: forced membership is a product of
binomials `X^{d₀} − c` (`Proxigap.Domain.Vanishing`), everything else is an
accident.

**This is the closest the formalization gets to the 680 list-decoding
challenge, and it is not all the way there.**  `objects.md` calls `Λ_max` a
"reparameterization of the list face [exact]" via "the interpolation/Prony
bijection"; that bijection relates *splitting of locators* to *agreement of
values* and is proved nowhere — see `G-DICT` in `Proxigap/Domain/GAPS.md`.
What is established here is the locator half, which is the half the corpus
actually argues.

Two ingredients, one of which is new:

* `esymm_eq_of_psum_eq_le` (`Proxigap/PowerSumRigidity.lean`) — `p ⇒ e`,
  needs `1,…,w` invertible.
* `psum_eq_of_esymm_eq` (here) — `e ⇒ p`, **unconditional**.  The corpus
  states this asymmetry (`notes/core_object.md`: "the `e ⇒ p` direction is
  unconditional") but it had no proof; this is it, by isolating the `a = 0`
  term of Newton's identity, where the coefficient is `e₀ = 1` and no division
  occurs.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Basic
import Proxigap.Locator
import Proxigap.PowerSumRigidity

namespace Proxigap.Domain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. `e ⇒ p` is unconditional -/

omit [DecidableEq F] in
/-- **The unconditional half of Newton–Girard.**  If two families agree in
their elementary symmetric functions up to order `w`, they agree in their
power sums up to order `w`.

No characteristic hypothesis: isolating the `a = 0` term of
`Proxigap.newton_multiset` puts `psum k` alone against `e₀ = 1`, so the
inversion never divides.  (The reverse direction, `psum_determines_esymm`,
divides by `k` and genuinely needs `char = 0` or `char > w`.) -/
theorem psum_eq_of_esymm_eq {σa σb : Type*} [Fintype σa] [Fintype σb] {w : ℕ}
    (fa : σa → F) (fb : σb → F)
    (hesymm : ∀ j, j ≤ w →
      (Multiset.map fa univ.val).esymm j = (Multiset.map fb univ.val).esymm j) :
    ∀ k, 1 ≤ k → k ≤ w → (∑ i, (fa i) ^ k) = ∑ i, (fb i) ^ k := by
  classical
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro hk1 hkw
    set A := (antidiagonal k).filter (fun a => a.1 < k) with hA
    have hmem : ((0 : ℕ), k) ∈ A := by
      rw [hA, Finset.mem_filter, Finset.mem_antidiagonal]
      exact ⟨by omega, by omega⟩
    -- the two Newton identities have equal left-hand sides
    have hlhs : (k : F) * (Multiset.map fa univ.val).esymm k
        = (k : F) * (Multiset.map fb univ.val).esymm k := by
      rw [hesymm k hkw]
    rw [Proxigap.newton_multiset fa k, Proxigap.newton_multiset fb k] at hlhs
    have hsign : ((-1 : F)) ^ (k + 1) ≠ 0 := pow_ne_zero _ (by norm_num)
    have hsums : (∑ a ∈ A, (-1 : F) ^ a.1 * (Multiset.map fa univ.val).esymm a.1
            * (∑ i, (fa i) ^ a.2))
        = ∑ a ∈ A, (-1 : F) ^ a.1 * (Multiset.map fb univ.val).esymm a.1
            * (∑ i, (fb i) ^ a.2) := by
      rw [hA]; exact mul_left_cancel₀ hsign hlhs
    -- split off the `a = (0, k)` term, whose coefficient is `e₀ = 1`
    have hsplitA := (Finset.add_sum_erase A
      (fun a => (-1 : F) ^ a.1 * (Multiset.map fa univ.val).esymm a.1
        * (∑ i, (fa i) ^ a.2)) hmem).symm
    have hsplitB := (Finset.add_sum_erase A
      (fun a => (-1 : F) ^ a.1 * (Multiset.map fb univ.val).esymm a.1
        * (∑ i, (fb i) ^ a.2)) hmem).symm
    rw [hsplitA, hsplitB] at hsums
    -- the erased sums agree termwise
    have hrest : (∑ a ∈ A.erase (0, k), (-1 : F) ^ a.1 * (Multiset.map fa univ.val).esymm a.1
            * (∑ i, (fa i) ^ a.2))
        = ∑ a ∈ A.erase (0, k), (-1 : F) ^ a.1 * (Multiset.map fb univ.val).esymm a.1
            * (∑ i, (fb i) ^ a.2) := by
      refine Finset.sum_congr rfl fun a ha => ?_
      have hne : a ≠ (0, k) := (Finset.mem_erase.mp ha).1
      have haA : a ∈ A := (Finset.mem_erase.mp ha).2
      rw [hA, Finset.mem_filter, Finset.mem_antidiagonal] at haA
      have ha1 : 1 ≤ a.1 := by
        rcases Nat.eq_zero_or_pos a.1 with h0 | h
        · exact absurd (Prod.ext h0 (by omega)) hne
        · exact h
      rw [hesymm a.1 (by omega), ih a.2 (by omega) (by omega) (by omega)]
    rw [hrest] at hsums
    have hcancel := add_right_cancel hsums
    simpa [Multiset.esymm, Multiset.powersetCard_zero_left] using hcancel

/-! ## 2. The subtype dictionary -/

omit [Field F] [DecidableEq F] in
private theorem multiset_map_val (M : Finset F) :
    Multiset.map (fun x : {x // x ∈ M} => (x : F)) univ.val = M.val := by
  simp only [Finset.univ_eq_attach, Finset.attach_val]
  exact Multiset.attach_map_val M.val

omit [DecidableEq F] in
private theorem sum_attach_pow (M : Finset F) (k : ℕ) :
    (∑ i : {x // x ∈ M}, (i : F) ^ k) = psum M k := by
  simp only [Finset.univ_eq_attach]
  rw [Finset.sum_attach M (fun x => x ^ k)]
  rfl

omit [DecidableEq F] in
/-- Equal syndromes give equal elementary symmetric functions (needs the
Newton characteristic hypothesis). -/
theorem esymm_eq_of_Ew_eq {w : ℕ} {M M' : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (h : Rigidity.Ew w M = Rigidity.Ew w M') :
    ∀ j, j ≤ w → M.val.esymm j = M'.val.esymm j := by
  have hp : ∀ j, 1 ≤ j → j ≤ w →
      (∑ i : {x // x ∈ M}, (i : F) ^ j) = ∑ i : {x // x ∈ M'}, (i : F) ^ j := by
    intro j h1 h2
    rw [sum_attach_pow, sum_attach_pow]
    exact (Ew_eq_iff M M').mp h j h1 h2
  have := Proxigap.esymm_eq_of_psum_eq_le (w := w)
    (fun x : {x // x ∈ M} => (x : F)) (fun x : {x // x ∈ M'} => (x : F)) hchar hp
  intro j hj
  have hj' := this j hj
  rwa [multiset_map_val, multiset_map_val] at hj'

omit [DecidableEq F] in
/-- Equal elementary symmetric functions give equal syndromes
(unconditional). -/
theorem Ew_eq_of_esymm_eq {w : ℕ} {M M' : Finset F}
    (h : ∀ j, j ≤ w → M.val.esymm j = M'.val.esymm j) :
    Rigidity.Ew w M = Rigidity.Ew w M' := by
  refine (Ew_eq_iff M M').mpr fun r h1 h2 => ?_
  have h' : ∀ j, j ≤ w →
      (Multiset.map (fun x : {x // x ∈ M} => (x : F)) univ.val).esymm j
        = (Multiset.map (fun x : {x // x ∈ M'} => (x : F)) univ.val).esymm j := by
    intro j hj; rw [multiset_map_val, multiset_map_val]; exact h j hj
  have := psum_eq_of_esymm_eq (w := w)
    (fun x : {x // x ∈ M} => (x : F)) (fun x : {x // x ∈ M'} => (x : F)) h' r h1 h2
  rwa [sum_attach_pow, sum_attach_pow] at this

/-! ## 3. Locator coefficients -/

omit [DecidableEq F] in
/-- The locator is `∏_{a ∈ M} (X − a)` as a multiset product. -/
theorem locator_eq_multiset_prod (M : Finset F) :
    Proxigap.locator M = (M.val.map fun t => X - C t).prod := rfl

omit [DecidableEq F] in
@[simp] theorem natDegree_locator (M : Finset F) :
    (Proxigap.locator M).natDegree = M.card := by
  rw [locator_eq_multiset_prod, Polynomial.natDegree_multiset_prod_X_sub_C_eq_card]
  rfl

omit [DecidableEq F] in
/-- **The locator's coefficients are the elementary symmetric functions.** -/
theorem coeff_locator {M : Finset F} {i : ℕ} (hi : i ≤ M.card) :
    (Proxigap.locator M).coeff i = (-1) ^ (M.card - i) * M.val.esymm (M.card - i) := by
  rw [locator_eq_multiset_prod]
  have hcard : Multiset.card M.val = M.card := rfl
  have h := Multiset.prod_X_sub_C_coeff M.val (k := i) (by rw [hcard]; exact hi)
  rwa [hcard] at h

/-! ## 4. The bridge -/

omit [DecidableEq F] in
/-- **A syndrome fibre is a coset of `RS_k` in locator space.**

For `m`-subsets `M, M'` of a common size `m = k + w`,

```text
      E_w(M) = E_w(M')   ⟺   deg(σ_M − σ_{M'}) < k .
```

Left to right is Newton inversion (needs `1,…,w` invertible); right to left is
unconditional.  This is `notes/THE_MECHANISM.md` as a theorem: the fibre is the
intersection of a `k`-dimensional affine family of monic degree-`m`
polynomials with the completely-split-over-`μ_n` locus. -/
theorem Ew_eq_iff_degree_sub_lt {k w : ℕ} {M M' : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (hM : M.card = k + w) (hM' : M'.card = k + w) :
    Rigidity.Ew w M = Rigidity.Ew w M'
      ↔ (Proxigap.locator M - Proxigap.locator M').degree < (k : WithBot ℕ) := by
  constructor
  · intro h
    have hes := esymm_eq_of_Ew_eq hchar h
    refine (Polynomial.degree_lt_iff_coeff_zero _ _).mpr fun i hi => ?_
    have hik : k ≤ i := by exact_mod_cast hi
    rw [Polynomial.coeff_sub, sub_eq_zero]
    rcases Nat.lt_or_ge (k + w) i with hgt | hle
    · rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [natDegree_locator, hM]; omega),
        Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [natDegree_locator, hM']; omega)]
    · rw [coeff_locator (by omega), coeff_locator (by omega), hM, hM']
      rw [hes (k + w - i) (by omega)]
  · intro h
    refine Ew_eq_of_esymm_eq (fun j hj => ?_)
    have hcoeff : (Proxigap.locator M - Proxigap.locator M').coeff (k + w - j) = 0 := by
      refine (Polynomial.degree_lt_iff_coeff_zero _ _).mp h _ ?_
      exact_mod_cast Nat.le_sub_of_add_le (by omega)
    rw [Polynomial.coeff_sub, sub_eq_zero, coeff_locator (by omega),
      coeff_locator (by omega), hM, hM'] at hcoeff
    have hj' : k + w - (k + w - j) = j := by omega
    rw [hj'] at hcoeff
    exact mul_left_cancel₀ (pow_ne_zero _ (by norm_num : (-1 : F) ≠ 0)) hcoeff

end Proxigap.Domain
