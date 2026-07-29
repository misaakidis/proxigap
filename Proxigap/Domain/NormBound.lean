/-
# Proxigap.Domain.NormBound — the archimedean bridge, and what remains of it

`PhasePlane`'s BREAK 1: every informal use of the constant `1 + ½log₂t` rests on
the estimate `|N(x_1)| ≤ (2√t)^{φ(n)}`, which was nowhere in the corpus.  This
module builds the **algebraic half** of that estimate — the exact bridge from the
integer `sepRes n f` to a product of complex absolute values — so that the
remaining work is purely analytic and has no algebra left in it.

```text
        |sepRes n f|  =  ∏_{u primitive n-th root} ‖f(u)‖        (over ℂ, exact)
```

`natAbs_sepRes_le_of_prod_le` is the consumable form: **any** bound on that
product of norms is a bound on the integer, with the resultant machinery already
discharged.  What is left for the analytic round is one inequality about
`∏ ‖f(u)‖` and nothing else.

## Analysis quarantine

This is the first `Analysis`/`ℂ` import under `Domain/`, and it is deliberately
confined here: the module's *output* (`natAbs_sepRes_le_of_prod_le`) is a
statement about `ℕ` and `ℝ` bounds on `sepRes`, so downstream consumers —
`Rigidity15`, `Multiplicity15`, `PhasePlane` — stay algebra-only.  Nothing in
`Domain/` imports `ℂ` except this file.

## What remains (and it is exactly two inequalities)

```text
   PARSEVAL   Σ_{k<n} ‖f(ζ^k)‖² = n · Σ_i |c_i|² = n · 2t      for ±1 coefficients on 2t support
   AM–GM      ∏_{u primitive} ‖f(u)‖² ≤ (Σ_u ‖f(u)‖² / φ(n))^{φ(n)} ≤ (4t)^{φ(n)}
```

giving `∏ ‖f(u)‖ ≤ (2√t)^{φ(n)}` and hence `|sepRes n f| ≤ (2√t)^{φ(n)}`.  Neither
is formalized here — but Parseval's two ingredients now are:
`sum_pow_mul_eq_ite` (the orthogonality kernel `Σ_{k<n} ζ^{km} = n·[n ∣ m]`, over
`ℂ`) and `conj_eq_pow_pred` (`conj ζ = ζ^{n−1}` on the unit circle, which is what
keeps the double sum free of negative exponents and `zpow`).  What is left of
step 2 is the double-sum expansion and the order swap on top of those two.  API reconnaissance for whoever takes them, so the next round
does not repeat it:

* mathlib's Parseval for polynomials is **continuous** — `Mathlib.Analysis.Polynomial.Fourier`'s
  `sum_sq_norm_coeff_eq_circleAverage` is an integral over the circle, not the
  finite `n`-point DFT.  The finite version has to be built from the orthogonality
  `Σ_{k<n} ζ^{k(i−j)} = n·[i = j]` (available algebraically), plus
  `conj (ζ^m) = ζ^{−m}` on the unit circle.  Roughly one page;
* AM–GM is `Real.geom_mean_le_arith_mean_weighted` (`Mathlib.Analysis.MeanInequalities`,
  line 130), stated with **`rpow`** weights `∏ z i ^ w i ≤ ∑ w i * z i`.  With
  `w ≡ 1/φ(n)` the conversion `rpow → pow` is the fiddly part; `geom_mean_le_arith_mean`
  (line 153) may be the better entry point.

## Why the sharpness matters, restated

With the crude triangle-inequality bound `‖f(u)‖ ≤ 2t` one gets `(2t)^{φ(n)}` and
the R15 firing condition becomes `φ(n)(1 + log₂t) < L·q/2`, which at R22's
beyond-Johnson point reads `10.4×10⁶ < 5.5×10⁶` — **false**.  So the crude bound
empties the region entirely; only the `√` version supports any of it.  That is why
this bridge is worth having exactly, rather than up to constants.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: `BEYOND.JOHNSON.TWO.LEMMAS.SHORT`, R22.4 caveat, R15.4.*
-/
import Proxigap.Domain.HistogramStability
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.RingTheory.RootsOfUnity.Complex

namespace Proxigap.Domain

open Finset Polynomial

section Archimedean

/-- **THE PRODUCT FORM, exactly.**  Over `ℂ` the cyclotomic polynomial splits into
its primitive roots, so the resultant `sepRes n f = Res(Φ_n, f)` is the product of
`f` over them — the identity that turns the algebraic separation constant into an
archimedean quantity. -/
theorem sepRes_cast_complex_eq_prod {n : ℕ} (hn : 0 < n) (f : Polynomial ℤ) :
    ((sepRes n f : ℤ) : ℂ)
      = ∏ u ∈ primitiveRoots n ℂ,
          Polynomial.eval u (f.map (Int.castRingHom ℂ)) := by
  classical
  set φ : ℤ →+* ℂ := Int.castRingHom ℂ with hφ
  set F : Polynomial ℂ := f.map φ with hF
  have hζ : IsPrimitiveRoot (Complex.exp (2 * Real.pi * Complex.I / n)) n :=
    Complex.isPrimitiveRoot_exp n hn.ne'
  have hsplit : cyclotomic n ℂ = ∏ u ∈ primitiveRoots n ℂ, (X - C u) :=
    cyclotomic_eq_prod_X_sub_primitiveRoots hζ
  have hmapΦ : (cyclotomic n ℤ).map φ = cyclotomic n ℂ := map_cyclotomic n φ
  have hn' : F.natDegree ≤ f.natDegree := Polynomial.natDegree_map_le
  have hdegP : (∏ u ∈ primitiveRoots n ℂ, (X - C u)).natDegree = Nat.totient n := by
    rw [natDegree_prod_of_monic _ _ fun i _ => monic_X_sub_C _,
      Finset.sum_const_nat (m := 1) (fun i _ => natDegree_X_sub_C _), mul_one,
      hζ.card_primitiveRoots]
  have hlc1 : (∏ u ∈ primitiveRoots n ℂ, ((X : Polynomial ℂ) - C u).leadingCoeff) = 1 :=
    Finset.prod_eq_one fun i _ => monic_X_sub_C i
  have hlc : (∏ u ∈ primitiveRoots n ℂ, ((X : Polynomial ℂ) - C u).leadingCoeff) ≠ 0 := by
    rw [hlc1]; exact one_ne_zero
  have hone : ∀ u : ℂ, (X - C u).resultant F 1 f.natDegree = Polynomial.eval u F := by
    intro u
    have := resultant_X_sub_C_pow_left u F 1 f.natDegree hn'
    rwa [pow_one, pow_one] at this
  have hprod := resultant_prod_left (primitiveRoots n ℂ)
    (fun u => (X : Polynomial ℂ) - C u) F f.natDegree hlc hn'
  rw [hdegP] at hprod
  have hcast : ∀ z : ℤ, ((z : ℤ) : ℂ) = φ z := fun _ => rfl
  have hmm := resultant_map_map (f := cyclotomic n ℤ) (g := f)
    (m := Nat.totient n) (n := f.natDegree) φ
  rw [sepRes_def, hcast, ← hmm, hmapΦ, hsplit, hprod]
  refine Finset.prod_congr rfl fun u _ => ?_
  rw [natDegree_X_sub_C]
  exact hone u

/-- **THE ABSOLUTE-VALUE IDENTITY.**  `|sepRes n f|` *is* the product of the
complex absolute values over the primitive roots — the equality behind the
consumable form, isolated because the squared version (`NormBound`'s step 3)
needs it as an equality, not an inequality. -/
theorem natAbs_sepRes_eq_prod_norm {n : ℕ} (hn : 0 < n) (f : Polynomial ℤ) :
    ((sepRes n f).natAbs : ℝ)
      = ∏ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u (f.map (Int.castRingHom ℂ))‖ := by
  classical
  have hkey : ‖((sepRes n f : ℤ) : ℂ)‖
      = ∏ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u (f.map (Int.castRingHom ℂ))‖ := by
    rw [sepRes_cast_complex_eq_prod hn f, norm_prod]
  have hnorm : ‖((sepRes n f : ℤ) : ℂ)‖ = ((sepRes n f).natAbs : ℝ) := by
    rw [show ((sepRes n f : ℤ) : ℂ) = ((sepRes n f : ℤ) : ℝ) by push_cast; ring,
      Complex.norm_real, Real.norm_eq_abs, ← Int.cast_abs, Int.abs_eq_natAbs]
    simp
  rw [← hnorm, hkey]

/-- **THE CONSUMABLE FORM.**  Any bound on the product of complex absolute values
is a bound on the integer `|sepRes n f|`.  All the resultant machinery is
discharged here; what a caller must still supply is one analytic inequality about
`∏ ‖f(u)‖`, with no algebra in it. -/
theorem natAbs_sepRes_le_of_prod_le {n : ℕ} (hn : 0 < n) (f : Polynomial ℤ) {C : ℝ}
    (h : ∏ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u (f.map (Int.castRingHom ℂ))‖ ≤ C) :
    ((sepRes n f).natAbs : ℝ) ≤ C := by
  rw [natAbs_sepRes_eq_prod_norm hn f]; exact h

/-! ## The orthogonality kernel over `ℂ`

Step 2's engine, restated over `ℂ` as the reconnaissance said it had to be.  This
is the one piece of finite-DFT Parseval that is genuinely reusable and it is
proved here; the double-sum assembly on top of it is not (see the docstring). -/

/-- **ORTHOGONALITY.**  For a primitive `n`-th root, `Σ_{k<n} ζ^{km}` is `n` when
`n ∣ m` and `0` otherwise — the kernel every finite Parseval argument runs on. -/
theorem sum_pow_mul_eq_ite {ζ : ℂ} {n : ℕ} (hζ : IsPrimitiveRoot ζ n) (m : ℕ) :
    ∑ k ∈ range n, ζ ^ (k * m) = if n ∣ m then (n : ℂ) else 0 := by
  by_cases h : n ∣ m
  · rw [if_pos h]
    have hone : ∀ k : ℕ, ζ ^ (k * m) = 1 := fun k => by
      rw [mul_comm, pow_mul, (hζ.pow_eq_one_iff_dvd m).mpr h, one_pow]
    rw [Finset.sum_congr rfl fun k _ => hone k]
    simp
  · rw [if_neg h]
    have hx1 : ζ ^ m ≠ 1 := fun hc => h ((hζ.pow_eq_one_iff_dvd m).mp hc)
    have hxn : (ζ ^ m) ^ n = 1 := by
      rw [← pow_mul, mul_comm, pow_mul, hζ.pow_eq_one, one_pow]
    have hgeom := geom_sum_mul (ζ ^ m) n
    rw [hxn, sub_self] at hgeom
    rcases mul_eq_zero.mp hgeom with h0 | h0
    · rw [Finset.sum_congr rfl fun k _ =>
        (show ζ ^ (k * m) = (ζ ^ m) ^ k by rw [← pow_mul, mul_comm])]
      exact h0
    · exact absurd (by linear_combination h0) hx1

/-- Conjugation on the unit circle is `ζ ↦ ζ^{n-1}` — the form the Parseval double
sum needs, with no negative exponents and no `zpow`. -/
theorem conj_eq_pow_pred {ζ : ℂ} {n : ℕ} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (hnorm : ‖ζ‖ = 1) : (starRingEnd ℂ) ζ = ζ ^ (n - 1) := by
  have hmul : ζ ^ (n - 1) * ζ = 1 := by
    rw [← pow_succ, show n - 1 + 1 = n by omega, hζ.pow_eq_one]
  have hne : ζ ≠ 0 := by
    intro hc; rw [hc, norm_zero] at hnorm; exact zero_ne_one hnorm
  have hconj : (starRingEnd ℂ) ζ * ζ = 1 := by
    have := Complex.normSq_eq_conj_mul_self (z := ζ)
    rw [Complex.normSq_eq_norm_sq, hnorm] at this
    simpa using this.symm
  exact mul_right_cancel₀ hne (by rw [hconj, hmul])


end Archimedean

end Proxigap.Domain
