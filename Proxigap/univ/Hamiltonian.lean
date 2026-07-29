/-
# Proxigap.univ.Hamiltonian — the boson-number Hamiltonian on the domain

This file gives a precise, checkable meaning to one sentence of
`Proxigap/Domain/DEEP.md`'s "quantum reality" brainstorm: *"the spectral
Hamiltonian is the boson number operator in the first `q` modes"*, and
*"the crystal is the boson VACUUM sector."*

The translation needs a genuine complex norm, so unlike the rest of
`Proxigap/Domain/`, which is stated for an arbitrary field, this file fixes
the field to `ℂ` for the Hamiltonian itself. The field-agnostic half of the
statement — "the low power sums vanish" — is `VanishesUpTo` below, and it
*is* stated for an arbitrary field, because it is literally the syndrome
vanishing condition `Proxigap.Domain.Vanishing` already studies (`E_w(M) = 0`
in `Fin q`-indexed form, unpacked to `1 ≤ r ≤ q`). `hamiltonian_eq_zero_iff`
is the bridge: over `ℂ`, "zero energy" and "vanishing syndrome" are the same
statement.

Everything here is either a definition or a short, self-contained proof from
core `Mathlib` facts about sums of squared norms; nothing is imported from
`Proxigap.Domain.Crystal` yet — that is `Proxigap.univ.Vacuum`, which uses
this file's vocabulary to state and prove the actual vacuum-classification
theorem.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Basic

namespace Proxigap.univ

open Finset Proxigap.Domain

/-! ## 1. The vanishing condition, over any field

This is `E_w(M) = 0` (`Proxigap.Domain.Ew_eq_iff` at `M' = ∅`), unpacked to
the `1 ≤ r ≤ q` form the rest of this file uses directly. It needs no
structure beyond a field: it is meaningful, and the "⟸" half of every
theorem about it is true, for *every* field, including the prize's `𝔽_p`. -/

/-- **The zero-syndrome condition up to order `q`**: every power sum
`p_r(M)`, `1 ≤ r ≤ q`, vanishes. This is the field-native form of "the
first `q` boson modes are unoccupied" — no norm needed, so it is available
at every characteristic, not just `0`. -/
def VanishesUpTo {F : Type*} [Field F] (q : ℕ) (M : Finset F) : Prop :=
  ∀ r, 1 ≤ r → r ≤ q → psum M r = 0

theorem vanishesUpTo_empty {F : Type*} [Field F] (q : ℕ) :
    VanishesUpTo q (∅ : Finset F) := fun r _ _ => psum_empty r

/-! ## 2. The Hamiltonian, over `ℂ`

`H(M) = Σ_{r=1}^{q} ‖p_r(M)‖²` — DEEP.md's "boson number operator in the
first `q` modes", applied to the classical occupation state `M`. It is a
nonnegative real number for every `M`, zero exactly on `VanishesUpTo q M`. -/

/-- **The truncated spectral Hamiltonian.** `Hamiltonian q M` is the total
squared norm of the first `q` power sums of `M ⊆ ℂ` — the energy DEEP.md
assigns to the occupation state `M`. -/
noncomputable def Hamiltonian (q : ℕ) (M : Finset ℂ) : ℝ :=
  ∑ r ∈ Finset.Icc 1 q, ‖psum M r‖ ^ 2

@[simp] theorem hamiltonian_empty (q : ℕ) : Hamiltonian q (∅ : Finset ℂ) = 0 := by
  simp [Hamiltonian, psum_empty]

theorem hamiltonian_nonneg (q : ℕ) (M : Finset ℂ) : 0 ≤ Hamiltonian q M :=
  Finset.sum_nonneg fun r _ => sq_nonneg _

/-- **The vacuum criterion.** Zero energy is exactly the vanishing of every
low power sum — the definition DEEP.md's "boson vacuum sector" is chasing,
made precise. A sum of nonnegative reals vanishes iff every term does
(`Finset.sum_eq_zero_iff_of_nonneg`), and `‖z‖² = 0 ↔ z = 0` for `z : ℂ`. -/
theorem hamiltonian_eq_zero_iff (q : ℕ) (M : Finset ℂ) :
    Hamiltonian q M = 0 ↔ VanishesUpTo q M := by
  unfold Hamiltonian VanishesUpTo
  rw [Finset.sum_eq_zero_iff_of_nonneg fun r _ => sq_nonneg (‖psum M r‖)]
  constructor
  · intro h r hr1 hrq
    have hmem : r ∈ Finset.Icc 1 q := Finset.mem_Icc.mpr ⟨hr1, hrq⟩
    have := h r hmem
    rwa [sq_eq_zero_iff, norm_eq_zero] at this
  · intro h r hmem
    obtain ⟨hr1, hrq⟩ := Finset.mem_Icc.mp hmem
    rw [h r hr1 hrq]
    simp

end Proxigap.univ
