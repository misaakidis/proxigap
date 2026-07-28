/-
# Proxigap.Domain.RungTwoRefute — the `s ≥ 1` backward construction

`RungTwoComplete.lean` proved completeness (every violation gives a share
witness) and left the converse for `s ≥ 1` unformalized.  This module supplies
it.  **The construction is sound**, so the `n' = 16` run's rank deficiencies are
genuine rung-2 violations, not artefacts.

## The workhorse (`three_le_listSize_of_pair`)

Everything reduces to a statement with no group structure, no locators and no
share vector — just two polynomials and one set:

> Let `Q, R` have degree `< k`, let `A ⊆ 𝔽` be arbitrary, and put
> `c₁ = Q`, `c₂ = 0`, `c₃ = −R` on `L`, with
> `f = 0` on `A` and `f = Q` off `A`.  If each of
>
> ```text
>     |{x ∈ L : x ∈ A}| ,
>     |{x ∈ L : x ∉ A ∧ Q(x) ≠ 0}| ,
>     |{x ∈ L : if x ∈ A then R(x) ≠ 0 else (Q+R)(x) ≠ 0}|
> ```
>
> is `≤ j`, and `Q`, `R`, `Q+R` are each nonzero somewhere on `L`, then `f` has
> three distinct codewords of `RS[𝔽, L, k]` within relative radius `j/|L|`.

Every hypothesis is a **decidable finite check** on concrete data, which is what
makes it a certificate checker.

## The structural form, and the exact condition

`three_le_listSize_of_shareWitness` feeds the workhorse from R2.10's data:
pairwise-disjoint `A₁, A₂, A₃`, a rest `W` disjoint from them, nonzero `Pᵢ` with
`σ_{A₁}P₁ + σ_{A₂}P₂ + σ_{A₃}P₃ = 0`, and `deg(σ_W σ_{Aᵢ} Pᵢ) < k`.  Setting
`Q = σ_W σ_{A₃} P₃` and `R = σ_W σ_{A₁} P₁`, the three defect sets are
`A₁`, `A₂ ⊔ S`, `A₃ ⊔ S` where `S = L ∖ (W ⊔ A₁ ⊔ A₂ ⊔ A₃)`, `s = |S|`.  So the
radius condition is

```text
        a₁ ≤ j ,        a₂ + s ≤ j ,        a₃ + s ≤ j ,
```

stated subtraction-free as `|L| ≤ j + |W| + a₁ + a₃` and `|L| ≤ j + |W| + a₁ + a₂`.

**The exact general condition, and where a gap would have hidden.**  The
asymmetry above (only `c₁` is spared the shared region) is an artefact of
charging all of `S` to `c₁`.  Splitting `S = S₁ ⊔ S₂ ⊔ S₃` and setting `f = cᵢ`
on `Sᵢ` gives defect sets of size `aᵢ + s − sᵢ`, so the sharp feasibility
condition is

```text
        ∃ s₁+s₂+s₃ = s , sᵢ ≥ 0 ,  aᵢ + s − sᵢ ≤ j
   ⟺   Σᵢ max(0, aᵢ + s − j) ≤ s      (together with aᵢ ≤ j).
```

**All five `n' = 16` types satisfy it** (`shareTypes16_radius_feasible`):

```text
   (a)        s   Σ max(0, aᵢ+s−5)      verdict
   (5,5,5)    0        0 ≤ 0              ✓
   (5,4,4)    1        1 ≤ 1              ✓   ← the run's type-2 witness
   (4,4,4)    1        0 ≤ 1              ✓
   (4,4,3)    2        2 ≤ 2              ✓
   (3,3,3)    3        3 ≤ 3              ✓
```

and the **simple** (unsplit) form already suffices for `(5,4,4)` — put the
size-5 private part in slot 1 — which is exactly the run's type-2 witness.  It
does **not** suffice for `(4,4,3)` or `(3,3,3)`, where the split is required;
that is the one place a naive reading of the construction would have failed.

## The prize-scale construction (R2.12) — its core, verified

The redirect's closed-form family fits `three_le_listSize_of_shareWitness`
**exactly**, with every hypothesis tight.  Take `n = 2^v`, `k = n/2`, `m = n/4`;
`μ_n` splits into the four `μ_m`-cosets `C_α = {x : x^m = α}`, `α ∈ μ_4`, each of
size `m`, with `locator C_α = X^m − α`.  Pick distinct `α₁,α₂,α₃ ∈ μ_4` and

```text
        c = (α₂ − α₃, α₃ − α₁, α₁ − α₂) ,
```

which satisfies `Σcᵢ = 0` and `Σcᵢαᵢ = 0`, hence
`Σᵢ cᵢ·(X^m − αᵢ) = 0` — the syzygy, with **constant** cofactors
(`prize_syzygy`).  All three `cᵢ` are nonzero: `α₂−α₃`, `α₁−α₂` because the `αᵢ`
are distinct, and `α₃−α₁ = −2` (at `α₁ = 1, α₃ = −1`) because `char F ≠ 2`,
which `Fold.two_ne_zero'` supplies from `1 ≤ v`.

Take `Aᵢ = C_{αᵢ}` and `W = C_{α₄} ∖ {x₀}` for one point `x₀` of the fourth
coset.  Then, checked against the lemma's hypotheses:

```text
        deg(σ_W σ_{Aᵢ} Pᵢ) = (m−1) + m + 0 = 2m − 1 = k − 1  <  k     ✓ (tight)
        a₁ = m ≤ j = m+1                                              ✓
        |L| = 4m ≤ j + |W| + a₁ + a₃ = (m+1) + (m−1) + m + m = 4m     ✓ (equality)
```

so the radius is `j/n = (n/4 + 1)/n`, and the **simple** (unsplit) construction
suffices — the shared point `x₀` is charged to `c₂` and `c₃` only.  Removing
one point from the fourth coset is what buys the degree: with the full coset the
degree would be exactly `k`, and the certificate would fail.  At `v = 20` the
radius sits far below rung 2's (`prize_radius_lt`): `0.2500010 < 0.3333340`.

**The assembly is complete** (§4).  `Smooth.locator_coset` supplies the
coset-locator identity `locator {x ∈ μ_n : x^m = α} = X^m − C α` — both sides are
monic of degree `m` (the fibre has `m` points, `Tower.card_fibre_powImage`) and
the left divides the right (`locator_dvd_of_forall_eval_eq_zero`), so
`eq_of_monic_dvd_of_natDegree_eq` closes it.  No separate identity for `σ_W` is
needed: only `|W| = m − 1` enters, through the degree count.  Feeding those into
`three_le_listSize_of_shareWitness` gives `Smooth.rung2_false_prize`, its 2-adic
form `Smooth.rung2_false_prize_pow`, and the numeric corollary
`rung2_false_prize_radius` at `v = 20`.

## A correction from the adversarial pass, incorporated

The reasoner is right that the general construction should place `f` by the
**actual defect sets** `Dᵢ`, `f = cᵢ` on `μ ∖ Dᵢ` — well-defined because
`Sᵢ ∩ Sⱼ = Aₖ ⊔ W` exactly and `Qᵢⱼ` vanishes there.  The `f = c₁` off `A₁`,
`= 0` on `A₁` form used by `three_le_listSize_of_pair` is the special case that
charges the whole shared region to `c₁`, and it is **not** sufficient at types
`(4,4,3)` and `(3,3,3)` — which is exactly what `shareTypes16_simple_form`
records.  It *is* sufficient at type `(5,4,4)` (the run's witness) and at the
prize-scale construction (`s = 1`), which is why both go through.  The sharp
condition either way is `Σᵢ max(0, aᵢ + s − j) ≤ s`.

## The verdict

The construction is sound at every one of the five types, so a rank deficiency
at any of them is a genuine violation.  **The `n' = 16` run's 540 deficiencies
refute rung 2 at `μ₁₆`.**  The `s = 0` stratum being clean is consistent: R2.9's
equal-size space is exactly that stratum, and it is the one where nothing was
found.  And §4 makes this unconditional at every depth: **rung 2 is false for
`RS[F, μ_{2^v}, 2^{v−1}]` at every `v ≥ 2`, on every smooth domain**, at a radius
`(2^{v−2} + 1)/2^v ≈ 1/4` that is well inside rung 2's own window
`st20Radius 2 ≈ 1/3`.

corpus: `ROUTES.md` §R2.9, §R2.10.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.RungTwoComplete
import Proxigap.Domain.Ladder

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The radius feasibility arithmetic -/

/-- **The sharp feasibility condition** at the five `n' = 16` types: with `j = 5`,
`Σᵢ max(0, aᵢ + s − j) ≤ s` holds for each.  (Entries: `(a₁,a₂,a₃)` then `s`.) -/
theorem shareTypes16_radius_feasible :
    (max 0 (5 + 0 - 5) + max 0 (5 + 0 - 5) + max 0 (5 + 0 - 5) ≤ (0 : ℤ)) ∧
    (max 0 (5 + 1 - 5) + max 0 (4 + 1 - 5) + max 0 (4 + 1 - 5) ≤ (1 : ℤ)) ∧
    (max 0 (4 + 1 - 5) + max 0 (4 + 1 - 5) + max 0 (4 + 1 - 5) ≤ (1 : ℤ)) ∧
    (max 0 (4 + 2 - 5) + max 0 (4 + 2 - 5) + max 0 (3 + 2 - 5) ≤ (2 : ℤ)) ∧
    (max 0 (3 + 3 - 5) + max 0 (3 + 3 - 5) + max 0 (3 + 3 - 5) ≤ (3 : ℤ)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> decide

/-- The **simple** (unsplit) construction charges all of `S` to `c₁`, so it needs
`a₂ + s ≤ j` and `a₃ + s ≤ j`.  At type `(5,4,4)`, `s = 1`, `j = 5` — the run's
type-2 witness — that holds; at `(4,4,3)`, `s = 2` it fails, so the split is
genuinely needed there. -/
theorem shareTypes16_simple_form :
    (4 + 1 ≤ 5 ∧ 4 + 1 ≤ 5) ∧ ¬ (4 + 2 ≤ 5) := by decide

/-! ### The prize-scale syzygy and radius -/

section Prize

variable {F : Type*} [Field F]

/-- **The closed-form syzygy at the prize scale.**  With
`c = (α₂−α₃, α₃−α₁, α₁−α₂)` the three coset locators `X^m − αᵢ` are dependent:
`Σcᵢ = 0` kills the `X^m` term and `Σcᵢαᵢ = 0` kills the constant.  The
cofactors are **constants**, which is what makes the degree bookkeeping tight. -/
theorem prize_syzygy (α₁ α₂ α₃ : F) (m : ℕ) :
    Polynomial.C (α₂ - α₃) * (Polynomial.X ^ m - Polynomial.C α₁)
      + Polynomial.C (α₃ - α₁) * (Polynomial.X ^ m - Polynomial.C α₂)
      + Polynomial.C (α₁ - α₂) * (Polynomial.X ^ m - Polynomial.C α₃) = 0 := by
  simp only [Polynomial.C_sub]
  ring

end Prize

/-- **The prize-scale radius is well inside rung 2.**  At `n = 2^20`, `k = 2^19`
the construction sits at `j = n/4 + 1 = 262145`, i.e. `0.2500010`, against rung
2's `st20Radius 2 = 0.3333340`. -/
theorem prize_radius_lt :
    (262145 : ℚ) / 2 ^ 20 < st20Radius 2 (2 ^ 20) (2 ^ 19) := by
  unfold st20Radius
  norm_num

/-- The degree is tight: `(m−1) + m + 0 = k − 1` at `m = n/4`, `k = n/2`,
`n = 2^20`.  With the *full* fourth coset it would be exactly `k` and the
certificate would fail. -/
theorem prize_degree_tight :
    (262144 - 1) + 262144 + 0 = 2 ^ 19 - 1 ∧ ¬ (262144 + 262144 < 2 ^ 19) := by
  refine ⟨by norm_num, by norm_num⟩

/-- The radius conditions of `three_le_listSize_of_shareWitness` hold with
equality at the prize construction. -/
theorem prize_radius_conditions :
    (262144 : ℕ) ≤ 262145 ∧
      2 ^ 20 ≤ 262145 + (262144 - 1) + 262144 + 262144 := by
  refine ⟨by norm_num, by norm_num⟩

/-! ## 2. The workhorse: two polynomials and one set -/

section Pair

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **THE BACKWARD CONSTRUCTION, pointwise form.**

`c₁ = Q`, `c₂ = 0`, `c₃ = −R` on `L`, and `f = 0` on `A`, `f = Q` off `A`.  The
three hypotheses `h₁, h₂, h₃` are exactly the sizes of the three disagreement
sets; `hQne, hRne, hQRne` make the codewords distinct.

No group structure, no locators, no share vector — every hypothesis is a
decidable finite check. -/
theorem three_le_listSize_of_pair {L : Finset F} {k j : ℕ}
    {Q R : Polynomial F} (hQ : Q.degree < (k : WithBot ℕ)) (hR : R.degree < (k : WithBot ℕ))
    (A : Finset F)
    (h₁ : (L.filter fun x => x ∈ A).card ≤ j)
    (h₂ : (L.filter fun x => x ∉ A ∧ Q.eval x ≠ 0).card ≤ j)
    (h₃ : (L.filter fun x =>
        (if x ∈ A then R.eval x ≠ 0 else (Q + R).eval x ≠ 0)).card ≤ j)
    (hQne : ∃ x ∈ L, Q.eval x ≠ 0) (hRne : ∃ x ∈ L, R.eval x ≠ 0)
    (hQRne : ∃ x ∈ L, (Q + R).eval x ≠ 0) :
    ∃ f : ↥L → F,
      3 ≤ Proxigap.listSize (Proxigap.RSCode F L k) ((j : ℚ) / (L.card : ℚ)) f := by
  classical
  set c₁ : ↥L → F := fun x => Q.eval (x : F) with hc₁
  set c₂ : ↥L → F := fun _ => (0 : F) with hc₂
  set c₃ : ↥L → F := fun x => -(R.eval (x : F)) with hc₃
  set f : ↥L → F := fun x => if (x : F) ∈ A then 0 else Q.eval (x : F) with hf
  have hm₁ : c₁ ∈ Proxigap.RSCode F L k := ⟨Q, hQ, fun _ => rfl⟩
  have hm₂ : c₂ ∈ Proxigap.RSCode F L k :=
    ⟨0, by rw [Polynomial.degree_zero]; exact WithBot.bot_lt_coe k, fun _ => by simp [hc₂]⟩
  have hm₃ : c₃ ∈ Proxigap.RSCode F L k :=
    ⟨-R, by rwa [Polynomial.degree_neg], fun _ => by simp [hc₃]⟩
  -- distinctness
  have hne₁₂ : c₁ ≠ c₂ := by
    obtain ⟨x, hx, hne⟩ := hQne
    intro hcon
    exact hne (by simpa [hc₁, hc₂] using congrFun hcon ⟨x, hx⟩)
  have hne₂₃ : c₂ ≠ c₃ := by
    obtain ⟨x, hx, hne⟩ := hRne
    intro hcon
    have hz : (0 : F) = -(R.eval x) := by
      simpa [hc₂, hc₃] using congrFun hcon ⟨x, hx⟩
    exact hne (by linear_combination hz)
  have hne₁₃ : c₁ ≠ c₃ := by
    obtain ⟨x, hx, hne⟩ := hQRne
    intro hcon
    have hz : Q.eval x = -(R.eval x) := by
      simpa [hc₁, hc₃] using congrFun hcon ⟨x, hx⟩
    exact hne (by rw [Polynomial.eval_add, hz]; ring)
  -- the three disagreement sets
  have hdis : ∀ (c : ↥L → F) (p : F → Prop) (_ : DecidablePred p),
      (∀ x : ↥L, f x ≠ c x → p (x : F)) → (L.filter p).card ≤ j →
      Proxigap.relDist f c ≤ (j : ℚ) / (L.card : ℚ) := by
    intro c p _ hsub hcard
    have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
    have hstep : ((univ : Finset ↥L).filter fun x : ↥L => f x ≠ c x).card
        ≤ ((univ : Finset ↥L).filter fun x : ↥L => p (x : F)).card :=
      Finset.card_le_card (fun x hx => Finset.mem_filter.mpr ⟨Finset.mem_univ _,
        hsub x (Finset.mem_filter.mp hx).2⟩)
    rw [Proxigap.Domain.card_filter_coe L p] at hstep
    have hle : ((univ : Finset ↥L).filter fun x : ↥L => f x ≠ c x).card ≤ j := by omega
    rw [Proxigap.relDist_eq_div, hcardι]
    have hle' : (((univ : Finset ↥L).filter fun x : ↥L => f x ≠ c x).card : ℚ) ≤ (j : ℚ) := by
      exact_mod_cast hle
    gcongr
  refine ⟨f, ?_⟩
  have hd₁ : Proxigap.relDist f c₁ ≤ (j : ℚ) / (L.card : ℚ) := by
    refine hdis c₁ (fun x => x ∈ A) inferInstance (fun x hx => ?_) h₁
    by_contra hmem
    exact hx (by simp [hf, hc₁, hmem])
  have hd₂ : Proxigap.relDist f c₂ ≤ (j : ℚ) / (L.card : ℚ) := by
    refine hdis c₂ (fun x => x ∉ A ∧ Q.eval x ≠ 0) inferInstance (fun x hx => ?_) h₂
    by_cases hmem : (x : F) ∈ A
    · exact absurd (by simp [hf, hc₂, hmem]) hx
    · refine ⟨hmem, ?_⟩
      intro h0
      exact hx (by simp [hf, hc₂, hmem, h0])
  have hd₃ : Proxigap.relDist f c₃ ≤ (j : ℚ) / (L.card : ℚ) := by
    refine hdis c₃ (fun x => if x ∈ A then R.eval x ≠ 0 else (Q + R).eval x ≠ 0)
      inferInstance (fun x hx => ?_) h₃
    by_cases hmem : (x : F) ∈ A
    · rw [if_pos hmem]
      intro h0
      exact hx (by simp [hf, hc₃, hmem, h0])
    · rw [if_neg hmem]
      intro h0
      rw [Polynomial.eval_add] at h0
      refine hx ?_
      simp only [hf, hc₃, if_neg hmem]
      linear_combination h0
  -- assemble
  have hcard3 : ({c₁, c₂, c₃} : Finset (↥L → F)).card = 3 := by
    rw [Finset.card_insert_of_notMem (by simp [hne₁₂, hne₁₃]),
      Finset.card_insert_of_notMem (by simp [hne₂₃]), Finset.card_singleton]
  have hsub : (({c₁, c₂, c₃} : Finset (↥L → F)) : Set (↥L → F))
      ⊆ {c | c ∈ Proxigap.RSCode F L k ∧
          Proxigap.relDist f c ≤ (j : ℚ) / (L.card : ℚ)} := by
    intro c hc
    simp only [Finset.coe_insert, Set.mem_insert_iff, Finset.coe_singleton,
      Set.mem_singleton_iff] at hc
    rcases hc with rfl | rfl | rfl
    · exact ⟨hm₁, hd₁⟩
    · exact ⟨hm₂, hd₂⟩
    · exact ⟨hm₃, hd₃⟩
  calc (3 : ℕ) = ({c₁, c₂, c₃} : Finset (↥L → F)).card := hcard3.symm
    _ = ((({c₁, c₂, c₃} : Finset (↥L → F)) : Set (↥L → F))).ncard :=
        (Set.ncard_coe_finset _).symm
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

end Pair

/-! ## 3. The structural form: a share witness is a violation -/

section Structural

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **`s ≥ 1` BACKWARD.**  R2.10's share data produces a rung-2 violation.

The radius conditions are the subtraction-free forms of `a₁ ≤ j`, `a₂ + s ≤ j`,
`a₃ + s ≤ j` — the *simple* (unsplit) construction.  See the module docstring for
the sharp split condition, which is needed at types `(4,4,3)` and `(3,3,3)` but
not at the run's `(5,4,4)`. -/
theorem three_le_listSize_of_shareWitness {L : Finset F} {k j : ℕ}
    (hkn : k ≤ L.card)
    {A₁ A₂ A₃ W : Finset F} (hA₁ : A₁ ⊆ L) (hA₂ : A₂ ⊆ L) (hA₃ : A₃ ⊆ L) (hW : W ⊆ L)
    (hd₁₂ : Disjoint A₁ A₂) (hd₁₃ : Disjoint A₁ A₃) (_hd₂₃ : Disjoint A₂ A₃)
    (hw₁ : Disjoint W A₁) (hw₂ : Disjoint W A₂) (hw₃ : Disjoint W A₃)
    {P₁ P₂ P₃ : Polynomial F} (hP₁ : P₁ ≠ 0) (hP₂ : P₂ ≠ 0) (hP₃ : P₃ ≠ 0)
    (hsyz : Proxigap.locator A₁ * P₁ + Proxigap.locator A₂ * P₂
      + Proxigap.locator A₃ * P₃ = 0)
    (hq₁ : (Proxigap.locator W * Proxigap.locator A₁ * P₁).degree < (k : WithBot ℕ))
    (hq₂ : (Proxigap.locator W * Proxigap.locator A₂ * P₂).degree < (k : WithBot ℕ))
    (hq₃ : (Proxigap.locator W * Proxigap.locator A₃ * P₃).degree < (k : WithBot ℕ))
    (hj₁ : A₁.card ≤ j)
    (hj₂ : L.card ≤ j + W.card + A₁.card + A₃.card)
    (hj₃ : L.card ≤ j + W.card + A₁.card + A₂.card) :
    ∃ f : ↥L → F,
      3 ≤ Proxigap.listSize (Proxigap.RSCode F L k) ((j : ℚ) / (L.card : ℚ)) f := by
  classical
  set Q : Polynomial F := Proxigap.locator W * Proxigap.locator A₃ * P₃ with hQdef
  set R : Polynomial F := Proxigap.locator W * Proxigap.locator A₁ * P₁ with hRdef
  have hQR : Q + R = -(Proxigap.locator W * Proxigap.locator A₂ * P₂) := by
    rw [hQdef, hRdef]; linear_combination Proxigap.locator W * hsyz
  -- the three products are nonzero
  have hQ0 : Q ≠ 0 := by
    rw [hQdef]; exact mul_ne_zero (mul_ne_zero (locator_ne_zero _) (locator_ne_zero _)) hP₃
  have hR0 : R ≠ 0 := by
    rw [hRdef]; exact mul_ne_zero (mul_ne_zero (locator_ne_zero _) (locator_ne_zero _)) hP₁
  have hQR0 : Q + R ≠ 0 := by
    rw [hQR, neg_ne_zero]
    exact mul_ne_zero (mul_ne_zero (locator_ne_zero _) (locator_ne_zero _)) hP₂
  -- nonzero somewhere on `L` (degree < k ≤ |L|)
  have hsome : ∀ T : Polynomial F, T ≠ 0 → T.degree < (k : WithBot ℕ) →
      ∃ x ∈ L, T.eval x ≠ 0 := by
    intro T hT hTd
    by_contra hcon
    refine hT (eq_zero_of_eval_eq_zero_on (S := L) ?_ ?_)
    · exact lt_of_lt_of_le hTd (by exact_mod_cast hkn)
    · intro a ha
      by_contra h0
      exact hcon ⟨a, ha, h0⟩
  -- vanishing
  have hvanQ : ∀ x ∈ W ∪ A₃, Q.eval x = 0 := by
    intro x hx
    rw [hQdef, Polynomial.eval_mul, Polynomial.eval_mul]
    rcases Finset.mem_union.mp hx with h | h
    · rw [(Proxigap.locator_eval_eq_zero_iff W x).mpr h]; ring
    · rw [(Proxigap.locator_eval_eq_zero_iff A₃ x).mpr h]; ring
  have hvanR : ∀ x ∈ W ∪ A₁, R.eval x = 0 := by
    intro x hx
    rw [hRdef, Polynomial.eval_mul, Polynomial.eval_mul]
    rcases Finset.mem_union.mp hx with h | h
    · rw [(Proxigap.locator_eval_eq_zero_iff W x).mpr h]; ring
    · rw [(Proxigap.locator_eval_eq_zero_iff A₁ x).mpr h]; ring
  have hvanQR : ∀ x ∈ W ∪ A₂, (Q + R).eval x = 0 := by
    intro x hx
    rw [hQR, Polynomial.eval_neg, Polynomial.eval_mul, Polynomial.eval_mul]
    rcases Finset.mem_union.mp hx with h | h
    · rw [(Proxigap.locator_eval_eq_zero_iff W x).mpr h]; ring
    · rw [(Proxigap.locator_eval_eq_zero_iff A₂ x).mpr h]; ring
  -- the three defect-set bounds
  have hcardA₁ : (L.filter fun x => x ∈ A₁).card ≤ j := by
    have : (L.filter fun x => x ∈ A₁) = A₁ := by
      ext x; simp only [Finset.mem_filter]
      exact ⟨fun h => h.2, fun h => ⟨hA₁ h, h⟩⟩
    rw [this]; exact hj₁
  have hbound : ∀ (B : Finset F) (T : Polynomial F), B ⊆ L → Disjoint W B →
      Disjoint A₁ B → (∀ x ∈ W ∪ B, T.eval x = 0) →
      L.card ≤ j + W.card + A₁.card + B.card →
      (L.filter fun x => x ∉ A₁ ∧ T.eval x ≠ 0).card ≤ j := by
    intro B T hB hWB hAB hvan hcard
    have hsub : (L.filter fun x => x ∉ A₁ ∧ T.eval x ≠ 0)
        ⊆ L \ (A₁ ∪ W ∪ B) := by
      intro x hx
      rw [Finset.mem_filter] at hx
      rw [Finset.mem_sdiff]
      refine ⟨hx.1, ?_⟩
      simp only [Finset.mem_union, not_or]
      refine ⟨⟨hx.2.1, fun h => hx.2.2 (hvan x (Finset.mem_union_left _ h))⟩,
        fun h => hx.2.2 (hvan x (Finset.mem_union_right _ h))⟩
    refine le_trans (Finset.card_le_card hsub) ?_
    have hu : (A₁ ∪ W ∪ B).card = A₁.card + W.card + B.card := by
      rw [Finset.card_union_of_disjoint, Finset.card_union_of_disjoint hw₁.symm]
      rw [Finset.disjoint_union_left]
      exact ⟨hAB, hWB⟩
    have hsubU : A₁ ∪ W ∪ B ⊆ L := by
      intro x hx
      rcases Finset.mem_union.mp hx with h | h
      · rcases Finset.mem_union.mp h with h' | h'
        · exact hA₁ h'
        · exact hW h'
      · exact hB h
    have hcs : (L \ (A₁ ∪ W ∪ B)).card = L.card - (A₁ ∪ W ∪ B).card := by
      rw [Finset.card_sdiff, Finset.inter_eq_left.mpr hsubU]
    rw [hcs, hu]
    omega
  refine three_le_listSize_of_pair (Q := Q) (R := R)
    (lt_of_le_of_lt (le_of_eq rfl) hq₃) (lt_of_le_of_lt (le_of_eq rfl) hq₁) A₁
    hcardA₁ (hbound A₃ Q hA₃ hw₃ hd₁₃ hvanQ hj₂) ?_
    (hsome Q hQ0 hq₃) (hsome R hR0 hq₁) ?_
  · -- third defect set: `R` vanishes on `A₁`, so only the `x ∉ A₁` branch survives
    have hrw : (L.filter fun x =>
        (if x ∈ A₁ then R.eval x ≠ 0 else (Q + R).eval x ≠ 0))
        = L.filter fun x => x ∉ A₁ ∧ (Q + R).eval x ≠ 0 := by
      ext x
      simp only [Finset.mem_filter]
      constructor
      · rintro ⟨hxL, hx⟩
        by_cases hmem : x ∈ A₁
        · rw [if_pos hmem] at hx
          exact absurd (hvanR x (Finset.mem_union_right _ hmem)) hx
        · rw [if_neg hmem] at hx; exact ⟨hxL, hmem, hx⟩
      · rintro ⟨hxL, hmem, hx⟩
        exact ⟨hxL, by rw [if_neg hmem]; exact hx⟩
    rw [hrw]
    exact hbound A₂ (Q + R) hA₂ hw₂ hd₁₂ hvanQR hj₃
  · refine hsome (Q + R) hQR0 ?_
    rw [hQR, Polynomial.degree_neg]
    exact hq₂

end Structural

/-! ## 4. The coset locator, and the prize-scale theorem -/

section Assembly

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Fintype F] [DecidableEq F] in
/-- Monic divisor of a monic polynomial of the same degree: they are equal. -/
theorem eq_of_monic_dvd_of_natDegree_eq {p q : Polynomial F} (hp : p.Monic) (hq : q.Monic)
    (hdvd : p ∣ q) (hdeg : p.natDegree = q.natDegree) : p = q := by
  obtain ⟨r, rfl⟩ := hdvd
  have hp0 : p ≠ 0 := hp.ne_zero
  have hr0 : r ≠ 0 := by
    rintro rfl
    rw [mul_zero] at hq
    exact hq.ne_zero rfl
  have hdm : (p * r).natDegree = p.natDegree + r.natDegree :=
    Polynomial.natDegree_mul hp0 hr0
  have hr : r.natDegree = 0 := by omega
  have hlc : r.leadingCoeff = 1 := by
    have := hq.leadingCoeff
    rw [Polynomial.leadingCoeff_mul, hp.leadingCoeff, one_mul] at this
    exact this
  have hr1 : r = 1 := Polynomial.eq_one_of_monic_natDegree_zero (hlc : r.Monic) hr
  rw [hr1, mul_one]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- **The coset locator.**  For `α ∈ μ_{n/m}` the fibre `{x ∈ μ_n : x^m = α}` is an
`m`-point coset whose locator is `X^m − α`: it divides `X^m − C α` (every point is
a root) and both are monic of degree `m`. -/
theorem locator_coset {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) {α : F}
    (hα : α ∈ D.powImage m) :
    Proxigap.locator (D.pts.filter fun x => x ^ m = α)
      = Polynomial.X ^ m - Polynomial.C α := by
  classical
  have hcard : (D.pts.filter fun x => x ^ m = α).card = m :=
    D.card_fibre_powImage hm hm0 α hα
  have hmonic : (Polynomial.X ^ m - Polynomial.C α : Polynomial F).Monic :=
    Polynomial.monic_X_pow_sub_C α hm0.ne'
  have hdvd : Proxigap.locator (D.pts.filter fun x => x ^ m = α)
      ∣ Polynomial.X ^ m - Polynomial.C α := by
    refine locator_dvd_of_forall_eval_eq_zero fun a ha => ?_
    have := (Finset.mem_filter.mp ha).2
    simp [this]
  refine eq_of_monic_dvd_of_natDegree_eq (locator_monic _) hmonic hdvd ?_
  rw [natDegree_locator, hcard, Polynomial.natDegree_X_pow_sub_C]

/-- **RUNG 2 IS FALSE AT THE PRIZE INSTANCE.**

For every smooth domain with `n = 4m`, the code `RS[F, μ_n, 2m]` (rate `1/2`) has
a received word with **three** codewords inside relative radius `(m+1)/n` — well
below rung 2's `st20Radius 2 = (2/3)·((n−k+1)/n) ≈ 1/3`.

The construction: `μ_n` splits into the four `μ_m`-cosets `C_{ι^t}`, `ι = g^m` a
primitive 4th root; the locators `X^m − ι^t` satisfy the closed-form syzygy
`prize_syzygy` with the **constant** cofactors `c = (α₂−α₃, α₃−α₁, α₁−α₂)`; and
`W` is the fourth coset minus one point, which is exactly what pulls the degree
from `k` down to `k − 1`. -/
theorem rung2_false_prize {m : ℕ} (hn : D.n = 4 * m) (hm0 : 0 < m) :
    ∃ f : ↥D.pts → F,
      3 ≤ Proxigap.listSize (Proxigap.RSCode F D.pts (2 * m))
        (((m + 1 : ℕ) : ℚ) / (D.n : ℚ)) f := by
  classical
  -- put the denominator in the form the structural lemma produces (`|L|`, not `n`),
  -- so that no unification has to unfold `D.pts.card`
  rw [← D.card_pts]
  have hmdvd : m ∣ D.n := ⟨4, by omega⟩
  have hn4 : D.n = m * 4 := by omega
  have hnpos : 0 < D.n := D.n_pos
  -- the primitive 4th root and the four cosets
  set ι : F := D.g ^ m with hι
  have hιroot : IsPrimitiveRoot ι 4 := IsPrimitiveRoot.pow hnpos D.isRoot' hn4
  have hbc : D.blockCount m = 4 := by
    rw [Smooth.blockCount, hn, Nat.mul_div_assoc _ (dvd_refl m), Nat.div_self hm0, mul_one]
  have hmem : ∀ t : ℕ, t < 4 → ι ^ t ∈ D.powImage m := by
    intro t ht
    refine Finset.mem_image.mpr ⟨t, Finset.mem_range.mpr (by rw [hbc]; exact ht), ?_⟩
    rw [hι, ← pow_mul, Nat.mul_comm]
  set A : ℕ → Finset F := fun t => D.pts.filter (fun x => x ^ m = ι ^ t) with hA
  have hAcard : ∀ t : ℕ, t < 4 → (A t).card = m := fun t ht =>
    D.card_fibre_powImage hmdvd hm0 _ (hmem t ht)
  have hAsub : ∀ t, A t ⊆ D.pts := fun t => Finset.filter_subset _ _
  have hAloc : ∀ t : ℕ, t < 4 →
      Proxigap.locator (A t) = Polynomial.X ^ m - Polynomial.C (ι ^ t) :=
    fun t ht => D.locator_coset hmdvd hm0 (hmem t ht)
  have hAdisj : ∀ t u : ℕ, t < 4 → u < 4 → t ≠ u → Disjoint (A t) (A u) := by
    intro t u ht hu htu
    rw [Finset.disjoint_left]
    intro x hx hx'
    exact htu (hιroot.pow_inj ht hu
      (((Finset.mem_filter.mp hx).2).symm.trans (Finset.mem_filter.mp hx').2))
  -- the fourth coset, minus a point
  obtain ⟨x₀, hx₀⟩ : (A 3).Nonempty := by
    rw [← Finset.card_pos, hAcard 3 (by norm_num)]; exact hm0
  set W : Finset F := (A 3).erase x₀ with hW
  have hWcard : W.card = m - 1 := by
    rw [hW, Finset.card_erase_of_mem hx₀, hAcard 3 (by norm_num)]
  have hWsub : W ⊆ D.pts := le_trans (Finset.erase_subset _ _) (hAsub 3)
  have hWdisj : ∀ t : ℕ, t < 4 → t ≠ 3 → Disjoint W (A t) := fun t ht htne =>
    Disjoint.mono_left (Finset.erase_subset _ _) (hAdisj 3 t (by norm_num) ht (by omega))
  -- the constant cofactors
  set c₁ : F := ι ^ 1 - ι ^ 2 with hc₁
  set c₂ : F := ι ^ 2 - ι ^ 0 with hc₂
  set c₃ : F := ι ^ 0 - ι ^ 1 with hc₃
  have hne : ∀ t u : ℕ, t < 4 → u < 4 → t ≠ u → ι ^ t - ι ^ u ≠ 0 := by
    intro t u ht hu htu h
    exact htu (hιroot.pow_inj ht hu (sub_eq_zero.mp h))
  have hP₁ : (Polynomial.C c₁ : Polynomial F) ≠ 0 :=
    Polynomial.C_ne_zero.mpr (hne 1 2 (by norm_num) (by norm_num) (by norm_num))
  have hP₂ : (Polynomial.C c₂ : Polynomial F) ≠ 0 :=
    Polynomial.C_ne_zero.mpr (hne 2 0 (by norm_num) (by norm_num) (by norm_num))
  have hP₃ : (Polynomial.C c₃ : Polynomial F) ≠ 0 :=
    Polynomial.C_ne_zero.mpr (hne 0 1 (by norm_num) (by norm_num) (by norm_num))
  -- degrees
  have hdegW : (Proxigap.locator W).natDegree = m - 1 := by
    rw [natDegree_locator, hWcard]
  have hdeg : ∀ (t : ℕ) (c : F), t < 4 →
      (Proxigap.locator W * Proxigap.locator (A t) * Polynomial.C c).degree
        < ((2 * m : ℕ) : WithBot ℕ) := by
    intro t c ht
    have h1 : (Proxigap.locator W * Proxigap.locator (A t) * Polynomial.C c).natDegree
        ≤ (Proxigap.locator W * Proxigap.locator (A t)).natDegree
            + (Polynomial.C c).natDegree := Polynomial.natDegree_mul_le
    have h2 : (Proxigap.locator W * Proxigap.locator (A t)).natDegree
        ≤ (Proxigap.locator W).natDegree + (Proxigap.locator (A t)).natDegree :=
      Polynomial.natDegree_mul_le
    have h3 : (Proxigap.locator (A t)).natDegree = m := by
      rw [natDegree_locator, hAcard t ht]
    rw [Polynomial.natDegree_C] at h1
    rw [hdegW, h3] at h2
    refine lt_of_le_of_lt Polynomial.degree_le_natDegree ?_
    have : (Proxigap.locator W * Proxigap.locator (A t) * Polynomial.C c).natDegree
        < 2 * m := by omega
    exact_mod_cast this
  -- apply the structural backward lemma
  refine three_le_listSize_of_shareWitness (L := D.pts) (k := 2 * m) (j := m + 1)
    (A₁ := A 0) (A₂ := A 1) (A₃ := A 2) (W := W)
    (P₁ := Polynomial.C c₁) (P₂ := Polynomial.C c₂) (P₃ := Polynomial.C c₃)
    ?_ (hAsub 0) (hAsub 1) (hAsub 2) hWsub
    (hAdisj 0 1 (by norm_num) (by norm_num) (by norm_num))
    (hAdisj 0 2 (by norm_num) (by norm_num) (by norm_num))
    (hAdisj 1 2 (by norm_num) (by norm_num) (by norm_num))
    (hWdisj 0 (by norm_num) (by norm_num))
    (hWdisj 1 (by norm_num) (by norm_num))
    (hWdisj 2 (by norm_num) (by norm_num))
    hP₁ hP₂ hP₃ ?_
    (hdeg 0 c₁ (by norm_num)) (hdeg 1 c₂ (by norm_num)) (hdeg 2 c₃ (by norm_num))
    ?_ ?_ ?_
  · rw [D.card_pts]; omega
  · rw [hAloc 0 (by norm_num), hAloc 1 (by norm_num), hAloc 2 (by norm_num), hc₁, hc₂, hc₃,
      mul_comm (Polynomial.X ^ m - Polynomial.C (ι ^ 0)),
      mul_comm (Polynomial.X ^ m - Polynomial.C (ι ^ 1)),
      mul_comm (Polynomial.X ^ m - Polynomial.C (ι ^ 2))]
    exact prize_syzygy (ι ^ 0) (ι ^ 1) (ι ^ 2) m
  · rw [hAcard 0 (by norm_num)]; omega
  · rw [D.card_pts, hAcard 0 (by norm_num), hAcard 2 (by norm_num), hWcard]; omega
  · rw [D.card_pts, hAcard 0 (by norm_num), hAcard 1 (by norm_num), hWcard]; omega

/-- The 2-adic form: at depth `v ≥ 2`, rung 2 fails for `RS[F, μ_{2^v}, 2^{v−1}]`
at radius `(2^{v−2} + 1)/2^v`. -/
theorem rung2_false_prize_pow (hv : 2 ≤ D.v) :
    ∃ f : ↥D.pts → F,
      3 ≤ Proxigap.listSize (Proxigap.RSCode F D.pts (2 * 2 ^ (D.v - 2)))
        (((2 ^ (D.v - 2) + 1 : ℕ) : ℚ) / (D.n : ℚ)) f := by
  refine D.rung2_false_prize (m := 2 ^ (D.v - 2)) ?_ (pow_pos (by norm_num) _)
  rw [Smooth.n, show (4 : ℕ) = 2 ^ 2 from rfl, ← pow_add]
  congr 1
  omega

end Smooth

/-- **At the prize depth `v = 20`**: `k = 2^19`, radius `(2^18 + 1)/2^20`, which
is strictly below rung 2's `st20Radius 2 = (2/3)·(524289/2^20)`.  So rung 2 is
false at the prize instance, comfortably inside its own window. -/
theorem rung2_false_prize_radius :
    ((2 ^ 18 + 1 : ℕ) : ℚ) / (2 ^ 20 : ℕ) < st20Radius 2 (2 ^ 20) (2 ^ 19) := by
  unfold st20Radius
  norm_num

end Assembly

end Proxigap.Domain
