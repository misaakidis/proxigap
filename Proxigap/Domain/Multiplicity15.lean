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

## The exponent, stated exactly

`orbit_rigid_of_norm_lt_split` carries a **per-row** exponent `M k` rather than a
uniform `q/2`, and that is deliberate.  At the dyadic row `2^k` the band rows this
argument can use directly are the odd multiples `2^k(2i+1) ≤ q`, of which there
are `≈ q/2^{k+1}`; so `M k ≈ q/2^{k+1}` is what falls out with no further
bookkeeping, and `M 0 = q/2` recovers R15.4's headline at the row that matters
most.

R15.3's uniform "`≥ q/2` for every `m` in the orbit" is still right, and the
missing factor `2^k` is exactly its "`2^s` units each": in the product
`∏_{i<2^v} f(γ^{2i+1})` the exponent `2^k(2i+1)` depends only on `i mod 2^{v-k}`,
so each row with `v₂ = k` occurs `2^k` times among the `2^v` factors.  Supplying
that wrap-around count is mechanical — it is a statement about the fibres of
`i ↦ 2^k(2i+1) mod 2^{v+1}` — and it is **not** formalized here; the abstract
`M` lets a caller pass either bound.  Recorded as the one piece of R15.3 that
this module leaves as arithmetic bookkeeping rather than proof.

## What is still assumed

Only what R15.3 itself assumes: `p` splits completely (a natural number `g` of
exact order `n` mod `p`) and the char-`p` band collision.  Note `p` odd is *not*
needed — `γ^{2^v} = −1` is obtained from `γ^{2^v} − 1` being a unit, not from
counting square roots of `1`.  In particular `hsize` — R16.5's `HARITH-GM` — is
untouched; it is the wall, and R16.4 measured it false for generic pairs.  After
this module `orbit_rigid_of_mult_of_norm_lt`'s two named hypotheses become one,
and that one is the wall itself.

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

/-- Divisible by `p` is the same as zero mod `p`. -/
theorem dvd_of_castHom_eq_zero (hp : p.Prime) (hm : 0 < m) {x : ZMod (p ^ m)}
    (h : (ZMod.castHom (dvd_pow_self p hm.ne') (ZMod p)) x = 0) :
    (p : ZMod (p ^ m)) ∣ x := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  rw [castHom_eq_natCast_val hm.ne' x, ZMod.natCast_eq_zero_iff] at h
  rw [← ZMod.natCast_rightInverse x]
  exact_mod_cast Nat.cast_dvd_cast (α := ZMod (p ^ m)) h

/-- Reduction commutes with evaluating a mapped integer polynomial. -/
theorem castHom_eval_map (hm : m ≠ 0) (f : Polynomial ℤ) (a : ZMod (p ^ m)) :
    (ZMod.castHom (dvd_pow_self p hm) (ZMod p))
        (Polynomial.eval a (f.map (Int.castRingHom (ZMod (p ^ m)))))
      = Polynomial.eval ((ZMod.castHom (dvd_pow_self p hm) (ZMod p)) a)
          (f.map (Int.castRingHom (ZMod p))) := by
  rw [Polynomial.eval_map, Polynomial.eval_map, Polynomial.hom_eval₂]
  congr 1
  exact Subsingleton.elim _ _

/-- **THE RESULTANT AS A PRODUCT OF EVALUATIONS, over `ℤ/p^m`.**  The splitting of
`Φ_n` turns `Res(Φ_n, f)` into `∏_{i<2^v} f(γ^{2i+1})` — the `φ(n)` conjugates,
indexed by the odd residues.  This is `N(x_1)` written out. -/
theorem sepRes_cast_eq_prod (hp : p.Prime) (hm : 0 < m)
    {γ : ZMod (p ^ m)} (hneg : γ ^ 2 ^ v = -1)
    (hsep : ∀ i < 2 ^ v, ∀ j < 2 ^ v, i ≠ j →
      (ZMod.castHom (dvd_pow_self p hm.ne') (ZMod p)) (γ ^ (2 * i + 1) - γ ^ (2 * j + 1)) ≠ 0)
    (f : Polynomial ℤ) :
    ((sepRes (2 ^ (v + 1)) f : ℤ) : ZMod (p ^ m))
      = ∏ i ∈ range (2 ^ v),
          Polynomial.eval (γ ^ (2 * i + 1)) (f.map (Int.castRingHom (ZMod (p ^ m)))) := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  haveI : Fact (1 < p ^ m) := ⟨Nat.one_lt_pow hm.ne' hp.one_lt⟩
  set φ : ℤ →+* ZMod (p ^ m) := Int.castRingHom (ZMod (p ^ m)) with hφ
  set F : Polynomial (ZMod (p ^ m)) := f.map φ with hF
  have hn : F.natDegree ≤ f.natDegree := Polynomial.natDegree_map_le
  have htot : Nat.totient (2 ^ (v + 1)) = 2 ^ v := by
    rw [Nat.totient_prime_pow Nat.prime_two (by omega)]
    simp
  have hmapΦ : (cyclotomic (2 ^ (v + 1)) ℤ).map φ = (X : Polynomial (ZMod (p ^ m))) ^ 2 ^ v + 1 := by
    rw [cyclotomic_two_pow_succ]
    simp
  have hsplitPoly := cyclotomic_map_eq_prod (v := v) hp hm hneg hsep
  have hdegP : (∏ i ∈ range (2 ^ v), (X - C (γ ^ (2 * i + 1)))).natDegree = 2 ^ v := by
    rw [natDegree_prod_of_monic _ _ fun i _ => monic_X_sub_C _,
      Finset.sum_const_nat (m := 1) (fun i _ => natDegree_X_sub_C _), Finset.card_range, mul_one]
  have hlc1 : (∏ i ∈ range (2 ^ v),
      ((X : Polynomial (ZMod (p ^ m))) - C (γ ^ (2 * i + 1))).leadingCoeff) = 1 :=
    Finset.prod_eq_one fun i _ => monic_X_sub_C _
  have hlc : (∏ i ∈ range (2 ^ v),
      ((X : Polynomial (ZMod (p ^ m))) - C (γ ^ (2 * i + 1))).leadingCoeff) ≠ 0 := by
    rw [hlc1]; exact one_ne_zero
  have hone : ∀ r : ZMod (p ^ m),
      (X - C r).resultant F 1 f.natDegree = Polynomial.eval r F := by
    intro r
    have := resultant_X_sub_C_pow_left r F 1 f.natDegree hn
    rwa [pow_one, pow_one] at this
  have hprod := resultant_prod_left (range (2 ^ v))
    (fun i => (X : Polynomial (ZMod (p ^ m))) - C (γ ^ (2 * i + 1))) F f.natDegree hlc hn
  rw [hdegP] at hprod
  have hcast : ∀ z : ℤ, ((z : ℤ) : ZMod (p ^ m)) = φ z := fun _ => rfl
  have hmm := resultant_map_map (f := cyclotomic (2 ^ (v + 1)) ℤ) (g := f)
    (m := Nat.totient (2 ^ (v + 1))) (n := f.natDegree) φ
  rw [sepRes_def, hcast, ← hmm, hmapΦ, htot, hsplitPoly, hprod]
  refine Finset.prod_congr rfl fun i _ => ?_
  rw [natDegree_X_sub_C]
  exact hone _

/-- **R15.3 — THE GALOIS MULTIPLICITY COUNT.**

If `p` splits completely (a natural number `g` of exact order `2^{v+1}` mod `p`)
and the char-`p` rows vanish on the `m` odd band rows `2i+1`, `i < m`, then

```text
        p^m  ∣  sepRes (2^{v+1}) f  =  N(x_1) .
```

The proof is entirely inside `ℤ/p^m`: `γ = g^{p^{m-1}}` has exact `n`-th power
`1` and `γ^{2^v} = −1`, so `Φ_n` splits into the `2^v` unit-separated linear
factors `X − γ^{2i+1}`; the resultant becomes `∏_i f(γ^{2i+1})`; the first `m`
factors lie in `(p)`; and `p^m = 0`.

Mod `p` this argument collapses — that is exactly the point, and why `m` has to
be carried as the modulus rather than as an exponent count. -/
theorem pow_dvd_sepRes_of_band (hp : p.Prime) (hm : 0 < m) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1)))
    {S : Finset ℕ} (hS : S ⊆ range (2 ^ v)) (hcard : m ≤ S.card)
    {f : Polynomial ℤ}
    (hband : ∀ i ∈ S, Polynomial.eval (((g : ℕ) : ZMod p) ^ (2 * i + 1))
      (f.map (Int.castRingHom (ZMod p))) = 0) :
    (p : ℤ) ^ m ∣ sepRes (2 ^ (v + 1)) f := by
  haveI : NeZero (p ^ m) := ⟨pow_ne_zero _ hp.pos.ne'⟩
  haveI := Fact.mk hp
  set ψ := ZMod.castHom (dvd_pow_self p hm.ne') (ZMod p) with hψ
  set γ : ZMod (p ^ m) := ((liftRoot g p m : ℤ) : ZMod (p ^ m)) with hγ
  -- the lift reduces to `g`
  have hred : ψ γ = ((g : ℕ) : ZMod p) := by
    rw [hγ, hψ, map_intCast, liftRoot_cast hp]
  -- and has exact `n`-th power one
  have hpow : γ ^ 2 ^ (v + 1) = 1 := by
    have hdp : (p : ℤ) ∣ (g : ℤ) ^ 2 ^ (v + 1) - 1 := by
      rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
      push_cast
      rw [hg.pow_eq_one, sub_self]
    have := pow_liftRoot_sub_one (p := p) hm hdp
    have h0 : ((liftRoot g p m ^ 2 ^ (v + 1) - 1 : ℤ) : ZMod (p ^ m)) = 0 := by
      rw [ZMod.intCast_zmod_eq_zero_iff_dvd]
      exact_mod_cast this
    push_cast at h0
    rw [hγ]
    linear_combination h0
  -- `γ^{2^v} = -1`, because it squares to one and `γ^{2^v} - 1` is a unit
  have hneg : γ ^ 2 ^ v = -1 := by
    have hsq : (γ ^ 2 ^ v - 1) * (γ ^ 2 ^ v + 1) = 0 := by
      have : (γ ^ 2 ^ v) ^ 2 = 1 := by rw [← pow_mul, mul_comm, ← pow_succ']; exact hpow
      linear_combination this
    have hunit : IsUnit (γ ^ 2 ^ v - 1) := by
      refine isUnit_of_castHom_ne_zero hp hm ?_
      rw [← hψ, map_sub, map_pow, hred, map_one]
      intro hzero
      have hone : ((g : ℕ) : ZMod p) ^ 2 ^ v = 1 := by linear_combination hzero
      have hlt : (2 : ℕ) ^ v < 2 ^ (v + 1) := by
        have := Nat.one_le_two_pow (n := v)
        rw [pow_succ]; omega
      have h0 : (2 : ℕ) ^ v ≠ 0 := (pow_pos (by norm_num : (0:ℕ) < 2) v).ne'
      exact hg.pow_ne_one_of_pos_of_lt h0 hlt hone
    have h0 := (hunit.mul_right_eq_zero).mp hsq
    linear_combination h0
  -- the odd powers are unit-separated
  have hsep : ∀ i < 2 ^ v, ∀ j < 2 ^ v, i ≠ j →
      ψ (γ ^ (2 * i + 1) - γ ^ (2 * j + 1)) ≠ 0 := by
    intro i hi j hj hij hzero
    rw [map_sub, map_pow, map_pow, hred, sub_eq_zero] at hzero
    have hib : 2 * i + 1 < 2 ^ (v + 1) := by rw [pow_succ]; omega
    have hjb : 2 * j + 1 < 2 ^ (v + 1) := by rw [pow_succ]; omega
    exact hij (by have := hg.pow_inj hib hjb hzero; omega)
  -- the band puts `m` of the factors in `(p)`, and `p^m = 0`
  set φ : ℤ →+* ZMod (p ^ m) := Int.castRingHom (ZMod (p ^ m)) with hφ
  have hzero : ((sepRes (2 ^ (v + 1)) f : ℤ) : ZMod (p ^ m)) = 0 := by
    rw [sepRes_cast_eq_prod hp hm hneg hsep f]
    have hsplit : (∏ i ∈ range (2 ^ v) \ S, Polynomial.eval (γ ^ (2 * i + 1)) (f.map φ))
          * ∏ i ∈ S, Polynomial.eval (γ ^ (2 * i + 1)) (f.map φ)
        = ∏ i ∈ range (2 ^ v), Polynomial.eval (γ ^ (2 * i + 1)) (f.map φ) :=
      Finset.prod_sdiff hS
    have hfac : ∀ i ∈ S,
        (p : ZMod (p ^ m)) ∣ Polynomial.eval (γ ^ (2 * i + 1)) (f.map φ) := by
      intro i hi
      refine dvd_of_castHom_eq_zero hp hm ?_
      rw [hφ, castHom_eval_map hm.ne' f, ← hψ, map_pow, hred]
      exact hband i hi
    have hdvd : (p : ZMod (p ^ m)) ^ S.card
        ∣ ∏ i ∈ S, Polynomial.eval (γ ^ (2 * i + 1)) (f.map φ) := by
      calc (p : ZMod (p ^ m)) ^ S.card = ∏ _i ∈ S, (p : ZMod (p ^ m)) := by
            rw [Finset.prod_const]
        _ ∣ _ := Finset.prod_dvd_prod_of_dvd _ _ hfac
    have hp0 : (p : ZMod (p ^ m)) ^ S.card = 0 := by
      have : (p : ZMod (p ^ m)) ^ S.card
          = (p : ZMod (p ^ m)) ^ m * (p : ZMod (p ^ m)) ^ (S.card - m) := by
        rw [← pow_add]; congr 1; omega
      rw [this, ← Nat.cast_pow, ZMod.natCast_self, zero_mul]
    rw [hp0, zero_dvd_iff] at hdvd
    rw [← hsplit, hdvd, mul_zero]
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at hzero
  exact_mod_cast hzero

/-! ## 4. The criterion, with `hmult` discharged -/

/-- Evaluating a twisted polynomial is evaluating at the twisted point. -/
theorem eval_map_twistPoly {R : Type*} [CommRing R] (φ : ℤ →+* R) (f : Polynomial ℤ)
    (x : R) (r : ℕ) :
    Polynomial.eval x ((twistPoly f r).map φ) = Polynomial.eval (x ^ r) (f.map φ) := by
  rw [twistPoly, Polynomial.map_comp, Polynomial.eval_comp]
  simp

/-- **THE MULTIPLICITY AT A DYADIC ROW.**  Applying `pow_dvd_sepRes_of_band` to the
row polynomial `f ∘ X^{2^s}`: its odd rows `2i+1` are `f`'s rows `2^s(2i+1)`, which
sit inside the band as long as `2^s(2m-1) ≤ q`. -/
theorem pow_dvd_sepRes_twistPoly (hp : p.Prime) (hm : 0 < m) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1))) (hmN : m ≤ 2 ^ v)
    {f : Polynomial ℤ} {s q : ℕ} (hqs : 2 ^ s * (2 * m - 1) ≤ q)
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval (((g : ℕ) : ZMod p) ^ r) (f.map (Int.castRingHom (ZMod p))) = 0) :
    (p : ℤ) ^ m ∣ sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ s)) := by
  refine pow_dvd_sepRes_of_band hp hm hg (S := range m)
    (fun i hi => Finset.mem_range.mpr (lt_of_lt_of_le (Finset.mem_range.mp hi) hmN))
    (by rw [Finset.card_range]) (fun i hi => ?_)
  have hilt : i < m := Finset.mem_range.mp hi
  rw [eval_map_twistPoly, ← pow_mul, mul_comm (2 * i + 1) (2 ^ s)]
  have h1 : 1 ≤ 2 ^ s * (2 * i + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
  refine hband _ h1 (le_trans (Nat.mul_le_mul_left _ ?_) hqs)
  omega

/-- The band row supplied by the orbit identity is a **power of two** — the shape
`Rigidity15.exists_band_odd_factor` produces but does not record. -/
theorem exists_dyadic_band_odd_factor {q m' : ℕ} (hq : 0 < q) (hm' : m' ≠ 0)
    (hnd : ¬ d0 q ∣ m') : ∃ k u : ℕ, 2 ^ k ≤ q ∧ Odd u ∧ m' = 2 ^ k * u := by
  obtain ⟨k, w, hw, hm⟩ := Nat.exists_eq_two_pow_mul_odd hm'
  have hkL : k ≤ Nat.log 2 q := by
    by_contra hk
    exact hnd (hm ▸ (Dvd.dvd.mul_right (pow_dvd_pow 2 (by omega)) w))
  exact ⟨k, w, le_trans (Nat.pow_le_pow_right (by norm_num) hkL)
    (Nat.pow_log_le_self 2 hq.ne'), hw, hm⟩

/-- Orbit rigidity needs only the **dyadic** rows. -/
theorem cyclotomic_dvd_twistPoly_of_dyadic {q : ℕ} (hq : 0 < q) {f : Polynomial ℤ}
    (hdy : ∀ k, 2 ^ k ≤ q → cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f (2 ^ k))
    {m' : ℕ} (hm' : m' ≠ 0) (hnd : ¬ d0 q ∣ m') :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m' := by
  obtain ⟨k, u, hkq, hu, rfl⟩ := exists_dyadic_band_odd_factor hq hm' hnd
  rw [← twistPoly_twistPoly]
  exact dvd_twistPoly_of_dvd hu (hdy k hkq)

/-- **R15, WITH `hmult` DISCHARGED.**

The char-`p` band collision plus the *single* named hypothesis `hsize` gives
char-`0` rigidity on the whole Galois orbit of the band.  Compare
`Rigidity15.orbit_rigid_of_mult_of_norm_lt`, which needed `hmult` too: the
multiplicity is now `pow_dvd_sepRes_twistPoly`, proved.

`hsize` is R16.5's `HARITH-GM` and is the wall — R16.4 measured it false for
generic pairs (`GM ≈ 2^{9.58}` against the required `GM < 2` at the prize).
Nothing here tries to discharge it. -/
theorem orbit_rigid_of_norm_lt_split (hp : p.Prime) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1)))
    {f : Polynomial ℤ} {q : ℕ} (hq : 0 < q) (M : ℕ → ℕ)
    (hM : ∀ k, 2 ^ k ≤ q → 0 < M k ∧ M k ≤ 2 ^ v ∧ 2 ^ k * (2 * M k - 1) ≤ q)
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval (((g : ℕ) : ZMod p) ^ r) (f.map (Int.castRingHom (ZMod p))) = 0)
    (hsize : ∀ k, 2 ^ k ≤ q →
      |sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ k))| < (p : ℤ) ^ M k)
    {m' : ℕ} (hm' : m' ≠ 0) (hnd : ¬ d0 q ∣ m') :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m' := by
  have hn : 0 < 2 ^ (v + 1) := pow_pos (by norm_num) _
  refine cyclotomic_dvd_twistPoly_of_dyadic hq (fun k hkq => ?_) hm' hnd
  obtain ⟨hMpos, hMN, hMq⟩ := hM k hkq
  refine cyclotomic_dvd_of_dvd_pow_of_abs_lt hn ?_ (hsize k hkq)
  exact pow_dvd_sepRes_twistPoly hp hMpos hg hMN hMq hband

end Count

/-! ## R37 — the per-row multiplicity, and the fibre count behind it

`orbit_rigid_of_norm_lt_split` carries an abstract per-row exponent `M`, and this
module's docstring flags the **wrap-around count** that fixes it as "mechanical …
not formalized here".  R37 prices that count and finds it is *not* worth zero:

```text
        M(l)  =  2^l · ⌈q / 2^{l+1}⌉                    (`dyadicMult`)
```

At `q = 4096`, `l = 12` the ceiling rounds `½` up to `1`, so `M(12) = 4096 = q`
— **twice** the uniform `q/2`.  The binding row moves from `l = 12` to `l = 11`
and the wall improves from 15.4943 to **14.9943 bits**.  The refinement is capped
at **one bit for every `q`** (`dyadicMult_le_two_mul`), attained exactly when `q`
is a power of two.

The count has two factors and this section proves the one that was being
asserted: **every fibre of the level-`l` exponent map has size exactly `2^l`**
(`card_dyadic_fibre`), because `2^l(2i+1) mod 2^{v+1}` depends on `i` only
through `i mod 2^{v−l}` (`dyadic_row_mod_eq_iff`).  The second factor — that
exactly `⌈q/2^{l+1}⌉` distinct level-`l` exponent values land in the band — and
the instantiation of `orbit_rigid_of_norm_lt_split` at `M := dyadicMult q` are
**not** formalized here; see the note at the end of this section for the precise
remaining statement. -/

section DyadicMult

/-- **R37's per-row multiplicity, CORRECTED.**

`dyadicMult q l = 2^l · ⌈⌊q/2^l⌋ / 2⌉` — the `2^l` is the wrap-around fibre size
(`card_dyadic_fibre`), and `⌈⌊q/2^l⌋/2⌉` is the number of **odd** `u` with
`2^l·u ≤ q`, which is what "distinct level-`l` exponent values inside the band"
actually counts.

**Audit finding (task #75).**  R37 gives the second factor as `⌈q/2^{l+1}⌉`, and
that is **wrong in general**: at `q = 5`, `l = 1` it predicts `2` admissible odd
values when there is only one (`2·1 = 2 ≤ 5` but `2·3 = 6 > 5`), so the old
formula returns `4` where the true count is `2`.  A sweep finds 419 disagreements
for `q < 200`.  The two agree **exactly when `2^l ∣ q`**
(`dyadicMult_eq_ceil_of_dvd`), which holds at every row of the prize band
`q = 4096`, so **R37's numbers stand where R37 used them** — the `+1` bit at
`l = 12` and the `14.9943`-bit wall are unaffected.  The formula must not be
quoted for general `q`. -/
def dyadicMult (q l : ℕ) : ℕ := 2 ^ l * ((q / 2 ^ l + 1) / 2)

/-- The ceiling identity the corrected count runs on: `⌈(N·k)/(2N)⌉ = ⌈k/2⌉`. -/
theorem ceil_half_eq {N k : ℕ} (hN : 0 < N) :
    (N * k + 2 * N - 1) / (2 * N) = (k + 1) / 2 := by
  have h2N : 0 < 2 * N := by omega
  rcases Nat.even_or_odd k with he | ho
  · obtain ⟨c, rfl⟩ := he
    have hrw : N * (c + c) + 2 * N - 1 = (2 * N - 1) + 2 * N * c := by
      have hx : N * (c + c) = 2 * N * c := by ring
      omega
    rw [hrw, Nat.add_mul_div_left _ _ h2N, Nat.div_eq_of_lt (by omega)]
    omega
  · obtain ⟨c, rfl⟩ := ho
    have hrw : N * (2 * c + 1) + 2 * N - 1 = (N - 1) + 2 * N * (c + 1) := by
      have hx : N * (2 * c + 1) = 2 * N * c + N := by ring
      have hy : 2 * N * (c + 1) = 2 * N * c + 2 * N := by ring
      omega
    rw [hrw, Nat.add_mul_div_left _ _ h2N, Nat.div_eq_of_lt (by omega)]
    omega

/-- **WHERE R37'S FORMULA IS CORRECT.**  When `2^l ∣ q` — every row of a
`2`-power band, in particular the whole prize band `q = 4096` — the corrected
count agrees with R37's `2^l·⌈q/2^{l+1}⌉`.  Outside that hypothesis it does not;
see `dyadicMult`'s docstring for the counterexample. -/
theorem dyadicMult_eq_ceil_of_dvd {q l : ℕ} (hdvd : 2 ^ l ∣ q) :
    dyadicMult q l = 2 ^ l * ((q + 2 ^ (l + 1) - 1) / 2 ^ (l + 1)) := by
  obtain ⟨k, rfl⟩ := hdvd
  have hp : 0 < (2 : ℕ) ^ l := pow_pos (by norm_num) _
  have hdiv : (2 : ℕ) ^ l * k / 2 ^ l = k := Nat.mul_div_cancel_left _ hp
  have h2 : (2 : ℕ) ^ (l + 1) = 2 * 2 ^ l := by rw [pow_succ']
  rw [dyadicMult, hdiv, h2, ceil_half_eq hp]

/-- **THE REFINEMENT IS CAPPED AT ONE BIT.**  `dyadicMult q l ≤ q` whenever
`2^l ≤ q`: the per-row multiplicity never exceeds twice the uniform `q/2`. -/
theorem dyadicMult_le {q l : ℕ} (hl : 2 ^ l ≤ q) : dyadicMult q l ≤ q := by
  have hp : 0 < (2 : ℕ) ^ l := pow_pos (by norm_num) _
  set P : ℕ := 2 ^ l with hPdef
  set A : ℕ := q / P with hA
  have hAP : P * A ≤ q := by
    have h := Nat.div_mul_le_self q P
    rw [← hA] at h
    rw [Nat.mul_comm]
    exact h
  show P * ((A + 1) / 2) ≤ q
  rcases Nat.even_or_odd A with he | ho
  · obtain ⟨c, hc⟩ := he
    have hcd : (A + 1) / 2 = c := by omega
    rw [hcd]
    exact le_trans (Nat.mul_le_mul_left P (by omega)) hAP
  · obtain ⟨c, hc⟩ := ho
    have hcd : (A + 1) / 2 = c + 1 := by omega
    rw [hcd]
    exact le_trans (Nat.mul_le_mul_left P (by omega)) hAP

/-- **THE TOP ROW, WHERE THE BIT COMES FROM.**  When `⌊q/2^l⌋ = 1` there is
exactly one admissible odd value and `dyadicMult q l = 2^l`.  At `q = 4096`,
`l = 12` this is `4096 = q` — **twice** the uniform `q/2`, R37's `+1` bit. -/
theorem dyadicMult_top {q l : ℕ} (h1 : q / 2 ^ l = 1) : dyadicMult q l = 2 ^ l := by
  rw [dyadicMult, h1]
  norm_num

/-- **THE BIT IS ATTAINED AT A `2`-POWER BAND.**  `dyadicMult (2^L) L = 2^L`,
twice the uniform `2^L / 2`.  With `dyadicMult_le` this is R37's pricing: at most
one bit for every `q`, exactly one bit at a `2`-power band. -/
theorem dyadicMult_two_pow (L : ℕ) : dyadicMult (2 ^ L) L = 2 ^ L :=
  dyadicMult_top (Nat.div_self (pow_pos (by norm_num) L))

/-- **THE ROW, REDUCED.**  `2^s(2i+1) mod 2^{v+1} = 2^s(2·(i mod 2^{v−s})+1)` —
the level-`s` row depends on `i` only through `i mod 2^{v−s}`, and this is the
explicit form. -/
theorem dyadic_row_mod {v s : ℕ} (hs : s ≤ v) (k : ℕ) :
    2 ^ s * (2 * k + 1) % 2 ^ (v + 1) = 2 ^ s * (2 * (k % 2 ^ (v - s)) + 1) := by
  have hsplit : (2 : ℕ) ^ (v + 1) = 2 ^ s * (2 * 2 ^ (v - s)) := by
    have hidx : s + (v - s + 1) = v + 1 := by omega
    rw [← hidx, pow_add, pow_succ']
  have hmpos : 0 < (2 : ℕ) ^ (v - s) := pow_pos (by norm_num) _
  rw [hsplit, Nat.mul_mod_mul_left]
  congr 1
  have h2 : (2 * k) % (2 * 2 ^ (v - s)) = 2 * (k % 2 ^ (v - s)) :=
    Nat.mul_mod_mul_left 2 k (2 ^ (v - s))
  have hkm := Nat.mod_lt k hmpos
  have hone : (1 : ℕ) % (2 * 2 ^ (v - s)) = 1 := Nat.mod_eq_of_lt (by omega)
  rw [Nat.add_mod, h2, hone, Nat.mod_eq_of_lt (by omega)]

/-- **THE CONGRUENCE BEHIND THE FIBRE COUNT.** -/
theorem dyadic_row_mod_eq_iff {v s : ℕ} (hs : s ≤ v) (i j : ℕ) :
    2 ^ s * (2 * i + 1) % 2 ^ (v + 1) = 2 ^ s * (2 * j + 1) % 2 ^ (v + 1)
      ↔ i % 2 ^ (v - s) = j % 2 ^ (v - s) := by
  rw [dyadic_row_mod hs i, dyadic_row_mod hs j]
  have hpow : 0 < (2 : ℕ) ^ s := pow_pos (by norm_num) _
  constructor
  · intro h
    have := Nat.eq_of_mul_eq_mul_left hpow h
    omega
  · intro h; rw [h]

/-- **THE FIBRE COUNT, PROVED.**  Every residue class mod `2^{v−s}` meets
`range (2^v)` in exactly `2^s` points — the wrap-around factor R15.3 needs and
that this module's docstring left as arithmetic bookkeeping. -/
theorem card_mod_fibre {v s : ℕ} (hs : s ≤ v) {j : ℕ} (hj : j < 2 ^ (v - s)) :
    ((range (2 ^ v)).filter (fun i => i % 2 ^ (v - s) = j)).card = 2 ^ s := by
  classical
  have hmpos : 0 < (2 : ℕ) ^ (v - s) := pow_pos (by norm_num) _
  set m : ℕ := 2 ^ (v - s) with hm
  have hsm : (2 : ℕ) ^ v = 2 ^ s * m := by rw [hm, ← pow_add]; congr 1; omega
  have hset : (range (2 ^ v)).filter (fun i => i % m = j)
      = (range (2 ^ s)).image (fun t => j + t * m) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨hilt, hmod⟩
      refine ⟨i / m, ?_, ?_⟩
      · rw [Nat.div_lt_iff_lt_mul hmpos, ← hsm]; exact hilt
      · have hmd := Nat.mod_add_div i m
        rw [hmod] at hmd
        rw [Nat.mul_comm (i / m) m]
        exact hmd
    · rintro ⟨t, htlt, rfl⟩
      refine ⟨?_, ?_⟩
      · have hstep : j + t * m < (t + 1) * m := by
          have : (t + 1) * m = m + t * m := by ring
          omega
        have hmono : (t + 1) * m ≤ 2 ^ s * m := Nat.mul_le_mul_right m (by omega)
        rw [hsm]
        omega
      · rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hj]
  rw [hset, Finset.card_image_of_injective _ (fun a b hab => by
    have hmul : a * m = b * m := by omega
    exact Nat.eq_of_mul_eq_mul_right hmpos hmul), Finset.card_range]

/-- The fibres of the level-`s` row map itself all have size `2^s`. -/
theorem card_dyadic_fibre {v s : ℕ} (hs : s ≤ v) (j : ℕ) :
    ((range (2 ^ v)).filter
        (fun i => 2 ^ s * (2 * i + 1) % 2 ^ (v + 1)
          = 2 ^ s * (2 * j + 1) % 2 ^ (v + 1))).card = 2 ^ s := by
  classical
  have hmpos : 0 < (2 : ℕ) ^ (v - s) := pow_pos (by norm_num) _
  have hrw : ((range (2 ^ v)).filter
      (fun i => 2 ^ s * (2 * i + 1) % 2 ^ (v + 1)
        = 2 ^ s * (2 * j + 1) % 2 ^ (v + 1)))
      = (range (2 ^ v)).filter (fun i => i % 2 ^ (v - s) = j % 2 ^ (v - s)) := by
    refine Finset.filter_congr fun i _ => ?_
    exact dyadic_row_mod_eq_iff hs i j
  rw [hrw]
  exact card_mod_fibre hs (Nat.mod_lt _ hmpos)

/-! ### The band count — R37's second factor, proved -/

/-- **THE BAND COUNT.**  Exactly `dyadicMult q s` of the `i < 2^v` have their
level-`s` row inside the band `[1, q]`.  This is `card_mod_fibre` summed over the
admissible odd values, and it is the step that turns R37's hand argument into a
theorem — **and the step that caught R37's formula error**: the admissible values
are the odd `u` with `2^s·u ≤ q`, of which there are `⌈⌊q/2^s⌋/2⌉`, *not*
`⌈q/2^{s+1}⌉`. -/
theorem card_band_dyadic_values {v s q : ℕ} (hs : s ≤ v) (hq : q < 2 ^ (v + 1)) :
    ((range (2 ^ v)).filter
        (fun i => 2 ^ s * (2 * i + 1) % 2 ^ (v + 1) ≤ q)).card = dyadicMult q s := by
  classical
  have hps : 0 < (2 : ℕ) ^ s := pow_pos (by norm_num) _
  have hmpos : 0 < (2 : ℕ) ^ (v - s) := pow_pos (by norm_num) _
  set m : ℕ := 2 ^ (v - s) with hm
  set A : ℕ := q / 2 ^ s with hA
  have hAlt : A < 2 * m := by
    have h1 : (2 : ℕ) ^ (v + 1) = 2 ^ s * (2 * m) := by
      have hidx : s + (v - s + 1) = v + 1 := by omega
      rw [hm, ← hidx, pow_add, pow_succ']
    rw [hA, Nat.div_lt_iff_lt_mul hps]
    calc q < 2 ^ (v + 1) := hq
      _ = 2 * m * 2 ^ s := by rw [h1]; ring
  -- the row condition is a condition on `i % m`
  have hcond : ∀ i : ℕ, (2 ^ s * (2 * i + 1) % 2 ^ (v + 1) ≤ q)
      ↔ (i % m < (A + 1) / 2) := by
    intro i
    rw [dyadic_row_mod hs i, ← hm]
    rw [show 2 ^ s * (2 * (i % m) + 1) = (2 * (i % m) + 1) * 2 ^ s by ring,
      ← Nat.le_div_iff_mul_le hps, ← hA]
    omega
  have hset : (range (2 ^ v)).filter (fun i => 2 ^ s * (2 * i + 1) % 2 ^ (v + 1) ≤ q)
      = (range ((A + 1) / 2)).biUnion
          (fun j => (range (2 ^ v)).filter (fun i => i % m = j)) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_biUnion]
    constructor
    · rintro ⟨hilt, hb⟩
      exact ⟨i % m, (hcond i).mp hb, hilt, rfl⟩
    · rintro ⟨j, hj, hilt, hmod⟩
      exact ⟨hilt, (hcond i).mpr (by rw [hmod]; exact hj)⟩
  rw [hset, Finset.card_biUnion]
  · have hcards : ∀ j ∈ range ((A + 1) / 2),
        ((range (2 ^ v)).filter (fun i => i % m = j)).card = 2 ^ s := by
      intro j hj
      have hjm : j < m := by
        have := Finset.mem_range.mp hj
        omega
      exact card_mod_fibre hs hjm
    rw [Finset.sum_congr rfl hcards, Finset.sum_const, Finset.card_range, smul_eq_mul,
      dyadicMult, ← hA]
    ring
  · intro x hx y hy hxy
    simp only [Finset.disjoint_left, Finset.mem_filter]
    rintro i ⟨-, hix⟩ ⟨-, hiy⟩
    exact hxy (hix ▸ hiy ▸ rfl)

/-! ### The multiplicity at a dyadic row, with the honest count -/

section Threading

variable {p v : ℕ}

/-- A root of unity only sees its exponent mod the order. -/
theorem pow_eq_pow_mod_order {x : ZMod p} {n : ℕ} (hx : x ^ n = 1) (r : ℕ) :
    x ^ r = x ^ (r % n) := by
  conv_lhs => rw [← Nat.div_add_mod r n]
  rw [pow_add, pow_mul, hx, one_pow, one_mul]

/-- **THE MULTIPLICITY AT A DYADIC ROW, with the wrap-around counted.**

`pow_dvd_sepRes_twistPoly` uses `range m` and needs `2^s(2m−1) ≤ q`, which throws
away every `i` whose row *wraps*.  Feeding `card_band_dyadic_values`'s `Finset`
to `pow_dvd_sepRes_of_band` instead keeps them, and the exponent becomes the full
`dyadicMult q s` — R37's refinement, now with both of its factors proved. -/
theorem pow_dvd_sepRes_twistPoly_dyadic (hp : p.Prime) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1)))
    {f : Polynomial ℤ} {s q : ℕ} (hs : s ≤ v) (hq : q < 2 ^ (v + 1))
    (hsq : 2 ^ s ≤ q) (hmN : dyadicMult q s ≤ 2 ^ v)
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval (((g : ℕ) : ZMod p) ^ r) (f.map (Int.castRingHom (ZMod p))) = 0) :
    (p : ℤ) ^ (dyadicMult q s) ∣ sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ s)) := by
  classical
  have hps : 0 < (2 : ℕ) ^ s := pow_pos (by norm_num) _
  have hApos : 0 < dyadicMult q s := by
    have hA1 : 1 ≤ q / 2 ^ s := (Nat.one_le_div_iff hps).mpr hsq
    rw [dyadicMult]
    have : 0 < (q / 2 ^ s + 1) / 2 := by omega
    positivity
  refine pow_dvd_sepRes_of_band hp hApos hg
    (S := (range (2 ^ v)).filter (fun i => 2 ^ s * (2 * i + 1) % 2 ^ (v + 1) ≤ q))
    (Finset.filter_subset _ _)
    (le_of_eq (card_band_dyadic_values hs hq).symm) (fun i hi => ?_)
  obtain ⟨-, hib⟩ := Finset.mem_filter.mp hi
  rw [eval_map_twistPoly, ← pow_mul, mul_comm (2 * i + 1) (2 ^ s),
    pow_eq_pow_mod_order hg.pow_eq_one (2 ^ s * (2 * i + 1))]
  refine hband _ ?_ hib
  rw [dyadic_row_mod hs i]
  exact Nat.one_le_iff_ne_zero.mpr (by positivity)

/-- **R15 AT THE DYADIC ROWS, WITH THE HONEST MULTIPLICITY.**

`orbit_rigid_of_norm_lt_split`'s `hM` carries the condition `2^k(2·M k − 1) ≤ q`,
which is exactly the *old* count — it forces `M` to ignore every row that wraps.
This variant drops it and takes `M := dyadicMult q`, discharging the multiplicity
through `pow_dvd_sepRes_twistPoly_dyadic`.  At a `2`-power band it is a strictly
weaker `hsize` at the top row (exponent `q` instead of `q/2`), hence a strictly
stronger theorem there; elsewhere the two agree. -/
theorem orbit_rigid_of_norm_lt_dyadic (hp : p.Prime) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1)))
    {f : Polynomial ℤ} {q : ℕ} (hq : 0 < q) (hqlt : q < 2 ^ (v + 1))
    (hdom : ∀ k, 2 ^ k ≤ q → k ≤ v ∧ dyadicMult q k ≤ 2 ^ v)
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval (((g : ℕ) : ZMod p) ^ r) (f.map (Int.castRingHom (ZMod p))) = 0)
    (hsize : ∀ k, 2 ^ k ≤ q →
      |sepRes (2 ^ (v + 1)) (twistPoly f (2 ^ k))| < (p : ℤ) ^ (dyadicMult q k))
    {m' : ℕ} (hm' : m' ≠ 0) (hnd : ¬ d0 q ∣ m') :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly f m' := by
  refine cyclotomic_dvd_twistPoly_of_dyadic hq (fun k hkq => ?_) hm' hnd
  obtain ⟨hkv, hMN⟩ := hdom k hkq
  refine cyclotomic_dvd_of_dvd_pow_of_abs_lt (pow_pos (by norm_num) _) ?_ (hsize k hkq)
  exact pow_dvd_sepRes_twistPoly_dyadic hp hg hkv hqlt hkq hMN hband

end Threading

/-! ### What is *not* formalized here, precisely

`card_dyadic_fibre` proves the wrap-around factor `2^l`.  Two things remain
before `orbit_rigid_of_norm_lt_split` can be instantiated at `M := dyadicMult q`,
and both are stated here rather than assumed:

```text
  (i)   card_band_dyadic_values :
          ((range (2^v)).filter fun i =>
              1 ≤ 2^s*(2*i+1) % 2^(v+1) ∧ 2^s*(2*i+1) % 2^(v+1) ≤ q).card
            = dyadicMult q s                              -- for s ≤ v, q < 2^(v+1)
  (ii)  pow_dvd_sepRes_twistPoly_dyadic :
          the same statement as pow_dvd_sepRes_twistPoly with `m := dyadicMult q s`,
          obtained by feeding (i)'s Finset to pow_dvd_sepRes_of_band instead of
          `range m`.
```

`(i)` is `card_dyadic_fibre` summed over the `⌈q/2^{s+1}⌉` admissible odd values
`u` (the fibres are disjoint and each contributes `2^s`); `(ii)` is then a
one-line substitution.  Neither is done, so **nothing below consumes
`dyadicMult` yet** — the definition and its arithmetic are in place, and the
fibre count they rest on is proved rather than asserted, which is the part R37's
pricing actually depended on. -/

end DyadicMult

end Proxigap.Domain
