/-
Proxigap: Layer 1 of the `A0(5)` argument, in Lean.

`notes/layer1_ik_A05_theorem.md` §2 establishes, for general `(i,k)`,

    D_χ = g(χ⁻¹)·B,   B = Σ_{a,b} ρ^j(a)ρ^{−j'}(b) ψ(a^i − b^i) χ(a^k − b^k),

verified numerically to `8·10⁻¹¹`.  It is an exact algebraic identity, so it
belongs in Lean rather than in a numerical check.

**The abstract form.**  Nothing in it is about `(i,k)`, or about traces, or about
two indices.  It is: *summing a `χ⁻¹`-twisted additive character over `t` turns a
`ψ(t·v)` into a `χ(v)`*.  Stated for an arbitrary weight `w` and value map `v`
over an arbitrary finite index type, the whole of Layer 1 is one line of
`gaussSum_mulShift_eq`.

**Where `χ ≠ 1` is actually used.**  On the right-hand side the `v a = 0` terms
vanish for free — a Mathlib `MulChar` sends non-units to `0`, trivial or not
(`layer1_zero_terms`, which needs no hypothesis).  The nontriviality is needed on
the *left*: at `v = 0` the inner sum is `Σ_t χ⁻¹(t)`, which is `0` only for `χ`
nontrivial. That is exactly the case that made the identity look false for
`k ≥ 3` in the numerical work — the trivial character was included in the scan —
and it is the `A0(2)` case in the paper argument.

**Status.**  Builds; zero `sorry`.  This is the algebraic half of the `A0(5)`
generalisation; the analytic half (the Weil bound) is **not** in Mathlib — a
Loogle search for `Weil` returns nothing — and remains open per that note.
-/
import Mathlib.NumberTheory.GaussSum
import Mathlib.Tactic

namespace Proxigap

open Finset

variable {F F' : Type*} [Field F] [Fintype F] [CommRing F'] [IsDomain F']

/-- **The twist identity.**  `Σ_t χ⁻¹(t)·ψ(t·v) = χ(v)·g(χ⁻¹, ψ)`.  This is
`gaussSum_mulShift_eq` with the character inverted; for `v = 0` both sides are
`0` when `χ` is nontrivial. -/
theorem sum_twist (χ : MulChar F F') (hχ : χ ≠ 1) (ψ : AddChar F F') (v : F) :
    ∑ t : F, χ⁻¹ t * ψ (t * v) = χ v * gaussSum χ⁻¹ ψ := by
  classical
  have hinv : χ⁻¹ ≠ 1 := by
    intro h; exact hχ (by simpa using congrArg (·⁻¹) h)
  rcases eq_or_ne v 0 with rfl | hv
  · -- both sides vanish: `χ⁻¹` is nontrivial, and `χ 0 = 0`
    simp only [mul_zero, AddChar.map_zero_eq_one, mul_one]
    rw [MulChar.sum_eq_zero_of_ne_one hinv,
      MulChar.map_nonunit χ (by simp), zero_mul]
  · -- `v` is a unit, so this is `gaussSum_mulShift_eq`
    have h : ∑ t : F, χ⁻¹ t * ψ (t * v) = gaussSum χ⁻¹ (ψ.mulShift ((Units.mk0 v hv : Fˣ) : F)) := by
      unfold gaussSum
      exact Finset.sum_congr rfl (fun t _ => by
        rw [AddChar.mulShift_apply, Units.val_mk0, mul_comm v t])
    rw [h, gaussSum_mulShift_eq]
    simp

/-- **Layer 1, abstractly.**  For any finite index type, any weight `w` and any
value map `v`,

    Σ_t χ⁻¹(t) · (Σ_a w a · ψ(t·v a))  =  g(χ⁻¹, ψ) · Σ_a w a · χ(v a).

Applying it with `ι = 𝔽_p^× × 𝔽_p^×`, `w(a,b) = ρ^j(a)ρ^{−j'}(b)ψ(a^i−b^i)` and
`v(a,b) = a^k − b^k` is exactly `D_χ = g(χ⁻¹)·B`. -/
theorem layer1 {ι : Type*} [Fintype ι] (χ : MulChar F F') (hχ : χ ≠ 1) (ψ : AddChar F F')
    (w : ι → F') (v : ι → F) :
    ∑ t : F, χ⁻¹ t * ∑ a : ι, w a * ψ (t * v a)
      = gaussSum χ⁻¹ ψ * ∑ a : ι, w a * χ (v a) := by
  have hswap : ∑ t : F, χ⁻¹ t * ∑ a : ι, w a * ψ (t * v a)
      = ∑ a : ι, w a * ∑ t : F, χ⁻¹ t * ψ (t * v a) := by
    have e1 : ∀ t : F, χ⁻¹ t * ∑ a : ι, w a * ψ (t * v a)
        = ∑ a : ι, χ⁻¹ t * (w a * ψ (t * v a)) := fun t => Finset.mul_sum _ _ _
    simp only [e1]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl (fun a _ => by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl (fun t _ => by ring))
  rw [hswap, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun a _ => by rw [sum_twist χ hχ]; ring)

/-- **The degenerate terms drop, unconditionally.**  Where the value map
vanishes, so does the contribution: a Mathlib `MulChar` sends non-units to `0`
whether or not it is trivial.  No hypothesis on `χ` is needed here — the
nontriviality in `sum_twist` is needed for the *left*-hand side. -/
theorem layer1_zero_terms (χ : MulChar F F') {ι : Type*} [Fintype ι]
    (w : ι → F') (v : ι → F) (a : ι) (ha : v a = 0) :
    w a * χ (v a) = 0 := by
  rw [ha, MulChar.map_nonunit χ (by simp), mul_zero]

end Proxigap
