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

## Sharpening: the endpoint, and why that is the end

`not_listBoundHolds_at_half_capacity` closes the endpoint at rate `1/2`: the
bound fails **at** `δ = 1 − ρ`, not merely above it, so `δ*(1/2) < 1/2`
strictly (`answer_lt_capacity`).  The mechanism is different and sharper — at
the capacity radius the list around `x ↦ x^k` is `C(n, k)`, matching the packing
upper bound `listSize_at_capacity_le`, so it is the true worst case.

**Below the endpoint the ceiling cannot move, and the obstruction is the
quantifier.**  `ListBoundHolds` is `∃ Q₀, ∀ F, Q₀ ≤ |F| → …`, so `δ*` is a
single rational valid for **arbitrarily large fields**.  The corrected
conjecture ([Crites–Stewart, ePrint 2025/2046] — as interpreted here; see
`Bracket.lean`) puts `δ*` at the *list-decoding*
capacity `H_q^{-1}(1−ρ)`, but that quantity is **field-dependent** and
`H_q^{-1}(1−ρ) → 1 − ρ` as `q → ∞`: the gap is `Θ(1/log q)`.  A field-dependent
radius cannot bound a field-independent `δ*`.

Both available mechanisms hit the same wall, for the same reason:

* *Counting / covering.*  The average list over all received words is
  `≈ q^{n(ρ + H_q(δ) − 1)}`, so a refutation at `δ = 1 − ρ − θ` needs
  `θ·log₂ q < H₂(δ)` — i.e. `q` **bounded** in terms of `θ`.  It cannot supply
  arbitrarily large fields.
* *Near-capacity towers* (`Proxigap.Cartography`).  Lists of size `2^{Θ(n)}` at
  gap `Θ(1/n)` to capacity.  At a *fixed* gap `θ` the tower has fixed depth
  `n ≈ 1/θ`, hence a **constant** list, which loses to the `ε*·|F|` budget once
  `|F|` is large.  This is also why the tower over the single field 𝔽₁₉₃ cannot
  refute the predicate at all.

So a refutation at any fixed `δ < 1 − ρ` requires a family with **super-constant
lists at a fixed radius strictly below capacity, over unboundedly large
fields** — which is exactly the negation of the challenge's positive half.
**Sharpening the ceiling past the endpoint is not a step toward solving the
prize; it is solving it.**

**Where the mismatch actually lies (corrected 2026-07-27).**  An earlier version
of this docstring blamed `Proxigap.Bracket` and `Proxigap.Cartography` for
describing the envelope as `δ* ≤ capacity − Θ(1/log|𝔽|)`.  That was aimed at the
wrong target.  [ABF26] page 5 states the challenge **per code**:

> *determine the largest `δ*_C ∈ [0,1]` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`,
> assuming `|F|` is sufficiently large so that such a `δ*_C` exists* …
> *Ideally we could determine this `δ*_C` for every Reed–Solomon code
> `RS[F,L,k]`, namely, for every choice of `F`, `L`, and `k`.*

So the paper's `δ*_C` **is** field-dependent, `Bracket` and `Cartography` are
correct about it, and the `Θ(1/log|𝔽|)` envelope is a bound on the right object.
It is `Proxigap.Challenges.ListBoundHolds` — with its `∃ Q₀, ∀ F, Q₀ ≤ |F|`
prefix — that is the outlier: it renders a per-code question as a uniform
asymptotic one.  Everything above about the quantifier is a fact about *that
rendering*, not about the prize.  See `G-TRANSCRIPTION` in
`Proxigap/Domain/GAPS.md`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Bridge
import Proxigap.Domain.Locator
import Proxigap.Domain.WorstCase
import Proxigap.Domain.Condensate
import Proxigap.Challenges
import Proxigap.ParameterCard
import Mathlib.NumberTheory.PrimesCongruentOne
import Mathlib.NumberTheory.Fermat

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
theorem exists_primitiveRoot_of_dvd {p : ℕ} (hp : p.Prime) {v : ℕ}
    (hdvd : 2 ^ v ∣ p - 1) :
    ∃ g : ZMod p, letI := Fact.mk hp; IsPrimitiveRoot g (2 ^ v) := by
  haveI : Fact p.Prime := ⟨hp⟩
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

theorem exists_large_prime_smooth (v Q : ℕ) :
    ∃ p : ℕ, ∃ hp : p.Prime, Q < p ∧
      ∃ g : ZMod p, letI := Fact.mk hp; IsPrimitiveRoot g (2 ^ v) := by
  obtain ⟨p, hp, hpQ, hpmod⟩ :=
    Nat.exists_prime_gt_modEq_one (k := 2 ^ v) (max Q 1) (by positivity)
  exact ⟨p, hp, lt_of_le_of_lt (le_max_left _ _) hpQ,
    exists_primitiveRoot_of_dvd hp ((Nat.modEq_iff_dvd' hp.one_lt.le).mp hpmod.symm)⟩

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

/-! ## 6. At the capacity radius exactly: the list is `C(n, k)` -/

section AtCapacity

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- The received word `x ↦ x^k` — one degree above the code. -/
def capacityWord (L : Finset F) (k : ℕ) : ↥L → F := fun i => (i : F) ^ k

/-- For a `k`-subset `T`, the codeword `X^k − σ_T`.  Both terms are monic of
degree `k`, so the difference has degree `< k` and lies in `RS[F, L, k]`; and it
agrees with `x^k` exactly on `T`. -/
noncomputable def capacityCodeword (L : Finset F) (k : ℕ) (T : Finset F) : ↥L → F :=
  fun i => ((Polynomial.X ^ k - Proxigap.locator T : Polynomial F)).eval (i : F)

omit [Fintype F] [DecidableEq F] in
theorem capacityCodeword_mem {L T : Finset F} {k : ℕ} (hT : T.card = k) :
    capacityCodeword L k T ∈ Proxigap.RSCode F L k := by
  refine ⟨Polynomial.X ^ k - Proxigap.locator T, ?_, fun _ => rfl⟩
  have hX : (Polynomial.X ^ k : Polynomial F).degree = (k : WithBot ℕ) :=
    Polynomial.degree_X_pow k
  have hL : (Proxigap.locator T).degree = (k : WithBot ℕ) := by rw [degree_locator, hT]
  have hlc : (Polynomial.X ^ k : Polynomial F).leadingCoeff
      = (Proxigap.locator T).leadingCoeff := by
    rw [(Polynomial.monic_X_pow k : (Polynomial.X ^ k : Polynomial F).Monic),
      (Proxigap.Domain.locator_monic T)]
  have h := Polynomial.degree_sub_lt (hX.trans hL.symm)
    (Polynomial.monic_X_pow (R := F) k).ne_zero hlc
  rwa [hX] at h

omit [Fintype F] [DecidableEq F] in
/-- **The agreement set is `T` on the nose.** -/
theorem capacityWord_eq_iff {L T : Finset F} {k : ℕ} (i : ↥L) :
    capacityWord L k i = capacityCodeword L k T i ↔ (i : F) ∈ T := by
  rw [capacityWord, capacityCodeword]
  simp only [Polynomial.eval_sub, Polynomial.eval_pow, Polynomial.eval_X]
  rw [eq_comm, sub_eq_self]
  exact Proxigap.locator_eval_eq_zero_iff T _

omit [Fintype F] in
theorem card_ne_capacityCodeword {L T : Finset F} {k : ℕ} (hTL : T ⊆ L) (hT : T.card = k) :
    ((univ : Finset ↥L).filter
        fun i : ↥L => capacityWord L k i ≠ capacityCodeword L k T i).card = L.card - k := by
  classical
  have hcong : ((univ : Finset ↥L).filter
      fun i : ↥L => capacityWord L k i = capacityCodeword L k T i)
      = (univ : Finset ↥L).filter fun i : ↥L => (i : F) ∈ T :=
    Finset.filter_congr fun i _ => by rw [capacityWord_eq_iff i]
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := (univ : Finset ↥L))
    (p := fun i : ↥L => capacityWord L k i = capacityCodeword L k T i)
  rw [hcong, card_univ_filter_mem hTL, hT, Finset.card_univ, Fintype.card_coe] at hsplit
  have hle : k ≤ L.card := hT ▸ Finset.card_le_card hTL
  have : ((univ : Finset ↥L).filter
      fun i : ↥L => ¬ capacityWord L k i = capacityCodeword L k T i).card = L.card - k := by
    omega
  simpa [ne_eq] using this

omit [Fintype F] [DecidableEq F] in
/-- Distinct `k`-subsets give distinct codewords: `T` is recovered as the
agreement set. -/
theorem capacityCodeword_injOn {L : Finset F} {k : ℕ} {T T' : Finset F}
    (hTL : T ⊆ L) (hTL' : T' ⊆ L)
    (h : capacityCodeword L k T = capacityCodeword L k T') : T = T' := by
  ext x
  constructor
  · intro hx
    have := (capacityWord_eq_iff (L := L) (T := T) (k := k) ⟨x, hTL hx⟩).mpr hx
    rw [h] at this
    exact (capacityWord_eq_iff (L := L) (T := T') (k := k) ⟨x, hTL hx⟩).mp this
  · intro hx
    have := (capacityWord_eq_iff (L := L) (T := T') (k := k) ⟨x, hTL' hx⟩).mpr hx
    rw [← h] at this
    exact (capacityWord_eq_iff (L := L) (T := T) (k := k) ⟨x, hTL' hx⟩).mp this

/-- **The list at the capacity radius has `C(n, k)` members.**

Take the received word `x ↦ x^k`.  For *every* `k`-subset `T` of the domain,
`X^k − σ_T` is a codeword agreeing with it exactly on `T`, hence at relative
distance exactly `(n−k)/n = 1 − ρ`.  Distinct `T` give distinct codewords, so

```text
        |Λ(RS[F, L, k], (n−k)/n, x^k)|  ≥  C(n, k) .
```

`listSize_at_capacity_le` below gives the matching upper bound `|Λ| ≤ C(n,k)`
for *every* received word (the packing bound of `WorstCase` at `m = k`), so on
the base code the capacity-radius worst case is exactly `C(n,k)`, attained by
`x^k`.

**The value depends only on `n` and `k` — not on the field.**  That is precisely
why this construction closes the endpoint `δ = 1 − ρ` and cannot be pushed below
it: a refutation at a *fixed* `δ < 1 − ρ` would need lists growing with `|F|` at
a fixed radius strictly inside the window, which is the grand challenge itself. -/
theorem choose_le_listSize_interleave_capacity {L : Finset F} {k m : ℕ} {δ : ℚ}
    (hm : 0 < m) (hLpos : 0 < L.card)
    (hδ : ((L.card - k : ℕ) : ℚ) / (L.card : ℚ) ≤ δ) :
    L.card.choose k
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun i _ => capacityWord L k i) := by
  classical
  set u : Finset F → (↥L → Fin m → F) :=
    fun T _i _j => capacityCodeword L k T _i with hu
  set P : Finset (Finset F) := L.powersetCard k with hP
  have hmemP : ∀ T ∈ P, T ⊆ L ∧ T.card = k := by
    intro T hT; exact Finset.mem_powersetCard.mp hT
  have hmem : ∀ T ∈ P, u T ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := by
    intro T hT _j
    exact capacityCodeword_mem (hmemP T hT).2
  have hdist : ∀ T ∈ P,
      Proxigap.relDist (fun i _ => capacityWord L k i) (u T) ≤ δ := by
    intro T hT
    obtain ⟨hTL, hTcard⟩ := hmemP T hT
    have hcardι : Fintype.card ↥L = L.card := Fintype.card_coe L
    have hfe : ((univ : Finset ↥L).filter
        fun i : ↥L => (fun i : ↥L => fun _ : Fin m => capacityWord L k i) i ≠ u T i)
        = (univ : Finset ↥L).filter
            fun i : ↥L => capacityWord L k i ≠ capacityCodeword L k T i := by
      refine Finset.filter_congr fun i _ => ?_
      constructor
      · intro hne heq; exact hne (funext fun _ => heq)
      · intro hne heq; exact hne (congrFun heq ⟨0, hm⟩)
    have hcount : ((univ : Finset ↥L).filter
        fun i : ↥L => (fun i : ↥L => fun _ : Fin m => capacityWord L k i) i ≠ u T i).card
        ≤ L.card - k := by
      rw [hfe, card_ne_capacityCodeword hTL hTcard]
    rw [Proxigap.relDist_eq_div, hcardι]
    have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
    have hnum : ((((univ : Finset ↥L).filter
        fun i : ↥L => (fun i : ↥L => fun _ : Fin m => capacityWord L k i) i ≠ u T i).card : ℕ) : ℚ)
        ≤ ((L.card - k : ℕ) : ℚ) := by exact_mod_cast hcount
    calc ((((univ : Finset ↥L).filter
          fun i : ↥L => (fun i : ↥L => fun _ : Fin m => capacityWord L k i) i ≠ u T i).card : ℕ) : ℚ)
            / (L.card : ℚ)
        ≤ ((L.card - k : ℕ) : ℚ) / (L.card : ℚ) := by gcongr
      _ ≤ δ := hδ
  set T₀ : Finset (↥L → Fin m → F) := P.image u with hT₀
  have hT₀card : T₀.card = L.card.choose k := by
    rw [hT₀, Finset.card_image_of_injOn, hP, Finset.card_powersetCard]
    intro T hT T' hT' heq
    exact capacityCodeword_injOn (hmemP T hT).1 (hmemP T' hT').1 (funext fun i =>
      congrFun (congrFun heq i) ⟨0, hm⟩)
  have hsub : (↑T₀ : Set (↥L → Fin m → F))
      ⊆ {c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m |
          Proxigap.relDist (fun i _ => capacityWord L k i) c ≤ δ} := by
    intro c hc
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hc)
    exact ⟨hmem T hT, hdist T hT⟩
  calc L.card.choose k = (↑T₀ : Set (↥L → Fin m → F)).ncard := by
        rw [Set.ncard_coe_finset, hT₀card]
    _ ≤ _ := Set.ncard_le_ncard hsub (Set.toFinite _)

/-- **The matching upper bound.**  `WorstCase.listSize_mul_choose_le` at `m = k`:
at the capacity radius every received word has `|Λ| ≤ C(n,k)`.  Together with
`choose_le_listSize_interleave_capacity` this pins the capacity-radius worst
case at `C(n,k)` exactly. -/
theorem listSize_at_capacity_le (D : Smooth F) {k : ℕ} (hk : k ≤ D.n)
    (f : ↥D.pts → F) :
    Proxigap.listSize (Proxigap.RSCode F D.pts k)
        (((D.n - k : ℕ) : ℚ) / (D.n : ℚ)) f ≤ D.n.choose k := by
  have h := D.listSize_mul_choose_le (k := k) (m := k) hk f
  rwa [Nat.choose_self, mul_one] at h

end AtCapacity

/-! ## 7. The endpoint: the bound fails *at* Shannon capacity -/

/-- **The bound fails at `δ = 1 − ρ` itself**, at rate `ρ = 1/2` and every
interleaving `m ≥ 1`.  Hence `δ*(1/2) < 1/2` **strictly**, sharpening
`answer_le_capacity`.

The mechanism is `choose_le_listSize_interleave_capacity`: the list is `C(n,k)`,
which depends on the domain and **not** on the field, so a refutation needs a
family in which the domain is large relative to the field.  Fermat numbers
supply one: every odd prime factor of `F_j = 2^{2^j} + 1` is `≡ 1 (mod 2^{j+1})`
(`Nat.pow_pow_add_primeFactors_one_lt`), so `p = minFac F_j` carries a smooth
domain of size `n = 2^{j+1}` while `p ≤ 2^{2^j} + 1 = 2^{n/2} + 1`.  Then
`C(n, n/2) > 2^{n − j} > p` by `Nat.four_pow_lt_mul_centralBinom`, and the list
beats the whole field, let alone `ε*·|F|`. -/
theorem not_listBoundHolds_at_half_capacity (m : ℕ) (hm : 0 < m) :
    ¬ Proxigap.ListBoundHolds (1 / 2 : ℚ) m (1 / 2 : ℚ) Proxigap.εstar := by
  rintro ⟨Q₀, hQ⟩
  -- a Fermat index large enough that the prime factor exceeds `Q₀`
  obtain ⟨j, hj⟩ : ∃ j : ℕ, Q₀ < 2 ^ (j + 1) ∧ 2 ≤ j := by
    refine ⟨max Q₀ 2, ?_, le_max_right _ _⟩
    exact lt_of_le_of_lt (le_max_left Q₀ 2) (Nat.lt_two_pow_self.trans_le
      (Nat.pow_le_pow_right (by norm_num) (Nat.le_succ _)))
  obtain ⟨hjQ, hj2⟩ := hj
  set p := (Nat.fermatNumber j).minFac with hpdef
  have hFpos : 0 < Nat.fermatNumber j :=
    lt_of_lt_of_le (by norm_num) (Nat.three_le_fermatNumber j)
  have hp : p.Prime := Nat.minFac_prime (Nat.fermatNumber_ne_one j)
  have hpdvd : p ∣ 2 ^ 2 ^ j + 1 := Nat.minFac_dvd _
  have hp2 : p ≠ 2 := by
    intro h
    have : (2 : ℕ) ∣ Nat.fermatNumber j := h ▸ Nat.minFac_dvd _
    exact (Nat.not_even_iff_odd.mpr (Nat.odd_fermatNumber j)) (even_iff_two_dvd.mpr this)
  have hple : p ≤ 2 ^ 2 ^ j + 1 := Nat.minFac_le hFpos
  clear_value p
  obtain ⟨c, hc⟩ := Nat.pow_pow_add_primeFactors_one_lt hp hp2 hpdvd
  have hcpos : 0 < c := by
    rcases Nat.eq_zero_or_pos c with rfl | h
    · simp at hc; exact absurd hc hp.one_lt.ne'
    · exact h
  have hdvd : 2 ^ (j + 1) ∣ p - 1 := ⟨c, by rw [hc, Nat.add_sub_cancel]; ring⟩
  have hpgt : Q₀ < p := by
    have h1 : 1 * 2 ^ (j + 1) ≤ c * 2 ^ (j + 1) := Nat.mul_le_mul (by omega) (le_refl _)
    rw [one_mul] at h1
    omega
  -- the field and the domain
  haveI : Fact p.Prime := ⟨hp⟩
  haveI : NeZero p := ⟨hp.ne_zero⟩
  obtain ⟨g, hg⟩ := exists_primitiveRoot_of_dvd hp hdvd
  set D : Smooth (ZMod p) := ⟨j + 1, g, hg⟩ with hD
  have hcardL : D.pts.card = 2 ^ (j + 1) := by rw [D.card_pts]; rfl
  have hcardF : Fintype.card (ZMod p) = p := ZMod.card p
  -- the list is the central binomial coefficient, and it beats the field
  have hlist := choose_le_listSize_interleave_capacity (F := ZMod p) (L := D.pts)
    (k := 2 ^ j) (m := m) (δ := (1 / 2 : ℚ)) hm
    (by rw [hcardL]; positivity)
    (by rw [hcardL]
        have h1 : (2 : ℕ) ^ (j + 1) - 2 ^ j = 2 ^ j := by
          rw [pow_succ]; omega
        rw [h1, pow_succ]
        push_cast
        have key : ((2 : ℚ) ^ j) / ((2 : ℚ) ^ j * 2) = 1 / 2 := by
          field_simp
        exact le_of_eq key)
  -- `C(2^{j+1}, 2^j) > p`
  have hbinom : p < (2 ^ (j + 1)).choose (2 ^ j) := by
    have hbig : (4 : ℕ) ≤ 2 ^ j := by
      calc (4 : ℕ) = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) hj2
    have h4 := Nat.four_pow_lt_mul_centralBinom (2 ^ j) hbig
    have hcb : Nat.centralBinom (2 ^ j) = (2 ^ (j + 1)).choose (2 ^ j) := by
      rw [Nat.centralBinom]
      congr 1
      rw [pow_succ]
      ring
    rw [hcb] at h4
    have h44 : (4 : ℕ) ^ 2 ^ j = 2 ^ 2 ^ j * 2 ^ 2 ^ j := by
      rw [show (4 : ℕ) = 2 * 2 by norm_num, mul_pow]
    have hjlt : 2 ^ j * 2 ≤ 2 ^ 2 ^ j := by
      have : j + 1 ≤ 2 ^ j := Nat.lt_two_pow_self
      calc 2 ^ j * 2 = 2 ^ (j + 1) := by rw [pow_succ]
        _ ≤ 2 ^ 2 ^ j := Nat.pow_le_pow_right (by norm_num) this
    -- `2^j * C > 4^{2^j} = 2^{2^j} * 2^{2^j} ≥ 2^{2^j} * (2^j * 2)`
    have hstep : 2 ^ 2 ^ j * (2 ^ j * 2) ≤ (4 : ℕ) ^ 2 ^ j := by
      rw [h44]
      exact Nat.mul_le_mul (le_refl (2 ^ 2 ^ j)) hjlt
    have hchain : 2 ^ 2 ^ j * (2 ^ j * 2) < 2 ^ j * (2 ^ (j + 1)).choose (2 ^ j) :=
      lt_of_le_of_lt hstep h4
    have hkey : 2 ^ 2 ^ j * 2 < (2 ^ (j + 1)).choose (2 ^ j) := by
      by_contra hcon
      rw [not_lt] at hcon
      have h5 : 2 ^ j * (2 ^ (j + 1)).choose (2 ^ j) ≤ 2 ^ j * (2 ^ 2 ^ j * 2) :=
        Nat.mul_le_mul (le_refl (2 ^ j)) hcon
      have heq : 2 ^ 2 ^ j * (2 ^ j * 2) = 2 ^ j * (2 ^ 2 ^ j * 2) := by ring
      omega
    have hdbl : 2 ^ 2 ^ j * 2 = 2 ^ 2 ^ j + 2 ^ 2 ^ j := by ring
    have hone : 1 ≤ 2 ^ 2 ^ j := Nat.one_le_two_pow
    omega
  -- and the challenge would cap it at `ε*·p < p`
  have hle := hQ (ZMod p) (by rw [hcardF]; exact hpgt.le) D.pts D.isSmoothDomain (2 ^ j)
    (by rw [hcardL]; push_cast; rw [pow_succ]; ring)
    (fun i _ => capacityWord D.pts (2 ^ j) i)
  rw [hcardL] at hlist
  have hbinomQ : (((2 ^ (j + 1)).choose (2 ^ j) : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode (ZMod p) D.pts (2 ^ j)) m)
          (1 / 2 : ℚ) (fun i _ => capacityWord D.pts (2 ^ j) i) : ℚ) := by
    exact_mod_cast hlist
  have hpQ : (p : ℚ) < (((2 ^ (j + 1)).choose (2 ^ j) : ℕ) : ℚ) := by exact_mod_cast hbinom
  have hFQ : (0 : ℚ) < (Fintype.card (ZMod p) : ℚ) := by
    rw [hcardF]; exact_mod_cast hp.pos
  have hε1 : Proxigap.εstar < 1 := by unfold Proxigap.εstar; norm_num
  have hεlt : Proxigap.εstar * (Fintype.card (ZMod p) : ℚ)
      < (Fintype.card (ZMod p) : ℚ) := by nlinarith [hFQ, hε1]
  rw [hcardF] at hεlt hFQ hle
  linarith [hbinomQ, hle, hεlt, hpQ]

/-- **`δ*(1/2) < 1/2` strictly.**  Sharpens `answer_le_capacity` at rate `1/2`
from `≤` to `<`: the challenge bound already fails *at* Shannon capacity. -/
theorem answer_lt_capacity (m : ℕ) (hm : 0 < m) {δstar : ℚ}
    (h : Proxigap.GrandListChallengeAnswer (1 / 2 : ℚ) m δstar) :
    δstar < 1 / 2 := by
  rcases lt_or_ge δstar (1 / 2 : ℚ) with hlt | hge
  · exact hlt
  · exfalso
    rcases eq_or_lt_of_le hge with heq | hgt
    · exact not_listBoundHolds_at_half_capacity m hm (heq ▸ h.1)
    · exact not_listBoundHolds_at_half_capacity m hm
        (absurd h.1 (by
          have : (1 : ℚ) - 1 / 2 ^ 1 < δstar := by norm_num; linarith
          exact not_listBoundHolds_of_gt_capacity 1 m δstar hm (by norm_num; linarith)))

/-! ## 8. Attainment: the prize predicate asks for a maximum -/

section Attainment

/-- The list only grows with the radius. -/
theorem listSize_mono {ι : Type*} [Fintype ι] [DecidableEq ι] {α : Type*}
    [Fintype α] [DecidableEq α] (C : Set (ι → α)) {δ δ' : ℚ} (h : δ' ≤ δ) (f : ι → α) :
    Proxigap.listSize C δ' f ≤ Proxigap.listSize C δ f := by
  refine Set.ncard_le_ncard ?_ (Set.toFinite _)
  exact fun c hc => ⟨hc.1, le_trans hc.2 h⟩

/-- **`ListBoundHolds` is antitone in the radius.**  So the admissible set
`A = {δ | ListBoundHolds ρ m δ ε*}` is a down-set, and
`GrandListChallengeAnswer ρ m δ*` says exactly that `δ*` is its **maximum**. -/
theorem listBoundHolds_antitone {ρ ε : ℚ} {m : ℕ} {δ δ' : ℚ} (h : δ' ≤ δ)
    (H : Proxigap.ListBoundHolds ρ m δ ε) : Proxigap.ListBoundHolds ρ m δ' ε := by
  obtain ⟨Q₀, hQ⟩ := H
  refine ⟨Q₀, fun F _ _ _ hcard L hL k hk f => ?_⟩
  refine le_trans ?_ (hQ F hcard L hL k hk f)
  exact_mod_cast listSize_mono _ h f

/-- **If the supremum is not attained, the prize has no answer at all.**

Suppose every radius strictly below `c` is admissible and `c` itself is not.
Then no `δ*` satisfies `GrandListChallengeAnswer`: below `c` the second clause
fails (pick a rational between `δ*` and `c`), and at or above `c` the first
clause fails by `listBoundHolds_antitone`.

This is a statement about the *formalization*, not about codes: the boxed
challenge asks for a maximum of a down-set of `ℚ`, and a down-set need not have
one. -/
theorem not_grandListChallengeAnswer_of_not_attained {ρ : ℚ} {m : ℕ} {c : ℚ}
    (hbelow : ∀ δ : ℚ, δ < c → Proxigap.ListBoundHolds ρ m δ Proxigap.εstar)
    (hat : ¬ Proxigap.ListBoundHolds ρ m c Proxigap.εstar) (δstar : ℚ) :
    ¬ Proxigap.GrandListChallengeAnswer ρ m δstar := by
  rintro ⟨h1, h2⟩
  rcases lt_or_ge δstar c with hlt | hge
  · obtain ⟨δ, hδ1, hδ2⟩ := exists_between hlt
    exact h2 δ hδ1 (hbelow δ hδ2)
  · exact hat (listBoundHolds_antitone hge h1)

/-- **The intuition, as a conditional theorem.**  *If* smooth-domain Reed–Solomon
codes are list-decodable at every radius strictly below Shannon capacity — the
substantive open guess — then at rate `1/2` the grand list challenge has **no
answer**, for any `δ*` and any interleaving.

The second hypothesis of `not_grandListChallengeAnswer_of_not_attained` is
discharged unconditionally by `not_listBoundHolds_at_half_capacity`, so the only
input is the guess itself. -/
theorem no_answer_of_admissible_below_capacity (m : ℕ) (hm : 0 < m)
    (h : ∀ δ : ℚ, δ < 1 / 2 → Proxigap.ListBoundHolds (1 / 2 : ℚ) m δ Proxigap.εstar)
    (δstar : ℚ) : ¬ Proxigap.GrandListChallengeAnswer (1 / 2 : ℚ) m δstar :=
  not_grandListChallengeAnswer_of_not_attained h
    (not_listBoundHolds_at_half_capacity m hm) δstar

end Attainment

/-! ## 9. The certified near-capacity tower is the condensate -/

section Tower

variable {F : Type*} [Field F] [DecidableEq F] [Fintype F]

/-- **`Proxigap.Cartography`'s certified antipodal tower is
`Condensate.choose_le_lambdaMax` in disguise.**

The tower's rows are `(s, n = 2s, ρ = (s−2)/(2s), δ = 1/2, gap = 1/s,
list = C(s/2, s/4))`.  Translate into this directory's vocabulary:
`m = (1−δ)n = s`, `k = ρn = s − 2`, so `w = m − k = 2`, `d₀(2) = 4`,
`B = n/4 = s/2`, and `t = m/d₀ = s/4`.  The condensate is `C(B,t) = C(s/2, s/4)`
— **the tower's list column, exactly**.

Writing `s = 4a` this is `C(2a, a) ≤ Λ_max(4a, 2)` on any domain with `n = 8a`,
which is `choose_le_lambdaMax` at `d = 4`, `w = 2`, `t = a`.

The point is what drops out: the tower is certified at the single field `𝔽₁₉₃`
by `native_decide`, and the same numbers are a theorem about **every** smooth
domain over **every** field, on standard axioms.  The field plays no role and
the certification is not carrying the weight — the mechanism is block unions.
Since `Dictionary.card_fibre_le_listSize` transports `Λ_max` into the 680 list,
the lower bound transfers; matching Cartography's individual codewords is not
formalized and is not needed for the count. -/
theorem cartography_tower_is_condensate (D : Smooth F) {a : ℕ}
    (hn : D.n = 8 * a) :
    (2 * a).choose a ≤ D.lambdaMax (4 * a) 2 := by
  have hd : (4 : ℕ) ∣ D.n := ⟨2 * a, by rw [hn]; ring⟩
  have hB : D.blockCount 4 = 2 * a := by
    rw [Smooth.blockCount, hn]
    omega
  have h := D.choose_le_lambdaMax (d := 4) (w := 2) (t := a) hd (by norm_num)
  rwa [hB, show a * 4 = 4 * a from by ring] at h

/-- The tower's four certified rows, against the condensate `C(s/2, s/4)`:
`s = 4, 8, 16, 32` give `2, 6, 70, 12870` — the list column of
`Proxigap.Cartography`'s table, on the nose. -/
example : ((2 : ℕ).choose 1, (4 : ℕ).choose 2, (8 : ℕ).choose 4, (16 : ℕ).choose 8)
    = (2, 6, 70, 12870) := by decide

end Tower

end Proxigap.Domain
