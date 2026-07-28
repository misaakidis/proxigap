/-
# Proxigap.Domain.GDCeiling — `gd ≤ 127`, machine-checked

Half of the prize equivalence `R2.MDS128.ONE.RUNG`.  The ST20/BGM ladder at the
prize parameters `n = 2^20`, `k = 2^19` (`ρ = 1/2`) **fails at rung 128**: there
is a received word with more than `128` codewords inside rung 128's own
permitted radius.  So the genericity depth is at most `127`.  The other half,
`gd ≥ 127`, is the open prize.

The witness is already in the repository — `Tower`'s **antipodal (KKH `q = 1`)
family** `Smooth.antiFamily`, whose members are `(2t+1)`-subsets of `μ_{n/m}`
closed under `x ↦ −x` plus a fixed point.  `card_antiFamily_le_listSize` below is
the list-size form of `Tower.isDeltaStarGrid_lt_antipodal`, which existed only in
`δ*`-grid form; nothing new is proved about the family.

## The instance, and where it sits

```text
        m = 4096 ,  t = 64 ,  r = 2t+1 = 129 ,  n/m = 256
        agreement  =  m·r        = 528 384
        radius     j =  n − m·r  = 520 192
        list size  ≥  C(n/(2m) − 1, t)  =  C(127, 64)  ≈  2^123.17
```

The degree condition is `(2t−1)·m = 127·4096 = 520 192 < 2^19 = k` — the `q = 1`
saving of one block over the plain KKH family, which is exactly what pulls the
radius from `524 288` down to `520 192` and inside the ladder's window.

Rung 128 permits `j ≤ ⌊(128/129)·(n−k+1)⌋ = 520 224`, and `520 192 ≤ 520 224`
(`gridRadius_le_st20Radius_128`), so the family is inside.  `C(127,64) > 128`
(`gt_128_choose_127_64`) then gives `¬ IsRung F μ_n k 128 δ` at the family's own
radius and, by monotonicity of `listSize`, at `st20Radius 128` itself.

## Two corrections to `R2.MDS128.ONE.RUNG` **[reported, not silently fixed]**

The conclusion `gd ≤ 127` stands.  Two of the numbers attached to it do not.

**1. The count is `C(127,64) ≈ 2^123.17`, not `C(255,128) ≈ 2^250.67`.**  The
`2^250.67` family is `antiFamily` at `m = 2048` (`n/(2m) = 256`, `t = 128`), and
its radius is `j = n − m·(2t+1) = 1048576 − 2048·257 = 522 240`.  That is
**outside** rung 128's permitted radius `520 224`, so it cannot refute rung 128;
it is the family that drives the `δ*` **ceiling** (`isDeltaStarGrid_lt_antipodal`,
`δ*_C < (1−ρ) − 1/512`), which is a different statement at a different radius.
The two were conflated.  The family that actually sits inside rung 128 is the
`m = 4096` one, and it is smaller by `127` bits.

**2. The radius is `j = 520 192`, not `520 193`.**  `n − 4096·129 = 520 192`
exactly.  (`520 193 = st20Radius 127 + 1` is a different grid point.)

## And a consequence that should be adjudicated: **rung 127 falls too**

The same family, at the same radius, has `C(127,64) > 127`.  And

```text
        520 192 / 2^20   ≤   st20Radius 127 2^20 2^19  =  (127/128)·(524289/2^20)
```

because `520192·128 = 66 584 576 ≤ 66 584 703 = 127·524289`
(`gridRadius_le_st20Radius_127`).  So `¬ IsRung F μ_n k 127 δ` at rung 127's own
radius (`not_isRung_127`), i.e. the ladder fails at rung 127 as well and the
count-sense genericity depth is at most `126`.

**This does not touch the prize.**  The prize budget is `ε*·|F| = 2^128`, not
`127`, and `C(127,64) ≈ 2^123.17 < 2^128` — the family is `4.8` bits short of the
budget, which is the same shortfall `UMIN.NOGO.COSET.CLASS` measures.  So
`R2.MDS128.ONE.RUNG`'s reading "rung 127 permits `j ≤ 520192` — THE prize answer"
survives *as a statement about the budget* but not *as a statement about the
ladder*: at radius `520 192` the list is already `2^123`, far above `127`, and
still far below `2^128`.  The "`|Λ| ≤ 127`, a `2^121` slack over the budget"
sentence is the one that needs revisiting — there is no such slack at that
radius.  **[Flagged for the reasoner; only the `¬ IsRung` statements are
formalized here.]**

corpus: `R2.MDS128.ONE.RUNG`, `OBJECT.md`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Tower
import Proxigap.Domain.Ladder

namespace Proxigap.Domain

open Finset

/-! ## 1. The binomial, bounded below without computing it -/

/-- `C(127,64) > 128`.  Proved by monotonicity towards the middle
(`Nat.choose_le_middle`) from `C(127,2) = 8001`, so no 39-digit numeral is ever
evaluated. -/
theorem gt_128_choose_127_64 : 128 < Nat.choose 127 64 := by
  have hsym : (127 : ℕ).choose 63 = (127 : ℕ).choose 64 := by
    have h := Nat.choose_symm (n := 127) (k := 64) (by norm_num)
    norm_num at h
    exact h
  have hmid : (127 : ℕ).choose 2 ≤ (127 : ℕ).choose (127 / 2) := Nat.choose_le_middle 2 127
  have h63 : (127 : ℕ) / 2 = 63 := by norm_num
  rw [h63] at hmid
  have h2 : (127 : ℕ).choose 2 = 8001 := by rw [Nat.choose_two_right]
  omega

/-- The same bound at `127`, for the rung-127 corollary. -/
theorem gt_127_choose_127_64 : 127 < Nat.choose 127 64 :=
  lt_trans (by norm_num) gt_128_choose_127_64

/-! ## 2. The antipodal family as a list lower bound

`Tower.isDeltaStarGrid_lt_antipodal` packages this family in `δ*`-grid form.
What the ladder needs is the raw list-size inequality, which is the same
application of `card_le_listSize_head` with the grid step removed. -/

section Family

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-- **The antipodal family, as a list bound.**

```text
        C(n/(2m) − 1, t)  ≤  |Λ(RS[F, μ_n, k], δ, headWord)| ,
        δ ≥ (n − m(2t+1))/n ,      (2t−1)·m < k .
```

The `q = 1` degree saving `(2t−1)m < k` — rather than the plain KKH `(r−1)m < k`
— is what lets the agreement set contain `2t+1` whole blocks instead of `2t`. -/
theorem card_antiFamily_le_listSize {m t k : ℕ} {δ : ℚ}
    (hm : 2 * m ∣ D.n) (hm0 : 0 < m) (ht : 0 < t) (hk : (2 * t - 1) * m < k)
    (hδ : (((D.n - m * (2 * t + 1) : ℕ) : ℚ)) / (D.n : ℚ) ≤ δ) :
    (D.blockCount m / 2 - 1).choose t
      ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k) δ
          (headWord D.pts m
            (Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t))) := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hc : D.pts.card = D.n := D.card_pts
  have hfam : ∀ S ∈ D.antiFamily m t, S ⊆ D.powImage m ∧ S.card = 2 * t + 1 ∧
      ((Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F)
        - Proxigap.locator S).natDegree ≤ 2 * t - 1 := by
    intro S hS
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
    obtain ⟨hTsub, hTcard⟩ := Finset.mem_powersetCard.mp hT
    exact ⟨D.antiSet_subset_powImage hm hm0 hTsub, D.card_antiSet hm hm0 hTsub hTcard,
      D.natDegree_head_sub_locator hm hm0 ht hTsub hTcard⟩
  have hkey := card_le_listSize_head (L := D.pts) (G := D.powImage m) (m := m)
    (r := 2 * t + 1) (e := 2 * t - 1) (k := k) (δ := δ)
    (P := (Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F))
    (𝓕 := D.antiFamily m t)
    hm0 hfam (D.card_fibre_powImage hmn hm0) hk (by rw [hc]; exact hδ)
  rwa [D.card_antiFamily hm hm0] at hkey

end Smooth

end Family

/-! ## 3. The ceiling: rung 128 fails at the prize parameters -/

section Ceiling

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The family's radius, as a grid point of `μ_{2^20}`. -/
def gridRadius128 : ℚ := 520192 / 2 ^ 20

/-- `520192/2^20 ≤ st20Radius 128` — the family is inside rung 128's window. -/
theorem gridRadius_le_st20Radius_128 :
    gridRadius128 ≤ st20Radius 128 (2 ^ 20) (2 ^ 19) := by
  unfold gridRadius128 st20Radius
  norm_num

/-- `520192/2^20 ≤ st20Radius 127` — it is inside rung 127's window too. -/
theorem gridRadius_le_st20Radius_127 :
    gridRadius128 ≤ st20Radius 127 (2 ^ 20) (2 ^ 19) := by
  unfold gridRadius128 st20Radius
  norm_num

namespace Smooth

variable (D : Smooth F)

/-- **The witness**: at radius `520192/2^20` the antipodal family with
`m = 4096`, `t = 64` puts `C(127,64)` codewords in one ball. -/
theorem choose_le_listSize_prize (hv : D.v = 20) :
    Nat.choose 127 64
      ≤ Proxigap.listSize (Proxigap.RSCode F D.pts (2 ^ 19)) gridRadius128
          (headWord D.pts 4096
            (Polynomial.X ^ 129 - Polynomial.X ^ 128)) := by
  have hn : D.n = 2 ^ 20 := by rw [Smooth.n, hv]
  have hbc : D.blockCount 4096 = 256 := by rw [Smooth.blockCount, hn]; norm_num
  have hkey := D.card_antiFamily_le_listSize (m := 4096) (t := 64) (k := 2 ^ 19)
    (δ := gridRadius128) (by rw [hn]; norm_num) (by norm_num) (by norm_num)
    (by norm_num) ?_
  · rw [hbc] at hkey
    norm_num at hkey ⊢
    exact hkey
  · rw [hn, gridRadius128]
    norm_num

/-- **`gd ≤ 127`.**  Rung 128 of the ST20 ladder fails at `n = 2^20`, `k = 2^19`:
some received word carries more than `128` codewords at radius `520192/2^20`,
which is inside rung 128's permitted window. -/
theorem not_isRung_128 (hv : D.v = 20) :
    ¬ IsRung F D.pts (2 ^ 19) 128 gridRadius128 := by
  intro hcon
  have h := D.choose_le_listSize_prize hv
  have := hcon (headWord D.pts 4096 (Polynomial.X ^ 129 - Polynomial.X ^ 128))
  have hgt := gt_128_choose_127_64
  omega

/-- The same at rung 128's own radius, by monotonicity of `listSize`. -/
theorem not_isRung_128_at_st20 (hv : D.v = 20) :
    ¬ IsRung F D.pts (2 ^ 19) 128 (st20Radius 128 (2 ^ 20) (2 ^ 19)) := by
  intro hcon
  refine D.not_isRung_128 hv fun f => ?_
  exact le_trans (listSize_mono _ gridRadius_le_st20Radius_128 f) (hcon f)

/-- **And rung 127 falls too** — same family, same radius, `C(127,64) > 127`.
See the module docstring: this does *not* refute the prize, whose budget is
`2^128`, but it does mean the ladder statement fails one rung lower than
`R2.MDS128.ONE.RUNG` records. -/
theorem not_isRung_127 (hv : D.v = 20) :
    ¬ IsRung F D.pts (2 ^ 19) 127 (st20Radius 127 (2 ^ 20) (2 ^ 19)) := by
  intro hcon
  have h := D.choose_le_listSize_prize hv
  have hmono := listSize_mono (Proxigap.RSCode F D.pts (2 ^ 19))
    gridRadius_le_st20Radius_127
    (headWord D.pts 4096 (Polynomial.X ^ 129 - Polynomial.X ^ 128))
  have := hcon (headWord D.pts 4096 (Polynomial.X ^ 129 - Polynomial.X ^ 128))
  have hgt := gt_127_choose_127_64
  omega

end Smooth

end Ceiling

end Proxigap.Domain
