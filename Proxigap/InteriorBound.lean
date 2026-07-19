/-
Proxigap: the interior list bound, end-to-end (Fourier inversion + Newton/Weil).

`majorization.md` derives the prize-half bound

  Λ_max ≤ A + binom(w√p + m − 1, m),   A = C(s,m)/p^w,

by three steps: (i) `Ŝ(ξ) = ∑_{|M|=m} ∏_{a∈M} z_a = e_m(z)` with `z_a = ψ(φ_ξ(a))`
(factorization), (ii) `‖e_m(z)‖ ≤ binom(β+m−1,m)` for `β` a bound on the element
power sums (Newton majorization — already Lean, `powersetCard_prod_norm_le_major`),
and (iii) **Fourier inversion** `X_z ≤ A + max_{ξ≠0}‖Ŝ(ξ)‖`.

This module closes the two documented gaps:

* the **Fourier-inversion step** (iii) — `XPt_le_of_Shat_bound`, proved here from
  additive-character orthogonality on `Fᵂ` (`AddChar.sum_mulShift` coordinatewise),
  giving `X_z ≤ C(s,m)/(#F)^w + B` for any uniform bound `B` on the nonzero
  Fourier coefficients;
* the **factorization** (i) — folded into `interior_fiber_bound`, which discharges
  the `B = major β m` hypothesis via `powersetCard_prod_norm_le_major`.

The result is the interior list bound as a single machine-checked theorem, with
**one named classical input**: the Weil bound `β ≤ w√p` on the element-level
subgroup exponential sums `∑_a ψ(φ_ξ(a))^i` (Weil–Carlitz–Uchiyama; mathlib has
only Gauss sums, so this stays an explicit hypothesis `hWeil`, honestly abstracted
— exactly the boundary between what is proved and what is classical input).

The statement is over an abstract finite domain type `σ` with a point map
`pt : σ → F`; taking `σ = ↥L` (the smooth domain as a type) and `pt = Subtype.val`
recovers the fiber of `Proxigap.Rigidity.Ew` on `L`.

Standard axioms only.  Narrow-import module (`NewtonBridge` + character theory);
**root-wired** via `Proxigap.lean` (line 28).  (The header previously said "not
wired into the root by default"; that was stale.)
-/
import Proxigap.NewtonBridge
import Mathlib.NumberTheory.LegendreSymbol.AddCharacter
import Mathlib.RingTheory.RootsOfUnity.Complex

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {σ : Type*} [Fintype σ] [DecidableEq σ]

/-! ### The list-challenge Fourier objects -/

/-- The pairing `⟨ξ, t⟩ = ∑_j ξ_j t_j` on `Fᵂ`. -/
def pairing {w : ℕ} (ξ t : Fin w → F) : F := ∑ j, ξ j * t j

/-- The element-level phase `φ_ξ(a) = ∑_j ξ_j a^{j+1}`. -/
def phiF {w : ℕ} (ξ : Fin w → F) (a : F) : F := ∑ j : Fin w, ξ j * a ^ ((j : ℕ) + 1)

/-- The truncated power-sum feature map on `σ`-subsets via a point map `pt`:
`E_w(M)_j = ∑_{a∈M} pt(a)^{j+1}`. -/
def EwPt (pt : σ → F) (w : ℕ) (M : Finset σ) : Fin w → F :=
  fun j => ∑ a ∈ M, (pt a) ^ ((j : ℕ) + 1)

/-- The fiber count `X_z = #{ m-subsets M : E_w(M) = z }`. -/
noncomputable def XPt (pt : σ → F) (m w : ℕ) (z : Fin w → F) : ℕ :=
  (((univ : Finset σ).powersetCard m).filter (fun M => EwPt pt w M = z)).card

/-- The list-challenge Fourier coefficient `Ŝ(ξ) = ∑_{|M|=m} ψ(⟨ξ, E_w M⟩)`. -/
noncomputable def Shat (ψ : AddChar F ℂ) (pt : σ → F) (m w : ℕ) (ξ : Fin w → F) : ℂ :=
  ∑ M ∈ (univ : Finset σ).powersetCard m, ψ (pairing ξ (EwPt pt w M))

/-! ### Character helpers -/

omit [Fintype F] [DecidableEq F] in
/-- An additive character turns a `Finset` sum into a product. -/
theorem addChar_sum (ψ : AddChar F ℂ) {ι : Type*} (s : Finset ι) (g : ι → F) :
    ψ (∑ a ∈ s, g a) = ∏ a ∈ s, ψ (g a) := by
  classical
  refine Finset.induction_on s ?_ ?_
  · simp
  · intro a s ha ih
    rw [Finset.sum_insert ha, ψ.map_add_eq_mul, ih, Finset.prod_insert ha]

omit [DecidableEq F] in
/-- Every complex additive-character value on a finite domain has norm one. -/
theorem addChar_norm (ψ : AddChar F ℂ) (x : F) : ‖ψ x‖ = 1 := by
  have hpow : (ψ x) ^ (Fintype.card F) = 1 := by
    rw [← ψ.map_nsmul_eq_pow, card_nsmul_eq_zero, ψ.map_zero_eq_one]
  exact Complex.norm_eq_one_of_pow_eq_one hpow Fintype.card_ne_zero

omit [DecidableEq F] in
/-- Nonvanishing of a complex additive-character value. -/
theorem addChar_ne_zero (ψ : AddChar F ℂ) (x : F) : ψ x ≠ 0 := by
  intro h
  have := addChar_norm ψ x
  rw [h, norm_zero] at this
  exact one_ne_zero this.symm

/-- **Additive-character orthogonality on `Fᵂ`.**  For `ψ` primitive,
`∑_{ξ ∈ Fᵂ} ψ(⟨ξ, t⟩) = (#F)^w` if `t = 0` and `0` otherwise. -/
theorem addChar_orthog {ψ : AddChar F ℂ} (hψ : ψ.IsPrimitive) {w : ℕ} (t : Fin w → F) :
    ∑ ξ : Fin w → F, ψ (pairing ξ t)
      = if t = 0 then (Fintype.card F : ℂ) ^ w else 0 := by
  have h1 : ∀ ξ : Fin w → F, ψ (pairing ξ t) = ∏ j, ψ (ξ j * t j) := by
    intro ξ; rw [pairing, addChar_sum]
  simp_rw [h1]
  have hswap : ∑ ξ : Fin w → F, ∏ j, ψ (ξ j * t j)
      = ∏ j : Fin w, ∑ c : F, ψ (c * t j) := by
    rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
  rw [hswap]
  have h2 : ∀ j : Fin w, (∑ c : F, ψ (c * t j))
      = if t j = 0 then (Fintype.card F : ℂ) else 0 := by
    intro j; rw [AddChar.sum_mulShift (t j) hψ, Nat.cast_ite, Nat.cast_zero]
  simp_rw [h2]
  by_cases ht : t = 0
  · subst ht
    simp
  · rw [if_neg ht]
    obtain ⟨j0, hj0⟩ : ∃ j, t j ≠ 0 := by
      by_contra h
      exact ht (funext fun j => not_not.mp (fun hh => h ⟨j, hh⟩))
    exact Finset.prod_eq_zero (Finset.mem_univ j0) (if_neg hj0)

/-! ### Fourier inversion -/

omit [DecidableEq σ] in
/-- **Fourier inversion for the fiber count.**  Given any uniform bound
`‖Ŝ(ξ)‖ ≤ B` over `ξ ≠ 0`, every fiber obeys
`X_z ≤ C(#σ, m)/(#F)^w + B`. -/
theorem XPt_le_of_Shat_bound {ψ : AddChar F ℂ} (hψ : ψ.IsPrimitive)
    (pt : σ → F) (m w : ℕ) (z : Fin w → F) {B : ℝ} (hB : 0 ≤ B)
    (hS : ∀ ξ : Fin w → F, ξ ≠ 0 → ‖Shat ψ pt m w ξ‖ ≤ B) :
    (XPt pt m w z : ℝ)
      ≤ (((univ : Finset σ).powersetCard m).card : ℝ) / (Fintype.card F : ℝ) ^ w + B := by
  set P := (univ : Finset σ).powersetCard m with hP
  set N := Fintype.card F with hN
  -- The Fourier count identity.
  have hcount : ∑ ξ : Fin w → F, (ψ (pairing ξ z))⁻¹ * Shat ψ pt m w ξ
      = (N : ℂ) ^ w * (XPt pt m w z : ℂ) := by
    unfold Shat
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    have inner : ∀ M ∈ P,
        (∑ ξ : Fin w → F, (ψ (pairing ξ z))⁻¹ * ψ (pairing ξ (EwPt pt w M)))
          = if EwPt pt w M = z then (N : ℂ) ^ w else 0 := by
      intro M _
      have hstep : ∀ ξ : Fin w → F,
          (ψ (pairing ξ z))⁻¹ * ψ (pairing ξ (EwPt pt w M))
            = ψ (pairing ξ (fun j => EwPt pt w M j - z j)) := by
        intro ξ
        have hp : pairing ξ (EwPt pt w M)
            = pairing ξ (fun j => EwPt pt w M j - z j) + pairing ξ z := by
          simp only [pairing]
          rw [← Finset.sum_add_distrib]
          exact Finset.sum_congr rfl (fun j _ => by ring)
        rw [hp, ψ.map_add_eq_mul,
          mul_comm (ψ (pairing ξ (fun j => EwPt pt w M j - z j))) (ψ (pairing ξ z)),
          ← mul_assoc, inv_mul_cancel₀ (addChar_ne_zero ψ _), one_mul]
      simp_rw [hstep]
      rw [addChar_orthog hψ]
      have hz : (fun j => EwPt pt w M j - z j) = 0 ↔ EwPt pt w M = z := by
        constructor
        · intro h; funext j
          have hj := congrFun h j
          simp only [Pi.zero_apply, sub_eq_zero] at hj
          exact hj
        · intro h; funext j
          simp only [Pi.zero_apply]; rw [congrFun h j, sub_self]
      by_cases hEw : EwPt pt w M = z
      · rw [if_pos (hz.mpr hEw), if_pos hEw]
      · rw [if_neg (fun h => hEw (hz.mp h)), if_neg hEw]
    rw [Finset.sum_congr rfl inner, ← Finset.sum_filter, Finset.sum_const,
      nsmul_eq_mul, mul_comm]
    rfl
  -- Norm bound.
  have hle : (N : ℝ) ^ w * (XPt pt m w z : ℝ)
      ≤ ((P.card : ℝ)) + (N : ℝ) ^ w * B := by
    have hnorm : (N : ℝ) ^ w * (XPt pt m w z : ℝ)
        = ‖∑ ξ : Fin w → F, (ψ (pairing ξ z))⁻¹ * Shat ψ pt m w ξ‖ := by
      rw [hcount, norm_mul, norm_pow, Complex.norm_natCast, Complex.norm_natCast]
    rw [hnorm]
    refine (norm_sum_le _ _).trans ?_
    have hterm : ∀ ξ : Fin w → F, ‖(ψ (pairing ξ z))⁻¹ * Shat ψ pt m w ξ‖
        = ‖Shat ψ pt m w ξ‖ := by
      intro ξ; rw [norm_mul, norm_inv, addChar_norm, inv_one, one_mul]
    simp_rw [hterm]
    have h0 : (0 : Fin w → F) ∈ (univ : Finset (Fin w → F)) := mem_univ _
    rw [← Finset.add_sum_erase _ _ h0]
    have hShat0 : ‖Shat ψ pt m w (0 : Fin w → F)‖ = (P.card : ℝ) := by
      have : Shat ψ pt m w (0 : Fin w → F) = (P.card : ℂ) := by
        unfold Shat
        have hz1 : ∀ M ∈ P, ψ (pairing (0 : Fin w → F) (EwPt pt w M)) = 1 := by
          intro M _
          have : pairing (0 : Fin w → F) (EwPt pt w M) = 0 := by
            simp [pairing]
          rw [this, ψ.map_zero_eq_one]
        rw [Finset.sum_congr rfl hz1, Finset.sum_const, nsmul_eq_mul, mul_one]
      rw [this, Complex.norm_natCast]
    rw [hShat0]
    gcongr
    have hcarddom : Fintype.card (Fin w → F) = N ^ w := by
      rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, Fintype.card_fin, hN]
    calc ∑ ξ ∈ (univ : Finset (Fin w → F)).erase 0, ‖Shat ψ pt m w ξ‖
        ≤ ((univ : Finset (Fin w → F)).erase 0).card • B :=
          Finset.sum_le_card_nsmul _ _ _ (fun ξ hξ => hS ξ (Finset.ne_of_mem_erase hξ))
      _ = (((univ : Finset (Fin w → F)).erase 0).card : ℝ) * B := by rw [nsmul_eq_mul]
      _ ≤ ((N : ℝ) ^ w) * B := by
          refine mul_le_mul_of_nonneg_right ?_ hB
          calc (((univ : Finset (Fin w → F)).erase 0).card : ℝ)
              ≤ ((univ : Finset (Fin w → F)).card : ℝ) := by
                exact_mod_cast Finset.card_le_card (Finset.erase_subset _ _)
            _ = (N : ℝ) ^ w := by
                rw [Finset.card_univ, hcarddom]; push_cast; ring
  -- Divide through by (#F)^w.
  have hNpos : (0 : ℝ) < (N : ℝ) ^ w := by
    have : 0 < N := Fintype.card_pos
    positivity
  rw [div_add' _ _ _ (ne_of_gt hNpos), le_div_iff₀ hNpos]
  nlinarith [hle]

/-! ### The interior list bound (end-to-end) -/

omit [DecidableEq σ] in
/-- **Interior list bound** (`majorization.md`, prize-half, machine-checked
modulo the Weil input).  For a primitive additive character `ψ`, a point map
`pt : σ → F`, and a Weil-type bound `β` on the element-level subgroup exponential
sums `∑_a ψ(φ_ξ(a))^i` (uniform over `ξ ≠ 0` and `i ≥ 1`), every fiber of the
truncated power-sum map obeys

  `X_z ≤ C(#σ, m) / (#F)^w + binom(β + m − 1, m)`.

With `#σ = s = |μ_s|`, `#F = p`, and the classical Weil bound `β = w√p` (the one
named input, Weil–Carlitz–Uchiyama, not in mathlib), this is
`Λ_max ≤ A + binom(w√p + m − 1, m)` — polynomial once `s > w√p`. -/
theorem interior_fiber_bound {ψ : AddChar F ℂ} (hψ : ψ.IsPrimitive)
    (pt : σ → F) (m w : ℕ) (z : Fin w → F) {β : ℝ} (hβ : 0 ≤ β)
    (hWeil : ∀ ξ : Fin w → F, ξ ≠ 0 → ∀ i : ℕ, 1 ≤ i →
        ‖∑ a : σ, (ψ (phiF ξ (pt a))) ^ i‖ ≤ β) :
    (XPt pt m w z : ℝ)
      ≤ (((univ : Finset σ).powersetCard m).card : ℝ) / (Fintype.card F : ℝ) ^ w
        + major β m := by
  refine XPt_le_of_Shat_bound hψ pt m w z (major_nonneg hβ m) ?_
  intro ξ hξ
  have hfact : Shat ψ pt m w ξ
      = ∑ M ∈ (univ : Finset σ).powersetCard m, ∏ a ∈ M, ψ (phiF ξ (pt a)) := by
    unfold Shat
    refine Finset.sum_congr rfl (fun M _ => ?_)
    have hpe : pairing ξ (EwPt pt w M) = ∑ a ∈ M, phiF ξ (pt a) := by
      simp only [pairing, EwPt, phiF, Finset.mul_sum]
      rw [Finset.sum_comm]
    rw [hpe, addChar_sum]
  rw [hfact]
  exact powersetCard_prod_norm_le_major (fun a => ψ (phiF ξ (pt a))) hβ
    (fun i hi => hWeil ξ hξ i hi) m

omit [DecidableEq σ] in
/-- **Interior list bound, `C(s,m)` form.**  Same as `interior_fiber_bound`, with
the annealed term written as the binomial `C(#σ, m)` (`= A·(#F)^w`). -/
theorem interior_fiber_bound_choose {ψ : AddChar F ℂ} (hψ : ψ.IsPrimitive)
    (pt : σ → F) (m w : ℕ) (z : Fin w → F) {β : ℝ} (hβ : 0 ≤ β)
    (hWeil : ∀ ξ : Fin w → F, ξ ≠ 0 → ∀ i : ℕ, 1 ≤ i →
        ‖∑ a : σ, (ψ (phiF ξ (pt a))) ^ i‖ ≤ β) :
    (XPt pt m w z : ℝ)
      ≤ ((Fintype.card σ).choose m : ℝ) / (Fintype.card F : ℝ) ^ w + major β m := by
  have h := interior_fiber_bound hψ pt m w z hβ hWeil
  rwa [Finset.card_powersetCard, Finset.card_univ] at h

end Proxigap
