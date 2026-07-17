/-
Proxigap: distances and closeness predicates.

Formalizes Definition 2.3 of [ABF26] "Open Problems in List Decoding and
Correlated Agreement" (ePrint 2026/680), the companion paper of the
Ethereum Foundation Proximity Prize (https://proximityprize.org/).

Throughout, `ι` is the (finite) index set of coordinates and words are
functions `ι → α`.  Distances are rational numbers in `[0, 1]`.
-/
-- Targeted imports instead of the monolithic `import Mathlib`: the full
-- library costs ~7.6 GB of import memory per `lean` process (OOM-killed on
-- 16 GB machines under load) while this union — everything any Proxigap
-- module uses — costs ~3 GB and imports in a third of the time.  Add here
-- if a new module needs more of mathlib.
import Mathlib.Tactic
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Set.Card
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.SetTheory.Cardinal.Finite

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α]

/-- Definition 2.3 of [ABF26]: the restricted (fractional) Hamming distance
`Δ_T(f, g)`, the fraction of points of `T` on which `f` and `g` differ.
For `T = ∅` this is `0` (Lean's `0 / 0 = 0` convention). -/
def relDistOn (T : Finset ι) (f g : ι → α) : ℚ :=
  ((T.filter fun i => f i ≠ g i).card : ℚ) / (T.card : ℚ)

/-- The (fractional) Hamming distance `Δ(f, g) = Δ_{[n]}(f, g)`. -/
def relDist (f g : ι → α) : ℚ :=
  relDistOn univ f g

/-- `f` is `δ`-close to the code `C`: some codeword is within fractional
Hamming distance `δ` of `f`.  This is `Δ(f, C) ≤ δ` in the paper, phrased
without a `min` so that it also behaves well for empty `C`. -/
def CloseTo (C : Set (ι → α)) (δ : ℚ) (f : ι → α) : Prop :=
  ∃ c ∈ C, relDist f c ≤ δ

/-- `Δ_S(f, C) = 0`: `f` agrees with some codeword of `C` everywhere on `S`. -/
def AgreesOn (C : Set (ι → α)) (S : Finset ι) (f : ι → α) : Prop :=
  ∃ c ∈ C, ∀ i ∈ S, f i = c i

/-- `f` is `(S, δ)`-close to `C` (Section 1 of [ABF26]): `S` is large enough,
`|S| ≥ (1 − δ)·n`, and `f` agrees with a codeword on all of `S`. -/
def SCloseTo (C : Set (ι → α)) (S : Finset ι) (δ : ℚ) (f : ι → α) : Prop :=
  (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧ AgreesOn C S f

/-- The pair `(f₁, f₂)` is `δ`-close to the interleaved code `C^{≡2}`:
there are codewords `c₁, c₂` such that the fraction of coordinates where
`(f₁ i, f₂ i) ≠ (c₁ i, c₂ i)` is at most `δ`. -/
def PairCloseTo (C : Set (ι → α)) (δ : ℚ) (f₁ f₂ : ι → α) : Prop :=
  ∃ c₁ ∈ C, ∃ c₂ ∈ C,
    relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i)) ≤ δ

/-- `Δ_S((f₁, f₂), C^{≡2}) = 0`: the pair agrees with a pair of codewords
everywhere on `S`. -/
def PairAgreesOn (C : Set (ι → α)) (S : Finset ι) (f₁ f₂ : ι → α) : Prop :=
  ∃ c₁ ∈ C, ∃ c₂ ∈ C, ∀ i ∈ S, f₁ i = c₁ i ∧ f₂ i = c₂ i

/-! ### Counting lemmas for `relDist` -/

omit [DecidableEq ι] in
theorem relDist_eq_div (f g : ι → α) :
    relDist f g =
      ((univ.filter fun i => f i ≠ g i).card : ℚ) / (Fintype.card ι : ℚ) := by
  rw [relDist, relDistOn, Finset.card_univ]

omit [DecidableEq ι] in
theorem relDist_nonneg (f g : ι → α) : 0 ≤ relDist f g := by
  rw [relDist_eq_div]; positivity

omit [DecidableEq ι] in
/-- The number of disagreements plus the number of agreements is `n`. -/
theorem card_ne_add_card_eq (f g : ι → α) :
    (univ.filter fun i => f i ≠ g i).card +
      (univ.filter fun i => f i = g i).card = Fintype.card ι := by
  classical
  simpa [ne_eq] using
    Finset.card_filter_add_card_filter_not
      (s := (univ : Finset ι)) (p := fun i => ¬ f i = g i)

omit [DecidableEq ι] in
/-- If `f` and `g` agree on at least `a` coordinates then
`Δ(f, g) ≤ 1 − a/n`. -/
theorem relDist_le_of_agree {f g : ι → α} {a : ℕ}
    (h : a ≤ (univ.filter fun i => f i = g i).card) :
    relDist f g ≤ 1 - (a : ℚ) / (Fintype.card ι : ℚ) := by
  have hsum := card_ne_add_card_eq f g
  rw [relDist_eq_div]
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · have ha : a = 0 := by omega
    have hne : (univ.filter fun i => f i ≠ g i).card = 0 := by omega
    simp [ha, hne]
  · have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    rw [div_le_iff₀ hn', sub_mul, one_mul, div_mul_cancel₀ _ (ne_of_gt hn')]
    have : ((univ.filter fun i => f i ≠ g i).card : ℚ)
        = (Fintype.card ι : ℚ) - ((univ.filter fun i => f i = g i).card : ℚ) := by
      have := hsum
      push_cast [← this]
      ring
    rw [this]
    have : (a : ℚ) ≤ ((univ.filter fun i => f i = g i).card : ℚ) := by
      exact_mod_cast h
    linarith

omit [DecidableEq ι] in
/-- If `f` and `g` agree on at most `a` coordinates then
`Δ(f, g) ≥ 1 − a/n` (for nonempty `ι`). -/
theorem le_relDist_of_agree_le {f g : ι → α} {a : ℕ}
    (hn : 0 < Fintype.card ι)
    (h : (univ.filter fun i => f i = g i).card ≤ a) :
    1 - (a : ℚ) / (Fintype.card ι : ℚ) ≤ relDist f g := by
  have hsum := card_ne_add_card_eq f g
  rw [relDist_eq_div]
  have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
  have key : (Fintype.card ι : ℚ)
      ≤ ((univ.filter fun i => f i ≠ g i).card : ℚ) + (a : ℚ) := by
    have h' : Fintype.card ι
        ≤ (univ.filter fun i => f i ≠ g i).card + a := by omega
    exact_mod_cast h'
  rw [sub_le_iff_le_add]
  calc (1 : ℚ) = (Fintype.card ι : ℚ) / (Fintype.card ι : ℚ) := by
        rw [div_self (ne_of_gt hn')]
    _ ≤ (((univ.filter fun i => f i ≠ g i).card : ℚ) + (a : ℚ))
          / (Fintype.card ι : ℚ) := by gcongr
    _ = _ := by ring

omit [DecidableEq ι] in
/-- Agreement on a set of size `≥ (1 − δ)·n` bounds the distance by `δ`. -/
theorem relDist_le_of_eqOn {f g : ι → α} {S : Finset ι} {δ : ℚ}
    (hδ0 : 0 ≤ δ)
    (hcard : (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ))
    (h : ∀ i ∈ S, f i = g i) : relDist f g ≤ δ := by
  classical
  have hS : S.card ≤ (univ.filter fun i => f i = g i).card :=
    Finset.card_le_card fun i hi => Finset.mem_filter.mpr ⟨mem_univ i, h i hi⟩
  have h2 := relDist_le_of_agree (f := f) (g := g) hS
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · rw [relDist_eq_div, hn]
    simpa using hδ0
  · have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    refine h2.trans ?_
    have hdiv : (1 - δ) ≤ (S.card : ℚ) / (Fintype.card ι : ℚ) := by
      rw [le_div_iff₀ hn']; exact hcard
    linarith

omit [DecidableEq ι] in
/-- The agreement set of a `δ`-close codeword has size `≥ (1 − δ)·n`. -/
theorem exists_agreeSet_of_relDist_le {f g : ι → α} {δ : ℚ}
    (h : relDist f g ≤ δ) :
    ∃ S : Finset ι,
      (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧ ∀ i ∈ S, f i = g i := by
  classical
  refine ⟨univ.filter fun i => f i = g i, ?_, fun i hi => (Finset.mem_filter.mp hi).2⟩
  have hsum := card_ne_add_card_eq f g
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · rw [hn]; simp
  · have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    rw [relDist_eq_div, div_le_iff₀ hn'] at h
    have hcast : ((univ.filter fun i => f i ≠ g i).card : ℚ)
        + ((univ.filter fun i => f i = g i).card : ℚ) = (Fintype.card ι : ℚ) := by
      exact_mod_cast hsum
    nlinarith [h, hcast]

omit [DecidableEq ι] in
/-- Disagreement in the second component forces disagreement of the pair,
hence the pair distance dominates each component distance. -/
theorem relDist_snd_le_pair (f₁ f₂ c₁ c₂ : ι → α) :
    relDist f₂ c₂ ≤
      relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i)) := by
  rw [relDist_eq_div, relDist_eq_div]
  have hcard : (univ.filter fun i => f₂ i ≠ c₂ i).card ≤
      (univ.filter fun i => (f₁ i, f₂ i) ≠ (c₁ i, c₂ i)).card := by
    refine Finset.card_le_card fun i hi => ?_
    simp only [Finset.mem_filter, mem_univ, true_and, ne_eq] at hi ⊢
    exact fun hpair => hi (congrArg Prod.snd hpair)
  rw [div_eq_mul_inv, div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) (by positivity)

omit [DecidableEq ι] in
/-- Bridge lemma: `f` is `δ`-close to `C` iff it is `(S, δ)`-close for some
`S`.  This is the glue between the "distance" phrasing (Def. 4.1) and the
"agreement set" phrasing (Def. 4.3) of [ABF26], underlying Fact 4.5
(`ε_pg ≤ ε_ca ≤ ε_mca`). -/
theorem closeTo_iff_exists_sClose (C : Set (ι → α)) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (f : ι → α) : CloseTo C δ f ↔ ∃ S : Finset ι, SCloseTo C S δ f := by
  constructor
  · rintro ⟨c, hc, hd⟩
    obtain ⟨S, hcard, hagree⟩ := exists_agreeSet_of_relDist_le hd
    exact ⟨S, hcard, c, hc, hagree⟩
  · rintro ⟨S, hcard, c, hc, hagree⟩
    exact ⟨c, hc, relDist_le_of_eqOn hδ0 hcard hagree⟩

omit [DecidableEq ι] in
/-- Pair version of one direction of the bridge lemma. -/
theorem pairCloseTo_of_pairAgreesOn {C : Set (ι → α)} {S : Finset ι}
    {δ : ℚ} {f₁ f₂ : ι → α} (hδ0 : 0 ≤ δ)
    (hcard : (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ))
    (h : PairAgreesOn C S f₁ f₂) : PairCloseTo C δ f₁ f₂ := by
  obtain ⟨c₁, hc₁, c₂, hc₂, hagree⟩ := h
  refine ⟨c₁, hc₁, c₂, hc₂, relDist_le_of_eqOn hδ0 hcard fun i hi => ?_⟩
  obtain ⟨h1, h2⟩ := hagree i hi
  simp [h1, h2]

end Proxigap
