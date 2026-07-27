/-
# Proxigap.Domain.Capacity — the negative half of the grand list challenge

`Proxigap/Challenges.lean` states the prize as a conjunction:

```text
    GrandListChallengeAnswer ρ m δ*
        =  ListBoundHolds ρ m δ* ε*                          (δ* works)
        ∧  ∀ δ > δ*, ¬ ListBoundHolds ρ m δ ε*               (nothing larger does)
```

`ParameterCard.listChallenge_holds_interleaved` proves the **positive** half for
every `δ` below the Johnson radius, giving `δ*(ρ) ≥ 1 − √ρ`.  Until now nothing
in the repository proved a single instance of the **negative** half: no
`¬ ListBoundHolds` existed anywhere, so `δ*` had a proved floor and no proved
ceiling.  `Proxigap.Cartography`'s certified tower witnesses the *shape* of the
ceiling but lives at one fixed field (𝔽₁₉₃), and `ListBoundHolds` quantifies
over arbitrarily large fields, so it cannot refute the predicate.

This module proves the negative half above Shannon capacity:

```text
    ρ = 2^{-s} ,   δ > 1 − ρ      ⟹      ¬ ListBoundHolds ρ m δ ε*
```

for every interleaving `m ≥ 1` (`not_listBoundHolds_of_gt_capacity`).  Hence
`δ*(ρ) ≤ 1 − ρ`, and with the Johnson half the prize quantity is now
**bracketed on both sides by theorems in the challenge's own predicate**:

```text
    1 − √ρ   ≤   δ*(ρ)   ≤   1 − ρ ,        at ρ = 1/2:   0.293 ≤ δ* ≤ 0.5 .
```

## The witness is one line of Reed–Solomon

No counting, no probabilistic argument, no near-capacity tower.  Fix the domain
`L = μ_n`, `n = 2^v`, and a subset `S ⊆ L` of size `n − d`.  The polynomials

```text
        P_λ  =  λ · ∏_{x ∈ S} (X − x) ,        λ ∈ F
```

all have degree `n − d`, so they lie in `RS[F, L, k]` as soon as `n − d < k`;
they all vanish on `S`, so each is within relative distance `d/n` of the **zero
word**; and they are pairwise distinct because they differ at any point of
`L ∖ S`.  So the list around `0` has at least `|F|` members, while the challenge
allows `ε*·|F| = 2^{-128}|F| < |F|`.  Interleaving `m` copies of the same
codeword carries the whole family into `C^{≡m}` unchanged.

The condition `n − d < k` with `d/n ≤ δ` is exactly `ρ + δ > 1` up to the `1/n`
rounding — this is the Singleton/capacity obstruction, and the failure is by a
factor `2^{128}`, not marginally.

## Arbitrarily large fields

`ListBoundHolds` begins `∃ Q₀, ∀ F, Q₀ ≤ |F| → …`, so a refutation must exhibit
fields of unbounded size.  The domain size `n` stays **fixed**: for each `Q₀`
take a prime `p > Q₀` with `p ≡ 1 (mod 2^v)` (`Nat.exists_prime_gt_modEq_one`),
take the element of order `2^v` in the cyclic group `(ZMod p)ˣ`, and feed it to
`Proxigap.Domain.Smooth` — `Bridge.isSmoothDomain` then discharges 680
Definition 2.12.  The arithmetic layer's own domain constructor is what makes
the family available.

## What this does not do

It does not touch the open window `(1 − √ρ, 1 − ρ)`, which is the actual prize.
The corrected conjecture ([Crites–Stewart, ePrint 2025/2046]) puts `δ*` at the
*list-decoding* capacity `H_q^{-1}(1−ρ)`, strictly below `1 − ρ`; refuting there
needs the near-capacity towers of `Proxigap.Cartography` promoted to a family
over growing fields, which is not done here.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Bridge
import Proxigap.Domain.Locator
import Proxigap.Challenges
import Proxigap.ParameterCard
import Mathlib.NumberTheory.PrimesCongruentOne

namespace Proxigap.Domain

open Finset Polynomial

/-! ## 1. The low-weight family around the zero word -/

section Family

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The codeword `λ · ∏_{x ∈ S}(X − x)`, evaluated on the domain. -/
noncomputable def scaledLocator (L S : Finset F) (lam : F) : ↥L → F :=
  fun i => (Polynomial.C lam * Proxigap.locator S).eval (i : F)

omit [Field F] [Fintype F] in
/-- Counting the points of the domain lying in a subset of it. -/
theorem card_univ_filter_mem {L S : Finset F} (hSL : S ⊆ L) :
    ((univ : Finset ↥L).filter fun i : ↥L => (i : F) ∈ S).card = S.card := by
  classical
  refine Finset.card_bij' (fun i _ => (i : F)) (fun x hx => ⟨x, hSL hx⟩) ?_ ?_ ?_ ?_
  · intro i hi; exact (Finset.mem_filter.mp hi).2
  · intro x hx; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hx⟩
  · intro i _; rfl
  · intro x _; rfl

omit [Fintype F] [DecidableEq F] in
/-- `deg ∏_{x ∈ S}(X − x) = |S|`. -/
theorem degree_locator (S : Finset F) :
    (Proxigap.locator S).degree = (S.card : WithBot ℕ) := by
  unfold Proxigap.locator
  rw [Polynomial.degree_prod]
  simp [Polynomial.degree_X_sub_C]

omit [Fintype F] [DecidableEq F] in
/-- Every member of the family is a codeword: its degree is `|S|`. -/
theorem scaledLocator_mem {L S : Finset F} {k : ℕ} (hk : S.card < k) (lam : F) :
    scaledLocator L S lam ∈ Proxigap.RSCode F L k := by
  refine ⟨Polynomial.C lam * Proxigap.locator S, ?_, fun _ => rfl⟩
  have hdeg : (Polynomial.C lam * Proxigap.locator S).degree
      ≤ (Proxigap.locator S).degree := by
    rcases eq_or_ne lam 0 with rfl | hlam
    · simp
    · exact le_of_eq (Polynomial.degree_C_mul hlam)
  rw [degree_locator S] at hdeg
  exact lt_of_le_of_lt hdeg (by exact_mod_cast hk)

omit [Fintype F] in
/-- Every member of the family vanishes on `S`, hence differs from the zero word
in at most `|L| − |S|` places. -/
theorem card_ne_scaledLocator_le {L S : Finset F} (hSL : S ⊆ L) (lam : F) :
    ((univ : Finset ↥L).filter fun i : ↥L => (0 : F) ≠ scaledLocator L S lam i).card
      ≤ L.card - S.card := by
  classical
  have hsub : ((univ : Finset ↥L).filter fun i : ↥L => (0 : F) ≠ scaledLocator L S lam i)
      ⊆ (univ : Finset ↥L).filter fun i : ↥L => (i : F) ∉ S := by
    intro i hi
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun hmem => ?_⟩
    have hzero : scaledLocator L S lam i = 0 := by
      simp only [scaledLocator, Polynomial.eval_mul, (Proxigap.locator_eval_eq_zero_iff S _).mpr hmem,
        mul_zero]
    exact (Finset.mem_filter.mp hi).2 hzero.symm
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := (univ : Finset ↥L)) (p := fun i : ↥L => (i : F) ∈ S)
  rw [card_univ_filter_mem hSL, Finset.card_univ, Fintype.card_coe] at hsplit
  have := Finset.card_le_card hsub
  omega

omit [Fintype F] in
/-- The family is faithful: distinct scalars give distinct codewords, because
they differ at any point of `L ∖ S`. -/
theorem scaledLocator_injective {L S : Finset F} (hSL : S ⊆ L) (hlt : S.card < L.card) :
    Function.Injective (scaledLocator L S) := by
  classical
  obtain ⟨x₀, hx₀⟩ : (L \ S).Nonempty := by
    rw [← Finset.card_pos, Finset.card_sdiff_of_subset hSL]; omega
  have hx₀L : x₀ ∈ L := (Finset.mem_sdiff.mp hx₀).1
  have hx₀S : x₀ ∉ S := (Finset.mem_sdiff.mp hx₀).2
  have hne : (Proxigap.locator S).eval x₀ ≠ 0 := by
    simpa [Proxigap.locator, Polynomial.eval_prod, sub_eq_zero] using
      Finset.prod_ne_zero_iff.mpr fun a ha => sub_ne_zero.mpr (by rintro rfl; exact hx₀S ha)
  intro a b hab
  have := congrFun hab ⟨x₀, hx₀L⟩
  simp only [scaledLocator, Polynomial.eval_mul, Polynomial.eval_C] at this
  exact mul_right_cancel₀ hne this

end Family

/-! ## 2. The list around the zero word is at least `|F|` -/

section List

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The witness.**  Above capacity the interleaved list around the zero word
has at least `|F|` members.

`d` is the allowed number of errors, `S` a set of `|L| − d` points on which the
whole family vanishes.  The hypotheses are `|L| − d < k` (the family fits in the
code — this is `ρ + δ > 1`) and `d/|L| ≤ δ` (the family fits in the ball). -/
theorem card_le_listSize_interleave_zero {L : Finset F} {k d m : ℕ} {δ : ℚ}
    (hm : 0 < m) (hd : 0 < d) (hdL : d ≤ L.card) (hk : L.card - d < k)
    (hδ : ((d : ℚ)) / (L.card : ℚ) ≤ δ) :
    Fintype.card F
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun _ _ => (0 : F)) := by
  classical
  have hLpos : 0 < L.card := lt_of_lt_of_le hd hdL
  obtain ⟨S, hSL, hScard⟩ :=
    Finset.exists_subset_card_eq (s := L) (n := L.card - d) (by omega)
  -- the interleaved family: the same codeword in every slot
  set u : F → (↥L → Fin m → F) := fun lam _i _j => scaledLocator L S lam _i with hu
  have hinj : Function.Injective u := by
    intro a b hab
    refine scaledLocator_injective hSL (by omega) (funext fun i => ?_)
    exact congrFun (congrFun hab i) ⟨0, hm⟩
  have hmem : ∀ lam, u lam ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := by
    intro lam _j
    exact scaledLocator_mem (by omega) lam
  have hdist : ∀ lam, Proxigap.relDist (fun _ _ => (0 : F)) (u lam) ≤ δ := by
    intro lam
    have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
    have hcount : ((univ : Finset ↥L).filter
        fun i : ↥L => (fun _ _ => (0 : F)) i ≠ u lam i).card ≤ d := by
      refine le_trans (Finset.card_le_card fun i hi => ?_)
        (le_of_le_of_eq (card_ne_scaledLocator_le hSL lam) (by omega))
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun heq => ?_⟩
      exact (Finset.mem_filter.mp hi).2 (funext fun _ => heq)
    rw [Proxigap.relDist_eq_div, hcardι]
    have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
    have hnum : ((((univ : Finset ↥L).filter
        fun i : ↥L => (fun _ _ => (0 : F)) i ≠ u lam i).card : ℕ) : ℚ) ≤ (d : ℚ) := by
      exact_mod_cast hcount
    calc ((((univ : Finset ↥L).filter
          fun i : ↥L => (fun _ _ => (0 : F)) i ≠ u lam i).card : ℕ) : ℚ) / (L.card : ℚ)
        ≤ (d : ℚ) / (L.card : ℚ) := by gcongr
      _ ≤ δ := hδ
  -- the image of the family sits inside the list
  set T : Finset (↥L → Fin m → F) := (univ : Finset F).image u with hT
  have hTcard : T.card = Fintype.card F := by
    rw [hT, Finset.card_image_of_injective _ hinj, Finset.card_univ]
  have hsub : (↑T : Set (↥L → Fin m → F))
      ⊆ {c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m |
          Proxigap.relDist (fun _ _ => (0 : F)) c ≤ δ} := by
    intro c hc
    obtain ⟨lam, _, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨hmem lam, hdist lam⟩
  calc Fintype.card F = (↑T : Set (↥L → Fin m → F)).ncard := by
        rw [Set.ncard_coe_finset, hTcard]
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

end List

/-! ## 3. Arbitrarily large fields carrying a fixed smooth domain -/

/-- For every bound `Q` there is a prime `p > Q` with a primitive `2^v`-th root
of unity in `ZMod p` — hence a `Smooth (ZMod p)` domain of size `2^v` inside a
field of size `> Q`.  This is what makes the refutation survive the
`∃ Q₀, ∀ F, Q₀ ≤ |F|` prefix of `ListBoundHolds`. -/
theorem exists_large_prime_smooth (v Q : ℕ) :
    ∃ p : ℕ, ∃ hp : p.Prime, Q < p ∧
      ∃ g : ZMod p, letI := Fact.mk hp; IsPrimitiveRoot g (2 ^ v) := by
  obtain ⟨p, hp, hpQ, hpmod⟩ :=
    Nat.exists_prime_gt_modEq_one (k := 2 ^ v) (max Q 1) (by positivity)
  refine ⟨p, hp, lt_of_le_of_lt (le_max_left _ _) hpQ, ?_⟩
  haveI : Fact p.Prime := ⟨hp⟩
  have hdvd : 2 ^ v ∣ p - 1 := (Nat.modEq_iff_dvd' hp.one_lt.le).mp hpmod.symm
  obtain ⟨g, hg⟩ := IsCyclic.exists_ofOrder_eq_natCard (α := (ZMod p)ˣ)
  have hcard : Nat.card (ZMod p)ˣ = p - 1 := by
    rw [Nat.card_eq_fintype_card, ZMod.card_units p]
  rw [hcard] at hg
  have hne : orderOf g ≠ 0 := by rw [hg]; have := hp.one_lt; omega
  have hdvd' : 2 ^ v ∣ orderOf g := by rw [hg]; exact hdvd
  have hprim : IsPrimitiveRoot (g ^ (orderOf g / 2 ^ v)) (2 ^ v) := by
    have h := IsPrimitiveRoot.orderOf (g ^ (orderOf g / 2 ^ v))
    rwa [orderOf_pow_orderOf_div hne hdvd'] at h
  exact ⟨((g ^ (orderOf g / 2 ^ v) : (ZMod p)ˣ) : ZMod p),
    IsPrimitiveRoot.coe_units_iff.mpr hprim⟩

/-! ## 4. The negative half -/

/-- **The refutation, with explicit parameters.**

For a domain of size `n = 2^v`, a rate realised by `k`, and an error budget `d`
with `n − d < k` and `d/n ≤ δ`, the grand list-decoding bound **fails** — over
every sufficiently large prime field with a smooth domain of that size, the list
around the zero word already has `|F| > ε*·|F|` members. -/
theorem not_listBoundHolds_of_params {ρ δ : ℚ} {m v k d : ℕ}
    (hm : 0 < m) (hd : 0 < d) (hdn : d ≤ 2 ^ v) (hk : 2 ^ v - d < k)
    (hkρ : (k : ℚ) = ρ * ((2 ^ v : ℕ) : ℚ))
    (hδ : ((d : ℚ)) / ((2 ^ v : ℕ) : ℚ) ≤ δ) :
    ¬ Proxigap.ListBoundHolds ρ m δ Proxigap.εstar := by
  rintro ⟨Q₀, hQ⟩
  obtain ⟨p, hp, hpQ, g, hg⟩ := exists_large_prime_smooth v Q₀
  haveI : Fact p.Prime := ⟨hp⟩
  haveI : NeZero p := ⟨hp.ne_zero⟩
  set D : Smooth (ZMod p) := ⟨v, g, hg⟩ with hD
  have hcardL : D.pts.card = 2 ^ v := by rw [D.card_pts]; rfl
  have hcardF : Fintype.card (ZMod p) = p := ZMod.card p
  have hbig := card_le_listSize_interleave_zero (F := ZMod p) (L := D.pts)
    (k := k) (d := d) (m := m) (δ := δ) hm hd (by rw [hcardL]; exact hdn)
    (by rw [hcardL]; exact hk) (by rw [hcardL]; exact_mod_cast hδ)
  have hle := hQ (ZMod p) (by rw [hcardF]; exact hpQ.le) D.pts D.isSmoothDomain k
    (by rw [hcardL]; exact_mod_cast hkρ) (fun _ _ => (0 : ZMod p))
  have hFQ : (0 : ℚ) < (Fintype.card (ZMod p) : ℚ) := by
    rw [hcardF]; exact_mod_cast hp.pos
  have hbigQ : ((Fintype.card (ZMod p) : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode (ZMod p) D.pts k) m) δ
          (fun _ _ => (0 : ZMod p)) : ℚ) := by exact_mod_cast hbig
  have hε1 : Proxigap.εstar < 1 := by unfold Proxigap.εstar; norm_num
  have hεlt : Proxigap.εstar * (Fintype.card (ZMod p) : ℚ)
      < (Fintype.card (ZMod p) : ℚ) := by nlinarith [hFQ, hε1]
  linarith [hbigQ, hle, hεlt]

/-- **`δ* ≤ 1 − ρ + 1/n`.**  Above Shannon capacity, at any admissible domain
size, the challenge bound fails. -/
theorem not_listBoundHolds_of_capacity {ρ δ : ℚ} {m v k : ℕ}
    (hm : 0 < m) (hk1 : 1 ≤ k) (hkn : k ≤ 2 ^ v)
    (hkρ : (k : ℚ) = ρ * ((2 ^ v : ℕ) : ℚ))
    (hδ : 1 - ρ + 1 / ((2 ^ v : ℕ) : ℚ) ≤ δ) :
    ¬ Proxigap.ListBoundHolds ρ m δ Proxigap.εstar := by
  have hnpos : (0 : ℚ) < ((2 ^ v : ℕ) : ℚ) := by positivity
  refine not_listBoundHolds_of_params (d := 2 ^ v - k + 1) hm (by omega)
    (by omega) (by omega) hkρ ?_
  refine le_trans (le_of_eq ?_) hδ
  have hcast : ((2 ^ v - k + 1 : ℕ) : ℚ) = ((2 ^ v : ℕ) : ℚ) - (k : ℚ) + 1 := by
    push_cast [Nat.cast_sub hkn]; ring
  rw [hcast, hkρ]
  field_simp

/-- **The negative half of the grand list challenge**, at every prize rate
`ρ = 2^{-s}` and every radius above Shannon capacity:

```text
        δ  >  1 − 2^{-s}        ⟹        ¬ ListBoundHolds (2^{-s}) m δ ε* .
```

Together with `ParameterCard.listChallenge_holds_interleaved`
(`ListBoundHolds ρ m δ ε*` for `δ < 1 − √ρ`) this brackets the prize quantity
from both sides inside the challenge's own predicate:

```text
        1 − √ρ   ≤   δ*(ρ)   ≤   1 − ρ .
```

The prize rates `1/2, 1/4, 1/8, 1/16` are `s = 1, 2, 3, 4`. -/
theorem not_listBoundHolds_of_gt_capacity (s m : ℕ) (δ : ℚ) (hm : 0 < m)
    (hδ : 1 - (1 : ℚ) / 2 ^ s < δ) :
    ¬ Proxigap.ListBoundHolds ((1 : ℚ) / 2 ^ s) m δ Proxigap.εstar := by
  set ρ : ℚ := (1 : ℚ) / 2 ^ s with hρ
  have hgap : (0 : ℚ) < δ - (1 - ρ) := by linarith
  -- pick a domain size `2^v` with `1/2^v ≤ δ − (1 − ρ)` and `v ≥ s`
  obtain ⟨v₀, hv₀⟩ := pow_unbounded_of_one_lt (R := ℚ) (1 / (δ - (1 - ρ))) (by norm_num : (1:ℚ) < 2)
  set v := max v₀ s with hv
  have hpow : (2 : ℚ) ^ v₀ ≤ (2 : ℚ) ^ v :=
    pow_le_pow_right₀ (by norm_num) (le_max_left _ _)
  have hv0 : (0 : ℚ) < (2 : ℚ) ^ v := by positivity
  have hsmall : 1 / (2 : ℚ) ^ v ≤ δ - (1 - ρ) := by
    have h1 : 1 / (δ - (1 - ρ)) < (2 : ℚ) ^ v := lt_of_lt_of_le hv₀ hpow
    rw [div_lt_iff₀ hgap] at h1
    rw [div_le_iff₀ hv0]
    linarith
  refine not_listBoundHolds_of_capacity (v := v) (k := 2 ^ (v - s)) hm
    (Nat.one_le_two_pow) (Nat.pow_le_pow_right (by norm_num) (by omega)) ?_ ?_
  · have hvs : v - s + s = v := by omega
    push_cast
    rw [hρ, div_mul_eq_mul_div, one_mul, eq_div_iff (by positivity), ← pow_add, hvs]
  · have hcast : ((2 ^ v : ℕ) : ℚ) = (2 : ℚ) ^ v := by push_cast; ring
    rw [hcast]
    linarith [hsmall]

/-! ## 5. The bracket on any answer to the grand challenge -/

/-- **Any answer to the grand list challenge is at most `1 − ρ`.**

If `δ*` answers the challenge then in particular `ListBoundHolds ρ m δ* ε*`
holds, which `not_listBoundHolds_of_gt_capacity` forbids above Shannon
capacity. -/
theorem answer_le_capacity (s m : ℕ) (hm : 0 < m) {δstar : ℚ}
    (h : Proxigap.GrandListChallengeAnswer ((1 : ℚ) / 2 ^ s) m δstar) :
    δstar ≤ 1 - (1 : ℚ) / 2 ^ s := by
  by_contra hcon
  exact not_listBoundHolds_of_gt_capacity s m δstar hm (by linarith [not_le.mp hcon]) h.1

/-- **Any answer to the grand list challenge is at least the Johnson radius.**

If `δ*` answered the challenge below some Johnson-admissible `δ`, its second
clause would refute `ParameterCard.listChallenge_holds_interleaved`. -/
theorem johnson_le_answer (s m : ℕ) {δstar δ : ℚ}
    (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1) (hJ : (1 : ℚ) / 2 ^ s < (1 - δ) ^ 2)
    (h : Proxigap.GrandListChallengeAnswer ((1 : ℚ) / 2 ^ s) m δstar) :
    δ ≤ δstar := by
  by_contra hcon
  refine h.2 δ (not_le.mp hcon) ?_
  refine Proxigap.listChallenge_holds_interleaved m ((1 : ℚ) / 2 ^ s) δ (by positivity) ?_
    hδ0 hδ1 hJ
  rw [div_le_one (by positivity)]
  exact one_le_pow₀ (by norm_num)

/-- **The bracket, in one statement.**  At every prize rate `ρ = 2^{-s}` and
every interleaving `m ≥ 1`, the challenge bound *holds* below the Johnson
radius and *fails* above Shannon capacity.  Both halves are theorems about the
paper's own `ListBoundHolds`. -/
theorem listBoundHolds_bracket (s m : ℕ) (hm : 0 < m) (δ : ℚ)
    (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1) :
    ((1 : ℚ) / 2 ^ s < (1 - δ) ^ 2 →
        Proxigap.ListBoundHolds ((1 : ℚ) / 2 ^ s) m δ Proxigap.εstar)
      ∧ (1 - (1 : ℚ) / 2 ^ s < δ →
        ¬ Proxigap.ListBoundHolds ((1 : ℚ) / 2 ^ s) m δ Proxigap.εstar) := by
  refine ⟨fun hJ => ?_, fun hc => not_listBoundHolds_of_gt_capacity s m δ hm hc⟩
  refine Proxigap.listChallenge_holds_interleaved m ((1 : ℚ) / 2 ^ s) δ (by positivity) ?_
    hδ0 hδ1 hJ
  rw [div_le_one (by positivity)]
  exact one_le_pow₀ (by norm_num)

end Proxigap.Domain
