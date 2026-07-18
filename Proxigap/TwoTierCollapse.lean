/-
Proxigap: the collapse step of the two-tier decomposition (B9).

`twotier_components` (`Proxigap/TwoTier.lean`) shows that on a base-valued
line the higher basis-components of an extension codeword are pinned to
`gⱼ · f₂`.  This module supplies the second half of B9: the scaled
representatives `gⱼ⁻¹ · cⱼ` each agree with the generator `f₂` on the (`> k`)
agreement set, and any two base RS codewords agreeing with the same word on
`≥ k` coordinates coincide — so they collapse to a single slope in the
generator's base-field list.  Kept in a separate, RS-only module (no
`LinearAlgebra.Basis` imports) to stay within the project's targeted-import
build discipline.

Standard axioms only; the input is `RSCode_agreement_le` (`Proxigap/Bracket`).
-/
import Proxigap.Bracket

namespace Proxigap

open Finset

variable {B : Type*} [Field B] [DecidableEq B]

/-- **Collapse (B9).**  Any two base-field RS codewords agreeing with the same
word `f₂` on `≥ k` coordinates are equal — exceeding the `k − 1` maximum
agreement of distinct RS codewords (`RSCode_agreement_le`).  Applied to the
scaled higher-components `gⱼ⁻¹ · cⱼ` of `twotier_components` (each `= f₂` on
the agreement set), this is the collapse to one base-field slope. -/
theorem twotier_collapse {L : Finset B} {k : ℕ} (f₂ : ↥L → B) (S : Finset ↥L)
    (hkpos : 0 < k) (hk : k ≤ S.card) {v v' : ↥L → B}
    (hv : v ∈ RSCode B L k) (hv' : v' ∈ RSCode B L k)
    (hvf : ∀ x ∈ S, v x = f₂ x) (hv'f : ∀ x ∈ S, v' x = f₂ x) :
    v = v' := by
  by_contra hne
  have hagr : S ⊆ univ.filter fun x => v x = v' x := fun x hx =>
    mem_filter.mpr ⟨mem_univ _, (hvf x hx).trans (hv'f x hx).symm⟩
  have hle := RSCode_agreement_le L k v v' hv hv' hne
  have hk' : k ≤ (univ.filter fun x => v x = v' x).card :=
    le_trans hk (card_le_card hagr)
  omega

end Proxigap