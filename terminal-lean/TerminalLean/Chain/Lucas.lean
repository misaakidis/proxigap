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

/-! ### Kummer at `p = 2`: the closed form's live indices are a subcube

`Chain/ClosedForm` writes `e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν`.  Which of those rows
survive mod 2 is Kummer's theorem — *the binomial is odd iff the addition
carries nowhere* — and at `p = 2` "carries nowhere" is one bitwise condition.
With `m − ν = (j − ν) + (m − j)`, the mask `m − j` is fixed by `(m, j)` alone,
so the live `ν` form a **subcube**, exactly as paper 22 says. -/

/-- Splitting a bit-wise statement into its lowest bit and the rest. -/
private theorem forall_testBit_split (P : Bool → Bool → Prop) (x y : ℕ) :
    (∀ i, P (x.testBit i) (y.testBit i))
      ↔ P (x.testBit 0) (y.testBit 0) ∧ ∀ i, P ((x / 2).testBit i) ((y / 2).testBit i) := by
  constructor
  · intro h
    exact ⟨h 0, fun i => by simpa [Nat.testBit_add_one] using h (i + 1)⟩
  · rintro ⟨h0, hs⟩ i
    cases i with
    | zero => exact h0
    | succ i => simpa [Nat.testBit_add_one] using hs i

/-- **No carries** (Kummer's condition at `p = 2`).  The bits of `K` survive
addition of `B` exactly when `K` and `B` share no bit — the carry-free
condition, proved by halving: at the lowest bit either both are set (and both
sides fail at once) or the addition does not carry and the statement descends. -/
private theorem testBit_add_subset_iff : ∀ (K B : ℕ),
    (∀ i, K.testBit i = true → (K + B).testBit i = true)
      ↔ ∀ i, ¬ (K.testBit i = true ∧ B.testBit i = true) := by
  intro K
  induction K using Nat.strong_induction_on with
  | _ K ih =>
    intro B
    rcases Nat.eq_zero_or_pos K with rfl | hK
    · simp
    · have hK0 : K.testBit 0 = decide (K % 2 = 1) := Nat.testBit_zero K
      have hB0 : B.testBit 0 = decide (B % 2 = 1) := Nat.testBit_zero B
      have hS0 : (K + B).testBit 0 = decide ((K + B) % 2 = 1) := Nat.testBit_zero (K + B)
      rw [forall_testBit_split (fun a b => a = true → b = true) K (K + B),
        forall_testBit_split (fun a b => ¬ (a = true ∧ b = true)) K B]
      by_cases hc : K % 2 = 1 ∧ B % 2 = 1
      · -- the carry case: both lowest-bit clauses are false
        obtain ⟨hk, hb⟩ := hc
        constructor
        · rintro ⟨h0, -⟩
          exact absurd (h0 (by rw [hK0, hk]; simp)) (by rw [hS0]; simp; omega)
        · rintro ⟨h0, -⟩
          exact absurd ⟨by rw [hK0, hk]; simp, by rw [hB0, hb]; simp⟩ h0
      · -- no carry: the lowest-bit clauses hold, and the rest descends
        have hhalf : (K + B) / 2 = K / 2 + B / 2 := by omega
        have hlow : (K.testBit 0 = true → (K + B).testBit 0 = true) := by
          rw [hK0, hS0]
          simp only [decide_eq_true_eq]
          omega
        have hlow' : ¬ (K.testBit 0 = true ∧ B.testBit 0 = true) := by
          rw [hK0, hB0]
          simp only [decide_eq_true_eq, not_and]
          omega
        rw [hhalf]
        have hIH := ih (K / 2) (Nat.div_lt_self hK one_lt_two) (B / 2)
        constructor
        · rintro ⟨-, ht⟩
          exact ⟨hlow', hIH.1 ht⟩
        · rintro ⟨-, ht⟩
          exact ⟨hlow, hIH.2 ht⟩

/-- **Kummer at `p = 2`.**  `C(K+B, K)` is odd exactly when `K` and `B` share no
binary digit — the addition carries nowhere. -/
theorem odd_choose_add_iff (K B : ℕ) :
    Odd ((K + B).choose K) ↔ ∀ i, ¬ (K.testBit i = true ∧ B.testBit i = true) := by
  rw [odd_choose_iff]
  exact testBit_add_subset_iff K B

/-- **The Kummer subcube** (paper 22).  In the closed form
`e_j(T) = Σ_ν C(m−ν, j−ν)·h_ν`, the row at `ν` is odd exactly when `j − ν`
avoids every bit of the **fixed mask** `m − j`:

`C(m−ν, j−ν)` odd ⟺ `bits(j−ν) ∩ bits(m−j) = ∅`.

The mask depends on `(m, j)` alone, so the live indices are a subcube — CHAIN's
"*the live index set is a subcube with a mask fixed by `(m,j)` alone*". -/
theorem odd_choose_row_iff {m j ν : ℕ} (hν : ν ≤ j) (hj : j ≤ m) :
    Odd ((m - ν).choose (j - ν))
      ↔ ∀ i, ¬ ((j - ν).testBit i = true ∧ (m - j).testBit i = true) := by
  have hsplit : m - ν = (j - ν) + (m - j) := by omega
  rw [hsplit, odd_choose_add_iff]

/-- The subcube condition as a single bitwise equation: `(j−ν) &&& (m−j) = 0`. -/
theorem odd_choose_row_iff_land {m j ν : ℕ} (hν : ν ≤ j) (hj : j ≤ m) :
    Odd ((m - ν).choose (j - ν)) ↔ (j - ν) &&& (m - j) = 0 := by
  rw [odd_choose_row_iff hν hj]
  constructor
  · intro h
    refine Nat.zero_of_testBit_eq_false fun i => ?_
    rw [Nat.testBit_and]
    by_cases h1 : (j - ν).testBit i = true
    · by_cases h2 : (m - j).testBit i = true
      · exact absurd ⟨h1, h2⟩ (h i)
      · simp only [Bool.not_eq_true] at h2
        simp [h2]
    · simp only [Bool.not_eq_true] at h1
      simp [h1]
  · intro h i ⟨h1, h2⟩
    have : ((j - ν) &&& (m - j)).testBit i = true := by rw [Nat.testBit_and, h1, h2]; rfl
    rw [h] at this
    simp at this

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
