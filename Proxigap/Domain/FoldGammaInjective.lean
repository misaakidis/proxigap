/-
# Proxigap.Domain.FoldGammaInjective — R266's pencil-degeneracy theorem, machine-checked

`Fold.lean` builds the FRI round map as a *pencil*

```text
        foldγ f  =  foldE f  +  γ · foldO f ,
        foldE f (x²) = (f(x) + f(−x)) / 2 ,   foldO f (x²) = (f(x) − f(−x)) / (2x)
```

(`Smooth.foldGamma`).  At `γ = 0` the map forgets which member of the antipodal
pair `{x, −x}` carried which value — the crystal's *erased register*.  R266
asked whether that erasure is a feature of the family or of one member, and
answered it with two lines of algebra.  This module is that argument, checked.

## The statement

A **configuration** is a `t`-subset `A ⊆ μ_n`, read as its indicator word
`1_A : μ_n → F` (`Smooth.indic`).  The theorem:

```text
        γ ≠ 0 ,  |A| = |B| ,  foldγ 1_A = foldγ 1_B   ⟹   A = B
```

(`Smooth.eq_of_foldGamma_indic_eq`), hence the fold-collision census across the
pencil — `N_fold(γ) = #{pairs of distinct t-subsets A, B with
foldγ 1_A = foldγ 1_B}` — is **identically zero off the symmetry point**
(`Smooth.foldCollisionSet_eq_empty`, `Smooth.foldCollisionSet_ncard_eq_zero`),
and the hypothesis `γ ≠ 0` is **not removable**: at `γ = 0` the antipodal pair
`{x}`, `{−x}` is an explicit collision (`Smooth.foldGamma_zero_indic_singleton`),
so the census is a point mass at the symmetry-fixed member of the pencil.

There is **no `n`- and no `t`-dependence**: the hypotheses are `1 ≤ D.v` (which
supplies `2 ≠ 0` via `two_ne_zero'`, the "`p` odd" of the paper statement) and
`0 ∉ μ_n` (`Smooth.ne_zero_of_mem`, structural), and nothing else.

## The mechanism, in one line

Evaluating `foldγ f = foldγ g` at `y = x²` and clearing `2x ≠ 0` gives the
**antipodal relation**

```text
        δ(x)·(x + γ)  +  δ(−x)·(x − γ)  =  0 ,        δ := f − g
```

(`foldGamma_eq_antipodal_relation`).  For `δ = 1_A − 1_B` the coefficients are
*ternary*, `δ(x) ∈ {−1, 0, +1}` (`indic_sub_mem_ternary`), and the six sign
patterns of a nonzero `δ(x)` against `δ(−x)` resolve into exactly three
outcomes: `2x = 0`, `2γ = 0`, or `x = −γ` (`ternary_antipodal_eq_neg`).  With
`γ ≠ 0`, `x ≠ 0` and `2 ≠ 0` only the last survives, so **at most one
coefficient of `δ` is nonzero** (`indic_sub_support_subsingleton`).  A
difference of two *distinct equal-size* subsets has at least two — one `+1` on
`A \ B` and one `−1` on `B \ A` — and the theorem closes.

The case analysis replaces the paper proof's division by `x − γ`: the `x = γ`
branch, where the paper reads off `2γ·δ(γ) = 0` separately, is not a special
case here at all but the `δ(−x) = 0` row of the same six, so the argument is
uniform and division-free.

## Fence (R266, in force verbatim)

**This is a statement about configuration differences only** — ternary words with
at least two nonzero coefficients — and it **may not be quoted as a statement
about `foldGamma` on words**, where `dim ker = n/2` at *every* `γ` (R253/R266,
measured at all 97 `γ` at `n = 16`, `p = 97`).  The two domains give opposite
answers and must never be merged into one sentence.  It says **nothing about MCA
or the proximity gap**, which quantify over arbitrary word pairs on the ambient
row (`Fold.card_both_le_card_agr_foldGamma`, `MCA.LINEKERNEL.ONLY.ROUTE`).
Formalizing it adds **durability, not bits**: `BIT-GAIN 0.0000`, no route minted,
`A0` untouched.
-/
import Proxigap.Domain.Fold

namespace Proxigap.Domain

open Finset

/-! ## 0. Two set-level facts about equal-size subsets -/

/-- Equal-size subsets have equal-size differences. -/
theorem card_sdiff_eq_card_sdiff_of_card_eq {α : Type*} [DecidableEq α]
    {A B : Finset α} (hcard : A.card = B.card) : (A \ B).card = (B \ A).card := by
  have h1 : (A ∩ B).card + (A \ B).card = A.card := Finset.card_inter_add_card_sdiff A B
  have h2 : (B ∩ A).card + (B \ A).card = B.card := Finset.card_inter_add_card_sdiff B A
  rw [Finset.inter_comm B A] at h2
  omega

/-- **Two nonzero coefficients.**  Distinct subsets of the same size differ in
*both* directions: `A \ B` and `B \ A` are each nonempty.  This is the second
half of R266's argument — the half that the ternary support bound is measured
against. -/
theorem sdiff_nonempty_and_of_ne_of_card_eq {α : Type*} [DecidableEq α]
    {A B : Finset α} (hcard : A.card = B.card) (hAB : A ≠ B) :
    (A \ B).Nonempty ∧ (B \ A).Nonempty := by
  have hc := card_sdiff_eq_card_sdiff_of_card_eq hcard
  rcases Finset.eq_empty_or_nonempty (A \ B) with he | hne
  · refine absurd (Finset.Subset.antisymm ?_ ?_) hAB
    · exact Finset.sdiff_eq_empty_iff_subset.mp he
    · refine Finset.sdiff_eq_empty_iff_subset.mp (Finset.card_eq_zero.mp ?_)
      rw [← hc, he, Finset.card_empty]
  · refine ⟨hne, ?_⟩
    rw [← Finset.card_pos, ← hc, Finset.card_pos]
    exact hne

/-! ## 1. The algebraic heart — six ternary patterns, three outcomes -/

/-- **The algebraic heart of R266.**  A ternary pair `(s, t)` with `s ≠ 0`
satisfying `s·(X + γ) + t·(X − γ) = 0` forces `X = −γ`, provided `2 ≠ 0`,
`X ≠ 0` and `γ ≠ 0`.

The six sign patterns give exactly three outcomes: `(±1, ∓1)` gives `2γ = 0`,
`(±1, ±1)` gives `2X = 0`, and `(±1, 0)` gives `X = −γ`.  The first two are
excluded by hypothesis.  No division occurs. -/
theorem ternary_antipodal_eq_neg {F : Type*} [Field F] {s t X γ : F}
    (h2 : (2 : F) ≠ 0) (hs : s = 1 ∨ s = 0 ∨ s = -1) (ht : t = 1 ∨ t = 0 ∨ t = -1)
    (hs0 : s ≠ 0) (hX : X ≠ 0) (hγ : γ ≠ 0)
    (heq : s * (X + γ) + t * (X - γ) = 0) : X = -γ := by
  have hX2 : (2 : F) * X ≠ 0 := mul_ne_zero h2 hX
  have hγ2 : (2 : F) * γ ≠ 0 := mul_ne_zero h2 hγ
  rcases hs with hs | hs | hs <;> rcases ht with ht | ht | ht <;> subst hs <;> subst ht
  -- (s, t) = (1, 1): `2X = 0`
  · exact absurd (by linear_combination heq : (2 : F) * X = 0) hX2
  -- (s, t) = (1, 0): the surviving row
  · linear_combination heq
  -- (s, t) = (1, −1): `2γ = 0`
  · exact absurd (by linear_combination heq : (2 : F) * γ = 0) hγ2
  -- s = 0 is excluded by hypothesis
  · exact absurd rfl hs0
  · exact absurd rfl hs0
  · exact absurd rfl hs0
  -- (s, t) = (−1, 1): `2γ = 0`
  · exact absurd (by linear_combination -heq : (2 : F) * γ = 0) hγ2
  -- (s, t) = (−1, 0): the surviving row
  · linear_combination -heq
  -- (s, t) = (−1, −1): `2X = 0`
  · exact absurd (by linear_combination -heq : (2 : F) * X = 0) hX2

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 2. Configurations as indicator words -/

/-- **The indicator word of a configuration** `A ⊆ μ_n`: `1_A(x) = 1` if
`x ∈ A` and `0` otherwise.  A configuration in R266's sense is a `t`-subset,
and `t` never enters any proof below. -/
def indic (A : Finset ↥D.pts) : ↥D.pts → F := fun x => if x ∈ A then 1 else 0

@[simp] theorem indic_apply (A : Finset ↥D.pts) (x : ↥D.pts) :
    D.indic A x = if x ∈ A then 1 else 0 := rfl

theorem indic_of_mem {A : Finset ↥D.pts} {x : ↥D.pts} (hx : x ∈ A) :
    D.indic A x = 1 := if_pos hx

theorem indic_of_not_mem {A : Finset ↥D.pts} {x : ↥D.pts} (hx : x ∉ A) :
    D.indic A x = 0 := if_neg hx

/-- **The difference of two configuration indicators is ternary**: every
coefficient of `δ = 1_A − 1_B` lies in `{1, 0, −1}`. -/
theorem indic_sub_mem_ternary (A B : Finset ↥D.pts) (x : ↥D.pts) :
    D.indic A x - D.indic B x = 1 ∨ D.indic A x - D.indic B x = 0 ∨
      D.indic A x - D.indic B x = -1 := by
  simp only [indic_apply]
  by_cases hA : x ∈ A <;> by_cases hB : x ∈ B <;> simp [hA, hB]

/-! ## 3. The antipodal relation -/

/-- **The pointwise content of a `γ`-fold collision.**  If `foldγ f = foldγ g`
then at every domain point `x`, with `δ = f − g`,

```text
        δ(x)·(x + γ)  +  δ(−x)·(x − γ)  =  0 .
```

This is `foldγ f = foldγ g` read at `y = x²` and multiplied through by `2x`,
which is invertible because `2 ≠ 0` (`two_ne_zero'`, from depth `≥ 1`) and
`x ≠ 0` (`ne_zero_of_mem`, because `0 ∉ μ_n`). -/
theorem foldGamma_eq_antipodal_relation (hv : 1 ≤ D.v) (γ : F) {f g : ↥D.pts → F}
    (h : D.foldGamma hv γ f = D.foldGamma hv γ g) (x : ↥D.pts) :
    (f x - g x) * ((x : F) + γ)
      + (f (D.negPt hv x) - g (D.negPt hv x)) * ((x : F) - γ) = 0 := by
  have h2 : (2 : F) ≠ 0 := D.two_ne_zero' hv
  have hx0 : (x : F) ≠ 0 := D.ne_zero_of_mem x.2
  have hsq : (x : F) ^ 2 = ((D.sqPt hv x : ↥(D.powImage 2)) : F) := by simp
  have hy := congrFun h (D.sqPt hv x)
  simp only [foldGamma, D.foldE_eq hv f hsq, D.foldE_eq hv g hsq,
    D.foldO_eq hv f hsq, D.foldO_eq hv g hsq] at hy
  -- clear the denominators once, as an identity, and read off the relation
  have key : ∀ a b : F,
      ((a + b) / 2 + γ * ((a - b) / (2 * (x : F)))) * (2 * (x : F))
        = a * ((x : F) + γ) + b * ((x : F) - γ) := by
    intro a b
    field_simp
    ring
  have hmul := congrArg (fun z : F => z * (2 * (x : F))) hy
  simp only [key] at hmul
  linear_combination hmul

/-! ## 4. At most one nonzero coefficient -/

/-- **The support of a colliding configuration difference sits at `−γ`.**  If
`foldγ 1_A = foldγ 1_B` with `γ ≠ 0` and `1_A`, `1_B` differ at `x`, then
`x = −γ` in `F`.

This is where the ternary structure is consumed: `δ(−x)` may be any of the
three values, and each of the six resulting patterns is settled by
`ternary_antipodal_eq_neg`. -/
theorem coe_eq_neg_of_indic_ne (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0)
    {A B : Finset ↥D.pts}
    (h : D.foldGamma hv γ (D.indic A) = D.foldGamma hv γ (D.indic B))
    {x : ↥D.pts} (hx : D.indic A x ≠ D.indic B x) : (x : F) = -γ :=
  ternary_antipodal_eq_neg (D.two_ne_zero' hv) (D.indic_sub_mem_ternary A B x)
    (D.indic_sub_mem_ternary A B (D.negPt hv x)) (sub_ne_zero_of_ne hx)
    (D.ne_zero_of_mem x.2) hγ (D.foldGamma_eq_antipodal_relation hv γ h x)

/-- **At most one coefficient of a colliding configuration difference is
nonzero.**  Any two points where `1_A` and `1_B` differ coincide, because both
are pinned to `−γ`. -/
theorem indic_sub_support_subsingleton (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0)
    {A B : Finset ↥D.pts}
    (h : D.foldGamma hv γ (D.indic A) = D.foldGamma hv γ (D.indic B))
    {x x' : ↥D.pts} (hx : D.indic A x ≠ D.indic B x)
    (hx' : D.indic A x' ≠ D.indic B x') : x = x' :=
  Subtype.ext <| by
    rw [D.coe_eq_neg_of_indic_ne hv hγ h hx, D.coe_eq_neg_of_indic_ne hv hγ h hx']

/-! ## 5. THE THEOREM -/

/-- **R266's pencil-degeneracy theorem.**  *For every `γ ≠ 0`, `foldγ` is
injective on configurations.*

Precisely: two subsets of `μ_n` of the same size whose indicator words have the
same `γ`-fold are equal.  Hypotheses: depth `≥ 1` (equivalently `char F ≠ 2`,
the paper's "`p` odd") and `γ ≠ 0`; `0 ∉ μ_n` is structural.  **No `n`- and no
`t`-dependence.**

The proof is R266's, verbatim.  A collision gives a ternary difference
`δ = 1_A − 1_B` obeying `δ(x)(x+γ) + δ(−x)(x−γ) = 0` at every antipodal pair
(`foldGamma_eq_antipodal_relation`); ternary coefficients admit only `x = −γ`
(`ternary_antipodal_eq_neg`), so `δ` has at most one nonzero coefficient
(`indic_sub_support_subsingleton`); but distinct equal-size subsets differ in at
least two places (`sdiff_nonempty_and_of_ne_of_card_eq`). -/
theorem eq_of_foldGamma_indic_eq (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0)
    {A B : Finset ↥D.pts} (hcard : A.card = B.card)
    (h : D.foldGamma hv γ (D.indic A) = D.foldGamma hv γ (D.indic B)) : A = B := by
  by_contra hAB
  obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := sdiff_nonempty_and_of_ne_of_card_eq hcard hAB
  rw [Finset.mem_sdiff] at ha hb
  have hda : D.indic A a ≠ D.indic B a := by
    rw [D.indic_of_mem ha.1, D.indic_of_not_mem ha.2]; exact one_ne_zero
  have hdb : D.indic A b ≠ D.indic B b := by
    rw [D.indic_of_not_mem hb.2, D.indic_of_mem hb.1]; exact zero_ne_one
  exact hb.2 (D.indic_sub_support_subsingleton hv hγ h hda hdb ▸ ha.1)

/-- **The theorem as an injectivity statement** on the `t`-subsets, for every
`t` — the form R266 states it in. -/
theorem foldGamma_indic_injOn (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0) (t : ℕ) :
    Set.InjOn (fun A : Finset ↥D.pts => D.foldGamma hv γ (D.indic A))
      {A : Finset ↥D.pts | A.card = t} := fun _ hA _ hB h =>
  D.eq_of_foldGamma_indic_eq hv hγ (hA.trans hB.symm) h

/-! ## 6. The fold-collision census across the pencil -/

/-- **The fold-collision census `N_fold(γ)`** of R266 item b: the pairs of
distinct `t`-subsets that the `γ`-fold merges. -/
def foldCollisionSet (hv : 1 ≤ D.v) (γ : F) (t : ℕ) :
    Set (Finset ↥D.pts × Finset ↥D.pts) :=
  {P | P.1.card = t ∧ P.2.card = t ∧ P.1 ≠ P.2 ∧
        D.foldGamma hv γ (D.indic P.1) = D.foldGamma hv γ (D.indic P.2)}

/-- **`N_fold(γ) = 0` for every `γ ≠ 0`, at every `t`.** -/
theorem foldCollisionSet_eq_empty (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0) (t : ℕ) :
    D.foldCollisionSet hv γ t = ∅ := by
  ext P
  simp only [foldCollisionSet, Set.mem_setOf_eq, Set.mem_empty_iff_false, iff_false,
    not_and]
  intro h1 h2 hne h
  exact hne (D.eq_of_foldGamma_indic_eq hv hγ (h1.trans h2.symm) h)

/-- **The census literally counts zero.** -/
theorem foldCollisionSet_ncard_eq_zero (hv : 1 ≤ D.v) {γ : F} (hγ : γ ≠ 0) (t : ℕ) :
    (D.foldCollisionSet hv γ t).ncard = 0 := by
  rw [D.foldCollisionSet_eq_empty hv hγ t, Set.ncard_empty]

/-! ## 7. Sharpness: the symmetry-fixed member is different -/

/-- The negation involution, as an equation-flipping lemma. -/
theorem negPt_eq_iff (hv : 1 ≤ D.v) (x y : ↥D.pts) :
    D.negPt hv x = y ↔ x = D.negPt hv y := by
  constructor
  · rintro rfl; rw [D.negPt_negPt hv]
  · rintro rfl; rw [D.negPt_negPt hv]

/-- **`γ ≠ 0` is not removable.**  At the symmetry-fixed member `γ = 0` the two
singleton configurations `{x}` and `{−x}` — distinct, both of size `1` — have
the *same* fold.  This is the erased which-member bit, and it is the reason
`N_fold(0) ≠ 0` while `N_fold(γ) = 0` everywhere else: the census is a **point
mass at `γ = 0`**, not a curve. -/
theorem foldGamma_zero_indic_singleton (hv : 1 ≤ D.v) (x : ↥D.pts) :
    D.foldGamma hv 0 (D.indic {x}) = D.foldGamma hv 0 (D.indic {D.negPt hv x}) := by
  funext y
  simp only [foldGamma, zero_mul, add_zero]
  rw [D.foldE_eq hv _ (D.rep_sq hv y), D.foldE_eq hv _ (D.rep_sq hv y)]
  have h1 : D.negPt hv (D.rep hv y) = x ↔ D.rep hv y = D.negPt hv x :=
    D.negPt_eq_iff hv (D.rep hv y) x
  have h2 : D.negPt hv (D.rep hv y) = D.negPt hv x ↔ D.rep hv y = x := by
    rw [D.negPt_eq_iff hv, D.negPt_negPt hv]
  simp only [indic_apply, Finset.mem_singleton, h1, h2]
  ring

/-- **The census at the symmetry point is nonempty**, for every domain of depth
`≥ 1` — the companion to `foldCollisionSet_eq_empty`. -/
theorem foldCollisionSet_zero_nonempty (hv : 1 ≤ D.v) (x : ↥D.pts) :
    ({x}, {D.negPt hv x}) ∈ D.foldCollisionSet hv 0 1 := by
  refine ⟨Finset.card_singleton x, Finset.card_singleton _, ?_,
    D.foldGamma_zero_indic_singleton hv x⟩
  simp only [ne_eq, Finset.singleton_inj]
  exact fun hx => D.negPt_ne hv x hx.symm

end Smooth

end Proxigap.Domain
