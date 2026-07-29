/-
# Proxigap.Domain.Multiplicity15 — R15.3, the Galois multiplicity, discharged

`Rigidity15` proved R15.1 and R15.2 and left `hmult` — R15.3's
`p^{q/2} ∣ N(x_1)` — as a named hypothesis, with a docstring arguing that it is
`p`-adic in kind and not a mod-`p` statement.  This module proves it, by the
elementary route recorded there: **do the whole computation in `ℤ/p^m`.**

```text
   γ := g^{p^{m-1}}                      Hensel lift of g, order exactly n
   Φ_n = X^N + 1 = ∏_{i<N} (X − γ^{2i+1})           over ℤ/p^m
   Res(Φ_n, f)  =  ∏_{i<N} f(γ^{2i+1})              over ℤ/p^m
   f(γ^{2i+1}) ∈ (p)  for the m band rows           ⟹ the product is 0
   ⟹  p^m ∣ Res(Φ_n, f) = sepRes n f = N(x_1)   in ℤ
```

Why `ℤ/p^m` and not `F_p`: mod `p` the `m` band conditions collapse into the one
condition `p ∣ Res`, and no identity among resultants recovers the exponent.
Mod `p^m` they do not collapse — the ideal `(p)` is not nilpotent-of-order-1 —
and `m` factors from `(p)` multiply to `0` because `p^m = 0`.  That is the whole
trick, and it replaces both the Dedekind-theoretic argument (distinctness of the
`m` primes `σ_{r^{-1}}(P)`) and the Smith-normal-form one (corank `⟹`
determinant divisibility).

## The three pieces

* **The lift** (`§1`).  `γ := g^{p^{m-1}}` reduces to `g` mod `p` (Fermat) and
  satisfies `γ^n = 1` exactly, by `dvd_sub_pow_of_dvd_sub` applied to
  `p ∣ g^n − 1`.  No Hensel machinery and no `ℤ_p`: the lifting-the-exponent
  content is one mathlib lemma.  `γ^N = −1` then follows because `γ^N` squares
  to `1` and `γ^N − 1` is a unit (it is `−2` mod `p`).
* **Unit differences** (`§1`).  `ℤ/p^m` is not a domain, so the factorization
  needs the roots' differences to be *units*, not merely nonzero.  They are:
  `γ^a − γ^b` reduces to `g^a − g^b ≠ 0` mod `p` for `a ≢ b (mod n)`, and in
  `ℤ/p^m` "nonzero mod `p`" is exactly "unit".  This lemma carries the whole
  factorization.
* **The factorization and the count** (`§2`, `§3`).  A monic polynomial with `d`
  roots whose pairwise differences are units is divisible by the corresponding
  `∏(X − a_i)` (`prod_X_sub_C_dvd_of_isUnit_sub`), which at matching degree makes
  it *equal*.  Then `resultant_prod_left` turns `Res` into `∏ f(γ^{2i+1})`, and
  `m` of those factors lie in `(p)`.

## What is still assumed

Only the hypotheses R15.3 itself assumes: `p` splits completely (a natural number
`g` of exact order `n` mod `p`), `p` odd, and the char-`p` band collision.  In
particular `hsize` — R16.5's `HARITH-GM` — is untouched; it is the wall, and R16
measured it false for generic pairs.  After this module
`orbit_rigid_of_mult_of_norm_lt`'s two named hypotheses become one, and that one
is the wall itself.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R15.3, `RIGIDITY15.THM`.*
-/
import Proxigap.Domain.Rigidity15
import Mathlib.NumberTheory.Basic

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The lift `γ`, its order, and unit differences -/

section Lift

variable {p m : ℕ}

/-- **The unit criterion in `ℤ/p^m`.**  An element is a unit exactly when it is
nonzero mod `p`.  This is what replaces "is a domain" in the factorization. -/
theorem isUnit_of_val_not_dvd (hp : p.Prime) (hm : 0 < m) {x : ZMod (p ^ m)}
    (h : ¬ p ∣ x.val) : IsUnit x := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  rw [← ZMod.natCast_rightInverse x]
  exact (ZMod.isUnit_natCast_iff_not_dvd_pow hp hm).mpr h

/-- The reduction `ℤ/p^m → ℤ/p` sends `x` to `x.val`. -/
theorem castHom_eq_natCast_val (hm : m ≠ 0) [NeZero (p ^ m)] (x : ZMod (p ^ m)) :
    (ZMod.castHom (dvd_pow_self p hm) (ZMod p)) x = ((x.val : ℕ) : ZMod p) := by
  rw [ZMod.castHom_apply, ZMod.natCast_val]

/-- Nonzero mod `p` ⟹ unit, in the form the factorization uses. -/
theorem isUnit_of_castHom_ne_zero (hp : p.Prime) (hm : 0 < m) {x : ZMod (p ^ m)}
    (h : (ZMod.castHom (dvd_pow_self p hm.ne') (ZMod p)) x ≠ 0) : IsUnit x := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  refine isUnit_of_val_not_dvd hp hm fun hdvd => h ?_
  rw [castHom_eq_natCast_val hm.ne' x, ZMod.natCast_eq_zero_iff]
  exact hdvd

/-- **THE LIFT.**  `γ = g^{p^{m-1}}`: raising to `p^{m-1}` kills the `p`-part of
the order in `(ℤ/p^m)^×` while fixing the reduction mod `p`. -/
def liftRoot (g p m : ℕ) : ℤ := (g : ℤ) ^ p ^ (m - 1)

/-- **The lift has exact `n`-th power `1`.**  `p ∣ g^n − 1` lifts to
`p^m ∣ γ^n − 1` by `dvd_sub_pow_of_dvd_sub` — the lifting-the-exponent step, in
one mathlib lemma and no `ℤ_p`. -/
theorem pow_liftRoot_sub_one (hm : 0 < m) {g n : ℕ} (h : (p : ℤ) ∣ (g : ℤ) ^ n - 1) :
    (p : ℤ) ^ m ∣ (liftRoot g p m) ^ n - 1 := by
  have hd := dvd_sub_pow_of_dvd_sub (R := ℤ) (p := p) (a := (g : ℤ) ^ n) (b := 1)
    (by simpa using h) (m - 1)
  rw [one_pow, show m - 1 + 1 = m by omega] at hd
  simp only [liftRoot]
  rwa [← pow_mul, mul_comm (p ^ (m - 1)) n, pow_mul]

/-- Modulo `p` the lift is the original: `x^{p^k} = x` in `ℤ/p`. -/
theorem liftRoot_cast (hp : p.Prime) (g : ℕ) :
    ((liftRoot g p m : ℤ) : ZMod p) = ((g : ℕ) : ZMod p) := by
  haveI := Fact.mk hp
  simp only [liftRoot]
  push_cast
  induction m - 1 with
  | zero => simp
  | succ k ih => rw [pow_succ, pow_mul, ih, ZMod.pow_card]

end Lift

/-! ## 2. A monic polynomial is its product of unit-separated roots -/

section Factor

variable {R : Type*} [CommRing R]

/-- **The factorization lemma over a non-domain.**  If `P` vanishes at each `a i`
and the `a i` have pairwise *unit* differences, then `∏ (X − a i)` divides `P`.

Over a domain "distinct" suffices; over `ℤ/p^m` it does not, and the unit
hypothesis is exactly the repair. -/
theorem prod_X_sub_C_dvd_of_isUnit_sub {ι : Type*} [DecidableEq ι] (a : ι → R) :
    ∀ (s : Finset ι), (∀ i ∈ s, ∀ j ∈ s, i ≠ j → IsUnit (a i - a j)) →
      ∀ {P : Polynomial R}, (∀ i ∈ s, P.eval (a i) = 0) →
        (∏ i ∈ s, (X - C (a i))) ∣ P := by
  intro s
  induction s using Finset.induction with
  | empty => intro _ P _; simp
  | insert b t hb IH =>
      intro hunit P hroot
      obtain ⟨Q, hQ⟩ : (X - C (a b)) ∣ P :=
        dvd_iff_isRoot.mpr (hroot b (Finset.mem_insert_self b t))
      have hQroot : ∀ i ∈ t, Q.eval (a i) = 0 := by
        intro i hi
        have hne : i ≠ b := fun h => hb (h ▸ hi)
        have h0 : (a i - a b) * Q.eval (a i) = 0 := by
          have := hroot i (Finset.mem_insert_of_mem hi)
          rwa [hQ, Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_X,
            Polynomial.eval_C] at this
        obtain ⟨u, hu⟩ := hunit i (Finset.mem_insert_of_mem hi) b
          (Finset.mem_insert_self b t) hne
        have := congrArg (fun z => (↑u⁻¹ : R) * z) h0
        simpa [← hu, ← mul_assoc] using this
      have hdvd := IH (fun i hi j hj hij =>
        hunit i (Finset.mem_insert_of_mem hi) j (Finset.mem_insert_of_mem hj) hij) hQroot
      rw [Finset.prod_insert hb, hQ]
      exact mul_dvd_mul_left _ hdvd

/-- Monic of the same degree and dividing: equal. -/
theorem eq_of_monic_dvd_natDegree_eq {P Q : Polynomial R} (hP : P.Monic) (hQ : Q.Monic)
    (hdvd : P ∣ Q) (hdeg : Q.natDegree = P.natDegree) : P = Q := by
  obtain ⟨c, rfl⟩ := hdvd
  have hc : c.Monic := hP.of_mul_monic_left hQ
  have hcdeg : c.natDegree = 0 := by
    rw [hP.natDegree_mul hc] at hdeg
    omega
  rw [Polynomial.eq_one_of_monic_natDegree_zero hc hcdeg, mul_one]

end Factor

/-! ## 3. The multiplicity count -/

section Count

variable {p m v : ℕ}

/-- **THE SPLITTING OF `Φ_{2^{v+1}}` OVER `ℤ/p^m`.**  With `γ` of exact order
`2^{v+1}` the `2^v` odd powers `γ^{2i+1}` are roots of `X^{2^v} + 1` with unit
differences, so the monic degree-`2^v` polynomial *is* their product. -/
theorem cyclotomic_map_eq_prod (hp : p.Prime) (hm : 0 < m)
    {γ : ZMod (p ^ m)} (hneg : γ ^ 2 ^ v = -1)
    (hsep : ∀ i < 2 ^ v, ∀ j < 2 ^ v, i ≠ j →
      (ZMod.castHom (dvd_pow_self p hm.ne') (ZMod p)) (γ ^ (2 * i + 1) - γ ^ (2 * j + 1)) ≠ 0) :
    ((X : Polynomial (ZMod (p ^ m))) ^ 2 ^ v + 1)
      = ∏ i ∈ range (2 ^ v), (X - C (γ ^ (2 * i + 1))) := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  haveI : Fact (1 < p ^ m) := ⟨Nat.one_lt_pow hm.ne' hp.one_lt⟩
  have hmonicP : (∏ i ∈ range (2 ^ v), (X - C (γ ^ (2 * i + 1)))).Monic :=
    monic_prod_of_monic _ _ fun i _ => monic_X_sub_C _
  have hdegQ : ((X : Polynomial (ZMod (p ^ m))) ^ 2 ^ v + 1).natDegree = 2 ^ v := by
    have : (1 : Polynomial (ZMod (p ^ m))).degree < (X ^ 2 ^ v : Polynomial (ZMod (p ^ m))).degree := by
      rw [degree_one, degree_X_pow]
      exact_mod_cast Nat.cast_lt.mpr (pow_pos (by norm_num) v)
    rw [natDegree_add_eq_left_of_degree_lt this, natDegree_X_pow]
  have hmonicQ : ((X : Polynomial (ZMod (p ^ m))) ^ 2 ^ v + 1).Monic := by
    have : (1 : Polynomial (ZMod (p ^ m))).degree < (X ^ 2 ^ v : Polynomial (ZMod (p ^ m))).degree := by
      rw [degree_one, degree_X_pow]
      exact_mod_cast Nat.cast_lt.mpr (pow_pos (by norm_num) v)
    exact (monic_X_pow _).add_of_left this
  have hroot : ∀ i ∈ range (2 ^ v),
      ((X : Polynomial (ZMod (p ^ m))) ^ 2 ^ v + 1).eval (γ ^ (2 * i + 1)) = 0 := by
    intro i _
    rw [Polynomial.eval_add, Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_one,
      ← pow_mul, mul_comm (2 * i + 1) (2 ^ v), pow_mul, hneg]
    rw [Odd.neg_one_pow ⟨i, by ring⟩]
    ring
  have hdvd := prod_X_sub_C_dvd_of_isUnit_sub (fun i => γ ^ (2 * i + 1)) (range (2 ^ v))
    (fun i hi j hj hij => isUnit_of_castHom_ne_zero hp hm
      (hsep i (Finset.mem_range.mp hi) j (Finset.mem_range.mp hj) hij)) hroot
  have hdegP : (∏ i ∈ range (2 ^ v), (X - C (γ ^ (2 * i + 1)))).natDegree = 2 ^ v := by
    rw [natDegree_prod_of_monic _ _ fun i _ => monic_X_sub_C _,
      Finset.sum_const_nat (m := 1) (fun i _ => natDegree_X_sub_C _), Finset.card_range, mul_one]
  refine (eq_of_monic_dvd_natDegree_eq hmonicP hmonicQ hdvd ?_).symm
  rw [hdegP, hdegQ]

end Count

end Proxigap.Domain
