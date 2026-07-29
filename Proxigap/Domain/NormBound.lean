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
discharged.  The analytic half — finite Parseval and AM–GM — is now here too, so
the estimate itself is a theorem: `natAbs_sepRes_expPoly_sq_le` proves
`|sepRes n (Σ_A X^a − Σ_B X^b)|² ≤ (4t)^{φ(n)}` unconditionally for a disjoint
pair of `t`-sets.  What it does **not** prove — and what the scope section below
pins down — is the same estimate for the *twisted* rows.

## Analysis quarantine

This is the first `Analysis`/`ℂ` import under `Domain/`, and it is deliberately
confined here: the module's *outputs* (`natAbs_sepRes_le_of_prod_le`,
`natAbs_sepRes_sq_le_of_dft`, `natAbs_sepRes_expPoly_sq_le`) are statements about
`ℕ`/`ℤ`/`ℝ` bounds on `sepRes`, with no `ℂ` in any of them.  `PhasePlane` now
imports this module and its statements stay `ℕ`-only; no other file under
`Domain/` mentions `ℂ` at all, and none needs to.

## The chain, complete for the first row

```text
   PRODUCT    |sepRes n f|  =  ∏_{u primitive} ‖f(u)‖                 (exact)
   PARSEVAL   Σ_{k<n} ‖f(ζ^k)‖² = n · Σ_{j<n} c_j²                    (sum_normSq_dft)
   RESTRICT   Σ_{u primitive} ‖f(u)‖² ≤ Σ_{k<n} ‖f(ζ^k)‖²             (sum_primitiveRoots_le)
   AM–GM      ∏_u b_u ≤ (Σ_u b_u / φ(n))^{φ(n)}                       (prod_le_div_card_pow)
   ────────────────────────────────────────────────────────────────────────────
   |sepRes n f|²  ≤  K^{φ(n)}     whenever   n · Σ_j c_j² ≤ φ(n) · K
```

`natAbs_sepRes_sq_le_of_dft` is the general form; `natAbs_sepRes_sq_le_four_mul`
is the `±1`-coefficient specialization `|sepRes|² ≤ (4t)^{φ(n)}` (i.e.
`|sepRes| ≤ (2√t)^{φ(n)}`) under `n ≤ 2φ(n)`, an equality for every `2`-power;
and `natAbs_sepRes_expPoly_sq_le` is the instance for a **disjoint** pair of
`t`-sets in `range n`, unconditional.  Everything is stated squared, so no `√`
and no `Real.sqrt` ever appears.

## The scope limit, stated exactly (it is not a technicality)

The `(4t)` energy is the hypothesis `Σ_{j<n} c_j² ≤ 2t`, and `c` is the
coefficient vector **reduced mod `X^n − 1`**.  For the first row `x₁ = pteDiff A B`
that vector is the `±1` indicator difference and the hypothesis is an equality.
For a *twisted* row `x_{2^k} = twistPoly f (2^k)` it is **false in general**: the
exponent map `a ↦ 2^k·a mod n` is `2^k`-to-one, so

```text
        Σ_i c_i²  ≤  2^k · 2t          and the bound is worst-case tight
```

(concentrate `A` on `t/2^k` full fibres).  Equivalently, `N(x_{2^k})` is a
*relative* norm, `|sepRes n (twistPoly f 2^k)| = |sepRes (n/2^k) f|^{2^k}`, and
reduction to the subfield collides exponents.  The archimedean constant at row
`2^k` is therefore `1 + ½log₂t + k/2`, not `1 + ½log₂t` — this is R16.2's
"relative norms strictly lose", located precisely.  See `PhasePlane`'s BREAK 1b
for what that costs at the beyond-Johnson point.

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

/-! ## The assembly — `|sepRes|² ≤ (mean energy)^{φ(n)}` -/

/-- **THE ARCHIMEDEAN NORM BOUND.**  Parseval (`sum_normSq_dft`) restricted to the
primitive roots (`sum_primitiveRoots_le`) and fed to AM–GM (`prod_le_div_card_pow`)
through the exact product identity (`natAbs_sepRes_eq_prod_norm`):

```text
      |sepRes n f|²  ≤  K^{φ(n)}        whenever   n · Σ_{j<n} c_j²  ≤  φ(n) · K
```

where `c` is *any* coefficient vector reproducing `f` on the DFT grid.  `K` is the
mean energy `n·Σc²/φ(n)`, rounded up to a natural number — everything a caller
sees is `ℕ`/`ℤ`, with the analysis discharged. -/
theorem natAbs_sepRes_sq_le_of_dft {ζ : ℂ} {n : ℕ} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (f : Polynomial ℤ) (c : ℕ → ℤ) (K : ℕ)
    (hval : ∀ k < n, Polynomial.eval (ζ ^ k) (f.map (Int.castRingHom ℂ))
        = ∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k))
    (hK : (n : ℤ) * (∑ j ∈ range n, (c j) ^ 2) ≤ (Nat.totient n : ℤ) * (K : ℤ)) :
    (sepRes n f).natAbs ^ 2 ≤ K ^ Nat.totient n := by
  classical
  set N := Nat.totient n with hNdef
  set F := f.map (Int.castRingHom ℂ) with hFdef
  have hcard : (primitiveRoots n ℂ).card = N := hζ.card_primitiveRoots
  have hNpos : 0 < N := Nat.totient_pos.mpr hn
  have hne : (primitiveRoots n ℂ).Nonempty := by
    rw [← Finset.card_pos, hcard]; exact hNpos
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hNpos
  -- the squared product identity
  have hprod : ((sepRes n f).natAbs : ℝ) ^ 2
      = ∏ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u F‖ ^ 2 := by
    rw [natAbs_sepRes_eq_prod_norm hn f, ← Finset.prod_pow]
  -- the energy bound: primitive roots ⊆ DFT grid, then Parseval
  have hsum : ∑ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u F‖ ^ 2
      ≤ (n : ℝ) * ∑ j ∈ range n, ((c j : ℝ)) ^ 2 := by
    refine le_trans (sum_primitiveRoots_le hn hζ (fun u => ‖Polynomial.eval u F‖ ^ 2)
      (fun u => by positivity)) ?_
    rw [Finset.sum_congr rfl (fun k hk => by
      rw [hval k (Finset.mem_range.mp hk)] :
      ∀ k ∈ range n, ‖Polynomial.eval (ζ ^ k) F‖ ^ 2
        = ‖∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k)‖ ^ 2)]
    exact le_of_eq (sum_normSq_dft hn hζ c)
  have hKR : (n : ℝ) * ∑ j ∈ range n, ((c j : ℝ)) ^ 2 ≤ (N : ℝ) * (K : ℝ) := by
    have h := (Int.cast_le (R := ℝ)).mpr hK
    push_cast at h
    exact h
  have havg : (∑ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u F‖ ^ 2) / (N : ℝ) ≤ (K : ℝ) := by
    rw [div_le_iff₀ hNR, mul_comm]
    exact hsum.trans hKR
  have hnn : (0 : ℝ) ≤ (∑ u ∈ primitiveRoots n ℂ, ‖Polynomial.eval u F‖ ^ 2) / (N : ℝ) :=
    div_nonneg (Finset.sum_nonneg fun u _ => by positivity) hNR.le
  have hfinal : ((sepRes n f).natAbs : ℝ) ^ 2 ≤ (K : ℝ) ^ N := by
    rw [hprod]
    refine (prod_le_div_card_pow (primitiveRoots n ℂ)
      (fun u => ‖Polynomial.eval u F‖ ^ 2) (fun u _ => by positivity) hne).trans ?_
    rw [hcard]
    exact pow_le_pow_left₀ hnn havg N
  have hcast : (((sepRes n f).natAbs ^ 2 : ℕ) : ℝ) ≤ ((K ^ N : ℕ) : ℝ) := by
    push_cast
    exact hfinal
  exact_mod_cast hcast

/-- **THE `(2√t)^{φ(n)}` BOUND, squared.**  With a `±1` coefficient vector on a
support of size `2t` — energy `Σ c² ≤ 2t` — and `n ≤ 2·φ(n)` (an equality for
every `2`-power, which is the only `n` the program uses), the mean energy is at
most `4t`:

```text
      |sepRes n f|²  ≤  (4t)^{φ(n)}          i.e.   |sepRes n f| ≤ (2√t)^{φ(n)}
```

This is exactly the estimate `PhasePlane`'s BREAK 1 names, in the squared form
that avoids `√` entirely. -/
theorem natAbs_sepRes_sq_le_four_mul {ζ : ℂ} {n t : ℕ} (hn : 0 < n)
    (hζ : IsPrimitiveRoot ζ n) (f : Polynomial ℤ) (c : ℕ → ℤ)
    (hval : ∀ k < n, Polynomial.eval (ζ ^ k) (f.map (Int.castRingHom ℂ))
        = ∑ j ∈ range n, (c j : ℂ) * ζ ^ (j * k))
    (henergy : (∑ j ∈ range n, (c j) ^ 2) ≤ 2 * (t : ℤ))
    (htot : n ≤ 2 * Nat.totient n) :
    (sepRes n f).natAbs ^ 2 ≤ (4 * t) ^ Nat.totient n := by
  refine natAbs_sepRes_sq_le_of_dft hn hζ f c (4 * t) hval ?_
  have hnn : (0 : ℤ) ≤ (n : ℤ) := Int.natCast_nonneg n
  have h1 : (n : ℤ) * (∑ j ∈ range n, (c j) ^ 2) ≤ (n : ℤ) * (2 * (t : ℤ)) :=
    mul_le_mul_of_nonneg_left henergy hnn
  have h2 : (n : ℤ) * (2 * (t : ℤ)) ≤ (Nat.totient n : ℤ) * ((4 * t : ℕ) : ℤ) := by
    have ht : (0 : ℤ) ≤ (t : ℤ) := Int.natCast_nonneg t
    have hn2 : (n : ℤ) ≤ 2 * (Nat.totient n : ℤ) := by exact_mod_cast htot
    push_cast
    nlinarith [ht, hn2]
  exact h1.trans h2

/-- **THE PAIR INSTANCE.**  A *disjoint* pair `(A,B)` of `t`-subsets of `range n`
supplies the `±1` coefficient vector outright, so the estimate lands on the object
`Rigidity15`/`Multiplicity15` actually carry — the first row `x₁ = pteDiff A B` of
the PTE difference:

```text
      |sepRes n (Σ_{a∈A} X^a − Σ_{b∈B} X^b)|²  ≤  (4t)^{φ(n)}
```

**Unconditional**: no rigidity, no primality, no `native_decide`. -/
theorem natAbs_sepRes_expPoly_sq_le {n t : ℕ} (hn : 0 < n) {A B : Finset ℕ}
    (hA : A ⊆ range n) (hB : B ⊆ range n) (hdisj : Disjoint A B)
    (hcA : A.card = t) (hcB : B.card = t) (htot : n ≤ 2 * Nat.totient n) :
    (sepRes n (expPoly 1 A - expPoly 1 B)).natAbs ^ 2 ≤ (4 * t) ^ Nat.totient n := by
  classical
  set ζ : ℂ := Complex.exp (2 * Real.pi * Complex.I / n) with hζdef
  have hζ : IsPrimitiveRoot ζ n := Complex.isPrimitiveRoot_exp n hn.ne'
  set c : ℕ → ℤ := fun j => (if j ∈ A then 1 else 0) - (if j ∈ B then 1 else 0) with hc
  refine natAbs_sepRes_sq_le_four_mul hn hζ _ c ?_ ?_ htot
  · -- the DFT identity: the indicator vector reproduces the polynomial on the grid
    intro k _
    have hgen : ∀ S : Finset ℕ, S ⊆ range n →
        ∑ a ∈ S, (ζ ^ k) ^ (1 * a)
          = ∑ j ∈ range n, (if j ∈ S then (1 : ℂ) else 0) * ζ ^ (j * k) := by
      intro S hS
      rw [Finset.sum_congr rfl (fun j _ => by rw [ite_mul, one_mul, zero_mul] :
          ∀ j ∈ range n, (if j ∈ S then (1 : ℂ) else 0) * ζ ^ (j * k)
            = if j ∈ S then ζ ^ (j * k) else 0),
        Finset.sum_ite_mem, Finset.inter_eq_right.mpr hS]
      exact Finset.sum_congr rfl fun a _ => by rw [one_mul, ← pow_mul, mul_comm]
    rw [Polynomial.eval_map, Polynomial.eval₂_sub, eval_expPoly, eval_expPoly,
      hgen A hA, hgen B hB, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← sub_mul]
    congr 1
    simp only [hc]
    split_ifs <;> push_cast <;> ring
  · -- the energy: disjointness makes `c² ` the sum of the two indicators
    have hpt : ∀ j ∈ range n,
        (c j) ^ 2 = (if j ∈ A then (1 : ℤ) else 0) + (if j ∈ B then 1 else 0) := by
      intro j _
      simp only [hc]
      by_cases hjA : j ∈ A
      · have hjB : j ∉ B := Finset.disjoint_left.mp hdisj hjA
        simp [hjA, hjB]
      · by_cases hjB : j ∈ B <;> simp [hjA, hjB]
    have hind : ∀ S : Finset ℕ, S ⊆ range n →
        ∑ j ∈ range n, (if j ∈ S then (1 : ℤ) else 0) = (S.card : ℤ) := by
      intro S hS
      rw [Finset.sum_ite_mem, Finset.inter_eq_right.mpr hS, Finset.sum_const, nsmul_eq_mul,
        mul_one]
    rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, hind A hA, hind B hB, hcA, hcB]
    ring_nf
    exact le_refl _

end Archimedean

end Proxigap.Domain
