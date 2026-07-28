/-
# Proxigap.Domain.Interleave — the `m` in the grand list challenge is free

[ABF26] Theorem 4.7 ([Jo26]) says MCA does not see interleaving at all:

```text
        ε_mca(C^{≡t}, δ)  =  ε_mca(C, δ) .
```

**Prior art, which this module originally failed to cite.**  Interleaving was
already known not to change list-decodability: [GGR11] (Gopalan–Guruswami–
Raghavendra, SIAM J. Comput. 40(5), 2011, Thm. 2.5) proves for *every* code, with
*no* field-size hypothesis, a bound independent of `m`; [ABF26] restates it as
**Lemma 2.10**, four lines after the Definition 2.9 this repository formalizes,
and records `|Λ(C,δ)| ≤ |Λ(C^{≡m},δ)| ≤ |Λ(C,δ)|^m` as immediate — the second of
which is `listSize_le_interleave` below.  `Proxigap/Interleaving.lean:21` in this
repository already cited "GGR11 / Lemma 2.10 of [ABF26]".  For Reed–Solomon,
WHIR (ePrint 2024/1586, Lem. 4.4) identifies `C^k` with `RS[K,L,m]` over a degree-
`k` extension and inherits the Johnson list bound unchanged, again with no field
condition.

**What this module adds** is the *loss-free* version.  [GGR11]'s factor
`binom(b+r,r)·ℓ^{r−1}` has `r = ⌈log(δ_min/η)⌉` and so blows up as `δ → δ_min` —
useless at the near-capacity radii the prize cares about — and [ABF26]'s
discussion "The effect of interleaving" explicitly asks whether Lemma 2.10 is
tight.  For **F-linear** `C` the factor disappears entirely in the small-list
regime.

## The reduction

One direction is free: a base word repeated `m` times has at least the base
list, so `|Λ(C, δ)| ≤ |Λ(C^{≡m}, δ)|` (`listSize_le_interleave`).

The other direction is a **random linear combination of the slots**.  Given `N`
distinct interleaved codewords in the ball around `f`, pick `γ ∈ F^m` and send
`c ↦ ⟨γ, c⟩ = Σ_j γ_j c_j`.  This lands in `C` because `C` is a subspace, and it
preserves agreement, because agreement of the *tuples* at a point is agreement of
every slot.  So the only thing to arrange is that `⟨γ, ·⟩` stays **injective** on
the `N` codewords.

For a fixed pair `c ≠ c'` the bad `γ` are those killing a fixed nonzero vector,
a hyperplane of size `|F|^{m−1}`.  There are fewer than `N(N−1)` ordered pairs,
so a good `γ` exists as soon as

```text
        N·(N − 1)  <  |F| .
```

## Why the prize's regime is exactly the right one

To break the challenge one needs `N > ε*·|F|`, so it suffices to run the argument
at `N = ⌊ε*·|F|⌋ + 1`, and the condition becomes `≈ (ε*·|F|)² < |F|`, i.e.

```text
        ε*² · |F|  <  1 ,       at ε* = 2^{−128}:      |F| < 2^256 .
```

`ε*²·|F| < 1 ⟺ |F| < 2^256` is one line of arithmetic, not a measurement, and
the agreement with [ABF26]'s deployment restriction `|F| < 2^256` is mostly that
both are "128 doubled" — not evidence that the paper's regime was chosen for this
reason.  At the *actual* prize parameters (`|F| ≈ 2^128`, so `ε*·|F| = 1`) one has
`N = 2` and the side condition is vacuous, so the `2^256` boundary is one the
prize never approaches.  The honest form of the result is a **dichotomy**: for
F-linear `C`, either `|Λ(C^{≡m},δ)| ≤ |Λ(C,δ)|` or `|Λ(C^{≡m},δ)| ≥ √|F|`, and the
challenge budget is far below `√|F|`, so the second branch already fails the
challenge.  The remaining observation is only that
`ε² |F| < 1 ⟺ ε·|F| < √|F|`, so "the budget is below the square root of the
field" and "a pairwise union bound closes" are the same inequality.

## Consequence

`listBoundHoldsFor_interleave_of_base`: in that regime a list bound for the
**base** code gives one for `C^{≡m}`, for every `m`.  With
`listBoundHoldsFor_base_of_interleave` (the free direction) the two challenges
coincide, so **the `m` in the grand list-decoding challenge may be deleted** —
the list analogue of Theorem 4.7, and it explains why the paper could afford to
call `m` "a constant" without the constant ever appearing in a bound.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.PerCode
import Proxigap.Domain.MCA

namespace Proxigap.Domain

open Finset

section Combine

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F}

/-- `⟨γ, c⟩ = Σ_j γ_j c_j`: collapse an interleaved word to a single word. -/
def combine {m : ℕ} (γ : Fin m → F) (c : ↥L → Fin m → F) : ↥L → F :=
  fun i => ∑ j, γ j * c i j

omit [Fintype F] [DecidableEq F] in
/-- The collapse of a codeword is a codeword: `C` is a subspace. -/
theorem combine_mem {m : ℕ} (C : Submodule F (↥L → F)) (γ : Fin m → F)
    {c : ↥L → Fin m → F} (hc : c ∈ Proxigap.interleave (C : Set (↥L → F)) m) :
    combine γ c ∈ (C : Set (↥L → F)) := by
  have : combine γ c = ∑ j : Fin m, γ j • (fun i => c i j) := by
    funext i
    simp [combine, Finset.sum_apply]
  rw [this]
  exact C.sum_mem fun j _ => C.smul_mem _ (hc j)

omit [Fintype F] [DecidableEq F] in
/-- Agreement of the tuples is agreement of every slot, hence of the collapse. -/
theorem combine_apply_eq {m : ℕ} (γ : Fin m → F) {c c' : ↥L → Fin m → F} {i : ↥L}
    (h : c i = c' i) : combine γ c i = combine γ c' i := by
  simp only [combine, h]

/-! ## 1. Most `γ` separate a fixed pair -/

/-- **The bad set of a pair is a hyperplane.**  If `c ≠ c'` then the `γ` with
`⟨γ,c⟩ = ⟨γ,c'⟩` are killed by one nonzero linear condition, so there are at most
`|F|^{m−1}` of them. -/
theorem card_filter_combine_eq_le {m : ℕ} {c c' : ↥L → Fin m → F} (hne : c ≠ c') :
    ((univ : Finset (Fin m → F)).filter fun γ => combine γ c = combine γ c').card
      ≤ Fintype.card F ^ (m - 1) := by
  classical
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  obtain ⟨j₀, hj₀⟩ := Function.ne_iff.mp hi₀
  have hd : c i₀ j₀ - c' i₀ j₀ ≠ 0 := sub_ne_zero.mpr hj₀
  have hcard : Fintype.card { j : Fin m // j ≠ j₀ } = m - 1 := by
    have h1 : Fintype.card { j : Fin m // j = j₀ } = 1 := by
      simp
    have h2 := Fintype.card_subtype_compl (p := fun j : Fin m => j = j₀)
    simp only [h1, Fintype.card_fin] at h2
    simp [h2]
  rw [← hcard, ← Fintype.card_fun]
  refine Finset.card_le_card_of_injOn
    (fun γ => fun j : { j : Fin m // j ≠ j₀ } => γ (j : Fin m))
    (fun _ _ => Finset.mem_univ _) ?_
  intro γ hγ γ' hγ' heq
  have hγe : combine γ c = combine γ c' := (Finset.mem_filter.mp hγ).2
  have hγ'e : combine γ' c = combine γ' c' := (Finset.mem_filter.mp hγ').2
  -- off `j₀` the two agree; the linear condition then pins the `j₀` coordinate
  have hoff : ∀ j : Fin m, j ≠ j₀ → γ j = γ' j := fun j hj =>
    congrFun heq ⟨j, hj⟩
  have key : ∀ η : Fin m → F, combine η c = combine η c' →
      η j₀ * (c i₀ j₀ - c' i₀ j₀)
        = - ∑ j ∈ univ.erase j₀, η j * (c i₀ j - c' i₀ j) := by
    intro η hη
    have h0 : ∑ j, η j * (c i₀ j - c' i₀ j) = 0 := by
      have := congrFun hη i₀
      simp only [combine] at this
      rw [← sub_eq_zero, ← Finset.sum_sub_distrib] at this
      simpa [mul_sub] using this
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ j₀)] at h0
    exact eq_neg_of_add_eq_zero_left h0
  have h1 := key γ hγe
  have h2 := key γ' hγ'e
  have hsum : ∑ j ∈ univ.erase j₀, γ j * (c i₀ j - c' i₀ j)
      = ∑ j ∈ univ.erase j₀, γ' j * (c i₀ j - c' i₀ j) :=
    Finset.sum_congr rfl fun j hj => by
      rw [hoff j (Finset.ne_of_mem_erase hj)]
  have hj0 : γ j₀ = γ' j₀ := by
    have : γ j₀ * (c i₀ j₀ - c' i₀ j₀) = γ' j₀ * (c i₀ j₀ - c' i₀ j₀) := by
      rw [h1, h2, hsum]
    exact mul_right_cancel₀ hd this
  funext j
  by_cases hj : j = j₀
  · rw [hj, hj0]
  · exact hoff j hj

/-! ## 2. A separating combination exists -/

/-- **`N(N−1) < |F|` buys a separating `γ`.**  Fewer than `N(N−1)` ordered pairs,
each ruling out at most `|F|^{m−1}` of the `|F|^m` combinations. -/
theorem exists_injOn_combine {m : ℕ} (hm : 0 < m) (S : Finset (↥L → Fin m → F))
    (hS : S.card * (S.card - 1) < Fintype.card F) :
    ∃ γ : Fin m → F, Set.InjOn (combine γ) (S : Set (↥L → Fin m → F)) := by
  classical
  set Bad : Finset (Fin m → F) :=
    S.offDiag.biUnion fun p =>
      (univ : Finset (Fin m → F)).filter fun γ => combine γ p.1 = combine γ p.2 with hBad
  have hcardBad : Bad.card < Fintype.card (Fin m → F) := by
    have hbu : Bad.card ≤ ∑ _p ∈ S.offDiag, Fintype.card F ^ (m - 1) := by
      refine le_trans (Finset.card_biUnion_le) (Finset.sum_le_sum fun p hp => ?_)
      exact card_filter_combine_eq_le (Finset.mem_offDiag.mp hp).2.2
    rw [Finset.sum_const, Finset.offDiag_card, smul_eq_mul] at hbu
    have hFm : Fintype.card (Fin m → F) = Fintype.card F ^ m := by
      simp
    have hsplit : Fintype.card F ^ m
        = Fintype.card F * Fintype.card F ^ (m - 1) := by
      conv_lhs => rw [show m = 1 + (m - 1) by omega]
      rw [pow_add, pow_one]
    have hpos : 0 < Fintype.card F ^ (m - 1) := pow_pos Fintype.card_pos _
    rw [hFm, hsplit]
    refine lt_of_le_of_lt hbu ((Nat.mul_lt_mul_right hpos).mpr ?_)
    rw [show S.card * S.card - S.card = S.card * (S.card - 1) from by
      rw [Nat.mul_sub, Nat.mul_one]]
    exact hS
  obtain ⟨γ, hγ⟩ : ∃ γ : Fin m → F, γ ∉ Bad := by
    by_contra hcon
    rw [not_exists] at hcon
    have hsub : (univ : Finset (Fin m → F)) ⊆ Bad := fun γ _ => not_not.mp (hcon γ)
    have hle := Finset.card_le_card hsub
    rw [Finset.card_univ] at hle
    omega
  refine ⟨γ, fun c hc c' hc' heq => ?_⟩
  by_contra hne
  exact hγ (Finset.mem_biUnion.mpr ⟨(c, c'),
    Finset.mem_offDiag.mpr ⟨hc, hc', hne⟩,
    Finset.mem_filter.mpr ⟨Finset.mem_univ _, heq⟩⟩)

/-! ## 3. The transfer -/

/-- **The interleaved list collapses to a base list.**  If some received word has
`N` interleaved codewords within `δ` and `N(N−1) < |F|`, then some *base* word has
`N` codewords within `δ`. -/
theorem exists_base_of_le_listSize_interleave (C : Submodule F (↥L → F))
    {m N : ℕ} {δ : ℚ} (hm : 0 < m) (f : ↥L → Fin m → F)
    (hN : N * (N - 1) < Fintype.card F)
    (hle : N ≤ Proxigap.listSize (Proxigap.interleave (C : Set (↥L → F)) m) δ f) :
    ∃ f₀ : ↥L → F, N ≤ Proxigap.listSize (C : Set (↥L → F)) δ f₀ := by
  classical
  set Λ : Set (↥L → Fin m → F) :=
    {c ∈ Proxigap.interleave (C : Set (↥L → F)) m | Proxigap.relDist f c ≤ δ} with hΛ
  have hfin : Λ.Finite := Set.toFinite _
  have hcardeq : hfin.toFinset.card = Λ.ncard := by
    rw [← Set.ncard_coe_finset, hfin.coe_toFinset]
  obtain ⟨S, hSsub, hScard⟩ : ∃ S ⊆ hfin.toFinset, S.card = N :=
    Finset.exists_subset_card_eq (by rw [hcardeq]; exact hle)
  obtain ⟨γ, hγ⟩ := exists_injOn_combine hm S (by rw [hScard]; exact hN)
  refine ⟨combine γ f, ?_⟩
  have hmap : ∀ c ∈ S, combine γ c ∈
      {u ∈ (C : Set (↥L → F)) | Proxigap.relDist (combine γ f) u ≤ δ} := by
    intro c hc
    obtain ⟨hcC, hcd⟩ := hfin.mem_toFinset.mp (hSsub hc)
    refine ⟨combine_mem C γ hcC, le_trans ?_ hcd⟩
    have hsub : ((univ : Finset ↥L).filter fun i => combine γ f i ≠ combine γ c i)
        ⊆ (univ : Finset ↥L).filter fun i => f i ≠ c i := by
      intro i hi
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      exact fun hfc => hi (combine_apply_eq γ hfc)
    rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div]
    gcongr
  calc N = S.card := hScard.symm
    _ = (S.image (combine γ)).card := (Finset.card_image_of_injOn hγ).symm
    _ = ((S.image (combine γ) : Finset (↥L → F)) : Set (↥L → F)).ncard :=
        (Set.ncard_coe_finset _).symm
    _ ≤ _ := Set.ncard_le_ncard (by
        intro u hu
        obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hu)
        exact hmap c hc) (Set.toFinite _)

omit [Field F] in
/-- **The free direction.**  Repeating a base word `m` times has at least the
base list: the constant tuples inject. -/
theorem listSize_le_interleave (C : Set (↥L → F)) {m : ℕ} {δ : ℚ} (hm : 0 < m)
    (f₀ : ↥L → F) :
    Proxigap.listSize C δ f₀
      ≤ Proxigap.listSize (Proxigap.interleave C m) δ (fun i _ => f₀ i) := by
  classical
  refine Set.ncard_le_ncard_of_injOn (fun c i (_ : Fin m) => c i) ?_ ?_ (Set.toFinite _)
  · rintro c ⟨hc, hd⟩
    refine ⟨fun _j => hc, ?_⟩
    have hfe : ((univ : Finset ↥L).filter
        fun i : ↥L => (fun i : ↥L => fun _ : Fin m => f₀ i) i
          ≠ (fun i : ↥L => fun _ : Fin m => c i) i)
        = (univ : Finset ↥L).filter fun i : ↥L => f₀ i ≠ c i := by
      refine Finset.filter_congr fun i _ => ?_
      exact ⟨fun hne heq => hne (funext fun _ => heq),
        fun hne heq => hne (congrFun heq ⟨0, hm⟩)⟩
    rw [Proxigap.relDist_eq_div] at hd ⊢
    rw [hfe]
    exact hd
  · intro c _ c' _ heq
    exact funext fun i => congrFun (congrFun heq i) ⟨0, hm⟩

end Combine

/-! ## 4. The `m` in the grand list challenge is free -/

section Challenge

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The list challenge does not see interleaving** — the analogue of
[ABF26] Theorem 4.7 (`ε_mca(C^{≡t},δ) = ε_mca(C,δ)`) on the list side.

If every *base* word has list at most `ε·|F|`, then so does every *interleaved*
word, for every `m` — provided the budget admits an integer `N` with
`ε·|F| < N ≤ ε·|F| + 1` (i.e. `N = ⌊ε·|F|⌋ + 1`) satisfying `N(N−1) < |F|`.

That side condition is the prize's own regime: it says `ε·|F|` sits below
`√|F|`, which at `ε* = 2^{−128}` is `|F| < 2^256`. -/
theorem listBoundHoldsFor_interleave_of_base {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hm : 0 < m) {N : ℕ}
    (hN : N * (N - 1) < Fintype.card F)
    (hNlow : (N : ℚ) - 1 ≤ ε * (Fintype.card F : ℚ))
    (hNbig : ε * (Fintype.card F : ℚ) < (N : ℚ))
    (hbase : ∀ f₀ : ↥L → F,
      (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ) ≤ ε * (Fintype.card F : ℚ)) :
    ListBoundHoldsFor F L k m δ ε := by
  classical
  intro f
  by_contra hcon
  rw [not_le] at hcon
  have hNle : N ≤ Proxigap.listSize
      (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f := by
    have h1 : ((N : ℕ) : ℚ)
        < (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f : ℚ) + 1 := by
      have := lt_of_le_of_lt hNlow hcon
      linarith
    have h2 : (N : ℕ)
        < Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f + 1 := by
      exact_mod_cast h1
    omega
  obtain ⟨f₀, hf₀⟩ := exists_base_of_le_listSize_interleave (rsSubmodule L k) hm f hN
    (by rwa [coe_rsSubmodule])
  rw [coe_rsSubmodule] at hf₀
  have hq : ((N : ℕ) : ℚ) ≤ (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ) := by
    exact_mod_cast hf₀
  linarith [hbase f₀]

/-- **The other direction, unconditionally.**  A list bound for `C^{≡m}` is one
for the base code. -/
theorem listBoundHoldsFor_base_of_interleave {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hm : 0 < m) (h : ListBoundHoldsFor F L k m δ ε) (f₀ : ↥L → F) :
    (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ) ≤ ε * (Fintype.card F : ℚ) := by
  refine le_trans ?_ (h (fun i _ => f₀ i))
  exact_mod_cast listSize_le_interleave (Proxigap.RSCode F L k) hm f₀

/-- **The reduction, in one statement.**  In the regime `N(N−1) < |F|` with
`ε·|F| < N`, the grand list-decoding challenge for `C^{≡m}` is *exactly* the one
for `C`.  So the `m` may be deleted from the challenge. -/
theorem listBoundHoldsFor_iff_base {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hm : 0 < m) {N : ℕ}
    (hN : N * (N - 1) < Fintype.card F)
    (hNlow : (N : ℚ) - 1 ≤ ε * (Fintype.card F : ℚ))
    (hNbig : ε * (Fintype.card F : ℚ) < (N : ℚ)) :
    ListBoundHoldsFor F L k m δ ε
      ↔ ∀ f₀ : ↥L → F,
          (Proxigap.listSize (Proxigap.RSCode F L k) δ f₀ : ℚ)
            ≤ ε * (Fintype.card F : ℚ) :=
  ⟨fun h => listBoundHoldsFor_base_of_interleave hm h,
   listBoundHoldsFor_interleave_of_base hm hN hNlow hNbig⟩

end Challenge

end Proxigap.Domain
