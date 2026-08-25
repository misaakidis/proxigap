/-
# TerminalLean.Chain.Slack — THE_PROOF §6–§7: pin or pay, and the slack law

**What this file says, in plain mathematics.**  `THE_PROOF.md` §6 and §7 are the
bookkeeping that makes the descent *terminate*.  One fold sends

```text
    mass  m ↦ m' = (m − u)/2      (the carry `u` is spent, the rest halves)
    rung  a ↦ a' = (a + u)/2      (the rung renormalizes)
```

and the **slack** `σ = m − a` therefore obeys

> ### `σ′ = σ/2 − u` — every fold at least halves the slack, and carry eats it further.

Four statements, all arithmetic:

| THE_PROOF | statement | Lean |
|---|---|---|
| §7 | the slack law, division-free: `2σ′ = σ − 2u` | `slack_renormalization` |
| §6 | pinned (`u ≤ a`): the rung does not grow, and halves at `u = 0` | `pinned_rung_le`, `pinned_rung_zero_carry` |
| §6 ↔ §7 | the free case's rate-two payment **is** the carry term | `free_payment_eq_carry` |
| §7 | termination: the slack is non-positive after `⌈log₂σ₀⌉` folds | `slack_terminates` |

**Why these are the last bookkeeping.**  §7's dichotomy — *corner or emptiness*
— is only a dichotomy because the slack cannot stay positive forever;
`slack_terminates` is that fact, and `Chain/Corner` is what happens when it
lands.  §6's two branches are then the two ways a level spends its carry, and
`free_payment_eq_carry` checks that the two sections' formulas (`σ/2 − a − 2F`
with `F = max(0,(u−a)/2)`, and `σ/2 − u`) are the same number — a consistency
the prose asserts by writing both.

**Scope.**  Pure integer arithmetic (`ℤ`, so that overshoot `σ < 0` is
expressible).  Nothing here knows what a configuration is; these are the
recursion's parameters, and the statements that make its induction well-founded.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Tactic

namespace TerminalLean.Chain

/-! ### §7 — the slack law -/

/-- **The slack law** (THE_PROOF §7), division-free.  With `2m' = m − u` (the
mass halves after the carry is spent) and `2a' = a + u` (the rung
renormalizes), the slack `σ = m − a` satisfies `2σ′ = σ − 2u`, i.e.

`σ′ = σ/2 − u`. -/
theorem slack_renormalization {m a u m' a' : ℤ} (hm : 2 * m' = m - u) (ha : 2 * a' = a + u) :
    2 * (m' - a') = (m - a) - 2 * u := by
  linarith

/-- **Every fold at least halves the slack.**  Carry is non-negative, so the
renormalized slack is at most half the old one. -/
theorem two_mul_slack_le {m a u m' a' : ℤ} (hu : 0 ≤ u) (hm : 2 * m' = m - u)
    (ha : 2 * a' = a + u) :
    2 * (m' - a') ≤ m - a := by
  have := slack_renormalization hm ha
  linarith

/-! ### §6 — pin or pay -/

/-- **Pinned** (`u ≤ a`): the rung does not grow.  `a ↦ (a+u)/2 ≤ a`. -/
theorem pinned_rung_le {a u a' : ℤ} (hu : u ≤ a) (ha : 2 * a' = a + u) : a' ≤ a := by
  linarith

/-- At zero carry the rung **halves** — THE_PROOF §5's parenthesis, "*at `u = 0`
the stack is the `A`-rows alone: the cell-closed halving `a ↦ a/2`*". -/
theorem pinned_rung_zero_carry {a a' : ℤ} (ha : 2 * a' = a + 0) : 2 * a' = a := by
  linarith

/-- **The free case pays exactly the carry** (THE_PROOF §6 ↔ §7).  With
`F = (u−a)/2` the number of free window slots, the rate-two payment `a + 2F`
*is* the carry `u`, so §6's `σ′ = σ/2 − a − 2F` and §7's `σ′ = σ/2 − u` are the
same number. -/
theorem free_payment_eq_carry {a u F : ℤ} (hF : 2 * F = u - a) : a + 2 * F = u := by
  linarith

/-- The two sections' formulas agree, written out. -/
theorem free_slack_eq {σ a u F σ' : ℤ} (hF : 2 * F = u - a)
    (h6 : 2 * σ' = σ - 2 * a - 4 * F) : 2 * σ' = σ - 2 * u := by
  linarith

/-! ### §7 — termination -/

/-- **The telescope terminates.**  If each fold at least halves the slack
(`2σ_{k+1} ≤ σ_k`, which is `two_mul_slack_le`), then after `k` folds
`2^k·σ_k ≤ σ_0`; so once `2^k > σ_0` the slack is **non-positive** — the corner
(`σ = 0`) or overshoot (`σ < 0`) of §7.  `⌈log₂σ₀⌉` folds suffice. -/
theorem slack_pow_le (σ : ℕ → ℤ) (hstep : ∀ k, 2 * σ (k + 1) ≤ σ k) :
    ∀ k, 2 ^ k * σ k ≤ σ 0 := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
      have h : (2 : ℤ) ^ k * (2 * σ (k + 1)) ≤ 2 ^ k * σ k :=
        mul_le_mul_of_nonneg_left (hstep k) (by positivity)
      calc (2 : ℤ) ^ (k + 1) * σ (k + 1) = 2 ^ k * (2 * σ (k + 1)) := by ring
        _ ≤ 2 ^ k * σ k := h
        _ ≤ σ 0 := ih

/-- **Termination, in the form §7 uses it.**  If the slack halves at every fold
and `σ_0 < 2^k`, then `σ_k ≤ 0`: within `⌈log₂σ₀⌉` folds every telescope has
reached a corner or overshot. -/
theorem slack_terminates (σ : ℕ → ℤ) (hstep : ∀ k, 2 * σ (k + 1) ≤ σ k) {k : ℕ}
    (hk : σ 0 < 2 ^ k) : σ k ≤ 0 := by
  by_contra hcon
  rw [not_le] at hcon
  have h1 : (2 : ℤ) ^ k * σ k ≤ σ 0 := slack_pow_le σ hstep k
  have h2 : (2 : ℤ) ^ k * 1 ≤ 2 ^ k * σ k :=
    mul_le_mul_of_nonneg_left hcon (by positivity)
  omega

end TerminalLean.Chain
