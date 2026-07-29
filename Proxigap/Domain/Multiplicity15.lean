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

end Proxigap.Domain
