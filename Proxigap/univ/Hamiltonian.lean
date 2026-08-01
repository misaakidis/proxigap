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

/-! ## 3. Interactions: the cross term, and exactly where it vanishes

**Is the energy additive on disjoint unions?**  `psum` is (`Basic.psum_union` — "the
*only* property of `p_r` used by the block and seed arguments"), but `‖·‖²` is not,
so the answer is **no**, and the defect is exactly the interference cross term.

This settles by proof a question the programme had been answering by observation.
`UNIVERSALITY…` banks "THE CRYSTAL HAS MATTER AND NO INTERACTIONS: no forces, no
bound states, no aggregation, NO CHEMISTRY", and `notes/two_axis_theory.md` §VI named
"there are no interactions" as the theory's decisive weakness.  **Both statements are
too strong as written.**  What is true:

```text
   H(A ⊔ B)  =  H(A) + H(B) + interaction q A B        -- an interaction EXISTS
   interaction q A B = 0   whenever A is dark          -- and vanishes on the crystal
```

with a witness (`interaction_one_ne_zero`) showing the term is genuinely nonzero, so
the first line is not vacuous.  So the model **has an interaction energy**, and it is
the interference term and nothing else; what it lacks is any way for that energy to
*act*, since the dynamics is the fold and the fold is fixed by the domain's
arithmetic rather than generated by `H`.  There is no `exp(-iHt)` here and no time
parameter for one (`a rate needs a time axis — there is none`).  The correct slogan is
**interaction energy without interaction dynamics**, and the crystal is where even the
energy vanishes. -/

/-- The **interaction energy** of two configurations: the failure of the Hamiltonian
to be additive on their disjoint union. -/
noncomputable def interaction (q : ℕ) (A B : Finset ℂ) : ℝ :=
  ∑ r ∈ Finset.Icc 1 q, 2 * (psum A r * (starRingEnd ℂ) (psum B r)).re

/-- The polarization identity in the form used: `‖a+b‖²` exceeds `‖a‖² + ‖b‖²` by the
cross term `2 Re(a b̄)`. -/
theorem norm_add_sq (a b : ℂ) :
    ‖a + b‖ ^ 2 = ‖a‖ ^ 2 + ‖b‖ ^ 2 + 2 * (a * (starRingEnd ℂ) b).re := by
  rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq,
    ← Complex.normSq_eq_norm_sq, Complex.normSq_add]

/-- **THE ENERGY IS NOT ADDITIVE, AND THE DEFECT IS EXACTLY THE INTERFERENCE TERM.**
Power sums add; their squared norms do not. -/
theorem hamiltonian_union (q : ℕ) {A B : Finset ℂ} (h : Disjoint A B) :
    Hamiltonian q (A ∪ B) = Hamiltonian q A + Hamiltonian q B + interaction q A B := by
  rw [Hamiltonian, Hamiltonian, Hamiltonian, interaction, ← Finset.sum_add_distrib,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [psum_union h r]
  exact norm_add_sq _ _

/-- **The interaction is not vacuous**: at `q = 1`, `{1}` and `{-1}` interact with
energy `-2`.  Without this the additivity failure above could be empty. -/
theorem interaction_one_ne_zero :
    interaction 1 ({1} : Finset ℂ) ({-1} : Finset ℂ) = -2 := by
  simp [interaction, psum]

/-- **A DARK CONFIGURATION DOES NOT INTERACT WITH ANYTHING.**  If `A`'s power sums
vanish up to `q` then its interaction energy with *every* `B` is zero — no disjointness
needed, and no hypothesis on `B` at all. -/
theorem interaction_eq_zero_of_vanishesUpTo (q : ℕ) {A : Finset ℂ} (B : Finset ℂ)
    (hA : VanishesUpTo q A) : interaction q A B = 0 := by
  refine Finset.sum_eq_zero fun r hr => ?_
  obtain ⟨hr1, hrq⟩ := Finset.mem_Icc.mp hr
  rw [hA r hr1 hrq]
  simp

/-- **THE CRYSTAL IS NON-INTERACTING.**  Adding a dark configuration to any disjoint
configuration leaves the energy *exactly* unchanged: it contributes neither its own
energy (it has none, `hamiltonian_eq_zero_iff`) nor any cross term.  Combined with
`Vacuum.hamiltonian_eq_zero_iff_exists_biUnion_block` — which identifies the dark
configurations with the block unions in characteristic zero — this is the precise and
proved form of "the crystal has matter and no interactions". -/
theorem hamiltonian_union_of_vanishesUpTo (q : ℕ) {C M : Finset ℂ}
    (hC : VanishesUpTo q C) (h : Disjoint C M) :
    Hamiltonian q (C ∪ M) = Hamiltonian q M := by
  rw [hamiltonian_union q h, interaction_eq_zero_of_vanishesUpTo q M hC,
    (hamiltonian_eq_zero_iff q C).mpr hC]
  ring

end Proxigap.univ
