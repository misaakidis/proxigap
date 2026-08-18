/-
# TerminalLean.Basic — agreement primitives and the one-γ-per-set lemma

**What this file says, in plain mathematics.**  The prize ([ABF26], ePrint
2026/680) measures everything through *exact agreement on a set of
positions*: a word `f` "agrees on `S`" with the code if some codeword matches
`f` at every position of `S`.  This file defines those agreement notions, the
fractional Hamming distance they refine, and proves the terminal chain's base
lemma (**331-A1**, verified against Definition 4.3 in round R332):

> On a fixed line `{f₁ + γ·f₂}`, if two *different* members both agree with
> codewords on the same set `S`, then the pair `(f₁, f₂)` itself agrees on
> `S`.  Hence a set on which the pair does *not* agree can witness the
> badness of **at most one** challenge `γ`.

It also proves the **dictionary**: the paper's fractional clauses
(`Δ(f,g) ≤ δ`, `|S| ≥ (1-δ)·n`) are *literally equal* to integer-threshold
clauses, which is why the whole library may work with integer agreement
counts ("grid-native", per [ABF26] Remark 4.2 and R332 §4).

**How to read the Lean** (first-file primer; see also `README.md` §"How to
read the Lean").  `def X … : Prop := …` *names a statement* without asserting
it; `theorem X … : G := by …` asserts `G` and proves it — the proof script
after `by` is checked by the kernel, one deduction per line.  `f : ι → α` is
a word: an assignment of a symbol to every position `i` of a finite index set
`ι`.  `Finset ι` is a finite set of positions and `S.card` its size.
`∃ c ∈ C, ∀ i ∈ S, f i = c i` reads "there is a codeword `c` agreeing with
`f` at every position of `S`".  `⟨a, b, c⟩` packages several facts into one.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import Mathlib.Tactic
import Mathlib.Data.Set.Card
import Mathlib.Algebra.Module.Submodule.Basic

namespace TerminalLean

open Finset

-- Standing context: `ι` is the finite set of coordinate positions, `α` an
-- alphabet with decidable equality, `F` a field (for the linear-algebra
-- results).  Square brackets are assumptions available to every declaration.
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α]
variable {F : Type*} [Field F]

/-! ### Fractional distance (Definition 2.3 of [ABF26]) -/

/-- `Δ_T(f, g)`: the fraction of points of `T` where `f` and `g` differ.
(`T.filter …` keeps the positions of `T` where the words differ; we divide
its size by `|T|`.  Lean's convention `0/0 = 0` covers `T = ∅`.) -/
def relDistOn (T : Finset ι) (f g : ι → α) : ℚ :=
  ((T.filter fun i => f i ≠ g i).card : ℚ) / (T.card : ℚ)

/-- `Δ(f, g)`: the fractional Hamming distance, i.e. `Δ_T` over all
positions (`univ` = the full index set). -/
def relDist (f g : ι → α) : ℚ := relDistOn univ f g

/-- The grid threshold: the least integer agreement count that realises the
paper's clause `|S| ≥ (1-δ)·n`, namely `⌈(1-δ)·n⌉` (`⌈·⌉₊` is the ceiling,
returned as a natural number).  Distances are multiples of `1/n`
([ABF26] Remark 4.2), so every challenge quantity is a step function of `δ`
through this value — proved below as `gridThreshold_le_iff` and
`relDist_le_iff`. -/
def gridThreshold (ι : Type*) [Fintype ι] (δ : ℚ) : ℕ :=
  ⌈(1 - δ) * (Fintype.card ι : ℚ)⌉₊

/-! ### Agreement (the `Δ_S(·,·) = 0` predicates) -/

/-- The set of positions where `f` and `g` agree. -/
def agreeSet (f g : ι → α) : Finset ι := univ.filter fun i => f i = g i

/-- `Δ_S(f, C) = 0`: some codeword of `C` matches `f` at every position of
`S`.  This is the paper's "(S,δ)-closeness" with the size condition split
off (sizes are handled by the callers). -/
def AgreesOn (C : Set (ι → α)) (S : Finset ι) (f : ι → α) : Prop :=
  ∃ c ∈ C, ∀ i ∈ S, f i = c i

/-- `Δ_S((f₁, f₂), C^{≡2}) = 0`: the pair agrees with a *pair* of codewords
everywhere on `S`.  Because the two codewords may be chosen independently,
this is exactly "each row agrees on `S`", which is how we state it. -/
def PairAgreesOn (C : Set (ι → α)) (S : Finset ι) (f₁ f₂ : ι → α) : Prop :=
  AgreesOn C S f₁ ∧ AgreesOn C S f₂

/-! ### The window-matrix strata (R331-A)

For a pair `(f₁, f₂)` and a set `S` with `|S| > k`, restriction to `S`
assigns each word a syndrome (its class modulo the code's restriction), and
the pair's two syndromes form a `2 × (|S|-k)` matrix `M_S`.  Its rank strata
are the challenge's own objects, and each stratum has an agreement-level
characterisation which we *take as the definition* — no quotient space needs
to be constructed:

* rank `0` ⟺ both rows agree on `S` (the *correlated* stratum — exactly what
  Definition 4.3's "mutual" clause deletes);
* rank `≤ 1` ⟺ some nonzero member of the pencil `{a·f₁ + b·f₂}` agrees on
  `S`. -/

/-- Rank-0 stratum at `S`: the correlated case. -/
def RankZeroAt (C : Set (ι → α)) (S : Finset ι) (f₁ f₂ : ι → α) : Prop :=
  PairAgreesOn C S f₁ f₂

/-- Rank-≤1 stratum at `S`: some nonzero member of the projective pencil
`{a•f₁ + b•f₂}` agrees with a codeword on all of `S`.  (`•` is scalar
multiplication, applied position by position.) -/
def RankLeOneAt (C : Set (ι → F)) (S : Finset ι) (f₁ f₂ : ι → F) : Prop :=
  ∃ a b : F, ¬(a = 0 ∧ b = 0) ∧ AgreesOn C S (a • f₁ + b • f₂)

/-! ### The one-γ-per-set lemma (331-A1, the terminal chain's base) -/

-- (`omit […] in` is bookkeeping only: it records that the next theorem does
-- not use some standing assumptions, keeping its statement maximally general.)
omit [Fintype ι] [DecidableEq ι] in
/-- **331-A1, core step.**  If two *distinct* members `f₁ + γ•f₂` and
`f₁ + γ'•f₂` of a line both agree with codewords of a *linear* code on the
same set `S`, then the pair `(f₁, f₂)` itself agrees on `S` — the rank-0
(correlated) stratum.

**Paper proof.**  Say the members match codewords `c, c'` on `S`.
Subtracting the two matchings at a position `i ∈ S` gives
`(γ - γ')·f₂ i = c i - c' i`, so `f₂` matches the codeword
`c₂ := (γ-γ')⁻¹·(c - c')` on `S` (here linearity of the code is used: `c₂`
is a scalar multiple of a difference of codewords).  Then
`f₁ = (f₁ + γf₂) - γf₂` matches the codeword `c - γ·c₂` on `S`.  ∎ -/
theorem pairAgreesOn_of_two_combos {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} {γ γ' : F}
    (h : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    (h' : AgreesOn (C : Set (ι → F)) S (f₁ + γ' • f₂))
    (hne : γ ≠ γ') :
    PairAgreesOn (C : Set (ι → F)) S f₁ f₂ := by
  -- Unpack the two matchings: `c` (resp. `c'`) is the codeword the member at
  -- `γ` (resp. `γ'`) matches on `S`, `hfc`/`hfc'` the position-wise equalities.
  obtain ⟨c, hc, hfc⟩ := h
  obtain ⟨c', hc', hfc'⟩ := h'
  have hcC : c ∈ C := hc
  have hc'C : c' ∈ C := hc'
  -- `γ ≠ γ'` gives an invertible difference.
  have hd : γ - γ' ≠ 0 := sub_ne_zero.mpr hne
  -- The codeword that `f₂` will be seen to match:
  set c₂ : ι → F := (γ - γ')⁻¹ • (c - c') with hc₂def
  -- `c₂` is in the code: codes are closed under differences and scalings.
  have hc₂ : c₂ ∈ C := C.smul_mem _ (sub_mem hcC hc'C)
  -- Claim: `f₂` matches `c₂` at every position of `S`.
  have hf₂ : ∀ i ∈ S, f₂ i = c₂ i := by
    intro i hi
    -- The two matchings at position `i`:
    have h1 := hfc i hi
    have h2 := hfc' i hi
    -- Rewrite `(f₁ + γ•f₂) i` as the field equation `f₁ i + γ·f₂ i = c i`.
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h1 h2
    -- Subtract them: `c i - c' i = (γ - γ')·f₂ i`
    -- (`linear_combination` checks this is the stated combination of h1, h2).
    have hsub : c i - c' i = (γ - γ') * f₂ i := by linear_combination h2 - h1
    -- Unfold `c₂ i` and cancel `(γ-γ')⁻¹·(γ-γ') = 1`.
    rw [hc₂def]
    simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
    rw [hsub, inv_mul_cancel_left₀ hd]
  -- Package the two halves: `f₁` matches `c - γ•c₂`, and `f₂` matches `c₂`.
  refine ⟨⟨c - γ • c₂, sub_mem hcC (C.smul_mem _ hc₂), fun i hi => ?_⟩, ⟨c₂, hc₂, hf₂⟩⟩
  -- Position-wise: from `f₁ i + γ·f₂ i = c i` and `f₂ i = c₂ i`,
  -- conclude `f₁ i = c i - γ·c₂ i`.
  have h1 := hfc i hi
  have hf2i := hf₂ i hi
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at h1
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  linear_combination h1 - γ * hf2i

omit [Fintype ι] [DecidableEq ι] in
/-- **331-A1.**  On a fixed line over a linear code, a set `S` on which the
pair does *not* jointly agree witnesses at most one `γ`: distinct members of
the line cannot both agree on `S`.  (This is what makes Definition 4.3 count
*values*, never sets — verified against [ABF26] Lemma C.1 in round R332.)

**Paper proof.**  If two members agreed, the previous lemma would put `S` in
the correlated stratum, contradicting the hypothesis.  ∎ -/
theorem badGamma_unique {C : Submodule F (ι → F)} {S : Finset ι}
    {f₁ f₂ : ι → F} {γ γ' : F}
    (h : AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂))
    (h' : AgreesOn (C : Set (ι → F)) S (f₁ + γ' • f₂))
    (hpair : ¬ PairAgreesOn (C : Set (ι → F)) S f₁ f₂) : γ = γ' := by
  -- Suppose not (`by_contra`); then the core step yields joint agreement,
  -- which `hpair` forbids.
  by_contra hne
  exact hpair (pairAgreesOn_of_two_combos h h' hne)

/-! ### The dictionary: fractional radii ⟷ grid thresholds

These three lemmas are the bridge that makes the grid-native library
faithful to the paper's `δ`-forms: the fractional clauses are *equal* to the
integer clauses at `gridThreshold δ`.  ([ABF26] Remark 4.2; R332 §4.) -/

omit [DecidableEq ι] in
/-- Counting positions: agreements plus disagreements is everything. -/
theorem card_agreeSet_add_card_ne (f g : ι → α) :
    (agreeSet f g).card + (univ.filter fun i => f i ≠ g i).card = Fintype.card ι := by
  -- A position either satisfies `f i = g i` or its negation; mathlib's
  -- `card_filter_add_card_filter_not` counts the two classes.
  simpa [agreeSet, ne_eq] using
    Finset.card_filter_add_card_filter_not (s := (univ : Finset ι))
      (p := fun i => f i = g i)

omit [DecidableEq ι] in
/-- The paper's set-size clause `|S| ≥ (1-δ)·n` is exactly the grid clause
`gridThreshold δ ≤ |S|`.  (Immediate from the definition of the ceiling:
`⌈x⌉ ≤ m ⟺ x ≤ m` for integers `m`.) -/
theorem gridThreshold_le_iff {δ : ℚ} {m : ℕ} :
    gridThreshold ι δ ≤ m ↔ (1 - δ) * (Fintype.card ι : ℚ) ≤ (m : ℚ) := by
  rw [gridThreshold]; exact Nat.ceil_le

omit [DecidableEq ι] in
/-- The paper's distance clause `Δ(f,g) ≤ δ` is exactly the grid clause
`gridThreshold δ ≤ |agreeSet f g|` (for `δ ≥ 0`).

**Paper proof.**  Write `n` for the number of positions, `a` for the
agreements, `d` for the disagreements, so `a + d = n` and `Δ = d/n`.  For
`n = 0` both sides are trivially true.  For `n > 0`:
`d/n ≤ δ ⟺ d ≤ δn ⟺ n - δn ≤ a ⟺ (1-δ)n ≤ a`, and the right-hand side is
the grid clause by the previous lemma.  ∎ -/
theorem relDist_le_iff {f g : ι → α} {δ : ℚ} (hδ : 0 ≤ δ) :
    relDist f g ≤ δ ↔ gridThreshold ι δ ≤ (agreeSet f g).card := by
  have hsum := card_agreeSet_add_card_ne f g
  -- Unfold the distance to `d/n ≤ δ` and the threshold to `(1-δ)·n ≤ a`.
  rw [relDist, relDistOn, Finset.card_univ, gridThreshold_le_iff]
  -- Split on whether there are any positions at all.
  rcases Nat.eq_zero_or_pos (Fintype.card ι) with hn | hn
  · -- `n = 0`: both counts are zero (`omega` = integer arithmetic) and both
    -- sides reduce to true statements.
    have h0 : (agreeSet f g).card = 0 := by omega
    have hne0 : (univ.filter fun i => f i ≠ g i).card = 0 := by omega
    rw [hn, hne0, h0]
    simp [hδ]
  · -- `n > 0`: clear the denominator and finish by linear arithmetic in the
    -- quantities `a`, `d`, `n`, `δ·n`, using `a + d = n` (cast to ℚ).
    have hn' : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
    have hcast : ((agreeSet f g).card : ℚ) +
        ((univ.filter fun i => f i ≠ g i).card : ℚ) = (Fintype.card ι : ℚ) := by
      exact_mod_cast hsum
    rw [div_le_iff₀ hn', sub_mul, one_mul]
    constructor <;> intro h <;> linarith

end TerminalLean
