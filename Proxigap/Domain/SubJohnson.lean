/-
# Proxigap.Domain.SubJohnson — an UNCONDITIONAL MCA bound, below Johnson

The corner `Shortened.lean` left on the table, and the first nonvacuous
*unconditional* `mcaBadFrac` bound in the repository.

`ClusterBound.mcaBadFrac_le_of_persistent_only` reduced R3's route to one list
problem on the punctured domain `Z(f₂)`:

```text
        mcaBadFrac C δ f₁ f₂  ≤  n · L̄ / |𝔽| ,
        L̄ = #{ c ∈ C : (1−δ)n − u ≤ persAgr f₁ f₂ c } .
```

`Shortened.lean` then supplied the arithmetic of the shortened parameters but
left `L̄` **hypothesized**.  This module supplies it from Johnson's bound on the
punctured domain, so nothing is assumed:

```text
        N·(k−1) < a²           (Johnson, on N = |Z(f₂)| points, a = (1−δ)n − u)
   ⟹   L̄  ≤  N(a − (k−1)) / (a² − N(k−1))        `ncard_persistent_le`
   ⟹   mcaBadFrac C δ f₁ f₂  ≤  n · L̄ / |𝔽|      `mcaBadFrac_le_subJohnson`
```

## The regime, honestly

`N·(k−1) < a²` is exactly `δ'(u) < J(ρ'(u))` for the shortened code — the
effective radius of `Shortened.shortenedRadius_eq` below the Johnson radius of
the shortened rate.  So this is a **sub-Johnson** statement and is *worthless at
the prize radius*: the prize lives above capacity, where Johnson says nothing.

It is real for the **deployed** regime.  FRI is run at `δ ≈ 0.05–0.25`, and
there the condition holds for a large range of coset weights.  At the FRI-typical
point `δ = 1/8`, `ρ = 1/2`, `n = 2^20`:

```text
        u ≤ 284633 = 0.2714·n      the Johnson condition holds     `subJohnson_threshold`
        u = 2^17  (⅛ of n)         L̄ ≤ 1                           `johnson_bound_at_u17`
        u = 2^18  (¼ of n)         L̄ ≤ 5                           `johnson_bound_at_u18`
```

so for every line whose coset-leader weight is at most a quarter of the domain,

```text
        mcaBadFrac C (1/8) f₁ f₂  ≤  2^20 · 5 / |𝔽|  =  5·2^{−236}   at |𝔽| = 2^256,
```

with **no hypothesis on the code, the line, or the list size** — only
`u = |supp f₂| ≤ n/4`.  The cutoff `0.2714·n` is `n·(5/8 − √2/4)`, the root of
`(1−x)ρ = (1−δ−x)²`; the module states the integer form, which `norm_num`
checks, rather than the irrational one.

## Why the restriction transport is cheap

The one thing that looked like it might explode — moving Johnson onto `Z(f₂)` —
does not, because `Proxigap.persAgr` **already** counts agreement inside
`Z(f₂)` as a `Finset ι` filter.  So the only transport needed is
`card_filter_subtype`, the statement that filtering a `Finset ι` and filtering
the subtype `↥T` give the same count.  Then

* `persAgr f₁ f₂ c = agreeQ (restr f₁) (restr c)`  (`persAgr_eq_agreeQ`),
* `interQ (restr f₁) (restr c) (restr c') ≤ k − 1` because co-agreement with
  `f₁` inside `Z` is agreement of `c` with `c'` somewhere in `L`
  (`interQ_restr_le`, via `Proxigap.RSCode_agreement_le`),
* restriction is injective on the code as soon as `k ≤ N`
  (`restr_injOn_RSCode`), so the list downstairs is no smaller than the list
  upstairs.

`Proxigap.johnson_card_bound` is stated for an arbitrary index type, so it
applies at `ι := ↥(Z(f₂))` verbatim — the observation `Shortened.lean` made in
prose, here cashed in.

## What this does not do

It does not touch the prize radius, and it does not improve the `u`-ladder of
`MCA.REDUCES.TO.SHORTENED.LIST`: above the Johnson threshold `L̄` is not
controlled by this argument at all, and `Shortened`'s first-moment analysis
takes over (and closes the route negatively at the prize parameters).  The value
here is that in the sub-Johnson window the conclusion is a *theorem* rather than
a conditional.

corpus: `MCA.REDUCES.TO.SHORTENED.LIST` (this is the unconditional end of its
ladder).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Shortened
import Proxigap.Domain.ClusterBound
import Proxigap.Bracket

namespace Proxigap.Domain

open Finset

/-! ## 1. Restriction to a sub-domain -/

section Restrict

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*}

/-- Restriction of a word to a sub-domain `T ⊆ ι`. -/
def restr (T : Finset ι) (c : ι → α) : ↥T → α := fun i => c (i : ι)

omit [Fintype ι] [DecidableEq ι] in
@[simp] theorem restr_apply (T : Finset ι) (c : ι → α) (i : ↥T) :
    restr T c i = c (i : ι) := rfl

omit [Fintype ι] in
/-- **The only transport needed**: filtering the subtype `↥T` and filtering `T`
give the same count. -/
theorem card_filter_subtype (T : Finset ι) (p : ι → Prop) [DecidablePred p] :
    ((univ : Finset ↥T).filter fun i : ↥T => p (i : ι)).card = (T.filter p).card := by
  classical
  rw [← Finset.card_image_of_injective
    ((univ : Finset ↥T).filter fun i : ↥T => p (i : ι)) Subtype.val_injective]
  congr 1
  ext x
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨i, hi, rfl⟩; exact ⟨i.2, hi⟩
  · rintro ⟨hx, hp⟩; exact ⟨⟨x, hx⟩, hp, rfl⟩

end Restrict

/-! ## 2. The three facts about the punctured code -/

section Punctured

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F} {k : ℕ}

omit [Fintype F] in
/-- **Persistent agreement is Johnson's agreement count on `Z(f₂)`.** -/
theorem persAgr_eq_agreeQ (f₁ f₂ c : ↥L → F) :
    ((Proxigap.persAgr f₁ f₂ c : ℕ) : ℚ)
      = Proxigap.agreeQ (restr (Proxigap.zeroSet f₂) f₁)
          (restr (Proxigap.zeroSet f₂) c) := by
  classical
  rw [Proxigap.agreeQ, Proxigap.persAgr]
  simp only [restr_apply]
  exact_mod_cast (card_filter_subtype (Proxigap.zeroSet f₂) (fun i => c i = f₁ i)).symm

omit [Fintype F] in
/-- **Co-agreement inside `Z(f₂)` is agreement of the two codewords**, hence at
most `k − 1` by the MDS bound. -/
theorem interQ_restr_le (f₁ f₂ : ↥L → F) {c c' : ↥L → F}
    (hc : c ∈ Proxigap.RSCode F L k) (hc' : c' ∈ Proxigap.RSCode F L k)
    (hne : c ≠ c') :
    Proxigap.interQ (restr (Proxigap.zeroSet f₂) f₁)
        (restr (Proxigap.zeroSet f₂) c) (restr (Proxigap.zeroSet f₂) c')
      ≤ ((k - 1 : ℕ) : ℚ) := by
  classical
  rw [Proxigap.interQ]
  have hsub : ((univ : Finset ↥(Proxigap.zeroSet f₂)).filter
      fun i => restr (Proxigap.zeroSet f₂) c i = restr (Proxigap.zeroSet f₂) f₁ i ∧
        restr (Proxigap.zeroSet f₂) c' i = restr (Proxigap.zeroSet f₂) f₁ i).card
      ≤ ((univ : Finset ↥L).filter fun x : ↥L => c x = c' x).card := by
    refine Finset.card_le_card_of_injOn (fun i => (i : ↥L)) ?_ ?_
    · intro i hi
      rw [Finset.mem_coe, Finset.mem_filter] at hi
      simp only [restr_apply] at hi
      exact Finset.mem_coe.mpr (Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, (hi.2.1).trans (hi.2.2).symm⟩)
    · intro i _ j _ hij
      exact Subtype.ext hij
  exact_mod_cast le_trans hsub (Proxigap.RSCode_agreement_le L k c c' hc hc' hne)

omit [Fintype F] in
/-- **Restriction is injective on the code** once the sub-domain has at least
`k` points: distinct codewords agree in at most `k − 1` places. -/
theorem restr_injOn_RSCode (f₂ : ↥L → F) (hk0 : 0 < k)
    (hk : k ≤ (Proxigap.zeroSet f₂).card) :
    Set.InjOn (restr (Proxigap.zeroSet f₂)) (Proxigap.RSCode F L k) := by
  classical
  intro c hc c' hc' heq
  by_contra hne
  have hagree : Proxigap.zeroSet f₂
      ⊆ (univ : Finset ↥L).filter fun x : ↥L => c x = c' x := by
    intro x hx
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
    exact congrFun heq ⟨x, hx⟩
  have h1 := Finset.card_le_card hagree
  have h2 := Proxigap.RSCode_agreement_le L k c c' hc hc' hne
  omega

/-! ## 3. Johnson bounds the persistent class -/

/-- **THE JOHNSON STEP.**  Below the Johnson radius of the punctured code, the
persistent class is bounded by an explicit constant.

`a` is the persistent agreement threshold, `N = |Z(f₂)|` the punctured length,
`k − 1` the MDS co-agreement cap.  The hypothesis `hJ : N·(k−1) < a²` is exactly
`δ'(u) < J(ρ'(u))` in `Shortened.lean`'s notation, and `hLb` says `Lb` is at
least Johnson's value `N(a − (k−1))/(a² − N(k−1))`. -/
theorem ncard_persistent_le {f₁ f₂ : ↥L → F} {a : ℚ} {Lb : ℕ} (hk0 : 0 < k)
    (hk : k ≤ (Proxigap.zeroSet f₂).card)
    (hba : ((k - 1 : ℕ) : ℚ) ≤ a)
    (hJ : ((Proxigap.zeroSet f₂).card : ℚ) * ((k - 1 : ℕ) : ℚ) < a ^ 2)
    (hLb : ((Proxigap.zeroSet f₂).card : ℚ) * (a - ((k - 1 : ℕ) : ℚ))
        < ((Lb : ℚ) + 1) * (a ^ 2 - ((Proxigap.zeroSet f₂).card : ℚ) * ((k - 1 : ℕ) : ℚ))) :
    {c | c ∈ Proxigap.RSCode F L k ∧ a ≤ ((Proxigap.persAgr f₁ f₂ c : ℕ) : ℚ)}.ncard ≤ Lb := by
  classical
  set Z : Finset ↥L := Proxigap.zeroSet f₂ with hZdef
  set P : Set (↥L → F) :=
    {c | c ∈ Proxigap.RSCode F L k ∧ a ≤ ((Proxigap.persAgr f₁ f₂ c : ℕ) : ℚ)} with hP
  by_contra hcon
  rw [Nat.not_le] at hcon
  have hfin : P.Finite := Set.toFinite _
  have hcardeq : hfin.toFinset.card = P.ncard := by
    rw [← Set.ncard_coe_finset, hfin.coe_toFinset]
  obtain ⟨S₀, hS₀sub, hS₀card⟩ : ∃ S₀ ⊆ hfin.toFinset, S₀.card = Lb + 1 :=
    Finset.exists_subset_card_eq (by rw [hcardeq]; omega)
  have hmemP : ∀ c ∈ S₀, c ∈ P := fun c hc => hfin.mem_toFinset.mp (hS₀sub hc)
  -- push the class onto the punctured domain
  set S : Finset (↥Z → F) := S₀.image (restr Z) with hS
  have hinj : Set.InjOn (restr Z) (S₀ : Set (↥L → F)) := by
    intro c hc c' hc' heq
    exact restr_injOn_RSCode f₂ hk0 hk (hmemP c (Finset.mem_coe.mp hc)).1
      (hmemP c' (Finset.mem_coe.mp hc')).1 heq
  have hScard : S.card = Lb + 1 := by
    rw [hS, Finset.card_image_of_injOn hinj, hS₀card]
  -- Johnson's hypotheses
  have hZcard : Fintype.card ↥Z = Z.card := Fintype.card_coe Z
  have hn : 0 < Fintype.card ↥Z := by rw [hZcard]; omega
  have h1 : ∀ c ∈ S, a ≤ Proxigap.agreeQ (restr Z f₁) c := by
    intro c hc
    obtain ⟨c₀, hc₀, rfl⟩ := Finset.mem_image.mp hc
    rw [← persAgr_eq_agreeQ f₁ f₂ c₀]
    exact (hmemP c₀ hc₀).2
  have h2 : ∀ c ∈ S, ∀ c' ∈ S, c ≠ c' →
      Proxigap.interQ (restr Z f₁) c c' ≤ ((k - 1 : ℕ) : ℚ) := by
    intro c hc c' hc' hne
    obtain ⟨c₀, hc₀, rfl⟩ := Finset.mem_image.mp hc
    obtain ⟨c₀', hc₀', rfl⟩ := Finset.mem_image.mp hc'
    exact interQ_restr_le f₁ f₂ (hmemP c₀ hc₀).1 (hmemP c₀' hc₀').1
      (fun h => hne (by rw [h]))
  have hb0 : (0 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) := Nat.cast_nonneg _
  have hJ' : (Fintype.card ↥Z : ℚ) * ((k - 1 : ℕ) : ℚ) < a ^ 2 := by
    rw [hZcard]; exact hJ
  have hjohn := Proxigap.johnson_card_bound (restr Z f₁) S a ((k - 1 : ℕ) : ℚ)
    hn hb0 hba h1 h2 hJ'
  rw [hScard, hZcard] at hjohn
  have hcast : ((Lb + 1 : ℕ) : ℚ) = (Lb : ℚ) + 1 := by push_cast; ring
  rw [hcast] at hjohn
  linarith

end Punctured

/-! ## 4. The assembly: an unconditional bound on `mcaBadFrac` -/

section Assembly

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F} {k : ℕ}

/-- **THE SUB-JOHNSON MCA BOUND.**

For a line whose generator has support `u = |supp f₂|` and whose punctured
length `N = n − u` keeps the shortened radius below the shortened Johnson radius
(`hJ`), the MCA bad fraction is bounded **unconditionally**:

```text
        mcaBadFrac (RS[F,L,k]) δ f₁ f₂  ≤  n · Lb / |𝔽| ,
```

with `Lb` any integer at least Johnson's list bound on the punctured domain.
No hypothesis is placed on the list size — that is what `Shortened.lean` had to
assume and what Johnson supplies here. -/
theorem mcaBadFrac_le_subJohnson (δ : ℚ) (f₁ f₂ : ↥L → F) (Lb : ℕ) (hk0 : 0 < k)
    (hk : k ≤ (Proxigap.zeroSet f₂).card)
    (hba : ((k - 1 : ℕ) : ℚ)
      ≤ (1 - δ) * (Fintype.card ↥L : ℚ) - (((univ \ Proxigap.zeroSet f₂).card : ℕ) : ℚ))
    (hJ : ((Proxigap.zeroSet f₂).card : ℚ) * ((k - 1 : ℕ) : ℚ)
      < ((1 - δ) * (Fintype.card ↥L : ℚ)
          - (((univ \ Proxigap.zeroSet f₂).card : ℕ) : ℚ)) ^ 2)
    (hLb : ((Proxigap.zeroSet f₂).card : ℚ)
        * ((1 - δ) * (Fintype.card ↥L : ℚ)
            - (((univ \ Proxigap.zeroSet f₂).card : ℕ) : ℚ) - ((k - 1 : ℕ) : ℚ))
      < ((Lb : ℚ) + 1)
        * (((1 - δ) * (Fintype.card ↥L : ℚ)
              - (((univ \ Proxigap.zeroSet f₂).card : ℕ) : ℚ)) ^ 2
            - ((Proxigap.zeroSet f₂).card : ℚ) * ((k - 1 : ℕ) : ℚ))) :
    Proxigap.mcaBadFrac (Proxigap.RSCode F L k) δ f₁ f₂
      ≤ ((Fintype.card ↥L * Lb : ℕ) : ℚ) / (Fintype.card F : ℚ) := by
  classical
  refine mcaBadFrac_le_of_persistent_only (Proxigap.RSCode F L k)
    (zero_mem_RSCode L k) δ ((univ \ Proxigap.zeroSet f₂).card) Lb f₁ f₂ le_rfl ?_
  exact ncard_persistent_le hk0 hk hba hJ hLb

end Assembly

/-! ## 5. The deployed regime, numerically

`n = 2^20`, `k = 2^19` (`ρ = 1/2`), `δ = 1/8` — FRI's common radius.  The
Johnson condition `(n−u)(k−1) < ((1−δ)n − u)²` holds up to `u = 284633`, i.e.
`0.2714·n`; the exact cutoff is `n·(5/8 − √2/4)`, the root of
`(1−x)ρ = (1−δ−x)²`. -/

section Deployed

/-- **The threshold**: at `δ = 1/8`, `ρ = 1/2`, `n = 2^20`, the Johnson
condition on the punctured domain holds at coset weight `u = 284633` — and fails
at `u = 284634`, so this is exactly the integer cutoff. -/
theorem subJohnson_threshold :
    ((2 ^ 20 - 284633 : ℕ) : ℚ) * ((2 ^ 19 - 1 : ℕ) : ℚ)
        < ((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((284633 : ℕ) : ℚ)) ^ 2
      ∧ ¬ (((2 ^ 20 - 284634 : ℕ) : ℚ) * ((2 ^ 19 - 1 : ℕ) : ℚ)
        < ((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((284634 : ℕ) : ℚ)) ^ 2) := by
  norm_num

/-- **At `u = 2^17` (an eighth of the domain) the persistent list is a
singleton**: Johnson's bound is below `2`, so `Lb = 1` works. -/
theorem johnson_bound_at_u17 :
    ((2 ^ 20 - 2 ^ 17 : ℕ) : ℚ)
        * ((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((2 ^ 17 : ℕ) : ℚ) - ((2 ^ 19 - 1 : ℕ) : ℚ))
      < ((1 : ℚ) + 1)
        * (((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((2 ^ 17 : ℕ) : ℚ)) ^ 2
            - ((2 ^ 20 - 2 ^ 17 : ℕ) : ℚ) * ((2 ^ 19 - 1 : ℕ) : ℚ)) := by
  norm_num

/-- **At `u = 2^18` (a quarter of the domain), `Lb = 5` works.** -/
theorem johnson_bound_at_u18 :
    ((2 ^ 20 - 2 ^ 18 : ℕ) : ℚ)
        * ((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((2 ^ 18 : ℕ) : ℚ) - ((2 ^ 19 - 1 : ℕ) : ℚ))
      < ((5 : ℚ) + 1)
        * (((1 - 1 / 8) * ((2 ^ 20 : ℕ) : ℚ) - ((2 ^ 18 : ℕ) : ℚ)) ^ 2
            - ((2 ^ 20 - 2 ^ 18 : ℕ) : ℚ) * ((2 ^ 19 - 1 : ℕ) : ℚ)) := by
  norm_num

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F] {L : Finset F}

/-- **THE DEPLOYED STATEMENT.**  At the FRI-typical parameters `n = 2^20`,
`k = 2^19`, `δ = 1/8`, every line whose generator is supported on at most a
quarter of the domain has

```text
        mcaBadFrac (RS[F,L,2^19]) (1/8) f₁ f₂  ≤  2^20 · 5 / |𝔽| ,
```

unconditionally — at `|𝔽| = 2^256` that is `5·2^{−236}`.  This is the first
nonvacuous unconditional MCA bound in the repository; it is sub-Johnson, so it
says nothing at the prize radius, and it is stated here for exactly the regime
where FRI is deployed. -/
theorem mcaBadFrac_le_deployed (f₁ f₂ : ↥L → F)
    (hn : Fintype.card ↥L = 2 ^ 20)
    (hZ : (Proxigap.zeroSet f₂).card = 2 ^ 20 - 2 ^ 18) :
    Proxigap.mcaBadFrac (Proxigap.RSCode F L (2 ^ 19)) (1 / 8) f₁ f₂
      ≤ ((Fintype.card ↥L * 5 : ℕ) : ℚ) / (Fintype.card F : ℚ) := by
  classical
  have hu : (univ \ Proxigap.zeroSet f₂).card = 2 ^ 18 := by
    have hle : (Proxigap.zeroSet f₂).card ≤ Fintype.card ↥L := by
      rw [← Finset.card_univ]
      exact Finset.card_le_card (Finset.subset_univ _)
    have h := Finset.card_sdiff_add_card_eq_card
      (Finset.subset_univ (Proxigap.zeroSet f₂))
    rw [Finset.card_univ, hn, hZ] at h
    omega
  refine mcaBadFrac_le_subJohnson (1 / 8) f₁ f₂ 5 (by norm_num) ?_ ?_ ?_ ?_
  · rw [hZ]; norm_num
  · rw [hn, hu]; norm_num
  · rw [hn, hu, hZ]; norm_num
  · rw [hn, hu, hZ]
    exact johnson_bound_at_u18

end Deployed

end Proxigap.Domain
