/-
Proxigap: general-`w` diagonal-exactness — "`w` power sums determine `w` points."

`Proxigap/DiagonalEnergy.lean` machine-checks the `w = 2` arithmetic input of the
tilted-Halász fixed-`w` list bound (`notes/halasz_w2_proof.md`,
`kernel_synthesis.md §"fixed w is now closed"`): matching the first two power sums
of two pairs forces the multisets to agree (`R₂ = 2s²−s`, no accidental excess).
The fixed-`w` closure is stated to be **`w`-uniform**, driven by the diagonal-exact
top energy `R_w`: `w` power sums determine `w` points.

This module proves that general-`w` heart.  For a field where `1,…,w` are
invertible (characteristic `0` or `> w`), if two `w`-point families `fa, fb` have
equal power sums `∑ᵢ (fa i)ᵏ = ∑ᵢ (fb i)ᵏ` for every `1 ≤ k ≤ w`, then they are
equal as multisets (`psum_determines_multiset`).  Hence the only `2w`-tuples of
`μ_s` matching in the first `w` power sums are the diagonal (permutation) ones —
the diagonal-exactness `R_w = #{permutation pairs}` with no anomalous additive
structure, the load-bearing input of the fixed-`w` bound at every `w`.

Route: evaluate mathlib's Newton identity `MvPolynomial.mul_esymm_eq_sum` at the
concrete points (`newton_multiset`), invert it by strong induction to get equal
elementary symmetric functions (`psum_determines_esymm`), then Vieta
(`Multiset.prod_X_sub_C_coeff`) + `roots_multiset_prod_X_sub_C` turn equal
`esymm` into equal `∏(X − aᵢ)` into equal root multisets.

Standard axioms only.  Leaf module (Newton + Vieta imports only); root-wired via
`Proxigap.lean`, alongside — and independently of — `Proxigap.NewtonBridge`.
-/
import Mathlib.RingTheory.MvPolynomial.Symmetric.NewtonIdentities
import Mathlib.RingTheory.Polynomial.Vieta
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Roots

namespace Proxigap

open Finset MvPolynomial

variable {F : Type*} [Field F]

/-- Evaluating the power-sum `MvPolynomial` at concrete points is the concrete
power sum `∑ᵢ (f i)ᵏ`.

Named `aeval_psum_field` (not `aeval_psum`) because `Proxigap.aeval_psum` is
already taken by the ℂ-specific helper in `Proxigap.NewtonBridge` (the interior
bound's Newton chain); reusing that name would be a duplicate declaration once
both modules are imported together, as the root does today.  This general-field
version subsumes the ℂ one; they are kept separate only so that `NewtonBridge`
(and hence `InteriorBound`) need not pull in the Vieta/`Polynomial.Roots`
imports, per the targeted-import build discipline. -/
theorem aeval_psum_field {σ : Type*} [Fintype σ] (f : σ → F) (i : ℕ) :
    (aeval f) (psum σ F i) = ∑ a, (f a) ^ i := by
  simp only [MvPolynomial.psum, map_sum, map_pow, aeval_X]

/-- **Newton's identity at concrete points.**  Evaluating
`MvPolynomial.mul_esymm_eq_sum` at a point family `f : σ → F` relates the
`Multiset.esymm` of the point multiset to its concrete power sums. -/
theorem newton_multiset {σ : Type*} [Fintype σ] (f : σ → F) (k : ℕ) :
    (k : F) * (Multiset.map f univ.val).esymm k
      = (-1) ^ (k + 1) * ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
          (-1) ^ a.1 * (Multiset.map f univ.val).esymm a.1 * (∑ i, (f i) ^ a.2) := by
  have h := congrArg (fun p => (aeval f) p) (MvPolynomial.mul_esymm_eq_sum σ F k)
  simpa only [map_mul, map_natCast, map_pow, map_neg, map_one, map_sum,
    MvPolynomial.aeval_esymm_eq_multiset_esymm, aeval_psum_field] using h

/-- **`w` power sums determine the elementary symmetric functions.**  If `1,…,w`
are invertible in `F` and two `w`-point families have equal power sums up to order
`w`, then all their `Multiset.esymm` agree. -/
theorem psum_determines_esymm {σa σb : Type*} [Fintype σa] [Fintype σb] {w : ℕ}
    (hwa : Fintype.card σa = w) (hwb : Fintype.card σb = w)
    (fa : σa → F) (fb : σb → F)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hpsum : ∀ k : ℕ, 1 ≤ k → k ≤ w → (∑ i, (fa i) ^ k) = ∑ i, (fb i) ^ k) :
    ∀ k, (Multiset.map fa univ.val).esymm k = (Multiset.map fb univ.val).esymm k := by
  classical
  have hcard : Multiset.card (Multiset.map fa (univ : Finset σa).val) = w := by
    rw [Multiset.card_map]; exact hwa
  have hcardb : Multiset.card (Multiset.map fb (univ : Finset σb).val) = w := by
    rw [Multiset.card_map]; exact hwb
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    rcases Nat.lt_or_ge k 1 with hk0 | hk1
    · -- k = 0 : esymm _ 0 = 1
      have : k = 0 := by omega
      subst this
      simp [Multiset.esymm, Multiset.powersetCard_zero_left]
    · rcases Nat.lt_or_ge k (w + 1) with hkw | hkw
      · -- 1 ≤ k ≤ w : invert Newton
        have hkw' : k ≤ w := by omega
        have hrhs : (∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
              (-1 : F) ^ a.1 * (Multiset.map fa univ.val).esymm a.1 * (∑ i, (fa i) ^ a.2))
            = ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
              (-1 : F) ^ a.1 * (Multiset.map fb univ.val).esymm a.1 * (∑ i, (fb i) ^ a.2) := by
          refine Finset.sum_congr rfl (fun a ha => ?_)
          simp only [mem_filter, Finset.mem_antidiagonal] at ha
          obtain ⟨hsum, hlt⟩ := ha
          rw [ih a.1 hlt, hpsum a.2 (by omega) (by omega)]
        have hmul : (k : F) * (Multiset.map fa univ.val).esymm k
            = (k : F) * (Multiset.map fb univ.val).esymm k := by
          rw [newton_multiset fa k, newton_multiset fb k, hrhs]
        exact mul_left_cancel₀ (hchar k hk1 hkw') hmul
      · -- k > w : both esymm vanish (powersetCard empty)
        have hka : Multiset.card (Multiset.map fa univ.val) < k := by rw [hcard]; omega
        have hkb : Multiset.card (Multiset.map fb univ.val) < k := by rw [hcardb]; omega
        rw [Multiset.esymm, Multiset.powersetCard_eq_empty k hka, Multiset.map_zero,
          Multiset.sum_zero, Multiset.esymm, Multiset.powersetCard_eq_empty k hkb,
          Multiset.map_zero, Multiset.sum_zero]

/-- **Bounded `psum ⟹ esymm` (no cardinality constraint).**  If `1,…,w` are
invertible and two families have equal power sums up to order `w`, their elementary
symmetric functions agree up to order `w`.  Unlike `psum_determines_esymm` this
needs **no** `card = w` hypothesis (it stops at `k ≤ w`), so it applies to
`m`-subsets of any size — the char-dependent half of the Newton–Girard equivalence
`(p₁,…,p_w) ↔ (e₁,…,e_w)`. -/
theorem esymm_eq_of_psum_eq_le {σa σb : Type*} [Fintype σa] [Fintype σb] {w : ℕ}
    (fa : σa → F) (fb : σb → F)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hpsum : ∀ k : ℕ, 1 ≤ k → k ≤ w → (∑ i, (fa i) ^ k) = ∑ i, (fb i) ^ k) :
    ∀ k, k ≤ w →
      (Multiset.map fa univ.val).esymm k = (Multiset.map fb univ.val).esymm k := by
  classical
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro hk
    rcases Nat.lt_or_ge k 1 with hk0 | hk1
    · have : k = 0 := by omega
      subst this
      simp [Multiset.esymm, Multiset.powersetCard_zero_left]
    · have hrhs : (∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            (-1 : F) ^ a.1 * (Multiset.map fa univ.val).esymm a.1 * (∑ i, (fa i) ^ a.2))
          = ∑ a ∈ (antidiagonal k).filter (fun a => a.1 < k),
            (-1 : F) ^ a.1 * (Multiset.map fb univ.val).esymm a.1 * (∑ i, (fb i) ^ a.2) := by
        refine Finset.sum_congr rfl (fun a ha => ?_)
        simp only [mem_filter, Finset.mem_antidiagonal] at ha
        obtain ⟨hsum, hlt⟩ := ha
        rw [ih a.1 hlt (by omega), hpsum a.2 (by omega) (by omega)]
      have hmul : (k : F) * (Multiset.map fa univ.val).esymm k
          = (k : F) * (Multiset.map fb univ.val).esymm k := by
        rw [newton_multiset fa k, newton_multiset fb k, hrhs]
      exact mul_left_cancel₀ (hchar k hk1 hk) hmul

/-- **General-`w` diagonal-exactness: `w` power sums determine `w` points.**  In a
field where `1,…,w` are invertible (char `0` or `> w`), two `w`-point families with
equal power sums `∑ᵢ (fa i)ᵏ = ∑ᵢ (fb i)ᵏ` for all `1 ≤ k ≤ w` are equal as
multisets.  So the `2w`-tuples of any `w`-set matching in the first `w` power sums
are exactly the permutation (diagonal) ones — the diagonal-exact energy `R_w` with
no accidental additive excess, the `w`-uniform arithmetic input of the fixed-`w`
tilted-Halász list bound (`notes/halasz_w2_proof.md §"General w"`). -/
theorem psum_determines_multiset {σa σb : Type*} [Fintype σa] [Fintype σb] {w : ℕ}
    (hwa : Fintype.card σa = w) (hwb : Fintype.card σb = w)
    (fa : σa → F) (fb : σb → F)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hpsum : ∀ k : ℕ, 1 ≤ k → k ≤ w → (∑ i, (fa i) ^ k) = ∑ i, (fb i) ^ k) :
    Multiset.map fa univ.val = Multiset.map fb univ.val := by
  classical
  have hesymm := psum_determines_esymm hwa hwb fa fb hchar hpsum
  have hcard : Multiset.card (Multiset.map fa (univ : Finset σa).val) = w := by
    rw [Multiset.card_map]; exact hwa
  have hcardb : Multiset.card (Multiset.map fb (univ : Finset σb).val) = w := by
    rw [Multiset.card_map]; exact hwb
  -- the two monic products of linear factors are equal, coefficient by coefficient
  have hPeq : (Multiset.map (fun a => Polynomial.X - Polynomial.C a) (Multiset.map fa univ.val)).prod
      = (Multiset.map (fun a => Polynomial.X - Polynomial.C a) (Multiset.map fb univ.val)).prod := by
    apply Polynomial.ext
    intro k
    rcases Nat.lt_or_ge k (w + 1) with hk | hk
    · rw [Multiset.prod_X_sub_C_coeff _ (by rw [hcard]; omega),
        Multiset.prod_X_sub_C_coeff _ (by rw [hcardb]; omega), hcard, hcardb,
        hesymm (w - k)]
    · have hda : (Multiset.map (fun a => Polynomial.X - Polynomial.C a)
          (Multiset.map fa univ.val)).prod.natDegree < k := by
        rw [Polynomial.natDegree_multiset_prod_X_sub_C_eq_card, hcard]; exact hk
      have hdb : (Multiset.map (fun a => Polynomial.X - Polynomial.C a)
          (Multiset.map fb univ.val)).prod.natDegree < k := by
        rw [Polynomial.natDegree_multiset_prod_X_sub_C_eq_card, hcardb]; exact hk
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt hda,
        Polynomial.coeff_eq_zero_of_natDegree_lt hdb]
  have hroots := congrArg Polynomial.roots hPeq
  rwa [Polynomial.roots_multiset_prod_X_sub_C, Polynomial.roots_multiset_prod_X_sub_C] at hroots

end Proxigap
