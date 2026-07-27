/-
# Proxigap.Domain.Condensate — the free lower bound, and why capacity is refuted

Corpus claims `MILE.SEED.SANDWICH` (the `Λ₀ ≤ Λ_max` half) and `CAP.FALSE`.

A union of `t` full blocks is an `m = t·d` subset of the domain with syndrome
`0` (`Proxigap.Domain.Vanishing`), and distinct block sets give distinct
subsets.  So the syndrome fibre over `0` contains `C(B, t)` members for free:

```text
        C(B, t)  ≤  Λ_max(t·d, w)          for every  t ≤ B = n/d,  w < d .
```

This is the **condensate**: the structured part of the list, present in every
instance, requiring no arithmetic coincidence at all.  It is the reason
`notes/WHERE_THE_GAPS_ARE.md` records `CAP.FALSE` — *capacity is disproved, not
open*.  `lambdaMax_exp_lower` makes that mechanism a theorem: at the middle
`t = B/2` the condensate is `> 2^B / B`, **exponential in the number of
blocks**, and `B = n/d₀ → ∞` as the gap `γ ↦ 0`.  So `Λ_max = poly(n)` fails
near capacity for a completely explicit reason, and the open window is
genuinely a *window* — bounded below by Johnson and above by this.

The matching upper half of the sandwich (`Λ_max ≤ 2^B · Ψ`) needs the
*uniqueness* of the seed decomposition and is not proved here; what is proved
here is the half that closes a region.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Vanishing
import Mathlib.Data.Nat.Choose.Central

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. Unions of full blocks -/

/-- The union of the blocks indexed by `J ⊆ range B`. -/
def blockUnion (d : ℕ) (J : Finset ℕ) : Finset F := J.biUnion (D.block d)

theorem blockUnion_subset_pts (d : ℕ) (J : Finset ℕ) :
    D.blockUnion d J ⊆ D.pts := by
  intro x hx
  obtain ⟨j, _, hj⟩ := Finset.mem_biUnion.mp hx
  exact D.block_subset_pts d j hj

theorem blockUnion_pairwiseDisjoint {d : ℕ} {J : Finset ℕ} (hd : d ∣ D.n)
    (hJ : ∀ j ∈ J, j < D.blockCount d) :
    (J : Set ℕ).PairwiseDisjoint (D.block d) := fun a ha b hb hab =>
  D.block_disjoint hd (hJ a ha) (hJ b hb) hab

theorem card_blockUnion {d : ℕ} {J : Finset ℕ} (hd : d ∣ D.n)
    (hJ : ∀ j ∈ J, j < D.blockCount d) :
    (D.blockUnion d J).card = J.card * d := by
  rw [blockUnion, Finset.card_biUnion (fun a ha b hb hab =>
    D.block_disjoint hd (hJ a ha) (hJ b hb) hab)]
  rw [Finset.sum_congr rfl fun j hj => D.card_block hd (hJ j hj), Finset.sum_const,
    smul_eq_mul]

/-- **A union of full blocks carries the zero syndrome.** -/
theorem Ew_blockUnion {d w : ℕ} {J : Finset ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hJ : ∀ j ∈ J, j < D.blockCount d) :
    Rigidity.Ew w (D.blockUnion d J) = 0 := by
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  funext i
  have hi : (i : ℕ) + 1 ≤ w := by have := i.isLt; omega
  have hdr : ¬ d ∣ ((i : ℕ) + 1) := fun hdvd =>
    absurd (Nat.le_of_dvd (by omega) hdvd) (by omega)
  simp only [Ew_apply, blockUnion]
  rw [psum_biUnion (D.blockUnion_pairwiseDisjoint hd hJ)]
  exact Finset.sum_eq_zero fun j _ => D.psum_block_eq_zero hd hd0 hdr

/-- **Distinct block sets give distinct unions.**  Blocks are nonempty and
pairwise disjoint, so `J ↦ ⋃_{j ∈ J} g^j μ_d` is injective on subsets of
`range B`. -/
theorem blockUnion_injOn {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    {J J' : Finset ℕ} (hJ : ∀ j ∈ J, j < D.blockCount d)
    (hJ' : ∀ j ∈ J', j < D.blockCount d)
    (heq : D.blockUnion d J = D.blockUnion d J') : J = J' := by
  have key : ∀ (K K' : Finset ℕ), (∀ j ∈ K, j < D.blockCount d) →
      (∀ j ∈ K', j < D.blockCount d) →
      D.blockUnion d K = D.blockUnion d K' → K ⊆ K' := by
    intro K K' hK hK' hKK j hj
    obtain ⟨x, hx⟩ := D.block_nonempty (d := d) (j := j) hd0
    have hxU : x ∈ D.blockUnion d K := Finset.mem_biUnion.mpr ⟨j, hj, hx⟩
    rw [hKK] at hxU
    obtain ⟨j', hj', hxj'⟩ := Finset.mem_biUnion.mp hxU
    by_cases hjj : j = j'
    · exact hjj ▸ hj'
    · exact absurd hxj' (Finset.disjoint_left.mp
        (D.block_disjoint hd (hK j hj) (hK' j' hj') hjj) hx)
  exact Finset.Subset.antisymm (key J J' hJ hJ' heq) (key J' J hJ' hJ heq.symm)

/-! ## 2. The condensate bound -/

/-- **`C(B, t) ≤ Λ_max(t·d, w)`** — the condensate.  Choosing `t` of the `B`
blocks produces `C(B, t)` distinct `t·d`-subsets of the domain, all with
syndrome `0`.  No arithmetic input; it holds for every field, every `p`, every
instance.  This is the `Λ₀ ≤ Λ_max` half of the sandwich
(`MILE.SEED.SANDWICH`). -/
theorem choose_le_lambdaMax [Fintype F] {d w t : ℕ} (hd : d ∣ D.n) (hw : w < d) :
    (D.blockCount d).choose t ≤ D.lambdaMax (t * d) w := by
  classical
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  set P := ((range (D.blockCount d)).powersetCard t) with hP
  have hmemJ : ∀ J ∈ P, (∀ j ∈ J, j < D.blockCount d) ∧ J.card = t := by
    intro J hJ
    rw [hP, Finset.mem_powersetCard] at hJ
    exact ⟨fun j hj => mem_range.mp (hJ.1 hj), hJ.2⟩
  -- the image of `P` under `blockUnion` sits inside the fibre over `0`
  have hsub : P.image (D.blockUnion d) ⊆ D.fibre (t * d) w 0 := by
    intro M hM
    obtain ⟨J, hJP, rfl⟩ := Finset.mem_image.mp hM
    obtain ⟨hJlt, hJcard⟩ := hmemJ J hJP
    rw [mem_fibre]
    exact ⟨⟨D.blockUnion_subset_pts d J, by rw [D.card_blockUnion hd hJlt, hJcard]⟩,
      D.Ew_blockUnion hd hw hJlt⟩
  -- and `blockUnion` is injective on `P`
  have hcard : (P.image (D.blockUnion d)).card = (D.blockCount d).choose t := by
    rw [Finset.card_image_of_injOn, hP, Finset.card_powersetCard, Finset.card_range]
    intro J hJ J' hJ' hEq
    exact D.blockUnion_injOn hd hd0 (hmemJ J hJ).1 (hmemJ J' hJ').1 hEq
  rw [← hcard]
  exact D.card_le_lambdaMax hsub

/-! ## 3. `CAP.FALSE` — the condensate is exponential in the block count -/

/-- **The condensate is exponential in `B`** (`CAP.FALSE`, mechanism).  At the
middle of the block range, `Λ_max > 4^t / t = 2^B / (B/2)`.

`B = n/d₀` grows without bound as the gap to capacity shrinks, so `Λ_max` is
*not* `poly(n)` there: the grand-challenge question is only open in a window
bounded above by this, not up to capacity.  The corpus records the same
conclusion from its own classification (`Λ₀ = 2^{(H(ρ)/2)(1/γ)}`); this is the
clean unconditional shadow of it. -/
theorem lambdaMax_exp_lower [Fintype F] {d w t : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hB : D.blockCount d = 2 * t) (ht : 4 ≤ t) :
    4 ^ t < t * D.lambdaMax (t * d) w := by
  have hcb : Nat.centralBinom t = (D.blockCount d).choose t := by
    rw [hB, Nat.centralBinom]
  have hle : (D.blockCount d).choose t ≤ D.lambdaMax (t * d) w :=
    D.choose_le_lambdaMax hd hw
  calc 4 ^ t < t * Nat.centralBinom t := Nat.four_pow_lt_mul_centralBinom t ht
    _ = t * (D.blockCount d).choose t := by rw [hcb]
    _ ≤ t * D.lambdaMax (t * d) w := Nat.mul_le_mul_left _ hle

end Smooth

end Proxigap.Domain
