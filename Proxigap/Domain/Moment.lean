/-
# Proxigap.Domain.Moment — the second moment of the syndrome transform

Gap `G-BOUNDS` of `Proxigap/Domain/GAPS.md`.

`Proxigap.Domain.Weyl` built the socket: `E_a(χ)` is the Fourier transform of
the fibre census, it is a polynomial in the Weyl sums (`newton_Ea`), and
Plancherel converts its `ℓ²` mass into the `ℓ²` mass of the census
(`census_plancherel`).  It supplied **no bound**.  This module supplies the one
analytic input the corpus actually has that is not Weil or Deligne: the
**exact second moment**.

## What is here

```text
    Σ_χ ‖E_a(χ)‖²  =  |F|^w · Σ_z h_z²                    census_norm_sq
    Λ_max(a,w)² · |F|^w  ≤  Σ_χ ‖E_a(χ)‖²                 lambdaMax_sq_mul_le
    N(λ) · λ²  ≤  |F|^w · Σ_z h_z²                        card_large_values_mul_sq_le
    ‖E_a(χ)‖  ≤  C(n,a)                                   norm_Ea_le
```

and, in the **diagonal range** `a ≤ w` where `E_w` is injective
(`Elimination.Ew_inj_of_card_le`, so every fibre has at most one member),

```text
    Σ_z h_z²  =  C(n,a)                                   sum_fibreCard_sq_of_le
    Σ_χ ‖E_a(χ)‖²  =  |F|^w · C(n,a)                      Ea_second_moment_of_le
    N(λ) · λ²  ≤  |F|^w · C(n,a)                          card_large_values_of_le
```

That last line is the corpus's large-values ladder input at `k = 2`
(`CZ.LADDER.UNIFIED`'s `N(λ) ≤ p²(n/λ²)^k`), now a theorem.

## Why the diagonal identity is the interesting one

`census_norm_sq` alone is an identity between two unknowns; it transfers a
bound but does not produce one.  In the range `a ≤ w` both sides become
*computable*, and what they compute is a calibration:

```text
    mean_χ ‖E_a(χ)‖²  =  C(n,a) ,        max_χ ‖E_a(χ)‖²  ≤  C(n,a)² ,
```

the second by `norm_Ea_le` and attained at the trivial character.  So `E_a` has
**exactly square-root cancellation on average** — `‖E_a‖ ≈ √C(n,a)` typically
against `C(n,a)` trivially — with no arithmetic input at all.  This is the
baseline any Weyl-sum bound must beat, and it is the reason a *second* moment
can never settle the challenge: feeding the exact value into
`lambdaMax_sq_mul_le` gives `Λ_max(a,w)² ≤ C(n,a)`, i.e. `Λ_max ≤ √C(n,a)`,
which is exponential — the `√` of `T3.MOMENT.BAR`, now with an explicit
constant.

## Honest accounting

This is **not** Weil.  `|T_j(ξ)| ≤ 2√p` (`SA.WEIL.LEMMAS`) and Deligne's
generic saving behind `V.FIXED.D` need algebraic geometry mathlib does not
have, and remain absent.  What is closed is the corpus's *other* analytic
input: the exact moment, which the corpus itself identifies as "the twist-level
`R_2 = 2n² − n`" — pure Newton rigidity, not character-sum estimation.  The
socket in `Weyl.newton_Ea` is where a genuine Weyl bound would still enter.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Weyl
import Proxigap.Domain.Elimination

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F) [Fintype F]

/-! ## 1. The reflected transform is the conjugate -/

/-- The reflected transform `E_a⁻(χ) = Σ_z h_z χ(−z)` appearing in
`census_plancherel` is the complex conjugate of `E_a(χ)`.  Characters of a
finite group are unitary, and the census is real. -/
theorem sum_fibreCard_mul_char_neg (a w : ℕ) (χ : AddChar (Fin w → F) ℂ) :
    (∑ z : Fin w → F, (D.fibreCard a w z : ℂ) * χ (-z))
      = (starRingEnd ℂ) (D.Ea a w χ) := by
  classical
  have hterm : ∀ z : Fin w → F, (D.fibreCard a w z : ℂ) * χ (-z)
      = (starRingEnd ℂ) ((D.fibreCard a w z : ℂ) * χ z) := by
    intro z
    rw [AddChar.map_neg_eq_conj, map_mul, Complex.conj_natCast]
  rw [Finset.sum_congr rfl fun z _ => hterm z, ← map_sum,
    D.sum_fibreCard_mul_char a w χ]

/-! ## 2. Plancherel in norm form -/

/-- **The census identity, in norms.**

```text
        Σ_χ ‖E_a(χ)‖²  =  |F|^w · Σ_z h_z² .
```

`Weyl.census_plancherel` stated conjugation-free; this is the form a bound is
actually fed into.  The right-hand side is the corpus's `R_a`, the `ℓ²`
functional of the fibre census that `Energy.lean` relates to `Λ_max`. -/
theorem census_norm_sq (a w : ℕ) :
    (∑ χ : AddChar (Fin w → F) ℂ, ‖D.Ea a w χ‖ ^ 2)
      = ((Fintype.card F : ℝ) ^ w) * ∑ z : Fin w → F, (D.fibreCard a w z : ℝ) ^ 2 := by
  classical
  have h := D.census_plancherel a w
  rw [Finset.sum_congr rfl fun χ (_ : χ ∈ (univ : Finset (AddChar (Fin w → F) ℂ))) => by
    rw [D.sum_fibreCard_mul_char_neg a w χ, Complex.mul_conj']] at h
  exact_mod_cast h

/-! ## 3. What a bound on the transform buys -/

/-- **The transfer, end to end.**

```text
        Λ_max(a, w)² · |F|^w   ≤   Σ_χ ‖E_a(χ)‖² .
```

Chain `Energy.lambdaMax_pow_le_moment` (`Λ_max^r ≤ Σ_z h_z^r`) at `r = 2` into
`census_norm_sq`.  This is the statement the whole `Weyl.lean` socket exists to
reach: *any* upper bound on the `ℓ²` mass of the character sums `E_a` — from
Weil, from Deligne, from a large-values ladder — is immediately an upper bound
on `Λ_max`, losing exactly the square root that `GAP.SA.TO.C1` records and
nothing else. -/
theorem lambdaMax_sq_mul_le (a w : ℕ) :
    ((D.lambdaMax a w : ℝ)) ^ 2 * ((Fintype.card F : ℝ) ^ w)
      ≤ ∑ χ : AddChar (Fin w → F) ℂ, ‖D.Ea a w χ‖ ^ 2 := by
  classical
  have hnat := D.lambdaMax_pow_le_moment a w 2
  have hreal : ((D.lambdaMax a w : ℝ)) ^ 2
      ≤ ∑ z : Fin w → F, (D.fibreCard a w z : ℝ) ^ 2 := by exact_mod_cast hnat
  rw [census_norm_sq, mul_comm]
  exact mul_le_mul_of_nonneg_left hreal (by positivity)

/-- **Chebyshev / the large-values count.**  For any threshold `λ ≥ 0`, the
number of characters at which the transform is large is controlled by the
second moment:

```text
        #{ χ : ‖E_a(χ)‖ ≥ λ } · λ²   ≤   |F|^w · Σ_z h_z² .
```

This is the shape of every entry in the corpus's large-values ladder
(`CZ.LADDER.UNIFIED`); at `k = 2` it is exactly this line. -/
theorem card_large_values_mul_sq_le (a w : ℕ) {lam : ℝ} (hlam : 0 ≤ lam) :
    ((univ.filter fun χ : AddChar (Fin w → F) ℂ => lam ≤ ‖D.Ea a w χ‖).card : ℝ) * lam ^ 2
      ≤ ((Fintype.card F : ℝ) ^ w) * ∑ z : Fin w → F, (D.fibreCard a w z : ℝ) ^ 2 := by
  classical
  rw [← census_norm_sq]
  calc ((univ.filter fun χ : AddChar (Fin w → F) ℂ => lam ≤ ‖D.Ea a w χ‖).card : ℝ) * lam ^ 2
      = ∑ _χ ∈ univ.filter fun χ : AddChar (Fin w → F) ℂ => lam ≤ ‖D.Ea a w χ‖, lam ^ 2 := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ χ ∈ univ.filter fun χ : AddChar (Fin w → F) ℂ => lam ≤ ‖D.Ea a w χ‖,
          ‖D.Ea a w χ‖ ^ 2 := by
        refine Finset.sum_le_sum fun χ hχ => ?_
        exact pow_le_pow_left₀ hlam (Finset.mem_filter.mp hχ).2 2
    _ ≤ ∑ χ : AddChar (Fin w → F) ℂ, ‖D.Ea a w χ‖ ^ 2 :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun χ _ _ => by positivity

/-! ## 4. The trivial pointwise bound -/

/-- `‖E_a(χ)‖ ≤ C(n, a)` — the triangle inequality, since each summand is a
product of unit-modulus character values.  Attained at the trivial character,
so this is the "no cancellation" baseline against which `census_norm_sq`
measures. -/
theorem norm_Ea_le (a w : ℕ) (χ : AddChar (Fin w → F) ℂ) :
    ‖D.Ea a w χ‖ ≤ (D.n.choose a : ℝ) := by
  classical
  rw [Ea_eq_sum_char]
  calc ‖∑ M ∈ D.pts.powersetCard a, χ (Rigidity.Ew w M)‖
      ≤ ∑ M ∈ D.pts.powersetCard a, ‖χ (Rigidity.Ew w M)‖ := norm_sum_le _ _
    _ = ∑ _M ∈ D.pts.powersetCard a, (1 : ℝ) :=
        Finset.sum_congr rfl fun M _ => AddChar.norm_apply _ _
    _ = (D.n.choose a : ℝ) := by
        rw [Finset.sum_const, nsmul_eq_mul, mul_one, Finset.card_powersetCard, card_pts]

/-! ## 5. The diagonal range `a ≤ w`: everything is exact -/

omit [Fintype F] in
/-- Below the injectivity threshold every fibre is a singleton or empty. -/
theorem fibreCard_le_one {a w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (ha : a ≤ w) (z : Fin w → F) : D.fibreCard a w z ≤ 1 := by
  classical
  rw [fibreCard, Finset.card_le_one]
  intro M hM M' hM'
  rw [mem_fibre] at hM hM'
  exact Ew_inj_of_card_le hchar (hM.1.2.trans hM'.1.2.symm)
    (hM.1.2.symm ▸ ha) (hM.2.trans hM'.2.symm)

/-- Hence `Λ_max(a, w) ≤ 1` for `a ≤ w` — `IT.INJECTIVITY` in the `Λ_max`
vocabulary. -/
theorem lambdaMax_le_one {a w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (ha : a ≤ w) : D.lambdaMax a w ≤ 1 :=
  Finset.sup_le fun z _ => D.fibreCard_le_one hchar ha z

/-- **The `ℓ²` mass of the census is exactly its `ℓ¹` mass** in the diagonal
range: `Σ_z h_z² = Σ_z h_z = C(n,a)` because every `h_z ∈ {0,1}`. -/
theorem sum_fibreCard_sq_of_le {a w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (ha : a ≤ w) :
    ∑ z : Fin w → F, (D.fibreCard a w z) ^ 2 = D.n.choose a := by
  classical
  rw [← D.sum_fibreCard a w]
  refine Finset.sum_congr rfl fun z _ => ?_
  rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (D.fibreCard_le_one hchar ha z) with h | h <;>
    rw [h] <;> norm_num

/-- **The exact second moment** (`G-BOUNDS`).

```text
        Σ_χ ‖E_a(χ)‖²  =  |F|^w · C(n, a) ,          a ≤ w .
```

No estimation: an identity.  Its content is a calibration — the mean of
`‖E_a‖²` over the `|F|^w` characters is `C(n,a)`, while `norm_Ea_le` caps
`‖E_a‖²` at `C(n,a)²` — so the transform exhibits *exactly* square-root
cancellation on average, with no arithmetic input beyond Newton inversion.

Fed to `lambdaMax_sq_mul_le` it returns `Λ_max(a,w)² ≤ C(n,a)`, which is true
but exponential: the second moment is *sharp* here and still cannot see a
polynomial bound.  That is `T3.MOMENT.BAR` with a witness rather than a
heuristic. -/
theorem Ea_second_moment_of_le {a w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (ha : a ≤ w) :
    (∑ χ : AddChar (Fin w → F) ℂ, ‖D.Ea a w χ‖ ^ 2)
      = ((Fintype.card F : ℝ) ^ w) * (D.n.choose a : ℝ) := by
  classical
  rw [census_norm_sq]
  congr 1
  have : ∑ z : Fin w → F, (D.fibreCard a w z : ℝ) ^ 2
      = ((∑ z : Fin w → F, (D.fibreCard a w z) ^ 2 : ℕ) : ℝ) := by push_cast; rfl
  rw [this, D.sum_fibreCard_sq_of_le hchar ha]

/-- **The large-values ladder at `k = 2`**, unconditionally and exactly:

```text
        #{ χ : ‖E_a(χ)‖ ≥ λ } · λ²   ≤   |F|^w · C(n, a) ,        a ≤ w .
```

The corpus's `CZ.LADDER.UNIFIED` asserts bounds of this shape for every `k`
from Weyl-sum input; the `k = 2` rung needs none. -/
theorem card_large_values_of_le {a w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (ha : a ≤ w) {lam : ℝ} (hlam : 0 ≤ lam) :
    ((univ.filter fun χ : AddChar (Fin w → F) ℂ => lam ≤ ‖D.Ea a w χ‖).card : ℝ) * lam ^ 2
      ≤ ((Fintype.card F : ℝ) ^ w) * (D.n.choose a : ℝ) := by
  classical
  refine le_trans (D.card_large_values_mul_sq_le a w hlam) ?_
  rw [← D.Ea_second_moment_of_le hchar ha, census_norm_sq]

end Smooth

end Proxigap.Domain
