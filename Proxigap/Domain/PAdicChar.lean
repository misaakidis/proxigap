/-
# Proxigap.Domain.PAdicChar — the additive character of `ℚ_[p]`

Formalization of §1.1 of Anna Blanco Cabanillas, *p-adic groups in Quantum Mechanics*
(TFG, Universitat de Barcelona, January 2022; advisor Artur Travesa) — specifically
Definitions 1.6 and 1.7:

```text
   Def. 1.6   {x} = Σ_{n=0}^{-k-1} x_{n+k} p^{n+k} ∈ ℤ[1/p]     (fractional part)
   Def. 1.7   χ : ℚ_p → ℂ*,  χ_u(x) = exp(2πi {ux}),            (additive character)
              χ(x + y) = χ(x) χ(y)
```

This is the object that carries the Weyl commutation relation of the `p`-adic Heisenberg
group (thesis §3.2–3.3): the group law of `H_p(V)` is `(u;α)·(v;β) = (u+v; αβ χ(½J(u,v)))`,
so `χ` *is* the cocycle, and everything analytic downstream rests on it being a character.

## Why it is built this way

The thesis defines `{x}` through the digit expansion `x = Σ_{n≥k} x_n p^n` and reads off
the finitely many negative-power digits.  Mathlib has no digit expansion for `ℚ_[p]`, so
instead of `{x} ∈ ℤ[1/p]` we build the composite

```text
   x  ↦  p^n x ∈ ℤ_[p]  ↦  (p^n x  mod  p^n) ∈ ZMod (p^n)  ↦  exp(2πi ·/p^n) ∈ Circle
```

for any `n` with `‖x‖ ≤ p^n`.  Writing `x = a/p^n` with `a ∈ ℤ_[p]`, the middle term is
`a mod p^n` and the composite is `exp(2πi (a mod p^n)/p^n)` — which is exactly
`exp(2πi {x})`, since `(a mod p^n)/p^n` is the negative-digit part of `x`.  So this is
Def. 1.7 verbatim, with the digit bookkeeping replaced by `PadicInt.toZModPow`.

The one thing that has to be proved rather than assumed is that the answer does not depend
on which `n` is used (`levelChar_eq`); additivity then follows because at a *common* level
everything in sight is already a homomorphism.

## Main results

* `levelChar_eq` — independence of the level `n`.  The technical core.
* `padicAddChar : AddChar ℚ_[p] Circle` — Def. 1.7, as a bundled additive character.
* `padicAddChar_apply_of_norm_le` — the computation rule at any valid level.
* `padicAddChar_eq_one_of_norm_le_one` — `χ` is trivial on `ℤ_[p]`, i.e. `{x} ∈ ℤ` there.
* `padicAddChar_p_inv_ne_one` and `exists_padicAddChar_ne_one` — `χ` is nontrivial,
  witnessed at `1/p`.  Together with the previous item this pins the conductor: `χ` is
  trivial on `ℤ_[p]` and on nothing larger.

## Scope

This file is exactly §1.1's character.  It does **not** build the Haar measure, the
Fourier transform (Prop. 1.12), the Heisenberg group (§3.2), or Stone–von Neumann (Thm 3.9);
those need infrastructure (a normalized `MeasureSpace ℚ_[p]` instance, Mackey theory) that
mathlib does not have, and none of them is stated here.  The symplectic half of §1.2 is in
`Proxigap.Domain.Symplectic`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.Analysis.SpecialFunctions.Complex.CircleAddChar

namespace Proxigap.Domain.PAdic

open scoped Real
open Complex (exp I)

variable {p : ℕ} [hp : Fact p.Prime]

/-- `ZMod (p ^ n)` is a nontrivial-modulus ring: needed to talk about `ZMod.toCircle`. -/
instance instNeZeroPowPrime (n : ℕ) : NeZero (p ^ n) := ⟨pow_ne_zero n hp.out.ne_zero⟩

/-! ## 1. Levels: `‖x‖ ≤ p ^ n` for some `n`

This replaces the thesis's "`x` has finitely many negative-power digits". -/

theorem one_lt_cast : (1 : ℝ) < p := by exact_mod_cast hp.out.one_lt

theorem cast_pos : (0 : ℝ) < (p : ℝ) := by exact_mod_cast hp.out.pos

/-- Every `p`-adic number is bounded by a power of `p` (Def. 1.4/1.6: the expansion has a
least index `k`, and `n = -k` works). -/
theorem exists_norm_le_pow (x : ℚ_[p]) : ∃ n : ℕ, ‖x‖ ≤ (p : ℝ) ^ n := by
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt ‖x‖ (one_lt_cast (p := p))
  exact ⟨n, hn.le⟩

/-- A level for `x`: some `n` with `‖x‖ ≤ p ^ n`.  Any level gives the same character
value (`levelChar_eq`), so the choice is immaterial. -/
noncomputable def level (x : ℚ_[p]) : ℕ := (exists_norm_le_pow x).choose

theorem norm_le_pow_level (x : ℚ_[p]) : ‖x‖ ≤ (p : ℝ) ^ level x :=
  (exists_norm_le_pow x).choose_spec

theorem norm_le_pow_of_le {x : ℚ_[p]} {m n : ℕ} (h : ‖x‖ ≤ (p : ℝ) ^ m) (hmn : m ≤ n) :
    ‖x‖ ≤ (p : ℝ) ^ n :=
  h.trans (by gcongr; exact one_lt_cast.le)

/-! ## 2. Clearing the denominator: `p ^ n x ∈ ℤ_[p]` -/

theorem norm_pow_mul_le_one {n : ℕ} {x : ℚ_[p]} (h : ‖x‖ ≤ (p : ℝ) ^ n) :
    ‖(p : ℚ_[p]) ^ n * x‖ ≤ 1 := by
  have hp0 : (0 : ℝ) < (p : ℝ) := cast_pos
  calc ‖(p : ℚ_[p]) ^ n * x‖ = (p : ℝ) ^ (-(n : ℤ)) * ‖x‖ := by
        rw [norm_mul, Padic.norm_p_pow]
    _ ≤ (p : ℝ) ^ (-(n : ℤ)) * (p : ℝ) ^ n :=
        mul_le_mul_of_nonneg_left h (zpow_pos hp0 _).le
    _ = 1 := by
        rw [zpow_neg, zpow_natCast]
        exact inv_mul_cancel₀ (by positivity)

/-- `shift n x = p ^ n x`, viewed in `ℤ_[p]`.  Writing `x = a / p ^ n`, this is `a`. -/
noncomputable def shift (n : ℕ) (x : ℚ_[p]) (h : ‖x‖ ≤ (p : ℝ) ^ n) : ℤ_[p] :=
  ⟨(p : ℚ_[p]) ^ n * x, norm_pow_mul_le_one h⟩

@[simp]
theorem coe_shift (n : ℕ) (x : ℚ_[p]) (h : ‖x‖ ≤ (p : ℝ) ^ n) :
    ((shift n x h : ℤ_[p]) : ℚ_[p]) = (p : ℚ_[p]) ^ n * x := rfl

theorem shift_add {n : ℕ} {x y : ℚ_[p]} (hx : ‖x‖ ≤ (p : ℝ) ^ n) (hy : ‖y‖ ≤ (p : ℝ) ^ n)
    (hxy : ‖x + y‖ ≤ (p : ℝ) ^ n) :
    shift n (x + y) hxy = shift n x hx + shift n y hy := by
  apply Subtype.ext
  push_cast [coe_shift]
  ring

/-- Raising the level multiplies the cleared numerator by `p ^ k`. -/
theorem shift_add_level {n k : ℕ} {x : ℚ_[p]} (hn : ‖x‖ ≤ (p : ℝ) ^ n)
    (hnk : ‖x‖ ≤ (p : ℝ) ^ (n + k)) :
    shift (n + k) x hnk = (p : ℤ_[p]) ^ k * shift n x hn := by
  apply Subtype.ext
  push_cast [coe_shift]
  ring

/-! ## 3. The level-`n` character, and independence of the level -/

/-- The level-`n` approximation to `χ(x) = exp(2πi{x})`: reduce the cleared numerator
`p ^ n x` modulo `p ^ n` and feed it to `exp(2πi ·/p ^ n)`. -/
noncomputable def levelChar (n : ℕ) (x : ℚ_[p]) (h : ‖x‖ ≤ (p : ℝ) ^ n) : Circle :=
  ZMod.toCircle (PadicInt.toZModPow n (shift n x h))

/-- The arithmetic heart of level-independence: multiplying the residue by `p ^ k` while
multiplying the modulus by `p ^ k` does not move the point on the circle, because
`(p ^ k j) / p ^ (n+k) = j / p ^ n`. -/
private theorem toCircle_pow_mul (n k j : ℕ) :
    ZMod.toCircle ((p ^ k * j : ℕ) : ZMod (p ^ (n + k)))
      = ZMod.toCircle ((j : ℕ) : ZMod (p ^ n)) := by
  have hp0 : (p : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hp.out.ne_zero
  apply Circle.coe_injective
  rw [ZMod.toCircle_natCast, ZMod.toCircle_natCast]
  congr 1
  push_cast
  field_simp
  ring

/-- The residue of the cleared numerator at level `n + k`, in terms of the one at level `n`. -/
private theorem toZModPow_shift_add_level {n k : ℕ} {x : ℚ_[p]} (hn : ‖x‖ ≤ (p : ℝ) ^ n)
    (hnk : ‖x‖ ≤ (p : ℝ) ^ (n + k)) :
    PadicInt.toZModPow (n + k) (shift (n + k) x hnk)
      = ((p ^ k * (PadicInt.toZModPow n (shift n x hn)).val : ℕ) : ZMod (p ^ (n + k))) := by
  set a : ℤ_[p] := shift n x hn with ha
  set j : ℕ := (PadicInt.toZModPow n a).val with hj
  -- `a ≡ j` mod `p ^ n`, i.e. `a - j` lies in the kernel of reduction at level `n`.
  have hjcast : ((j : ℕ) : ZMod (p ^ n)) = PadicInt.toZModPow n a := ZMod.natCast_zmod_val _
  have hmem : a - (j : ℤ_[p]) ∈ Ideal.span {(p : ℤ_[p]) ^ n} := by
    rw [← PadicInt.ker_toZModPow n, RingHom.mem_ker, map_sub, map_natCast, hjcast, sub_self]
  obtain ⟨c, hc⟩ := Ideal.mem_span_singleton.mp hmem
  -- Multiply that congruence by `p ^ k` to get one mod `p ^ (n+k)`.
  have hmem' : shift (n + k) x hnk - ((p ^ k * j : ℕ) : ℤ_[p])
      ∈ Ideal.span {(p : ℤ_[p]) ^ (n + k)} := by
    have hrw : shift (n + k) x hnk - ((p ^ k * j : ℕ) : ℤ_[p])
        = (p : ℤ_[p]) ^ k * (a - (j : ℤ_[p])) := by
      rw [shift_add_level hn hnk, ← ha]
      push_cast
      ring
    rw [hrw, hc]
    exact Ideal.mem_span_singleton.mpr ⟨c, by ring⟩
  have hker : shift (n + k) x hnk - ((p ^ k * j : ℕ) : ℤ_[p])
      ∈ RingHom.ker (PadicInt.toZModPow (n + k) : ℤ_[p] →+* ZMod (p ^ (n + k))) := by
    rw [PadicInt.ker_toZModPow]; exact hmem'
  rw [RingHom.mem_ker, map_sub, sub_eq_zero, map_natCast] at hker
  exact hker

/-- **Level-independence, one step up.** -/
theorem levelChar_add_level {n k : ℕ} {x : ℚ_[p]} (hn : ‖x‖ ≤ (p : ℝ) ^ n)
    (hnk : ‖x‖ ≤ (p : ℝ) ^ (n + k)) :
    levelChar (n + k) x hnk = levelChar n x hn := by
  rw [levelChar, levelChar, toZModPow_shift_add_level hn hnk]
  -- Only the right-hand side gets `a = ↑(a.val)`; rewriting both would also hit the
  -- `.val` already sitting inside the left-hand side's numerator.
  conv_rhs => rw [← ZMod.natCast_zmod_val (PadicInt.toZModPow n (shift n x hn))]
  exact toCircle_pow_mul (p := p) n k _

/-- **Level-independence.**  Any two levels for the same `x` give the same value, so the
level-`n` characters glue to a single function on `ℚ_[p]` — the thesis's `χ`. -/
theorem levelChar_eq {m n : ℕ} {x : ℚ_[p]} (hm : ‖x‖ ≤ (p : ℝ) ^ m)
    (hn : ‖x‖ ≤ (p : ℝ) ^ n) : levelChar m x hm = levelChar n x hn := by
  rcases le_total n m with h | h
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    exact levelChar_add_level hn hm
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le h
    exact (levelChar_add_level hm hn).symm

/-! ## 4. Definition 1.7: the additive character -/

/-- **Definition 1.7.**  The standard additive character `χ : ℚ_[p] → S¹`,
`χ(x) = exp(2πi{x})`, as a bundled `AddChar`.  Additivity — the thesis's
`χ(x + y) = χ(x) χ(y)` — is the `map_add_eq_mul'` field. -/
noncomputable def padicAddChar : AddChar ℚ_[p] Circle where
  toFun x := levelChar (level x) x (norm_le_pow_level x)
  map_zero_eq_one' := by
    have h0 : shift (level (0 : ℚ_[p])) 0 (norm_le_pow_level 0) = 0 := by
      apply Subtype.ext; simp
    simp only [levelChar, h0, map_zero, AddChar.map_zero_eq_one]
  map_add_eq_mul' x y := by
    -- Work at a level valid for `x`, `y` and `x + y` simultaneously; the ultrametric
    -- inequality is what makes one level suffice for the sum.
    set n : ℕ := max (level x) (level y) with hn
    have hx : ‖x‖ ≤ (p : ℝ) ^ n := norm_le_pow_of_le (norm_le_pow_level x) (le_max_left _ _)
    have hy : ‖y‖ ≤ (p : ℝ) ^ n := norm_le_pow_of_le (norm_le_pow_level y) (le_max_right _ _)
    have hxy : ‖x + y‖ ≤ (p : ℝ) ^ n :=
      (Padic.nonarchimedean x y).trans (max_le hx hy)
    show levelChar (level (x + y)) (x + y) _ = levelChar (level x) x _ * levelChar (level y) y _
    rw [levelChar_eq (norm_le_pow_level (x + y)) hxy, levelChar_eq (norm_le_pow_level x) hx,
      levelChar_eq (norm_le_pow_level y) hy]
    simp only [levelChar, shift_add hx hy hxy, map_add, AddChar.map_add_eq_mul]

/-- The computation rule: `χ` may be evaluated at *any* level, not just the chosen one. -/
theorem padicAddChar_apply_of_norm_le {n : ℕ} {x : ℚ_[p]} (h : ‖x‖ ≤ (p : ℝ) ^ n) :
    padicAddChar x = levelChar n x h :=
  levelChar_eq (norm_le_pow_level x) h

/-- **`χ` is trivial on `ℤ_[p]`.**  In the thesis's language, `{x} ∈ ℤ` when `|x|_p ≤ 1`,
so `exp(2πi{x}) = 1`.  Here level `0` is admissible and `ZMod (p ^ 0)` is trivial. -/
theorem padicAddChar_eq_one_of_norm_le_one {x : ℚ_[p]} (h : ‖x‖ ≤ 1) :
    padicAddChar x = 1 := by
  have h0 : ‖x‖ ≤ (p : ℝ) ^ (0 : ℕ) := by simpa using h
  haveI : Subsingleton (ZMod (p ^ 0)) := by rw [pow_zero]; infer_instance
  rw [padicAddChar_apply_of_norm_le h0, levelChar,
    Subsingleton.elim (PadicInt.toZModPow 0 (shift 0 x h0)) 0, AddChar.map_zero_eq_one]

/-- `χ` restricted to the ring of integers is trivial, stated on `ℤ_[p]` itself. -/
theorem padicAddChar_coe_padicInt (z : ℤ_[p]) : padicAddChar (z : ℚ_[p]) = 1 :=
  padicAddChar_eq_one_of_norm_le_one z.2

/-- **`χ` is nontrivial**, and `1/p` witnesses it: `{1/p} = 1/p ∉ ℤ`, so
`χ(1/p) = exp(2πi/p) ≠ 1`.  With the previous lemma this says the conductor of `χ` is
exactly `ℤ_[p]`. -/
theorem padicAddChar_p_inv_ne_one : padicAddChar ((p : ℚ_[p])⁻¹) ≠ 1 := by
  have hpne : (p : ℚ_[p]) ≠ 0 := Nat.cast_ne_zero.mpr hp.out.ne_zero
  have hnorm : ‖(p : ℚ_[p])⁻¹‖ ≤ (p : ℝ) ^ (1 : ℕ) := by
    rw [norm_inv, Padic.norm_p, pow_one]
    rw [inv_inv]
  -- At level `1` the cleared numerator is `p * (1/p) = 1`, whose residue is `1 ∈ ZMod p`.
  have hshift : shift 1 ((p : ℚ_[p])⁻¹) hnorm = 1 := by
    apply Subtype.ext
    push_cast [coe_shift]
    rw [pow_one]
    exact mul_inv_cancel₀ hpne
  haveI : Fact (1 < p ^ 1) := ⟨by simpa using hp.out.one_lt⟩
  rw [padicAddChar_apply_of_norm_le hnorm, levelChar, hshift, map_one]
  intro hcon
  -- `toCircle` is injective, so `toCircle 1 = 1 = toCircle 0` forces `1 = 0` in `ZMod p`.
  rw [← AddChar.map_zero_eq_one (ψ := (ZMod.toCircle : AddChar (ZMod (p ^ 1)) Circle))] at hcon
  exact one_ne_zero (ZMod.injective_toCircle hcon)

theorem exists_padicAddChar_ne_one : ∃ x : ℚ_[p], padicAddChar x ≠ 1 :=
  ⟨(p : ℚ_[p])⁻¹, padicAddChar_p_inv_ne_one⟩

end Proxigap.Domain.PAdic
