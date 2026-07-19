/-
Proxigap: the rigidity symmetry of the list-challenge fibers (`condensate_rigidity.md`).

The list grand challenge asks whether Λ_max = max_z X_z is poly, where
X_z = #{ m-subsets M of the smooth domain μ_s with E_w(M) = z } and
E_w(M) = (∑_{a∈M} a^{j+1})_{j<w} is the truncated power-sum feature map.

This module machine-checks the structural backbone of the rigidity reduction:

* `Ew_image_smul` — the μ_s action scales features: E_w(ζM) = ζ⋆(E_w M),
  (ζ⋆z)_j = ζ^{j+1} z_j.  Elementary (power sums scale), via `Finset.sum`.
* `fiber_card_twist` — **the symmetry**: for a ζ-invariant domain D and ζ ≠ 0,
  X_z = X_{ζ⋆z}.  The fiber count is constant on μ_s-orbits of the twisted
  action; z = 0 is a fixed point and generic orbits have size s.  This is the
  theorem that pins the average generic fiber to the annealed value and splits
  Λ_max into a (provably poly) symmetric part and the residual generic gas.
* `choose_sq_le` — the Vandermonde inequality C(a,b)² ≤ C(2a,2b) behind the
  (C) coset-count bound K ≤ d(s)·√C(s,m).

Standard axioms only.  Import-light (`Proxigap.Basic`), no `LinearAlgebra.Basis`,
per the project's targeted-import build discipline.  Not wired into the root.
-/
import Proxigap.Basic

namespace Proxigap.Rigidity

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- The truncated power-sum feature map `E_w(M) = (∑_{a∈M} a^{j+1})_{j<w}`. -/
def Ew (w : ℕ) (M : Finset F) : Fin w → F := fun j => ∑ a ∈ M, a ^ ((j : ℕ) + 1)

/-- The twisted action on feature vectors: `(ζ⋆z)_j = ζ^{j+1} z_j`. -/
def twist (ζ : F) {w : ℕ} (z : Fin w → F) : Fin w → F := fun j => ζ ^ ((j : ℕ) + 1) * z j

/-- The μ_s action scales features: `E_w(ζ·M) = ζ⋆(E_w M)` (power sums scale). -/
theorem Ew_image_smul {ζ : F} (hζ : ζ ≠ 0) (w : ℕ) (M : Finset F) :
    Ew w (M.image (fun a => ζ * a)) = twist ζ (Ew w M) := by
  funext j
  simp only [Ew, twist]
  rw [Finset.sum_image (fun x _ y _ h => mul_left_cancel₀ hζ h), Finset.mul_sum]
  exact Finset.sum_congr rfl (fun a _ => mul_pow ζ a ((j : ℕ) + 1))

omit [DecidableEq F] in
/-- `twist` by `ζ⁻¹` undoes `twist` by `ζ`. -/
theorem twist_twist {ζ : F} (hζ : ζ ≠ 0) {w : ℕ} (z : Fin w → F) :
    twist ζ⁻¹ (twist ζ z) = z := by
  funext j
  simp only [twist]
  rw [← mul_assoc, ← mul_pow, inv_mul_cancel₀ hζ, one_pow, one_mul]

/-- Scaling a subset by `ζ` then `ζ⁻¹` returns it. -/
theorem image_smul_inv {ζ : F} (hζ : ζ ≠ 0) (M : Finset F) :
    (M.image (fun a => ζ * a)).image (fun a => ζ⁻¹ * a) = M := by
  rw [Finset.image_image]
  have h : (fun a => ζ⁻¹ * a) ∘ (fun a => ζ * a) = (id : F → F) := by
    funext a; simp [Function.comp, ← mul_assoc, inv_mul_cancel₀ hζ]
  rw [h, Finset.image_id]

/-- The fiber of `E_w` over `z` among the `m`-subsets of `D`. -/
def fiber (D : Finset F) (m w : ℕ) (z : Fin w → F) : Finset (Finset F) :=
  (D.powersetCard m).filter (fun M => Ew w M = z)

/-- **Rigidity symmetry.**  For a `ζ`-invariant domain `D` and `ζ ≠ 0`, the fiber
over `z` and the fiber over the twist `ζ⋆z` have equal cardinality: `X_z = X_{ζ⋆z}`.
The fiber count is constant on the μ_s-orbits of the twisted action, so the
average generic fiber is the annealed value and `Λ_max` splits into a symmetric
part and the residual generic gas. -/
theorem fiber_card_twist {D : Finset F} {ζ : F}
    (hD : D.image (fun a => ζ * a) = D) (hζ : ζ ≠ 0) (m w : ℕ) (z : Fin w → F) :
    (fiber D m w z).card = (fiber D m w (twist ζ z)).card := by
  have hD' : D.image (fun a => ζ⁻¹ * a) = D := by
    have h := image_smul_inv hζ D
    rwa [hD] at h
  refine Finset.card_bij'
    (fun M _ => M.image (fun a => ζ * a))
    (fun M _ => M.image (fun a => ζ⁻¹ * a)) ?_ ?_ ?_ ?_
  · -- forward map lands in the twisted fiber
    intro M hM
    rw [fiber, mem_filter, mem_powersetCard] at hM ⊢
    obtain ⟨⟨hMD, hMcard⟩, hMEw⟩ := hM
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · exact (Finset.image_subset_image hMD).trans (le_of_eq hD)
    · rw [Finset.card_image_of_injOn (fun x _ y _ h => mul_left_cancel₀ hζ h), hMcard]
    · rw [Ew_image_smul hζ, hMEw]
  · -- inverse map lands in the original fiber
    intro M hM
    rw [fiber, mem_filter, mem_powersetCard] at hM ⊢
    obtain ⟨⟨hMD, hMcard⟩, hMEw⟩ := hM
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · exact (Finset.image_subset_image hMD).trans (le_of_eq hD')
    · rw [Finset.card_image_of_injOn
        (fun x _ y _ h => mul_left_cancel₀ (inv_ne_zero hζ) h), hMcard]
    · rw [Ew_image_smul (inv_ne_zero hζ), hMEw, twist_twist hζ]
  · -- left inverse
    intro M _; exact image_smul_inv hζ M
  · -- right inverse
    intro M _
    have h := image_smul_inv (inv_ne_zero hζ) M
    rwa [inv_inv] at h

/-- **Vandermonde inequality** behind the (C) coset-count bound: `C(a,b)² ≤ C(2a,2b)`
(the `(b,b)` term of `C(a+a,2b) = ∑ C(a,i)C(a,j)`).  Applied to the coset count
`K ≤ ∑_{d} C(s/d, m/d) ≤ d(s)·√C(s,m)`. -/
theorem choose_sq_le (a b : ℕ) : a.choose b ^ 2 ≤ (2 * a).choose (2 * b) := by
  have hmem : (b, b) ∈ Finset.antidiagonal (2 * b) :=
    Finset.mem_antidiagonal.mpr (by ring)
  have key : a.choose b * a.choose b ≤ (a + a).choose (2 * b) := by
    rw [Nat.add_choose_eq]
    exact Finset.single_le_sum (f := fun ij => a.choose ij.1 * a.choose ij.2)
      (fun ij _ => Nat.zero_le _) hmem
  calc a.choose b ^ 2 = a.choose b * a.choose b := pow_two _
    _ ≤ (a + a).choose (2 * b) := key
    _ = (2 * a).choose (2 * b) := by rw [two_mul a]

end Proxigap.Rigidity
