/-
TerminalLean.Basic: agreement primitives and the one-γ-per-set lemma.

The prize ([ABF26], ePrint 2026/680) measures everything through *exact
agreement on a set* `S` of coordinates: `Δ_S(f, C) = 0` (Definition 2.3
specialised to distance zero) and its pair version `Δ_S((f₁,f₂), C^{≡2}) = 0`.
Round R331 works grid-natively: thresholds are integer agreement counts
`s = (1-δ)·n`, legitimate because distances are multiples of `1/n`
([ABF26] Remark 4.2) so every ε-quantity is a step function of δ.

This module proves the terminal chain's first lemma (331-A1, verified against
Definition 4.3 in round R332): on a fixed line, **each witness set names at
most one bad γ**, because two combos agreeing on the same `S` force the pair
itself to agree on `S` — the "mutual" clause then deletes exactly that case.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Tactic
import Mathlib.Data.Set.Card
import Mathlib.Algebra.Module.Submodule.Basic

namespace TerminalLean

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α]
variable {F : Type*} [Field F]

/-! ### Fractional distance (Definition 2.3 of [ABF26]) — for the dictionary -/

/-- `Δ_T(f, g)`: the fraction of points of `T` where `f` and `g` differ. -/
def relDistOn (T : Finset ι) (f g : ι → α) : ℚ :=
  ((T.filter fun i => f i ≠ g i).card : ℚ) / (T.card : ℚ)

/-- `Δ(f, g)`. -/
def relDist (f g : ι → α) : ℚ := relDistOn univ f g

/-- The grid threshold: the integer agreement count `⌈(1-δ)·n⌉₊` equivalent
to the paper's `|S| ≥ (1-δ)·n`.  All challenge quantities are step functions
of `δ` through this value ([ABF26] Remark 4.2; R331 §0, R332 §4). -/
def gridThreshold (ι : Type*) [Fintype ι] (δ : ℚ) : ℕ :=
  ⌈(1 - δ) * (Fintype.card ι : ℚ)⌉₊

/-! ### Agreement (the `Δ_S(·,·) = 0` predicates) -/

/-- The agreement set of `f` and `g`. -/
def agreeSet (f g : ι → α) : Finset ι := univ.filter fun i => f i = g i

/-- `Δ_S(f, C) = 0`: `f` agrees with some codeword of `C` everywhere on `S`. -/
def AgreesOn (C : Set (ι → α)) (S : Finset ι) (f : ι → α) : Prop :=
  ∃ c ∈ C, ∀ i ∈ S, f i = c i

/-- `Δ_S((f₁, f₂), C^{≡2}) = 0`: both rows agree with codewords on `S`.
(For the 2-interleaved code the rows' codewords may be chosen independently,
so joint agreement on `S` is exactly row-wise agreement on `S`.) -/
def PairAgreesOn (C : Set (ι → α)) (S : Finset ι) (f₁ f₂ : ι → α) : Prop :=
  AgreesOn C S f₁ ∧ AgreesOn C S f₂

/-! ### The window-matrix strata (R331-A)

For a pair `(f₁, f₂)` and a set `S` with `|S| > k`, the `2 × (|S|-k)` window
matrix `M_S` of restriction syndromes has:
rank 0 ⟺ the pair agrees on `S` (the *correlated* stratum, which the mutual
clause of Definition 4.3 deletes); rank ≤ 1 ⟺ some member of the pencil
agrees on `S`.  We take these characterisations as the definitions — no
quotient construction is needed. -/

/-- Rank-0 stratum at `S`: the correlated case. -/
def RankZeroAt (C : Set (ι → α)) (S : Finset ι) (f₁ f₂ : ι → α) : Prop :=
  PairAgreesOn C S f₁ f₂

/-- Rank-≤1 stratum at `S`: some nonzero member of the projective pencil
`{a•f₁ + b•f₂}` agrees with a codeword on all of `S`. -/
def RankLeOneAt (C : Set (ι → F)) (S : Finset ι) (f₁ f₂ : ι → F) : Prop :=
  ∃ a b : F, ¬(a = 0 ∧ b = 0) ∧ AgreesOn C S (a • f₁ + b • f₂)

/-! ### The one-γ-per-set lemma (331-A1, the terminal chain's base) -/

omit [Fintype ι] [DecidableEq ι] in
/-- **331-A1, core step.** If two *distinct* members `f₁ + γ•f₂`, `f₁ + γ'•f₂`
of a line both agree with codewords of a *linear* code on the same set `S`,
then the pair `(f₁, f₂)` itself agrees on `S` — i.e. `S` is in the rank-0
(correlated) stratum.  Four lines of linear algebra, done pointwise. -/
theorem pairAgreesOn_of_two_combos {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} {γ γ' : F}
    (h : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    (h' : AgreesOn (C : Set (ι → F)) S (f₁ + γ' • f₂))
    (hne : γ ≠ γ') :
    PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  obtain ⟨c, hc, hfc⟩ := h
  obtain ⟨c', hc', hfc'⟩ := h'
  have hcC : c ∈ C := hc
  have hc'C : c' ∈ C := hc'
  have hd : γ - γ' ≠ 0 := sub_ne_zero.mpr hne
  set c₂ : ι → F := (γ - γ')⁻¹ • (c - c') with hc₂def
  have hc₂ : c₂ ∈ C := C.smul_mem _ (sub_mem hcC hc'C)
  have hf₂ : ∀ i ∈ S, f₂ i = c₂ i := by
    intro i hi
    have h1 := hfc i hi
    have h2 := hfc' i hi
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h1 h2
    have hsub : c i - c' i = (γ - γ') * f₂ i := by linear_combination h2 - h1
    rw [hc₂def]
    simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
    rw [hsub, inv_mul_cancel_left₀ hd]
  refine ⟨⟨c - γ • c₂, sub_mem hcC (C.smul_mem _ hc₂), fun i hi => ?_⟩, ⟨c₂, hc₂, hf₂⟩⟩
  have h1 := hfc i hi
  have hf2i := hf₂ i hi
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h1
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  linear_combination h1 - γ * hf2i

omit [Fintype ι] [DecidableEq ι] in
/-- **331-A1.** On a fixed line over a linear code, a set `S` on which the
pair does *not* jointly agree witnesses at most one `γ`: distinct members of
the line cannot both agree on `S`.  (This is what makes Definition 4.3 count
*values*, never sets — verified against [ABF26] Lemma C.1 in round R332.) -/
theorem badGamma_unique {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} {γ γ' : F}
    (h : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    (h' : AgreesOn (C : Set (ι → F)) S (f₁ + γ' • f₂))
    (hpair : ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂) : γ = γ' := by
  by_contra hne
  exact hpair (pairAgreesOn_of_two_combos h h' hne)

/-! ### The dictionary: fractional radii ⟷ grid thresholds

The bridge that makes the grid-native library faithful to the paper's
`δ`-forms.  `gridThreshold` converts exactly ([ABF26] Remark 4.2; R332 §4). -/

omit [DecidableEq ι] in
theorem card_agreeSet_add_card_ne (f g : ι → α) :
    (agreeSet f g).card + (univ.filter fun i => f i ≠ g i).card = Fintype.card ι := by
  simpa [agreeSet, ne_eq] using
    Finset.card_filter_add_card_filter_not (s := (univ : Finset ι))
      (p := fun i => f i = g i)

omit [DecidableEq ι] in
/-- The paper's set-size clause `|S| ≥ (1-δ)·n` is exactly the grid clause
`gridThreshold δ ≤ |S|`. -/
theorem gridThreshold_le_iff {δ : ℚ} {m : ℕ} :
    gridThreshold ι δ ≤ m ↔ (1 - δ) * (Fintype.card ι : ℚ) ≤ (m : ℚ) := by
  rw [gridThreshold]; exact Nat.ceil_le

omit [DecidableEq ι] in
/-- The paper's distance clause `Δ(f,g) ≤ δ` is exactly the grid clause
`gridThreshold δ ≤ |agreeSet f g|` (for `δ ≥ 0`). -/
theorem relDist_le_iff {f g : ι → α} {δ : ℚ} (hδ : 0 ≤ δ) :
    relDist f g ≤ δ ↔ gridThreshold ι δ ≤ (agreeSet f g).card := by
  have hsum := card_agreeSet_add_card_ne f g
  rw [relDist, relDistOn, Finset.card_univ, gridThreshold_le_iff]
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · have h0 : (agreeSet f g).card = 0 := by omega
    have hne0 : (univ.filter fun i => f i ≠ g i).card = 0 := by omega
    rw [hn, hne0, h0]
    simp [hδ]
  · have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    have hcast : ((agreeSet f g).card : ℚ) +
        ((univ.filter fun i => f i ≠ g i).card : ℚ) = (Fintype.card ι : ℚ) := by
      exact_mod_cast hsum
    rw [div_le_iff₀ hn', sub_mul, one_mul]
    constructor <;> intro h <;> linarith

end TerminalLean
