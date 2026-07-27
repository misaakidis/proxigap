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

**What is here and what is not.**  `card_le_listSize_head` is Lemma C.5 in full
generality — arbitrary head `P`, arbitrary family, the `(G,r,q)`-useful condition
stated where it bites (as `deg(P − σ_S) ≤ e`).  `not_listBoundHoldsFor_head` and
`isDeltaStarGrid_lt_head` turn any such family into a per-code ceiling.  The
`q = 0` family is discharged (`choose_le_listSize_kkh`) and instantiated on smooth
domains.  **The odd antipodal family is not discharged** — that is the remaining
step, and it is pure polynomial bookkeeping:
`σ_S = (Y − α₀)·∏_{α∈T}(Y² − α²)` for the odd branch, whose head is
`Y^r − α₀Y^{r−1}` with remainder of degree `≤ r−2`.  No analytic input either
way: the family is explicit and the count is a binomial coefficient.

Standard axioms; zero `sorry`; **no `native_decide`**, unlike `Cartography`.
-/
import Proxigap.Domain.PerCode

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

end Proxigap.Domain
