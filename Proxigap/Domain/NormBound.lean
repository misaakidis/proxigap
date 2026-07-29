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

## Analysis quarantine — the invariant, and the correction

An earlier version of this header claimed "nothing in `Domain/` imports `ℂ`
except this file".  **That was false when written**: `Crystal` builds
`complexSmooth : Smooth ℂ` for its char-`0` arguments, and `Moment`/`Weyl` state
the Plancherel and large-deviation material over `AddChar _ ℂ`.  The promise is
replaced by one that is true and mechanically checked by
`corpus/lint_analysis_quarantine.py`:

* the Domain modules mentioning `ℂ` at all are exactly the allowlist
  `{NormBound, Crystal, Moment, Weyl}` — a fifth is a lint failure until the
  allowlist is edited, so the quarantine is a decision rather than a drift;
* **this** module additionally satisfies the strong form the other three do not:
  every theorem on its `INTERFACE:` line has a `ℂ`-free *statement*.  Proofs may
  use `ℂ` freely; statements may not.  That is precisely what lets `PhasePlane`
  consume the archimedean bound while staying `ℕ`-only.

INTERFACE: natAbs_sepRes_expPoly_sq_le natAbs_rowNorm_sq_le_of_energy abs_rowNorm_lt_of_energy hsize_of_row_energies hsize_of_dyadic_row_energies dyadic_energy_audit_implies_orbit_rigid rowEnergy_one rowEnergy_coprime rowNorm_one dvd_add_pred_mul_iff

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
import Proxigap.Domain.Rigidity15
import Proxigap.Domain.Multiplicity15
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

/-! ## The row vocabulary — the row index made first-class

`Rigidity15`/`Multiplicity15` state every criterion with `hsize` universally
quantified over band rows, while the R15/R16 narrative — the `q/2` multiplicity,
the GM measurements, mode 12's tight wall — is about `N(x₁)` and only `N(x₁)`.
The `∀`-row quantifier was doing silent work: at a row `r = 2^k·u` the exponent
set collapses mod `n/2^k` and the archimedean estimate degrades by `k/2` bits
(`PhasePlane`'s BREAK 1b).  This section removes the silence by giving the row
its own vocabulary:

```text
   rowNorm n f r   = sepRes n (twistPoly f r)          = N(x_r)
   rowCoeff n r A B = the coefficient vector of x_r reduced mod X^n − 1
   rowEnergy n r A B = Σ_j (rowCoeff …)²               = THE quantity the bound eats
```

`natAbs_rowNorm_sq_le_of_energy` then makes *"the criterion fires at row `r`"* a
per-row typecheckable statement; `hsize_of_row_energies` exhibits the `∀`-row
quantifier as consuming a `∀`-row energy hypothesis; and after R36.5's dyadic
tightening `hsize_of_dyadic_row_energies` re-bases that onto `l ≤ ⌊log₂q⌋` so it
composes with `Rigidity15.orbit_rigid_of_mult_of_norm_lt'` into the single
statement `dyadic_energy_audit_implies_orbit_rigid` — **the 13-number audit** — so an instantiation cannot
silently assume at row `2^k` what is only true at row `1`.  `rowEnergy_one` is
the reason row 1 is special: there, and only there in general, the energy is
exactly `2t`. -/

section Rows

/-- `N(x_r)` — the separation resultant of the `r`-th row.  A name for the object
every R15-shaped criterion quantifies over. -/
noncomputable def rowNorm (n : ℕ) (f : Polynomial ℤ) (r : ℕ) : ℤ := sepRes n (twistPoly f r)

@[simp] theorem rowNorm_one (n : ℕ) (f : Polynomial ℤ) : rowNorm n f 1 = sepRes n f := by
  rw [rowNorm, twistPoly_one]

/-- The coefficient of `X^j` in the row-`r` difference **after reduction mod
`X^n − 1`** — the collision count `#{a ∈ A : r·a ≡ j} − #{b ∈ B : r·b ≡ j}`.  At
`r = 1` with `A, B ⊆ range n` it is the `±1` indicator difference; at `r = 2^k`
the map `a ↦ r·a mod n` is `2^k`-to-one and the entries grow. -/
def rowCoeff (n r : ℕ) (A B : Finset ℕ) (j : ℕ) : ℤ :=
  ((A.filter (fun a => r * a % n = j)).card : ℤ)
    - ((B.filter (fun b => r * b % n = j)).card : ℤ)

/-- **THE ROW ENERGY** `E(f, r) = Σ_j c_j²`.  This — not `2t` — is what the
Parseval/AM–GM estimate actually consumes. -/
def rowEnergy (n r : ℕ) (A B : Finset ℕ) : ℤ := ∑ j ∈ range n, (rowCoeff n r A B j) ^ 2

/-- Reduction of the exponent mod `n` is invisible to a root of unity. -/
theorem pow_eq_pow_mod {ζ : ℂ} {n : ℕ} (hζ : IsPrimitiveRoot ζ n) (m : ℕ) :
    ζ ^ m = ζ ^ (m % n) := by
  conv_lhs => rw [← Nat.div_add_mod m n]
  rw [pow_add, pow_mul, hζ.pow_eq_one, one_pow, one_mul]

/-- **THE ROW DFT IDENTITY.**  `rowCoeff` reproduces the row-`r` difference on the
whole DFT grid — for *every* `r`, with the collisions counted honestly.  This is
what makes `rowEnergy` the right object rather than `2t`. -/
theorem eval_pow_twistPoly_pteDiff {ζ : ℂ} {n : ℕ} (hn : 0 < n) (hζ : IsPrimitiveRoot ζ n)
    (A B : Finset ℕ) (r k : ℕ) :
    Polynomial.eval (ζ ^ k) ((twistPoly (pteDiff A B) r).map (Int.castRingHom ℂ))
      = ∑ j ∈ range n, (rowCoeff n r A B j : ℂ) * ζ ^ (j * k) := by
  classical
  have hgen : ∀ S : Finset ℕ, ∑ a ∈ S, (ζ ^ k) ^ (r * a)
      = ∑ j ∈ range n, ((S.filter (fun a => r * a % n = j)).card : ℂ) * ζ ^ (j * k) := by
    intro S
    have hmaps : ∀ a ∈ S, r * a % n ∈ range n :=
      fun a _ => Finset.mem_range.mpr (Nat.mod_lt _ hn)
    have hfib := Finset.sum_fiberwise_of_maps_to (t := range n) hmaps
      (fun a => (ζ ^ k) ^ (r * a))
    rw [← hfib]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hconst : ∀ a ∈ S.filter (fun a => r * a % n = j), (ζ ^ k) ^ (r * a) = ζ ^ (j * k) := by
      intro a ha
      have haj : r * a % n = j := (Finset.mem_filter.mp ha).2
      calc (ζ ^ k) ^ (r * a) = (ζ ^ (r * a)) ^ k := by
            rw [← pow_mul, ← pow_mul, Nat.mul_comm]
        _ = (ζ ^ (r * a % n)) ^ k := by rw [← pow_eq_pow_mod hζ]
        _ = ζ ^ (j * k) := by rw [haj, ← pow_mul]
    rw [Finset.sum_congr rfl hconst, Finset.sum_const, nsmul_eq_mul]
  rw [twistPoly_pteDiff, Polynomial.eval_map, Polynomial.eval₂_sub, eval_expPoly, eval_expPoly,
    hgen A, hgen B, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun j _ => by rw [← sub_mul]; congr 1; push_cast [rowCoeff]; ring

/-- **THE PER-ROW BOUND.**  `|N(x_r)|² ≤ K^{φ(n)}` whenever `K` bounds the row's
own mean energy `n·E(f,r)/φ(n)`.  Nothing here is special to `r = 1`, and nothing
here pretends `E(f,r) = 2t`. -/
theorem natAbs_rowNorm_sq_le_of_energy {n : ℕ} (hn : 0 < n) (A B : Finset ℕ) (r K : ℕ)
    (hK : (n : ℤ) * rowEnergy n r A B ≤ (Nat.totient n : ℤ) * (K : ℤ)) :
    (rowNorm n (pteDiff A B) r).natAbs ^ 2 ≤ K ^ Nat.totient n := by
  have hζ : IsPrimitiveRoot (Complex.exp (2 * Real.pi * Complex.I / n)) n :=
    Complex.isPrimitiveRoot_exp n hn.ne'
  exact natAbs_sepRes_sq_le_of_dft hn hζ _ (rowCoeff n r A B) K
    (fun k _ => eval_pow_twistPoly_pteDiff hn hζ A B r k) hK

/-- **THE PER-ROW FIRING CONDITION**, in the form `hsize` consumes: an energy
bound plus one comparison of integers. -/
theorem abs_rowNorm_lt_of_energy {n : ℕ} (hn : 0 < n) (A B : Finset ℕ) (r K : ℕ)
    {p : ℤ} {M : ℕ} (hp : 0 ≤ p)
    (hK : (n : ℤ) * rowEnergy n r A B ≤ (Nat.totient n : ℤ) * (K : ℤ))
    (hfire : (K : ℤ) ^ Nat.totient n < p ^ (2 * M)) :
    |rowNorm n (pteDiff A B) r| < p ^ M := by
  have hbound : ((rowNorm n (pteDiff A B) r).natAbs ^ 2 : ℤ) ≤ (K : ℤ) ^ Nat.totient n := by
    exact_mod_cast natAbs_rowNorm_sq_le_of_energy hn A B r K hK
  have hsq : |rowNorm n (pteDiff A B) r| ^ 2 < (p ^ M) ^ 2 := by
    have habs : |rowNorm n (pteDiff A B) r| = ((rowNorm n (pteDiff A B) r).natAbs : ℤ) :=
      Int.abs_eq_natAbs _
    rw [habs]
    calc (((rowNorm n (pteDiff A B) r).natAbs : ℤ)) ^ 2 ≤ (K : ℤ) ^ Nat.totient n := hbound
      _ < p ^ (2 * M) := hfire
      _ = (p ^ M) ^ 2 := by rw [mul_comm 2 M, pow_mul]
  exact lt_of_pow_lt_pow_left₀ 2 (pow_nonneg hp M) hsq

/-- **THE `∀`-ROW QUANTIFIER, EXHIBITED.**  `Rigidity15.orbit_rigid_of_mult_of_norm_lt`
wants `hsize` at every band row; this says exactly what that costs — a `∀`-row
*energy* hypothesis.  An instantiation that only knows `E(f,1) = 2t` cannot
discharge it, which is BREAK 1b made structural. -/
theorem hsize_of_row_energies {v q K : ℕ} {A B : Finset ℕ} {p : ℤ} (hp : 0 ≤ p)
    (henergy : ∀ r, 1 ≤ r → r ≤ q →
      ((2 ^ (v + 1) : ℕ) : ℤ) * rowEnergy (2 ^ (v + 1)) r A B
        ≤ (Nat.totient (2 ^ (v + 1)) : ℤ) * (K : ℤ))
    (hfire : (K : ℤ) ^ Nat.totient (2 ^ (v + 1)) < p ^ (2 * (q / 2))) :
    ∀ r, 1 ≤ r → r ≤ q →
      |sepRes (2 ^ (v + 1)) (twistPoly (pteDiff A B) r)| < p ^ (q / 2) := by
  intro r hr1 hrq
  exact abs_rowNorm_lt_of_energy (pow_pos (by norm_num) _) A B r K hp (henergy r hr1 hrq) hfire

/-- **THE SAME, RE-BASED ONTO THE DYADIC INDEX.**  `Rigidity15`'s R36.5 tightening
(`orbit_rigid_of_mult_of_norm_lt'`) quantifies over `l ≤ ⌊log₂q⌋` at the row
`2^l`; this states the energy criterion in *those* coordinates, so the two
compose without hand-matching.  Same proof, different bookkeeping. -/
theorem hsize_of_dyadic_row_energies {v q K : ℕ} {A B : Finset ℕ} {p : ℤ} (hp : 0 ≤ p)
    (henergy : ∀ l ≤ Nat.log 2 q,
      ((2 ^ (v + 1) : ℕ) : ℤ) * rowEnergy (2 ^ (v + 1)) (2 ^ l) A B
        ≤ (Nat.totient (2 ^ (v + 1)) : ℤ) * (K : ℤ))
    (hfire : (K : ℤ) ^ Nat.totient (2 ^ (v + 1)) < p ^ (2 * (q / 2))) :
    ∀ l ≤ Nat.log 2 q,
      |sepRes (2 ^ (v + 1)) (twistPoly (pteDiff A B) (2 ^ l))| < p ^ (q / 2) := by
  intro l hl
  exact abs_rowNorm_lt_of_energy (pow_pos (by norm_num) _) A B (2 ^ l) K hp
    (henergy l hl) hfire

/-- **THE WHOLE CHAIN, AS ONE STATEMENT: the 13-number audit.**

Hypotheses are exactly *the `⌊log₂q⌋ + 1` row-energy bounds at the dyadic rows*
plus the multiplicity; conclusion is char-`0` rigidity on the entire complement
of the block support.  At the prize `q = 4096` the energy hypothesis is **13
numbers**.  This is the single Lean statement that BREAK 1b's finite audit would
discharge.

**It is bookkeeping, not a bound, and the ledger says so.**  Rows `l ≥ 1` carry
collision degeneracy `2^l` — the exponent map `a ↦ 2^l·a mod n` is `2^l`-to-one —
so the only energy bound available there is `gcd · 2t = 2^l · 2t`, and `hfire`
then fails by the margins `PhasePlane.archBound_row_two_fails_BJ` makes explicit.
The audit is **finite but not currently dischargeable**: this is the honest
restatement of `hsize`, not a route around it.  `rowEnergy_coprime` covers
`l = 0` and nothing else, by construction.

**R37 amendment (not a retraction).**  An earlier version of this note quoted the
wall as *"9.4943 bits at orbit 0 and 15.4943 at orbit 12"*.  That was correct
**for the uniform-exponent hypothesis as stated here** — `p^{q/2}` at every row —
and R36's accounting under that hypothesis stands.  R37 then found the
per-row multiplicity refinement is real: `Multiplicity15`'s honest count is
`M(l) = 2^l·⌈q/2^{l+1}⌉` (`dyadicMult`), and at `q = 4096`, `l = 12` the ceiling
gives `⌈½⌉ = 1`, so `M(12) = 4096 = q`, **twice** the uniform `q/2`.  The binding
row therefore moves from `l = 12` to `l = 11` and the wall becomes **14.9943 bits
at orbit 11**.  The refinement is capped at **1 bit for every `q`**, attained iff
`q` is a power of two (`Multiplicity15.dyadicMult_le_two_mul_half`), so it is a
real half-bit off the wall and not a route either.

**R37's reality check, and it is the sharper statement.**  At the prize the
audit's single-`K` form is not merely undischarged, it is **false**: every row
has `rowEnergy ≥ 2t ≥ 2(q+1)`, which overshoots the admissible `K` by
**12.0004 bits in `K`-units**.  So `dyadic_energy_audit_implies_orbit_rigid`
below is the honest restatement of `hsize` and nothing more — now with the
corrected numbers attached. -/
theorem dyadic_energy_audit_implies_orbit_rigid {p v q K : ℕ} {A B : Finset ℕ}
    (hq : 0 < q)
    (henergy : ∀ l ≤ Nat.log 2 q,
      ((2 ^ (v + 1) : ℕ) : ℤ) * rowEnergy (2 ^ (v + 1)) (2 ^ l) A B
        ≤ (Nat.totient (2 ^ (v + 1)) : ℤ) * (K : ℤ))
    (hfire : (K : ℤ) ^ Nat.totient (2 ^ (v + 1)) < (p : ℤ) ^ (2 * (q / 2)))
    (hmult : ∀ l ≤ Nat.log 2 q,
      (p : ℤ) ^ (q / 2) ∣ sepRes (2 ^ (v + 1)) (twistPoly (pteDiff A B) (2 ^ l)))
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff A B) m :=
  orbit_rigid_of_mult_of_norm_lt' hq hmult
    (hsize_of_dyadic_row_energies (Int.natCast_nonneg p) henergy hfire) hm hnd

/-- **THE AUDIT WITH THE CORRECTED WALL IN ITS ARITHMETIC.**

`dyadic_energy_audit_implies_orbit_rigid` states `hfire` against the *uniform*
exponent `2·(q/2)`.  R37's per-row multiplicity `Multiplicity15.dyadicMult` is
strictly larger at a `2`-power band's top row (`dyadicMult q ⌊log₂q⌋ = q`, twice
`q/2`), so the honest firing condition is per-row — and this is the version that
carries the corrected wall (**14.9943 bits at orbit 11**, not 15.4943 at orbit
12) in its hypotheses rather than only in prose.

The multiplicity is **discharged**, not assumed: `hband` (the char-`p` band
collision) replaces the old `hmult`, via
`Multiplicity15.pow_dvd_sepRes_twistPoly_dyadic`, whose count rests on
`card_band_dyadic_values` and `card_mod_fibre` rather than on a hand argument.

Still not dischargeable, and for the same reason as before: at the prize every
row has `rowEnergy ≥ 2t ≥ 2(q+1)`, overshooting the admissible `K` by 12.0004
bits in `K`-units, against a refinement worth at most one. -/
theorem dyadic_energy_audit_implies_orbit_rigid_perRow {p v q K : ℕ} {A B : Finset ℕ}
    (hp : p.Prime) {g : ℕ}
    (hg : IsPrimitiveRoot ((g : ℕ) : ZMod p) (2 ^ (v + 1)))
    (hq : 0 < q) (hqlt : q < 2 ^ (v + 1))
    (hdom : ∀ k, 2 ^ k ≤ q → k ≤ v ∧ dyadicMult q k ≤ 2 ^ v)
    (henergy : ∀ k, 2 ^ k ≤ q →
      ((2 ^ (v + 1) : ℕ) : ℤ) * rowEnergy (2 ^ (v + 1)) (2 ^ k) A B
        ≤ (Nat.totient (2 ^ (v + 1)) : ℤ) * (K : ℤ))
    (hfire : ∀ k, 2 ^ k ≤ q →
      (K : ℤ) ^ Nat.totient (2 ^ (v + 1)) < (p : ℤ) ^ (2 * dyadicMult q k))
    (hband : ∀ r, 1 ≤ r → r ≤ q →
      Polynomial.eval (((g : ℕ) : ZMod p) ^ r)
        ((pteDiff A B).map (Int.castRingHom (ZMod p))) = 0)
    {m : ℕ} (hm : m ≠ 0) (hnd : ¬ d0 q ∣ m) :
    cyclotomic (2 ^ (v + 1)) ℤ ∣ twistPoly (pteDiff A B) m := by
  refine orbit_rigid_of_norm_lt_dyadic hp hg hq hqlt hdom hband (fun k hk => ?_) hm hnd
  exact abs_rowNorm_lt_of_energy (pow_pos (by norm_num) _) A B (2 ^ k) K
    (Int.natCast_nonneg p) (henergy k hk) (hfire k hk)

/-- **WHY ROW 1 IS SPECIAL.**  For a disjoint pair of `t`-sets inside `range n`
the row-1 energy is *exactly* `2t` — the identity that the `(2√t)^{φ(n)}`
estimate rests on, and that no other row inherits. -/
theorem rowEnergy_one {n t : ℕ} {A B : Finset ℕ} (hA : A ⊆ range n) (hB : B ⊆ range n)
    (hdisj : Disjoint A B) (hcA : A.card = t) (hcB : B.card = t) :
    rowEnergy n 1 A B = 2 * (t : ℤ) := by
  classical
  have hfil : ∀ S : Finset ℕ, S ⊆ range n → ∀ j : ℕ,
      (S.filter (fun a => 1 * a % n = j)).card = if j ∈ S then 1 else 0 := by
    intro S hS j
    have hrw : S.filter (fun a => 1 * a % n = j) = S.filter (fun a => a = j) := by
      refine Finset.filter_congr fun a ha => ?_
      rw [one_mul, Nat.mod_eq_of_lt (Finset.mem_range.mp (hS ha))]
    rw [hrw, Finset.filter_eq' S j]
    split_ifs <;> simp
  have hpt : ∀ j ∈ range n,
      (rowCoeff n 1 A B j) ^ 2 = (if j ∈ A then (1 : ℤ) else 0) + (if j ∈ B then 1 else 0) := by
    intro j _
    rw [rowCoeff, hfil A hA j, hfil B hB j]
    by_cases hjA : j ∈ A
    · have hjB : j ∉ B := Finset.disjoint_left.mp hdisj hjA
      simp [hjA, hjB]
    · by_cases hjB : j ∈ B <;> simp [hjA, hjB]
  have hind : ∀ S : Finset ℕ, S ⊆ range n →
      ∑ j ∈ range n, (if j ∈ S then (1 : ℤ) else 0) = (S.card : ℤ) := by
    intro S hS
    rw [Finset.sum_ite_mem, Finset.inter_eq_right.mpr hS, Finset.sum_const, nsmul_eq_mul, mul_one]
  rw [rowEnergy, Finset.sum_congr rfl hpt, Finset.sum_add_distrib, hind A hA, hind B hB, hcA, hcB]
  ring

/-! ### The coprime rows — expository, not quantitative

Every row `r` with `gcd(r,n) = 1` has *exactly* row 1's energy, because
`i ↦ r·i mod n` is then a bijection of `range n` and the coefficient multiset is
merely permuted: the `2^k`-to-one collision degeneracy that breaks the twisted
rows (`PhasePlane`'s BREAK 1b) is **arithmetically impossible** at `gcd = 1`.

**This buys zero bits.**  Row 1 is itself a coprime row, so `rowEnergy_coprime`
adds no information the row-1 estimate did not already have; it says the coprime
rows are *all* as good as row 1, not that any of them is better.  The wall is at
the rows with `gcd(r,n) > 1` — for `n` a `2`-power, the even ones — and this
section is silent about those by construction.  It is recorded so that the
`∀`-row hypothesis of `hsize_of_row_energies` can be discharged on the coprime
part of the band without pretending the band is covered. -/

/-- Multiplication by a unit is injective on residues below the modulus. -/
theorem mul_mod_inj_of_coprime {n r : ℕ} (hcop : Nat.Coprime r n) {a i : ℕ}
    (ha : a < n) (hi : i < n) (h : r * a % n = r * i % n) : a = i := by
  have hmod : a ≡ i [MOD n] := Nat.ModEq.cancel_left_of_coprime hcop.symm h
  have hmm : a % n = i % n := hmod
  rwa [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hi] at hmm

/-- **NO COLLISIONS AT `gcd = 1`.**  The row-`r` coefficient at `r·i mod n` is the
row-1 coefficient at `i`: the exponent map merely permutes the coefficient
vector. -/
theorem rowCoeff_coprime {n r : ℕ} (hcop : Nat.Coprime r n) {A B : Finset ℕ}
    (hA : A ⊆ range n) (hB : B ⊆ range n) {i : ℕ} (hi : i < n) :
    rowCoeff n r A B (r * i % n) = rowCoeff n 1 A B i := by
  classical
  have hfil : ∀ S : Finset ℕ, S ⊆ range n →
      S.filter (fun a => r * a % n = r * i % n) = S.filter (fun a => 1 * a % n = i) := by
    intro S hS
    refine Finset.filter_congr fun a ha => ?_
    have han : a < n := Finset.mem_range.mp (hS ha)
    constructor
    · intro h
      rw [one_mul, Nat.mod_eq_of_lt han]
      exact mul_mod_inj_of_coprime hcop han hi h
    · intro h
      rw [one_mul, Nat.mod_eq_of_lt han] at h
      rw [h]
  rw [rowCoeff, rowCoeff, hfil A hA, hfil B hB]

/-- **THE COPRIME ROWS ALL CARRY ROW 1'S ENERGY.**  Reindexing the energy sum
along the bijection `i ↦ r·i mod n`.  No cardinality or disjointness hypothesis
is needed — this is a statement about the coefficient vector alone. -/
theorem rowEnergy_eq_one_of_coprime {n r : ℕ} (hn : 0 < n) (hcop : Nat.Coprime r n)
    {A B : Finset ℕ} (hA : A ⊆ range n) (hB : B ⊆ range n) :
    rowEnergy n r A B = rowEnergy n 1 A B := by
  classical
  have hinjF : ∀ x ∈ range n, ∀ y ∈ range n, r * x % n = r * y % n → x = y :=
    fun x hx y hy h =>
      mul_mod_inj_of_coprime hcop (Finset.mem_range.mp hx) (Finset.mem_range.mp hy) h
  have hinjOn : Set.InjOn (fun i => r * i % n) (range n) := by
    intro x hx y hy h
    exact hinjF x (by simpa using hx) y (by simpa using hy) h
  have himg : (range n).image (fun i => r * i % n) = range n := by
    refine Finset.eq_of_subset_of_card_le (fun x hx => ?_) ?_
    · obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
      exact Finset.mem_range.mpr (Nat.mod_lt _ hn)
    · rw [Finset.card_image_of_injOn hinjOn]
  calc rowEnergy n r A B = ∑ j ∈ range n, (rowCoeff n r A B j) ^ 2 := rfl
    _ = ∑ j ∈ (range n).image (fun i => r * i % n), (rowCoeff n r A B j) ^ 2 := by rw [himg]
    _ = ∑ i ∈ range n, (rowCoeff n r A B (r * i % n)) ^ 2 := Finset.sum_image hinjF
    _ = ∑ i ∈ range n, (rowCoeff n 1 A B i) ^ 2 :=
        Finset.sum_congr rfl fun i hi => by
          rw [rowCoeff_coprime hcop hA hB (Finset.mem_range.mp hi)]
    _ = rowEnergy n 1 A B := rfl

/-- **THE `2t` VALUE AT EVERY COPRIME ROW.**  `rowEnergy_one` generalized off the
diagonal — and no further, which is the point. -/
theorem rowEnergy_coprime {n r t : ℕ} (hn : 0 < n) (hcop : Nat.Coprime r n)
    {A B : Finset ℕ} (hA : A ⊆ range n) (hB : B ⊆ range n) (hdisj : Disjoint A B)
    (hcA : A.card = t) (hcB : B.card = t) :
    rowEnergy n r A B = 2 * (t : ℤ) := by
  rw [rowEnergy_eq_one_of_coprime hn hcop hA hB]
  exact rowEnergy_one hA hB hdisj hcA hcB

/-- On a `2`-power domain the coprime rows are exactly the **odd** ones — R15's
`q/2` odd band rows.  Their energy is `2t`; the even rows are BREAK 1b and are
not covered. -/
theorem rowEnergy_odd_two_pow {v r t : ℕ} (hodd : Odd r) {A B : Finset ℕ}
    (hA : A ⊆ range (2 ^ v)) (hB : B ⊆ range (2 ^ v)) (hdisj : Disjoint A B)
    (hcA : A.card = t) (hcB : B.card = t) :
    rowEnergy (2 ^ v) r A B = 2 * (t : ℤ) :=
  rowEnergy_coprime (pow_pos (by norm_num) v)
    (Nat.Coprime.pow_right v (by simpa using hodd)) hA hB hdisj hcA hcB

end Rows

end Archimedean

end Proxigap.Domain
