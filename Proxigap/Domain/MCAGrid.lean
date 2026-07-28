/-
# Proxigap.Domain.MCAGrid — the grid repair, on the MCA side

`G-TRANSCRIPTION` was closed on the **list** side only.  `PerCode` proved that the
paper's resolution requirement has no solution as literally written, and repaired
it by quantifying over the grid `δ ∈ {0, 1/n, …, 1}` that [ABF26] Remark 4.2
states explicitly.  The MCA side was left with `MCABoundHoldsFor` and nothing
else: no analogue of `IsDeltaStarGrid`, and `Proxigap.GrandMCAChallengeAnswer`
stated and never used.

This module supplies the missing half.

## The same pathology, for the same reason

`ε_mca(C,δ)` sees `δ` only through the condition `|S| ≥ (1−δ)·n` on witness sets,
and `|S|` is an integer.  So the bad-challenge set — and hence `mcaBadFrac` — is
**constant on each grid interval** `[j/n, (j+1)/n)` (`mcaBadFrac_congr` plus
`threshold_grid`), exactly
as `listSize` is.  Consequently:

* `no_isMCADeltaStar` — no `δ*` satisfies the paper's MCA resolution
  requirement, for any code.  The admissible set is a union of half-open
  intervals and has no maximum in `ℚ`.
* `IsMCADeltaStarGrid` — the repair, matching `PerCode.IsDeltaStarGrid` term for
  term.
* `exists_isMCADeltaStarGrid` — and it exists, as soon as `δ = 0` is admissible
  (`MCA.mcaBoundHoldsFor_zero_iff`: iff `ε·|F| ≥ 1`) and some radius is not.

## And the uniform target

`not_grandMCAChallengeAnswer_of_not_attained` is the MCA twin of
`Capacity.not_grandListChallengeAnswer_of_not_attained`: if the supremum of the
admissible set is not attained then the boxed MCA challenge has no answer at all.
That is a statement about the formalization, not about codes — the challenge asks
for a maximum of a down-set of `ℚ`, and a down-set need not have one.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.MCA

namespace Proxigap.Domain

open Finset

/-! ## 1. `ε_mca` sees only the integer threshold -/

section Grid

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [DecidableEq ι] [DecidableEq F] in
/-- **`ε_mca` depends on `δ` only through which cardinalities count as large.**

The definition constrains witness sets by `|S| ≥ (1−δ)·n`, and `|S|` ranges over
integers, so two radii with the same integer threshold give the same bad set. -/
theorem mcaBadFrac_congr (C : Set (ι → F)) {δ δ' : ℚ}
    (h : ∀ s : ℕ, ((1 - δ) * (Fintype.card ι : ℚ) ≤ (s : ℚ)
                ↔ (1 - δ') * (Fintype.card ι : ℚ) ≤ (s : ℚ)))
    (f₁ f₂ : ι → F) :
    Proxigap.mcaBadFrac C δ f₁ f₂ = Proxigap.mcaBadFrac C δ' f₁ f₂ := by
  classical
  unfold Proxigap.mcaBadFrac
  congr 1
  norm_cast
  congr 1
  refine Finset.filter_congr fun γ _ => ?_
  constructor
  · rintro ⟨S, hS, h1, h2⟩
    exact ⟨S, (h S.card).mp hS, h1, h2⟩
  · rintro ⟨S, hS, h1, h2⟩
    exact ⟨S, (h S.card).mpr hS, h1, h2⟩

/-- **The threshold is constant on a grid interval.**  For `j/n ≤ δ < (j+1)/n`,
an integer `s` clears `(1−δ)·n` exactly when it clears `n − j`. -/
theorem threshold_grid {n j : ℕ} (hn : 0 < n) {δ : ℚ}
    (hlo : (j : ℚ) / (n : ℚ) ≤ δ) (hhi : δ < ((j : ℚ) + 1) / (n : ℚ)) (s : ℕ) :
    ((1 - δ) * (n : ℚ) ≤ (s : ℚ)) ↔ ((n : ℚ) - (j : ℚ) ≤ (s : ℚ)) := by
  have hnQ : (0 : ℚ) < (n : ℚ) := by exact_mod_cast hn
  have hj : (j : ℚ) ≤ δ * (n : ℚ) := by
    rw [div_le_iff₀ hnQ] at hlo; exact hlo
  have hj1 : δ * (n : ℚ) < (j : ℚ) + 1 := by
    rw [lt_div_iff₀ hnQ] at hhi; exact hhi
  constructor
  · intro hs
    have hgt : (n : ℚ) - (j : ℚ) - 1 < (s : ℚ) := by nlinarith
    have hz : ((n : ℤ) - (j : ℤ) - 1 : ℤ) < (s : ℤ) := by exact_mod_cast hgt
    have hz' : ((n : ℤ) - (j : ℤ) : ℤ) ≤ (s : ℤ) := by omega
    exact_mod_cast hz'
  · intro hs
    nlinarith

end Grid

/-! ## 2. The per-code MCA predicate is a grid predicate -/

section PerCodeMCA

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **`MCABoundHoldsFor` only sees the grid.** -/
theorem mcaBoundHoldsFor_iff_grid {L : Finset F} {k : ℕ} {ε : ℚ} (hL : 0 < L.card)
    {j : ℕ} {δ : ℚ} (hlo : (j : ℚ) / (L.card : ℚ) ≤ δ)
    (hhi : δ < ((j : ℚ) + 1) / (L.card : ℚ)) :
    MCABoundHoldsFor F L k δ ε ↔ MCABoundHoldsFor F L k ((j : ℚ) / (L.card : ℚ)) ε := by
  have hcard : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hgrid : ∀ s : ℕ,
      ((1 - δ) * (Fintype.card ↥L : ℚ) ≤ (s : ℚ)
        ↔ (1 - (j : ℚ) / (L.card : ℚ)) * (Fintype.card ↥L : ℚ) ≤ (s : ℚ)) := by
    intro s
    rw [hcard]
    rw [threshold_grid hL hlo hhi s]
    have hnQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
    constructor
    · intro hs; field_simp; linarith
    · intro hs; field_simp at hs; linarith
  unfold MCABoundHoldsFor Proxigap.MCAErrorLE
  constructor
  · intro h f₁ f₂
    rw [← mcaBadFrac_congr (Proxigap.RSCode F L k) hgrid f₁ f₂]
    exact h f₁ f₂
  · intro h f₁ f₂
    rw [mcaBadFrac_congr (Proxigap.RSCode F L k) hgrid f₁ f₂]
    exact h f₁ f₂

/-! ## 3. The paper's MCA requirement has no solution -/

/-- **The per-code MCA resolution requirement**, transcribed literally: `δ*` is
admissible and no larger radius is. -/
def IsMCADeltaStar (F : Type*) [Field F] [Fintype F] [DecidableEq F]
    (L : Finset F) (k : ℕ) (δstar : ℚ) : Prop :=
  MCABoundHoldsFor F L k δstar Proxigap.εstar ∧
    ∀ δ : ℚ, δstar < δ → ¬ MCABoundHoldsFor F L k δ Proxigap.εstar

/-- **No `δ*` satisfies it, for any code** — the MCA twin of
`PerCode.no_isDeltaStar`.

If `δ*` is admissible then so is every slightly larger radius in the same grid
interval, which violates the second clause; if it is not admissible the first
clause fails. -/
theorem no_isMCADeltaStar {L : Finset F} {k : ℕ} (hL : 0 < L.card)
    {δstar : ℚ} (hδ0 : 0 ≤ δstar) : ¬ IsMCADeltaStar F L k δstar := by
  rintro ⟨h1, h2⟩
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  set j : ℕ := ⌊δstar * (L.card : ℚ)⌋₊ with hjdef
  have hprod : (0 : ℚ) ≤ δstar * (L.card : ℚ) := by positivity
  have hjle : (j : ℚ) ≤ δstar * (L.card : ℚ) := Nat.floor_le hprod
  have hjlt : δstar * (L.card : ℚ) < (j : ℚ) + 1 := Nat.lt_floor_add_one _
  have hlo : (j : ℚ) / (L.card : ℚ) ≤ δstar := by rw [div_le_iff₀ hN]; exact hjle
  have hhi : δstar < ((j : ℚ) + 1) / (L.card : ℚ) := by rw [lt_div_iff₀ hN]; exact hjlt
  obtain ⟨δ, hd1, hd2⟩ := exists_between hhi
  refine h2 δ hd1 ?_
  rw [mcaBoundHoldsFor_iff_grid hL (le_trans hlo hd1.le) hd2]
  exact (mcaBoundHoldsFor_iff_grid hL hlo hhi).mp h1

/-! ## 4. The repair -/

/-- **The grid version of the MCA resolution requirement**: the largest index `j`
with `j/n` admissible.  Matches `PerCode.IsDeltaStarGrid` term for term. -/
def IsMCADeltaStarGrid (F : Type*) [Field F] [Fintype F] [DecidableEq F]
    (L : Finset F) (k : ℕ) (j : ℕ) : Prop :=
  MCABoundHoldsFor F L k ((j : ℚ) / (L.card : ℚ)) Proxigap.εstar ∧
    ∀ i : ℕ, j < i →
      ¬ MCABoundHoldsFor F L k ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar

theorem mcaBoundHoldsFor_antitone {L : Finset F} {k : ℕ} {δ δ' ε : ℚ}
    (h : δ' ≤ δ) (H : MCABoundHoldsFor F L k δ ε) : MCABoundHoldsFor F L k δ' ε :=
  mcaErrorLE_antitone (Proxigap.RSCode F L k) h H

/-- **And it exists.**  As soon as `δ = 0` is admissible — by
`MCA.mcaBoundHoldsFor_zero_iff` that is exactly `ε*·|F| ≥ 1`, the paper's own
side condition — and some radius is not, there is a largest admissible index. -/
theorem exists_isMCADeltaStarGrid {L : Finset F} {k : ℕ} (hL : 0 < L.card)
    (h0 : MCABoundHoldsFor F L k 0 Proxigap.εstar)
    (hbad : ∃ i : ℕ, ¬ MCABoundHoldsFor F L k ((i : ℚ) / (L.card : ℚ))
      Proxigap.εstar) :
    ∃ j : ℕ, IsMCADeltaStarGrid F L k j := by
  classical
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  obtain ⟨i₀, hi₀⟩ := hbad
  have hfind := Nat.find_spec (p := fun i => ¬ MCABoundHoldsFor F L k
    ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩
  set N := Nat.find (p := fun i => ¬ MCABoundHoldsFor F L k
    ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩ with hNdef
  have hNpos : 0 < N := by
    rcases Nat.eq_zero_or_pos N with h | h
    · exfalso
      rw [h] at hfind
      simp only [Nat.cast_zero, zero_div] at hfind
      exact hfind h0
    · exact h
  refine ⟨N - 1, ?_, ?_⟩
  · have := Nat.find_min (p := fun i => ¬ MCABoundHoldsFor F L k
      ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩ (m := N - 1) (by omega)
    simpa using this
  · intro i hi
    have hNi : N ≤ i := by omega
    intro hcon
    refine hfind (mcaBoundHoldsFor_antitone ?_ hcon)
    gcongr

end PerCodeMCA

/-! ## 5. The uniform MCA target, which was stated and never used -/

section Uniform

/-- `MCABoundHolds` is antitone in the radius, so the admissible set is a
down-set and `GrandMCAChallengeAnswer ρ δ*` says exactly that `δ*` is its
**maximum**. -/
theorem mcaBoundHolds_antitone {ρ ε : ℚ} {δ δ' : ℚ} (h : δ' ≤ δ)
    (H : Proxigap.MCABoundHolds ρ δ ε) : Proxigap.MCABoundHolds ρ δ' ε := by
  obtain ⟨Q₀, hQ⟩ := H
  exact ⟨Q₀, fun F _ _ _ hcard L hL k hk =>
    mcaErrorLE_antitone (Proxigap.RSCode F L k) h (hQ F hcard L hL k hk)⟩

/-- **If the supremum is not attained, the boxed MCA challenge has no answer** —
the twin of `Capacity.not_grandListChallengeAnswer_of_not_attained`.

A statement about the formalization, not about codes: the challenge asks for a
maximum of a down-set of `ℚ`, and a down-set need not have one. -/
theorem not_grandMCAChallengeAnswer_of_not_attained {ρ : ℚ} {c : ℚ}
    (hbelow : ∀ δ : ℚ, δ < c → Proxigap.MCABoundHolds ρ δ Proxigap.εstar)
    (hat : ¬ Proxigap.MCABoundHolds ρ c Proxigap.εstar) (δstar : ℚ) :
    ¬ Proxigap.GrandMCAChallengeAnswer ρ δstar := by
  rintro ⟨h1, h2⟩
  rcases lt_or_ge δstar c with hlt | hge
  · obtain ⟨δ, hδ1, hδ2⟩ := exists_between hlt
    exact h2 δ hδ1 (hbelow δ hδ2)
  · exact hat (mcaBoundHolds_antitone hge h1)

end Uniform

end Proxigap.Domain
