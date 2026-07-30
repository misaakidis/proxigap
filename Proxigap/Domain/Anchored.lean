/-
# Proxigap.Domain.Anchored — the anchored ceiling: rigidity ⟹ the prize

`ROUTES.md` §R12.1–2.  The anchored derivation's contribution is **not** the
binomial — that is already `ClassCeiling.card_le_choose_d0` — but the
**quantifier**: `ClassCeiling` bounds a fibre *intersected with a class* `𝔊_E`,
because it classifies *members*.  Classifying **moves** instead removes the class
restriction and bounds the *whole* fibre.  This module makes the move
classification precise.

## The move classification (§1)

Everything is stated for an abstract block structure: a block-index map
`blk : α → ι` on a ground set `L`, with `IsBlockUnion blk L X` meaning "`X` is
saturated for `blk`", i.e. a union of blocks.  Rigidity for a pair is

```text
        RigidPair blk L M M'  :=  M ∖ M' and M' ∖ M are both unions of blocks,
```

which is exactly the conclusion of `Domain.Crystal`'s char-`0` PTE rigidity
(`Φ_{2^s} ∣ 1_A − 1_B` for all `s`, telescoping to `c` constant on `μ_D`-cosets)
transplanted to characteristic `p` as a *hypothesis*.  The key lemma is then two
lines of set theory:

```text
   RigidPair M M'  →  fullBlocks M = fullBlocks M'  →  M = M'     (eq_of_fullBlocks_eq)
```

— *if `a ∈ M ∖ M'` then rigidity puts `a`'s entire block inside `M ∖ M'`, so that
block is full in `M`, hence full in `M'`, hence `a ∈ M'`.*  So **on a fibre,
a member is determined by which blocks it contains**: the move classification.
Note the hypothesis must quantify over *all* same-syndrome pairs, not just
minimal moves, because it is applied to the composite difference `M △ M'` — and
that difference is again a same-syndrome move, which is why the quantifier costs
nothing.

## The ceiling (§2)

Injectivity of `M ↦ fullBlocks M` on a fibre gives immediately

```text
        |fibre|  ≤  C(B, j) ,      B = #blocks,  j = #full blocks of a member
```

(`card_fibre_le_choose`), and `j·D ≤ |M|` bounds `j` by `⌊m/D⌋`
(`card_fullBlocks_mul_le`).  The refinement to `C(B−1, j)` when some block is only
partially occupied is `card_fibre_le_choose_pred`: a block that is partial in one
member is partial in *every* member, so it is never available to be chosen.

## The prize (§3)

At the prize point `n = 2^20`, `q = 4096`, `D = d₀(q) = 8192`, `B = n/D = 128`,
`⌊m/D⌋ = 64`, the ceiling is `C(127, 64)`, and the sliver
(`Isodual.sliver_between_four_and_five_bits`, `2^4·C(127,64) < 2^128`) gives

```text
        rigidity at the prize point  ⟹  Λ_max ≤ C(127,64) + 1  <  2^128 = the budget
```

(`rigidity_implies_prize`).  That single implication is what turns *the*
statement into the *only* statement: everything else in the programme is
downstream of the rigidity hypothesis.  The `+1` is kept in the hypothesis only
as free headroom — the sliver leaves a factor of `16`, so the chain would survive
`Λ ≤ 16·C(127,64)`.

## The two-branch law (§2), and why the census could not see it

The `+1` between `§R12.2`'s `C(B−1, ⌊m/D⌋)` and the census's
`C(B−1, ⌊t/D⌋) + 1` is **not** a non-rigid member.  It is a second branch:

* **pure branch** — every member is a block union (the zero-syndrome fibre), no
  block is partial, and the un-decremented `C(B, j)` applies;
* **anchored branch** — some member has a partial block; that block is then
  partial in *every* member (`not_mem_fullBlocks_of_partial`), so it is never
  available to be chosen and the ceiling drops to `C(B−1, j)`.

`card_fibre_le_branch` is the single statement, with no hypothesis beyond
rigidity.  The census could not distinguish the branches because every completed
cell has `j = ⌊t/D⌋ = 1`, where Pascal gives `C(B,1) = C(B−1,1) + 1` identically.

**And the prize sits on the anchored branch, unconditionally.**  At `m̄ = 520192`
with `D = 2^13` the pure branch is *empty*, because a pure block union has
cardinality divisible by `D` (`dvd_card_of_isPure`) and `2^13 ∤ 520192` — which
is `FoldRecursion.no_crystal_prize_radius` seen from the fibre side.  So
`prize_fibre_le_choose_pred` gives the `C(127, 64)` ceiling with no branch
hypothesis at all.

**R71 amendment (2026-07-30), audited.**  R71 falsified the *census* law
`Λ_max = C(B−1,⌊t/D⌋) + 1` as an unconditional statement — at `⌊t/D⌋ ≥ 2`
full-coset unions reach `C(B,⌊t/D⌋)` — and repaired it to `C(B,⌊t/D⌋)`.  **No
theorem in this file or downstream depended on the falsified form.**  The two
branches above *are* R71's repair, stated a day earlier and properly
conditionally: `card_fibre_le_choose` is the unconditional `C(B,j)` (the branch
R71's counterexamples live on), `card_fibre_le_choose_pred` carries its partiality
hypothesis explicitly, and `rigidity_implies_prize` takes `Λ ≤ C(127,64) + 1` as a
*hypothesis*, discharged in `RigidityBridge.fibre_lt_budget_of_rigid` from
`prize_fibre_le_choose_pred` (which needs only `2^13 ∤ 520192`).  R71's
counterexamples cannot occur at the prize radius for exactly that reason: a
full-coset union has cardinality divisible by `D`, and `520192 = 63.5 · 2^13`.
The repaired law's own prize margin is `2^128/C(128,64) = 14.2074…`, one bit
below A1's — see `Sliver.margin_A1_eq_two_mul_margin_repaired`.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R12, `CRYSTAL.EQ.STATIONARY.THM` (sibling), `PAIRSEP.CERTIFICATE.THM`.*
-/
import Proxigap.Domain.Isodual
import Proxigap.Domain.Tower
import Proxigap.Domain.FoldRecursion

namespace Proxigap.Domain

open Finset

/-! ## 1. The move classification -/

section Moves

variable {α ι : Type*} [DecidableEq α] [DecidableEq ι]

/-- `X` is a **union of blocks** inside `L`: membership depends only on the block
index. -/
def IsBlockUnion (blk : α → ι) (L X : Finset α) : Prop :=
  ∀ a ∈ L, ∀ b ∈ L, blk a = blk b → a ∈ X → b ∈ X

/-- The set of blocks lying entirely inside `M`. -/
def fullBlocks (blk : α → ι) (L M : Finset α) : Finset ι :=
  (L.image blk).filter (fun i => ∀ a ∈ L, blk a = i → a ∈ M)

/-- **Rigidity for a pair**: both halves of the symmetric difference are unions
of blocks.  This is `Crystal`'s char-`0` conclusion, taken as a hypothesis at
characteristic `p`. -/
def RigidPair (blk : α → ι) (L M M' : Finset α) : Prop :=
  IsBlockUnion blk L (M \ M') ∧ IsBlockUnion blk L (M' \ M)

omit [DecidableEq ι] in
theorem RigidPair.symm {blk : α → ι} {L M M' : Finset α} (h : RigidPair blk L M M') :
    RigidPair blk L M' M := ⟨h.2, h.1⟩

theorem fullBlocks_subset (blk : α → ι) (L M : Finset α) :
    fullBlocks blk L M ⊆ L.image blk := Finset.filter_subset _ _

/-- **THE MOVE CLASSIFICATION.**  Under rigidity, a member of a fibre is
determined by the set of blocks it contains.

If `a ∈ M ∖ M'` then rigidity puts `a`'s whole block inside `M ∖ M'`; so that
block is full in `M`, hence full in `M'`, hence `a ∈ M'` — contradiction. -/
theorem eq_of_fullBlocks_eq {blk : α → ι} {L M M' : Finset α} (hM : M ⊆ L) (hM' : M' ⊆ L)
    (hrig : RigidPair blk L M M') (h : fullBlocks blk L M = fullBlocks blk L M') :
    M = M' := by
  have key : ∀ (N N' : Finset α), N ⊆ L → IsBlockUnion blk L (N \ N') →
      fullBlocks blk L N = fullBlocks blk L N' → ∀ a ∈ N, a ∈ N' := by
    intro N N' hN hsat hfb a haN
    by_contra haN'
    have hmem : blk a ∈ fullBlocks blk L N := by
      refine Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem _ (hN haN), fun b hb hbe => ?_⟩
      have hb' : b ∈ N \ N' :=
        hsat a (hN haN) b hb hbe.symm (Finset.mem_sdiff.mpr ⟨haN, haN'⟩)
      exact (Finset.mem_sdiff.mp hb').1
    rw [hfb] at hmem
    exact haN' ((Finset.mem_filter.mp hmem).2 a (hN haN) rfl)
  exact Finset.Subset.antisymm (key M M' hM hrig.1 h) (key M' M hM' hrig.2 h.symm)

/-- `M` is a **pure block union**: it contains, with each point, that point's
whole block. -/
def IsPureBlockUnion (blk : α → ι) (L M : Finset α) : Prop :=
  ∀ a ∈ M, ∀ b ∈ L, blk b = blk a → b ∈ M

/-- **A block that is partial in one member is full in no member.**  If `a ∈ M`
and `b ∉ M` share a block, then `b ∈ M'` would put `b ∈ M' ∖ M`, whose saturation
drags `a` into `M' ∖ M` too — contradicting `a ∈ M`. -/
theorem not_mem_fullBlocks_of_partial {blk : α → ι} {L M M' : Finset α} (hM : M ⊆ L)
    (hrig : RigidPair blk L M M') {a b : α} (ha : a ∈ M) (hb : b ∈ L)
    (hab : blk b = blk a) (hbM : b ∉ M) :
    blk a ∉ fullBlocks blk L M' := by
  intro hfull
  have hbM' : b ∈ M' := (Finset.mem_filter.mp hfull).2 b hb hab
  have hbd : b ∈ M' \ M := Finset.mem_sdiff.mpr ⟨hbM', hbM⟩
  have had : a ∈ M' \ M := hrig.2 b hb a (hM ha) hab hbd
  exact (Finset.mem_sdiff.mp had).2 ha

/-! ### Blockwise comparison of two rigid members -/

/-- A block full in `M` meets `M` in the whole block. -/
theorem filter_eq_of_mem_fullBlocks {blk : α → ι} {L M : Finset α} (hM : M ⊆ L) {i : ι}
    (hi : i ∈ fullBlocks blk L M) :
    M.filter (fun a => blk a = i) = L.filter (fun a => blk a = i) := by
  refine Finset.Subset.antisymm (fun a ha => ?_) (fun a ha => ?_)
  · exact Finset.mem_filter.mpr ⟨hM (Finset.mem_filter.mp ha).1, (Finset.mem_filter.mp ha).2⟩
  · exact Finset.mem_filter.mpr
      ⟨(Finset.mem_filter.mp hi).2 a (Finset.mem_filter.mp ha).1 (Finset.mem_filter.mp ha).2,
        (Finset.mem_filter.mp ha).2⟩

/-- A block full in `M'` but not in `M` misses `M` entirely. -/
theorem filter_eq_empty_of_full_of_not_full {blk : α → ι} {L M M' : Finset α} (hM : M ⊆ L)
    (hrig : RigidPair blk L M M') {i : ι} (hi' : i ∈ fullBlocks blk L M')
    (hi : i ∉ fullBlocks blk L M) :
    M.filter (fun a => blk a = i) = ∅ := by
  have hex : ∃ a ∈ L, blk a = i ∧ a ∉ M := by
    by_contra hcon
    refine hi (Finset.mem_filter.mpr ⟨(Finset.mem_filter.mp hi').1, fun a haL hai => ?_⟩)
    by_contra haM
    exact hcon ⟨a, haL, hai, haM⟩
  obtain ⟨a, haL, hai, haM⟩ := hex
  have haM' : a ∈ M' := (Finset.mem_filter.mp hi').2 a haL hai
  have had : a ∈ M' \ M := Finset.mem_sdiff.mpr ⟨haM', haM⟩
  refine Finset.eq_empty_of_forall_notMem fun b hb => ?_
  have hbM : b ∈ M := (Finset.mem_filter.mp hb).1
  have hbi : blk b = i := (Finset.mem_filter.mp hb).2
  have hbd : b ∈ M' \ M := hrig.2 a haL b (hM hbM) (hai.trans hbi.symm) had
  exact (Finset.mem_sdiff.mp hbd).2 hbM

/-- Blocks full in neither member are met identically by both. -/
theorem filter_eq_of_not_full {blk : α → ι} {L M M' : Finset α} (hM : M ⊆ L) (hM' : M' ⊆ L)
    (hrig : RigidPair blk L M M') {i : ι} (hi : i ∉ fullBlocks blk L M)
    (hi' : i ∉ fullBlocks blk L M') :
    M.filter (fun a => blk a = i) = M'.filter (fun a => blk a = i) := by
  have key : ∀ (N N' : Finset α), N ⊆ L → IsBlockUnion blk L (N \ N') →
      i ∉ fullBlocks blk L N →
      N.filter (fun a => blk a = i) ⊆ N'.filter (fun a => blk a = i) := by
    intro N N' hN hsat hiN a ha
    have haN : a ∈ N := (Finset.mem_filter.mp ha).1
    have hai : blk a = i := (Finset.mem_filter.mp ha).2
    refine Finset.mem_filter.mpr ⟨?_, hai⟩
    by_contra haN'
    refine hiN (Finset.mem_filter.mpr
      ⟨hai ▸ Finset.mem_image_of_mem _ (hN haN), fun b hb hbi => ?_⟩)
    have hbd : b ∈ N \ N' :=
      hsat a (hN haN) b hb (hai.trans hbi.symm) (Finset.mem_sdiff.mpr ⟨haN, haN'⟩)
    exact (Finset.mem_sdiff.mp hbd).1
  exact Finset.Subset.antisymm (key M M' hM hrig.1 hi) (key M' M hM' hrig.2 hi')

/-- **The number of full blocks is constant on a fibre.**  Members agree on every
block full in neither, blocks full in exactly one are full-vs-empty, and
`|M| = |M'|` forces the two flip counts to match. -/
theorem card_fullBlocks_eq {blk : α → ι} {L M M' : Finset α} (hM : M ⊆ L) (hM' : M' ⊆ L)
    (hrig : RigidPair blk L M M') (hcard : M.card = M'.card) {D : ℕ} (hD0 : 0 < D)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = D) :
    (fullBlocks blk L M).card = (fullBlocks blk L M').card := by
  classical
  set I := L.image blk with hI
  set Fm := fullBlocks blk L M with hFm
  set Fm' := fullBlocks blk L M' with hFm'
  set R := (I \ Fm) \ Fm' with hR
  have hFmI : Fm ⊆ I := fullBlocks_subset blk L M
  have hFm'I : Fm' ⊆ I := fullBlocks_subset blk L M'
  -- the common remainder set is symmetric in `M` and `M'`
  have hRsymm : R = (I \ Fm') \ Fm := by
    refine Finset.ext fun i => ?_
    simp only [hR, Finset.mem_sdiff]
    tauto
  -- a decomposition of the cardinality of a member
  have decomp : ∀ (N N' : Finset α) (FN FN' : Finset ι), N ⊆ L → N' ⊆ L →
      RigidPair blk L N N' → FN = fullBlocks blk L N → FN' = fullBlocks blk L N' →
      N.card = FN.card * D + ∑ i ∈ (I \ FN) \ FN', (N.filter (fun a => blk a = i)).card := by
    intro N N' FN FN' hN hN' hr hFN hFN'
    have hsum : N.card = ∑ i ∈ I, (N.filter (fun a => blk a = i)).card :=
      Finset.card_eq_sum_card_fiberwise (fun a ha => Finset.mem_image_of_mem _ (hN ha))
    have hFNI : FN ⊆ I := hFN ▸ fullBlocks_subset blk L N
    have e1 : ∑ i ∈ FN, (N.filter (fun a => blk a = i)).card = FN.card * D := by
      rw [Finset.sum_congr rfl (fun i hi => by
        rw [filter_eq_of_mem_fullBlocks hN (hFN ▸ hi), hD i (hFNI hi)]),
        Finset.sum_const, smul_eq_mul]
    have e2 : ∑ i ∈ I \ FN, (N.filter (fun a => blk a = i)).card
        = ∑ i ∈ (I \ FN) \ FN', (N.filter (fun a => blk a = i)).card := by
      refine (Finset.sum_subset Finset.sdiff_subset ?_).symm
      intro i hi hiR
      have hi' : i ∈ FN' := by
        by_contra h
        exact hiR (Finset.mem_sdiff.mpr ⟨hi, h⟩)
      rw [filter_eq_empty_of_full_of_not_full hN hr (hFN' ▸ hi')
        (fun h => (Finset.mem_sdiff.mp hi).2 (hFN ▸ h)), Finset.card_empty]
    rw [hsum, ← Finset.sum_sdiff hFNI, e2, e1, add_comm]
  have hMd := decomp M M' Fm Fm' hM hM' hrig hFm hFm'
  have hM'd := decomp M' M Fm' Fm hM' hM hrig.symm hFm' hFm
  rw [← hRsymm] at hM'd
  have hRe : ∑ i ∈ R, (M.filter (fun a => blk a = i)).card
      = ∑ i ∈ R, (M'.filter (fun a => blk a = i)).card := by
    refine Finset.sum_congr rfl fun i hi => ?_
    have hiFm : i ∉ Fm := (Finset.mem_sdiff.mp (Finset.mem_sdiff.mp hi).1).2
    have hiFm' : i ∉ Fm' := (Finset.mem_sdiff.mp hi).2
    rw [filter_eq_of_not_full hM hM' hrig (hFm ▸ hiFm) (hFm' ▸ hiFm')]
  rw [hMd, hRe, hM'd] at hcard
  exact Nat.eq_of_mul_eq_mul_right hD0 (by omega)

/-! ## 2. The ceiling -/

/-- **THE ANCHORED CEILING.**  A fibre on which rigidity holds injects into the
`j`-subsets of the block set, so it has at most `C(B, j)` members. -/
theorem card_fibre_le_choose {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = j) :
    Fib.card ≤ Nat.choose (L.image blk).card j := by
  classical
  have hcard : Fib.card ≤ ((L.image blk).powersetCard j).card := by
    refine Finset.card_le_card_of_injOn (fullBlocks blk L) (fun M hM => ?_) ?_
    · exact Finset.mem_powersetCard.mpr ⟨fullBlocks_subset blk L M, hj M hM⟩
    · intro M hM M' hM' h
      exact eq_of_fullBlocks_eq (hsub M hM) (hsub M' hM') (hrig M hM M' hM') h
  simpa [Finset.card_powersetCard] using hcard

/-- **The `B − 1` refinement.**  A block that is *partial* in one member is
partial in every member — rigidity moves whole blocks only — so it is never
available to be chosen, and the ceiling drops to `C(B − 1, j)`. -/
theorem card_fibre_le_choose_pred {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = j)
    {i₀ : ι} (hi₀ : i₀ ∈ L.image blk) (hpart : ∀ M ∈ Fib, i₀ ∉ fullBlocks blk L M) :
    Fib.card ≤ Nat.choose ((L.image blk).card - 1) j := by
  classical
  have hcard : Fib.card ≤ (((L.image blk).erase i₀).powersetCard j).card := by
    refine Finset.card_le_card_of_injOn (fullBlocks blk L) (fun M hM => ?_) ?_
    · refine Finset.mem_powersetCard.mpr ⟨fun x hx => ?_, hj M hM⟩
      refine Finset.mem_erase.mpr ⟨fun hx0 => hpart M hM (hx0 ▸ hx), ?_⟩
      exact fullBlocks_subset blk L M hx
    · intro M hM M' hM' h
      exact eq_of_fullBlocks_eq (hsub M hM) (hsub M' hM') (hrig M hM M' hM') h
  simpa [Finset.card_powersetCard, Finset.card_erase_of_mem hi₀] using hcard

/-- Each full block contributes its whole fibre to `M`, so `j·D ≤ |M|`: the
number of full blocks is at most `⌊m/D⌋`. -/
theorem card_fullBlocks_mul_le {blk : α → ι} {L M : Finset α} (_hM : M ⊆ L) {D : ℕ}
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = D) :
    (fullBlocks blk L M).card * D ≤ M.card := by
  classical
  have hbi : ((fullBlocks blk L M).biUnion (fun i => L.filter (fun a => blk a = i))) ⊆ M := by
    intro a ha
    obtain ⟨i, hi, hai⟩ := Finset.mem_biUnion.mp ha
    exact (Finset.mem_filter.mp hi).2 a (Finset.mem_filter.mp hai).1
      (Finset.mem_filter.mp hai).2
  have hdisj : ∀ i ∈ fullBlocks blk L M, ∀ i' ∈ fullBlocks blk L M, i ≠ i' →
      Disjoint (L.filter (fun a => blk a = i)) (L.filter (fun a => blk a = i')) := by
    intro i _ i' _ hne
    rw [Finset.disjoint_left]
    intro a ha ha'
    exact hne ((Finset.mem_filter.mp ha).2 ▸ (Finset.mem_filter.mp ha').2)
  calc (fullBlocks blk L M).card * D
      = ∑ i ∈ fullBlocks blk L M, (L.filter (fun a => blk a = i)).card := by
        rw [Finset.sum_congr rfl fun i hi =>
          hD i (fullBlocks_subset blk L M hi), Finset.sum_const, smul_eq_mul]
    _ = ((fullBlocks blk L M).biUnion (fun i => L.filter (fun a => blk a = i))).card :=
        (Finset.card_biUnion hdisj).symm
    _ ≤ M.card := Finset.card_le_card hbi

/-- A pure block union has cardinality divisible by the block size. -/
theorem dvd_card_of_isPure {blk : α → ι} {L M : Finset α} (hM : M ⊆ L)
    (hpure : IsPureBlockUnion blk L M) {D : ℕ}
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = D) :
    D ∣ M.card := by
  classical
  refine ⟨(fullBlocks blk L M).card, ?_⟩
  have hbi : M = (fullBlocks blk L M).biUnion (fun i => L.filter (fun a => blk a = i)) := by
    refine Finset.Subset.antisymm (fun a ha => ?_) (fun a ha => ?_)
    · refine Finset.mem_biUnion.mpr ⟨blk a, ?_, Finset.mem_filter.mpr ⟨hM ha, rfl⟩⟩
      exact Finset.mem_filter.mpr ⟨Finset.mem_image_of_mem _ (hM ha),
        fun b hb hbi => hpure a ha b hb hbi⟩
    · obtain ⟨i, hi, hai⟩ := Finset.mem_biUnion.mp ha
      exact (Finset.mem_filter.mp hi).2 a (Finset.mem_filter.mp hai).1
        (Finset.mem_filter.mp hai).2
  have hdisj : ∀ i ∈ fullBlocks blk L M, ∀ i' ∈ fullBlocks blk L M, i ≠ i' →
      Disjoint (L.filter (fun a => blk a = i)) (L.filter (fun a => blk a = i')) := by
    intro i _ i' _ hne
    rw [Finset.disjoint_left]
    intro a ha ha'
    exact hne ((Finset.mem_filter.mp ha).2 ▸ (Finset.mem_filter.mp ha').2)
  have hcardM : M.card = (fullBlocks blk L M).card * D := by
    conv_lhs => rw [hbi]
    rw [Finset.card_biUnion hdisj,
      Finset.sum_congr rfl fun i hi => hD i (fullBlocks_subset blk L M hi),
      Finset.sum_const, smul_eq_mul]
  rw [hcardM, Nat.mul_comm]

/-- **THE TWO-BRANCH LAW.**  Under rigidity a fibre always obeys the `C(B, j)`
ceiling, and as soon as **one** member fails to be a pure block union it obeys the
sharper `C(B − 1, j)` — because a block partial in one member is full in none.

The two branches are real and the census could not separate them: every completed
cell has `j = 1`, where Pascal makes `C(B,1) = C(B−1,1) + 1` identically.  The
pure branch is the zero-syndrome fibre (all block unions); the anchored branch is
everything else. -/
theorem card_fibre_le_branch {blk : α → ι} {L : Finset α} {Fib : Finset (Finset α)}
    (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = j) :
    Fib.card ≤ Nat.choose (L.image blk).card j ∧
      ((∃ M ∈ Fib, ¬ IsPureBlockUnion blk L M) →
        Fib.card ≤ Nat.choose ((L.image blk).card - 1) j) := by
  refine ⟨card_fibre_le_choose hsub hrig hj, ?_⟩
  rintro ⟨M₀, hM₀, hnp⟩
  simp only [IsPureBlockUnion, not_forall] at hnp
  obtain ⟨a, ha, b, hb, hab, hbM⟩ := hnp
  refine card_fibre_le_choose_pred hsub hrig hj
    (i₀ := blk a) (Finset.mem_image_of_mem _ (hsub M₀ hM₀ ha)) fun M hM => ?_
  exact not_mem_fullBlocks_of_partial (hsub M₀ hM₀) (hrig M₀ hM₀ M hM) ha hb hab hbM

/-- **The anchored branch is forced when the block size does not divide the layer.**
No member can be a pure block union, so only the `C(B − 1, j)` ceiling applies. -/
theorem card_fibre_le_choose_pred_of_not_dvd {blk : α → ι} {L : Finset α}
    {Fib : Finset (Finset α)} (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = j)
    {D m : ℕ} (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = D)
    (hm : ∀ M ∈ Fib, M.card = m) (hnd : ¬ D ∣ m) (hne : Fib.Nonempty) :
    Fib.card ≤ Nat.choose ((L.image blk).card - 1) j := by
  obtain ⟨M₀, hM₀⟩ := hne
  refine (card_fibre_le_branch hsub hrig hj).2 ⟨M₀, hM₀, fun hpure => ?_⟩
  exact hnd (hm M₀ hM₀ ▸ dvd_card_of_isPure (hsub M₀ hM₀) hpure hD)

/-- **The prize radius forces the anchored branch.**  `2^13 ∤ 520192`
(`FoldRecursion.Smooth.two_pow_thirteen_not_dvd`), so no member of a prize-radius
fibre is a pure block union and the `C(B − 1, j)` ceiling applies
unconditionally.  This is `no_crystal_prize_radius` seen from the fibre side. -/
theorem prize_fibre_le_choose_pred {blk : α → ι} {L : Finset α}
    {Fib : Finset (Finset α)} (hsub : ∀ M ∈ Fib, M ⊆ L)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair blk L M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks blk L M).card = j)
    (hD : ∀ i ∈ L.image blk, (L.filter (fun a => blk a = i)).card = 2 ^ 13)
    (hm : ∀ M ∈ Fib, M.card = 520192) (hne : Fib.Nonempty) :
    Fib.card ≤ Nat.choose ((L.image blk).card - 1) j :=
  card_fibre_le_choose_pred_of_not_dvd hsub hrig hj hD hm
    Smooth.two_pow_thirteen_not_dvd hne

end Moves

/-! ## 3. The smooth instantiation, and the prize -/

section Smooth

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- On a smooth domain the block structure is the fibre structure of `x ↦ x^d`:
the blocks all have `d` elements. -/
theorem card_block_fibre {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    ∀ i ∈ D.pts.image (fun x => x ^ d),
      (D.pts.filter (fun a => a ^ d = i)).card = d := by
  intro i hi
  refine D.card_fibre_powImage hd hd0 i ?_
  obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hi
  obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hx
  refine Finset.mem_image.mpr ⟨j % D.blockCount d, Finset.mem_range.mpr ?_, ?_⟩
  · exact Nat.mod_lt _ (D.blockCount_pos hd hd0)
  · have hmul : D.blockCount d * d = D.n := D.blockCount_mul hd
    have hstep : j * d = D.n * (j / D.blockCount d) + j % D.blockCount d * d := by
      conv_lhs => rw [← Nat.div_add_mod j (D.blockCount d)]
      rw [add_mul, ← hmul]; ring
    calc D.g ^ (j % D.blockCount d * d)
        = D.g ^ (j * d) := by
          rw [hstep, pow_add, pow_mul D.g D.n (j / D.blockCount d), D.pow_n, one_pow, one_mul]
      _ = (D.g ^ j) ^ d := pow_mul _ _ _

omit [Fintype F] in
/-- **The anchored ceiling on a smooth domain.**  Under rigidity at block scale
`d`, every fibre has at most `C(n/d − 1, j)` members. -/
theorem card_fibre_le_choose_blockCount {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    {Fib : Finset (Finset F)} (hsub : ∀ M ∈ Fib, M ⊆ D.pts)
    (hrig : ∀ M ∈ Fib, ∀ M' ∈ Fib, RigidPair (fun x => x ^ d) D.pts M M')
    {j : ℕ} (hj : ∀ M ∈ Fib, (fullBlocks (fun x => x ^ d) D.pts M).card = j)
    {i₀ : F} (hi₀ : i₀ ∈ D.pts.image (fun x => x ^ d))
    (hpart : ∀ M ∈ Fib, i₀ ∉ fullBlocks (fun x => x ^ d) D.pts M) :
    Fib.card ≤ Nat.choose (D.blockCount d - 1) j := by
  have hB : (D.pts.image (fun x => x ^ d)).card = D.blockCount d := by
    have : D.pts.image (fun x => x ^ d) = D.powImage d := by
      refine Finset.Subset.antisymm (fun y hy => ?_) (fun y hy => ?_)
      · obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hy
        obtain ⟨j', hj', rfl⟩ := Finset.mem_image.mp hx
        refine Finset.mem_image.mpr ⟨j' % D.blockCount d, Finset.mem_range.mpr
          (Nat.mod_lt _ (D.blockCount_pos hd hd0)), ?_⟩
        have hmul : D.blockCount d * d = D.n := D.blockCount_mul hd
        have hstep : j' * d = D.n * (j' / D.blockCount d) + j' % D.blockCount d * d := by
          conv_lhs => rw [← Nat.div_add_mod j' (D.blockCount d)]
          rw [add_mul, ← hmul]; ring
        calc D.g ^ (j' % D.blockCount d * d)
            = D.g ^ (j' * d) := by
              rw [hstep, pow_add, pow_mul D.g D.n (j' / D.blockCount d), D.pow_n, one_pow,
                one_mul]
          _ = (D.g ^ j') ^ d := pow_mul _ _ _
      · obtain ⟨j', hj', rfl⟩ := Finset.mem_image.mp hy
        exact Finset.mem_image.mpr ⟨D.g ^ j', D.pow_mem_pts _, by rw [← pow_mul]⟩
    rw [this, D.card_powImage hd hd0]
  rw [← hB]
  exact card_fibre_le_choose_pred hsub hrig hj hi₀ hpart

end Smooth

/-- **RIGIDITY ⟹ THE PRIZE.**  At the prize point the ceiling is `C(127, 64)`,
and the sliver `2^4·C(127,64) < 2^128` puts it — with a whole `+1` of slack, and
in fact a factor of `16` — strictly below the budget `2^128 = |F|^q`.

So the entire programme is downstream of the rigidity hypothesis: if every
same-syndrome move at the prize point is a block move at scale `d₀(4096) = 8192`,
the list size cannot reach the budget. -/
theorem rigidity_implies_prize {Λ : ℕ} (h : Λ ≤ Nat.choose 127 64 + 1) : Λ < 2 ^ 128 := by
  have hpos : 1 ≤ Nat.choose 127 64 := Nat.choose_pos (by norm_num)
  have hsliver : 2 ^ 4 * Nat.choose 127 64 < 2 ^ 128 :=
    sliver_between_four_and_five_bits.1
  have hstep : Nat.choose 127 64 + 1 ≤ 2 ^ 4 * Nat.choose 127 64 := by
    have : 2 * Nat.choose 127 64 ≤ 2 ^ 4 * Nat.choose 127 64 :=
      Nat.mul_le_mul_right _ (by norm_num)
    omega
  omega

end Smooth

end Proxigap.Domain
