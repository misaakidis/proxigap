/-
Proxigap: the tower-induction step lemma as a named conditional interface.

`SESSION_2026-07-19_FINDINGS.md §14.3` + `notes/tower_induction_lemma.md §9`: the
multiplicative step `E(v+1) ≤ C·E v` is **[REFUTED]** (12/24 primes: a
characteristic-zero level-`(v−1)` match lifts to a positive level-`v` excess, an
inhomogeneous channel that does not scale with `E v`).  The honest recursion is
**affine** and the favourable regime is a rate `≤ 1`, which `TowerInduction.lean`
proves gives only *logarithmic* accumulation (`tower_excess_affine_log`).

This module packages the **sole remaining open input** as one named predicate and
states the conditional conclusion in the domain size `s = 2^v`, so the open target
is exposed precisely and everything downstream is machine-checked.

`LiftingStep E C A` is the target: the per-level excess `E` lifts affinely with an
absolute rate `C ≤ 1` and an absolute offset `A`, **uniformly in the prime**.  Its
mathematical content (per §14.3) is a *relative degree-2* statement — the
splitting/inertia of a prime `𝔭` in the quadratic extension
`ℚ(ζ_s)/ℚ(ζ_{s/2})`, the relative norm a binary form — i.e. **local, bounded, not a
global cyclotomic claim**.  It is the same species of input as the Weil bound in
`InteriorBound.lean`: carried as a hypothesis, not invented.  The base case
`E 0 ≤ B` is a finite `native_decide`-scale check once the concrete `E` is pinned.

Given `LiftingStep`, the total excess is `≤ B + A·log₂ s` — logarithmic in `s`,
hence trivially inside the conjecture's `poly(s)` slack.

Standard axioms only.  Leaf module (imports `TowerInduction`); not root-wired.
-/
import Proxigap.TowerInduction

namespace Proxigap

open Finset

/-- **The sole open input of the tower-induction proof shape.**  The per-level
excess sequence `E` lifts affinely with absolute rate `C ≤ 1` and absolute offset
`A ≥ 0`: `E(v+1) ≤ C·E v + A` for every level `v` (and every prime — the
uniformity is what makes it load-bearing, `tower_growing_rate_superpoly`).  This is
the relative-quadratic lifting bound of `FINDINGS §14.3`; everything else in the
proof shape is proved. -/
def LiftingStep (E : ℕ → ℝ) (C A : ℝ) : Prop :=
  0 ≤ C ∧ C ≤ 1 ∧ 0 ≤ A ∧ ∀ v, E (v + 1) ≤ C * E v + A

/-- **The conditional (level form).**  `LiftingStep` gives logarithmic
accumulation: `E v ≤ B + A·v`.  (Reduces to `tower_excess_affine_log`.) -/
theorem excess_le_of_liftingStep {E : ℕ → ℝ} {C A B : ℝ}
    (h : LiftingStep E C A) (hbase : E 0 ≤ B) (hB : 0 ≤ B) (v : ℕ) :
    E v ≤ B + A * v := by
  obtain ⟨hC0, hC1, hA, hstep⟩ := h
  exact tower_excess_affine_log hC0 hC1 hA hbase hB hstep v

/-- **The conditional (domain-size form).**  For a smooth domain of size
`s = 2^v`, `LiftingStep` gives `E v ≤ B + A·log₂ s` — *logarithmic* in `s`. -/
theorem excess_le_log_of_liftingStep {E : ℕ → ℝ} {C A B : ℝ}
    (h : LiftingStep E C A) (hbase : E 0 ≤ B) (hB : 0 ≤ B) {s v : ℕ}
    (hs : s = 2 ^ v) : E v ≤ B + A * (Nat.log 2 s : ℝ) := by
  have hlog : Nat.log 2 s = v := by rw [hs]; exact Nat.log_pow (by norm_num) v
  rw [hlog]
  exact excess_le_of_liftingStep h hbase hB v

/-- **The conditional (poly slack).**  `LiftingStep` puts the excess inside the
conjecture's `poly(s)` budget: `E v ≤ B + A·s` (indeed far inside — the true bound
is logarithmic).  This is the endpoint the whole shape targets: the excess is
polynomial in `s`, so `Λ_max ≤ poly(s)·max(1,A)` survives the tower. -/
theorem excess_le_poly_of_liftingStep {E : ℕ → ℝ} {C A B : ℝ}
    (h : LiftingStep E C A) (hbase : E 0 ≤ B) (hB : 0 ≤ B) {s v : ℕ}
    (hs : s = 2 ^ v) : E v ≤ B + A * (s : ℝ) := by
  have hle := excess_le_of_liftingStep h hbase hB v
  obtain ⟨_, _, hA, _⟩ := h
  have hvs : (v : ℝ) ≤ (s : ℝ) := by
    rw [hs]; exact_mod_cast (Nat.lt_two_pow_self (n := v)).le
  nlinarith [mul_le_mul_of_nonneg_left hvs hA]

end Proxigap
