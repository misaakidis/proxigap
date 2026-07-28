/-
# Proxigap.Domain.Threshold — a well-posed form of the prize target

`Proxigap.GrandListChallengeAnswer ρ m δ*` asks for the **maximum** of the
admissible set `A = {δ : ℚ | ListBoundHolds ρ m δ ε*}`.  `A` is a down-set
(`Capacity.listBoundHolds_antitone`), and a down-set need not have a maximum, so
the target may be unsatisfiable — `Capacity.not_grandListChallengeAnswer_of_not_attained`
shows it *is*, but only conditionally on non-attainment, which is itself open.

Per code the analogous defect is unconditional and was repaired by moving to the
grid (`PerCode.IsDeltaStarGrid`, `MCAGrid.IsMCADeltaStarGrid`).  That repair does
**not** transfer here: the uniform statement quantifies over every smooth domain
at the rate, so `δ` is not confined to any one grid.

## The repair: ask for the threshold, not the maximum

```text
    IsListThreshold ρ ε m c   :=   (∀ δ < c, δ admissible) ∧ (∀ δ > c, δ not admissible)
```

This says nothing about `c` itself, which is exactly the part that is ill-posed —
and it is **well-posed**: `exists_unique_isListThreshold` proves the threshold
exists and is unique as soon as some radius is admissible and some radius is not.

## Why it has to live in `ℝ`

The threshold is a supremum of rationals and need not be rational.  At `ρ = 1/2`
the known bracket is `1 − √(1/2) ≤ c ≤ 1/2`, whose lower end is irrational, so a
`ℚ`-valued repair would be no better posed than the original.  Stating it in `ℝ`
also buys a sharper refutation than the conditional one:
`not_grandListChallengeAnswer_of_irrational` — **if the threshold is irrational
the boxed challenge has no answer**, with no non-attainment hypothesis.

## What it fixes downstream

`Capacity.johnson_le_answer` and `Capacity.answer_le_capacity` are both
conditional on `GrandListChallengeAnswer ρ m δstar` — a hypothesis that may be
vacuous, in which case those theorems say nothing.  Restated for the threshold
they become **unconditional**:

```text
        1 − √ρ   ≤   c   ≤   1 − ρ            (johnson_le_threshold, threshold_le_capacity)
```

for every prize rate `ρ = 2^{−s}`, `s ≥ 1`, and every interleaving.  That is the
same bracket the repository has always quoted, now attached to an object that is
known to exist.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Capacity
import Mathlib.Analysis.SpecialFunctions.Sqrt

namespace Proxigap.Domain

open Finset

/-! ## 1. The admissible set and the threshold -/

/-- The admissible radii of the uniform challenge, as a set of reals. -/
def admissibleSet (ρ ε : ℚ) (m : ℕ) : Set ℝ :=
  {x : ℝ | ∃ δ : ℚ, (δ : ℝ) = x ∧ Proxigap.ListBoundHolds ρ m δ ε}

/-- **`c` is the threshold of the challenge**: every rational radius strictly
below it is admissible, every rational radius strictly above it is not.

Deliberately silent about `c` itself — that is the ill-posed part. -/
def IsListThreshold (ρ ε : ℚ) (m : ℕ) (c : ℝ) : Prop :=
  (∀ δ : ℚ, (δ : ℝ) < c → Proxigap.ListBoundHolds ρ m δ ε) ∧
    (∀ δ : ℚ, c < (δ : ℝ) → ¬ Proxigap.ListBoundHolds ρ m δ ε)

theorem admissibleSet_nonempty {ρ ε : ℚ} {m : ℕ} {δ : ℚ}
    (h : Proxigap.ListBoundHolds ρ m δ ε) : (admissibleSet ρ ε m).Nonempty :=
  ⟨(δ : ℝ), δ, rfl, h⟩

theorem admissibleSet_bddAbove {ρ ε : ℚ} {m : ℕ} {b : ℚ}
    (h : ∀ δ : ℚ, b < δ → ¬ Proxigap.ListBoundHolds ρ m δ ε) :
    BddAbove (admissibleSet ρ ε m) := by
  refine ⟨(b : ℝ), ?_⟩
  rintro x ⟨δ, rfl, hδ⟩
  by_contra hcon
  exact h δ (by exact_mod_cast lt_of_not_ge hcon) hδ

/-! ## 2. The threshold exists and is unique -/

/-- **The supremum is a threshold.** -/
theorem isListThreshold_sSup {ρ ε : ℚ} {m : ℕ}
    (hne : (admissibleSet ρ ε m).Nonempty) (hbdd : BddAbove (admissibleSet ρ ε m)) :
    IsListThreshold ρ ε m (sSup (admissibleSet ρ ε m)) := by
  constructor
  · intro δ hδ
    obtain ⟨x, hx, hlt⟩ := exists_lt_of_lt_csSup hne hδ
    obtain ⟨δ', rfl, hδ'⟩ := hx
    exact listBoundHolds_antitone (by exact_mod_cast hlt.le) hδ'
  · intro δ hδ hcon
    exact absurd (le_csSup hbdd ⟨δ, rfl, hcon⟩) (not_le.mpr hδ)

/-- **The threshold is unique.**  Two thresholds admit a rational strictly
between them, which would have to be both admissible and not. -/
theorem IsListThreshold.unique {ρ ε : ℚ} {m : ℕ} {c c' : ℝ}
    (h : IsListThreshold ρ ε m c) (h' : IsListThreshold ρ ε m c') : c = c' := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn hlt
    exact h.2 q hq1 (h'.1 q hq2)
  · obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn hlt
    exact h'.2 q hq1 (h.1 q hq2)

/-- **The repaired target is well-posed**: as soon as some radius is admissible
and some radius is not, the threshold exists and is unique. -/
theorem exists_unique_isListThreshold {ρ ε : ℚ} {m : ℕ} {δ₀ b : ℚ}
    (hne : Proxigap.ListBoundHolds ρ m δ₀ ε)
    (hbdd : ∀ δ : ℚ, b < δ → ¬ Proxigap.ListBoundHolds ρ m δ ε) :
    ∃! c : ℝ, IsListThreshold ρ ε m c :=
  ⟨sSup (admissibleSet ρ ε m),
   isListThreshold_sSup (admissibleSet_nonempty hne) (admissibleSet_bddAbove hbdd),
   fun _ hc => hc.unique
     (isListThreshold_sSup (admissibleSet_nonempty hne) (admissibleSet_bddAbove hbdd))⟩

/-! ## 3. Relation to the boxed challenge -/

/-- **An answer to the boxed challenge is the threshold.** -/
theorem isListThreshold_of_answer {ρ : ℚ} {m : ℕ} {δstar : ℚ}
    (h : Proxigap.GrandListChallengeAnswer ρ m δstar) :
    IsListThreshold ρ Proxigap.εstar m (δstar : ℝ) := by
  refine ⟨fun δ hδ => listBoundHolds_antitone (by exact_mod_cast hδ.le) h.1,
    fun δ hδ => h.2 δ (by exact_mod_cast hδ)⟩

/-- Hence the answer, if it exists, is unique. -/
theorem grandListChallengeAnswer_unique {ρ : ℚ} {m : ℕ} {δstar δstar' : ℚ}
    (h : Proxigap.GrandListChallengeAnswer ρ m δstar)
    (h' : Proxigap.GrandListChallengeAnswer ρ m δstar') : δstar = δstar' := by
  have := (isListThreshold_of_answer h).unique (isListThreshold_of_answer h')
  exact_mod_cast this

/-- **If the threshold is irrational, the boxed challenge has no answer.**

Sharper than `Capacity.not_grandListChallengeAnswer_of_not_attained`, which needs
a non-attainment hypothesis: irrationality of the threshold rules out an answer
outright, because an answer would *be* the threshold. -/
theorem not_grandListChallengeAnswer_of_irrational {ρ : ℚ} {m : ℕ} {c : ℝ}
    (hc : IsListThreshold ρ Proxigap.εstar m c) (hirr : ∀ q : ℚ, (q : ℝ) ≠ c)
    (δstar : ℚ) : ¬ Proxigap.GrandListChallengeAnswer ρ m δstar := fun h =>
  hirr δstar ((isListThreshold_of_answer h).unique hc)

/-! ## 4. The bracket, now unconditional -/

section PrizeRates

variable {s m : ℕ}

/-- **Capacity bounds the threshold from above** — with no hypothesis that an
answer exists. -/
theorem threshold_le_capacity (hm : 0 < m) {c : ℝ}
    (hc : IsListThreshold ((1 : ℚ) / 2 ^ s) Proxigap.εstar m c) :
    c ≤ ((1 - (1 : ℚ) / 2 ^ s : ℚ) : ℝ) := by
  by_contra hcon
  obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn (not_le.mp hcon)
  have hq1' : (1 : ℚ) - 1 / 2 ^ s < q := by exact_mod_cast hq1
  exact not_listBoundHolds_of_gt_capacity s m q hm hq1' (hc.1 q hq2)

/-- `ρ = 2^{−s} < 1` at every prize rate. -/
theorem prizeRate_lt_one (hs : 1 ≤ s) : (1 : ℚ) / 2 ^ s < 1 := by
  have h2s : (2 : ℚ) ≤ 2 ^ s := by
    calc (2 : ℚ) = 2 ^ 1 := (pow_one 2).symm
      _ ≤ 2 ^ s := pow_le_pow_right₀ (by norm_num) hs
  rw [div_lt_one (by positivity)]
  linarith

/-- **Johnson bounds the threshold from below** — again with no hypothesis that
an answer exists.  This is `Capacity.johnson_le_answer` with its (possibly
vacuous) hypothesis removed. -/
theorem johnson_le_threshold (hs : 1 ≤ s) (hm : 0 < m) {c : ℝ}
    (hc : IsListThreshold ((1 : ℚ) / 2 ^ s) Proxigap.εstar m c) :
    1 - Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) ≤ c := by
  by_contra hcon
  have hclt : c < 1 - Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) := not_le.mp hcon
  have hρpos : (0 : ℝ) < (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) := by
    have : (0 : ℚ) < (1 : ℚ) / 2 ^ s := by positivity
    exact_mod_cast this
  have hρ1R : (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) < 1 := by
    exact_mod_cast prizeRate_lt_one hs
  have hsq : Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) < 1 := by
    have := Real.sqrt_lt_sqrt (le_of_lt hρpos) hρ1R
    rwa [Real.sqrt_one] at this
  have hpos : (0 : ℝ) < 1 - Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) := by linarith
  obtain ⟨q, hq1, hq2⟩ := exists_rat_btwn (max_lt hclt hpos)
  have hqc : c < (q : ℝ) := lt_of_le_of_lt (le_max_left _ _) hq1
  have hq0 : (0 : ℝ) < (q : ℝ) := lt_of_le_of_lt (le_max_right _ _) hq1
  refine hc.2 q hqc ?_
  refine (listBoundHolds_bracket s m hm q (by exact_mod_cast hq0.le) ?_).1 ?_
  · have : (q : ℝ) ≤ 1 := by
      have := Real.sqrt_nonneg (((1 : ℚ) / 2 ^ s : ℚ) : ℝ)
      linarith
    exact_mod_cast this
  · have h1 : Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) < 1 - (q : ℝ) := by linarith
    have h2 : (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) < (1 - (q : ℝ)) ^ 2 := by
      nlinarith [Real.sq_sqrt (le_of_lt hρpos),
        Real.sqrt_nonneg (((1 : ℚ) / 2 ^ s : ℚ) : ℝ)]
    exact_mod_cast h2

/-- **The prize target, repaired and well-posed.**  At every prize rate the
threshold exists, is unique, and is bracketed by Johnson and capacity — all
unconditionally. -/
theorem exists_unique_isListThreshold_prizeRate (hs : 1 ≤ s) (hm : 0 < m) :
    ∃! c : ℝ, IsListThreshold ((1 : ℚ) / 2 ^ s) Proxigap.εstar m c :=
  exists_unique_isListThreshold
    (δ₀ := 0) (b := 1 - (1 : ℚ) / 2 ^ s)
    ((listBoundHolds_bracket s m hm 0 le_rfl (by norm_num)).1
      (by simpa using prizeRate_lt_one hs))
    (fun δ hδ => not_listBoundHolds_of_gt_capacity s m δ hm hδ)

/-- **The bracket, in one statement, with no existence hypothesis.** -/
theorem threshold_bracket (hs : 1 ≤ s) (hm : 0 < m) {c : ℝ}
    (hc : IsListThreshold ((1 : ℚ) / 2 ^ s) Proxigap.εstar m c) :
    1 - Real.sqrt (((1 : ℚ) / 2 ^ s : ℚ) : ℝ) ≤ c
      ∧ c ≤ ((1 - (1 : ℚ) / 2 ^ s : ℚ) : ℝ) :=
  ⟨johnson_le_threshold hs hm hc, threshold_le_capacity hm hc⟩

end PrizeRates

end Proxigap.Domain
