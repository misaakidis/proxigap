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

end QuadPhase

end Proxigap.Domain
