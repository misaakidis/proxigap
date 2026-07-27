/-
# Proxigap.Domain.Duality — complement duality, `Λ_max(m,w) = Λ_max(n−m,w)`

Corpus claim `MILE.DUALITY`; `[THM D]` of
`notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §1.

```text
    p_r(μ_n) = 0  for  1 ≤ r < n     ⟹     p_r(M^c) = −p_r(M) ,
```

so **the syndrome map on complements is negation**, `E_w(M^c) = −E_w(M)`, the
complement map is a bijection `E_w^{-1}(z) → E_w^{-1}(−z)` between the
`m`-subsets and the `(n−m)`-subsets, and

```text
    Lambda_max(m, w)  =  Lambda_max(n − m, w)          exactly.
```

In `(ρ, γ)` coordinates this is the involution `(ρ, γ) ↦ (1 − ρ − 2γ, γ)`.  At
the milestone point `ρ = 1/2, γ = 5/32` it sends `ρ = 1/2` to `ρ' = 3/16` at
the same `γ`, both strictly below their own Johnson radii — so the milestone
strip is *closed* under the duality and the high-rate and low-rate halves of
the open window are literally the same problem, not two problems.

The corpus records this as verified two ways (200 random subsets; every
`m ↔ n−m` pair of the `n = 32` sweep).  Here it is a theorem.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Vanishing

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The syndrome of a complement is the negative -/

/-- **`p_r(M^c) = −p_r(M)`** for `1 ≤ r < n`: the power sums of the domain
vanish, so the two halves of any splitting of `μ_n` carry opposite syndromes. -/
theorem psum_compl {M : Finset F} (hM : M ⊆ D.pts) {r : ℕ}
    (hr : 0 < r) (hrn : r < D.n) :
    psum (D.pts \ M) r = - psum M r := by
  have h := psum_sdiff hM r
  rw [D.psum_pts_eq_zero hr hrn] at h
  exact eq_neg_of_add_eq_zero_left h

/-- **Complement duality for the syndrome map** (`[THM D]`). -/
theorem Ew_compl {w : ℕ} (hw : w < D.n) {M : Finset F} (hM : M ⊆ D.pts) :
    Rigidity.Ew w (D.pts \ M) = - Rigidity.Ew w M := by
  funext i
  have hi : (i : ℕ) + 1 ≤ w := by have := i.isLt; omega
  simpa [Ew_apply] using D.psum_compl hM (r := (i : ℕ) + 1) (by omega) (by omega)

/-! ## 2. The fibre bijection -/

/-- Complementation is a bijection from the fibre of `E_w` over `z` on
`m`-subsets to the fibre over `−z` on `(n−m)`-subsets. -/
theorem card_fibre_compl {w : ℕ} (hw : w < D.n) {m : ℕ} (hm : m ≤ D.n) (z : Fin w → F) :
    (D.fibre (D.n - m) w (-z)).card = (D.fibre m w z).card := by
  classical
  refine (Finset.card_bij' (fun M _ => D.pts \ M) (fun M _ => D.pts \ M) ?_ ?_ ?_ ?_).symm
  · -- `M ↦ μ_n ∖ M` sends the `z`-fibre into the `(−z)`-fibre
    intro M hM
    rw [mem_fibre] at hM ⊢
    obtain ⟨⟨hsub, hcard⟩, hEw⟩ := hM
    refine ⟨⟨Finset.sdiff_subset, ?_⟩, ?_⟩
    · rw [Finset.card_sdiff_of_subset hsub, hcard, card_pts]
    · rw [D.Ew_compl hw hsub, hEw]
  · -- and back
    intro M hM
    rw [mem_fibre] at hM ⊢
    obtain ⟨⟨hsub, hcard⟩, hEw⟩ := hM
    refine ⟨⟨Finset.sdiff_subset, ?_⟩, ?_⟩
    · rw [Finset.card_sdiff_of_subset hsub, hcard, card_pts]
      omega
    · rw [D.Ew_compl hw hsub, hEw, neg_neg]
  · intro M hM
    rw [mem_fibre] at hM
    exact Finset.sdiff_sdiff_eq_self hM.1.1
  · intro M hM
    rw [mem_fibre] at hM
    exact Finset.sdiff_sdiff_eq_self hM.1.1

/-! ## 3. `Λ_max` is invariant -/

/-- **`Λ_max(m, w) = Λ_max(n − m, w)`** (`MILE.DUALITY`).  Exactly, for every
`m` and every `w < n`.  The list-size problem at rate `ρ` and the one at rate
`1 − ρ − 2γ` are the same problem. -/
theorem lambdaMax_compl [Fintype F] {w : ℕ} (hw : w < D.n) {m : ℕ} (hm : m ≤ D.n) :
    D.lambdaMax (D.n - m) w = D.lambdaMax m w := by
  apply le_antisymm
  · refine Finset.sup_le fun z _ => ?_
    have h : (D.fibre (D.n - m) w z).card = (D.fibre m w (-z)).card := by
      have := D.card_fibre_compl hw hm (-z)
      rwa [neg_neg] at this
    rw [h]
    exact D.le_lambdaMax (-z)
  · refine Finset.sup_le fun z _ => ?_
    rw [← D.card_fibre_compl hw hm z]
    exact D.le_lambdaMax (-z)

end Smooth

end Proxigap.Domain
