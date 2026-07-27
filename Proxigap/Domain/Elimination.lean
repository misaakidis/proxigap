/-
# Proxigap.Domain.Elimination — block elimination and the injectivity bound

Corpus claims `IT.INJECTIVITY` and `MILE.TBLOCK`
(`notes/MILESTONE_B4_FIRST_MEASUREMENT.md` §3, `notes/injectivity_inequality.md`).

The crux is one lemma, `Ew_inj_of_card_le`:

> **`E_w` is injective on sets of size at most `w`.**  Newton inverts
> `p_1,…,p_u ↦ e_1,…,e_u` for `u ≤ w`, and the elementary symmetric functions
> are the locator's coefficients.

Everything in this module is that lemma plus bookkeeping.  Fix a syndrome `z`
and a set `T` of `t` blocks whose intersection with `M` is small (`≤ w`
points).  Write `U = M ∩ ⋃T` and `R = M ∖ ⋃T`.  Then `|U| = m − |R|` is known
from `R`, and `E_w(U) = z − E_w(R)` is known from `z` and `R`; so `U` is
*determined*, and `M = U ⊔ R` is determined by the pair `(T, R)`.  Counting
pairs:

```text
      Λ_max(m, w)   ≤   C(B, t) · 2^{(B−t)·d} .
```

`t = 1` is `IT.INJECTIVITY`, and its occupancy hypothesis is a one-line
pigeonhole (`exists_light_block`): among `B` blocks holding `m` points between
them, some block holds at most `m/B`.

The bound is arithmetic, not metric — it uses the factorisation
`X^n − 1 = ∏_j (X^d − c_j)`, so it is not capped by `GV = Johnson` — and it is
not a moment, so the moment-to-max barrier `T3.MOMENT.BAR` does not apply.  It
therefore clears all three of `JOHNSON.THREE.CONSTRAINTS`.  It is nevertheless
**exponential everywhere** (`2^{n/4}` at its best), so it is *not* the
milestone; what it does is improve the standing unconditional bound strictly
below Johnson.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Condensate
import Proxigap.Domain.PTE

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-! ## 1. `E_w` is injective on small sets -/

/-- **`E_w` is injective on equinumerous sets of size at most `w`.**

This is the Newton-inversion crux: `p_1,…,p_u` determine `e_1,…,e_u` determine
the locator `∏(X − a)` determine the set.  It is proved here as a corollary of
the PTE floor (`IsPTE.card_ge`): a collision between two sets of size `≤ w`
would be a nontrivial PTE pair of size `≤ w`, below the floor. -/
theorem Ew_inj_of_card_le {w : ℕ} {U U' : Finset F}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hcard : U.card = U'.card) (hle : U.card ≤ w)
    (h : Rigidity.Ew w U = Rigidity.Ew w U') : U = U' := by
  classical
  by_contra hne
  have hpte := (Ew_eq_iff_isPTE hcard).mp h
  have hnonempty : (U \ U').Nonempty := by
    rcases Finset.eq_empty_or_nonempty (U \ U') with he | hn
    · exact absurd (Finset.eq_of_subset_of_card_le
        (Finset.sdiff_eq_empty_iff_subset.mp he) (le_of_eq hcard.symm)) hne
    · exact hn
  have hfloor := hpte.card_ge hchar hnonempty
  have hsub : (U \ U').card ≤ U.card := Finset.card_le_card Finset.sdiff_subset
  omega

/-! ## 2. Block elimination -/

namespace Smooth

variable (D : Smooth F)

/-- **Block elimination.**  If every member `M` of the fibre over `z` has a
distinguished set `sel M` of `t` blocks meeting `M` in at most `w` points, then
`M` is determined by `sel M` together with `M` outside those blocks, so the
fibre has at most `C(B,t) · 2^{(B−t)d}` members.

The selector is an explicit parameter rather than an existential: the counting
argument needs the *same* `t` blocks to be attached to `M` on both sides of the
injectivity check, and any rule that picks them works. -/
theorem card_fibre_le_of_selector [Fintype F] {d w m t : ℕ} {z : Fin w → F}
    (hd : d ∣ D.n) (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (sel : Finset F → Finset ℕ)
    (hsel : ∀ M ∈ D.fibre m w z, sel M ⊆ range (D.blockCount d) ∧ (sel M).card = t ∧
      (M ∩ D.blockUnion d (sel M)).card ≤ w) :
    (D.fibre m w z).card
      ≤ (D.blockCount d).choose t * 2 ^ ((D.blockCount d - t) * d) := by
  classical
  set B := D.blockCount d with hB
  set P := (range B).powersetCard t with hP
  set Q := P.biUnion (fun T => ({T} : Finset (Finset ℕ)) ×ˢ
    (D.pts \ D.blockUnion d T).powerset) with hQ
  have hmaps : ∀ M ∈ D.fibre m w z,
      (sel M, M \ D.blockUnion d (sel M)) ∈ Q := by
    intro M hM
    obtain ⟨hsub, hcard, _⟩ := hsel M hM
    rw [mem_fibre] at hM
    refine Finset.mem_biUnion.mpr ⟨sel M, ?_, ?_⟩
    · rw [hP, Finset.mem_powersetCard]; exact ⟨hsub, hcard⟩
    · refine Finset.mem_product.mpr ⟨Finset.mem_singleton_self _, ?_⟩
      exact Finset.mem_powerset.mpr (Finset.sdiff_subset_sdiff hM.1.1 (le_refl _))
  have hinj : ∀ M ∈ D.fibre m w z, ∀ M' ∈ D.fibre m w z,
      (sel M, M \ D.blockUnion d (sel M)) = (sel M', M' \ D.blockUnion d (sel M')) →
      M = M' := by
    intro M hM M' hM' heq
    have hTeq : sel M = sel M' := congrArg Prod.fst heq
    have hReq : M \ D.blockUnion d (sel M) = M' \ D.blockUnion d (sel M') :=
      congrArg Prod.snd heq
    rw [← hTeq] at hReq
    have hsmall := (hsel M hM).2.2
    rw [mem_fibre] at hM hM'
    have hMsplit : (M \ D.blockUnion d (sel M)) ∪ (M ∩ D.blockUnion d (sel M)) = M :=
      Finset.sdiff_union_inter M _
    have hM'split : (M \ D.blockUnion d (sel M)) ∪ (M' ∩ D.blockUnion d (sel M)) = M' := by
      rw [hReq]; exact Finset.sdiff_union_inter M' _
    have hdU : Disjoint (M \ D.blockUnion d (sel M)) (M ∩ D.blockUnion d (sel M)) :=
      Finset.disjoint_sdiff_inter M _
    have hdU' : Disjoint (M \ D.blockUnion d (sel M)) (M' ∩ D.blockUnion d (sel M)) := by
      rw [hReq]; exact Finset.disjoint_sdiff_inter M' _
    -- equal cards
    have hcardU : (M ∩ D.blockUnion d (sel M)).card = (M' ∩ D.blockUnion d (sel M)).card := by
      have h1 : (M \ D.blockUnion d (sel M)).card + (M ∩ D.blockUnion d (sel M)).card = m := by
        rw [← Finset.card_union_of_disjoint hdU, hMsplit]; exact hM.1.2
      have h2 : (M \ D.blockUnion d (sel M)).card + (M' ∩ D.blockUnion d (sel M)).card = m := by
        rw [← Finset.card_union_of_disjoint hdU', hM'split]; exact hM'.1.2
      omega
    -- equal syndromes
    have hEw : Rigidity.Ew w (M ∩ D.blockUnion d (sel M))
        = Rigidity.Ew w (M' ∩ D.blockUnion d (sel M)) := by
      have h1 : Rigidity.Ew w (M \ D.blockUnion d (sel M))
          + Rigidity.Ew w (M ∩ D.blockUnion d (sel M)) = z := by
        rw [← Ew_union hdU, hMsplit]; exact hM.2
      have h2 : Rigidity.Ew w (M \ D.blockUnion d (sel M))
          + Rigidity.Ew w (M' ∩ D.blockUnion d (sel M)) = z := by
        rw [← Ew_union hdU', hM'split]; exact hM'.2
      exact add_left_cancel (h1.trans h2.symm)
    have hUU : (M ∩ D.blockUnion d (sel M)) = (M' ∩ D.blockUnion d (sel M)) :=
      Ew_inj_of_card_le hchar hcardU hsmall hEw
    rw [← hMsplit, ← hM'split, hUU]
  have hcardQ : Q.card ≤ B.choose t * 2 ^ ((B - t) * d) := by
    refine le_trans (Finset.card_biUnion_le) ?_
    have hbound : ∀ T ∈ P, (({T} : Finset (Finset ℕ)) ×ˢ
        (D.pts \ D.blockUnion d T).powerset).card ≤ 2 ^ ((B - t) * d) := by
      intro T hT
      rw [hP, Finset.mem_powersetCard] at hT
      have hTlt : ∀ j ∈ T, j < B := fun j hj => mem_range.mp (hT.1 hj)
      rw [Finset.card_product, Finset.card_singleton, one_mul, Finset.card_powerset]
      have hcards : (D.pts \ D.blockUnion d T).card = (B - t) * d := by
        rw [Finset.card_sdiff_of_subset (D.blockUnion_subset_pts d T), card_pts,
          D.card_blockUnion hd hTlt, hT.2]
        have hBd : B * d = D.n := D.blockCount_mul hd
        have hle : t ≤ B := by
          have := Finset.card_le_card hT.1
          rw [Finset.card_range, hT.2] at this; exact this
        rw [← hBd, Nat.sub_mul]
      rw [hcards]
    refine le_trans (Finset.sum_le_sum hbound) ?_
    rw [Finset.sum_const, smul_eq_mul, hP, Finset.card_powersetCard, Finset.card_range]
  exact le_trans (Finset.card_le_card_of_injOn _ hmaps hinj) hcardQ

/-! ## 3. `IT.INJECTIVITY` — the `t = 1` instance -/

/-- The blocks partition the domain, so a subset's occupancies sum to its
size. -/
theorem sum_occupancy {d m : ℕ} {M : Finset F} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hM : M ⊆ D.pts) (hcard : M.card = m) :
    ∑ j ∈ range (D.blockCount d), (M ∩ D.block d j).card = m := by
  classical
  set B := D.blockCount d with hB
  have hBpos : 0 < B := D.blockCount_pos hd hd0
  have hpts : (range B).biUnion (D.block d) = D.pts := by
    apply Finset.Subset.antisymm
    · intro x hx
      obtain ⟨j, _, hj⟩ := Finset.mem_biUnion.mp hx
      exact D.block_subset_pts d j hj
    · intro x hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      have hi' := mem_range.mp hi
      refine Finset.mem_biUnion.mpr ⟨i % B, mem_range.mpr (Nat.mod_lt _ hBpos), ?_⟩
      refine Finset.mem_image.mpr ⟨i / B, mem_range.mpr ?_, ?_⟩
      · refine Nat.div_lt_of_lt_mul ?_
        rw [hB, D.blockCount_mul hd]
        exact hi'
      · congr 1
        rw [← hB]
        exact Nat.mod_add_div i B
  have hdisj : ∀ a ∈ range B, ∀ b ∈ range B, a ≠ b →
      Disjoint (M ∩ D.block d a) (M ∩ D.block d b) := by
    intro a ha b hb hab
    exact Finset.disjoint_of_subset_left Finset.inter_subset_right
      (Finset.disjoint_of_subset_right Finset.inter_subset_right
        (D.block_disjoint hd (mem_range.mp ha) (mem_range.mp hb) hab))
  rw [← Finset.card_biUnion hdisj, ← Finset.inter_biUnion, hpts,
    Finset.inter_eq_left.mpr hM, hcard]

/-- **Pigeonhole on block occupancy.**  Among the `B` blocks, which hold `m`
points of `M` between them, some block holds at most `m/B` — precisely,
`B · |M ∩ block j| ≤ m`. -/
theorem exists_light_block {d m : ℕ} {M : Finset F} (hd : d ∣ D.n)
    (hd0 : 0 < d) (hM : M ⊆ D.pts) (hcard : M.card = m) :
    ∃ j < D.blockCount d, (M ∩ D.block d j).card * D.blockCount d ≤ m := by
  classical
  set B := D.blockCount d with hB
  have hBpos : 0 < B := D.blockCount_pos hd hd0
  by_contra hcon
  simp only [not_exists, not_and, Nat.not_le] at hcon
  have hsum : ∑ j ∈ range B, (M ∩ D.block d j).card = m :=
    D.sum_occupancy hd hd0 hM hcard
  -- but every occupancy is `> m/B`, so the sum exceeds `m`
  have hlow : ∀ j ∈ range B, m + 1 ≤ (M ∩ D.block d j).card * B := fun j hj =>
    hcon j (mem_range.mp hj)
  have hbig : (m + 1) * B ≤ (∑ j ∈ range B, (M ∩ D.block d j).card) * B := by
    calc (m + 1) * B = ∑ _j ∈ range B, (m + 1) := by
          rw [Finset.sum_const, Finset.card_range, smul_eq_mul, Nat.mul_comm]
      _ ≤ ∑ j ∈ range B, (M ∩ D.block d j).card * B := Finset.sum_le_sum hlow
      _ = (∑ j ∈ range B, (M ∩ D.block d j).card) * B := by rw [Finset.sum_mul]
  rw [hsum] at hbig
  have : (m + 1) * B ≤ m * B := hbig
  nlinarith [hBpos]

/-- **`IT.INJECTIVITY`** — the unconditional injectivity bound
`Λ_max(m, w) ≤ B · 2^{(B−1)d}`, valid whenever the average block occupancy is
at most `w` (`m < (w+1)·B`).

Saving `Θ(n)` bits over the trivial `2^n`: at `t = 1` the bound reads
`Λ_max ≤ 2^{n−d}` up to the factor `B`, matching the corpus's
`Λ_max ≤ 2^{n−d₀}`. -/
theorem lambdaMax_le_injectivity [Fintype F] {d w m : ℕ}
    (hd : d ∣ D.n) (hd0 : 0 < d)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    (hocc : m < (w + 1) * D.blockCount d) :
    D.lambdaMax m w
      ≤ D.blockCount d * 2 ^ ((D.blockCount d - 1) * d) := by
  classical
  set B := D.blockCount d with hB
  have hBpos : 0 < B := D.blockCount_pos hd hd0
  -- the selector: the least block index whose occupancy is at most `m/B`
  set Pred : Finset F → ℕ → Prop :=
    fun M j => j < B ∧ (M ∩ D.block d j).card * B ≤ m with hPred
  set sel : Finset F → Finset ℕ := fun M =>
    if h : ∃ j, Pred M j then {Nat.find h} else ∅ with hsel
  refine Finset.sup_le fun z _ => ?_
  refine le_trans (D.card_fibre_le_of_selector (t := 1) hd hchar sel ?_) ?_
  · intro M hM
    rw [mem_fibre] at hM
    have hex : ∃ j, Pred M j := by
      obtain ⟨j, hj, hjle⟩ := D.exists_light_block hd hd0 hM.1.1 hM.1.2
      exact ⟨j, hj, hjle⟩
    have hspec := Nat.find_spec hex
    have hval : sel M = {Nat.find hex} := by rw [hsel]; simp [hex]
    refine ⟨?_, ?_, ?_⟩
    · rw [hval]
      exact Finset.singleton_subset_iff.mpr (mem_range.mpr hspec.1)
    · rw [hval, Finset.card_singleton]
    · -- the chosen block is light: `|M ∩ block| ≤ m/B < w + 1`
      have hunion : D.blockUnion d (sel M) = D.block d (Nat.find hex) := by
        rw [hval, blockUnion]
        simp
      rw [hunion]
      have h1 := hspec.2
      have hlt : (M ∩ D.block d (Nat.find hex)).card * B < (w + 1) * B :=
        lt_of_le_of_lt h1 hocc
      exact Nat.lt_succ_iff.mp (Nat.lt_of_mul_lt_mul_right hlt)
  · exact le_trans (Nat.mul_le_mul_right _ (le_of_eq (Nat.choose_one_right B)))
      (le_refl _)

end Smooth

end Proxigap.Domain
