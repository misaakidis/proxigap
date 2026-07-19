/-
Proxigap: the tilted decoupling — constant-weight fiber ≤ tilted fiber weight.

The fixed-`w` list bound (`notes/halasz_w2_proof.md §6.2`,
`kernel_synthesis.md §"fixed w is now closed"`) turns the tilted (Bernoulli-`q`)
anti-concentration `ρ_tilt` into the constant-weight-`m` max fiber `Λ_max` by a
step the note calls "the decoupling (a tautology)":

  `X_z · q^m (1−q)^{s−m} = Pr_η[Σ η_a v_a = z, wt = m] ≤ Pr_η[Σ η_a v_a = z] ≤ ρ_tilt`.

This module machine-checks that step as a pure `Finset`/real inequality — no
measure theory: the tilted weight of a fiber `z` is `ρ(z) = ∑_{φ M = z} wt(M)`
with `wt(M) = q^{|M|}(1−q)^{N−|M|}`, and the `m`-subsets summing to `z` are a
subset of *all* subsets summing to `z`, each contributing exactly
`q^m (1−q)^{N−m} ≥ 0`.  Hence `X_z · q^m(1−q)^{N−m} ≤ ρ(z)`, i.e.
`X_z ≤ ρ(z)/(q^m(1−q)^{N−m})` — the whole assembler-independent packaging of the
fixed-`w` bound, taking the tilted anti-concentration (the Halász output, on
paper) as its input `B ≥ ρ(z)`.  The map `φ` is arbitrary: additivity is not used
by the decoupling, only nonnegativity of the weights.

Standard axioms only.  Isolated module (`Proxigap.Basic`), not root-wired.
-/
import Proxigap.Basic

set_option linter.unusedSectionVars false

namespace Proxigap

open Finset

variable {ι G : Type*} [Fintype ι] [DecidableEq ι] [DecidableEq G]

/-- The Bernoulli-`q` weight of a subset `M`: `q^{|M|}(1−q)^{N−|M|}`, `N = |ι|`. -/
noncomputable def tiltWeight (q : ℝ) (M : Finset ι) : ℝ :=
  q ^ M.card * (1 - q) ^ (Fintype.card ι - M.card)

/-- The constant-weight-`m` fiber count of a map `φ` at `z`: the number of
`m`-element subsets `M` with `φ M = z`. -/
noncomputable def fiberCount (φ : Finset ι → G) (m : ℕ) (z : G) : ℕ :=
  ((univ.powerset).filter (fun M => M.card = m ∧ φ M = z)).card

/-- The tilted weight of the whole fiber `z`: the total Bernoulli-`q` weight of
all subsets `M` (any size) with `φ M = z` — the note's `ρ_tilt(z)`. -/
noncomputable def tiltFiber (φ : Finset ι → G) (q : ℝ) (z : G) : ℝ :=
  ∑ M ∈ (univ.powerset).filter (fun M => φ M = z), tiltWeight q M

theorem tiltWeight_nonneg {q : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1) (M : Finset ι) :
    0 ≤ tiltWeight q M :=
  mul_nonneg (pow_nonneg hq0 _) (pow_nonneg (by linarith) _)

/-- **The decoupling (a tautology).**  The constant-weight-`m` fiber count times
the per-`m`-subset tilted weight is at most the whole tilted fiber weight:
`X_z · q^m(1−q)^{N−m} ≤ ρ_tilt(z)`.  Because the `m`-subsets with `φ M = z` sit
inside all subsets with `φ M = z`, and every weight is `≥ 0`. -/
theorem fiberCount_mul_le_tiltFiber {q : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (φ : Finset ι → G) (m : ℕ) (z : G) :
    (fiberCount φ m z : ℝ) * (q ^ m * (1 - q) ^ (Fintype.card ι - m))
      ≤ tiltFiber φ q z := by
  classical
  set A := (univ.powerset).filter (fun M => M.card = m ∧ φ M = z) with hA
  set B := (univ.powerset).filter (fun M => φ M = z) with hB
  have hAB : A ⊆ B := by
    rw [hA, hB]
    intro M hM
    rw [mem_filter] at hM ⊢
    exact ⟨hM.1, hM.2.2⟩
  have hconst : ∀ M ∈ A, tiltWeight q M = q ^ m * (1 - q) ^ (Fintype.card ι - m) := by
    intro M hM
    have hcard : M.card = m := ((mem_filter.mp hM).2).1
    rw [tiltWeight, hcard]
  calc (fiberCount φ m z : ℝ) * (q ^ m * (1 - q) ^ (Fintype.card ι - m))
      = ∑ _M ∈ A, q ^ m * (1 - q) ^ (Fintype.card ι - m) := by
        rw [fiberCount, ← hA, Finset.sum_const, nsmul_eq_mul]
    _ = ∑ M ∈ A, tiltWeight q M := (Finset.sum_congr rfl (fun M hM => (hconst M hM).symm))
    _ ≤ ∑ M ∈ B, tiltWeight q M :=
        Finset.sum_le_sum_of_subset_of_nonneg hAB
          (fun M _ _ => tiltWeight_nonneg hq0 hq1 M)
    _ = tiltFiber φ q z := by rw [tiltFiber, ← hB]

/-- **Max-fiber bound from tilted anti-concentration.**  Given any bound
`ρ_tilt(z) ≤ B` on the tilted fiber weight (the Halász output), the
constant-weight-`m` fiber count obeys `X_z ≤ B / (q^m(1−q)^{N−m})`.  With the
fixed-`w` diagonal-exact `ρ_tilt ≤ 32/s²` (`Proxigap.PowerSumRigidity` /
`DiagonalEnergy`) and `q = m/s`, this is `Λ_max ≤ poly(s)·max(1,A)`. -/
theorem fiberCount_le_of_tiltFiber_le {q : ℝ} (hq0 : 0 < q) (hq1 : q < 1)
    (φ : Finset ι → G) (m : ℕ) (z : G) {B : ℝ} (hB : tiltFiber φ q z ≤ B) :
    (fiberCount φ m z : ℝ) ≤ B / (q ^ m * (1 - q) ^ (Fintype.card ι - m)) := by
  have hpos : 0 < q ^ m * (1 - q) ^ (Fintype.card ι - m) :=
    mul_pos (pow_pos hq0 _) (pow_pos (by linarith) _)
  rw [le_div_iff₀ hpos]
  exact le_trans (fiberCount_mul_le_tiltFiber hq0.le hq1.le φ m z) hB

end Proxigap
