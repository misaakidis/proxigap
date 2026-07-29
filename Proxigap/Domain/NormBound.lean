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
import Mathlib.Analysis.MeanInequalities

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

/-- The diagonal test.  `i + (n−1)·j ≡ i − j (mod n)`, so on residues below `n`
the orthogonality kernel fires exactly on `i = j` — the combinatorial heart of the
finite Parseval identity, kept entirely inside `ℕ`. -/
theorem dvd_add_pred_mul_iff {n i j : ℕ} (hn : 0 < n) (hi : i < n) (hj : j < n) :
    n ∣ i + (n - 1) * j ↔ i = j := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hpred : m + 1 - 1 = m := by omega
  rw [hpred]
  constructor
  · rintro ⟨a, ha⟩
    have hkey : (m + 1) * a + j = i + (m + 1) * j := by
      have : i + m * j + j = i + (m + 1) * j := by ring
      omega
    have h1 : ((m + 1) * a + j) % (m + 1) = j % (m + 1) := Nat.mul_add_mod _ _ _
    have h2 : (i + (m + 1) * j) % (m + 1) = i % (m + 1) := Nat.add_mul_mod_self_left _ _ _
    rw [hkey, h2] at h1
    rw [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at h1
    exact h1
  · rintro rfl
    exact ⟨i, by ring⟩

/-! ## Step 2 — the finite Parseval identity -/

/-- **PARSEVAL, finite form.**  For any integer coefficient vector supported on
`range n` and any primitive `n`-th root `ζ`, the `n`-point DFT is an isometry up
to the factor `n`:

```text
      Σ_{k<n} ‖Σ_{j<n} c_j ζ^{jk}‖²  =  n · Σ_{j<n} c_j²
```

This is the finite analogue mathlib does not have (its polynomial Parseval is a
circle *integral*); it is built here from `sum_pow_mul_eq_ite` and
`conj_eq_pow_pred`, with every exponent in `ℕ`. -/
theorem sum_normSq_dft {ζ : ℂ} {n : ℕ} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (c : ℕ → ℤ) :
    ∑ k ∈ range n, ‖∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)‖ ^ 2
      = (n : ℝ) * ∑ j ∈ range n, ((c j : ℝ)) ^ 2 := by
  classical
  have hconj : (starRingEnd ℂ) ζ = ζ ^ (n - 1) :=
    conj_eq_pow_pred hn hζ (hζ.norm'_eq_one hn.ne')
  -- (a) each squared norm is the diagonal-free double sum
  have hterm : ∀ k : ℕ,
      ((‖∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)‖ ^ 2 : ℝ) : ℂ)
        = ∑ i ∈ range n, ∑ j ∈ range n,
            ((c i : ℂ) * (c j : ℂ)) * ζ ^ (k * (i + (n - 1) * j)) := by
    intro k
    have h1 : ((‖∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)‖ ^ 2 : ℝ) : ℂ)
        = (∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k))
          * (starRingEnd ℂ) (∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)) := by
      rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]
    have h2 : ∀ j : ℕ, (starRingEnd ℂ) ((c j : ℂ) * ζ ^ (j * k))
        = (c j : ℂ) * ζ ^ ((n - 1) * (j * k)) := by
      intro j
      rw [map_mul, map_pow, hconj, ← pow_mul, map_intCast]
    rw [h1, map_sum, Finset.sum_congr rfl fun j _ => h2 j, Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [show k * (i + (n - 1) * j) = i * k + (n - 1) * (j * k) by ring, pow_add]
    ring
  -- (b) sum over `k`, swap, collapse with the orthogonality kernel
  have hmain : ∑ k ∈ range n, ((‖∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)‖ ^ 2 : ℝ) : ℂ)
      = (n : ℂ) * ∑ j ∈ range n, ((c j : ℂ)) ^ 2 := by
    rw [Finset.sum_congr rfl fun k _ => hterm k]
    rw [Finset.sum_comm]
    have hswap : ∀ i ∈ range n,
        ∑ k ∈ range n, ∑ j ∈ range n, ((c i : ℂ) * (c j : ℂ)) * ζ ^ (k * (i + (n - 1) * j))
          = ((c i : ℂ)) ^ 2 * (n : ℂ) := by
      intro i hi
      have hi' : i < n := Finset.mem_range.mp hi
      rw [Finset.sum_comm]
      have hinner : ∀ j ∈ range n,
          ∑ k ∈ range n, ((c i : ℂ) * (c j : ℂ)) * ζ ^ (k * (i + (n - 1) * j))
            = if j = i then ((c i : ℂ) * (c j : ℂ)) * (n : ℂ) else 0 := by
        intro j hj
        have hj' : j < n := Finset.mem_range.mp hj
        rw [← Finset.mul_sum, sum_pow_mul_eq_ite hζ]
        rcases eq_or_ne j i with rfl | hne
        · rw [if_pos rfl, if_pos ((dvd_add_pred_mul_iff hn hj' hj').mpr rfl)]
        · rw [if_neg hne,
            if_neg (fun hc => hne ((dvd_add_pred_mul_iff hn hi' hj').mp hc).symm), mul_zero]
      rw [Finset.sum_congr rfl hinner, Finset.sum_ite_eq' (range n) i
        (fun j => ((c i : ℂ) * (c j : ℂ)) * (n : ℂ)), if_pos hi]
      ring
    rw [Finset.sum_congr rfl hswap, ← Finset.sum_mul, mul_comm]
  -- (c) descend from `ℂ` to `ℝ`
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum, hmain]
  push_cast
  ring

/-- **THE PRIMITIVE-ROOT RESTRICTION.**  A nonnegative sum over the primitive
`n`-th roots is dominated by the sum over *all* `n`-th roots, indexed as the
powers `ζ^k`, `k < n` — the bridge from `sepRes`'s product (over primitive roots)
to Parseval's sum (over the full DFT grid). -/
theorem sum_primitiveRoots_le {ζ : ℂ} {n : ℕ} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (F : ℂ → ℝ) (hF : ∀ u, 0 ≤ F u) :
    ∑ u ∈ primitiveRoots n ℂ, F u ≤ ∑ k ∈ range n, F (ζ ^ k) := by
  classical
  haveI : NeZero n := ⟨hn.ne'⟩
  have himg : primitiveRoots n ℂ ⊆ (range n).image (fun k => ζ ^ k) := by
    intro u hu
    have hu' : IsPrimitiveRoot u n := isPrimitiveRoot_of_mem_primitiveRoots hu
    obtain ⟨i, hi, hiu⟩ := hζ.eq_pow_of_pow_eq_one hu'.pow_eq_one
    exact Finset.mem_image.mpr ⟨i, Finset.mem_range.mpr hi, hiu⟩
  calc ∑ u ∈ primitiveRoots n ℂ, F u
      ≤ ∑ u ∈ (range n).image (fun k => ζ ^ k), F u :=
        Finset.sum_le_sum_of_subset_of_nonneg himg (fun u _ _ => hF u)
    _ = ∑ k ∈ range n, F (ζ ^ k) :=
        Finset.sum_image fun a ha b hb h =>
          hζ.pow_inj (Finset.mem_range.mp ha) (Finset.mem_range.mp hb) h

/-! ## Step 3 — AM–GM in the form the norm bound consumes -/

/-- **AM–GM, unweighted, over a `Finset`.**  `∏ b ≤ (Σ b / |s|)^{|s|}` for
nonnegative `b`.  Derived from mathlib's `rpow`-weighted form with the constant
weight `1/|s|`; the `rpow → pow` conversion is `Real.rpow_inv_natCast_pow`. -/
theorem prod_le_div_card_pow {ι : Type*} (s : Finset ι) (b : ι → ℝ)
    (hb : ∀ i ∈ s, 0 ≤ b i) (hs : s.Nonempty) :
    ∏ i ∈ s, b i ≤ ((∑ i ∈ s, b i) / s.card) ^ s.card := by
  classical
  have hN0 : s.card ≠ 0 := Finset.card_ne_zero.mpr hs
  have hNR : ((s.card : ℝ)) ≠ 0 := Nat.cast_ne_zero.mpr hN0
  have hw : ∑ _i ∈ s, ((s.card : ℝ))⁻¹ = 1 := by
    rw [Finset.sum_const, nsmul_eq_mul, mul_inv_cancel₀ hNR]
  have hgm := Real.geom_mean_le_arith_mean_weighted s (fun _ => ((s.card : ℝ))⁻¹) b
    (fun i _ => by positivity) hw hb
  have hL : (∏ i ∈ s, b i ^ (((s.card : ℝ))⁻¹)) ^ s.card = ∏ i ∈ s, b i := by
    rw [← Finset.prod_pow]
    exact Finset.prod_congr rfl fun i hi => Real.rpow_inv_natCast_pow (hb i hi) hN0
  have hR : ∑ i ∈ s, ((s.card : ℝ))⁻¹ * b i = (∑ i ∈ s, b i) / s.card := by
    rw [← Finset.mul_sum]; ring
  have hnn : (0 : ℝ) ≤ ∏ i ∈ s, b i ^ (((s.card : ℝ))⁻¹) :=
    Finset.prod_nonneg fun i hi => Real.rpow_nonneg (hb i hi) _
  calc ∏ i ∈ s, b i = (∏ i ∈ s, b i ^ (((s.card : ℝ))⁻¹)) ^ s.card := hL.symm
    _ ≤ ((∑ i ∈ s, b i) / s.card) ^ s.card := by
        refine pow_le_pow_left₀ hnn ?_ _
        rw [← hR]; exact hgm

end Archimedean

end Proxigap.Domain
