/-
# Proxigap.Domain.Shortened — the persistent route, as a function of the coset weight

`ClusterBound.mcaBadFrac_le_of_persistent_only` reduced R3's MCA route to a
*single* list problem, indexed by the generator's coset weight `u`:

```text
        mcaBadFrac C δ f₁ f₂  ≤  n · L̄ / |𝔽| ,
        L̄ = #{ c ∈ C : (1−δ)·n − u ≤ persAgr f₁ f₂ c } ,
```

with the persistent class living on `Z(f₂)`, a set of `N = n − u` points.  Since
`u ≤ n − k` at a coset-leader representative, restriction to `Z(f₂)` is injective
on `C`, so the persistent class *is* the list of `f₁|_Z` in the **punctured** code
`RS[F, Z(f₂), k]`: length `N = n − u`, dimension `k`, rate `ρ/(1−u/n)`.

## The two quantities that decide everything

**Effective radius** (`shortenedRadius_eq` below).  The persistent threshold is
`(1−δ)n − u` out of `N = n − u`, so the relative radius is

```text
        δ'(u)  =  1 − ((1−δ)n − u)/(n−u)  =  δ·n/(n−u)  =  δ/(1 − u/n) .
```

The error *count* `δn` is preserved and the domain shrinks, so the radius
**loosens** and the rate **rises** — both against us, strictly monotonically in
`u` (`shortenedRadius_le`, `shortenedRadius_mono`).

**Excess redundancy.**  `r(u) := (N − k) − δn = (1−ρ−δ)n − u`.  Every deleted
coordinate removes one redundant coordinate, worth `log₂|𝔽| = 256` bits of
first-moment suppression, and returns only `−log₂(1−δ') ≈ 1` bit of ball entropy.
So the annealed persistent count grows by `≈ 255` bits per unit of `u`.

## The resulting ladder (arithmetic verified, table in `ROUTES.md` R3)

```text
        u = 0                      mcaBadFrac = 0 outright   (mcaBadFrac_eq_zero_of_generator_mem)
        1 ≤ u < n(δ_cap − δ)       annealed persistent count still under 2^108
        u ≥ n(δ_cap − δ)           annealed count exceeds 2^108 — route cannot certify
        u ≥ n(1 − ρ − δ) = r(0)    Singleton family: L̄ ≥ C(n−u, k) — constructively dead
```

The two thresholds differ by exactly `n·H₂(δ_cap)/log₂|𝔽| ≈ n/256 = 4096`,
*independently of δ*, because `n(1−ρ−δ) − n(δ_cap − δ) = n(1−ρ−δ_cap)` is the
q-ary capacity correction.  **At the prize's own `δ*_C = 520192/2^20` the annealed
tolerance is `n(δ_cap − δ*) = 0.18 < 1`**, so the only surviving coset weight is
`u = 0` — and `u = 0` means `f₂ ∈ C`, where the bad fraction is `0` for free.

That is this module's headline, and it is a negative:

> **At the prize radius, the `t = u` reduction certifies nothing that was not
> already free.**  It is not refuted — `mcaBadFrac` may well be small for `u ≥ 1`
> — but this *route* to certifying it is inconclusive there, and constructively
> dead from `u = 4096` on.

## What survives of the machinery, in one line each

* **metric / Johnson / packing**: survives verbatim with `n → n−u`.
  `Proxigap.johnson_card_bound` and `Proxigap.johnson_listBound` are stated for an
  arbitrary index type, so they apply on `↥Z(f₂)` with no change.
* **first moment**: survives and is decisive; it is what produces the ladder.
* **crystal / coset ceiling** (`Tower`, `UMIN.NOGO.COSET.CLASS`): survives with
  `n/E − (#blocks meeting Z(f₂)ᶜ)` usable blocks, so a generator supported inside
  one `μ_E`-block costs one block and nothing else.  Not needed here — the first
  moment already closes the ladder.
* **group structure**: `Z(f₂)` is not a group, but the codewords are still
  restrictions of degree-`<k` polynomials on `μ_n`, so locators and syndromes over
  `μ_n` still speak.  The loss is in *availability* of blocks, not in the
  vanishing identities (`Vanishing.psum_block_eq_zero` is about blocks, which are
  either wholly inside `Z(f₂)` or not).

corpus: `MCA.REDUCES.TO.SHORTENED.LIST` (this is its `u`-analysis).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.LineDecoding

namespace Proxigap.Domain

open Finset

/-! ## 1. `u = 0`: the surviving corner is the free one -/

section GeneratorInCode

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [DecidableEq ι] [DecidableEq F] in
/-- **A generator inside the code makes the bad fraction vanish.**

If `f₂ ∈ C` then every point of the line differs from `f₁` by a codeword, so
`AgreesOn C S (f₁ + γ·f₂)` already implies `AgreesOn C S f₁`, and the pair
`(c − γ·f₂, f₂)` witnesses `PairAgreesOn`.  No challenge can be bad.

This is the `u = 0` end of the coset-weight ladder: the *only* weight at which
the persistent route survives the prize budget is the one at which its conclusion
is free. -/
theorem mcaBadFrac_eq_zero_of_generator_mem (C : Submodule F (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) (hf₂ : f₂ ∈ C) :
    Proxigap.mcaBadFrac (C : Set (ι → F)) δ f₁ f₂ = 0 := by
  classical
  have hempty : (univ.filter fun γ : F => ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      Proxigap.AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) ∧
      ¬ Proxigap.PairAgreesOn (C : Set (ι → F)) S f₁ f₂) = ∅ := by
    refine Finset.filter_eq_empty_iff.mpr ?_
    rintro γ - ⟨S, -, ⟨c, hcC, hagr⟩, hnp⟩
    refine hnp ⟨c - γ • f₂, C.sub_mem hcC (C.smul_mem γ hf₂), f₂, hf₂, fun i hi => ?_⟩
    have h := hagr i hi
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h
    refine ⟨?_, rfl⟩
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination h
  unfold Proxigap.mcaBadFrac
  rw [hempty]
  simp

end GeneratorInCode

/-! ## 2. The effective radius on the punctured domain -/

section Radius

/-- **The effective radius of the persistent class.**  A threshold of
`(1−δ)n − u` agreements out of `n − u` coordinates is relative radius
`δ·n/(n−u)`: the error *count* `δ·n` is unchanged and the domain has shrunk. -/
theorem shortenedRadius_eq (n u : ℕ) (δ : ℚ) (hu : (u : ℚ) < (n : ℚ)) :
    1 - ((1 - δ) * (n : ℚ) - (u : ℚ)) / ((n : ℚ) - (u : ℚ))
      = δ * (n : ℚ) / ((n : ℚ) - (u : ℚ)) := by
  have h : ((n : ℚ) - (u : ℚ)) ≠ 0 := by linarith
  field_simp
  ring

/-- Puncturing only **loosens** the radius: `δ ≤ δ'(u)`. -/
theorem shortenedRadius_le {n u : ℕ} {δ : ℚ} (hδ : 0 ≤ δ) (hu : (u : ℚ) < (n : ℚ)) :
    δ ≤ δ * (n : ℚ) / ((n : ℚ) - (u : ℚ)) := by
  have h0 : (0 : ℚ) < (n : ℚ) - (u : ℚ) := by linarith
  rw [le_div_iff₀ h0]
  nlinarith [Nat.cast_nonneg (α := ℚ) u]

/-- And it is monotone in the deleted count. -/
theorem shortenedRadius_mono {n : ℕ} {u u' : ℕ} {δ : ℚ} (hδ : 0 ≤ δ)
    (huu : (u : ℚ) ≤ (u' : ℚ)) (hu' : (u' : ℚ) < (n : ℚ)) :
    δ * (n : ℚ) / ((n : ℚ) - (u : ℚ)) ≤ δ * (n : ℚ) / ((n : ℚ) - (u' : ℚ)) := by
  have h0 : (0 : ℚ) < (n : ℚ) - (u' : ℚ) := by linarith
  have hnum : (0 : ℚ) ≤ δ * (n : ℚ) := by
    have : (0 : ℚ) ≤ (n : ℚ) := Nat.cast_nonneg n
    positivity
  exact div_le_div_of_nonneg_left hnum h0 (by linarith)

/-- **The rate of the punctured code**, for the record: `k/(n−u)`, rising in `u`. -/
theorem shortenedRate_eq (n u k : ℕ) (hu : (u : ℚ) < (n : ℚ)) :
    (k : ℚ) / ((n : ℚ) - (u : ℚ))
      = ((k : ℚ) / (n : ℚ)) / (1 - (u : ℚ) / (n : ℚ)) := by
  have h0 : ((n : ℚ) - (u : ℚ)) ≠ 0 := by linarith
  have hn : (n : ℚ) ≠ 0 := by
    intro h
    rw [h] at hu
    exact absurd hu (not_lt.mpr (Nat.cast_nonneg u))
  field_simp

end Radius

/-! ## 3. The two thresholds, at the prize parameters

`n = 2^20`, `k = 2^19`, `δ*_C = 520192/2^20`, `|𝔽| = 2^256`. -/

section PrizeThresholds

/-- **Excess redundancy at `u = 0`**: `(n − k) − δ·n = 4096`.  This is the
constructive death threshold — for `u ≥ 4096` the punctured code has fewer
redundant coordinates than the radius has errors, and the Singleton family
(`PerCode.not_listBoundHoldsFor_above`) puts `C(n−u, k)` codewords in the ball. -/
theorem prize_excess_redundancy :
    ((2 : ℚ) ^ 20 - 2 ^ 19) - 520192 = 4096 := by norm_num

/-- It is the same number as `R5`'s gain `q`: the radius sits `4096` grid steps
below the Singleton bound `1 − ρ`. -/
theorem prize_excess_eq_gain :
    ((2 : ℚ) ^ 20 - 2 ^ 19) - 520192 = (2 : ℚ) ^ 19 - 520192 := by norm_num

/-- **The width of the inconclusive sliver**, `n·H₂(δ_cap)/log₂|𝔽| ≈ n/256`, is
`4096` — and it does not depend on `δ`, because it is exactly the q-ary capacity
correction `n(1 − ρ − δ_cap)`. -/
theorem prize_sliver_width : (2 : ℚ) ^ 20 / 256 = 4096 := by norm_num

/-- **The annealed tolerance at the prize radius is under one coordinate.**
`n·(δ_cap − δ*_C) < 1`: `δ*_C = 520192/2^20` is the largest grid point below the
q-ary capacity, whose numerator is `520192.18…`. -/
theorem prize_annealed_tolerance_lt_one :
    (2 : ℚ) ^ 20 * (5201923 / 10 / (2 : ℚ) ^ 20 - 520192 / (2 : ℚ) ^ 20) < 1 := by
  norm_num

end PrizeThresholds

end Proxigap.Domain
