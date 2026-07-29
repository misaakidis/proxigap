/-
# Proxigap.Domain.Weil — completing the square, over any ring with a `2N`-th root

The arithmetic core of the finite Weil / metaplectic relation
`(S·T)³ = c·I`: every entry of `(S·T)³` reduces, by **completing the square in
the exponent**, to a quadratic Gauss sum times an indicator.  This module proves
the completing-the-square identity itself, in the generality the matrix argument
needs — an arbitrary commutative ring `R` carrying a `2N`-th root of unity `τ`,
with `N` even.

```text
        τ^{a²} · Σ_{z ∈ ℤ/N} τ^{z² + 2az}  =  Σ_{z ∈ ℤ/N} τ^{z²}      (complete_square)
```

Two facts make this work and both are recorded separately:

* **the quadratic phase is well defined on `ℤ/N`** when `N` is even
  (`quadPhase_mod`).  `(z+N)² = z² + 2zN + N²`; the cross term is a multiple of
  `2N` for free, and `N²` is a multiple of `2N` *exactly because `N` is even*.
  For odd `N` the phase is only defined on `ℤ/2N` and the whole metaplectic story
  changes — this is the parity that produces the `ζ_8` in the Weil constant;
* **the shift `z ↦ z + a` is a bijection of `ℤ/N`** (`Equiv.addRight`), which is
  what turns `Σ τ^{(z+a)²}` back into `Σ τ^{z²}`.

**Scope.**  This is the entrywise lemma, not the matrix identity.  Assembling
`(S·T)³ = c·I` needs, on top of this, the evaluation of the Gauss sum
`Σ_{z ∈ ℤ/N} τ^{z²}` itself (`= (1+i)·√N` for `4 ∣ N`), which is where mathlib's
`gaussSum` and quadratic reciprocity machinery would have to be connected — the
sum here is a *quadratic* Gauss sum in the classical sense, not the
`MulChar × AddChar` pairing that `Mathlib.NumberTheory.GaussSum` provides, so the
connection is not immediate.  What is proved here is the part that is uniform in
`N` and ring-agnostic; the constant `c` is not.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `ST.WEIL.CENTRAL.MEASURED`.*
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

namespace Proxigap.Domain

open Finset

section QuadPhase

variable {R : Type*} [CommRing R] {τ : R} {N : ℕ}

/-- **The quadratic phase is `N`-periodic** when `N` is even and `τ^{2N} = 1`.
`(z+N)² = z² + 2Nz + N²`: the cross term is a multiple of `2N` outright, and `N²`
is one *because `N` is even*. -/
theorem quadPhase_add_period (hτ : τ ^ (2 * N) = 1) (hN : 2 ∣ N) (z : ℕ) :
    τ ^ ((z + N) * (z + N)) = τ ^ (z * z) := by
  obtain ⟨k, hk⟩ := hN
  have hexp : (z + N) * (z + N) = z * z + (2 * N) * z + (2 * N) * k := by
    rw [hk]; ring
  rw [hexp, pow_add, pow_add, pow_mul τ (2 * N) z, hτ, one_pow, mul_one,
    pow_mul τ (2 * N) k, hτ, one_pow, mul_one]

/-- Periodicity iterated. -/
theorem quadPhase_add_mul (hτ : τ ^ (2 * N) = 1) (hN : 2 ∣ N) (z : ℕ) :
    ∀ k : ℕ, τ ^ ((z + k * N) * (z + k * N)) = τ ^ (z * z)
  | 0 => by simp
  | (k + 1) => by
      have hstep : z + (k + 1) * N = (z + k * N) + N := by ring
      rw [hstep, quadPhase_add_period hτ hN, quadPhase_add_mul hτ hN z k]

/-- **The quadratic phase descends to `ℤ/N`.** -/
theorem quadPhase_mod (hτ : τ ^ (2 * N) = 1) (hN : 2 ∣ N) (_hN0 : 0 < N) (z : ℕ) :
    τ ^ ((z % N) * (z % N)) = τ ^ (z * z) := by
  conv_rhs => rw [← Nat.mod_add_div' z N]
  exact (quadPhase_add_mul hτ hN (z % N) (z / N)).symm

/-- **COMPLETING THE SQUARE.**  The identity that reduces every entry of
`(S·T)³` to a quadratic Gauss sum:

```text
        τ^{a²} · Σ_{z ∈ ℤ/N} τ^{z² + 2az}  =  Σ_{z ∈ ℤ/N} τ^{z²} .
```

`τ^{a²}·τ^{z²+2az} = τ^{(z+a)²}`, the phase descends to `ℤ/N` by
`quadPhase_mod`, and `z ↦ z + a` is a bijection of `ℤ/N`. -/
theorem complete_square [NeZero N] (hτ : τ ^ (2 * N) = 1) (hN : 2 ∣ N) (a : ℕ) :
    τ ^ (a * a) * ∑ z : ZMod N, τ ^ (z.val * z.val + 2 * (a * z.val))
      = ∑ z : ZMod N, τ ^ (z.val * z.val) := by
  have hN0 : 0 < N := Nat.pos_of_ne_zero (NeZero.ne N)
  -- termwise: the left factor completes the square
  have hterm : ∀ z : ZMod N,
      τ ^ (a * a) * τ ^ (z.val * z.val + 2 * (a * z.val))
        = τ ^ ((z + (a : ZMod N)).val * (z + (a : ZMod N)).val) := by
    intro z
    have hval : (z + (a : ZMod N)).val = (z.val + a) % N := by
      rw [ZMod.val_add, ZMod.val_natCast, Nat.add_mod_mod]
    rw [hval, quadPhase_mod hτ hN hN0, ← pow_add]
    congr 1
    ring
  calc τ ^ (a * a) * ∑ z : ZMod N, τ ^ (z.val * z.val + 2 * (a * z.val))
      = ∑ z : ZMod N, τ ^ ((z + (a : ZMod N)).val * (z + (a : ZMod N)).val) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun z _ => hterm z
    _ = ∑ z : ZMod N, τ ^ (z.val * z.val) :=
        Fintype.sum_equiv (Equiv.addRight (a : ZMod N)) _ _ (fun z => rfl)

/-! ## The quadratic Gauss sum at a 2-power modulus -/

/-- Splitting a range of even length by parity. -/
theorem sum_range_two_mul {M : Type*} [AddCommMonoid M] (f : ℕ → M) : ∀ m : ℕ,
    ∑ z ∈ Finset.range (2 * m), f z
      = (∑ w ∈ Finset.range m, f (2 * w)) + ∑ w ∈ Finset.range m, f (2 * w + 1)
  | 0 => by simp
  | (m + 1) => by
      have h : 2 * (m + 1) = 2 * m + 1 + 1 := by ring
      rw [h, Finset.sum_range_succ, Finset.sum_range_succ, sum_range_two_mul f m,
        Finset.sum_range_succ, Finset.sum_range_succ]
      abel

/-- **The odd part of the Gauss sum vanishes** at a 2-power modulus `4m` with
`m` a power of two, `m ≥ 2`.  Pairing `w ↔ w + m` flips the sign: the exponent
changes by `4m(2w+1) + 4m²`, the first term contributes `τ^{4m} = −1` because
`2w+1` is odd, and the second vanishes because `8m ∣ 4m²` once `m ≥ 2`.

This is exactly why `2`-power moduli are special. -/
theorem gauss_odd_vanishes {R : Type*} [CommRing R] {τ : R} {m : ℕ} (_hm : 2 ≤ m)
    (hone : τ ^ (8 * m) = 1) (hneg : τ ^ (4 * m) = -1) (hmm : 8 * m ∣ 4 * (m * m)) :
    ∑ w ∈ Finset.range (2 * m), τ ^ ((2 * w + 1) * (2 * w + 1)) = 0 := by
  have hflip : ∀ w : ℕ, τ ^ ((2 * (w + m) + 1) * (2 * (w + m) + 1))
      = - τ ^ ((2 * w + 1) * (2 * w + 1)) := by
    intro w
    obtain ⟨c, hc⟩ := hmm
    have hexp : (2 * (w + m) + 1) * (2 * (w + m) + 1)
        = (2 * w + 1) * (2 * w + 1) + (4 * m) * (2 * w) + 4 * m + (8 * m) * c := by
      rw [← hc]; ring
    rw [hexp, pow_add, pow_add, pow_add, pow_mul τ (8 * m) c, hone, one_pow, mul_one,
      pow_mul τ (4 * m) (2 * w), hneg]
    have : ((-1 : R)) ^ (2 * w) = 1 := by
      rw [pow_mul]; simp
    rw [this, mul_one]
    ring
  have hsplit : (2 : ℕ) * m = m + m := by ring
  rw [hsplit, Finset.sum_range_add]
  have hcancel : ∑ w ∈ Finset.range m, τ ^ ((2 * (m + w) + 1) * (2 * (m + w) + 1))
      = - ∑ w ∈ Finset.range m, τ ^ ((2 * w + 1) * (2 * w + 1)) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun w _ => ?_
    rw [show m + w = w + m by ring]
    exact hflip w
  rw [hcancel, add_neg_cancel]

/-- **A periodic summand doubles over a doubled range.** -/
theorem sum_range_two_mul_of_periodic {M : Type*} [AddCommMonoid M] (f : ℕ → M) (m : ℕ)
    (h : ∀ w, f (m + w) = f w) :
    ∑ z ∈ Finset.range (2 * m), f z = (∑ w ∈ Finset.range m, f w) + ∑ w ∈ Finset.range m, f w := by
  rw [show (2 : ℕ) * m = m + m by ring, Finset.sum_range_add]
  exact congrArg _ (Finset.sum_congr rfl fun w _ => h w)

/-- **THE GAUSS-SUM RECURSION.**  At modulus `4m` (`m` a power of two, `m ≥ 2`),
the odd part vanishes and the even part is twice the sum at modulus `m` for the
root `τ⁴`:

```text
        S(4m)(τ)  =  2 · S(m)(τ⁴) .
```

In the `2^k` normalization this is `S(2^k) = 2·S(2^{k−2})` with `τ ↦ τ⁴` — the
step that halves `k` by two and produces the `√2` per level. -/
theorem gauss_rec {R : Type*} [CommRing R] {τ : R} {m : ℕ} (hm : 2 ≤ m) (hm2 : 2 ∣ m)
    (hone : τ ^ (8 * m) = 1) (hneg : τ ^ (4 * m) = -1) (hmm : 8 * m ∣ 4 * (m * m)) :
    ∑ z ∈ Finset.range (4 * m), τ ^ (z * z)
      = 2 * ∑ w ∈ Finset.range m, (τ ^ 4) ^ (w * w) := by
  have h4m : (4 : ℕ) * m = 2 * (2 * m) := by ring
  rw [h4m, sum_range_two_mul, gauss_odd_vanishes hm hone hneg hmm, add_zero]
  have hev : ∀ w : ℕ, τ ^ ((2 * w) * (2 * w)) = (τ ^ 4) ^ (w * w) := by
    intro w
    rw [← pow_mul]
    congr 1
    ring
  rw [Finset.sum_congr rfl fun w _ => hev w]
  have hper : ∀ w : ℕ, (τ ^ 4) ^ ((m + w) * (m + w)) = (τ ^ 4) ^ (w * w) := by
    intro w
    rw [show m + w = w + m by ring]
    exact quadPhase_add_period (τ := τ ^ 4) (N := m)
      (by rw [← pow_mul]; rw [show 4 * (2 * m) = 8 * m by ring]; exact hone) hm2 w
  rw [sum_range_two_mul_of_periodic (fun w => (τ ^ 4) ^ (w * w)) m hper, two_mul]

/-! ### Base cases and the closed form -/

/-- `S(2) = 1 + τ`. -/
theorem gauss_two {R : Type*} [CommRing R] (τ : R) :
    ∑ z ∈ Finset.range 2, τ ^ (z * z) = 1 + τ := by
  simp [Finset.sum_range_succ]

/-- `S(4) = 2τ` when `τ⁴ = −1`. -/
theorem gauss_four {R : Type*} [CommRing R] {τ : R} (hneg : τ ^ 4 = -1) :
    ∑ z ∈ Finset.range 4, τ ^ (z * z) = 2 * τ := by
  have h9 : τ ^ 9 = τ := by
    rw [show (9 : ℕ) = 4 * 2 + 1 by norm_num, pow_add, pow_mul, hneg, pow_one]
    norm_num
  simp only [Finset.sum_range_succ, Finset.sum_range_zero]
  norm_num [h9, hneg]
  ring

/-- **THE CLOSED FORM, even levels.**  `S(4^{j+1}) = 2^{j+1}·τ^{4^j}` — the `ζ_8`
branch, since `τ^{4^j}` has order `8`. -/
theorem gauss_four_pow {R : Type*} [CommRing R] : ∀ (j : ℕ) (τ : R),
    τ ^ (4 ^ (j + 1)) = -1 →
      ∑ z ∈ Finset.range (4 ^ (j + 1)), τ ^ (z * z) = 2 ^ (j + 1) * τ ^ (4 ^ j)
  | 0, τ, hτ => by simpa using gauss_four (by simpa using hτ)
  | (j + 1), τ, hτ => by
      have hm2 : (2 : ℕ) ≤ 4 ^ (j + 1) := by
        have h1 : (1 : ℕ) ≤ 4 ^ j := Nat.one_le_pow _ _ (by norm_num)
        rw [show (4 : ℕ) ^ (j + 1) = 4 * 4 ^ j by ring]
        omega
      have hdvd2 : (2 : ℕ) ∣ 4 ^ (j + 1) := by
        rw [show (4 : ℕ) ^ (j + 1) = 4 * 4 ^ j by ring]
        exact ⟨2 * 4 ^ j, by ring⟩
      have hone : τ ^ (8 * 4 ^ (j + 1)) = 1 := by
        have : (8 : ℕ) * 4 ^ (j + 1) = 4 ^ (j + 2) * 2 := by ring
        rw [this, pow_mul, hτ]
        norm_num
      have hneg : τ ^ (4 * 4 ^ (j + 1)) = -1 := by
        rw [show (4 : ℕ) * 4 ^ (j + 1) = 4 ^ (j + 2) by ring]; exact hτ
      have hmm : (8 : ℕ) * 4 ^ (j + 1) ∣ 4 * (4 ^ (j + 1) * 4 ^ (j + 1)) := by
        refine ⟨2 * 4 ^ j, ?_⟩
        rw [show (4 : ℕ) ^ (j + 1) = 4 * 4 ^ j by ring]
        ring
      have hrec := gauss_rec hm2 hdvd2 hone hneg hmm
      rw [show (4 : ℕ) ^ (j + 2) = 4 * 4 ^ (j + 1) by ring, hrec]
      have hIH := gauss_four_pow j (τ ^ 4) (by rw [← pow_mul, show 4 * 4 ^ (j+1) = 4 ^ (j+2) by ring]; exact hτ)
      rw [hIH, ← pow_mul]
      rw [show 4 * 4 ^ j = 4 ^ (j + 1) by ring]
      ring

/-- **THE CLOSED FORM, odd levels.**  `S(2·4^j) = 2^j·(1 + τ^{4^j})` — the
`1 + ζ_8²` branch. -/
theorem gauss_two_mul_four_pow {R : Type*} [CommRing R] : ∀ (j : ℕ) (τ : R),
    τ ^ (2 * 4 ^ j) = -1 →
      ∑ z ∈ Finset.range (2 * 4 ^ j), τ ^ (z * z) = 2 ^ j * (1 + τ ^ (4 ^ j))
  | 0, τ, _ => by simpa using gauss_two τ
  | (j + 1), τ, hτ => by
      have hm2 : (2 : ℕ) ≤ 2 * 4 ^ j := by
        have : (1 : ℕ) ≤ 4 ^ j := Nat.one_le_pow _ _ (by norm_num)
        omega
      have hdvd2 : (2 : ℕ) ∣ 2 * 4 ^ j := ⟨4 ^ j, rfl⟩
      have hone : τ ^ (8 * (2 * 4 ^ j)) = 1 := by
        have : (8 : ℕ) * (2 * 4 ^ j) = (2 * 4 ^ (j + 1)) * 2 := by ring
        rw [this, pow_mul, hτ]
        norm_num
      have hneg : τ ^ (4 * (2 * 4 ^ j)) = -1 := by
        rw [show (4 : ℕ) * (2 * 4 ^ j) = 2 * 4 ^ (j + 1) by ring]; exact hτ
      have hmm : (8 : ℕ) * (2 * 4 ^ j) ∣ 4 * (2 * 4 ^ j * (2 * 4 ^ j)) := by
        refine ⟨4 ^ j, ?_⟩; ring
      have hrec := gauss_rec hm2 hdvd2 hone hneg hmm
      rw [show (2 : ℕ) * 4 ^ (j + 1) = 4 * (2 * 4 ^ j) by ring, hrec]
      have hIH := gauss_two_mul_four_pow j (τ ^ 4)
        (by rw [← pow_mul, show 4 * (2 * 4 ^ j) = 2 * 4 ^ (j + 1) by ring]; exact hτ)
      rw [hIH, ← pow_mul, show 4 * 4 ^ j = 4 ^ (j + 1) by ring]
      ring

end QuadPhase

end Proxigap.Domain
