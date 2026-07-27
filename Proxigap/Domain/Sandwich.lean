/-
# Proxigap.Domain.Sandwich — the upper half of the seed sandwich

Gap `G-SANDWICH` of `Proxigap/Domain/GAPS.md`.

`MILE.SEED.SANDWICH` claims `Λ₀^gen ≤ Λ_max ≤ 2^B · Ψ`.  `Condensate.lean`
proved the lower half.  The upper half was recorded as needing "uniqueness of
the seed decomposition … believed routine".  It is routine, and it is here —
but formalizing it exposes two things the prose statement hides, and both are
load-bearing.

## The decomposition

Every `M ⊆ μ_n` splits **canonically**:

```text
    J(M) := { j < B : g^j μ_d ⊆ M }        the full blocks of M
    S(M) := M ∖ ⋃_{j ∈ J(M)} g^j μ_d       the seed
```

`S(M)` is block-free (`seed_blockFree`: a full block inside the seed would have
been removed), `|S(M)| = |M| − |J(M)|·d`, and — the point — `E_w(S(M)) = E_w(M)`
whenever `w < d`, because full blocks are syndrome-invisible
(`Vanishing.Ew_blockUnion`).  Uniqueness is not a lemma at all: `J` and `S` are
*functions of `M`*, and `M = ⋃_{j∈J(M)} block ⊔ S(M)` recovers `M`, so
`M ↦ (J(M), S(M))` is injective on the nose.

That gives, for every syndrome `z`,

```text
    #fibre(m,w,z) ≤ Σ_{J ⊆ range B, |J|d ≤ m} Ψ(d, m−|J|·d, w)     card_fibre_le_sum
    Λ_max(m, w)   ≤ 2^B · Ψ(d, w; · ≡ m mod d)                     lambdaMax_le_seedMaxOn
    Λ_max(m, w)   ≤ 2^B · Ψ_max(d, w)                              lambdaMax_le_seedMax
```

## What the formalization exposes

**(1) `Ψ` ranges over a residue class of seed sizes, not one size.**  The sum
runs over every `J` with `|J|·d ≤ m`, so seeds of every size `m − t·d` occur;
they are all `≡ m (mod d)` (`sub_mod_eq`) and nothing narrower is true.  The
corpus writes `Ψ = max_z #{block-free S : syn(S) = z, |S| = m mod d₀}`.  Read as
`|S| ≡ m (mod d₀)` that is exactly `seedMaxOn` and the claim is right; read
literally as the single size `m mod d₀` it is not what the sum ranges over.
`Targets.PolySeedMultiplicity` took the literal reading and therefore does
**not** imply `PolyLambdaMax`.  `PolySeedMax` does, and
`polyLambdaMax_of_polySeedMax` proves it.

(The single-size bound is not *refuted* — `experiments/seed_sandwich_slack.py`
finds no violation at `n = 16` — it simply does not follow from this argument.)

**(2) The constant `2^B` is only a constant if `B` is fixed.**
`polyLambdaMax_of_polySeedMax` therefore carries the hypothesis
`blockCount = B` for a single `B` across the family.  This is not pedantry: at
fixed `d` and growing `n`, `B = n/d → ∞` and `2^B` is not `poly(n)` — which is
exactly the regime `Condensate.lambdaMax_exp_lower` shows `Λ_max` really is
exponential in.  The sandwich and `CAP.FALSE` are consistent *because* of this
hypothesis, and the corpus's framing at `B = 4` is the only one where the
reduction is a reduction.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Targets

namespace Proxigap.Domain

open Finset
open scoped Classical

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The canonical seed decomposition -/

/-- **The full blocks of `M`** — the indices `j < B` whose block lies entirely
inside `M`. -/
def fullBlocks (d : ℕ) (M : Finset F) : Finset ℕ :=
  (range (D.blockCount d)).filter fun j => D.block d j ⊆ M

/-- **The seed of `M`** — what is left after deleting every full block. -/
def seed (d : ℕ) (M : Finset F) : Finset F :=
  M \ D.blockUnion d (D.fullBlocks d M)

theorem fullBlocks_lt {d : ℕ} {M : Finset F} {j : ℕ} (hj : j ∈ D.fullBlocks d M) :
    j < D.blockCount d := mem_range.mp (Finset.mem_filter.mp hj).1

theorem block_subset_of_mem_fullBlocks {d : ℕ} {M : Finset F} {j : ℕ}
    (hj : j ∈ D.fullBlocks d M) : D.block d j ⊆ M := (Finset.mem_filter.mp hj).2

theorem blockUnion_fullBlocks_subset (d : ℕ) (M : Finset F) :
    D.blockUnion d (D.fullBlocks d M) ⊆ M := by
  intro x hx
  obtain ⟨j, hj, hxj⟩ := Finset.mem_biUnion.mp hx
  exact D.block_subset_of_mem_fullBlocks hj hxj

theorem seed_subset (d : ℕ) (M : Finset F) : D.seed d M ⊆ M := Finset.sdiff_subset

/-- **The decomposition.**  `M` is the disjoint union of its full blocks and its
seed — so `M ↦ (J(M), S(M))` loses nothing. -/
theorem blockUnion_union_seed (d : ℕ) (M : Finset F) :
    D.blockUnion d (D.fullBlocks d M) ∪ D.seed d M = M :=
  Finset.union_sdiff_of_subset (D.blockUnion_fullBlocks_subset d M)

theorem disjoint_blockUnion_seed (d : ℕ) (M : Finset F) :
    Disjoint (D.blockUnion d (D.fullBlocks d M)) (D.seed d M) :=
  Finset.disjoint_sdiff

/-- **The seed is block-free.**  A full block inside the seed would be a full
block of `M`, hence deleted — and blocks are nonempty. -/
theorem seed_blockFree {d : ℕ} (hd0 : 0 < d) (M : Finset F) :
    D.BlockFree d (D.seed d M) := by
  intro j hj hsub
  obtain ⟨x, hx⟩ := D.block_nonempty (d := d) (j := j) hd0
  have hxM : x ∈ M := D.seed_subset d M (hsub hx)
  have hjfull : j ∈ D.fullBlocks d M :=
    Finset.mem_filter.mpr ⟨mem_range.mpr hj, fun y hy => D.seed_subset d M (hsub hy)⟩
  have hxU : x ∈ D.blockUnion d (D.fullBlocks d M) := Finset.mem_biUnion.mpr ⟨j, hjfull, hx⟩
  exact (Finset.mem_sdiff.mp (hsub hx)).2 hxU

theorem card_seed {d : ℕ} (hd : d ∣ D.n) (M : Finset F) :
    (D.seed d M).card = M.card - (D.fullBlocks d M).card * d := by
  rw [seed, Finset.card_sdiff_of_subset (D.blockUnion_fullBlocks_subset d M),
    D.card_blockUnion hd fun j hj => D.fullBlocks_lt hj]

/-- **The seed carries the whole syndrome.**  Full blocks are invisible to
`E_w` for `w < d`, so deleting them changes nothing. -/
theorem Ew_seed {d w : ℕ} (hd : d ∣ D.n) (hw : w < d) (M : Finset F) :
    Rigidity.Ew w (D.seed d M) = Rigidity.Ew w M := by
  have hu := Ew_union (w := w) (D.disjoint_blockUnion_seed d M)
  rw [D.blockUnion_union_seed d M,
    D.Ew_blockUnion hd hw (fun j hj => D.fullBlocks_lt hj), zero_add] at hu
  exact hu.symm

/-- The pair `(J(M), S(M))` determines `M`. -/
theorem seed_decomposition_injective {d : ℕ} {M M' : Finset F}
    (hJ : D.fullBlocks d M = D.fullBlocks d M') (hS : D.seed d M = D.seed d M') :
    M = M' := by
  rw [← D.blockUnion_union_seed d M, ← D.blockUnion_union_seed d M', hJ, hS]

/-! ## 2. The sandwich -/

/-- **`Ψ_max`** — the seed multiplicity, uniform over seed sizes.  This is the
`Ψ` the sandwich actually needs; `Targets.seedMultiplicity` at one size is not
enough (see the module docstring). -/
noncomputable def seedMax [Fintype F] (d w : ℕ) : ℕ :=
  (range (D.n + 1)).sup fun s => D.seedMultiplicity d s w

/-- **`Ψ` on one residue class of seed sizes.**  Every seed of an `m`-set has
size `≡ m (mod d)`, so the sandwich only ever sees this restricted sup.  Under
the reading `|S| ≡ m (mod d₀)` this is exactly the corpus's `Ψ`; under the
literal reading `|S| = m mod d₀` it is not (see the module docstring). -/
noncomputable def seedMaxOn [Fintype F] (d w m : ℕ) : ℕ :=
  ((range (D.n + 1)).filter fun s => s % d = m % d).sup fun s => D.seedMultiplicity d s w

theorem seedMultiplicity_le_seedMax [Fintype F] {d w s : ℕ} (hs : s ≤ D.n) :
    D.seedMultiplicity d s w ≤ D.seedMax d w :=
  Finset.le_sup (f := fun s => D.seedMultiplicity d s w) (mem_range.mpr (by omega))

theorem seedMultiplicity_le_seedMaxOn [Fintype F] {d w m s : ℕ} (hs : s ≤ D.n)
    (hmod : s % d = m % d) : D.seedMultiplicity d s w ≤ D.seedMaxOn d w m :=
  Finset.le_sup (f := fun s => D.seedMultiplicity d s w)
    (Finset.mem_filter.mpr ⟨mem_range.mpr (by omega), hmod⟩)

theorem seedMaxOn_le_seedMax [Fintype F] {d w m : ℕ} :
    D.seedMaxOn d w m ≤ D.seedMax d w :=
  Finset.sup_le fun _ hs =>
    Finset.le_sup (f := fun s => D.seedMultiplicity d s w) (Finset.mem_filter.mp hs).1

/-- The index set of the sandwich sum: block subsets small enough to fit inside
an `m`-set. -/
def blockSubsets (d m : ℕ) : Finset (Finset ℕ) :=
  (range (D.blockCount d)).powerset.filter fun J => J.card * d ≤ m

omit [DecidableEq F] in
theorem card_blockSubsets_le (d m : ℕ) :
    (D.blockSubsets d m).card ≤ 2 ^ D.blockCount d := by
  refine le_trans (Finset.card_le_card (Finset.filter_subset _ _)) ?_
  rw [Finset.card_powerset, Finset.card_range]

omit [DecidableEq F] in
/-- Every seed size occurring in the sandwich lies in the residue class of `m`
modulo the block size. -/
theorem sub_mod_eq {d m : ℕ} {J : Finset ℕ} (hJ : J ∈ D.blockSubsets d m) :
    (m - J.card * d) % d = m % d := by
  have h : J.card * d ≤ m := (Finset.mem_filter.mp hJ).2
  conv_rhs => rw [← Nat.sub_add_cancel h]
  rw [Nat.add_mul_mod_self_right]

/-- **The sharp form of the upper half.**  Every member of the fibre over `z`
is `(union of full blocks) ⊔ (block-free seed with the same syndrome)`, and the
decomposition is a function of the member, so

```text
        #fibre(m, w, z)  ≤  Σ_{J ⊆ range B, |J|d ≤ m}  Ψ(d, m − |J|·d, w) .
```

The sum has at most `2^B` terms and every seed size in it is `≡ m (mod d)`;
`lambdaMax_le_seedMaxOn` and `lambdaMax_le_seedMax` are the crude bounds that
drop the size bookkeeping. -/
theorem card_fibre_le_sum [Fintype F] {d w m : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (z : Fin w → F) :
    (D.fibre m w z).card
      ≤ ∑ J ∈ D.blockSubsets d m, D.seedMultiplicity d (m - J.card * d) w := by
  have hd0 : 0 < d := lt_of_le_of_lt (Nat.zero_le w) hw
  set T : Finset (Finset ℕ × Finset F) :=
    (D.blockSubsets d m).biUnion fun J =>
      (((D.pts.powersetCard (m - J.card * d)).filter
        fun S => D.BlockFree d S ∧ Rigidity.Ew w S = z).image fun S => (J, S)) with hT
  have hmaps : ∀ M ∈ D.fibre m w z, (D.fullBlocks d M, D.seed d M) ∈ T := by
    intro M hM
    rw [mem_fibre] at hM
    obtain ⟨⟨hMsub, hMcard⟩, hMz⟩ := hM
    have hfit : (D.fullBlocks d M).card * d ≤ m := by
      rw [← hMcard, ← D.card_blockUnion hd fun j hj => D.fullBlocks_lt hj]
      exact Finset.card_le_card (D.blockUnion_fullBlocks_subset d M)
    refine Finset.mem_biUnion.mpr ⟨D.fullBlocks d M, ?_, ?_⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (Finset.filter_subset _ _), hfit⟩
    · refine Finset.mem_image.mpr ⟨D.seed d M, ?_, rfl⟩
      refine Finset.mem_filter.mpr ⟨?_, D.seed_blockFree hd0 M, ?_⟩
      · refine Finset.mem_powersetCard.mpr
          ⟨(D.seed_subset d M).trans hMsub, ?_⟩
        rw [D.card_seed hd M, hMcard]
      · rw [D.Ew_seed hd hw M, hMz]
  have hinj : ∀ M ∈ D.fibre m w z, ∀ M' ∈ D.fibre m w z,
      (D.fullBlocks d M, D.seed d M) = (D.fullBlocks d M', D.seed d M') → M = M' := by
    intro M _ M' _ h
    exact D.seed_decomposition_injective (congrArg Prod.fst h) (congrArg Prod.snd h)
  calc (D.fibre m w z).card ≤ T.card := Finset.card_le_card_of_injOn _ hmaps hinj
    _ ≤ ∑ J ∈ D.blockSubsets d m,
          (((D.pts.powersetCard (m - J.card * d)).filter
            fun S => D.BlockFree d S ∧ Rigidity.Ew w S = z).image
              fun S => (J, S)).card := Finset.card_biUnion_le
    _ = ∑ J ∈ D.blockSubsets d m,
          ((D.pts.powersetCard (m - J.card * d)).filter
            fun S => D.BlockFree d S ∧ Rigidity.Ew w S = z).card := by
        refine Finset.sum_congr rfl fun J _ => ?_
        exact Finset.card_image_of_injective _ fun S S' h => congrArg Prod.snd h
    _ ≤ ∑ J ∈ D.blockSubsets d m, D.seedMultiplicity d (m - J.card * d) w := by
        refine Finset.sum_le_sum fun J _ => ?_
        exact Finset.le_sup (f := fun z : Fin w → F =>
          ((D.pts.powersetCard (m - J.card * d)).filter
            fun S => D.BlockFree d S ∧ Rigidity.Ew w S = z).card) (mem_univ z)

/-- **The upper half of `MILE.SEED.SANDWICH`, on the residue class.**

```text
        Λ_max(m, w)  ≤  2^B · Ψ(d, w; ≡ m mod d) ,       B = n/d,  w < d .
```

This is the corpus's statement under the reading `|S| ≡ m (mod d₀)`: only seeds
whose size is congruent to `m` occur, so the sup may be restricted to that
class.  It is *not* the reading `|S| = m mod d₀`, which fixes a single size and
is not what the sum ranges over. -/
theorem lambdaMax_le_seedMaxOn [Fintype F] {d w m : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hm : m ≤ D.n) :
    D.lambdaMax m w ≤ 2 ^ D.blockCount d * D.seedMaxOn d w m := by
  refine Finset.sup_le fun z _ => le_trans (D.card_fibre_le_sum hd hw z) ?_
  calc ∑ J ∈ D.blockSubsets d m, D.seedMultiplicity d (m - J.card * d) w
      ≤ ∑ _J ∈ D.blockSubsets d m, D.seedMaxOn d w m :=
        Finset.sum_le_sum fun J hJ =>
          D.seedMultiplicity_le_seedMaxOn (le_trans (Nat.sub_le _ _) hm) (D.sub_mod_eq hJ)
    _ = (D.blockSubsets d m).card * D.seedMaxOn d w m := by
        rw [Finset.sum_const, smul_eq_mul]
    _ ≤ 2 ^ D.blockCount d * D.seedMaxOn d w m :=
        Nat.mul_le_mul_right _ (D.card_blockSubsets_le d m)

/-- **The upper half of `MILE.SEED.SANDWICH`.**

```text
        Λ_max(m, w)  ≤  2^B · Ψ_max(d, w) ,       B = n/d,  w < d .
```

Together with `Condensate.choose_le_lambdaMax` (`C(B,t) ≤ Λ_max(t·d,w)`) the
sandwich is now complete in Lean. -/
theorem lambdaMax_le_seedMax [Fintype F] {d w m : ℕ} (hd : d ∣ D.n) (hw : w < d)
    (hm : m ≤ D.n) :
    D.lambdaMax m w ≤ 2 ^ D.blockCount d * D.seedMax d w :=
  le_trans (D.lambdaMax_le_seedMaxOn hd hw hm)
    (Nat.mul_le_mul_left _ D.seedMaxOn_le_seedMax)

end Smooth

/-! ## 3. The reduction of the target -/

/-- **`Ψ_max ≤ poly(n)`** — the reduced milestone, stated with the seed
multiplicity taken *uniformly over seed sizes*.

`Targets.PolySeedMultiplicity` fixes one size `s v` per `v`; the sandwich sums
over all `2^B` block subsets and therefore over all seed sizes `m − t·d`, so
the single-size version does not suffice.  This is the version that reduces. -/
def PolySeedMax {K : ℕ → Type} [∀ v, Field (K v)] [∀ v, DecidableEq (K v)]
    [∀ v, Fintype (K v)] (D : ∀ v, Smooth (K v)) (d w : ℕ → ℕ) : Prop :=
  ∃ C k : ℕ, ∀ v, (D v).seedMax (d v) (w v) ≤ C * ((D v).n) ^ k

/-- **The reduction** (`MILE.SEED.SANDWICH`, upper half, in target form):
at a **fixed block count `B`**, a polynomial bound on the seed multiplicity is
a polynomial bound on `Λ_max`, with the loss the constant `2^B`.

The `hB` hypothesis is essential and is the formal content of the corpus's
"at `B = 4`": if `B` grows with `n` the factor `2^B` is not polynomial, and
indeed `Condensate.lambdaMax_exp_lower` shows `Λ_max` is genuinely exponential
there.  So the reduction holds exactly where `CAP.FALSE` does not bite. -/
theorem polyLambdaMax_of_polySeedMax {K : ℕ → Type} [∀ v, Field (K v)]
    [∀ v, DecidableEq (K v)] [∀ v, Fintype (K v)] {D : ∀ v, Smooth (K v)}
    {d m w : ℕ → ℕ} {B : ℕ}
    (hd : ∀ v, d v ∣ (D v).n) (hw : ∀ v, w v < d v) (hm : ∀ v, m v ≤ (D v).n)
    (hB : ∀ v, (D v).blockCount (d v) = B)
    (h : PolySeedMax D d w) : PolyLambdaMax D m w := by
  obtain ⟨C, k, hC⟩ := h
  refine ⟨2 ^ B * C, k, fun v => ?_⟩
  calc (D v).lambdaMax (m v) (w v)
      ≤ 2 ^ (D v).blockCount (d v) * (D v).seedMax (d v) (w v) :=
        (D v).lambdaMax_le_seedMax (hd v) (hw v) (hm v)
    _ = 2 ^ B * (D v).seedMax (d v) (w v) := by rw [hB v]
    _ ≤ 2 ^ B * (C * ((D v).n) ^ k) := Nat.mul_le_mul_left _ (hC v)
    _ = 2 ^ B * C * ((D v).n) ^ k := by rw [mul_assoc]

end Proxigap.Domain
