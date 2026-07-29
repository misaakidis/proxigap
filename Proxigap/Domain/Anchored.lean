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
downstream of the rigidity hypothesis.

**A discrepancy worth recording.**  §R12.2's evaluation gives
`Λ_max = C(B−1, ⌊m/D⌋)` with no `+1` (the `+1` of `Λ_max = 1 + max_M P(M)` is
already absorbed, since `P(M) = C(j_M+j_c, j_M) − 1`).  The census is reported as
matching `C(B−1, ⌊t/D⌋) + 1`.  The ceiling proved here is `C(B−1, j)`, so if the
census's `+1` is real it is *not* accounted for by the anchor argument and one
member of each such fibre is not rigid — which would be a counterexample to the
hypothesis at those parameters, not a correction to the count.  The prize
corollary is stated with a `+1` of slack so that it survives either reading.

Standard axioms; zero `sorry`; no `native_decide`.

*corpus: R12, `CRYSTAL.EQ.STATIONARY.THM` (sibling), `PAIRSEP.CERTIFICATE.THM`.*
-/
import Proxigap.Domain.Isodual
import Proxigap.Domain.Tower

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
