/-
# TerminalLean.Chain.SquareStratum — the pairwise-sum determinant, and the square stratum

**What this file says, in plain mathematics.**  `CHAIN_PAPER` item 48b″ names
the chain's recurring object:

> at `|U| = 3` the determinant is `e₁e₂ − e₃ = (u₁+u₂)(u₁+u₃)(u₂+u₃)`, *a
> product of pairwise sums*, and a pairwise sum vanishes iff two points are
> antipodal: the subtraction lemma again.

Item 48b‴ then uses it at the **square stratum** — the grading where the rung's
conditions exactly match the level-down window's width — to conclude *total
collapse*: the window is pinned and the certificate becomes a pure level-down
object.  This file proves both, at the first odd rung (`a = 3`, `|U| = 3`, the
smallest place where the phenomenon is not vacuous):

| paper | statement | Lean |
|---|---|---|
| 48b″, B81 | `e₁e₂ − e₃ = ∏_{u<u'}(u+u')` on a triple | `esymmOn_triple_det` |
| 49, B62 | at `\|U\| = 3` the band leaves **two** terms per index | `carry_three_condition`, `carry_three_certificate` |
| **48b‴** | on the condition, `cert = −w_i(P)·∏_{u<u'}(u+u')` — **one** level-down coefficient times a factor depending only on the sibling | `square_stratum_certificate`, `..._triple` |
| 48b‴, 60 | hence, for a pair-free sibling in a domain, `cert = 0 ⟺ w_i(P) = 0` | `square_stratum_cert_eq_zero_iff` |

**The mechanism.**  Nothing but `Chain/Stratum`'s convolution plus the band: at
`|U| = 3` the odd indices `1, 3` and the even indices `0, 2` are all that
survive, so the condition reads `w_{i+1} + w_i·e₂(U) = 0` and the certificate
reads `w_{i+1}·e₁(U) + w_i·e₃(U)`.  Eliminating `w_{i+1}` between them leaves

```text
    cert = w_i·(e₃ − e₁e₂)(U) = −w_i·(u₁+u₂)(u₁+u₃)(u₂+u₃),
```

**the elimination being the determinant of the 2×2 system** — which is why the
chain calls the stratum *square*.  Pair-freeness makes the factor a nonzero
constant of the sibling, so the certificate's whole dependence on the child is
the single scalar `w_i(P)`: item 48b‴'s "the window vanishes identically and
`cert` is a pure level-down certificate", with the leftover named.

**Checked outside the kernel.**  The two expansions and the determinant on 388
random configurations over `ℚ`, and the conclusion on **30 genuine solutions**
of the condition over `𝔽₉₇` — all exact (`notes/LEAN_POLYPHASE_20260825.md`).
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Stratum

namespace TerminalLean.Chain

open Finset Polynomial

variable {ι : Type*} [DecidableEq ι] {K : Type*} [DecidableEq K] {R : Type*} [CommRing R]

/-! ### Small configurations, once and for all -/

theorem esymmOn_pair_one (α : ι → R) {b c : ι} (h : b ≠ c) :
    esymmOn α {b, c} 1 = α b + α c := by
  rw [esymmOn_one_eq_sum, Finset.sum_insert (by simpa using h), Finset.sum_singleton]

theorem esymmOn_pair_two (α : ι → R) {b c : ι} (h : b ≠ c) :
    esymmOn α {b, c} 2 = α b * α c := by
  rw [show (2 : ℕ) = 1 + 1 from rfl, esymmOn_insert (by simpa using h) 1,
    esymmOn_eq_zero_of_card_lt _ (by simp), esymmOn_one_eq_sum, Finset.sum_singleton, zero_add]

/-- **The pairwise-sum determinant** (paper 48b″, CHAIN B81).  On a triple,

`e₁e₂ − e₃ = (α_a + α_b)(α_a + α_c)(α_b + α_c)`.

*Mechanism: the subtraction lemma.*  A pairwise sum vanishes exactly when two
points are antipodal, so this determinant is the chain's test for pair-freeness
— and the width-`t` generalization CHAIN B81 states is
`Res(A,B) = ±∏_{u<u'}(u+u')`. -/
theorem esymmOn_triple_one (α : ι → R) {a b c : ι} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    esymmOn α {a, b, c} 1 = α a + (α b + α c) := by
  rw [esymmOn_one_eq_sum, Finset.sum_insert (by simp [hab, hac]),
    Finset.sum_insert (by simpa using hbc), Finset.sum_singleton]

theorem esymmOn_triple_two (α : ι → R) {a b c : ι} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    esymmOn α {a, b, c} 2 = α b * α c + α a * (α b + α c) := by
  rw [show (2 : ℕ) = 1 + 1 from rfl, esymmOn_insert (by simp [hab, hac]) 1,
    esymmOn_pair_two α hbc, esymmOn_pair_one α hbc]

theorem esymmOn_triple_three (α : ι → R) {a b c : ι} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    esymmOn α {a, b, c} 3 = α a * (α b * α c) := by
  rw [show (3 : ℕ) = 2 + 1 from rfl, esymmOn_insert (by simp [hab, hac]) 2,
    esymmOn_eq_zero_of_card_lt _ (by simp [hbc]), esymmOn_pair_two α hbc, zero_add]

theorem esymmOn_triple_det (α : ι → R) {a b c : ι} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    esymmOn α {a, b, c} 1 * esymmOn α {a, b, c} 2 - esymmOn α {a, b, c} 3
      = (α a + α b) * (α a + α c) * (α b + α c) := by
  rw [esymmOn_triple_one α hab hac hbc, esymmOn_triple_two α hab hac hbc,
    esymmOn_triple_three α hab hac hbc]
  ring

/-! ### The band at `|U| = 3`

`e_i(U) = 0` for `i > 3`, so each index of the convolution keeps exactly two
terms: the condition sees `e₀, e₂`, the certificate `e₁, e₃`.  That is the
`2 × 2` system the stratum is named for. -/

/-- The rung's **condition** at a `|U| = 3` sibling: `w_{i+1} + w_i·e₂(U)`. -/
theorem carry_three_condition (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (hU : U.card = 3) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 2)
      = levelDownWindow β P (i + 1) + levelDownWindow β P i * esymmOn (ptOf β) U 2 := by
  have hvanish : ∀ r ∈ Finset.range i,
      levelDownWindow β P r * esymmOn (ptOf β) U (2 * (i - r) + 2) = 0 := by
    intro r hr
    rw [Finset.mem_range] at hr
    rw [esymmOn_eq_zero_of_card_lt _ (by rw [hU]; omega), mul_zero]
  rw [esymmOn_carry_succ β P U hdisj i, Finset.sum_range_succ, Finset.sum_eq_zero hvanish,
    zero_add, show 2 * (i - i) + 2 = 2 by omega]

/-- The rung's **certificate** at a `|U| = 3` sibling:
`w_{i+1}·e₁(U) + w_i·e₃(U)`. -/
theorem carry_three_certificate (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (hU : U.card = 3) (i : ℕ) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 3)
      = levelDownWindow β P (i + 1) * esymmOn (ptOf β) U 1
        + levelDownWindow β P i * esymmOn (ptOf β) U 3 := by
  have hvanish : ∀ r ∈ Finset.range i,
      levelDownWindow β P r * esymmOn (ptOf β) U (2 * (i + 1 - r) + 1) = 0 := by
    intro r hr
    rw [Finset.mem_range] at hr
    rw [esymmOn_eq_zero_of_card_lt _ (by rw [hU]; omega), mul_zero]
  rw [show 2 * i + 3 = 2 * (i + 1) + 1 by omega, esymmOn_carry_odd β P U hdisj (i + 1),
    Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_eq_zero hvanish, zero_add,
    show 2 * (i + 1 - i) + 1 = 3 by omega, show 2 * (i + 1 - (i + 1)) + 1 = 1 by omega]
  ring

/-! ### Item 48b‴ — total collapse at the square stratum -/

/-- **The square stratum's certificate** (paper 48b‴).  On the rung's condition,
eliminating `w_{i+1}` between the two rows leaves

`cert = −w_i(P)·(e₁e₂ − e₃)(U)`,

i.e. **one** level-down coefficient times the `2 × 2` determinant of the
sibling.  Only the condition at `2i+2` is used — the earlier one is free. -/
theorem square_stratum_certificate (β : K → R) (P : Finset K) (U : Finset (K × Bool))
    (hdisj : Disjoint (fullCells P) U) (hU : U.card = 3) (i : ℕ)
    (hcond : esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 2) = 0) :
    esymmOn (ptOf β) (fullCells P ∪ U) (2 * i + 3)
      = -(levelDownWindow β P i
            * (esymmOn (ptOf β) U 1 * esymmOn (ptOf β) U 2 - esymmOn (ptOf β) U 3)) := by
  have hc := carry_three_condition β P U hdisj hU i
  rw [hcond] at hc
  have hw : levelDownWindow β P (i + 1) = -(levelDownWindow β P i * esymmOn (ptOf β) U 2) := by
    linear_combination -hc
  rw [carry_three_certificate β P U hdisj hU i, hw]
  ring

/-- **The same, with the determinant evaluated** (paper 48b″ inside 48b‴):

`cert = −w_i(P)·(u₁+u₂)(u₁+u₃)(u₂+u₃)`.

The sibling enters *only* through the product of its pairwise sums; the child
enters *only* through the single window entry `w_i`. -/
theorem square_stratum_certificate_triple (β : K → R) (P : Finset K)
    {p₁ p₂ p₃ : K × Bool} (h₁₂ : p₁ ≠ p₂) (h₁₃ : p₁ ≠ p₃) (h₂₃ : p₂ ≠ p₃)
    (hdisj : Disjoint (fullCells P) {p₁, p₂, p₃}) (i : ℕ)
    (hcond : esymmOn (ptOf β) (fullCells P ∪ {p₁, p₂, p₃}) (2 * i + 2) = 0) :
    esymmOn (ptOf β) (fullCells P ∪ {p₁, p₂, p₃}) (2 * i + 3)
      = -(levelDownWindow β P i
            * ((ptOf β p₁ + ptOf β p₂) * (ptOf β p₁ + ptOf β p₃) * (ptOf β p₂ + ptOf β p₃))) := by
  have hU : ({p₁, p₂, p₃} : Finset (K × Bool)).card = 3 := by
    rw [Finset.card_insert_of_notMem (by simp [h₁₂, h₁₃]),
      Finset.card_insert_of_notMem (by simpa using h₂₃), Finset.card_singleton]
  rw [square_stratum_certificate β P _ hdisj hU i hcond,
    esymmOn_triple_det (ptOf β) h₁₂ h₁₃ h₂₃]

/-- **Total collapse** (paper 48b‴'s reading).  For a **pair-free** sibling —
no two of its three points antipodal, so every pairwise sum is nonzero — in a
domain, the certificate vanishes exactly when the *single* level-down
coefficient `w_i(P)` does.  All the sibling's freedom has left the certificate:
whatever it contributes is one nonzero constant. -/
theorem square_stratum_cert_eq_zero_iff [NoZeroDivisors R] (β : K → R) (P : Finset K)
    {p₁ p₂ p₃ : K × Bool} (h₁₂ : p₁ ≠ p₂) (h₁₃ : p₁ ≠ p₃) (h₂₃ : p₂ ≠ p₃)
    (hdisj : Disjoint (fullCells P) {p₁, p₂, p₃}) (i : ℕ)
    (hcond : esymmOn (ptOf β) (fullCells P ∪ {p₁, p₂, p₃}) (2 * i + 2) = 0)
    (hpf₁₂ : ptOf β p₁ + ptOf β p₂ ≠ 0) (hpf₁₃ : ptOf β p₁ + ptOf β p₃ ≠ 0)
    (hpf₂₃ : ptOf β p₂ + ptOf β p₃ ≠ 0) :
    esymmOn (ptOf β) (fullCells P ∪ {p₁, p₂, p₃}) (2 * i + 3) = 0
      ↔ levelDownWindow β P i = 0 := by
  rw [square_stratum_certificate_triple β P h₁₂ h₁₃ h₂₃ hdisj i hcond, neg_eq_zero,
    mul_eq_zero, mul_eq_zero, mul_eq_zero]
  constructor
  · rintro (h | (h | h) | h)
    · exact h
    · exact absurd h hpf₁₂
    · exact absurd h hpf₁₃
    · exact absurd h hpf₂₃
  · intro h; exact Or.inl h


/-! ### Non-vacuity

The library's audit rule: exhibit every composed hypothesis set.  Take the
empty paired part and the sibling `(3, 6, −2)` over `ℚ` — pair-free (its
pairwise sums are `9, 1, 4`) and satisfying the rung's condition on the nose,
since `e₂ = 6·(−2) + 3·(6−2) = 0`.  The collapse theorem then *concludes*
something: the certificate is nonzero, because the level-down window's entry is
`w₀ = 1`. -/

private def β₀ : Fin 3 → ℚ := fun i => if i = 0 then 3 else if i = 1 then 6 else -2

private def q₁ : Fin 3 × Bool := (0, false)
private def q₂ : Fin 3 × Bool := (1, false)
private def q₃ : Fin 3 × Bool := (2, false)

example : esymmOn (ptOf β₀) (fullCells (∅ : Finset (Fin 3)) ∪ {q₁, q₂, q₃}) 3 ≠ 0 := by
  have h₁₂ : q₁ ≠ q₂ := by decide
  have h₁₃ : q₁ ≠ q₃ := by decide
  have h₂₃ : q₂ ≠ q₃ := by decide
  have hdisj :
      Disjoint (fullCells (∅ : Finset (Fin 3))) ({q₁, q₂, q₃} : Finset (Fin 3 × Bool)) := by
    simp [fullCells]
  have hempty : fullCells (∅ : Finset (Fin 3)) = ∅ := by simp [fullCells]
  -- the rung's condition holds: the sibling's `e₂` vanishes
  have hcond :
      esymmOn (ptOf β₀) (fullCells (∅ : Finset (Fin 3)) ∪ {q₁, q₂, q₃}) (2 * 0 + 2) = 0 := by
    rw [show (2 * 0 + 2 : ℕ) = 2 from rfl, hempty, Finset.empty_union,
      esymmOn_triple_two (ptOf β₀) h₁₂ h₁₃ h₂₃]
    norm_num [ptOf, β₀, q₁, q₂, q₃, Fin.ext_iff]
  have key : esymmOn (ptOf β₀) (fullCells (∅ : Finset (Fin 3)) ∪ {q₁, q₂, q₃}) 3 = 0
      ↔ levelDownWindow β₀ ∅ 0 = 0 :=
    square_stratum_cert_eq_zero_iff β₀ ∅ h₁₂ h₁₃ h₂₃ hdisj 0 hcond
      (by norm_num [ptOf, β₀, q₁, q₂, Fin.ext_iff])
      (by norm_num [ptOf, β₀, q₁, q₃, Fin.ext_iff])
      (by norm_num [ptOf, β₀, q₂, q₃, Fin.ext_iff])
  rw [ne_eq, key]
  simp [levelDownWindow]

end TerminalLean.Chain
