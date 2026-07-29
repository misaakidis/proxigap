/-
# Proxigap.Domain.Commutant — the `harith` sufficient condition, as a Prop

Lean-first, made literal.  This module does **not** prove `harith`; it pins the
vocabulary the hidden-symmetry attack and the formalization will share, and
reduces the implication to two named steps, sorry-free.

## The shape

The configuration space is `Finset ℕ` (exponent sets inside a ground set `L`), the
observable is the char-`p` band syndrome, and the object of interest is the
**commutant**: the self-maps of configuration space that leave the syndrome
invariant.

```text
   bandSyn g q M  :=  (fun r : Fin q => ∑ a ∈ M, g^((r+1)·a))          the observable
   IsSynInvariant :=  σ preserves bandSyn on every subset of L         the commutant
   CommutantBound :=  every syndrome-invariant σ lies in the submonoid generated
                      by the named symmetries (twist, Galois, block permutations)
```

`CommutantBound` is the sufficient condition: *the syndrome has no hidden
symmetry beyond the ones we already know.*  It is the counting-frame counterpart
of R16.5's archimedean `HARITH-GM`, and unlike `HARITH-GM` it is not measured
false — R16.4's verdict was that killers are archimedean-typical, which says
nothing about their symmetry type.

## R21's corrections, absorbed

R21 re-derived this frame and corrected it in three places; §2–§4 carry the fixes.

* **The commutant is a GROUPOID, not a group** (R21.2).  Both group readings
  degenerate: the domain-permutation commutant is *trivial* (compare two `m`-sets
  differing in one point — at `r = 1` the permutation must be a translation, hence
  the identity), and the full bijection group of a fibre is transitive *by fiat*.
  §2 re-types `FibreTransitive` over the **block-move groupoid** of partial
  bijections `M ↦ (M ∖ 𝔟_i) ∪ 𝔟_j`, defined only where `𝔟_i ⊆ M` and
  `𝔟_j ∩ M = ∅`.  The old `Submonoid`-quantified statement is kept below for the
  record, but `rigidPair_of_fibreTransitive` is the corrected one — and it needs
  **no** Schur-type hypothesis: reachability now *implies* rigidity
  (`rigidPair_of_blockStep` plus transitivity of `RigidPair`), rather than
  assuming it.
* **Cross-split whole-block moves preserve the syndrome** (R21.3).  §3's
  `bandSyn_move_of_blockSum_zero` uses nothing about the coset split — only that
  the block removed and the block added have vanishing band sums
  (`blockSum_eq_zero`, valid because `D = d0(q) > q`).  That is why the
  level-`(v+1)` groupoid is `S_{2B}`-shaped and **strictly bigger** than the
  tensor square `S_B × S_B`, by the index `C(2B, B)`.
* **The super hazard does not materialise** (R21.4).  `halfSwap_iff`: the
  half-swap `A ⊔ ζB ↦ B ⊔ ζA` preserves the band syndrome **iff** `E(A) = E(B)`,
  since the two differ by `(1 − g^r)(E_A − E_B)` and `g^r ≠ 1` on the band.  The
  `ℤ/2` that would carry a grading is not in the commutant, so there are no
  sign-twisted phantom operators to mistake for hidden symmetry.  The fold's
  twist is exactly what forbids them — and it is a one-line theorem.

§4 records the degeneracy itself: `sum_split` is R21.5 (the fold *loses* `q` rows,
gains none), `FoldTrans` is R21.9's `Prop` family, and `annealed_lt_of_lt` /
`annealed_nineteen` are R21.6's arithmetic — every level `v ≤ 19` is annealed-
vacuous by `≥ 524 288` bits with only the crude bound `C(2^v, m) ≤ 2^{2^v}`, while
`annealed_twenty_not_lt` shows the same inequality fails at the top fold, where
`2^{20} = q·256` exactly.  `FoldTrans 19` is documented as equivalent to `harith`;
no proof is claimed.

## The implication skeleton (superseded by §2 — kept for the record)

`rigidPair_of_commutantBound` is proved (no `sorry`) from `CommutantBound` plus
two named hypotheses:

* **`htrans` — transitivity.**  Two configurations with the same syndrome are
  connected by *some* syndrome-invariant self-map.  This is a statement about the
  fibre, not about the generators, and it is where the Schur-type step lives:
  the commutant acts transitively on the fibre exactly when the fibre is a single
  orbit, i.e. when the corresponding module is irreducible
  (`StoneVonNeumann.IsWeylIrred`).  R20's job.
* **`hgen` — the generators are rigid.**  Each generator moves a configuration to
  one differing from it by a union of blocks, so every element of the generated
  submonoid does.  This is a finite check on three families, not an open problem.

Together they give `RigidPair` for every same-syndrome pair — which is exactly
`prize_of_pairSep`'s `harith`, in the coordinates `RigidityBridge` §4 established.

Standard axioms; zero `sorry`; no `native_decide`.  Nothing here is claimed to be
proved beyond the implication itself.

*corpus: R20, `RIGIDITY.BRIDGE.THM`, `ST.SVN.FINITE`.*
-/
import Proxigap.Domain.RigidityBridge
import Proxigap.Domain.Crystal

namespace Proxigap.Domain

open Finset

section Commutant

variable {F : Type*} [Field F]

/-- **The observable.**  The char-`p` band syndrome of a configuration. -/
def bandSyn (g : F) (q : ℕ) (M : Finset ℕ) : Fin q → F :=
  fun r => ∑ a ∈ M, g ^ (((r : ℕ) + 1) * a)

/-- **The commutant condition** on a single self-map: it preserves the syndrome
on the ground set `L`. -/
def IsSynInvariant (g : F) (q : ℕ) (L : Finset ℕ) (σ : Finset ℕ → Finset ℕ) : Prop :=
  ∀ M : Finset ℕ, M ⊆ L → bandSyn g q (σ M) = bandSyn g q M

/-- **`CommutantBound`** — the sufficient condition.  Every syndrome-invariant
self-map is generated by the named symmetries.  `Gen` is the generating family:
the twist, the Galois action, and the block permutations on the pure sector. -/
def CommutantBound (g : F) (q : ℕ) (L : Finset ℕ)
    (Gen : Set (Function.End (Finset ℕ))) : Prop :=
  ∀ σ : Function.End (Finset ℕ), IsSynInvariant g q L σ → σ ∈ Submonoid.closure Gen

/-- **THE IMPLICATION SKELETON.**  `CommutantBound`, plus transitivity of the
commutant on the fibre and rigidity of the generated submonoid, gives `harith` in
the form `RigidityBridge` consumes: every same-syndrome pair of the fibre is a
`RigidPair`.

Neither named hypothesis is proved here.  `htrans` is the Schur-type step (R20);
`hgen` is a finite check on three families of symmetries. -/
theorem rigidPair_of_commutantBound {ι : Type*} [DecidableEq ι] {blk : ℕ → ι}
    {g : F} {q : ℕ} {L : Finset ℕ} {Gen : Set (Function.End (Finset ℕ))}
    (hCB : CommutantBound g q L Gen)
    (htrans : ∀ M M' : Finset ℕ, M ⊆ L → M' ⊆ L → bandSyn g q M = bandSyn g q M' →
      ∃ σ : Function.End (Finset ℕ), IsSynInvariant g q L σ ∧ σ M = M')
    (hgen : ∀ σ ∈ Submonoid.closure Gen, ∀ M : Finset ℕ, M ⊆ L →
      RigidPair blk L M (σ M)) :
    ∀ M M' : Finset ℕ, M ⊆ L → M' ⊆ L → bandSyn g q M = bandSyn g q M' →
      RigidPair blk L M M' := by
  intro M M' hM hM' hsyn
  obtain ⟨σ, hσinv, hσM⟩ := htrans M M' hM hM' hsyn
  have := hgen σ (hCB σ hσinv) M hM
  rwa [hσM] at this

/-- The commutant is a submonoid: closed under composition and contains the
identity.  (The only structural fact `CommutantBound` presupposes.) -/
theorem isSynInvariant_id (g : F) (q : ℕ) (L : Finset ℕ) :
    IsSynInvariant g q L (1 : Function.End (Finset ℕ)) := fun _ _ => rfl

theorem IsSynInvariant.comp {g : F} {q : ℕ} {L : Finset ℕ}
    {σ τ : Function.End (Finset ℕ)} (hσ : IsSynInvariant g q L σ)
    (hτ : IsSynInvariant g q L τ) (hmaps : ∀ M : Finset ℕ, M ⊆ L → τ M ⊆ L) :
    IsSynInvariant g q L (σ * τ) := by
  intro M hM
  have : (σ * τ) M = σ (τ M) := rfl
  rw [this, hσ (τ M) (hmaps M hM), hτ M hM]

/-! ## 2. The block-move groupoid (R21.2, R21.9)

R20's phrasing was loose and R21.2 corrects it: the meaningful commutant is a
**groupoid of partial bijections**, not a submonoid of `Function.End`.  Both group
readings degenerate — the domain-permutation commutant is *trivial* (compare two
`m`-sets differing in one point; at `r = 1` the permutation must be a translation,
hence the identity), and the full bijection group of a fibre is transitive *by
fiat*.  The object between them is the block-move groupoid: swap one full block
out for one full block in, defined only where both conditions hold. -/

section Groupoid

variable {ι : Type*} [DecidableEq ι]

/-- The block of index `i` inside the ground set. -/
def blockOf (blk : ℕ → ι) (L : Finset ℕ) (i : ι) : Finset ℕ := L.filter (fun a => blk a = i)

/-- One **block move**: take the full block `i` out and put the full block `j` in. -/
def blockMove (blk : ℕ → ι) (L : Finset ℕ) (i j : ι) (M : Finset ℕ) : Finset ℕ :=
  (M \ blockOf blk L i) ∪ blockOf blk L j

/-- The move is *defined* at `M` only when block `i` is inside `M` and block `j`
is disjoint from it.  This partiality is what makes the object a groupoid. -/
def BlockMoveDefined (blk : ℕ → ι) (L : Finset ℕ) (i j : ι) (M : Finset ℕ) : Prop :=
  blockOf blk L i ⊆ M ∧ Disjoint (blockOf blk L j) M

/-- One step of the groupoid. -/
def BlockStep (blk : ℕ → ι) (L : Finset ℕ) (M N : Finset ℕ) : Prop :=
  ∃ i j : ι, BlockMoveDefined blk L i j M ∧ N = blockMove blk L i j M

/-- Reachability in the groupoid. -/
def BlockReachable (blk : ℕ → ι) (L : Finset ℕ) : Finset ℕ → Finset ℕ → Prop :=
  Relation.ReflTransGen (BlockStep blk L)

/-- **`FibreTransitive`, re-typed** (R21.9).  Every syndrome fibre is a single
orbit of the *specified* block-move groupoid.  Quantifying over "the commutant"
was the loose step; this quantifies over a named partial action. -/
def FibreTransitive (g : F) (q : ℕ) (L : Finset ℕ) (blk : ℕ → ι) : Prop :=
  ∀ M M' : Finset ℕ, M ⊆ L → M' ⊆ L → bandSyn g q M = bandSyn g q M' →
    BlockReachable blk L M M'

/-- A block is a block union. -/
theorem isBlockUnion_blockOf (blk : ℕ → ι) (L : Finset ℕ) (i : ι) :
    IsBlockUnion blk L (blockOf blk L i) := by
  intro a _ b hb hab ha
  simp only [blockOf, Finset.mem_filter] at ha ⊢
  exact ⟨hb, by rw [← hab]; exact ha.2⟩

/-- **A single block move is a `RigidPair`** — it removes one whole block and adds
one whole block, so both halves of the symmetric difference are block unions. -/
theorem rigidPair_of_blockStep {blk : ℕ → ι} {L M N : Finset ℕ}
    (h : BlockStep blk L M N) : RigidPair blk L M N := by
  obtain ⟨i, j, ⟨hin, hout⟩, rfl⟩ := h
  have hij : ∀ {c : ℕ}, c ∈ blockOf blk L i → c ∉ blockOf blk L j := fun hc hcj =>
    (Finset.disjoint_left.mp hout) hcj (hin hc)
  constructor
  · intro a ha b hb hab haM
    rw [Finset.mem_sdiff, blockMove, Finset.mem_union, Finset.mem_sdiff] at haM
    obtain ⟨haM, hnot⟩ := haM
    have hai : a ∈ blockOf blk L i := by
      by_cases hc : a ∈ blockOf blk L i
      · exact hc
      · exact absurd (Or.inl ⟨haM, hc⟩) hnot
    have haj : a ∉ blockOf blk L j := hij hai
    have hbi : b ∈ blockOf blk L i := isBlockUnion_blockOf blk L i a ha b hb hab hai
    rw [Finset.mem_sdiff, blockMove, Finset.mem_union, Finset.mem_sdiff]
    exact ⟨hin hbi, fun hcon => by
      rcases hcon with hc | hc
      · exact hc.2 hbi
      · exact hij hbi hc⟩
  · intro a ha b hb hab haN
    rw [Finset.mem_sdiff, blockMove, Finset.mem_union, Finset.mem_sdiff] at haN
    obtain ⟨haU, haM⟩ := haN
    have haj : a ∈ blockOf blk L j := by
      rcases haU with hc | hc
      · exact absurd hc.1 haM
      · exact hc
    have hbj : b ∈ blockOf blk L j := isBlockUnion_blockOf blk L j a ha b hb hab haj
    rw [Finset.mem_sdiff, blockMove, Finset.mem_union, Finset.mem_sdiff]
    exact ⟨Or.inr hbj, fun hc => (Finset.disjoint_left.mp hout) hbj hc⟩

/-- **`RigidPair` is transitive** on subsets of `L`.  If `a ∈ M ∖ P` then either
`a ∈ M ∖ N` (and then `b ∈ M`, `b ∉ N`, and `b ∈ P` would drag `a` into `P`), or
`a ∈ N ∖ P` (and then `b ∈ N`, `b ∉ P`, and `b ∉ M` would drag `a` out of `M`). -/
theorem RigidPair.trans' {blk : ℕ → ι} {L M N P : Finset ℕ}
    (h₁ : RigidPair blk L M N) (h₂ : RigidPair blk L N P) : RigidPair blk L M P := by
  have key : ∀ M N P : Finset ℕ, IsBlockUnion blk L (M \ N) → IsBlockUnion blk L (N \ M) →
      IsBlockUnion blk L (N \ P) → IsBlockUnion blk L (P \ N) → IsBlockUnion blk L (M \ P) := by
    intro M N P h1 h2 h3 h4 a ha b hb hab haMP
    simp only [Finset.mem_sdiff] at haMP ⊢
    obtain ⟨haM, haP⟩ := haMP
    by_cases haN : a ∈ N
    · have haNP : a ∈ N \ P := Finset.mem_sdiff.mpr ⟨haN, haP⟩
      have hbNP := h3 a ha b hb hab haNP
      obtain ⟨hbN, hbP⟩ := Finset.mem_sdiff.mp hbNP
      refine ⟨?_, hbP⟩
      by_contra hbM
      have hbNM : b ∈ N \ M := Finset.mem_sdiff.mpr ⟨hbN, hbM⟩
      exact absurd haM (Finset.mem_sdiff.mp (h2 b hb a ha hab.symm hbNM)).2
    · have haMN : a ∈ M \ N := Finset.mem_sdiff.mpr ⟨haM, haN⟩
      have hbMN := h1 a ha b hb hab haMN
      obtain ⟨hbM, hbN⟩ := Finset.mem_sdiff.mp hbMN
      refine ⟨hbM, ?_⟩
      intro hbP
      have hbPN : b ∈ P \ N := Finset.mem_sdiff.mpr ⟨hbP, hbN⟩
      exact haP (Finset.mem_sdiff.mp (h4 b hb a ha hab.symm hbPN)).1
  exact ⟨key M N P h₁.1 h₁.2 h₂.1 h₂.2, key P N M h₂.2 h₂.1 h₁.2 h₁.1⟩

theorem rigidPair_refl (blk : ℕ → ι) (L M : Finset ℕ) : RigidPair blk L M M := by
  constructor <;> · intro a _ b _ _ ha; simp at ha

/-- Reachability in the groupoid gives a `RigidPair`, by transitivity. -/
theorem rigidPair_of_blockReachable {blk : ℕ → ι} {L : Finset ℕ}
    {M N : Finset ℕ} (h : BlockReachable blk L M N) : RigidPair blk L M N := by
  induction h with
  | refl => exact rigidPair_refl blk L M
  | tail hstep hlast ih => exact ih.trans' (rigidPair_of_blockStep hlast)

/-- **THE IMPLICATION, re-typed.**  `FibreTransitive` over the *block-move
groupoid* gives `harith` in `RigidityBridge`'s coordinates.  Compare
`rigidPair_of_commutantBound` below, whose `Submonoid` quantifier R21.2 corrects:
here the quantifier is over a specified partial action, and the Schur-type step is
gone — reachability *implies* rigidity, it is not assumed. -/
theorem rigidPair_of_fibreTransitive {blk : ℕ → ι} {g : F} {q : ℕ} {L : Finset ℕ}
    (hFT : FibreTransitive g q L blk) :
    ∀ M M' : Finset ℕ, M ⊆ L → M' ⊆ L → bandSyn g q M = bandSyn g q M' →
      RigidPair blk L M M' :=
  fun M M' hM hM' hsyn => rigidPair_of_blockReachable (hFT M M' hM hM' hsyn)

end Groupoid

/-! ## 3. The two one-line facts R21 proved in prose -/

section BandFacts

/-- **R21.3 — whole-block moves preserve the band syndrome, across the coset split
included.**  Nothing about the split enters: all that is used is that the block
removed and the block added each have vanishing band sums.  This is why the
level-`(v+1)` groupoid is `S_{2B}`-shaped and *not* the tensor square
`S_B × S_B`. -/
theorem bandSyn_move_of_blockSum_zero (g : F) (q : ℕ) (M P Q : Finset ℕ)
    (hP : P ⊆ M) (hQ : Disjoint Q M)
    (hPz : ∀ r : Fin q, ∑ a ∈ P, g ^ (((r : ℕ) + 1) * a) = 0)
    (hQz : ∀ r : Fin q, ∑ a ∈ Q, g ^ (((r : ℕ) + 1) * a) = 0) :
    bandSyn g q ((M \ P) ∪ Q) = bandSyn g q M := by
  funext r
  simp only [bandSyn]
  rw [Finset.sum_union (Finset.disjoint_left.mpr fun a ha hQa =>
      (Finset.disjoint_left.mp hQ) hQa (Finset.mem_sdiff.mp ha).1), hQz r, add_zero,
    Finset.sum_sdiff_eq_sub hP, hPz r, sub_zero]

/-- **The block sum vanishes on the band.**  For a coset `{s + i·m : i < E}` of
`μ_E` and a row `r` with `E ∤ r`, the geometric sum collapses.  With
`E = d0(q) > q ≥ r ≥ 1` this holds for every band row — the fact `Vanishing.lean`
supplies and R21.3 applies across the split. -/
theorem blockSum_eq_zero {g : F} {n E m r : ℕ} (hn : n = E * m) (hm : 0 < m)
    (hg : IsPrimitiveRoot g n) (hr : ¬ E ∣ r) (s : ℕ) :
    ∑ a ∈ prog m E s, g ^ (r * a) = 0 := by
  classical
  have hinj : ∀ i ∈ Finset.range E, ∀ j ∈ Finset.range E,
      s + i * m = s + j * m → i = j := by
    intro i _ j _ hij
    exact Nat.eq_of_mul_eq_mul_right hm (by omega)
  rw [prog, Finset.sum_image hinj]
  have hrw : ∀ i, g ^ (r * (s + i * m)) = g ^ (r * s) * (g ^ (r * m)) ^ i := by
    intro i; rw [← pow_mul, ← pow_add]; congr 1; ring
  rw [Finset.sum_congr rfl fun i _ => hrw i, ← Finset.mul_sum]
  have hx1 : g ^ (r * m) ≠ 1 := by
    intro hc
    rw [hg.pow_eq_one_iff_dvd, hn] at hc
    obtain ⟨c, hc⟩ := hc
    exact hr ⟨c, Nat.eq_of_mul_eq_mul_right hm (by rw [hc]; ring)⟩
  have hxE : (g ^ (r * m)) ^ E = 1 := by
    rw [← pow_mul, hg.pow_eq_one_iff_dvd]
    exact ⟨r, by rw [hn]; ring⟩
  have hgeom := geom_sum_mul (g ^ (r * m)) E
  rw [hxE, sub_self] at hgeom
  rcases mul_eq_zero.mp hgeom with h0 | h0
  · rw [h0, mul_zero]
  · exact absurd (by linear_combination h0) hx1

/-- **R21.4 — the super hazard does not materialise.**  The half-swap
`A ⊔ ζB ↦ B ⊔ ζA` preserves the band syndrome **iff** `E(A) = E(B)` on the band:
the syndromes differ by `(1 − g^r)(E_A(r) − E_B(r))`, and `g^r ≠ 1` for every
`1 ≤ r ≤ q < n`.  So the `ℤ/2` that would carry a grading is *not* in the
commutant except on the measure-zero locus, and there are no sign-twisted phantom
operators.  **The fold's twist is exactly what forbids them.** -/
theorem halfSwap_iff (g : F) {r : ℕ} (hg1 : g ^ r ≠ 1) (EA EB : F) :
    EA + g ^ r * EB = EB + g ^ r * EA ↔ EA = EB := by
  constructor
  · intro h
    have hfac : (1 - g ^ r) * (EA - EB) = 0 := by linear_combination h
    rcases mul_eq_zero.mp hfac with h0 | h0
    · exact absurd (by linear_combination -h0) hg1
    · exact sub_eq_zero.mp h0
  · intro h; rw [h]

end BandFacts

/-! ## 4. The fold, and why the induction is degenerate (R21.5–R21.6) -/

section Fold

/-- **R21.5 — the fold in coordinates.**  Splitting `μ_{2^{v+1}}` into its even and
odd halves turns a level-`(v+1)` row sum into `z₁ + g^r · z₂`, the level-`v` rows
of the two halves.  So **no rows are new**: the level-`(v+1)` syndrome is the image
of the level-`v` pair under a linear map, and that map has a `q`-dimensional
kernel — the fold *loses* `q` rows rather than gaining any. -/
theorem sum_split (g : F) (r : ℕ) (A B : Finset ℕ) :
    (∑ a ∈ A.image (fun a => 2 * a), g ^ (r * a))
        + ∑ b ∈ B.image (fun b => 2 * b + 1), g ^ (r * b)
      = (∑ a ∈ A, (g ^ 2) ^ (r * a)) + g ^ r * ∑ b ∈ B, (g ^ 2) ^ (r * b) := by
  rw [Finset.sum_image (fun i _ j _ h => by omega),
    Finset.sum_image (fun i _ j _ h => by omega), Finset.mul_sum]
  congr 1
  · exact Finset.sum_congr rfl fun a _ => by rw [← pow_mul]; congr 1; ring
  · exact Finset.sum_congr rfl fun b _ => by rw [← pow_mul, ← pow_add]; congr 1; ring

/-- The fold map on syndromes: `(z₁, z₂) ↦ z₁ + twist_g z₂`. -/
def foldSyn (g : F) (q : ℕ) (z₁ z₂ : Fin q → F) : Fin q → F :=
  fun r => z₁ r + g ^ ((r : ℕ) + 1) * z₂ r

/-- **`FoldTrans`** — the per-level induction step (R21.9), as a `Prop` family.
`Realized` marks the syndromes that occur, `IsBlockSplitting` the splittings the
groupoid already identifies; `FoldTrans` says the remaining preimages of any
level-`(v+1)` syndrome under the fold map are unique.

**No proof is claimed.**  R21.6 computes the annealed count of realized
splittings: it is below `1` by at least `524 265` bits at every `v ≤ 19`, so
`FoldTrans v` is annealed-vacuous there (`annealed_lt_of_lt` below is the
arithmetic), and at the top fold `v = 19 → 20` the annealed margin is `−56.5`
bits and `FoldTrans 19` is **equivalent to `harith` itself**.  The tower does not
distribute the difficulty across twenty levels; it concentrates all of it in the
last one. -/
def FoldTrans (g : F) (q : ℕ) (Realized : (Fin q → F) → Prop)
    (IsBlockSplitting : (Fin q → F) × (Fin q → F) → Prop) : Prop :=
  ∀ z : Fin q → F, Set.Subsingleton {p : (Fin q → F) × (Fin q → F) |
    foldSyn g q p.1 p.2 = z ∧ Realized p.1 ∧ Realized p.2 ∧ ¬ IsBlockSplitting p}

end Fold

section Annealed

/-- `C(n,k) ≤ 2^n`.  Crude, and already enough for every level below the top. -/
theorem choose_le_two_pow (n k : ℕ) : n.choose k ≤ 2 ^ n := by
  rcases le_or_gt k n with h | h
  · calc n.choose k ≤ ∑ i ∈ Finset.range (n + 1), n.choose i :=
          Finset.single_le_sum (f := fun i => n.choose i) (fun _ _ => Nat.zero_le _)
            (Finset.mem_range.mpr (by omega))
      _ = 2 ^ n := Nat.sum_range_choose n
  · rw [Nat.choose_eq_zero_of_lt h]
    exact Nat.zero_le _

/-- **THE ANNEALED INEQUALITY, per level.**  The count of splittings at level `v`
is `C(2^v, m_v)`; the union bound it must beat is `2^{q·256}`.  Whenever
`2^v < q·256` the count loses outright — and it does so with the crude bound
`C(2^v, m) ≤ 2^{2^v}`, so no estimate is being strained.

The binomials stay **abstract**: no numeral tactic is ever shown a concrete
`Nat.choose`. -/
theorem annealed_lt_of_lt {v k b : ℕ} (h : 2 ^ v < b) : Nat.choose (2 ^ v) k < 2 ^ b :=
  lt_of_le_of_lt (choose_le_two_pow _ _) (Nat.pow_lt_pow_right one_lt_two h)

/-- **`v = 19`, the representative instance** of R21.6's table.  At the prize
parameters `q = 4096` and `|F| = 2^256`, so the union bound is `2^{1 048 576}`,
while the splitting count is at most `2^{524 288}`: the annealed count is below
one by `≥ 524 288` bits, against R21.6's measured `524 321`.

Every level `v ≤ 19` is of this shape; only the top fold `v = 19 → 20`, where
`2^{20} = 1 048 576 = q·256` exactly, escapes it — which is precisely why R21.6
finds `100 %` of the content in the last step. -/
theorem annealed_nineteen (k : ℕ) : Nat.choose (2 ^ 19) k < 2 ^ (4096 * 256) :=
  annealed_lt_of_lt (by norm_num)

/-- And the top fold is **not** of that shape: the inequality that discharges every
level below it fails at `v = 20`, because `2^20 = q·256` exactly. -/
theorem annealed_twenty_not_lt : ¬ (2 ^ 20 < 4096 * 256) := by norm_num

end Annealed

end Commutant

end Proxigap.Domain
