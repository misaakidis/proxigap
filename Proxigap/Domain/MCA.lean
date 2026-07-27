/-
# Proxigap.Domain.MCA — the *other* grand challenge, attacked from both sides

Gap `G-MCA` of `Proxigap/Domain/GAPS.md`.

`Proxigap.Challenges` states two grand challenges.  Every theorem in this
repository is about the list-decoding one; `MCABoundHolds` and
`GrandMCAChallengeAnswer` were **stated and never used** — no theorem anywhere
asserted or refuted MCA admissibility.  This module opens that side.

**Calibration against the source (2026-07-27 re-reading of [ABF26]).**  Two of
the three results below turn out to be weaker versions of things the paper
already has: the counting cap is dominated by Table 1 everywhere except `δ = 0`,
and the spike attack is dominated by Lemma 4.16, which the repository had already
formalized.  The docstrings below say so at each point.  The per-code predicate,
the `δ = 0` equality in Lean, and the `|F| < 2^128` corollary stand; the claim to
novelty does not.

## The structural cap: one bad challenge per witness set

The MCA bad event at challenge `γ` needs a set `S` with `|S| ≥ (1−δ)n` on which
`f₁ + γ·f₂` matches a codeword but the *pair* `(f₁, f₂)` does not.  For a fixed
`S` the map `γ ↦ f₁|_S + γ·f₂|_S` is affine into `F^S`, so the challenges that
agree on `S` form an affine subspace of the line: empty, a point, or all of it.
And "all of it" forces `f₁|_S, f₂|_S ∈ C|_S` — which is exactly `PairAgreesOn`,
so such an `S` is not a witness.  Hence

```text
        #{S : |S| ≥ (1−δ)n}  bad challenges at most, for EVERY line.
```

`mcaBadFrac_le_card_witnessSets`, and it holds for every linear code at every
radius — no Johnson hypothesis, no proximity gap, no list bound.  **It is also
weak**: `#{S : |S| ≥ (1−δ)n} ≈ 2^{H(δ)n}`, so the bound is non-vacuous only when
`H(δ)·n < log₂|F| ≤ 256`, and [ABF26] Table 1 already gives `O(n)/|F|` below
`δ_min/2` and `n·poly(1/η)/|F|` near Johnson.  Its one tight point is `δ = 0`.
What it does supply is a cap on *any* attack: no line can produce more bad
challenges than there are witness sets.
`mcaErrorLE_of_card_witnessSets` turns it into an admissibility criterion, and
`mcaBoundHoldsFor_of_card_witnessSets` into a per-code one.

Paired with `Agreement.mcaError_ge_of_linear` (`ε_mca ≥ ⌊δn⌋/|F|`, ABF Lemma
4.16) this sandwiches the MCA error of every linear code between two
combinatorial counts divided by `|F|`:

```text
        ⌊δn⌋ / |F|   ≤   ε_mca(C, δ)   ≤   #{S : |S| ≥ (1−δ)n} / |F| .
```

## The ceiling: the spike attack

For the negative half we need an actual line.  Take the capacity word
`f₁ = (x ↦ x^k)`, and for `f₂` the **spike** `1` at one point `x₀ ∈ L` and `0`
elsewhere.  For each `k`-subset `T` of `L ∖ {x₀}` the codeword `X^k − σ_T`
agrees with `x^k` exactly on `T`, and at the single challenge

```text
        γ_T  =  −σ_T(x₀)  =  −∏_{x ∈ T} (x₀ − x)
```

the line matches it on `T ∪ {x₀}`, a set of size `k + 1`.  The pair can never
explain that set, for a reason with no computation in it: a codeword equal to
the spike on `S` would vanish on `S ∖ {x₀}` — at least `k` points — while being
nonzero, and degree `< k` forbids it (`not_agreesOn_spike`).

So the bad challenges contain the image of `T ↦ −σ_T(x₀)`, and the attack is
only as strong as that image is large.  Fixing `k−1` of the points and varying
the last multiplies a fixed nonzero constant by the `n − k` distinct values
`x₀ − y`, which gives the unconditional

```text
        ε_mca(RS[F,L,k], δ)  ≥  (n − k)/|F|        for  δ ≥ 1 − (k+1)/n ,
```

`mcaErrorGE_spike`, hence `not_mcaBoundHoldsFor_spike`.

**This is dominated by [ABF26] Lemma 4.16, which the repository already had**
(`Agreement.mcaError_ge_of_linear`).  That proof uses a *multi-point* spike
`f₂ = 1_D` with **freely chosen** bad challenges `γ_x`, one per point of `D`, and
gets `ε_mca ≥ min(⌊δn⌋/|F|, 1)` at *every* `δ < δ_min` — where the construction
here gets `n − k` only at `δ ≥ 1 − (k+1)/n`.  `not_mcaBoundHoldsFor_of_minDist`
(§9) states the ceiling that follows from the paper's bound, and it dominates
`not_mcaBoundHoldsFor_spike`.

What survives as genuinely different is the *shape*: `mcaErrorGE_of_spikeChallenges`
is limited by a subset-**product** image, which can in principle exceed `n`,
whereas Lemma 4.16's one-challenge-per-point construction caps at `n`.  It buys
nothing until that image is bounded below — and the additive analogue
([ABF26] Lemma C.1, subset **sums**) is the tractable side, since
Erdős–Heilbronn / Dias da Silva–Hamidoune bounds `r`-subset sums below.

## The bottom end, decided exactly — the quantifier fix

`Challenges.MCABoundHolds` carries the same `∃ Q₀, ∀ F, Q₀ ≤ |F|` prefix that
`G-TRANSCRIPTION` found on the list side.  Fixing it to one code turns the
*bottom* of the radius range from a bound into a computation.  At `δ = 0` the
only witness set is the whole domain, so the counting cap reads `ε_mca ≤ 1/|F|`;
and the line through the origin in the direction of any non-codeword `w` is bad
at `γ = 0` — the line *is* the zero codeword there, while the pair `(0, w)`
cannot be explained.  The two meet:

```text
        ε_mca(C, 0)  =  1/|F|        for every proper linear code,
        δ = 0 admissible   ⟺   1 ≤ ε·|F|   ⟺   |F| ≥ 2^128  at ε*.
```

**The value is [ABF26] Table 1's first row, where it is marked "trivial".**  What
is new is only the Lean: `mcaError_zero_eq` proves it, `mcaBoundHoldsFor_zero_iff`
turns it into an admissibility criterion, and — since the bad fraction is monotone
in `δ` (`mcaBadFrac_mono`) — `no_mca_admissible_of_field_lt` decides the whole
range at once: **below `2^128` no radius at all is admissible**.  That is the
paper's own "assuming `|F|` is sufficiently large so that such a `δ*_C` exists"
with the threshold named, and it also follows from Lemma 4.16.

## Where it stops, precisely

`n − k` is the *one-element* orbit of the map `T ↦ ∏_{x∈T}(x₀ − x)`.  The attack
is stated at its full strength — `mcaErrorGE_of_spikeChallenges` delivers the
whole image `spikeChallenges L k x₀`, and `not_mcaBoundHoldsFor_of_spikeChallenges`
is the ceiling that buys — so the only missing input is a lower bound on

```text
        |{ ∏_{x∈T} (x₀ − x)  :  T ⊆ L ∖ {x₀},  |T| = k }| .
```

That is a multiplicative subset-product question about `{x₀ − y : y ∈ μ_n}` — a
sum–product statement, not a coding-theoretic one — and the counting cap of §1
says it can never buy more than `#{S : |S| ≥ (1−δ)n}`.  Those two bounds are the
honest boundary of this module.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Capacity
import Proxigap.Bracket

namespace Proxigap.Domain

open Finset

/-! ## 1. One bad challenge per witness set -/

section Cap

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

open Classical in
/-- The challenges at which the line `{f₁ + γ·f₂}` agrees with `C` on `S`. -/
noncomputable def agreeChallenges (C : Set (ι → F)) (S : Finset ι) (f₁ f₂ : ι → F) :
    Finset F :=
  univ.filter fun γ : F => Proxigap.AgreesOn C S (f₁ + γ • f₂)

omit [Fintype ι] [DecidableEq ι] [DecidableEq F] in
theorem mem_agreeChallenges {C : Set (ι → F)} {S : Finset ι} {f₁ f₂ : ι → F} {γ : F} :
    γ ∈ agreeChallenges C S f₁ f₂ ↔ Proxigap.AgreesOn C S (f₁ + γ • f₂) := by
  classical
  simp [agreeChallenges, Finset.mem_filter]

omit [Fintype ι] [DecidableEq ι] in
/-- **At most one bad challenge per set.**

For a fixed `S` the agreeing challenges form an affine subspace of the line: if
two distinct challenges both put the line inside `C|_S`, then their difference
puts `f₂|_S` inside `C|_S`, and then `f₁|_S` too — which is `PairAgreesOn`.  So
on a set the pair cannot explain, at most one challenge agrees.

This is the whole mechanism behind the MCA counting bound, and it needs only
that `C` is a subspace. -/
theorem card_agreeChallenges_le_one (C : Submodule F (ι → F)) (S : Finset ι)
    (f₁ f₂ : ι → F)
    (hpair : ¬ Proxigap.PairAgreesOn (C : Set (ι → F)) S f₁ f₂) :
    (agreeChallenges (C : Set (ι → F)) S f₁ f₂).card ≤ 1 := by
  classical
  refine Finset.card_le_one.mpr fun a ha b hb => ?_
  by_contra hne
  obtain ⟨c₁, hc₁, h₁⟩ := mem_agreeChallenges.mp ha
  obtain ⟨c₂, hc₂, h₂⟩ := mem_agreeChallenges.mp hb
  have hab : a - b ≠ 0 := sub_ne_zero.mpr hne
  refine hpair ⟨c₁ - a • ((a - b)⁻¹ • (c₁ - c₂)), ?_,
    (a - b)⁻¹ • (c₁ - c₂), ?_, ?_⟩
  · exact C.sub_mem hc₁ (C.smul_mem _ (C.smul_mem _ (C.sub_mem hc₁ hc₂)))
  · exact C.smul_mem _ (C.sub_mem hc₁ hc₂)
  · intro i hi
    have e₁ := h₁ i hi
    have e₂ := h₂ i hi
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul] at e₁ e₂
    have hstep : (a - b) * f₂ i = c₁ i - c₂ i := by linear_combination e₁ - e₂
    have hf₂ : f₂ i = (a - b)⁻¹ * (c₁ i - c₂ i) := by
      rw [← hstep, ← mul_assoc, inv_mul_cancel₀ hab, one_mul]
    refine ⟨?_, ?_⟩
    · simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination e₁ - a * hf₂
    · simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
      exact hf₂

open Classical in
/-- The sets large enough to witness an MCA failure at radius `δ`. -/
noncomputable def witnessSets (ι : Type*) [Fintype ι] [DecidableEq ι] (δ : ℚ) :
    Finset (Finset ι) :=
  univ.filter fun S : Finset ι => (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ)

/-- **The MCA counting bound.**  For every linear code, every line and every
radius,

```text
        ε_mca(C, δ)  ≤  #{S : |S| ≥ (1−δ)·n} / |F| .
```

The bad challenges inject into the witness sets, because each set carries at
most one of them (`card_agreeChallenges_le_one`).  Nothing about the code enters
beyond linearity: no minimum distance, no Johnson radius, no list bound, and no
restriction on `δ`. -/
theorem mcaBadFrac_le_card_witnessSets (C : Submodule F (ι → F)) (δ : ℚ)
    (f₁ f₂ : ι → F) :
    Proxigap.mcaBadFrac (C : Set (ι → F)) δ f₁ f₂
      ≤ ((witnessSets ι δ).card : ℚ) / (Fintype.card F : ℚ) := by
  classical
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  set P : F → Finset ι → Prop := fun γ S =>
    (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      Proxigap.AgreesOn (C : Set (ι → F)) S (f₁ + γ • f₂) ∧
      ¬ Proxigap.PairAgreesOn (C : Set (ι → F)) S f₁ f₂ with hP
  set pick : F → Finset ι :=
    fun γ => if h : ∃ S : Finset ι, P γ S then h.choose else ∅ with hpick
  have hspec : ∀ γ : F, ∀ h : ∃ S : Finset ι, P γ S, P γ (pick γ) := by
    intro γ h
    have hval : pick γ = h.choose := by
      simp only [hpick]
      exact dif_pos h
    rw [hval]
    exact h.choose_spec
  unfold Proxigap.mcaBadFrac
  gcongr
  refine Finset.card_le_card_of_injOn pick ?_ ?_
  · intro γ hγ
    have hex : ∃ S : Finset ι, P γ S := (Finset.mem_filter.mp hγ).2
    simpa [witnessSets, Finset.mem_filter] using (hspec γ hex).1
  · intro γ₁ h₁ γ₂ h₂ heq
    have hex₁ : ∃ S : Finset ι, P γ₁ S := (Finset.mem_filter.mp h₁).2
    have hex₂ : ∃ S : Finset ι, P γ₂ S := (Finset.mem_filter.mp h₂).2
    have hs₁ := hspec γ₁ hex₁
    have hs₂ := hspec γ₂ hex₂
    rw [heq] at hs₁
    exact Finset.card_le_one.mp
      (card_agreeChallenges_le_one C (pick γ₂) f₁ f₂ hs₁.2.2)
      _ (mem_agreeChallenges.mpr hs₁.2.1) _ (mem_agreeChallenges.mpr hs₂.2.1)

/-- **MCA admissibility from counting alone.**  If the witness sets fit the
budget, the code has MCA error at most `ε` at radius `δ`. -/
theorem mcaErrorLE_of_card_witnessSets (C : Submodule F (ι → F)) (δ ε : ℚ)
    (h : ((witnessSets ι δ).card : ℚ) ≤ ε * (Fintype.card F : ℚ)) :
    Proxigap.MCAErrorLE (C : Set (ι → F)) δ ε := by
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  intro f₁ f₂
  refine le_trans (mcaBadFrac_le_card_witnessSets C δ f₁ f₂) ?_
  rw [div_le_iff₀ hq]
  exact h

end Cap

/-! ## 2. Reed–Solomon as a subspace -/

section RS

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Fintype F] [DecidableEq F] in
theorem zero_mem_RSCode (L : Finset F) (k : ℕ) :
    (0 : ↥L → F) ∈ Proxigap.RSCode F L k :=
  ⟨0, by rw [Polynomial.degree_zero]; exact WithBot.bot_lt_coe k, fun _ => by simp⟩

/-- `RS[F,L,k]` as a subspace of `↥L → F`, so that the counting bound of §1
applies to it. -/
noncomputable def rsSubmodule (L : Finset F) (k : ℕ) : Submodule F (↥L → F) where
  carrier := Proxigap.RSCode F L k
  add_mem' := by
    rintro f g ⟨p, hp, hpf⟩ ⟨q, hq, hqf⟩
    exact ⟨p + q, lt_of_le_of_lt (Polynomial.degree_add_le p q) (max_lt hp hq),
      fun x => by simp [hpf x, hqf x]⟩
  zero_mem' := zero_mem_RSCode L k
  smul_mem' := by
    rintro a f ⟨p, hp, hpf⟩
    exact ⟨a • p, lt_of_le_of_lt (Polynomial.degree_smul_le a p) hp,
      fun x => by simp [hpf x]⟩

omit [Fintype F] [DecidableEq F] in
@[simp] theorem coe_rsSubmodule (L : Finset F) (k : ℕ) :
    ((rsSubmodule L k : Submodule F (↥L → F)) : Set (↥L → F)) = Proxigap.RSCode F L k := rfl

/-! ## 3. The per-code MCA predicate -/

/-- **`δ` is admissible for the code `RS[F,L,k]`** in the MCA sense, at error
target `ε` — the per-code reading of `Proxigap.MCABoundHolds`, matching
`PerCode.ListBoundHoldsFor` on the list side. -/
def MCABoundHoldsFor (F : Type*) [Field F] [Fintype F] [DecidableEq F]
    (L : Finset F) (k : ℕ) (δ ε : ℚ) : Prop :=
  Proxigap.MCAErrorLE (Proxigap.RSCode F L k) δ ε

/-- The counting bound, per code. -/
theorem mcaBoundHoldsFor_of_card_witnessSets (L : Finset F) (k : ℕ) (δ ε : ℚ)
    (h : ((witnessSets ↥L δ).card : ℚ) ≤ ε * (Fintype.card F : ℚ)) :
    MCABoundHoldsFor F L k δ ε := by
  have := mcaErrorLE_of_card_witnessSets (rsSubmodule L k) δ ε h
  rwa [coe_rsSubmodule] at this

/-! ## 4. The spike, and why the pair can never explain it -/

/-- The word that is `1` at `x₀` and `0` elsewhere. -/
noncomputable def spike (L : Finset F) (x₀ : ↥L) : ↥L → F :=
  fun i => if i = x₀ then 1 else 0

omit [Fintype F] in
/-- **A codeword cannot look like a spike on a large set.**  If it did it would
vanish on `S ∖ {x₀}` — at least `k` points — while taking the value `1` at `x₀`,
and a nonzero polynomial of degree `< k` has fewer than `k` roots.

No computation, no genericity: this is the reason the spike line is a valid MCA
witness at *every* set it agrees on. -/
theorem not_agreesOn_spike {L : Finset F} {k : ℕ} {S : Finset ↥L} {x₀ : ↥L}
    (hk : 1 ≤ k) (hx₀ : x₀ ∈ S) (hcard : k < S.card) :
    ¬ Proxigap.AgreesOn (Proxigap.RSCode F L k) S (spike L x₀) := by
  classical
  rintro ⟨c, hc, hagree⟩
  have hne : c ≠ (0 : ↥L → F) := by
    intro h
    have := hagree x₀ hx₀
    rw [h] at this
    simp [spike] at this
  have hsub : S.erase x₀ ⊆ univ.filter fun x : ↥L => c x = (0 : ↥L → F) x := by
    intro i hi
    have hne' : i ≠ x₀ := Finset.ne_of_mem_erase hi
    have := hagree i (Finset.mem_of_mem_erase hi)
    simp only [spike, if_neg hne'] at this
    simp [← this]
  have hle := Proxigap.RSCode_agreement_le L k c 0 hc (zero_mem_RSCode L k) hne
  have := le_trans (Finset.card_le_card hsub) hle
  rw [Finset.card_erase_of_mem hx₀] at this
  omega

/-! ## 5. The spike attack -/

omit [Fintype F] [DecidableEq F] in
theorem eval_locator (T : Finset F) (x : F) :
    (Proxigap.locator T).eval x = ∏ y ∈ T, (x - y) := by
  classical
  simp [Proxigap.locator, Polynomial.eval_prod]

omit [Fintype F] in
/-- **The spike line is bad at `−σ_T(x₀)`, for every `k`-subset `T` avoiding
`x₀`.**  The line `x^k + γ·1_{x₀}` matches the codeword `X^k − σ_T` on
`T ∪ {x₀}` exactly when `γ = −σ_T(x₀)`, and the pair `(x^k, 1_{x₀})` cannot
match anything on that set. -/
theorem spike_witness {L : Finset F} {k : ℕ} {x₀ : ↥L} {T' : Finset ↥L}
    (hk : 1 ≤ k) (hx₀ : x₀ ∉ T') (hT' : T'.card = k) (δ : ℚ)
    (hδ : (1 - δ) * (Fintype.card ↥L : ℚ) ≤ ((k : ℕ) + 1 : ℚ)) :
    ∃ S : Finset ↥L,
      (1 - δ) * (Fintype.card ↥L : ℚ) ≤ (S.card : ℚ) ∧
      Proxigap.AgreesOn (Proxigap.RSCode F L k) S
        (Proxigap.Domain.capacityWord L k
          + (-(Proxigap.locator (T'.image (fun i : ↥L => (i : F)))).eval (x₀ : F))
            • spike L x₀) ∧
      ¬ Proxigap.PairAgreesOn (Proxigap.RSCode F L k) S
          (Proxigap.Domain.capacityWord L k) (spike L x₀) := by
  classical
  set T : Finset F := T'.image (fun i : ↥L => (i : F)) with hT
  set γ : F := -(Proxigap.locator T).eval (x₀ : F) with hγ
  have hTcard : T.card = k := by
    rw [hT, Finset.card_image_of_injective _ Subtype.val_injective, hT']
  refine ⟨insert x₀ T', ?_, ⟨capacityCodeword L k T, capacityCodeword_mem hTcard, ?_⟩, ?_⟩
  · rw [Finset.card_insert_of_notMem hx₀, hT']
    push_cast
    exact hδ
  · intro i hi
    rcases Finset.mem_insert.mp hi with rfl | hiT
    · have : (spike L i) i = 1 := by simp [spike]
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, this, mul_one, hγ]
      rw [capacityWord, capacityCodeword]
      simp only [Polynomial.eval_sub, Polynomial.eval_pow, Polynomial.eval_X]
      ring
    · have hne : i ≠ x₀ := fun h => hx₀ (h ▸ hiT)
      have hz : (spike L x₀) i = 0 := by simp [spike, hne]
      simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, hz, mul_zero, add_zero]
      exact (capacityWord_eq_iff (L := L) (T := T) (k := k) i).mpr
        (by rw [hT]; exact Finset.mem_image_of_mem _ hiT)
  · rintro ⟨c₁, hc₁, c₂, hc₂, hboth⟩
    refine not_agreesOn_spike (L := L) (k := k) (S := insert x₀ T') (x₀ := x₀)
      hk (Finset.mem_insert_self _ _) ?_ ⟨c₂, hc₂, fun i hi => (hboth i hi).2⟩
    rw [Finset.card_insert_of_notMem hx₀, hT']
    omega

open Classical in
/-- **The challenges the spike attack reaches**: `−σ_T(x₀)` over every
`k`-subset `T` of `L ∖ {x₀}`.  How large this set is, is the entire strength of
the attack — and it is a multiplicative subset-product question about
`{x₀ − y : y ∈ L}`, not a coding-theoretic one. -/
noncomputable def spikeChallenges (L : Finset F) (k : ℕ) (x₀ : F) : Finset F :=
  ((L.erase x₀).powersetCard k).image fun T => -∏ x ∈ T, (x₀ - x)

set_option linter.unusedSectionVars false in
theorem image_val_subtype {L T : Finset F} (hTL : T ⊆ L) :
    (T.subtype (· ∈ L)).image (fun i : ↥L => (i : F)) = T := by
  classical
  ext x
  simp only [Finset.mem_image, Finset.mem_subtype]
  exact ⟨by rintro ⟨i, hi, rfl⟩; exact hi, fun hx => ⟨⟨x, hTL hx⟩, hx, rfl⟩⟩

/-- **The spike attack, in full.**

```text
        ε_mca(RS[F,L,k], δ)  ≥  |{−σ_T(x₀) : |T| = k, T ⊆ L∖{x₀}}| / |F|
```

for every `δ ≥ 1 − (k+1)/n`.  Every `k`-subset of `L ∖ {x₀}` contributes its own
bad challenge, and distinct products give distinct challenges. -/
theorem mcaErrorGE_of_spikeChallenges (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (x₀ : F) (hx₀ : x₀ ∈ L) (δ : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ)) :
    Proxigap.MCAErrorGE (Proxigap.RSCode F L k) δ
      (((spikeChallenges L k x₀).card : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  have hcardL : Fintype.card ↥L = L.card := Fintype.card_coe L
  refine ⟨Proxigap.Domain.capacityWord L k, spike L ⟨x₀, hx₀⟩,
    Proxigap.le_mcaBadFrac _ δ _ _ (spikeChallenges L k x₀) ?_⟩
  intro γ hγ
  obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hγ
  obtain ⟨hTsub, hTcard⟩ := Finset.mem_powersetCard.mp hT
  have hTL : T ⊆ L := hTsub.trans (Finset.erase_subset _ _)
  have himg : (T.subtype (· ∈ L)).image (fun i : ↥L => (i : F)) = T :=
    image_val_subtype hTL
  have hT'card : (T.subtype (· ∈ L)).card = k := by
    have hc := congrArg Finset.card himg
    rwa [Finset.card_image_of_injective _ Subtype.val_injective, hTcard] at hc
  have hx₀T' : (⟨x₀, hx₀⟩ : ↥L) ∉ T.subtype (· ∈ L) := by
    rw [Finset.mem_subtype]
    exact fun h => (Finset.mem_erase.mp (hTsub h)).1 rfl
  have hw := spike_witness (L := L) (k := k) (x₀ := ⟨x₀, hx₀⟩) (T' := T.subtype (· ∈ L))
    hk hx₀T' hT'card δ (by rw [hcardL]; exact hδ)
  rw [himg] at hw
  simpa [hcardL, eval_locator] using hw

omit [Fintype F] in
/-- **The one-element orbit: `n − k` challenges, unconditionally.**  Fix `k−1`
of the points and vary the last: the products are a fixed nonzero constant times
the `n − k` distinct values `x₀ − y`.

This is the only lower bound on `spikeChallenges` that is free.  Anything larger
is a sum–product statement. -/
theorem card_spikeChallenges_ge (L : Finset F) (k : ℕ) (hk : 1 ≤ k) (hkL : k ≤ L.card)
    (x₀ : F) (hx₀ : x₀ ∈ L) :
    L.card - k ≤ (spikeChallenges L k x₀).card := by
  classical
  obtain ⟨T₀, hT₀sub, hT₀card⟩ : ∃ T₀ ⊆ L.erase x₀, T₀.card = k - 1 := by
    refine Finset.exists_subset_card_eq ?_
    rw [Finset.card_erase_of_mem hx₀]; omega
  have hx₀T₀ : x₀ ∉ T₀ := fun h => (Finset.mem_erase.mp (hT₀sub h)).1 rfl
  set A : F := ∏ x ∈ T₀, (x₀ - x) with hA
  have hA0 : A ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun y hy => sub_ne_zero.mpr (by rintro rfl; exact hx₀T₀ hy)
  set Y : Finset F := (L.erase x₀) \ T₀ with hY
  have hYcard : Y.card = L.card - k := by
    rw [hY, Finset.card_sdiff_of_subset hT₀sub, Finset.card_erase_of_mem hx₀, hT₀card]
    omega
  have hsub : Y.image (fun y => -((x₀ - y) * A)) ⊆ spikeChallenges L k x₀ := by
    intro z hz
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hz
    have hyT₀ : y ∉ T₀ := (Finset.mem_sdiff.mp hy).2
    refine Finset.mem_image.mpr ⟨insert y T₀, Finset.mem_powersetCard.mpr
      ⟨Finset.insert_subset (Finset.mem_sdiff.mp hy).1 hT₀sub, ?_⟩, ?_⟩
    · rw [Finset.card_insert_of_notMem hyT₀, hT₀card]; omega
    · simp only [Finset.prod_insert hyT₀, ← hA]
  have hinj : Set.InjOn (fun y => -((x₀ - y) * A)) (Y : Set F) := by
    intro y₁ _ y₂ _ heq
    simp only at heq
    have hmul : (x₀ - y₁) * A = (x₀ - y₂) * A := by linear_combination -heq
    have hsubeq := mul_right_cancel₀ hA0 hmul
    linear_combination -hsubeq
  calc L.card - k = Y.card := hYcard.symm
    _ = (Y.image (fun y => -((x₀ - y) * A))).card := (Finset.card_image_of_injOn hinj).symm
    _ ≤ _ := Finset.card_le_card hsub

/-- **The spike attack, at its unconditional strength.**

```text
        ε_mca(RS[F,L,k], δ)  ≥  (n − k)/|F|        for  δ ≥ 1 − (k+1)/n .
```

`mcaErrorGE_of_spikeChallenges` composed with `card_spikeChallenges_ge`. -/
theorem mcaErrorGE_spike (L : Finset F) (k : ℕ) (hk : 1 ≤ k) (hkL : k ≤ L.card)
    (x₀ : F) (hx₀ : x₀ ∈ L) (δ : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ)) :
    Proxigap.MCAErrorGE (Proxigap.RSCode F L k) δ
      (((L.card - k : ℕ) : ℚ) / (Fintype.card F : ℚ)) := by
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  obtain ⟨f₁, f₂, h⟩ := mcaErrorGE_of_spikeChallenges L k hk x₀ hx₀ δ hδ
  refine ⟨f₁, f₂, le_trans ?_ h⟩
  gcongr
  exact_mod_cast card_spikeChallenges_ge L k hk hkL x₀ hx₀

/-! ## 6. The ceiling -/

/-- **The per-code MCA ceiling, at the attack's full strength.** -/
theorem not_mcaBoundHoldsFor_of_spikeChallenges (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (x₀ : F) (hx₀ : x₀ ∈ L) (δ ε : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ))
    (hbudget : ε * (Fintype.card F : ℚ) < ((spikeChallenges L k x₀).card : ℚ)) :
    ¬ MCABoundHoldsFor F L k δ ε := by
  intro h
  obtain ⟨f₁, f₂, hge⟩ := mcaErrorGE_of_spikeChallenges L k hk x₀ hx₀ δ hδ
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  have hle := le_trans hge (h f₁ f₂)
  rw [div_le_iff₀ hq] at hle
  linarith

/-- **The per-code MCA ceiling.**  The radius `1 − (k+1)/n` — one grid step
below the Singleton radius — is inadmissible for every code whose budget is
beaten by `n − k`:

```text
        ε*·|F|  <  n − k        ⟹        δ  is not MCA-admissible.
```

At `ε* = 2^{−128}` this covers every field with `|F| < 2^128·(n − k)`: every
deployed STARK field outright, and at `n = 2^30, ρ = 1/2` every field up to
`2^157`, comfortably inside the paper's `|F| < 2^256` regime. -/
theorem not_mcaBoundHoldsFor_spike (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k ≤ L.card) (δ ε : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ))
    (hbudget : ε * (Fintype.card F : ℚ) < ((L.card - k : ℕ) : ℚ)) :
    ¬ MCABoundHoldsFor F L k δ ε := by
  obtain ⟨x₀, hx₀⟩ : L.Nonempty := Finset.card_pos.mp (lt_of_lt_of_le hk hkL)
  refine not_mcaBoundHoldsFor_of_spikeChallenges L k hk x₀ hx₀ δ ε hδ
    (lt_of_lt_of_le hbudget ?_)
  exact_mod_cast card_spikeChallenges_ge L k hk hkL x₀ hx₀

/-- The ceiling at the prize's own error target. -/
theorem not_mcaBoundHoldsFor_spike_εstar (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k ≤ L.card) (δ : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ))
    (hbudget : Proxigap.εstar * (Fintype.card F : ℚ) < ((L.card - k : ℕ) : ℚ)) :
    ¬ MCABoundHoldsFor F L k δ Proxigap.εstar :=
  not_mcaBoundHoldsFor_spike L k hk hkL δ _ hδ hbudget

/-- **Every field below `2^128` is broken at this radius outright.**  The budget
`ε*·|F|` is then smaller than `1`, and one bad challenge is one too many.  That
covers every deployed STARK field. -/
theorem not_mcaBoundHoldsFor_small_field (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k < L.card) (δ : ℚ)
    (hδ : (1 - δ) * (L.card : ℚ) ≤ ((k : ℕ) + 1 : ℚ))
    (hF : (Fintype.card F : ℚ) < 2 ^ 128) :
    ¬ MCABoundHoldsFor F L k δ Proxigap.εstar := by
  refine not_mcaBoundHoldsFor_spike_εstar L k hk (le_of_lt hkL) δ hδ ?_
  have h1 : (1 : ℚ) ≤ ((L.card - k : ℕ) : ℚ) := by
    have : 1 ≤ L.card - k := by omega
    exact_mod_cast this
  have hpos : (0 : ℚ) < 2 ^ 128 := by positivity
  have : Proxigap.εstar * (Fintype.card F : ℚ) < 1 := by
    unfold Proxigap.εstar
    rw [div_mul_eq_mul_div, one_mul, div_lt_one hpos]
    exact hF
  linarith

end RS

/-! ## 8. Fixing the quantifier: the bottom end, determined exactly

`Challenges.MCABoundHolds` carries the same `∃ Q₀, ∀ F, Q₀ ≤ |F|` prefix that
`G-TRANSCRIPTION` found on the list side, and the same repair applies.  Per code
the bottom of the radius range is not merely bounded — it is **computed**. -/

section Bottom

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [DecidableEq ι] [DecidableEq F] in
/-- The bad fraction is monotone in the radius: a witness at `δ'` is a witness at
any larger `δ`, because the size constraint only loosens. -/
theorem mcaBadFrac_mono (C : Set (ι → F)) {δ' δ : ℚ} (h : δ' ≤ δ) (f₁ f₂ : ι → F) :
    Proxigap.mcaBadFrac C δ' f₁ f₂ ≤ Proxigap.mcaBadFrac C δ f₁ f₂ := by
  classical
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  unfold Proxigap.mcaBadFrac
  gcongr

omit [DecidableEq ι] [DecidableEq F] in
/-- MCA admissibility is antitone in the radius. -/
theorem mcaErrorLE_antitone (C : Set (ι → F)) {δ' δ ε : ℚ} (h : δ' ≤ δ)
    (H : Proxigap.MCAErrorLE C δ ε) : Proxigap.MCAErrorLE C δ' ε :=
  fun f₁ f₂ => le_trans (mcaBadFrac_mono C h f₁ f₂) (H f₁ f₂)

/-- At radius `0` the only witness set is the whole domain. -/
theorem witnessSets_zero : witnessSets ι 0 = {(univ : Finset ι)} := by
  classical
  ext S
  simp only [witnessSets, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton]
  constructor
  · intro h
    have h1 : Fintype.card ι ≤ S.card := by
      have : ((Fintype.card ι : ℕ) : ℚ) ≤ (S.card : ℚ) := by linarith
      exact_mod_cast this
    have h2 : S.card ≤ Fintype.card ι := by
      simpa [Finset.card_univ] using Finset.card_le_univ S
    exact Finset.eq_univ_of_card S (le_antisymm h2 h1)
  · rintro rfl
    simp [Finset.card_univ]

/-- **Upper half of the bottom end.**  `ε_mca(C, 0) ≤ 1/|F|` for every linear
code — the counting cap at `δ = 0`, where it counts one set. -/
theorem mcaBadFrac_zero_le (C : Submodule F (ι → F)) (f₁ f₂ : ι → F) :
    Proxigap.mcaBadFrac (C : Set (ι → F)) 0 f₁ f₂ ≤ 1 / (Fintype.card F : ℚ) := by
  have h := mcaBadFrac_le_card_witnessSets C 0 f₁ f₂
  rwa [witnessSets_zero, Finset.card_singleton, Nat.cast_one] at h

omit [DecidableEq ι] [DecidableEq F] in
/-- **Lower half of the bottom end, and it is trivial.**  Take the line through
the origin in the direction of any non-codeword `w`.  At `γ = 0` the line *is*
the zero codeword, so it agrees with `C` on the whole domain — while the pair
`(0, w)` cannot, because `w ∉ C`.  One bad challenge, always. -/
theorem mcaBadFrac_zero_ge (C : Set (ι → F)) (h0 : (0 : ι → F) ∈ C)
    {w : ι → F} (hw : w ∉ C) :
    1 / (Fintype.card F : ℚ) ≤ Proxigap.mcaBadFrac C 0 (0 : ι → F) w := by
  classical
  refine le_trans (le_of_eq ?_)
    (Proxigap.le_mcaBadFrac C 0 (0 : ι → F) w {(0 : F)} ?_)
  · rw [Finset.card_singleton]; norm_num
  · intro γ hγ
    rw [Finset.mem_singleton] at hγ
    subst hγ
    refine ⟨univ, by simp [Finset.card_univ], ⟨0, h0, fun i _ => by simp⟩, ?_⟩
    rintro ⟨c₁, hc₁, c₂, hc₂, hboth⟩
    have : w = c₂ := funext fun i => (hboth i (Finset.mem_univ i)).2
    exact hw (this ▸ hc₂)

/-- **`ε_mca(C, 0) = 1/|F|` exactly**, for every linear code that is not
everything.  Both halves meet: the counting cap gives `≤`, the line through the
origin gives `≥`. -/
theorem mcaError_zero_eq (C : Submodule F (ι → F))
    (hne : ∃ w : ι → F, w ∉ (C : Set (ι → F))) :
    Proxigap.MCAErrorLE (C : Set (ι → F)) 0 (1 / (Fintype.card F : ℚ)) ∧
      Proxigap.MCAErrorGE (C : Set (ι → F)) 0 (1 / (Fintype.card F : ℚ)) := by
  obtain ⟨w, hw⟩ := hne
  exact ⟨fun f₁ f₂ => mcaBadFrac_zero_le C f₁ f₂,
    ⟨0, w, mcaBadFrac_zero_ge _ C.zero_mem hw⟩⟩

end Bottom

/-! ## 9. What that buys, per code -/

section BottomRS

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

set_option linter.unusedSectionVars false in
/-- The spike is not a codeword, as soon as the code is proper. -/
theorem spike_not_mem (L : Finset F) (k : ℕ) (hk : 1 ≤ k) (hkL : k < L.card) (x₀ : ↥L) :
    spike L x₀ ∉ Proxigap.RSCode F L k := fun h =>
  not_agreesOn_spike (L := L) (k := k) (S := univ) (x₀ := x₀) hk (Finset.mem_univ _)
    (by rw [Finset.card_univ, Fintype.card_coe]; exact hkL) ⟨_, h, fun _ _ => rfl⟩

/-- **The MCA challenge at radius `0`, decided outright.**

```text
        δ = 0  is MCA-admissible for RS[F,L,k]      ⟺      1 ≤ ε·|F| .
```

An **iff**, because `ε_mca(C, 0) = 1/|F|` exactly (`mcaError_zero_eq`).  At the
prize's own `ε* = 2^{−128}` the condition reads `|F| ≥ 2^128`.

This is the MCA counterpart of `PerCode.capacity_admissible_iff`, and it is
cheaper: no packing bound, no capacity word.  One explicit inequality between a
field-free quantity (`1`) and a field-scaled budget. -/
theorem mcaBoundHoldsFor_zero_iff (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k < L.card) (ε : ℚ) :
    MCABoundHoldsFor F L k 0 ε ↔ 1 ≤ ε * (Fintype.card F : ℚ) := by
  have hq : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  obtain ⟨x₀, hx₀⟩ : L.Nonempty := Finset.card_pos.mp (lt_of_le_of_lt (Nat.zero_le k) hkL)
  have hw : spike L ⟨x₀, hx₀⟩ ∉ Proxigap.RSCode F L k := spike_not_mem L k hk hkL _
  constructor
  · intro h
    have hlow := mcaBadFrac_zero_ge (Proxigap.RSCode F L k) (zero_mem_RSCode L k) hw
    have := le_trans hlow (h 0 _)
    rw [div_le_iff₀ hq] at this
    linarith
  · intro h f₁ f₂
    refine le_trans (mcaBadFrac_zero_le (rsSubmodule L k) f₁ f₂) ?_
    rw [div_le_iff₀ hq]
    exact h

/-- **Below `2^128` the MCA challenge has no answer at all.**

If `ε·|F| < 1` then *no* radius is admissible — not even `δ = 0`, and hence by
monotonicity none above it.  At `ε* = 2^{−128}` that is every field smaller than
`2^128`, which is every deployed STARK field.

This is exactly the paper's caveat "assuming `|F|` is sufficiently large so that
such a `δ*_C` exists", proved on the MCA side and with the threshold named. -/
theorem not_mcaBoundHoldsFor_of_budget_lt_one (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k < L.card) {δ ε : ℚ} (hδ : 0 ≤ δ)
    (hF : ε * (Fintype.card F : ℚ) < 1) :
    ¬ MCABoundHoldsFor F L k δ ε := by
  intro h
  have h0 : MCABoundHoldsFor F L k 0 ε :=
    mcaErrorLE_antitone (Proxigap.RSCode F L k) hδ h
  exact absurd ((mcaBoundHoldsFor_zero_iff L k hk hkL ε).mp h0) (not_le.mpr hF)

/-- The same at the prize's error target: `|F| < 2^128` ⟹ no radius is
admissible. -/
theorem no_mca_admissible_of_field_lt (L : Finset F) (k : ℕ) (hk : 1 ≤ k)
    (hkL : k < L.card) (hF : (Fintype.card F : ℚ) < 2 ^ 128) :
    ∀ δ : ℚ, 0 ≤ δ → ¬ MCABoundHoldsFor F L k δ Proxigap.εstar := by
  intro δ hδ
  refine not_mcaBoundHoldsFor_of_budget_lt_one L k hk hkL hδ ?_
  have hpos : (0 : ℚ) < 2 ^ 128 := by positivity
  unfold Proxigap.εstar
  rw [div_mul_eq_mul_div, one_mul, div_lt_one hpos]
  exact hF

/-- **The strongest per-code MCA ceiling available here — and it is the paper's,
not this module's.**

[ABF26] Lemma 4.16, already formalized as `Agreement.mcaError_ge_of_linear`,
gives `ε_mca(C,δ) ≥ min(⌊δn⌋/|F|, 1)` at **every** `δ` below the minimum
distance, using a multi-point spike `f₂ = 1_D` together with *freely chosen*
bad challenges `γ_x`.  That dominates §5–6 of this module: the spike attack
there reaches `n − k` only at `δ ≥ 1 − (k+1)/n`, while this reaches `⌊δn⌋`
everywhere below `δ_min`.

Recorded here so the module points at the better bound rather than at its own. -/
theorem not_mcaBoundHoldsFor_of_minDist (L : Finset F) (k : ℕ) (hL : 0 < L.card)
    {δ ε : ℚ} (hδ0 : 0 < δ) (hδ1 : δ ≤ 1)
    (hδmin : δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))
    (hbudget : ε < min ((⌊δ * (Fintype.card ↥L : ℚ)⌋ : ℚ) / (Fintype.card F : ℚ)) 1) :
    ¬ MCABoundHoldsFor F L k δ ε := by
  intro h
  obtain ⟨f₁, f₂, hge⟩ := Proxigap.mcaError_ge_of_linear (rsSubmodule L k) δ hδ0 hδ1
    (fun c₁ hc₁ c₂ hc₂ hne =>
      lt_of_lt_of_le hδmin (Proxigap.RSCode_relDist_ge L k hL c₁ c₂ hc₁ hc₂ hne))
  exact absurd (le_trans hge (h f₁ f₂)) (not_le.mpr hbudget)

/-- **The rendering implies the per-code reading** — and not conversely, exactly
as on the list side (`PerCode.listBoundHoldsFor_of_listBoundHolds`). -/
theorem mcaBoundHoldsFor_of_mcaBoundHolds {ρ δ ε : ℚ}
    (h : Proxigap.MCABoundHolds ρ δ ε) :
    ∃ Q₀ : ℕ, ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
      Q₀ ≤ Fintype.card F → ∀ L : Finset F, Proxigap.IsSmoothDomain F L →
        ∀ k : ℕ, (k : ℚ) = ρ * (L.card : ℚ) → MCABoundHoldsFor F L k δ ε := h

end BottomRS

end Proxigap.Domain
