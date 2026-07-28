/-
# Proxigap.Domain.ClassCeiling — the `𝔊_E` class ceiling, machine-checked at char `p`

The last unformalized piece of `UMIN.NOGO.COSET.CLASS` (`ROUTES.md` §R5).

**The class.**  Fix a 2-power `E ∣ n`, write `u = n/E` for the number of
`E`-blocks, and designate one *broken* block `K = block E j₀`.  A set `M ⊆ μ_n`
is in the class `𝔊_E` when it is a union of full `E`-blocks off `K`, together
with an arbitrary proper part of `K`:

```text
        M  =  ⋃_{j ∈ T} block E j  ∪  R ,     T ⊆ {0,…,u−1} ∖ {j₀} ,  R ⊊ K .
```

**The ceiling.**  Inside one syndrome fibre, the class is no bigger than a
single binomial coefficient:

```text
        #( fibre(m, q, z)  ∩  𝔊_E )   ≤   C(u − 1,  m / E)          `card_le_choose`
```

whenever `q < E ≤ 2q` and `char F = 0` or `char F > q`.

## The two pinnings

The whole content is that a class member is determined by its index set `T`,
i.e. that **the broken part `R` carries no freedom at all inside a fibre**.

1. **Full blocks are invisible.**  `q < E` makes `E_q(block E j) = 0`
   (`Vanishing.Ew_block_eq_zero`), so `E_q(M) = E_q(R)`
   (`Ew_eq_of_inCosetClass`, via `Vanishing.Ew_union_blocks`).  The syndrome
   sees only the broken block.
2. **`R` is pinned by defect rigidity.**  Two class members of one fibre with
   the same `T` have `|R| = |R'|` and `E_q(R) = E_q(R')` with `R, R' ⊆ K`, and

```text
        2·|R ∖ R'|  ≤  |R| + (E − |R'|)  =  E  ≤  2q       so  |R ∖ R'| ≤ q ,
```

   which is exactly the hypothesis of `Defect.eq_of_card_sdiff_le`, so `R = R'`
   (`R_pinned`).

The second step is where the derivation had to be checked rather than copied.
Bounding `|R ∖ R'|` by `|R|` alone is **not enough** — `|R|` can be as large as
`E − 1 > q`.  The bound that works is the *symmetric* one: `R ∖ R'` sits inside
`R` and inside `K ∖ R'` simultaneously, so it is at most `min(|R|, E − |R|) ≤
E/2`, and `E ≤ 2q` closes it.  The side condition `E ≤ 2q` is therefore genuinely
needed, and it is exactly what `d₀` supplies: `q < d₀(q) ≤ 2q`
(`Basic.lt_d0`, `Basic.d0_le_two_mul`), so `E = d₀(q)` is admissible
(`card_le_choose_d0`).

## Why this is worth doing at char `p`

`Crystal` proves the coset structure but needs `CharZero`, which `ROUTES.md`
§C2 shows does not transfer.  Everything here runs on `Defect`, whose only
arithmetic input is invertibility of `1,…,q`, so the ceiling holds on the
**prize field** via `Defect.charCond_of_charP`.  `card_le_choose_prize` is the
statement at the literal prize parameters:

```text
        n = 2^20 ,  m = 2^19 − 4096 = 520192 ,  q = 4096 ,
        E = d₀(4096) = 8192 ,  u = 128 ,  m / E = 63 ,  |R| = E − q = 4096 ,

        #( fibre ∩ 𝔊_E )  ≤  C(127, 63)  =  C(127, 64)  ≈  2^123.17 ,
```

against the budget `ε*·|F| = 2^128` — the `4.83`-bit shortfall §R5 measured, now
machine-checked, over any field of characteristic `> 4096`.  The step to
`u = 256` is `C(255,128) ≈ 2^250.67`, and the ceiling moves only in whole
doublings of `E`; that quantization is the content of the no-go.

## What is still prose

Two things, and they are the honest remainder of §R5:

* **Class completeness (`O1`).**  This bounds the fibre *inside* `𝔊_E`.  Whether
  a fibre can leave the class is not addressed here and is the open question;
  `Crystal.pte_eq_biUnion_block` answers it affirmatively in characteristic
  zero and only there.
* **The multi-level collapse.**  A two-level class does not visibly reduce to a
  one-level one: for `E₁ ∣ E₂` a full `E₂`-block *is* a union of `E₂/E₁`
  `E₁`-blocks, but the broken `E₂`-block's remainder `R` straddles several
  `E₁`-blocks, so the `E₂`-class is **not** contained in the `E₁`-class as
  defined here.  The reduction needs a genuinely different class definition
  (several broken blocks), which is not a corollary of this module.

corpus: `UMIN.NOGO.COSET.CLASS`; `ROUTES.md` §R5.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Defect

namespace Proxigap.Domain

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

/-! ## 1. The class -/

/-- **Membership in `𝔊_E` with broken block `j₀`**: a union of full `E`-blocks
away from `j₀`, plus a *proper* part of the block `j₀`.

Properness of `R` is what makes the decomposition unique: without it,
`(T ∪ {j₀}, ∅)` and `(T, K)` describe the same set and neither `|T|` nor `|R|`
would be determined by `|M|`. -/
def InCosetClass (E j0 : ℕ) (M : Finset F) : Prop :=
  ∃ (T : Finset ℕ) (R : Finset F),
    T ⊆ (range (D.blockCount E)).erase j0 ∧
    R ⊆ D.block E j0 ∧ R ≠ D.block E j0 ∧
    M = T.biUnion (D.block E) ∪ R

/-- **The canonical index set** of a set `M`: the non-broken blocks it swallows
whole.  A function of `M` alone, which is what makes it usable as the injection
in the counting step. -/
def classIndex (E j0 : ℕ) (M : Finset F) : Finset ℕ :=
  ((range (D.blockCount E)).erase j0).filter fun j => D.block E j ⊆ M

theorem classIndex_subset (E j0 : ℕ) (M : Finset F) :
    D.classIndex E j0 M ⊆ (range (D.blockCount E)).erase j0 := Finset.filter_subset _ _

/-! ## 2. The decomposition is unique, and the blocks are invisible -/

/-- The block part and the broken part are disjoint. -/
theorem disjoint_biUnion_broken {E j0 : ℕ} (hE : E ∣ D.n) (_hE0 : 0 < E)
    (hj0 : j0 < D.blockCount E) {T : Finset ℕ} {R : Finset F}
    (hT : T ⊆ (range (D.blockCount E)).erase j0) (hR : R ⊆ D.block E j0) :
    Disjoint (T.biUnion (D.block E)) R := by
  classical
  rw [Finset.disjoint_biUnion_left]
  intro j hj
  have hj' := hT hj
  have hjne : j ≠ j0 := Finset.ne_of_mem_erase hj'
  have hju : j < D.blockCount E := Finset.mem_range.mp (Finset.mem_of_mem_erase hj')
  exact Disjoint.mono_right hR (D.block_disjoint hE hju hj0 hjne)

theorem pairwiseDisjoint_block {E : ℕ} (hE : E ∣ D.n) {T : Finset ℕ}
    (hT : T ⊆ (range (D.blockCount E)).erase j0) :
    (T : Set ℕ).PairwiseDisjoint (D.block E) := by
  intro a ha b hb hab
  exact D.block_disjoint hE
    (Finset.mem_range.mp (Finset.mem_of_mem_erase (hT ha)))
    (Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hb))) hab

/-- **The index set is recovered**: `classIndex` of a class member is its `T`.
A non-broken block contained in `M` must be one of the blocks of `T`, because
the blocks are pairwise disjoint and nonempty. -/
theorem classIndex_eq {E j0 : ℕ} (hE : E ∣ D.n) (hE0 : 0 < E)
    (hj0 : j0 < D.blockCount E) {T : Finset ℕ} {R : Finset F}
    (hT : T ⊆ (range (D.blockCount E)).erase j0) (hR : R ⊆ D.block E j0) :
    D.classIndex E j0 (T.biUnion (D.block E) ∪ R) = T := by
  classical
  ext j
  simp only [classIndex, Finset.mem_filter]
  constructor
  · rintro ⟨hjmem, hsub⟩
    by_contra hjT
    have hjne : j ≠ j0 := Finset.ne_of_mem_erase hjmem
    have hju : j < D.blockCount E := Finset.mem_range.mp (Finset.mem_of_mem_erase hjmem)
    obtain ⟨x, hx⟩ := D.block_nonempty (d := E) (j := j) hE0
    rcases Finset.mem_union.mp (hsub hx) with hxb | hxR
    · obtain ⟨j', hj', hxj'⟩ := Finset.mem_biUnion.mp hxb
      have hj'ne : j' ≠ j := fun h => hjT (h ▸ hj')
      have hj'u : j' < D.blockCount E :=
        Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj'))
      exact (Finset.disjoint_left.mp (D.block_disjoint hE hj'u hju hj'ne)) hxj' hx
    · exact (Finset.disjoint_left.mp (D.block_disjoint hE hju hj0 hjne)) hx (hR hxR)
  · intro hjT
    refine ⟨hT hjT, ?_⟩
    intro x hx
    exact Finset.mem_union_left _ (Finset.mem_biUnion.mpr ⟨j, hjT, hx⟩)

/-- **The block part contributes `|T|·E` points.** -/
theorem card_of_decomposition {E j0 : ℕ} (hE : E ∣ D.n) (hE0 : 0 < E)
    (hj0 : j0 < D.blockCount E) {T : Finset ℕ} {R : Finset F}
    (hT : T ⊆ (range (D.blockCount E)).erase j0) (hR : R ⊆ D.block E j0) :
    (T.biUnion (D.block E) ∪ R).card = R.card + T.card * E := by
  classical
  rw [Finset.card_union_of_disjoint (D.disjoint_biUnion_broken hE hE0 hj0 hT hR),
    Finset.card_biUnion (D.pairwiseDisjoint_block (j0 := j0) hE hT)]
  rw [Finset.sum_congr rfl fun _j hj =>
    D.card_block hE (Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)))]
  rw [Finset.sum_const, smul_eq_mul, Nat.add_comm]

/-- **Full blocks are invisible to `E_q`** for `q < E`, so the syndrome of a
class member is the syndrome of its broken part. -/
theorem Ew_eq_of_decomposition {E q j0 : ℕ} (hE : E ∣ D.n) (hE0 : 0 < E)
    (hqE : q < E) (hj0 : j0 < D.blockCount E) {T : Finset ℕ} {R : Finset F}
    (hT : T ⊆ (range (D.blockCount E)).erase j0) (hR : R ⊆ D.block E j0) :
    Rigidity.Ew q (T.biUnion (D.block E) ∪ R) = Rigidity.Ew q R :=
  D.Ew_union_blocks hE hqE
    (fun _j hj => Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)))
    (D.disjoint_biUnion_broken hE hE0 hj0 hT hR)

/-! ## 3. The broken part is pinned

This is the step that had to be re-derived.  `|R ∖ R'| ≤ |R|` is useless — `|R|`
reaches `E − 1 > q`.  The bound that works uses both containments at once. -/

/-- **The symmetric defect bound.**  `R ∖ R'` lies inside `R` and inside
`K ∖ R'`, so `2·|R ∖ R'| ≤ |R| + (E − |R'|) = E`. -/
theorem card_sdiff_broken_le {E j0 : ℕ} (hE : E ∣ D.n) (hj0 : j0 < D.blockCount E)
    {R R' : Finset F} (hR : R ⊆ D.block E j0) (hR' : R' ⊆ D.block E j0)
    (hcard : R.card = R'.card) : 2 * (R \ R').card ≤ E := by
  classical
  have h1 : (R \ R').card ≤ R.card := Finset.card_le_card Finset.sdiff_subset
  have h2 : R \ R' ⊆ D.block E j0 \ R' := by
    intro x hx
    rw [Finset.mem_sdiff] at hx ⊢
    exact ⟨hR hx.1, hx.2⟩
  have h3 : (D.block E j0 \ R').card = E - R'.card := by
    rw [Finset.card_sdiff, Finset.inter_eq_left.mpr hR', D.card_block hE hj0]
  have h4 : (R \ R').card ≤ E - R'.card := by
    rw [← h3]; exact Finset.card_le_card h2
  have h5 : R'.card ≤ E := by
    rw [← D.card_block hE hj0]; exact Finset.card_le_card hR'
  omega

/-- **The broken part is pinned.**  Two proper parts of the same block with the
same size and the same degree-`q` syndrome are equal, as soon as `E ≤ 2q` and
the Newton hypothesis holds.  This is `Defect.eq_of_card_sdiff_le` fed by the
symmetric defect bound. -/
theorem R_pinned {E q j0 : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hE : E ∣ D.n) (hj0 : j0 < D.blockCount E) (hE2 : E ≤ 2 * q)
    {R R' : Finset F} (hR : R ⊆ D.block E j0) (hR' : R' ⊆ D.block E j0)
    (hcard : R.card = R'.card) (hEw : Rigidity.Ew q R = Rigidity.Ew q R') :
    R = R' := by
  have hdef := D.card_sdiff_broken_le hE hj0 hR hR' hcard
  exact eq_of_card_sdiff_le hchar hcard hEw (by omega)

/-! ## 4. The ceiling -/

/-- **THE `𝔊_E` CLASS CEILING.**

Inside one syndrome fibre, the class `𝔊_E` with broken block `j₀` has at most
`C(u − 1, m/E)` members, `u = n/E`.

The map is `M ↦ classIndex M`: it lands in the `(m/E)`-subsets of the `u − 1`
non-broken block indices, and it is injective because the broken part is pinned
(`R_pinned`) once the index set is known.

Hypotheses: `q < E ≤ 2q` (both satisfied by `E = d₀ q`, see
`card_le_choose_d0`) and the Newton condition, which `Defect.charCond_of_charP`
discharges on any field of characteristic `> q` — the prize field included. -/
theorem card_le_choose {E q j0 m : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0)
    (hE : E ∣ D.n) (hqE : q < E) (hE2 : E ≤ 2 * q) (hj0 : j0 < D.blockCount E)
    {z : Fin q → F} {S : Finset (Finset F)}
    (hS : ∀ M ∈ S, M ∈ D.fibre m q z ∧ D.InCosetClass E j0 M) :
    S.card ≤ (D.blockCount E - 1).choose (m / E) := by
  classical
  have hE0 : 0 < E := by omega
  -- every member has index set of size `m / E`
  have hidx : ∀ M ∈ S, (D.classIndex E j0 M).card = m / E := by
    intro M hM
    obtain ⟨hfib, hcls⟩ := hS M hM
    obtain ⟨T, R, hT, hR, hRne, rfl⟩ := hcls
    obtain ⟨⟨-, hcard⟩, -⟩ := D.mem_fibre.mp hfib
    rw [D.classIndex_eq hE hE0 hj0 hT hR]
    have hRlt : R.card < E := by
      rw [← D.card_block hE hj0]
      exact Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hR, hRne⟩)
    have hm : R.card + T.card * E = m := by
      rw [← D.card_of_decomposition hE hE0 hj0 hT hR]; exact hcard
    rw [← hm, Nat.add_mul_div_right _ _ hE0, Nat.div_eq_of_lt hRlt, Nat.zero_add]
  -- the map lands in the right powerset
  have hmaps : Set.MapsTo (D.classIndex E j0) (S : Set (Finset F))
      (((range (D.blockCount E)).erase j0).powersetCard (m / E) :
        Set (Finset ℕ)) := by
    intro M hM
    exact Finset.mem_coe.mpr (Finset.mem_powersetCard.mpr
      ⟨D.classIndex_subset E j0 M, hidx M (Finset.mem_coe.mp hM)⟩)
  -- and it is injective, because the broken part is pinned
  have hinj : Set.InjOn (D.classIndex E j0) (S : Set (Finset F)) := by
    intro M hM M' hM' heq
    obtain ⟨hfib, hcls⟩ := hS M (Finset.mem_coe.mp hM)
    obtain ⟨hfib', hcls'⟩ := hS M' (Finset.mem_coe.mp hM')
    obtain ⟨T, R, hT, hR, hRne, rfl⟩ := hcls
    obtain ⟨T', R', hT', hR', hRne', rfl⟩ := hcls'
    obtain ⟨⟨-, hcard⟩, hz⟩ := D.mem_fibre.mp hfib
    obtain ⟨⟨-, hcard'⟩, hz'⟩ := D.mem_fibre.mp hfib'
    rw [D.classIndex_eq hE hE0 hj0 hT hR, D.classIndex_eq hE hE0 hj0 hT' hR'] at heq
    subst heq
    have hRcard : R.card = R'.card := by
      have h1 : R.card + T.card * E = m := by
        rw [← D.card_of_decomposition hE hE0 hj0 hT hR]; exact hcard
      have h2 : R'.card + T.card * E = m := by
        rw [← D.card_of_decomposition hE hE0 hj0 hT' hR']; exact hcard'
      omega
    have hEwR : Rigidity.Ew q R = Rigidity.Ew q R' := by
      rw [← D.Ew_eq_of_decomposition hE hE0 hqE hj0 hT hR,
        ← D.Ew_eq_of_decomposition hE hE0 hqE hj0 hT' hR', hz, hz']
    rw [D.R_pinned hchar hE hj0 hE2 hR hR' hRcard hEwR]
  calc S.card
      ≤ (((range (D.blockCount E)).erase j0).powersetCard (m / E)).card :=
        Finset.card_le_card_of_injOn _ hmaps hinj
    _ = (((range (D.blockCount E)).erase j0).card).choose (m / E) :=
        Finset.card_powersetCard _ _
    _ = (D.blockCount E - 1).choose (m / E) := by
        rw [Finset.card_erase_of_mem (Finset.mem_range.mpr hj0), Finset.card_range]

/-- **The ceiling at `E = d₀ q`**, the block size the no-go actually uses: `d₀`
satisfies both side conditions, `q < d₀ q ≤ 2q`. -/
theorem card_le_choose_d0 {q j0 m : ℕ} (hq : 1 ≤ q)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ q → (k : F) ≠ 0) (hEn : d0 q ≤ D.n)
    (hj0 : j0 < D.blockCount (d0 q)) {z : Fin q → F} {S : Finset (Finset F)}
    (hS : ∀ M ∈ S, M ∈ D.fibre m q z ∧ D.InCosetClass (d0 q) j0 M) :
    S.card ≤ (D.blockCount (d0 q) - 1).choose (m / d0 q) :=
  D.card_le_choose hchar (D.d0_dvd hEn) (lt_d0 q) (d0_le_two_mul hq) hj0 hS

end Smooth

/-! ## 5. At the prize parameters

`n = 2^20`, `m = 2^19 − 4096 = 520192`, `q = 4096`, so `E = d₀(4096) = 8192`,
`u = 128`, `m/E = 63` and the broken part has `|R| = m − 63·8192 = 4096 = E − q`
exactly, as the no-go derivation predicted.  Over any field of characteristic
`> 4096` — the prize field by ~116 bits — the class ceiling is `C(127, 63)`. -/

section Prize

variable {p : ℕ} [CharP F p]

/-- **`C(127, 63)`, on the prize field.**  The `u_min = 128` step of the no-go,
machine-checked: over any field of characteristic `> 4096`, a degree-`4096`
syndrome fibre of the `2^20`-point smooth domain meets the class `𝔊_{8192}` in
at most `C(127, 63) ≈ 2^123.17` sets — `4.83` bits below the challenge budget
`ε*·|F| = 2^128`. -/
theorem Smooth.card_le_choose_prize (D : Smooth F) (hv : D.v = 20) (hp : 4096 < p)
    {j0 : ℕ} (hj0 : j0 < 128) {z : Fin 4096 → F} {S : Finset (Finset F)}
    (hS : ∀ M ∈ S, M ∈ D.fibre 520192 4096 z ∧ D.InCosetClass 8192 j0 M) :
    S.card ≤ Nat.choose 127 63 := by
  have hn : D.n = 1048576 := by rw [Smooth.n, hv]; norm_num
  have hE : (8192 : ℕ) ∣ D.n := by rw [hn]; norm_num
  have hbc : D.blockCount 8192 = 128 := by rw [Smooth.blockCount, hn]
  have hj0' : j0 < D.blockCount 8192 := by rw [hbc]; exact hj0
  have h := D.card_le_choose (q := 4096) (E := 8192) (m := 520192)
    (charCond_of_charP hp) hE (by norm_num) (by norm_num) hj0' hS
  rw [hbc] at h
  simpa using h

/-- The symmetry `C(127,63) = C(127,64)` — the two ways `ROUTES.md` §R5 writes
the `u = 128` step. -/
theorem choose_127_63_eq : Nat.choose 127 63 = Nat.choose 127 64 := by
  have h : (127 : ℕ) - 63 = 64 := by norm_num
  rw [← h, Nat.choose_symm (by norm_num)]

end Prize

end Proxigap.Domain
