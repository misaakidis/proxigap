/-
Proxigap: the descent of accidents through the prime above 2 (round note §203(a); §205 "charge").

An *accident* of a window minor `α` at a prime ideal `P` is `α ∈ P` with `α ≠ 0` in characteristic zero.
For cyclotomic rings `Z[ζ_{2^m}]` the prime above `2` is `(1 − ζ)`; a minor of the form
`unit · (1 − ζ)^k · β` can have an accident at an odd prime only through `β`, and a minor that is a unit
times a power of `(1 − ζ)` (the two-term line's `1 − ζ^c`, the margin-5 unit family) has none.  General first:

* `one_sub_dvd_one_sub_pow` — `(1 − ζ) ∣ 1 − ζ^n` in any commutative ring;
* `two_mem_of_one_sub_mem` — if `ζ^h = −1`, then `1 − ζ ∈ P` forces `2 ∈ P` (any ideal);
* `mem_iff_of_eq_unit_mul_pow` — **descent**: for a prime ideal `P ∌ 2` and `ζ^h = −1`,
  `u · (1 − ζ)^k · β ∈ P ↔ β ∈ P` (`u` a unit);
* `unit_mul_pow_not_mem` — a unit times a power of `(1 − ζ)` lies in no prime ideal `P ∌ 2`;
* `exists_pow_eq_neg_one` (domain) — a root of unity `ω ≠ 1` of `2`-power order has `ω^h = −1`, hence
  `one_sub_not_mem_of_two_pow` — `1 − ω ∉ P` for every prime ideal `P ∌ 2`: the minors `1 − ζ^c`, `ζ^c ≠ 1`,
  have no accidents at odd primes.

Standard axioms, no `sorry`.
-/
import Mathlib.RingTheory.Ideal.Prime
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Ring.Divisibility.Basic

namespace Proxigap.Accident

variable {R : Type*} [CommRing R]

/-- `(1 − ζ) ∣ 1 − ζ^n`. -/
theorem one_sub_dvd_one_sub_pow (ζ : R) (n : ℕ) : (1 - ζ) ∣ 1 - ζ ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have : 1 - ζ ^ (n + 1) = (1 - ζ ^ n) + ζ ^ n * (1 - ζ) := by ring
    rw [this]
    exact dvd_add ih (dvd_mul_left _ _)

/-- If `ζ^h = −1`, then `2 = 1 − ζ^h` is a multiple of `1 − ζ`: `1 − ζ ∈ P` forces `2 ∈ P`. -/
theorem two_mem_of_one_sub_mem {P : Ideal R} {ζ : R} {h : ℕ} (hζ : ζ ^ h = -1)
    (hmem : 1 - ζ ∈ P) : (2 : R) ∈ P := by
  obtain ⟨c, hc⟩ := one_sub_dvd_one_sub_pow ζ h
  have h2 : (2 : R) = (1 - ζ) * c := by
    rw [← hc, hζ]
    ring
  rw [h2]
  exact P.mul_mem_right c hmem

/-- `1 − ζ` lies in no ideal that misses `2`. -/
theorem one_sub_not_mem {P : Ideal R} {ζ : R} {h : ℕ} (hζ : ζ ^ h = -1) (h2 : (2 : R) ∉ P) :
    1 - ζ ∉ P := fun hmem => h2 (two_mem_of_one_sub_mem hζ hmem)

/-- **Descent of accidents.**  For a prime ideal `P ∌ 2` and `ζ^h = −1`, a product
`u · (1 − ζ)^k · β` with `u` a unit lies in `P` iff `β` does. -/
theorem mem_iff_of_eq_unit_mul_pow {P : Ideal R} (hP : P.IsPrime) {ζ : R} {h : ℕ}
    (hζ : ζ ^ h = -1) (h2 : (2 : R) ∉ P) {u x β : R} (hu : IsUnit u) (k : ℕ)
    (hx : x = u * (1 - ζ) ^ k * β) : x ∈ P ↔ β ∈ P := by
  subst hx
  constructor
  · intro hmem
    rcases hP.mem_or_mem hmem with h' | h'
    · rcases hP.mem_or_mem h' with h'' | h''
      · exact absurd (P.eq_top_of_isUnit_mem h'' hu) hP.ne_top
      · exact absurd (hP.mem_of_pow_mem k h'') (one_sub_not_mem hζ h2)
    · exact h'
  · intro hβ
    exact P.mul_mem_left _ hβ

/-- A unit times a power of `1 − ζ` lies in no prime ideal `P ∌ 2`: unit-valued minors have no accidents at
odd primes. -/
theorem unit_mul_pow_not_mem {P : Ideal R} (hP : P.IsPrime) {ζ : R} {h : ℕ} (hζ : ζ ^ h = -1)
    (h2 : (2 : R) ∉ P) {u : R} (hu : IsUnit u) (k : ℕ) : u * (1 - ζ) ^ k ∉ P := by
  intro hmem
  have := (mem_iff_of_eq_unit_mul_pow hP hζ h2 hu k (x := u * (1 - ζ) ^ k) (β := 1)
    (by ring)).mp hmem
  exact hP.ne_top (P.eq_top_of_isUnit_mem this isUnit_one)

/-- In a domain, a root of unity `ω ≠ 1` of `2`-power order has a power equal to `−1`. -/
theorem exists_pow_eq_neg_one [IsDomain R] {ω : R} {e : ℕ} (h1 : ω ^ (2 ^ e) = 1)
    (hne : ω ≠ 1) : ∃ h : ℕ, ω ^ h = -1 := by
  induction e with
  | zero => exact absurd (by simpa using h1) hne
  | succ e ih =>
    have hsq : ω ^ (2 ^ e) * ω ^ (2 ^ e) = 1 := by
      rw [← pow_add, ← two_mul, ← pow_succ']
      exact h1
    rcases mul_self_eq_one_iff.mp hsq with h' | h'
    · exact ih h'
    · exact ⟨2 ^ e, h'⟩

/-- **No accidents for `1 − ω`.**  In a domain, for a root of unity `ω ≠ 1` of `2`-power order and a prime
ideal `P ∌ 2` (an odd prime), `1 − ω ∉ P`.  For the two-term line the minor of a `t`-set is `1 − ζ^c`, so
its bad sets at every odd prime are exactly the characteristic-zero ones. -/
theorem one_sub_not_mem_of_two_pow [IsDomain R] {P : Ideal R} {ω : R} {e : ℕ}
    (h1 : ω ^ (2 ^ e) = 1) (hne : ω ≠ 1) (h2 : (2 : R) ∉ P) : 1 - ω ∉ P := by
  obtain ⟨h, hh⟩ := exists_pow_eq_neg_one h1 hne
  exact one_sub_not_mem hh h2

end Proxigap.Accident
