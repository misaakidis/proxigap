/-
# Proxigap.Domain.Instances — the development is non-vacuous

A formalization of a class of objects is worth exactly as much as the
certificate that the class is inhabited.  This file builds two concrete smooth
domains and evaluates the headline quantities on them, by `decide` — so every
theorem in `Proxigap.Domain` has a witnessed instance and none of them is
vacuously true.

| instance | field | `n` | generator | used for |
|---|---|---|---|---|
| `F17` | `ZMod 17` | `16` | `3` | `n = 16`, the size of the corpus's first PTE census |
| `F97` | `ZMod 97` | `32` | `5` | `n = 32`, the size where the first non-block PTE pair appears |

`n = 16, p = 257` and `n = 32, p = 1153` are the census parameters of
`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md`; the smaller primes here carry the
same domain structure at a cost `decide` can pay.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Elimination
import Proxigap.Domain.Bridge

namespace Proxigap.Domain

open Finset

/-! ## `n = 16` over `F₁₇` -/

instance : Fact (Nat.Prime 17) := ⟨by norm_num⟩
instance : Fact (Nat.Prime 97) := ⟨by norm_num⟩

/-- `3` is a primitive `16`-th root of unity mod `17`. -/
theorem three_isPrimitiveRoot_17 : IsPrimitiveRoot (3 : ZMod 17) (2 ^ 4) := by
  have key : ∀ l < 2 ^ 4, 0 < l → (3 : ZMod 17) ^ l ≠ 1 := by decide
  exact IsPrimitiveRoot.mk_of_lt _ (by norm_num) (by decide)
    (fun l hl0 hlk => key l hlk hl0)

/-- The smooth domain `μ₁₆ ⊂ F₁₇ˣ`. -/
def F17 : Smooth (ZMod 17) where
  v := 4
  g := 3
  isRoot := three_isPrimitiveRoot_17

example : F17.n = 16 := rfl

/-- The domain really has `16` points — the generator is not degenerate. -/
theorem F17_card : F17.pts.card = 16 := by
  rw [Smooth.card_pts]; rfl

/-- With `w = 3` the block size is `d₀ = 4` and there are `B = 4` blocks: the
`B = 4` strip of `notes/MILESTONE_B4_FIRST_MEASUREMENT.md`, at `n = 16`. -/
theorem d0_three : d0 3 = 4 := by norm_num [d0, Nat.log]

theorem F17_blockCount : F17.blockCount 4 = 4 := rfl

/-- A full block is a genuine `4`-element coset. -/
theorem F17_card_block (j : ℕ) (hj : j < 4) : (F17.block 4 j).card = 4 :=
  F17.card_block (by decide) hj

/-! ## `n = 32` over `F₉₇` -/

/-- `19` is a primitive `32`-nd root of unity mod `97`. -/
theorem nineteen_isPrimitiveRoot_97 : IsPrimitiveRoot (19 : ZMod 97) (2 ^ 5) := by
  have key : ∀ l < 2 ^ 5, 0 < l → (19 : ZMod 97) ^ l ≠ 1 := by decide
  exact IsPrimitiveRoot.mk_of_lt _ (by norm_num) (by decide)
    (fun l hl0 hlk => key l hlk hl0)

/-- The smooth domain `μ₃₂ ⊂ F₉₇ˣ` — the size at which the census finds its
first non-block PTE pair (`a = 10 = d₀ + 2` at `w = 4`). -/
def F97 : Smooth (ZMod 97) where
  v := 5
  g := 19
  isRoot := nineteen_isPrimitiveRoot_97

theorem F97_card : F97.pts.card = 32 := by
  rw [Smooth.card_pts]; rfl

/-- At `w = 4`, `d₀ = 8` and `B = 4` — again the `B = 4` strip, at `n = 32`. -/
theorem d0_four : d0 4 = 8 := by norm_num [d0, Nat.log]

theorem F97_blockCount : F97.blockCount 8 = 4 := rfl

/-! ## The condensate is realised

`Condensate.choose_le_lambdaMax` says `C(B, t) ≤ Λ_max(t·d, w)`.  At `n = 32`,
`d = 8`, `B = 4`, `t = 2` that is `Λ_max(16, 4) ≥ C(4,2) = 6`: six distinct
`16`-subsets of `μ₃₂` — the six pairs of blocks — all carrying syndrome `0`.
Those are exactly the `6` block-generated PTE pairs the census reports at
`n = 32, w = 4, a = 8`. -/
theorem F97_condensate : 6 ≤ F97.lambdaMax (2 * 8) 4 := by
  have h := F97.choose_le_lambdaMax (d := 8) (w := 4) (t := 2) (by decide) (by norm_num)
  rwa [F97_blockCount] at h

/-- The same at `n = 16`, `d = 4`, `B = 4`, `t = 2`: `Λ_max(8, 3) ≥ 6`, the six
pairs of blocks of `notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md` §3. -/
theorem F17_condensate : 6 ≤ F17.lambdaMax (2 * 4) 3 := by
  have h := F17.choose_le_lambdaMax (d := 4) (w := 3) (t := 2) (by decide) (by norm_num)
  rwa [F17_blockCount] at h

/-! ## Both instances satisfy 680 Definition 2.12 -/

theorem F17_isSmoothDomain : Proxigap.IsSmoothDomain (ZMod 17) F17.pts :=
  F17.isSmoothDomain

theorem F97_isSmoothDomain : Proxigap.IsSmoothDomain (ZMod 97) F97.pts :=
  F97.isSmoothDomain

/-! ## A concrete two-sided bracket, assuming nothing

At `n = 32`, `w = 4`, `m = 16` over `F₉₇` (`d = 8`, `B = 4`): the condensate
forces `Λ_max ≥ 6` (six pairs of blocks, all with syndrome `0`), and block
elimination caps it at `B·2^{(B−1)d} = 4·2^{24}`.

Both hypotheses are discharged — the divisibility by `decide`, the Newton
characteristic condition by `charCond_zmod` since `4 < 97`.  This is the first
statement in the directory that is a closed numeric fact about a named object
rather than a theorem with hypotheses, and it is the check that the two halves
of the sandwich are consistent. -/
theorem F97_bracket :
    6 ≤ F97.lambdaMax 16 4 ∧ F97.lambdaMax 16 4 ≤ 4 * 2 ^ 24 := by
  refine ⟨by simpa using F97_condensate, ?_⟩
  have h := F97.lambdaMax_le_injectivity (d := 8) (w := 4) (m := 16)
    (by decide) (by norm_num) (charCond_zmod (by norm_num))
    (by rw [F97_blockCount]; norm_num)
  rw [F97_blockCount] at h
  norm_num at h
  exact h

end Proxigap.Domain
