/-
# Proxigap.Domain.WorstCase — an unconditional bound on the *actual* challenge quantity

Gap `G-WORSTCASE` of `Proxigap/Domain/GAPS.md`.

`Proxigap.Domain.Dictionary` showed that `Λ_max` is a **strict** lower bound on
`max_f |Λ(RS_k, δ, f)|` — the quantity the grand challenge is about — so every
upper bound in this directory was, until now, about the wrong object.  This
module gives one about the right object.

## The bound

Two distinct codewords of `RS[F, μ_n, k]` agree with each other on at most
`k − 1` points, so their agreement sets with a common received word meet in at
most `k − 1` points.  Hence no `k`-subset of the domain lies in two of them,
the `k`-subsets they contain are disjoint families, and

```text
        |Λ(RS_k, δ, f)|  ·  C(m, k)   ≤   C(n, k) ,        m = (1−δ)n .
```

`listSize_mul_choose_le` — **for every received word `f`**, with no
characteristic hypothesis, no primality, and no restriction to radii below
Johnson.

Chained with `Dictionary.card_fibre_le_listSize` this brackets the challenge:

```text
        Λ_max(m, m−k)   ≤   max_f |Λ(RS_k, δ, f)|   ≤   C(n,k) / C(m,k) .
```

## Honest accounting

The bound is a **packing** bound: it uses only that the code has minimum
distance `> n − k`, i.e. only the metric structure, which is exactly the
information `JOHNSON.THREE.CONSTRAINTS` says is capped at `√ρ − ρ`.  It is
therefore *unconditional and exponential* — `C(n,k)/C(m,k) ≈ 2^{n(H(ρ) −
μH(ρ/μ))}` with `μ = m/n` — in the same way `IT.INJECTIVITY` is, and it does
not answer the challenge.

What it does is put a first proved ceiling on the object that matters, in the
same vocabulary as the rest of the directory, so that later work has something
to improve rather than nothing.  Measured slack at the smallest interesting
point (`experiments/dictionary_lambda_max_vs_list.py`): at
`p = 97, n = 16, k = 2, m = 4` the bound is `C(16,2)/C(4,2) = 20`, the true
worst case is `7`, and `Λ_max` is `4`.

Standard axioms; zero `sorry`.
-/
import Proxigap.Domain.Dictionary
import Proxigap.Domain.Duality

namespace Proxigap.Domain

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F) [Fintype F]

variable {α : Type*} [DecidableEq α]

/-- The agreement set of a received word with a codeword.  Stated for an
arbitrary symbol alphabet so that the packing bound below applies to the
interleaved code as well as the base one. -/
def agreementSet (f c : ↥D.pts → α) : Finset ↥D.pts :=
  univ.filter (fun i => f i = c i)

omit [Fintype F] in
/-- Distance `≤ (n−m)/n` means agreement `≥ m`. -/
theorem card_agreementSet_ge {m : ℕ} (hm : m ≤ D.n) {f c : ↥D.pts → α}
    (h : Proxigap.relDist f c ≤ ((D.n - m : ℕ) : ℚ) / (D.n : ℚ)) :
    m ≤ (D.agreementSet f c).card := by
  classical
  have hcardι : Fintype.card ↥D.pts = D.n := by rw [Fintype.card_coe, card_pts]
  have hn : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast D.n_pos
  have hsum := Proxigap.card_ne_add_card_eq f c
  rw [hcardι] at hsum
  rw [Proxigap.relDist_eq_div, hcardι, div_le_div_iff_of_pos_right hn] at h
  have hne : (univ.filter fun i => f i ≠ c i).card ≤ D.n - m := by exact_mod_cast h
  have : (D.agreementSet f c).card = (univ.filter fun i : ↥D.pts => f i = c i).card := rfl
  rw [this]
  omega

omit [Fintype F] in
/-- **The metric fact, and the only one.**  Two *distinct* codewords agree with
a common received word on sets meeting in fewer than `k` points, because two
distinct polynomials of degree `< k` agree on at most `k − 1` points. -/
theorem card_inter_agreementSet_lt {k : ℕ} (f : ↥D.pts → F) {c c' : ↥D.pts → F}
    (hc : c ∈ Proxigap.RSCode F D.pts k) (hc' : c' ∈ Proxigap.RSCode F D.pts k)
    (hne : c ≠ c') :
    (D.agreementSet f c ∩ D.agreementSet f c').card < k := by
  classical
  obtain ⟨R, hRdeg, hR⟩ := hc
  obtain ⟨R', hR'deg, hR'⟩ := hc'
  have hRne : R - R' ≠ 0 := by
    intro h0
    exact hne (funext fun i => by rw [hR i, hR' i, sub_eq_zero.mp h0])
  have hdlt : (R - R').degree < (k : WithBot ℕ) :=
    lt_of_le_of_lt (degree_sub_le R R') (max_lt hRdeg hR'deg)
  have hnd : (R - R').natDegree < k := by
    have := degree_eq_natDegree hRne ▸ hdlt
    exact_mod_cast this
  -- the intersection injects into the roots of `R − R'`
  have hsub : (D.agreementSet f c ∩ D.agreementSet f c').image (fun i : ↥D.pts => (i : F))
      ⊆ (R - R').roots.toFinset := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    have h1 : f i = c i := (Finset.mem_filter.mp (Finset.mem_inter.mp hi).1).2
    have h2 : f i = c' i := (Finset.mem_filter.mp (Finset.mem_inter.mp hi).2).2
    have : (R - R').eval (i : F) = 0 := by
      rw [eval_sub, ← hR i, ← hR' i, ← h1, ← h2, sub_self]
    simpa [Multiset.mem_toFinset, mem_roots, hRne] using this
  have hinj : ((D.agreementSet f c ∩ D.agreementSet f c').image
      (fun i : ↥D.pts => (i : F))).card
      = (D.agreementSet f c ∩ D.agreementSet f c').card :=
    Finset.card_image_of_injective _ Subtype.val_injective
  calc (D.agreementSet f c ∩ D.agreementSet f c').card
      = ((D.agreementSet f c ∩ D.agreementSet f c').image
          (fun i : ↥D.pts => (i : F))).card := hinj.symm
    _ ≤ (R - R').roots.toFinset.card := Finset.card_le_card hsub
    _ ≤ Multiset.card (R - R').roots := (R - R').roots.toFinset_card_le
    _ ≤ (R - R').natDegree := (R - R').card_roots'
    _ < k := hnd

/-- **The packing bound on the worst-case list size** (`G-WORSTCASE`).

**Prior art.**  This is the classical *counting/packing* bound of design theory —
a family of `a`-subsets pairwise meeting in `< k` points has at most
`C(n,k)/C(a,k)` members (Johnson 1962; Schönheim 1966) — and the classical
floored Johnson–Schönheim form is **strictly sharper**.  The identical
interpolation argument for MDS codes is Guruswami–Håstad–Sudan–Zuckerman,
*Combinatorial Bounds for List Decoding*, IEEE-IT 48(5), 2002, **Lemma 19**, in
the averaged form `E_x|B(x,n−a) ∩ C| ≤ C(n,a)q^{k−a}`; the same count underlies
[JH01] and [CW07] = [ABF26] Thm 3.16.  New here is only the worst-case, per-code,
interleaved, machine-checked rendering.  This is **not** a Johnson- or
Bassalygo-type bound: those are second-moment bounds valid only below the Johnson
radius (cf. `Proxigap/Johnson.lean`, Cassuto–Bruck).

```text
        |Λ(RS[F, μ_n, k], δ, f)| · C(m, k)  ≤  C(n, k) ,     δ = (n−m)/n
```

for **every** received word `f`.  No characteristic hypothesis, no primality,
and no restriction to radii below Johnson: the only input is that two distinct
degree-`<k` polynomials agree on `< k` points.

The `k`-subsets contained in the agreement sets of distinct codewords are
disjoint families, and each agreement set has at least `C(m,k)` of them. -/
theorem listSize_mul_choose_le_of_agreement [Fintype α] (C : Set (↥D.pts → α))
    {k m : ℕ} (hm : m ≤ D.n) (f : ↥D.pts → α)
    (hag : ∀ c ∈ C, ∀ c' ∈ C, c ≠ c' →
      (D.agreementSet f c ∩ D.agreementSet f c').card < k) :
    Proxigap.listSize C (((D.n - m : ℕ) : ℚ) / (D.n : ℚ)) f * m.choose k
      ≤ D.n.choose k := by
  classical
  set δ : ℚ := ((D.n - m : ℕ) : ℚ) / (D.n : ℚ) with hδ
  set S : Set (↥D.pts → α) := {c ∈ C | Proxigap.relDist f c ≤ δ} with hS
  have hfin : S.Finite := Set.toFinite _
  set L : Finset (↥D.pts → α) := hfin.toFinset with hL
  have hmemL : ∀ c ∈ L, c ∈ C ∧ Proxigap.relDist f c ≤ δ := by
    intro c hc
    have := (Set.Finite.mem_toFinset hfin).mp hc
    exact this
  -- the `k`-subsets of the agreement sets are pairwise disjoint families
  have hdisj : ∀ c ∈ L, ∀ c' ∈ L, c ≠ c' →
      Disjoint ((D.agreementSet f c).powersetCard k)
        ((D.agreementSet f c').powersetCard k) := by
    intro c hc c' hc' hne
    rw [Finset.disjoint_left]
    intro T hT hT'
    rw [Finset.mem_powersetCard] at hT hT'
    have hsub : T ⊆ D.agreementSet f c ∩ D.agreementSet f c' :=
      Finset.subset_inter hT.1 hT'.1
    have := hag c (hmemL c hc).1 c' (hmemL c' hc').1 hne
    have hcard := Finset.card_le_card hsub
    rw [hT.2] at hcard
    omega
  -- each family has at least `C(m,k)` members
  have hlow : ∀ c ∈ L, m.choose k ≤ ((D.agreementSet f c).powersetCard k).card := by
    intro c hc
    rw [Finset.card_powersetCard]
    exact Nat.choose_le_choose k (D.card_agreementSet_ge hm (hmemL c hc).2)
  -- and they all sit inside the `k`-subsets of the domain
  have htop : L.biUnion (fun c => (D.agreementSet f c).powersetCard k)
      ⊆ (univ : Finset ↥D.pts).powersetCard k := by
    intro T hT
    obtain ⟨c, _, hTc⟩ := Finset.mem_biUnion.mp hT
    rw [Finset.mem_powersetCard] at hTc ⊢
    exact ⟨Finset.subset_univ _, hTc.2⟩
  have hcardtop : ((univ : Finset ↥D.pts).powersetCard k).card = D.n.choose k := by
    rw [Finset.card_powersetCard, Finset.card_univ, Fintype.card_coe, card_pts]
  have hchain : L.card * m.choose k ≤ D.n.choose k := by
    calc L.card * m.choose k
        = ∑ _c ∈ L, m.choose k := by rw [Finset.sum_const, smul_eq_mul]
      _ ≤ ∑ c ∈ L, ((D.agreementSet f c).powersetCard k).card := Finset.sum_le_sum hlow
      _ = (L.biUnion (fun c => (D.agreementSet f c).powersetCard k)).card :=
          (Finset.card_biUnion hdisj).symm
      _ ≤ ((univ : Finset ↥D.pts).powersetCard k).card := Finset.card_le_card htop
      _ = D.n.choose k := hcardtop
  have hls : Proxigap.listSize C δ f = L.card := by
    show S.ncard = L.card
    rw [hL]
    exact Set.ncard_eq_toFinset_card S hfin
  rw [hls]
  exact hchain

/-- The packing bound for the base Reed–Solomon code. -/
theorem listSize_mul_choose_le {k m : ℕ} (hm : m ≤ D.n) (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k) (((D.n - m : ℕ) : ℚ) / (D.n : ℚ)) f
        * m.choose k
      ≤ D.n.choose k :=
  D.listSize_mul_choose_le_of_agreement _ hm f
    fun _ hc _ hc' hne => D.card_inter_agreementSet_lt f hc hc' hne

omit [Fintype F] in
/-- **Two distinct interleaved codewords also agree on `< k` points.**  They
differ in some slot, and agreement of the tuples implies agreement in every
slot, so the interleaved agreement sets sit inside the base ones. -/
theorem card_inter_agreementSet_lt_interleave {k m : ℕ} (f : ↥D.pts → Fin m → F)
    {c c' : ↥D.pts → Fin m → F}
    (hc : c ∈ Proxigap.interleave (Proxigap.RSCode F D.pts k) m)
    (hc' : c' ∈ Proxigap.interleave (Proxigap.RSCode F D.pts k) m) (hne : c ≠ c') :
    (D.agreementSet f c ∩ D.agreementSet f c').card < k := by
  classical
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hi₀
  have hrow : (fun i => c i j) ≠ (fun i => c' i j) := fun h => hj (congrFun h i₀)
  have hsub : D.agreementSet f c ∩ D.agreementSet f c'
      ⊆ D.agreementSet (fun i => f i j) (fun i => c i j)
        ∩ D.agreementSet (fun i => f i j) (fun i => c' i j) := by
    intro i hi
    obtain ⟨h1, h2⟩ := Finset.mem_inter.mp hi
    refine Finset.mem_inter.mpr ⟨?_, ?_⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,
        congrFun (Finset.mem_filter.mp h1).2 j⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,
        congrFun (Finset.mem_filter.mp h2).2 j⟩
  exact lt_of_le_of_lt (Finset.card_le_card hsub)
    (D.card_inter_agreementSet_lt _ (hc j) (hc' j) hrow)

/-- **The packing bound for the interleaved code**, with no `m`-th power: the
same count, because distinct interleaved codewords still agree on `< k` points. -/
theorem listSize_mul_choose_le_interleave {k m mm : ℕ} (hmm : mm ≤ D.n)
    (f : ↥D.pts → Fin m → F) :
    Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F D.pts k) m)
        (((D.n - mm : ℕ) : ℚ) / (D.n : ℚ)) f * mm.choose k
      ≤ D.n.choose k :=
  D.listSize_mul_choose_le_of_agreement _ hmm f
    fun _ hc _ hc' hne => D.card_inter_agreementSet_lt_interleave f hc hc' hne

/-- **The bracket.**  Combining `Dictionary.card_fibre_le_listSize` with the
packing bound: the corpus's `Λ_max` sits below the challenge quantity, and the
challenge quantity sits below `C(n,k)/C(m,k)` — both unconditionally. -/
theorem lambdaMax_mul_choose_le {k w : ℕ} {M₀ : Finset F}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (hM₀ : M₀.card = k + w) (hkw : k + w ≤ D.n) :
    (D.fibre (k + w) w (Rigidity.Ew w M₀)).card * (k + w).choose k
      ≤ D.n.choose k :=
  le_trans (Nat.mul_le_mul_right _ (D.card_fibre_le_listSize hchar hM₀ hkw))
    (D.listSize_mul_choose_le hkw _)

/-! ## The packing bound on `Λ_max` itself, and what duality does to it -/

/-- **From one fibre to `Λ_max`.**  `lambdaMax_mul_choose_le` bounds the fibre
over a syndrome that is *realised* by some `M₀`.  The worst fibre is either
empty (so `Λ_max = 0`) or realised, so the same bound holds for `Λ_max`. -/
theorem lambdaMax_mul_choose_le' {k w : ℕ}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0) (hkw : k + w ≤ D.n) :
    D.lambdaMax (k + w) w * (k + w).choose k ≤ D.n.choose k := by
  classical
  have hne : (univ : Finset (Fin w → F)).Nonempty := Finset.univ_nonempty
  obtain ⟨z₀, -, hmax⟩ := Finset.exists_mem_eq_sup' hne
    (fun z : Fin w → F => (D.fibre (k + w) w z).card)
  have hlam : D.lambdaMax (k + w) w = (D.fibre (k + w) w z₀).card := by
    rw [lambdaMax, ← Finset.sup'_eq_sup hne]
    exact hmax
  rcases Finset.eq_empty_or_nonempty (D.fibre (k + w) w z₀) with hemp | ⟨M₀, hM₀⟩
  · rw [hlam, hemp]; simp
  · rw [mem_fibre] at hM₀
    obtain ⟨⟨-, hM₀card⟩, hM₀z⟩ := hM₀
    rw [hlam, ← hM₀z]
    exact D.lambdaMax_mul_choose_le hchar hM₀card hkw

/-- **Duality improves the packing bound.**

`WorstCase` packs `k`-subsets inside agreement sets of size `m`, giving
`Λ_max(m,w)·C(m,k) ≤ C(n,k)` with `k = m − w`.  But `Λ_max(m,w) =
Λ_max(n−m,w)` (`Duality.lambdaMax_compl`), so the *same* packing argument may be
run at the complementary size, with `k' = n − m − w`:

```text
        Λ_max(m, w) · C(n−m, k')  ≤  C(n, k') ,        k' = n − m − w .
```

The two bounds are genuinely different, and above half agreement the
complementary one is far stronger — packing is sharper when the agreement set
is small, and complementation makes it small.  Measured
(`experiments/dual_packing_gain.py`) at `n = 4096, ρ = 1/2`:

```text
    δ      direct     complementary     gain
   0.30    2^1621        2^793         828 bits
   0.34    2^1936       2^1397         539
   0.40    2^2499       2^2282         217
   0.48    2^3598       2^3589           9
   0.50    (equal — the self-dual point)
```

**The gain is largest exactly at the Johnson edge**, i.e. at the bottom of the
open window where the bound matters most: there the exponent is more than
halved.

This is the composition the directory was built for: two theorems proved for
unrelated reasons — a metric packing count and an algebraic syndrome symmetry —
compose into a strictly better bound than either. -/
theorem lambdaMax_mul_choose_le_compl {m w : ℕ}
    (hchar : ∀ j : ℕ, 1 ≤ j → j ≤ w → (j : F) ≠ 0)
    (hw : w < D.n) (hm : m ≤ D.n) (hwm : w ≤ D.n - m) :
    D.lambdaMax m w * (D.n - m).choose (D.n - m - w) ≤ D.n.choose (D.n - m - w) := by
  have hsplit : D.n - m - w + w = D.n - m := by omega
  have hle : D.n - m - w + w ≤ D.n := by omega
  have h := D.lambdaMax_mul_choose_le' (k := D.n - m - w) (w := w) hchar hle
  rw [hsplit] at h
  rwa [D.lambdaMax_compl hw hm] at h

end Smooth

end Proxigap.Domain
