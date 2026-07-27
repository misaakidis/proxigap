/-
# Proxigap.Domain.Tower — [ABF26] Lemma C.5 / Corollaries C.6–C.7, in general

The near-capacity list-decoding lower bound of [KKH26], as restated in
[ABF26] Appendix C.  `Proxigap/Cartography.lean` has Corollary C.7 as four
`native_decide` instances over 𝔽₁₉₃; this module proves the general theorem and
derives the **per-code ceiling** it buys.

## The construction

Let `L` be a domain on which `ψ : x ↦ x^m` is exactly `m`-to-1 onto a set `G`
with `|G| = s` (so `n = |L| = m·s`).  Take the received word

```text
        f(x) = x^{m·r}
```

and, for each `r`-subset `S ⊆ G`, the word

```text
        u_S(x) = x^{m·r} − ∏_{α ∈ S} (x^m − α) .
```

Two facts do all the work.

* **`u_S` is a codeword.**  `X^r` and `σ_S` are both monic of degree `r`, so
  their difference has degree `≤ r−1`; composing with `X^m` multiplies degrees,
  giving `≤ (r−1)·m < k`.  The cancellation of the leading term *before*
  composition is the whole point — `u_S` itself has degree `m·r`-ish only if you
  forget to subtract.
* **`f` and `u_S` agree exactly on `ψ^{-1}(S)`.**  `f(x) = u_S(x)` iff
  `σ_S(x^m) = 0` iff `x^m ∈ S`, and each of the `r` fibres has `m` points.

So each of the `C(s,r)` subsets contributes a distinct codeword at relative
distance exactly `1 − r/s`:

```text
        |Λ(RS[F,L,k], (n − m·r)/n, f)|  ≥  C(s, r) .
```

`choose_le_listSize_kkh`.  That is Corollary C.6; the radius is
`δ_min(C) − (rm−k+1)/n`, one grid step below `1 − (k−1)/n`.

## Corollary C.7 is Corollary C.6, reindexed

The paper proves C.7 separately, with antipodal pairs `{α, −α}` making the
`Y^{r−1}` coefficient vanish so that `k` may drop a further `m`.  It does not
need a separate proof here: for `s` even, `S = ⋃_{α∈T}{α,−α}` gives

```text
        ∏_{α ∈ S}(Y − α)  =  ∏_{α ∈ T}(Y² − α²) ,
```

so the whole construction at `(m, s, r)` with an antipodal family **is** the
construction at `(2m, s/2, r/2)` with an arbitrary family.  The radius is
unchanged (`1 − (r/2)/(s/2) = 1 − r/s`), the count is `C(s/2, r/2)`, and the
degree condition `(r/2 − 1)·2m < k` is exactly C.7's `(r−2)·m < k`.
`choose_le_listSize_kkh_antipodal` is therefore one application of the main
theorem, not a second proof.

## The ceiling, and exactly how far `q = 0` gets

`not_listBoundHoldsFor_head` / `isDeltaStarGrid_lt_head`: a family beating the
budget pushes the answer below `(n − m·r)/n`.

**At the prize rates the discharged instance gains nothing, and it is worth
saying why.**  The gain over `PerCode.isDeltaStarGrid_lt_capacity` (which gives
`j < n − k`) is `m·r − k`.  With `q = 0` the constraint is `(r−1)·m < k`, so the
largest usable `r` is `⌈k/m⌉` — and at a prize rate `ρ ∈ {1/2,¼,⅛,1/16}` with
`n = 2^v`, both `k = ρn` and `m` are powers of two, so `m ∣ k`, `r = k/m`, and

```text
        m·r − k  =  0 .
```

Corollary C.6 is therefore **exactly as strong as the Singleton bound** on the
prize's own parameters.  Measured, not guessed:
`experiments/kkh_ceiling_gain.py`.

**`q = 1` is what moves it, and only in the odd case.**  With `e = r−2` the
constraint is `(r−2)·m < k`, so `r = k/m + 1` is usable and the gain is exactly
`m` grid steps.  At `ρ = 1/2` that `r` is `s/2 + 1`, which is **odd**, so it is
[ABF26] Corollary C.7's odd branch (`{α₀} ∪ t antipodal pairs`, common sum `α₀`,
head `X^r − α₀X^{r−1}`) — *not* the even branch, which this module gets for free
by reindexing and which lands back on `m·r = k`.

At `n = 2^30`, `ρ = 1/2`, `|F| = 2^256` the budget is `2^128` and the best choice
is `m = 2^21` (`s = 2^9`, list `C(2^8−1, 2^7) ≈ 2^251`), giving

```text
        δ*_C  <  1/2 − 1/512 ,
```

a ceiling strictly inside the Johnson–capacity window `(0.293, 0.5)`.

**Both are here.**  `card_le_listSize_head` is Lemma C.5 in full generality —
arbitrary head `P`, arbitrary family, the `(G,r,q)`-useful condition stated where
it bites (as `deg(P − σ_S) ≤ e`).  `not_listBoundHoldsFor_head` and
`isDeltaStarGrid_lt_head` turn any such family into a per-code ceiling.  The
`q = 0` family is discharged (`choose_le_listSize_kkh`), and **so is the odd
antipodal family** (§9): on `μ_n` the antipodal partner of `g^{jm}` is
`g^{(j+B/2)m}`, so everything is indexed by exponents and no choice of coset
representatives is needed, and

```text
        σ_S  =  (X − 1) · σ_Γ(X²) ,       Γ = { (g^{jm})² : j ∈ T } ,
```

giving head `X^{2t+1} − X^{2t}` and remainder `(X−1)·(X^t − σ_Γ)(X²)` of degree
`≤ 2t−1 = r−2` (`natDegree_head_sub_locator`).  The payoff is
`isDeltaStarGrid_lt_antipodal_of_eq`: whenever `k = 2tm`,

```text
        j  <  n − k − m ,
```

exactly `m` grid steps below `PerCode.isDeltaStarGrid_lt_capacity`.

Standard axioms; zero `sorry`; **no `native_decide`**, unlike `Cartography`.
-/
import Proxigap.Domain.PerCode
import Mathlib.FieldTheory.KummerExtension

namespace Proxigap.Domain

open Finset

section KKH

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ## 1. The word and the codewords -/

/-- The KKH received word `x ↦ x^{m·r}`. -/
def kkhWord (L : Finset F) (m r : ℕ) : ↥L → F := fun i => (i : F) ^ (m * r)

/-- The codeword attached to an `r`-subset `S` of the image:
`x ↦ x^{m·r} − σ_S(x^m)`. -/
noncomputable def kkhCodeword (L : Finset F) (m r : ℕ) (S : Finset F) : ↥L → F :=
  fun i => (i : F) ^ (m * r) - (Proxigap.locator S).eval ((i : F) ^ m)

omit [Fintype F] [DecidableEq F] in
/-- `X^t − σ_Γ` drops a degree: both are monic of degree `t`. -/
theorem natDegree_X_pow_sub_locator_le {Γ : Finset F} {t : ℕ} (ht : 0 < t)
    (hΓ : Γ.card = t) :
    (Polynomial.X ^ t - Proxigap.locator Γ).natDegree ≤ t - 1 := by
  classical
  have hXdeg : (Polynomial.X ^ t : Polynomial F).degree = (t : WithBot ℕ) :=
    Polynomial.degree_X_pow t
  have hLdeg : (Proxigap.locator Γ).degree = (t : WithBot ℕ) := by
    rw [degree_locator, hΓ]
  have hlc : (Polynomial.X ^ t : Polynomial F).leadingCoeff
      = (Proxigap.locator Γ).leadingCoeff := by
    rw [(Polynomial.monic_X_pow t : (Polynomial.X ^ t : Polynomial F).Monic),
      (Proxigap.Domain.locator_monic Γ)]
  have hpdeg : (Polynomial.X ^ t - Proxigap.locator Γ).degree < (t : WithBot ℕ) := by
    have h := Polynomial.degree_sub_lt (hXdeg.trans hLdeg.symm)
      (Polynomial.monic_X_pow (R := F) t).ne_zero hlc
    rwa [hXdeg] at h
  rcases eq_or_ne (Polynomial.X ^ t - Proxigap.locator Γ) 0 with h0 | h0
  · rw [h0, Polynomial.natDegree_zero]; omega
  · have := (Polynomial.natDegree_lt_iff_degree_lt h0 (n := t)).mpr hpdeg
    omega

omit [Fintype F] [DecidableEq F] in
/-- **The degree cancellation.**  `X^r − σ_S` has degree `< r` because both terms
are monic of degree `r`; composing with `X^m` therefore lands below `(r−1)·m`. -/
theorem kkhCodeword_mem {L : Finset F} {m r k : ℕ} {S : Finset F}
    (hr : 0 < r) (hS : S.card = r) (hk : (r - 1) * m < k) :
    kkhCodeword L m r S ∈ Proxigap.RSCode F L k := by
  classical
  set p : Polynomial F := Polynomial.X ^ r - Proxigap.locator S with hp
  have hXdeg : (Polynomial.X ^ r : Polynomial F).degree = (r : WithBot ℕ) :=
    Polynomial.degree_X_pow r
  have hLdeg : (Proxigap.locator S).degree = (r : WithBot ℕ) := by
    rw [degree_locator, hS]
  have hlc : (Polynomial.X ^ r : Polynomial F).leadingCoeff
      = (Proxigap.locator S).leadingCoeff := by
    rw [(Polynomial.monic_X_pow r : (Polynomial.X ^ r : Polynomial F).Monic),
      (Proxigap.Domain.locator_monic S)]
  have hpdeg : p.degree < (r : WithBot ℕ) := by
    have h := Polynomial.degree_sub_lt (hXdeg.trans hLdeg.symm)
      (Polynomial.monic_X_pow (R := F) r).ne_zero hlc
    rwa [hXdeg] at h
  have hpnat : p.natDegree ≤ r - 1 := by
    rcases eq_or_ne p 0 with h0 | h0
    · rw [h0, Polynomial.natDegree_zero]; omega
    · have := (Polynomial.natDegree_lt_iff_degree_lt h0 (n := r)).mpr hpdeg
      omega
  refine ⟨p.comp (Polynomial.X ^ m), ?_, fun x => ?_⟩
  · have hnat : (p.comp (Polynomial.X ^ m)).natDegree ≤ (r - 1) * m := by
      refine le_trans (Polynomial.natDegree_comp_le) ?_
      rw [Polynomial.natDegree_X_pow]
      exact Nat.mul_le_mul_right _ hpnat
    refine lt_of_le_of_lt Polynomial.degree_le_natDegree ?_
    exact_mod_cast (by omega : (p.comp (Polynomial.X ^ m)).natDegree < k)
  · rw [kkhCodeword, Polynomial.eval_comp, hp]
    simp only [Polynomial.eval_sub, Polynomial.eval_pow, Polynomial.eval_X, ← pow_mul]

omit [Fintype F] [DecidableEq F] in
/-- **The agreement is exactly the preimage of `S`.** -/
theorem kkhWord_eq_iff {L : Finset F} {m r : ℕ} {S : Finset F} (i : ↥L) :
    kkhWord L m r i = kkhCodeword L m r S i ↔ (i : F) ^ m ∈ S := by
  rw [kkhWord, kkhCodeword, ← Proxigap.locator_eval_eq_zero_iff S ((i : F) ^ m)]
  exact ⟨fun h => sub_eq_self.mp h.symm, fun h => by rw [h, sub_zero]⟩

/-! ## 2. Counting the fibres -/

set_option linter.unusedSectionVars false in
theorem card_filter_coe (L : Finset F) (p : F → Prop) [DecidablePred p] :
    ((univ : Finset ↥L).filter fun i : ↥L => p (i : F)).card = (L.filter p).card := by
  classical
  rw [← Finset.card_image_of_injective
    ((univ : Finset ↥L).filter fun i : ↥L => p (i : F)) Subtype.val_injective]
  congr 1
  ext x
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨i, hi, rfl⟩; exact ⟨i.2, hi⟩
  · rintro ⟨hx, hp⟩; exact ⟨⟨x, hx⟩, hp, rfl⟩

omit [Fintype F] in
/-- The preimage of an `r`-subset under an exactly-`m`-to-1 map has `m·r`
points. -/
theorem card_preimage_eq {L G S : Finset F} {m r : ℕ}
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hSG : S ⊆ G) (hS : S.card = r) :
    (L.filter fun x => x ^ m ∈ S).card = m * r := by
  classical
  have hbi : (L.filter fun x => x ^ m ∈ S)
      = S.biUnion fun α => L.filter fun x => x ^ m = α := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_biUnion]
    exact ⟨fun ⟨hx, hs⟩ => ⟨_, hs, hx, rfl⟩, fun ⟨α, hα, hx, he⟩ => ⟨hx, he ▸ hα⟩⟩
  have hdisj : ∀ α ∈ S, ∀ β ∈ S, α ≠ β →
      Disjoint (L.filter fun x => x ^ m = α) (L.filter fun x => x ^ m = β) := by
    intro α hα β hβ hne
    rw [Finset.disjoint_left]
    intro x hx hx'
    exact hne (((Finset.mem_filter.mp hx).2).symm.trans (Finset.mem_filter.mp hx').2)
  rw [hbi, Finset.card_biUnion hdisj, Finset.sum_congr rfl fun α hα => hfib α (hSG hα),
    Finset.sum_const, hS, smul_eq_mul]
  exact Nat.mul_comm r m

/-! ## 3. Lemma C.5 in general: an arbitrary head polynomial -/

/-- The received word of Lemma C.5: `x ↦ P(x^m)` for a "head" polynomial `P`. -/
def headWord (L : Finset F) (m : ℕ) (P : Polynomial F) : ↥L → F :=
  fun i => P.eval ((i : F) ^ m)

/-- The codeword attached to `S`: `x ↦ P(x^m) − σ_S(x^m)`. -/
noncomputable def headCodeword (L : Finset F) (m : ℕ) (P : Polynomial F) (S : Finset F) :
    ↥L → F := fun i => P.eval ((i : F) ^ m) - (Proxigap.locator S).eval ((i : F) ^ m)

omit [Fintype F] [DecidableEq F] in
/-- **The degree cancellation, in general.**  Whatever `P` is, all that matters
is how far `P − σ_S` falls below degree `r`: composing with `X^m` multiplies that
by `m`.  This is [ABF26] Definition C.3's `(G,r,q)`-useful condition, stated
where it is used — as a bound on `deg(P − σ_S)` rather than as `q` common
elementary symmetric functions. -/
theorem headCodeword_mem {L : Finset F} {m e k : ℕ} {P : Polynomial F} {S : Finset F}
    (hdeg : (P - Proxigap.locator S).natDegree ≤ e) (hk : e * m < k) :
    headCodeword L m P S ∈ Proxigap.RSCode F L k := by
  classical
  refine ⟨(P - Proxigap.locator S).comp (Polynomial.X ^ m), ?_, fun x => ?_⟩
  · have hnat : ((P - Proxigap.locator S).comp (Polynomial.X ^ m)).natDegree ≤ e * m := by
      refine le_trans (Polynomial.natDegree_comp_le) ?_
      rw [Polynomial.natDegree_X_pow]
      exact Nat.mul_le_mul_right _ hdeg
    refine lt_of_le_of_lt Polynomial.degree_le_natDegree ?_
    exact_mod_cast (by omega :
      ((P - Proxigap.locator S).comp (Polynomial.X ^ m)).natDegree < k)
  · rw [headCodeword, Polynomial.eval_comp]
    simp only [Polynomial.eval_sub, Polynomial.eval_pow, Polynomial.eval_X]

omit [Fintype F] [DecidableEq F] in
theorem headWord_eq_iff {L : Finset F} {m : ℕ} {P : Polynomial F} {S : Finset F} (i : ↥L) :
    headWord L m P i = headCodeword L m P S i ↔ (i : F) ^ m ∈ S := by
  rw [headWord, headCodeword, ← Proxigap.locator_eval_eq_zero_iff S ((i : F) ^ m)]
  exact ⟨fun h => sub_eq_self.mp h.symm, fun h => by rw [h, sub_zero]⟩

/-- **[ABF26] Lemma C.5, in general.**

Given a family `𝓕` of `r`-subsets of `G` all of whose locators share the same
head `P` up to degree `e` — the paper's `(G,r,q)`-useful condition, with
`e = r−q−1` — every member contributes a distinct codeword at relative distance
exactly `1 − r/s` from `P(x^m)`:

```text
        |Λ(RS[F,L,k], (n − m·r)/n, x ↦ P(x^m))|  ≥  |𝓕| ,      e·m < k .
```

The two moving parts are separated: `e` controls whether `u_S` is a codeword,
and `r` controls the radius.  `q = 0` (`e = r−1`, `𝓕` everything) is Corollary
C.6; `q = 1` (`e = r−2`, `𝓕` antipodal) is Corollary C.7. -/
theorem card_le_listSize_head {L G : Finset F} {m r e k : ℕ} {δ : ℚ}
    {P : Polynomial F} {𝓕 : Finset (Finset F)}
    (hm : 0 < m)
    (hfam : ∀ S ∈ 𝓕, S ⊆ G ∧ S.card = r ∧ (P - Proxigap.locator S).natDegree ≤ e)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : e * m < k)
    (hδ : (((L.card - m * r : ℕ) : ℚ)) / (L.card : ℚ) ≤ δ) :
    𝓕.card ≤ Proxigap.listSize (Proxigap.RSCode F L k) δ (headWord L m P) := by
  classical
  have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hagree : ∀ S ∈ 𝓕,
      ((univ : Finset ↥L).filter
        fun i : ↥L => headWord L m P i = headCodeword L m P S i).card = m * r := by
    intro S hS
    obtain ⟨hSG, hScard, -⟩ := hfam S hS
    have hcongr : ((univ : Finset ↥L).filter
        fun i : ↥L => headWord L m P i = headCodeword L m P S i)
        = (univ : Finset ↥L).filter fun i : ↥L => (i : F) ^ m ∈ S :=
      Finset.filter_congr fun i _ => by rw [headWord_eq_iff i]
    rw [hcongr, card_filter_coe L (fun x => x ^ m ∈ S), card_preimage_eq hfib hSG hScard]
  have hdist : ∀ S ∈ 𝓕, Proxigap.relDist (headWord L m P) (headCodeword L m P S) ≤ δ := by
    intro S hS
    have hsplit : ((univ : Finset ↥L).filter
          fun i : ↥L => headWord L m P i = headCodeword L m P S i).card
        + ((univ : Finset ↥L).filter
          fun i : ↥L => headWord L m P i ≠ headCodeword L m P S i).card = L.card := by
      classical
      rw [← hcardι]
      simpa using Finset.card_filter_add_card_filter_not (s := (univ : Finset ↥L))
        (fun i : ↥L => headWord L m P i = headCodeword L m P S i)
    rw [hagree S hS] at hsplit
    have hne : ((univ : Finset ↥L).filter
        fun i : ↥L => headWord L m P i ≠ headCodeword L m P S i).card
        ≤ L.card - m * r := by omega
    rw [Proxigap.relDist_eq_div, hcardι]
    refine le_trans ?_ hδ
    gcongr
  have hinj : ∀ S ∈ 𝓕, ∀ S' ∈ 𝓕,
      headCodeword L m P S = headCodeword L m P S' → S = S' := by
    intro S hS S' hS' heq
    obtain ⟨hSG, -, -⟩ := hfam S hS
    obtain ⟨hS'G, -, -⟩ := hfam S' hS'
    have key : ∀ T ⊆ G, ∀ T' ⊆ G,
        headCodeword L m P T = headCodeword L m P T' → T ⊆ T' := by
      intro T hTG T' _ hTT' α hα
      obtain ⟨x, hx⟩ : (L.filter fun x => x ^ m = α).Nonempty := by
        rw [← Finset.card_pos, hfib α (hTG hα)]; exact hm
      obtain ⟨hxL, hxα⟩ := Finset.mem_filter.mp hx
      have h1 : headWord L m P ⟨x, hxL⟩ = headCodeword L m P T ⟨x, hxL⟩ :=
        (headWord_eq_iff (S := T) ⟨x, hxL⟩).mpr (by rw [hxα]; exact hα)
      rw [hTT'] at h1
      have := (headWord_eq_iff (S := T') ⟨x, hxL⟩).mp h1
      rwa [hxα] at this
    exact Finset.Subset.antisymm (key S hSG S' hS'G heq) (key S' hS'G S hSG heq.symm)
  set T₀ : Finset (↥L → F) := 𝓕.image (headCodeword L m P) with hT₀
  have hT₀card : T₀.card = 𝓕.card :=
    Finset.card_image_of_injOn fun S hS S' hS' h => hinj S hS S' hS' h
  have hsub : (↑T₀ : Set (↥L → F))
      ⊆ {c ∈ Proxigap.RSCode F L k | Proxigap.relDist (headWord L m P) c ≤ δ} := by
    intro c hc
    obtain ⟨S, hS, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨headCodeword_mem (hfam S hS).2.2 hk, hdist S hS⟩
  calc 𝓕.card = (↑T₀ : Set (↥L → F)).ncard := by rw [Set.ncard_coe_finset, hT₀card]
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

/-! ## 4. The main theorem — [ABF26] Corollary C.6 in general -/

/-- **[ABF26] Corollary C.6 / [KKH26], in general.**

```text
        |Λ(RS[F,L,k], (n − m·r)/n, x ↦ x^{m·r})|  ≥  C(s, r)
```

whenever `ψ : x ↦ x^m` is exactly `m`-to-1 from `L` onto a set `G` of size `s`,
and `(r−1)·m < k`.

Each `r`-subset `S ⊆ G` gives the codeword `x^{m·r} − σ_S(x^m)`, which is a
codeword because the leading terms cancel *before* the substitution `Y = x^m`,
and which agrees with `x^{m·r}` on exactly the `m·r` points of `ψ^{-1}(S)`.
Distinct subsets give distinct codewords because the fibres are nonempty. -/
theorem choose_le_listSize_kkh {L G : Finset F} {m s r k : ℕ} {δ : ℚ}
    (hm : 0 < m) (hr : 0 < r) (hG : G.card = s)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : (r - 1) * m < k)
    (hδ : (((L.card - m * r : ℕ) : ℚ)) / (L.card : ℚ) ≤ δ) :
    s.choose r ≤ Proxigap.listSize (Proxigap.RSCode F L k) δ (kkhWord L m r) := by
  classical
  have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
  set P : Finset (Finset F) := G.powersetCard r with hP
  have hmemP : ∀ S ∈ P, S ⊆ G ∧ S.card = r := fun S hS => Finset.mem_powersetCard.mp hS
  -- the agreement count
  have hagree : ∀ S ∈ P,
      ((univ : Finset ↥L).filter fun i : ↥L => kkhWord L m r i = kkhCodeword L m r S i).card
        = m * r := by
    intro S hS
    obtain ⟨hSG, hScard⟩ := hmemP S hS
    have hcongr : ((univ : Finset ↥L).filter
        fun i : ↥L => kkhWord L m r i = kkhCodeword L m r S i)
        = (univ : Finset ↥L).filter fun i : ↥L => (i : F) ^ m ∈ S :=
      Finset.filter_congr fun i _ => by rw [kkhWord_eq_iff i]
    rw [hcongr, card_filter_coe L (fun x => x ^ m ∈ S), card_preimage_eq hfib hSG hScard]
  -- the distance
  have hdist : ∀ S ∈ P, Proxigap.relDist (kkhWord L m r) (kkhCodeword L m r S) ≤ δ := by
    intro S hS
    have hsplit : ((univ : Finset ↥L).filter
          fun i : ↥L => kkhWord L m r i = kkhCodeword L m r S i).card
        + ((univ : Finset ↥L).filter
          fun i : ↥L => kkhWord L m r i ≠ kkhCodeword L m r S i).card
        = L.card := by
      classical
      rw [← hcardι]
      simpa using Finset.card_filter_add_card_filter_not (s := (univ : Finset ↥L))
        (fun i : ↥L => kkhWord L m r i = kkhCodeword L m r S i)
    rw [hagree S hS] at hsplit
    have hne : ((univ : Finset ↥L).filter
        fun i : ↥L => kkhWord L m r i ≠ kkhCodeword L m r S i).card ≤ L.card - m * r := by
      omega
    rw [Proxigap.relDist_eq_div, hcardι]
    refine le_trans ?_ hδ
    gcongr
  -- injectivity: nonempty fibres separate the subsets
  have hinj : ∀ S ∈ P, ∀ S' ∈ P, kkhCodeword L m r S = kkhCodeword L m r S' → S = S' := by
    intro S hS S' hS' heq
    obtain ⟨hSG, -⟩ := hmemP S hS
    obtain ⟨hS'G, -⟩ := hmemP S' hS'
    have key : ∀ T ⊆ G, ∀ T' ⊆ G,
        kkhCodeword L m r T = kkhCodeword L m r T' → T ⊆ T' := by
      intro T hTG T' _ hTT' α hα
      obtain ⟨x, hx⟩ : (L.filter fun x => x ^ m = α).Nonempty := by
        rw [← Finset.card_pos, hfib α (hTG hα)]; exact hm
      obtain ⟨hxL, hxα⟩ := Finset.mem_filter.mp hx
      have h1 : kkhWord L m r ⟨x, hxL⟩ = kkhCodeword L m r T ⟨x, hxL⟩ :=
        (kkhWord_eq_iff (S := T) ⟨x, hxL⟩).mpr (by rw [hxα]; exact hα)
      rw [hTT'] at h1
      have := (kkhWord_eq_iff (S := T') ⟨x, hxL⟩).mp h1
      rwa [hxα] at this
    exact Finset.Subset.antisymm (key S hSG S' hS'G heq) (key S' hS'G S hSG heq.symm)
  -- assemble
  set T₀ : Finset (↥L → F) := P.image (kkhCodeword L m r) with hT₀
  have hT₀card : T₀.card = s.choose r := by
    rw [hT₀, Finset.card_image_of_injOn (fun S hS S' hS' h => hinj S hS S' hS' h), hP,
      Finset.card_powersetCard, hG]
  have hsub : (↑T₀ : Set (↥L → F))
      ⊆ {c ∈ Proxigap.RSCode F L k | Proxigap.relDist (kkhWord L m r) c ≤ δ} := by
    intro c hc
    obtain ⟨S, hS, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨kkhCodeword_mem hr (hmemP S hS).2 hk, hdist S hS⟩
  calc s.choose r = (↑T₀ : Set (↥L → F)).ncard := by rw [Set.ncard_coe_finset, hT₀card]
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

/-! ## 5. Corollary C.7, by reindexing -/

/-- **[ABF26] Corollary C.7 is Corollary C.6 at `(2m, s/2, r/2)`.**

For `s` even and `S` a union of `t` antipodal pairs `{α, −α}`,
`∏_{α ∈ S}(Y − α) = ∏_{α ∈ T}(Y² − α²)`, so the antipodal family at `(m, s, 2t)`
*is* the full family at `(2m, s/2, t)`.  The radius is the same
(`1 − t/(s/2) = 1 − 2t/s`), the count is `C(s/2, t)`, and the degree condition
`(t−1)·2m < k` is C.7's `(2t−2)·m < k`.

So the statement is this specialization, and the antipodal bookkeeping the paper
does is exactly what the reindexing absorbs. -/
theorem choose_le_listSize_kkh_antipodal {L G' : Finset F} {m s' t k : ℕ} {δ : ℚ}
    (hm : 0 < m) (ht : 0 < t) (hG' : G'.card = s')
    (hfib : ∀ α ∈ G', (L.filter fun x => x ^ (2 * m) = α).card = 2 * m)
    (hk : (2 * t - 2) * m < k)
    (hδ : (((L.card - 2 * m * t : ℕ) : ℚ)) / (L.card : ℚ) ≤ δ) :
    s'.choose t ≤ Proxigap.listSize (Proxigap.RSCode F L k) δ (kkhWord L (2 * m) t) := by
  refine choose_le_listSize_kkh (m := 2 * m) (s := s') (r := t) (by omega) ht hG' hfib ?_ hδ
  calc (t - 1) * (2 * m) = (2 * t - 2) * m := by
        obtain ⟨c, rfl⟩ : ∃ c, t = c + 1 := ⟨t - 1, by omega⟩
        have h2 : 2 * (c + 1) - 2 = 2 * c := by omega
        rw [h2, Nat.add_sub_cancel]
        ring
    _ < k := hk

/-! ## 6. The per-code ceiling -/

/-- **The ceiling from an arbitrary useful family.**  This is the socket: any
family whose locators share a head to degree `e` and whose size beats the budget
pushes the answer below `1 − r/s`. -/
theorem not_listBoundHoldsFor_head {L G : Finset F} {m r e k mm : ℕ} {δ ε : ℚ}
    {P : Polynomial F} {𝓕 : Finset (Finset F)}
    (hm : 0 < m) (hmm : 0 < mm)
    (hfam : ∀ S ∈ 𝓕, S ⊆ G ∧ S.card = r ∧ (P - Proxigap.locator S).natDegree ≤ e)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : e * m < k)
    (hδ : (((L.card - m * r : ℕ) : ℚ)) / (L.card : ℚ) ≤ δ)
    (hbig : ε * (Fintype.card F : ℚ) < (𝓕.card : ℚ)) :
    ¬ ListBoundHoldsFor F L k mm δ ε := by
  intro h
  have hlow := card_le_listSize_head (L := L) (G := G) (m := m) (r := r) (e := e)
    (k := k) (δ := δ) (P := P) (𝓕 := 𝓕) hm hfam hfib hk hδ
  have hlift : Proxigap.listSize (Proxigap.RSCode F L k) δ (headWord L m P)
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) mm) δ
          (fun i _ => headWord L m P i) := by
    simp only [Proxigap.listSize]
    refine Set.ncard_le_ncard_of_injOn (fun c i (_ : Fin mm) => c i) ?_ ?_ ?_
    · rintro c ⟨hc, hd⟩
      refine ⟨fun _j => hc, ?_⟩
      have hfe : ((univ : Finset ↥L).filter
          fun i : ↥L => (fun i : ↥L => fun _ : Fin mm => headWord L m P i) i
            ≠ (fun i : ↥L => fun _ : Fin mm => c i) i)
          = (univ : Finset ↥L).filter fun i : ↥L => headWord L m P i ≠ c i := by
        refine Finset.filter_congr fun i _ => ?_
        exact ⟨fun hne heq => hne (funext fun _ => heq),
          fun hne heq => hne (congrFun heq ⟨0, hmm⟩)⟩
      rw [Proxigap.relDist_eq_div] at hd ⊢
      rw [hfe]
      exact hd
    · intro c _ c' _ heq
      exact funext fun i => congrFun (congrFun heq i) ⟨0, hmm⟩
    · exact Set.toFinite _
  have := h (fun i _ => headWord L m P i)
  have hchain : ((𝓕.card : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) mm) δ
          (fun i _ => headWord L m P i) : ℚ) := by
    exact_mod_cast le_trans hlow hlift
  linarith

/-- **The answer sits below `1 − r/s`, for any useful family.** -/
theorem isDeltaStarGrid_lt_head {L G : Finset F} {m r e k mm j : ℕ}
    {P : Polynomial F} {𝓕 : Finset (Finset F)}
    (hm : 0 < m) (hmm : 0 < mm)
    (hfam : ∀ S ∈ 𝓕, S ⊆ G ∧ S.card = r ∧ (P - Proxigap.locator S).natDegree ≤ e)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : e * m < k) (hLpos : 0 < L.card)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ) < (𝓕.card : ℚ))
    (h : IsDeltaStarGrid F L k mm j) :
    j < L.card - m * r := by
  by_contra hcon
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  refine not_listBoundHoldsFor_head (L := L) (G := G) (m := m) (r := r) (e := e)
    (k := k) (mm := mm) (P := P) (𝓕 := 𝓕) (δ := (j : ℚ) / (L.card : ℚ))
    hm hmm hfam hfib hk ?_ hbig h.1
  gcongr
  exact_mod_cast Nat.not_lt.mp hcon



/-- **The ceiling.**  If the KKH list beats the budget, every radius from
`(n − m·r)/n` upward is inadmissible for this code. -/
theorem not_listBoundHoldsFor_kkh {L G : Finset F} {m s r k mm : ℕ} {δ ε : ℚ}
    (hm : 0 < m) (hr : 0 < r) (hmm : 0 < mm) (hG : G.card = s)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : (r - 1) * m < k)
    (hδ : (((L.card - m * r : ℕ) : ℚ)) / (L.card : ℚ) ≤ δ)
    (hbig : ε * (Fintype.card F : ℚ) < (s.choose r : ℚ)) :
    ¬ ListBoundHoldsFor F L k mm δ ε := by
  intro h
  have hlow := choose_le_listSize_kkh (L := L) (G := G) (m := m) (s := s) (r := r)
    (k := k) (δ := δ) hm hr hG hfib hk hδ
  -- lift the base-code list to the interleaved list by repeating the codeword
  have hlift : Proxigap.listSize (Proxigap.RSCode F L k) δ (kkhWord L m r)
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) mm) δ
          (fun i _ => kkhWord L m r i) := by
    simp only [Proxigap.listSize]
    refine Set.ncard_le_ncard_of_injOn (fun c i (_ : Fin mm) => c i) ?_ ?_ ?_
    · rintro c ⟨hc, hd⟩
      refine ⟨fun _j => hc, ?_⟩
      have hfe : ((univ : Finset ↥L).filter
          fun i : ↥L => (fun i : ↥L => fun _ : Fin mm => kkhWord L m r i) i
            ≠ (fun i : ↥L => fun _ : Fin mm => c i) i)
          = (univ : Finset ↥L).filter fun i : ↥L => kkhWord L m r i ≠ c i := by
        refine Finset.filter_congr fun i _ => ?_
        exact ⟨fun hne heq => hne (funext fun _ => heq),
          fun hne heq => hne (congrFun heq ⟨0, hmm⟩)⟩
      rw [Proxigap.relDist_eq_div] at hd ⊢
      rw [hfe]
      exact hd
    · intro c _ c' _ heq
      exact funext fun i => congrFun (congrFun heq i) ⟨0, hmm⟩
    · exact Set.toFinite _
  have := h (fun i _ => kkhWord L m r i)
  have hchain : ((s.choose r : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) mm) δ
          (fun i _ => kkhWord L m r i) : ℚ) := by
    exact_mod_cast le_trans hlow hlift
  linarith

/-- **The answer sits strictly below `1 − r/s`.**

`PerCode.isDeltaStarGrid_lt_capacity` moves the answer one grid step below
`(n−k)/n`.  This moves it `m·r` grid steps below `n`, i.e. below `1 − r/s`, and
the cost is only that the list `C(s,r)` must beat the budget.

At `ε* = 2^{−128}` with `|F| < 2^256` the budget is `2^128`, so `C(s,r) > 2^128`
suffices; with `r ≈ s/2` that is `s ≳ 260`, and the gap below `δ_min` is
`(rm − k + 1)/n ≈ m/n = 1/s`. -/
theorem isDeltaStarGrid_lt_kkh {L G : Finset F} {m s r k mm j : ℕ}
    (hm : 0 < m) (hr : 0 < r) (hmm : 0 < mm) (hG : G.card = s)
    (hfib : ∀ α ∈ G, (L.filter fun x => x ^ m = α).card = m)
    (hk : (r - 1) * m < k) (hLpos : 0 < L.card)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ) < (s.choose r : ℚ))
    (h : IsDeltaStarGrid F L k mm j) :
    j < L.card - m * r := by
  by_contra hcon
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  refine not_listBoundHoldsFor_kkh (L := L) (G := G) (m := m) (s := s) (r := r)
    (k := k) (mm := mm) (δ := (j : ℚ) / (L.card : ℚ))
    hm hr hmm hG hfib hk ?_ hbig h.1
  gcongr
  exact_mod_cast Nat.not_lt.mp hcon

end KKH

/-! ## 7. The smooth instantiation: `x ↦ x^m` on `μ_n` -/

section SmoothFibres

namespace Smooth

variable {F : Type*} [Field F] [DecidableEq F] (D : Smooth F)

/-- On `μ_n` the power map `x ↦ x^m` collapses exactly the blocks: for `j < n/m`,
every point of `g^j·μ_m` has `m`-th power `g^{j·m}`. -/
theorem pow_block {m j : ℕ} (hm : m ∣ D.n) {x : F} (hx : x ∈ D.block m j) :
    x ^ m = D.g ^ (j * m) := by
  classical
  obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hx
  have hexp : (j + D.blockCount m * i) * m = j * m + D.n * i := by
    have hB := D.blockCount_mul hm
    calc (j + D.blockCount m * i) * m = j * m + (D.blockCount m * m) * i := by ring
      _ = j * m + D.n * i := by rw [hB]
  have hone : D.g ^ (D.n * i) = 1 := by rw [pow_mul, D.pow_n, one_pow]
  rw [← pow_mul, hexp, pow_add, hone, mul_one]

/-- Every point of `μ_n` lies in one of the `B = n/d` blocks. -/
theorem exists_mem_block {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) {x : F} (hx : x ∈ D.pts) :
    ∃ j, j < D.blockCount d ∧ x ∈ D.block d j := by
  classical
  obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hx
  have he' := Finset.mem_range.mp he
  have hB : 0 < D.blockCount d := D.blockCount_pos hd hd0
  have hBd := D.blockCount_mul hd
  refine ⟨e % D.blockCount d, Nat.mod_lt _ hB, ?_⟩
  refine Finset.mem_image.mpr ⟨e / D.blockCount d, Finset.mem_range.mpr ?_, ?_⟩
  · rw [Nat.div_lt_iff_lt_mul hB]
    have hdB : d * D.blockCount d = D.n := by rw [← hBd]; ring
    omega
  · exact congrArg (fun t => D.g ^ t) (Nat.mod_add_div e (D.blockCount d))

/-- **The fibres of `x ↦ x^m` on `μ_n` are exactly the blocks.**  Each block maps
to a single value (`pow_block`), distinct blocks map to distinct values because
`j·m < n` for `j < B`, and the blocks exhaust `μ_n`. -/
theorem filter_pow_eq_block {m j : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m)
    (hj : j < D.blockCount m) :
    D.pts.filter (fun x => x ^ m = D.g ^ (j * m)) = D.block m j := by
  classical
  have hlt : ∀ j' < D.blockCount m, j' * m < D.n := by
    intro j' hj'
    calc j' * m < D.blockCount m * m := (Nat.mul_lt_mul_right hm0).mpr hj'
      _ = D.n := D.blockCount_mul hm
  ext x
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨hx, hpow⟩
    obtain ⟨j', hj', hxb⟩ := D.exists_mem_block hm hm0 hx
    have h1 : x ^ m = D.g ^ (j' * m) := D.pow_block hm hxb
    have heq : j' * m = j * m :=
      D.isRoot'.pow_inj (hlt j' hj') (hlt j hj) (h1.symm.trans hpow)
    exact (Nat.eq_of_mul_eq_mul_right hm0 heq) ▸ hxb
  · intro hxb
    exact ⟨D.block_subset_pts m j hxb, D.pow_block hm hxb⟩

/-- The image `ψ(μ_n) = μ_{n/m}`, as a `Finset`. -/
def powImage (m : ℕ) : Finset F :=
  (range (D.blockCount m)).image (fun j => D.g ^ (j * m))

theorem card_powImage {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    (D.powImage m).card = D.blockCount m := by
  classical
  rw [powImage, Finset.card_image_of_injOn, card_range]
  intro a ha b hb hab
  have hlt : ∀ j' ∈ (range (D.blockCount m)), j' * m < D.n := by
    intro j' hj'
    calc j' * m < D.blockCount m * m :=
        (Nat.mul_lt_mul_right hm0).mpr (Finset.mem_range.mp hj')
      _ = D.n := D.blockCount_mul hm
  exact Nat.eq_of_mul_eq_mul_right hm0 (D.isRoot'.pow_inj (hlt a ha) (hlt b hb) hab)

theorem card_fibre_powImage {m : ℕ} (hm : m ∣ D.n) (hm0 : 0 < m) :
    ∀ α ∈ D.powImage m, (D.pts.filter fun x => x ^ m = α).card = m := by
  classical
  intro α hα
  obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hα
  rw [D.filter_pow_eq_block hm hm0 (Finset.mem_range.mp hj),
    D.card_block hm (Finset.mem_range.mp hj)]

end Smooth

end SmoothFibres

/-! ## 8. The per-code ceiling on a smooth domain -/

section SmoothCeiling

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **[ABF26] Corollary C.6 for a smooth domain.**  With `B = n/m` blocks,

```text
        |Λ(RS[F, μ_n, k], (n − m·r)/n, x ↦ x^{m·r})|  ≥  C(n/m, r) .
```
-/
theorem choose_le_listSize_kkh_smooth (D : Smooth F) {m r k : ℕ} {δ : ℚ}
    (hm : m ∣ D.n) (hm0 : 0 < m) (hr : 0 < r) (hk : (r - 1) * m < k)
    (hδ : (((D.n - m * r : ℕ) : ℚ)) / (D.n : ℚ) ≤ δ) :
    (D.blockCount m).choose r
      ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k) δ (kkhWord D.pts m r) := by
  have hc : D.pts.card = D.n := D.card_pts
  exact choose_le_listSize_kkh (G := D.powImage m) hm0 hr (D.card_powImage hm hm0)
    (D.card_fibre_powImage hm hm0) hk (by rw [hc]; exact hδ)

/-- **The ceiling, on a smooth domain.**

```text
        C(n/m, r) > ε*·|F|        ⟹        δ*_C  <  1 − r/(n/m) .
```

Compare `PerCode.isDeltaStarGrid_lt_capacity`, which moves the answer *one* grid
step below `(n−k)/n`.  This moves it to `(n − m·r)/n`, and since `k ≤ r·m` is the
regime where the hypothesis `(r−1)·m < k` bites, that is `(rm − k + 1)/n` below
`δ_min(C) = (n−k+1)/n` — up to `m` grid steps at once.

**On the prize's own parameters this gains nothing**, and the reason is
arithmetic rather than deep: the gain is `m·r − k`, the constraint `(r−1)·m < k`
caps `r` at `⌈k/m⌉`, and with `n = 2^v`, `ρ ∈ {1/2,¼,⅛,1/16}` and `m` a power of
two we have `m ∣ k`, hence `r = k/m` and `m·r = k` exactly.  So this theorem
reduces to `PerCode.isDeltaStarGrid_lt_capacity` there.

The gain needs `e = r−2`, i.e. [ABF26] Corollary C.7's **odd** antipodal branch,
which `card_le_listSize_head` accepts but which is not discharged here.  See the
module docstring for the numbers (`δ*_C < 1/2 − 1/512` at `n = 2^30`,
`|F| = 2^256`). -/
theorem isDeltaStarGrid_lt_kkh_smooth (D : Smooth F) {m r k mm j : ℕ}
    (hm : m ∣ D.n) (hm0 : 0 < m) (hr : 0 < r) (hmm : 0 < mm)
    (hk : (r - 1) * m < k)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ) < ((D.blockCount m).choose r : ℚ))
    (h : IsDeltaStarGrid F D.pts k mm j) :
    j < D.n - m * r := by
  have hc : D.pts.card = D.n := D.card_pts
  have hlt := isDeltaStarGrid_lt_kkh (L := D.pts) (G := D.powImage m) (m := m)
    (s := D.blockCount m) (r := r) (k := k) (mm := mm) (j := j)
    hm0 hr hmm (D.card_powImage hm hm0) (D.card_fibre_powImage hm hm0) hk
    (by rw [hc]; exact D.n_pos) hbig h
  rwa [hc] at hlt

end SmoothCeiling

/-! ## 9. [ABF26] Corollary C.7, odd branch — the family that actually moves the
ceiling

By §8 the `q = 0` instance is numerically vacuous at the prize rates.  The gain
lives in `e = r − 2`, and at `ρ = 1/2` the usable `r = k/m + 1` is **odd**, so
the family needed is C.7's odd one: `{α₀}` together with `t` antipodal pairs.

Everything is indexed by exponents, which removes any need to choose coset
representatives: on `μ_n` the antipodal partner of `g^{j·m}` is
`g^{(j + B/2)·m}`, because `g^{n/2} = −1` and `(B/2)·m = n/2`.  Taking `α₀ = 1`
(exponent `0`), the locator factors as

```text
        σ_S  =  (X − 1) · ∏_{j ∈ T} (X² − g^{2jm})  =  (X − 1) · σ_Γ(X²) ,
```

whose head is `X^{2t+1} − X^{2t}` with remainder `(X − 1)·(X^t − σ_Γ)(X²)` of
degree `≤ 1 + 2(t−1) = 2t − 1 = r − 2`.  That is exactly the `e` the socket of
§3 asks for. -/

section Antipodal

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] [DecidableEq F] in
/-- `g^{n/2} = −1`: the unique element of order two in `μ_n`. -/
theorem g_pow_half (hn : 2 ≤ D.n) : D.g ^ (D.n / 2) = -1 := by
  have hhalf : D.n / 2 * 2 = D.n := Nat.div_mul_cancel (by
    obtain ⟨u, hu⟩ : ∃ u, D.n = 2 ^ u := ⟨D.v, rfl⟩
    exact hu ▸ dvd_pow_self 2 (by rintro rfl; simp at hu; omega))
  have hsq : D.g ^ (D.n / 2) * D.g ^ (D.n / 2) = 1 := by
    rw [← pow_add]
    have : D.n / 2 + D.n / 2 = D.n := by omega
    rw [this, D.pow_n]
  rcases mul_self_eq_one_iff.mp hsq with h | h
  · exact absurd h (D.isRoot'.pow_ne_one_of_pos_of_lt (by omega) (by omega))
  · exact h

omit [Fintype F] [DecidableEq F] in
/-- The antipodal shift, in exponents. -/
theorem pow_add_half (hm : 2 * m ∣ D.n) (hm0 : 0 < m) (j : ℕ) :
    D.g ^ ((j + D.blockCount m / 2) * m) = -(D.g ^ (j * m)) := by
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hBm : D.blockCount m * m = D.n := D.blockCount_mul hmn
  obtain ⟨c, hc⟩ := hm
  have hB : D.blockCount m = 2 * c := by
    have : (2 * c) * m = D.blockCount m * m := by rw [hBm, hc]; ring
    exact (Nat.eq_of_mul_eq_mul_right hm0 this).symm
  have hhalf : D.blockCount m / 2 * m = D.n / 2 := by
    have h1 : D.blockCount m / 2 = c := by rw [hB]; omega
    rw [h1, hc, show 2 * m * c = 2 * (c * m) from by ring]
    omega
  have hn2 : 2 ≤ D.n := by
    rw [hc]
    have : 0 < c := by
      rcases Nat.eq_zero_or_pos c with h | h
      · exact absurd (by rw [hc, h]; ring : D.n = 0) D.n_ne_zero
      · exact h
    nlinarith
  rw [Nat.add_mul, pow_add, hhalf, D.g_pow_half hn2, mul_neg_one]

/-- The exponent set of the odd antipodal family: `0`, `T`, and `T + B/2`. -/
def antiExp (m : ℕ) (T : Finset ℕ) : Finset ℕ :=
  insert 0 (T ∪ T.image (· + D.blockCount m / 2))

/-- The odd antipodal set `{1} ∪ ⋃_{j ∈ T} {g^{jm}, −g^{jm}}`. -/
def antiSet (m : ℕ) (T : Finset ℕ) : Finset F :=
  (D.antiExp m T).image (fun j => D.g ^ (j * m))

omit [Fintype F] [DecidableEq F] in
theorem blockCount_even (hm : 2 * m ∣ D.n) (hm0 : 0 < m) :
    2 * (D.blockCount m / 2) = D.blockCount m := by
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hBm : D.blockCount m * m = D.n := D.blockCount_mul hmn
  obtain ⟨c, hc⟩ := hm
  have hB : D.blockCount m = 2 * c := by
    have : (2 * c) * m = D.blockCount m * m := by rw [hBm, hc]; ring
    exact (Nat.eq_of_mul_eq_mul_right hm0 this).symm
  rw [hB]; omega

omit [Fintype F] [DecidableEq F] in
/-- Exponents of `μ_n` are separated by `g^{·}` below `n`. -/
theorem pow_mul_inj (hm : m ∣ D.n) (hm0 : 0 < m) {a b : ℕ}
    (ha : a < D.blockCount m) (hb : b < D.blockCount m)
    (h : D.g ^ (a * m) = D.g ^ (b * m)) : a = b := by
  have hBm : D.blockCount m * m = D.n := D.blockCount_mul hm
  have hlt : ∀ c, c < D.blockCount m → c * m < D.n := by
    intro c hc
    calc c * m < D.blockCount m * m := (Nat.mul_lt_mul_right hm0).mpr hc
      _ = D.n := hBm
  exact Nat.eq_of_mul_eq_mul_right hm0
    (D.isRoot'.pow_inj (hlt a ha) (hlt b hb) h)

variable {m t : ℕ} {T : Finset ℕ}

omit [Fintype F] [DecidableEq F] in
theorem antiExp_subset (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) :
    D.antiExp m T ⊆ range (D.blockCount m) := by
  have hB2 := D.blockCount_even hm hm0
  have hBpos : 0 < D.blockCount m := D.blockCount_pos (dvd_mul_left m 2 |>.trans hm) hm0
  intro j hj
  rw [antiExp, Finset.mem_insert, Finset.mem_union, Finset.mem_image] at hj
  rw [Finset.mem_range]
  rcases hj with rfl | hj | ⟨i, hi, rfl⟩
  · omega
  · have := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)); omega
  · have := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hi)); omega

omit [Fintype F] [DecidableEq F] in
theorem card_antiExp (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) (hTcard : T.card = t) :
    (D.antiExp m T).card = 2 * t + 1 := by
  classical
  have hH : ∀ j ∈ T, j < D.blockCount m / 2 ∧ j ≠ 0 := fun j hj =>
    ⟨Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)), Finset.ne_of_mem_erase (hT hj)⟩
  have hdisj : Disjoint T (T.image (· + D.blockCount m / 2)) := by
    rw [Finset.disjoint_right]
    rintro j hj hj'
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hj
    have := (hH _ hj').1
    omega
  have himg : (T.image (· + D.blockCount m / 2)).card = t := by
    rw [Finset.card_image_of_injective _ (fun a b h => by omega), hTcard]
  have h0 : (0 : ℕ) ∉ T ∪ T.image (· + D.blockCount m / 2) := by
    rw [Finset.mem_union, Finset.mem_image]
    rintro (h | ⟨i, hi, hz⟩)
    · exact (hH 0 h).2 rfl
    · have := (hH i hi).1
      have hB2 := D.blockCount_even hm hm0
      have hBpos : 0 < D.blockCount m := D.blockCount_pos ((dvd_mul_left m 2).trans hm) hm0
      omega
  rw [antiExp, Finset.card_insert_of_notMem h0, Finset.card_union_of_disjoint hdisj,
    hTcard, himg]
  omega

omit [Fintype F] in
/-- **The odd antipodal locator factors.**

```text
        σ_S  =  (X − 1) · ∏_{j ∈ T} (X² − (g^{jm})²) .
```

The `t` antipodal pairs `{g^{jm}, −g^{jm}}` each contribute `X² − (g^{jm})²`, and
`α₀ = 1` contributes `X − 1`. -/
theorem locator_antiSet (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) :
    Proxigap.locator (D.antiSet m T)
      = (Polynomial.X - Polynomial.C (1 : F))
        * ∏ j ∈ T, (Polynomial.X ^ 2 - Polynomial.C ((D.g ^ (j * m)) ^ 2)) := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hB2 := D.blockCount_even hm hm0
  have hsub := D.antiExp_subset hm hm0 hT
  have hH : ∀ j ∈ T, j < D.blockCount m / 2 ∧ j ≠ 0 := fun j hj =>
    ⟨Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)), Finset.ne_of_mem_erase (hT hj)⟩
  have hinj : ∀ x ∈ D.antiExp m T, ∀ y ∈ D.antiExp m T,
      D.g ^ (x * m) = D.g ^ (y * m) → x = y := fun x hx y hy h =>
    D.pow_mul_inj hmn hm0 (Finset.mem_range.mp (hsub hx)) (Finset.mem_range.mp (hsub hy)) h
  have hdisj : Disjoint T (T.image (· + D.blockCount m / 2)) := by
    rw [Finset.disjoint_right]
    rintro j hj hj'
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hj
    have := (hH _ hj').1
    omega
  have h0 : (0 : ℕ) ∉ T ∪ T.image (· + D.blockCount m / 2) := by
    rw [Finset.mem_union, Finset.mem_image]
    rintro (h | ⟨i, hi, hz⟩)
    · exact (hH 0 h).2 rfl
    · have := (hH i hi).1
      have hBpos : 0 < D.blockCount m := D.blockCount_pos hmn hm0
      omega
  unfold Proxigap.locator antiSet
  rw [Finset.prod_image hinj, antiExp, Finset.prod_insert h0,
    Finset.prod_union hdisj,
    Finset.prod_image (fun a _ b _ h => by omega : ∀ a ∈ T, ∀ b ∈ T,
      a + D.blockCount m / 2 = b + D.blockCount m / 2 → a = b),
    ← Finset.prod_mul_distrib]
  simp only [Nat.zero_mul, pow_zero]
  refine congrArg _ (Finset.prod_congr rfl fun j _ => ?_)
  rw [D.pow_add_half hm hm0 j, map_neg,
    show ((D.g ^ (j * m)) ^ 2 : F) = D.g ^ (j * m) * D.g ^ (j * m) from by ring, map_mul]
  ring

omit [Fintype F] in
theorem prod_eq_locator_comp (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) :
    ∏ j ∈ T, (Polynomial.X ^ 2 - Polynomial.C ((D.g ^ (j * m)) ^ 2))
      = (Proxigap.locator (T.image fun j => (D.g ^ (j * m)) ^ 2)).comp
          (Polynomial.X ^ 2 : Polynomial F) := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hB2 := D.blockCount_even hm hm0
  have hinj : ∀ a ∈ T, ∀ b ∈ T,
      (D.g ^ (a * m)) ^ 2 = (D.g ^ (b * m)) ^ 2 → a = b := by
    intro a ha b hb h
    have hra := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT ha))
    have hrb := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hb))
    have e1 : D.g ^ ((2 * a) * m) = (D.g ^ (a * m)) ^ 2 := by
      rw [← pow_mul]; congr 1; ring
    have e2 : D.g ^ ((2 * b) * m) = (D.g ^ (b * m)) ^ 2 := by
      rw [← pow_mul]; congr 1; ring
    have h2 : D.g ^ ((2 * a) * m) = D.g ^ ((2 * b) * m) := by rw [e1, e2]; exact h
    have := D.pow_mul_inj hmn hm0 (by omega) (by omega) h2
    omega
  unfold Proxigap.locator
  rw [Polynomial.prod_comp, Finset.prod_image hinj]
  exact Finset.prod_congr rfl fun j _ => by
    simp [Polynomial.sub_comp, Polynomial.X_comp, Polynomial.C_comp]

omit [Fintype F] in
/-- **The odd antipodal head.**  `σ_S` agrees with `X^{2t+1} − X^{2t}` down to
degree `2t − 1 = r − 2`: exactly the `e` that `card_le_listSize_head` asks for,
and one better than the `r − 1` a generic family gives. -/
theorem natDegree_head_sub_locator (hm : 2 * m ∣ D.n) (hm0 : 0 < m) (ht : 0 < t)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) (hTcard : T.card = t) :
    ((Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F)
      - Proxigap.locator (D.antiSet m T)).natDegree ≤ 2 * t - 1 := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hB2 := D.blockCount_even hm hm0
  set Γ : Finset F := T.image (fun j => (D.g ^ (j * m)) ^ 2) with hΓdef
  have hinj : ∀ a ∈ T, ∀ b ∈ T,
      (D.g ^ (a * m)) ^ 2 = (D.g ^ (b * m)) ^ 2 → a = b := by
    intro a ha b hb h
    have hra := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT ha))
    have hrb := Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hb))
    have e1 : D.g ^ ((2 * a) * m) = (D.g ^ (a * m)) ^ 2 := by
      rw [← pow_mul]; congr 1; ring
    have e2 : D.g ^ ((2 * b) * m) = (D.g ^ (b * m)) ^ 2 := by
      rw [← pow_mul]; congr 1; ring
    have h2 : D.g ^ ((2 * a) * m) = D.g ^ ((2 * b) * m) := by rw [e1, e2]; exact h
    have := D.pow_mul_inj hmn hm0 (by omega) (by omega) h2
    omega
  have hΓcard : Γ.card = t := by
    rw [hΓdef, Finset.card_image_of_injOn (fun a ha b hb h => hinj a ha b hb h), hTcard]
  have hloc : Proxigap.locator (D.antiSet m T)
      = (Polynomial.X - Polynomial.C (1 : F)) * (Proxigap.locator Γ).comp
          (Polynomial.X ^ 2) := by
    rw [D.locator_antiSet hm hm0 hT, D.prod_eq_locator_comp hm hm0 hT]
  have hXcomp : ((Polynomial.X : Polynomial F) ^ t).comp (Polynomial.X ^ 2)
      = Polynomial.X ^ (2 * t) := by
    rw [Polynomial.pow_comp, Polynomial.X_comp, ← pow_mul]
  have hfac : ((Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F)
      - Proxigap.locator (D.antiSet m T))
      = (Polynomial.X - 1) * ((Polynomial.X ^ t - Proxigap.locator Γ).comp
          (Polynomial.X ^ 2)) := by
    rw [hloc, Polynomial.sub_comp, hXcomp, Polynomial.C_1]
    ring
  rw [hfac]
  refine le_trans Polynomial.natDegree_mul_le ?_
  have h1 : ((Polynomial.X - 1 : Polynomial F)).natDegree = 1 := by
    rw [← Polynomial.C_1]; exact Polynomial.natDegree_X_sub_C 1
  have h2 : ((Polynomial.X ^ t - Proxigap.locator Γ).comp
      (Polynomial.X ^ 2 : Polynomial F)).natDegree ≤ (t - 1) * 2 := by
    refine le_trans Polynomial.natDegree_comp_le ?_
    rw [Polynomial.natDegree_X_pow]
    exact Nat.mul_le_mul_right _ (natDegree_X_pow_sub_locator_le ht hΓcard)
  omega

omit [Fintype F] in
theorem antiSet_subset_powImage (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) :
    D.antiSet m T ⊆ D.powImage m := by
  classical
  intro x hx
  obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hx
  exact Finset.mem_image.mpr ⟨j, D.antiExp_subset hm hm0 hT hj, rfl⟩

omit [Fintype F] in
theorem card_antiSet (hm : 2 * m ∣ D.n) (hm0 : 0 < m)
    (hT : T ⊆ (range (D.blockCount m / 2)).erase 0) (hTcard : T.card = t) :
    (D.antiSet m T).card = 2 * t + 1 := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hsub := D.antiExp_subset hm hm0 hT
  rw [antiSet, Finset.card_image_of_injOn (fun x hx y hy h =>
    D.pow_mul_inj hmn hm0 (Finset.mem_range.mp (hsub hx)) (Finset.mem_range.mp (hsub hy)) h),
    D.card_antiExp hm hm0 hT hTcard]

/-- The odd antipodal family: `C(B/2 − 1, t)` sets, all of size `2t+1`, all with
locator head `X^{2t+1} − X^{2t}`. -/
def antiFamily (m t : ℕ) : Finset (Finset F) :=
  (((range (D.blockCount m / 2)).erase 0).powersetCard t).image (D.antiSet m)

omit [Fintype F] in
theorem card_antiFamily (hm : 2 * m ∣ D.n) (hm0 : 0 < m) :
    (D.antiFamily m t).card = (D.blockCount m / 2 - 1).choose t := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hB2 := D.blockCount_even hm hm0
  have hBpos : 0 < D.blockCount m := D.blockCount_pos hmn hm0
  have hinj : ∀ T ∈ (((range (D.blockCount m / 2)).erase 0).powersetCard t),
      ∀ T' ∈ (((range (D.blockCount m / 2)).erase 0).powersetCard t),
      D.antiSet m T = D.antiSet m T' → T = T' := by
    intro T hT T' hT' heq
    obtain ⟨hTsub, -⟩ := Finset.mem_powersetCard.mp hT
    obtain ⟨hT'sub, -⟩ := Finset.mem_powersetCard.mp hT'
    have key : ∀ A ⊆ (range (D.blockCount m / 2)).erase 0,
        ∀ B ⊆ (range (D.blockCount m / 2)).erase 0,
        D.antiSet m A = D.antiSet m B → A ⊆ B := by
      intro A hA B hB hAB j hj
      have hjr := Finset.mem_range.mp (Finset.mem_of_mem_erase (hA hj))
      have hj0 := Finset.ne_of_mem_erase (hA hj)
      have hmem : D.g ^ (j * m) ∈ D.antiSet m B := by
        rw [← hAB]
        exact Finset.mem_image.mpr ⟨j, by
          rw [antiExp]
          exact Finset.mem_insert_of_mem (Finset.mem_union_left _ hj), rfl⟩
      obtain ⟨j', hj', hval⟩ := Finset.mem_image.mp hmem
      have : j' = j := D.pow_mul_inj hmn hm0
        (Finset.mem_range.mp (D.antiExp_subset hm hm0 hB hj'))
        (by omega) hval
      subst this
      rw [antiExp, Finset.mem_insert, Finset.mem_union, Finset.mem_image] at hj'
      rcases hj' with rfl | h | ⟨i, hi, hie⟩
      · exact absurd rfl hj0
      · exact h
      · have := Finset.mem_range.mp (Finset.mem_of_mem_erase (hB hi)); omega
    exact Finset.Subset.antisymm (key T hTsub T' hT'sub heq) (key T' hT'sub T hTsub heq.symm)
  rw [antiFamily, Finset.card_image_of_injOn hinj, Finset.card_powersetCard,
    Finset.card_erase_of_mem (Finset.mem_range.mpr (by omega)), Finset.card_range]

end Smooth

/-! ### The ceiling from the odd antipodal family -/

/-- **[ABF26] Corollary C.7, odd branch, discharged.**

```text
        |Λ(RS[F, μ_n, k], (n − m(2t+1))/n, x ↦ x^{m(2t+1)} − x^{2tm})|
                                                     ≥  C(B/2 − 1, t)
```

for `(2t−1)·m < k`, with `B = n/m`.  This is the `e = r − 2` instance the `q = 0`
family cannot reach, and it is what makes the ceiling move: at a prize rate the
usable `r` becomes `k/m + 1` instead of `k/m`, so the answer drops a further `m`
grid steps below `(n−k)/n`. -/
theorem isDeltaStarGrid_lt_antipodal (D : Smooth F) {m t k mm j : ℕ}
    (hm : 2 * m ∣ D.n) (hm0 : 0 < m) (ht : 0 < t) (hmm : 0 < mm)
    (hk : (2 * t - 1) * m < k)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ)
      < ((D.blockCount m / 2 - 1).choose t : ℚ))
    (h : IsDeltaStarGrid F D.pts k mm j) :
    j < D.n - m * (2 * t + 1) := by
  classical
  have hmn : m ∣ D.n := (dvd_mul_left m 2).trans hm
  have hc : D.pts.card = D.n := D.card_pts
  have hfam : ∀ S ∈ D.antiFamily m t, S ⊆ D.powImage m ∧ S.card = 2 * t + 1 ∧
      ((Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F)
        - Proxigap.locator S).natDegree ≤ 2 * t - 1 := by
    intro S hS
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
    obtain ⟨hTsub, hTcard⟩ := Finset.mem_powersetCard.mp hT
    exact ⟨D.antiSet_subset_powImage hm hm0 hTsub, D.card_antiSet hm hm0 hTsub hTcard,
      D.natDegree_head_sub_locator hm hm0 ht hTsub hTcard⟩
  have hlt := isDeltaStarGrid_lt_head (L := D.pts) (G := D.powImage m) (m := m)
    (r := 2 * t + 1) (e := 2 * t - 1) (k := k) (mm := mm) (j := j)
    (P := (Polynomial.X ^ (2 * t + 1) - Polynomial.X ^ (2 * t) : Polynomial F))
    (𝓕 := D.antiFamily m t)
    hm0 hmm hfam (D.card_fibre_powImage hmn hm0) hk (by rw [hc]; exact D.n_pos)
    (by rw [D.card_antiFamily hm hm0]; exact hbig) h
  rwa [hc] at hlt

/-- **The gain, stated cleanly.**

Whenever `k = 2·t·m` the degree hypothesis is automatic and the conclusion is

```text
        j  <  n − k − m ,
```

**exactly `m` grid steps below `PerCode.isDeltaStarGrid_lt_capacity`.**

Every prize rate is of this form: at `ρ = 1/2` with `n = 2^v`, take any `m = 2^a`
and `t = k/(2m) = n/(4m)`.  The only real constraint is that the list beat the
budget, `C(n/(2m) − 1, t) > ε*·|F|`, which at `ε* = 2^{−128}` and `|F| < 2^256`
forces `n/(2m) ≳ 136`; the best choice is `n/(2m) = 256`, i.e. `m = n/512`,
giving

```text
        δ*_C  <  (1 − ρ) − 1/512 ,
```

independently of `n` and of `ρ`.  At `ρ = 1/2` that is `δ*_C < 0.498`, inside the
Johnson–capacity window `(0.293, 0.5)`.  Measured in
`experiments/kkh_ceiling_gain.py`. -/
theorem isDeltaStarGrid_lt_antipodal_of_eq (D : Smooth F) {m t k mm j : ℕ}
    (hm : 2 * m ∣ D.n) (hm0 : 0 < m) (ht : 0 < t) (hmm : 0 < mm)
    (hk : k = 2 * t * m)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ)
      < ((D.blockCount m / 2 - 1).choose t : ℚ))
    (h : IsDeltaStarGrid F D.pts k mm j) :
    j < D.n - k - m := by
  have hklt : (2 * t - 1) * m < k := by
    obtain ⟨u, rfl⟩ : ∃ u, t = u + 1 := ⟨t - 1, by omega⟩
    have he : 2 * (u + 1) - 1 = 2 * u + 1 := by omega
    have h1 : (2 * (u + 1) - 1) * m = (2 * u + 1) * m := by rw [he]
    have h2 : 2 * (u + 1) * m = (2 * u + 2) * m := by ring
    rw [h1, hk, h2]
    exact (Nat.mul_lt_mul_right hm0).mpr (by omega)
  have hprod : m * (2 * t + 1) = k + m := by rw [hk]; ring
  have hlt := isDeltaStarGrid_lt_antipodal D hm hm0 ht hmm hklt hbig h
  omega

end Antipodal

/-! ## 10. A stronger family: cosets of `μ_c`

The antipodal family of §9 is the `c = 2` case of a general construction, and
the general one is a factor two better.

Pairing `α` with `−α` makes `σ_S` a polynomial in `Y²`, which buys one degree.
Grouping the domain into **cosets of `μ_c`** makes `σ_S` a polynomial in `Y^c`,
which buys `c − 1`: a full block `g^j·μ_c` has locator `X^c − (g^j)^c`
(`Smooth.locator_block`), so `t` blocks contribute `σ_Γ(X^c)` and the head is
common down to degree `tc − c`.

Adding a fixed **tail** of `c − 1` points — here `μ_c ∖ {1}`, the block through
`1` with `1` removed — lifts `r` to `tc + c − 1` without changing `e`, and it is
the tail that produces the gain:

```text
        r = tc + (c−1) ,    e = tc − 1 ,    q = r − e − 1 = c − 1 .
```

With `e < k` forcing `tc ≤ k`, the answer drops `c − 1` grid steps below
`(n−k)/n` — against `1` for the antipodal family at `m = 1`.

**Where it saturates.**  The list is `C(n/c − 1, t)` with `t = k/c`, so at
`ρ = 1/2` it is `C(u − 1, u/2)` with `u = n/c`; beating `ε*·|F| = 2^128` needs
`u ≥ 256` (`C(127,64) ≈ 2^123` is just short).  So `c ≤ n/256` and

```text
        gap  =  (c − 1)/n  ≤  1/256 − 1/n .
```

That is **twice** §9's `1/512`, and it is the ceiling of this family type: the
gap is `(c−1)/n` while the list is `2^{n/c}`, so `gap ≈ 1/log₂(list)` — the
`Θ(1/log)` shape of [ABF26] Table 1, with the constant pinned by `ε*` and `|F|`
rather than by `n`. -/

section Coset

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] [DecidableEq F] in
theorem isPrimitiveRoot_blockGen {c : ℕ} (hc : c ∣ D.n) :
    IsPrimitiveRoot (D.g ^ D.blockCount c) c :=
  D.isRoot'.pow D.n_pos (D.blockCount_mul hc).symm

omit [Fintype F] in
/-- **A block's locator is a binomial.**  `g^j·μ_c` is exactly the root set of
`X^c − (g^j)^c`. -/
theorem locator_block {c j : ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hj : j < D.blockCount c) :
    Proxigap.locator (D.block c j)
      = Polynomial.X ^ c - Polynomial.C ((D.g ^ j) ^ c) := by
  classical
  rw [X_pow_sub_C_eq_prod (D.isPrimitiveRoot_blockGen hc) hc0 rfl]
  unfold Proxigap.locator block
  rw [Finset.prod_image (fun a ha b hb hab => by
    have := D.isRoot'.pow_inj (D.block_exp_lt hc hj (Finset.mem_range.mp ha))
      (D.block_exp_lt hc hj (Finset.mem_range.mp hb)) hab
    have hB : 0 < D.blockCount c := D.blockCount_pos hc hc0
    exact Nat.eq_of_mul_eq_mul_left hB (by omega))]
  refine Finset.prod_congr rfl fun i _ => ?_
  congr 2
  rw [← pow_mul, ← pow_add]
  congr 1
  ring

/-- The tail: the block through `1`, with `1` removed — `c − 1` points. -/
def cosetTail (c : ℕ) : Finset F := (D.block c 0).erase 1

/-- A member of the coset family: the tail together with `t` full blocks. -/
def cosetSet (c : ℕ) (T : Finset ℕ) : Finset F :=
  D.cosetTail c ∪ T.biUnion (D.block c)

/-- The coset family: `C(n/c − 1, t)` sets, all of size `tc + c − 1`, all with
locator head `σ_tail · X^{tc}`. -/
def cosetFamily (c t : ℕ) : Finset (Finset F) :=
  (((range (D.blockCount c)).erase 0).powersetCard t).image (D.cosetSet c)

omit [Fintype F] in
theorem one_mem_block_zero {c : ℕ} (hc0 : 0 < c) : (1 : F) ∈ D.block c 0 :=
  Finset.mem_image.mpr ⟨0, Finset.mem_range.mpr hc0, by simp⟩

omit [Fintype F] in
theorem card_cosetTail {c : ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hB : 0 < D.blockCount c) : (D.cosetTail c).card = c - 1 := by
  rw [cosetTail, Finset.card_erase_of_mem (D.one_mem_block_zero hc0), D.card_block hc hB]

omit [Fintype F] in
theorem cosetSet_subset_pts {c : ℕ} {T : Finset ℕ} :
    D.cosetSet c T ⊆ D.pts := by
  intro x hx
  rcases Finset.mem_union.mp hx with h | h
  · exact D.block_subset_pts c 0 (Finset.mem_of_mem_erase h)
  · obtain ⟨j, -, hj⟩ := Finset.mem_biUnion.mp h
    exact D.block_subset_pts c j hj

omit [Fintype F] in
/-- The tail and the chosen blocks are pairwise disjoint. -/
theorem cosetSet_disjoint {c : ℕ} {T : Finset ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hT : T ⊆ (range (D.blockCount c)).erase 0) :
    Disjoint (D.cosetTail c) (T.biUnion (D.block c)) ∧
      ∀ a ∈ T, ∀ b ∈ T, a ≠ b → Disjoint (D.block c a) (D.block c b) := by
  have hmem : ∀ j ∈ T, j < D.blockCount c ∧ j ≠ 0 := fun j hj =>
    ⟨Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj)), Finset.ne_of_mem_erase (hT hj)⟩
  have hB : 0 < D.blockCount c := by
    rcases T.eq_empty_or_nonempty with rfl | ⟨j, hj⟩
    · exact D.blockCount_pos hc hc0
    · exact lt_of_le_of_lt (Nat.zero_le _) (hmem j hj).1
  refine ⟨?_, fun a ha b hb hne =>
    D.block_disjoint hc (hmem a ha).1 (hmem b hb).1 hne⟩
  rw [Finset.disjoint_right]
  intro x hx hx'
  obtain ⟨j, hj, hjx⟩ := Finset.mem_biUnion.mp hx
  exact (Finset.disjoint_left.mp
    (D.block_disjoint hc (hmem j hj).1 hB (hmem j hj).2) hjx)
    (Finset.mem_of_mem_erase hx')

omit [Fintype F] in
theorem card_cosetSet {c : ℕ} {t : ℕ} {T : Finset ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hB : 0 < D.blockCount c)
    (hT : T ⊆ (range (D.blockCount c)).erase 0) (hTcard : T.card = t) :
    (D.cosetSet c T).card = t * c + (c - 1) := by
  obtain ⟨hd1, hd2⟩ := D.cosetSet_disjoint hc hc0 hT
  have hmem : ∀ j ∈ T, j < D.blockCount c := fun j hj =>
    Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj))
  rw [cosetSet, Finset.card_union_of_disjoint hd1, Finset.card_biUnion hd2,
    Finset.sum_congr rfl (fun j hj => D.card_block hc (hmem j hj)),
    Finset.sum_const, hTcard, smul_eq_mul, D.card_cosetTail hc hc0 hB]
  omega

omit [Fintype F] in
/-- **The coset locator factors**: tail times a polynomial in `X^c`. -/
theorem locator_cosetSet {c : ℕ} {T : Finset ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hT : T ⊆ (range (D.blockCount c)).erase 0) :
    Proxigap.locator (D.cosetSet c T)
      = Proxigap.locator (D.cosetTail c)
        * (Proxigap.locator (T.image fun j => (D.g ^ j) ^ c)).comp
            (Polynomial.X ^ c) := by
  classical
  obtain ⟨hd1, hd2⟩ := D.cosetSet_disjoint hc hc0 hT
  have hmem : ∀ j ∈ T, j < D.blockCount c := fun j hj =>
    Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj))
  have hinj : ∀ a ∈ T, ∀ b ∈ T, (D.g ^ a) ^ c = (D.g ^ b) ^ c → a = b := by
    intro a ha b hb h
    have hBm := D.blockCount_mul hc
    have h' : D.g ^ (a * c) = D.g ^ (b * c) := by rw [pow_mul, pow_mul]; exact h
    have hlt : ∀ x, x < D.blockCount c → x * c < D.n := fun x hx => by
      calc x * c < D.blockCount c * c := (Nat.mul_lt_mul_right hc0).mpr hx
        _ = D.n := hBm
    exact Nat.eq_of_mul_eq_mul_right hc0
      (D.isRoot'.pow_inj (hlt a (hmem a ha)) (hlt b (hmem b hb)) h')
  unfold Proxigap.locator
  rw [cosetSet, Finset.prod_union hd1, Finset.prod_biUnion hd2]
  congr 1
  rw [Polynomial.prod_comp, Finset.prod_image hinj]
  refine Finset.prod_congr rfl fun j hj => ?_
  rw [← Proxigap.locator, D.locator_block hc hc0 (hmem j hj)]
  simp [Polynomial.sub_comp, Polynomial.X_comp, Polynomial.C_comp]

omit [Fintype F] [DecidableEq F] in
theorem natDegree_tail_mul_comp {c t : ℕ} (A : Finset F) (W : Polynomial F)
    (hA : A.card = c - 1) (hc0 : 0 < c) (ht : 0 < t) (hW : W.natDegree ≤ t - 1) :
    (Proxigap.locator A * W.comp (Polynomial.X ^ c)).natDegree ≤ t * c - 1 := by
  refine le_trans Polynomial.natDegree_mul_le ?_
  have h1 : (Proxigap.locator A).natDegree = c - 1 := by
    rw [Proxigap.Domain.natDegree_locator, hA]
  have h2 : (W.comp (Polynomial.X ^ c : Polynomial F)).natDegree ≤ (t - 1) * c := by
    refine le_trans Polynomial.natDegree_comp_le ?_
    rw [Polynomial.natDegree_X_pow]
    exact Nat.mul_le_mul_right _ hW
  obtain ⟨u, rfl⟩ : ∃ u, t = u + 1 := ⟨t - 1, by omega⟩
  have e1 : u + 1 - 1 = u := by omega
  rw [e1] at h2
  have e2 : (u + 1) * c = u * c + c := by ring
  omega

omit [Fintype F] in
/-- **The coset head.**  `σ_S` agrees with `σ_tail · X^{tc}` down to degree
`tc − 1 = r − c`: the family is `(G, r, c−1)`-useful, so `q = c − 1`. -/
theorem natDegree_coset_head_sub {c t : ℕ} {T : Finset ℕ} (hc : c ∣ D.n)
    (hc0 : 0 < c) (ht : 0 < t) (hT : T ⊆ (range (D.blockCount c)).erase 0)
    (hTcard : T.card = t) (hB : 0 < D.blockCount c) :
    ((Proxigap.locator (D.cosetTail c) * Polynomial.X ^ (t * c) : Polynomial F)
      - Proxigap.locator (D.cosetSet c T)).natDegree ≤ t * c - 1 := by
  classical
  have hmem : ∀ j ∈ T, j < D.blockCount c := fun j hj =>
    Finset.mem_range.mp (Finset.mem_of_mem_erase (hT hj))
  have hinj : ∀ a ∈ T, ∀ b ∈ T, (D.g ^ a) ^ c = (D.g ^ b) ^ c → a = b := by
    intro a ha b hb h
    have hBm := D.blockCount_mul hc
    have h' : D.g ^ (a * c) = D.g ^ (b * c) := by rw [pow_mul, pow_mul]; exact h
    have hlt : ∀ x, x < D.blockCount c → x * c < D.n := fun x hx => by
      calc x * c < D.blockCount c * c := (Nat.mul_lt_mul_right hc0).mpr hx
        _ = D.n := hBm
    exact Nat.eq_of_mul_eq_mul_right hc0
      (D.isRoot'.pow_inj (hlt a (hmem a ha)) (hlt b (hmem b hb)) h')
  have hΓcard : (T.image fun j => (D.g ^ j) ^ c).card = t := by
    rw [Finset.card_image_of_injOn (fun a ha b hb h => hinj a ha b hb h), hTcard]
  have hXcomp : ((Polynomial.X : Polynomial F) ^ t).comp (Polynomial.X ^ c)
      = Polynomial.X ^ (t * c) := by
    rw [Polynomial.pow_comp, Polynomial.X_comp, ← pow_mul, Nat.mul_comm c t]
  rw [D.locator_cosetSet hc hc0 hT, ← mul_sub, ← hXcomp, ← Polynomial.sub_comp]
  exact natDegree_tail_mul_comp (c := c) (t := t) (D.cosetTail c)
    (Polynomial.X ^ t - Proxigap.locator (Finset.image (fun j => (D.g ^ j) ^ c) T))
    (D.card_cosetTail hc hc0 hB) hc0 ht (natDegree_X_pow_sub_locator_le ht hΓcard)

omit [Fintype F] in
theorem card_cosetFamily {c t : ℕ} (hc : c ∣ D.n) (hc0 : 0 < c)
    (hB : 0 < D.blockCount c) :
    (D.cosetFamily c t).card = (D.blockCount c - 1).choose t := by
  classical
  have hinj : ∀ T ∈ (((range (D.blockCount c)).erase 0).powersetCard t),
      ∀ T' ∈ (((range (D.blockCount c)).erase 0).powersetCard t),
      D.cosetSet c T = D.cosetSet c T' → T = T' := by
    intro T hT T' hT' heq
    obtain ⟨hTsub, -⟩ := Finset.mem_powersetCard.mp hT
    obtain ⟨hT'sub, -⟩ := Finset.mem_powersetCard.mp hT'
    have key : ∀ A₁ ⊆ (range (D.blockCount c)).erase 0,
        ∀ A₂ ⊆ (range (D.blockCount c)).erase 0,
        D.cosetSet c A₁ = D.cosetSet c A₂ → A₁ ⊆ A₂ := by
      intro A₁ h₁ A₂ h₂ hAB j hj
      have hjr := Finset.mem_range.mp (Finset.mem_of_mem_erase (h₁ hj))
      have hj0 := Finset.ne_of_mem_erase (h₁ hj)
      have hgj : D.g ^ j ∈ D.block c j :=
        Finset.mem_image.mpr ⟨0, Finset.mem_range.mpr hc0, by simp⟩
      have hmm2 : D.g ^ j ∈ D.cosetSet c A₂ := by
        rw [← hAB, cosetSet]
        exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨j, hj, hgj⟩)
      rcases Finset.mem_union.mp hmm2 with h | h
      · exact absurd (Finset.mem_of_mem_erase h)
          (Finset.disjoint_left.mp (D.block_disjoint hc hjr hB hj0) hgj)
      · obtain ⟨j', hj', hj'x⟩ := Finset.mem_biUnion.mp h
        have hj'r := Finset.mem_range.mp (Finset.mem_of_mem_erase (h₂ hj'))
        by_cases hEq : j = j'
        · exact hEq ▸ hj'
        · exact absurd hj'x (Finset.disjoint_left.mp
            (D.block_disjoint hc hjr hj'r hEq) hgj)
    exact Finset.Subset.antisymm (key T hTsub T' hT'sub heq) (key T' hT'sub T hTsub heq.symm)
  rw [cosetFamily, Finset.card_image_of_injOn hinj, Finset.card_powersetCard,
    Finset.card_erase_of_mem (Finset.mem_range.mpr hB), Finset.card_range]

end Smooth

/-- **The stronger ceiling.**  With `t·c ≤ k`, the coset family pushes the answer
`c − 1` grid steps below `(n−k)/n`:

```text
        j  <  n − t·c − (c − 1) .
```

Compare §9's antipodal family, which is the `c = 2` case and moves it by `1`
(at `m = 1`).  Everything else is the same shape; the only change is that
`σ_S` is now a polynomial in `X^c` rather than in `X²`. -/
theorem isDeltaStarGrid_lt_coset (D : Smooth F) {c t k mm j : ℕ}
    (hc : c ∣ D.n) (hc0 : 0 < c) (ht : 0 < t) (hmm : 0 < mm)
    (hB : 0 < D.blockCount c) (hk : t * c ≤ k)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ)
      < ((D.blockCount c - 1).choose t : ℚ))
    (h : IsDeltaStarGrid F D.pts k mm j) :
    j < D.n - (t * c + (c - 1)) := by
  classical
  have htc : 0 < t * c := Nat.mul_pos ht hc0
  have hcp : D.pts.card = D.n := D.card_pts
  have hfib : ∀ α ∈ D.pts, (D.pts.filter fun x => x ^ 1 = α).card = 1 := by
    intro α hα
    have : (D.pts.filter fun x => x ^ 1 = α) = {α} := by
      ext x; simp only [Finset.mem_filter, Finset.mem_singleton, pow_one]
      exact ⟨fun h => h.2, fun h => ⟨h ▸ hα, h⟩⟩
    rw [this, Finset.card_singleton]
  have hfam : ∀ S ∈ D.cosetFamily c t, S ⊆ D.pts ∧ S.card = t * c + (c - 1) ∧
      ((Proxigap.locator (D.cosetTail c) * Polynomial.X ^ (t * c) : Polynomial F)
        - Proxigap.locator S).natDegree ≤ t * c - 1 := by
    intro S hS
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hS
    obtain ⟨hTsub, hTcard⟩ := Finset.mem_powersetCard.mp hT
    exact ⟨D.cosetSet_subset_pts, D.card_cosetSet hc hc0 hB hTsub hTcard,
      D.natDegree_coset_head_sub hc hc0 ht hTsub hTcard hB⟩
  have hlt := isDeltaStarGrid_lt_head (L := D.pts) (G := D.pts) (m := 1)
    (r := t * c + (c - 1)) (e := t * c - 1) (k := k) (mm := mm) (j := j)
    (P := (Proxigap.locator (D.cosetTail c) * Polynomial.X ^ (t * c) : Polynomial F))
    (𝓕 := D.cosetFamily c t)
    one_pos hmm hfam hfib (by omega) (by rw [hcp]; exact D.n_pos)
    (by rw [D.card_cosetFamily hc hc0 hB]; exact hbig) h
  rw [hcp, one_mul] at hlt
  exact hlt

/-- **The gain, stated cleanly.**  With `k = t·c`,

```text
        j  <  n − k − (c − 1) ,
```

`c − 1` grid steps below `PerCode.isDeltaStarGrid_lt_capacity`, against `1` for
the antipodal family.  The list is `C(n/c − 1, t)`, so at `ρ = 1/2`
(`t = k/c = n/(2c)`) it is `C(u−1, u/2)` with `u = n/c`, and beating
`ε*·|F| = 2^128` needs `u ≥ 256`.  Hence `c ≤ n/256` and

```text
        δ*_C  <  (1 − ρ) − (c−1)/n  ≤  (1 − ρ) − 1/256 + 1/n .
```
-/
theorem isDeltaStarGrid_lt_coset_of_eq (D : Smooth F) {c t k mm j : ℕ}
    (hc : c ∣ D.n) (hc0 : 0 < c) (ht : 0 < t) (hmm : 0 < mm)
    (hB : 0 < D.blockCount c) (hk : k = t * c)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ)
      < ((D.blockCount c - 1).choose t : ℚ))
    (h : IsDeltaStarGrid F D.pts k mm j) :
    j < D.n - k - (c - 1) := by
  have hlt := isDeltaStarGrid_lt_coset D hc hc0 ht hmm hB (le_of_eq hk.symm) hbig h
  omega

end Coset

end Proxigap.Domain
