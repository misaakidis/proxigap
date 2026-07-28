/-
# Proxigap.Domain.Instances — the development is non-vacuous

A formalization of a class of objects is worth exactly as much as the
certificate that the class is inhabited.  This file builds two concrete smooth
domains and evaluates the headline quantities on them, by `decide`.

**Scope — corrected 2026-07-28.**  This certificate covers the `Λ_max` track
(`lambdaMax`, `blockCount`, `block`, the condensate and elimination bounds).  It
does **not** cover the `δ*` track (`PerCode`, `Tower`, `Interleave`, `Coset`,
`BlockPacking`, `FirstMoment`, `Delsarte`, `DeltaStar`, `Lower`, `Rescale`,
`MCAGrid`, `Threshold`), and cannot: those results need `ε*·|F| ≥ 1`, i.e.
`|F| ≥ 2^128`, whereas `F17` and `F97` have `ε*·|F| < 1`
(`F17_budget_lt_one`, `F97_budget_lt_one`) — so *no* radius is admissible there
and the positive statements are vacuous at these instances.  §4 supplies what can
be certified without a `2^128`-element field: the prize parameters satisfy the
capacity hypothesis arithmetically (`prize_capacity_arith`), and any smooth domain
of size `128` over a field of at least `2^256` elements resolves the grand
challenge (`isDeltaStarGrid_prize_params`).  Building such a field in Lean is the
outstanding half.

| instance | field | `n` | generator | used for |
|---|---|---|---|---|
| `F17` | `ZMod 17` | `16` | `3` | `n = 16`, the size of the corpus's first PTE census |
| `F97` | `ZMod 97` | `32` | `5` | `n = 32`, the size of the corpus's deployed PTE census |

`n = 16, p = 257` and `n = 32, p = 1153` are the census parameters of
`notes/THE_MILESTONE_IS_A_PTE_PROBLEM.md`; the smaller primes here carry the
same domain structure at a cost `decide` can pay.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Elimination
import Proxigap.Domain.Bridge
import Proxigap.Domain.PerCode
import Proxigap.Domain.MCA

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

/-- The smooth domain `μ₃₂ ⊂ F₉₇ˣ` — the size of the corpus's deployed PTE
census (`w = 4`, `d₀ = 8`, `B = 4`). -/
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

/-! ## 4. The `δ*` track: what these instances can and cannot witness -/

/-- **`F17` cannot witness any positive `δ*`-track result.**  The budget is below
`1`, so not even radius `0` is admissible. -/
theorem F17_budget_lt_one : Proxigap.εstar * (Fintype.card (ZMod 17) : ℚ) < 1 := by
  unfold Proxigap.εstar; norm_num [ZMod.card]

/-- Likewise for `F97`. -/
theorem F97_budget_lt_one : Proxigap.εstar * (Fintype.card (ZMod 97) : ℚ) < 1 := by
  unfold Proxigap.εstar; norm_num [ZMod.card]

/-- Concretely, on the MCA side the failure is an iff: nothing is admissible. -/
theorem F17_no_mca_admissible {k : ℕ} (hk : 1 ≤ k) (hkL : k < F17.pts.card) :
    ¬ MCABoundHoldsFor (ZMod 17) F17.pts k 0 Proxigap.εstar := by
  intro h
  exact absurd ((mcaBoundHoldsFor_zero_iff F17.pts k hk hkL _).mp h)
    (not_le.mpr F17_budget_lt_one)

/-- **The capacity hypothesis is satisfiable at the prize parameters.**

`C(128, 64) ≈ 2^124` and `ε*·2^256 = 2^128`, so the hypothesis of
`PerCode.isDeltaStarGrid_eq_capacity` is not arithmetically contradictory — which
is otherwise visible only in `experiments/capacity_reach.py`. -/
theorem prize_capacity_arith :
    ((Nat.choose 128 64 : ℕ) : ℚ) ≤ Proxigap.εstar * 2 ^ 256 := by
  unfold Proxigap.εstar; norm_num [Nat.choose]

/-- **The grand challenge, resolved at the prize parameters, modulo a field.**

Any smooth domain of size `128` over a field with at least `2^256` elements has
`δ*_C = 64/128 = 1/2` exactly.  This is `isDeltaStarGrid_eq_capacity` with its
numeric hypothesis discharged, so the only thing still standing between the
`δ*` track and a witnessed instance is a Lean construction of a field that
large. -/
theorem isDeltaStarGrid_prize_params {F : Type*} [Field F] [Fintype F]
    [DecidableEq F] (D : Smooth F) (hn : D.n = 128)
    (hF : (2 : ℚ) ^ 256 ≤ (Fintype.card F : ℚ)) {m : ℕ} (hm : 0 < m) :
    IsDeltaStarGrid F D.pts 64 m 64 := by
  have hbudget : ((D.n.choose 64 : ℕ) : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ) := by
    rw [hn]
    refine le_trans prize_capacity_arith ?_
    have hε : (0 : ℚ) < Proxigap.εstar := by unfold Proxigap.εstar; norm_num
    exact mul_le_mul_of_nonneg_left hF (le_of_lt hε)
  have h := isDeltaStarGrid_eq_capacity D (k := 64) (m := m) hm (by norm_num)
    (by rw [hn]; norm_num) (by rw [hn]; norm_num) hbudget
  rwa [hn] at h

end Proxigap.Domain
