/-
Proxigap: additive energy bounds the number of distinct sums.

The annealed direction of the energy → admissibility bridge, joining the
parallel session's `Proxigap.additiveEnergy` (the two-fluid energy law,
`EnergyIdentity.lean`) to the attack's bad-challenge count.

The classical Cauchy–Schwarz inequality `|G|⁴ ≤ |G+G|·E⁺(G)` (Mathlib's
`Finset.le_card_add_mul_addEnergy`) lower-bounds the number of *distinct
pairwise sums* of `G` by `|G|⁴/E⁺(G)`.  Distinct sums are exactly the bad
challenges of the KKH attack (`Proxigap.KKH`); via the two-fluid law
`E⁺(μ_s) = 3s² − 3s + 24s·V₄` (condensate ≈ `3s²`) this reads
`|G+G| ≳ s²/3`.  It is the same discrete Cauchy–Schwarz
(`sq_sum_le_card_mul_sum_sq`) behind the Johnson bound and Paley–Zygmund —
the annealed second moment, here on the sum-representation function.

**Scope (honest).**  This is the *pairwise* (`r = 2`) Cauchy–Schwarz end of
the bridge only: energy ↔ `|G+G|`.  To *use* it as a distinct-sums lower
bound one still needs an *upper* bound on `E⁺` (the condensate `3s²` in the
generic regime — from `EnergyIdentity`).  The `r`-fold subset-sum coverage
the full KKH / admissibility attack needs is the higher-moment analogue and
is **not** proved here (§7 of `proximity_prize_report.md`).
-/
import Proxigap.EnergyIdentity
import Mathlib.Combinatorics.Additive.Energy

namespace Proxigap

open Finset
open scoped Combinatorics.Additive Pointwise

variable {F : Type*} [Field F] [DecidableEq F]

/-- The parallel session's `additiveEnergy` (quadruples `(a,b,c,d) ∈ G⁴`
with `a+b = c+d`) agrees with Mathlib's `Finset.addEnergy G G` (quadruples
with `a₁+b₁ = a₂+b₂`), via the coordinate-swap involution
`((a,b),(c,d)) ↦ ((a,c),(b,d))`. -/
theorem additiveEnergy_eq_addEnergy (G : Finset F) :
    additiveEnergy G = Finset.addEnergy G G := by
  classical
  unfold additiveEnergy Finset.addEnergy
  refine Finset.card_nbij'
    (fun p => ((p.1.1, p.2.1), (p.1.2, p.2.2)))
    (fun p => ((p.1.1, p.2.1), (p.1.2, p.2.2))) ?_ ?_ ?_ ?_
  · intro p hp
    simp only [Finset.coe_filter, Finset.mem_product, Set.mem_setOf_eq] at hp ⊢
    obtain ⟨⟨⟨ha, hb⟩, hc, hd⟩, hcond⟩ := hp
    exact ⟨⟨⟨ha, hc⟩, hb, hd⟩, hcond⟩
  · intro p hp
    simp only [Finset.coe_filter, Finset.mem_product, Set.mem_setOf_eq] at hp ⊢
    obtain ⟨⟨⟨ha, hb⟩, hc, hd⟩, hcond⟩ := hp
    exact ⟨⟨⟨ha, hc⟩, hb, hd⟩, hcond⟩
  · intro p _; simp
  · intro p _; simp

/-- **Energy → distinct sums (Cauchy–Schwarz bridge).**  The number of
distinct pairwise sums of `G` is at least `|G|⁴/E⁺(G)`:

    `|G|⁴ ≤ |G+G| · E⁺(G)`.

Distinct sums are the bad challenges of the KKH attack; via the two-fluid
law (condensate `E⁺(μ_s) ≈ 3s²`) this gives `|G+G| ≳ s²/3`.  Same discrete
Cauchy–Schwarz as the Johnson bound and Paley–Zygmund. -/
theorem card_pow_four_le_card_sumset_mul_energy (G : Finset F) :
    G.card ^ 4 ≤ (G + G).card * additiveEnergy G := by
  rw [additiveEnergy_eq_addEnergy]
  calc G.card ^ 4 = G.card ^ 2 * G.card ^ 2 := by ring
    _ ≤ (G + G).card * Finset.addEnergy G G := Finset.le_card_add_mul_addEnergy G G

end Proxigap
