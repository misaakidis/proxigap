/-
# TerminalLean.Chain.Lucas — which pencils the digital theorem kills

**What this file says, in plain mathematics.**  `Chain/Digital` proves CHAIN
B10: *if `C(m,j)` is odd then the index-`j` family is empty.*  Its docstring
then names what it does not prove —

> By Lucas, `C(m,j)` is odd exactly when `bits(j) ⊆ bits(m)` … The Lucas step is
> a statement about the integer `C(m,j)` and is not needed for the theorem
> itself.

— and `STATUS.md` has carried that gap ever since.  This file closes it, and
draws the consequence the chain actually uses:

| paper | statement | Lean |
|---|---|---|
| 23 | `C(m,j)` odd ⟺ **every bit of `j` is a bit of `m`** | `odd_choose_iff` |
| **24** | at `m = 2^r − 2`: `C(m,j)` odd ⟺ `j` **even** | `odd_choose_two_pow_sub_two` |
| **23, 24** | hence at the answer point **every even pencil is empty** | `even_family_empty` |
| 23 | "*half the families die*", as a set equality | `filter_odd_choose` |

**Why it matters.**  Every theorem in Part B that restricts to an *odd* index —
B15's antipodal stratum, B17's descent, `Chain/WidthOne`, `Chain/Stratum`'s two
forms — is standing on this: at the answer point the even pencils are not
*chosen*, they are **empty**, and the odd ones are the only ones left to
analyse.  Until now the library assumed the restriction; now it derives it.

**The mechanism.**  Lucas' theorem at `p = 2` (mathlib's
`Choose.choose_modEq_choose_mod_mul_choose_div_nat`) is the statement that the
binomial coefficient factors along the binary expansion — the *same* Frobenius
`(1+X)² = 1+X²` that CHAIN B4 calls the fold.  The digit factor
`C(m mod 2, j mod 2)` vanishes exactly in the one case "`m` even, `j` odd", so
the recursion says: *a bit of `j` that `m` does not have kills the coefficient*.
At `m = 2^r − 2` the missing bit is bit `0` alone, so exactly the odd `j` die —
`m = 2^r − 2` is the largest even mask, which is CHAIN's "*the answer point is
where the binomial coefficients turn odd*".
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Chain.Digital
import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.Nat.Bitwise

namespace TerminalLean.Chain

open Finset

/-! ### Lucas at `p = 2` -/

/-- **The odd-binomial criterion** (paper 23's "*by Lucas*").  `C(m,j)` is odd
exactly when every bit of `j` is a bit of `m`.  Proof: Lucas' step at `p = 2`,
by strong induction on `m` — the digit factor `C(m mod 2, j mod 2)` is even in
exactly one case, "`m` even and `j` odd". -/
theorem odd_choose_iff :
    ∀ (m j : ℕ), Odd (m.choose j) ↔ ∀ i, j.testBit i = true → m.testBit i = true := by
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro j
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · -- `C(0,j)` is odd iff `j = 0`, and `0` has no bits
      constructor
      · intro hodd i hi
        have hj0 : j = 0 := by
          by_contra h
          rw [Nat.choose_eq_zero_of_lt (Nat.pos_of_ne_zero h), Nat.odd_iff] at hodd
          simp at hodd
        subst hj0
        simp at hi
      · intro h
        have hj0 : j = 0 := by
          refine Nat.zero_of_testBit_eq_false fun i => ?_
          by_contra hb
          simp only [Bool.not_eq_false] at hb
          simpa using h i hb
        subst hj0
        simp
    · -- the Lucas step
      have key : m.choose j % 2 = ((m % 2).choose (j % 2) * (m / 2).choose (j / 2)) % 2 :=
        Choose.choose_modEq_choose_mod_mul_choose_div_nat (p := 2)
      have hdigit : Odd ((m % 2).choose (j % 2)) ↔ (j.testBit 0 = true → m.testBit 0 = true) := by
        rcases Nat.mod_two_eq_zero_or_one m with h | h <;>
          rcases Nat.mod_two_eq_zero_or_one j with h' | h' <;>
            simp [Nat.testBit_zero, h, h']
      have hrest : Odd ((m / 2).choose (j / 2))
          ↔ ∀ i, (j / 2).testBit i = true → (m / 2).testBit i = true :=
        ih (m / 2) (Nat.div_lt_self hm one_lt_two) (j / 2)
      rw [Nat.odd_iff, key, ← Nat.odd_iff, Nat.odd_mul, hdigit, hrest]
      constructor
      · rintro ⟨h0, hs⟩ i hi
        cases i with
        | zero => exact h0 hi
        | succ i =>
            rw [Nat.testBit_add_one] at hi ⊢
            exact hs i hi
      · intro h
        refine ⟨h 0, fun i hi => ?_⟩
        have := h (i + 1) (by rwa [Nat.testBit_add_one])
        rwa [Nat.testBit_add_one] at this

/-! ### The answer point's mask

`m = 2^r − 2` is the largest even number below `2^r`: its bits are
`1, …, r−1`, everything **except** bit `0`. -/

theorem testBit_two_pow_sub_two_zero {r : ℕ} (hr : 1 ≤ r) : (2 ^ r - 2).testBit 0 = false := by
  obtain ⟨c, hc⟩ : (2 : ℕ) ∣ 2 ^ r := dvd_pow_self 2 (by omega)
  rw [Nat.testBit_zero]
  simp only [decide_eq_false_iff_not]
  omega

theorem testBit_two_pow_sub_two_succ {r : ℕ} (hr : 1 ≤ r) (i : ℕ) :
    (2 ^ r - 2).testBit (i + 1) = decide (i < r - 1) := by
  obtain ⟨s, rfl⟩ : ∃ s, r = s + 1 := ⟨r - 1, by omega⟩
  have h1 : 1 ≤ 2 ^ s := Nat.one_le_two_pow
  have hdiv : (2 ^ (s + 1) - 2) / 2 = 2 ^ s - 1 := by
    have h : 2 ^ (s + 1) - 2 = 2 * (2 ^ s - 1) := by rw [pow_succ]; omega
    rw [h, Nat.mul_div_cancel_left _ (by norm_num)]
  rw [Nat.testBit_add_one, hdiv, Nat.testBit_two_pow_sub_one]
  simp

/-- **The answer point, arithmetically** (paper 24).  For `m = 2^r − 2` and
`j ≤ m`:  `C(m,j)` is odd **iff `j` is even**.

CHAIN: "*`m = 2^r − 2` are exactly the integers whose even submasks are all the
even numbers below them*" — one step out (`m = 2^r − 1`) every index dies,
consistent with rung 1 carrying no condition at all. -/
theorem odd_choose_two_pow_sub_two {r j : ℕ} (hr : 1 ≤ r) (hj : j ≤ 2 ^ r - 2) :
    Odd ((2 ^ r - 2).choose j) ↔ Even j := by
  rw [odd_choose_iff]
  constructor
  · -- bit `0` of `j` would have to be a bit of `m`, and `m` has none
    intro h
    rcases Nat.even_or_odd j with he | ho
    · exact he
    · exfalso
      have hb : j.testBit 0 = true := by
        rw [Nat.testBit_zero]
        simp [Nat.odd_iff.1 ho]
      have := h 0 hb
      rw [testBit_two_pow_sub_two_zero hr] at this
      exact Bool.false_ne_true this
  · -- an even `j ≤ m` has all its bits among `1, …, r−1`, which are all bits of `m`
    intro hje i hi
    cases i with
    | zero =>
        exfalso
        rw [Nat.testBit_zero] at hi
        simp only [decide_eq_true_eq] at hi
        rw [Nat.even_iff] at hje
        omega
    | succ i =>
        rw [testBit_two_pow_sub_two_succ hr i]
        simp only [decide_eq_true_eq]
        by_contra hcon
        rw [Nat.not_lt] at hcon
        have hpow : (2 : ℕ) ^ r ≤ 2 ^ (i + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
        have h2 : (2 : ℕ) ≤ 2 ^ r := by
          calc (2 : ℕ) = 2 ^ 1 := (pow_one 2).symm
            _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) hr
        have hlt : j < 2 ^ (i + 1) := by omega
        rw [Nat.testBit_eq_false_of_lt hlt] at hi
        exact Bool.false_ne_true hi

/-! ### The consequence: at the answer point, the even pencils are empty -/

variable {ι : Type*} {R : Type*} [CommRing R]

/-- **Every even pencil dies** (paper 23 at 24's mask, composed with B10).  Let
the configuration have size `m = 2^r − 2` — CHAIN's answer point at rate `1/2`,
rung `2` — over a ring with an `𝔽₂`-point killing every domain point.  Then for
**every even** `j ≤ m` the family is empty: `e_j(T) ≠ 0` for all `T`.

So the odd-index hypothesis carried by `Chain/Digital`'s B15, `Chain/Carry`'s
descent, `Chain/WidthOne` and `Chain/Stratum` is not a convenience — at the
answer point the other half of the pencils has no members at all. -/
theorem even_family_empty (φ : R →+* ZMod 2) {α : ι → R} {T : Finset ι}
    (hφ : ∀ c ∈ T, φ (α c) = 1) {r j : ℕ} (hr : 1 ≤ r) (hm : T.card = 2 ^ r - 2)
    (hj : j ≤ T.card) (hje : Even j) :
    esymmOn α T j ≠ 0 := by
  refine digital_theorem φ hφ ?_
  rw [hm]
  exact (odd_choose_two_pow_sub_two hr (by rwa [hm] at hj)).2 hje

/-- **"Half the families die"** (paper 23), as a set equality: among the
indices `0 … m` with `m = 2^r − 2`, the ones the digital theorem kills are
exactly the even ones. -/
theorem filter_odd_choose {r : ℕ} (hr : 1 ≤ r) :
    ((range (2 ^ r - 1)).filter fun j => (2 ^ r - 2).choose j % 2 = 1)
      = (range (2 ^ r - 1)).filter fun j => j % 2 = 0 := by
  refine Finset.filter_congr fun j hj => ?_
  rw [mem_range] at hj
  have hle : j ≤ 2 ^ r - 2 := by omega
  have := odd_choose_two_pow_sub_two hr hle
  rw [Nat.odd_iff] at this
  rw [this, Nat.even_iff]

end TerminalLean.Chain
