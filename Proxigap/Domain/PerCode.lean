/-
# Proxigap.Domain.PerCode — the challenge as the paper states it

Gap `G-TRANSCRIPTION` of `Proxigap/Domain/GAPS.md`.

[ABF26] page 5 states the grand list-decoding challenge **per code**:

> We are given a Reed–Solomon code `C` as in the grand MCA challenge.  For a
> given `ε*`, say `ε* = 2^{−128}`, and a constant `m`, determine the largest
> `δ*_C ∈ [0,1]` such that `|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`, assuming `|F|` is
> sufficiently large so that such a `δ*_C` exists. …
>
> Resolving the challenge for a code `C`, an `m`, and an `ε*`, requires
> specifying a `δ*_C ∈ [0,1]` along with a proof that for all `δ > δ*_C` we have
> `|Λ(C^{≡m}, δ)| > ε*·|F|`.

`Proxigap.Challenges.ListBoundHolds` renders this with an `∃ Q₀, ∀ F, Q₀ ≤ |F|`
prefix, turning a per-code question into a uniform asymptotic one.  This module
states the faithful version (`ListBoundHoldsFor`, `IsDeltaStar`), relates the
two, and re-derives the negative results against it.

## The main finding: the resolution requirement is unsatisfiable as written

`no_isDeltaStar` — **for every code and every `δ* ≥ 0`, `IsDeltaStar` fails.**

Not for a deep reason.  `relDist` takes values in `{i/n}`, so `listSize` depends
on `δ` only through which grid interval it lies in (`listSize_eq_of_grid`).  The
admissible set is therefore a union of half-open intervals `[j/n, (j+1)/n)` and
has **no maximum** in `ℚ` — whatever `δ*` you propose, some slightly larger `δ`
in the same interval has the identical list.

This is not a defect of the mathematics and not really one of the paper either:
"the largest `δ` such that …" is idiomatic for the threshold, and the only
radii anyone means are the achievable ones.  **[ABF26] Remark 4.2 states the
grid explicitly** — `Δ(f,g) ∈ {0, 1/n, …, 1}` — and Remark 4.10 *uses* it to
collapse a proximity loss below `1/n`.  So the discreteness `no_isDeltaStar`
turns on is the paper's own observation, and quantifying `δ` over the grid is the
paper's own idiom.  It *is* a defect of any literal
formalization, and the fix is to quantify `δ` over the grid.

## The repair, and it works

`IsDeltaStarGrid` asks for the largest **grid index** `j` with `j/n` admissible.
`exists_isDeltaStarGrid` proves such a `j` exists as soon as `δ = 0` is
admissible and some radius is not — which is exactly the paper's own side
condition "assuming `|F|` is sufficiently large so that such a `δ*_C` exists"
(for `|F| < 2^128` the budget `ε*·|F|` is below `1` and nothing is admissible).

## What the per-code reading changes

The negative results get **simpler**, not weaker.  `not_listBoundHoldsFor_above`
and `not_listBoundHoldsFor_at_capacity` need no number theory: the Fermat family
of `Capacity.lean` existed only to manufacture unboundedly large fields, a
demand the *rendering* makes and the paper does not.  Per code the witnesses
are immediate, and at rate `1/2` with `|F| < 2^256` — the paper's own regime —
the capacity-radius refutation applies to every domain with `n ≳ 135`.

## A naming note ([ABF26] §1)

The paper defines **capacity := `δ_min(C) = (n−k+1)/n`** ("we will refer to
`δ_min(C)` as the capacity of `C`").  What the theorems below call the *capacity
radius*, `(n−k)/n = 1−ρ`, is therefore `δ_min − 1/n`.  The statements are
unaffected, and the sharper reading is that `(n−k)/n` is the **largest radius at
which any list bound is conceivable** — the Singleton family puts `|F|` codewords
in the ball at `δ_min` itself (`not_listBoundHoldsFor_above`).  So
`isDeltaStarGrid_eq_capacity` says `δ*_C` *attains its maximum possible value*,
not that it reaches the paper's capacity.

`choose_le_listSize_interleave_capacity` — the lower bound that makes
`capacity_admissible_iff` an iff — is [ABF26] Corollary C.6 at `m = 1`, and the
resulting equality `|Λ| = C(n,k)` sits exactly on the [ST20] generalized
Singleton bound (Theorem 3.9).

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Capacity
import Proxigap.Hamming

namespace Proxigap.Domain

open Finset

/-! ## 1. The faithful predicates -/

section PerCode

variable (F : Type*) [Field F] [Fintype F] [DecidableEq F]

/-- **`δ` is admissible for the code `RS[F,L,k]`** at interleaving `m` and error
`ε`: every received word has list size at most `ε·|F|`.  This is the paper's
`|Λ(C^{≡m}, δ)| ≤ ε·|F|` for one fixed code. -/
def ListBoundHoldsFor (L : Finset F) (k m : ℕ) (δ ε : ℚ) : Prop :=
  ∀ f : ↥L → Fin m → F,
    (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f : ℚ)
      ≤ ε * (Fintype.card F : ℚ)

/-- **The paper's resolution requirement for one code**: specify `δ*_C` with
`|Λ(C^{≡m}, δ*_C)| ≤ ε*·|F|`, together with a proof that `|Λ(C^{≡m}, δ)| >
ε*·|F|` for every `δ > δ*_C`. -/
def IsDeltaStar (L : Finset F) (k m : ℕ) (δstar : ℚ) : Prop :=
  ListBoundHoldsFor F L k m δstar Proxigap.εstar ∧
    ∀ δ : ℚ, δstar < δ → ¬ ListBoundHoldsFor F L k m δ Proxigap.εstar

variable {F}

/-- The uniform rendering implies the per-code statement, for every
sufficiently large field.  **Not conversely** — that is the whole content of
`G-TRANSCRIPTION`. -/
theorem listBoundHoldsFor_of_listBoundHolds {ρ δ ε : ℚ} {m : ℕ}
    (h : Proxigap.ListBoundHolds ρ m δ ε) :
    ∃ Q₀ : ℕ, ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
      Q₀ ≤ Fintype.card F → ∀ L : Finset F, Proxigap.IsSmoothDomain F L →
        ∀ k : ℕ, (k : ℚ) = ρ * (L.card : ℚ) → ListBoundHoldsFor F L k m δ ε := h

theorem listBoundHoldsFor_antitone {L : Finset F} {k m : ℕ} {δ δ' ε : ℚ}
    (h : δ' ≤ δ) (H : ListBoundHoldsFor F L k m δ ε) :
    ListBoundHoldsFor F L k m δ' ε :=
  fun f => le_trans (by exact_mod_cast listSize_mono _ h f) (H f)

end PerCode

/-! ## 2. The list only sees the grid -/

section Grid

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

omit [Field F] [Fintype F] in
/-- **`relDist` is `i/n`, so `listSize` is constant on each grid interval.**

For `j/n ≤ δ < (j+1)/n` the list at `δ` is the list at `j/n`: a codeword at
relative distance `i/n ≤ δ` has `i < j+1`, hence `i ≤ j`.  Uses
`Proxigap.relDist_eq_hammingDist`, the bridge to `Mathlib.InformationTheory.Hamming`. -/
theorem listSize_eq_of_grid {L : Finset F} {m : ℕ}
    (C : Set (↥L → Fin m → F)) (hL : 0 < L.card) {j : ℕ} {δ : ℚ}
    (hj : (j : ℚ) / (L.card : ℚ) ≤ δ) (hδ : δ < ((j : ℚ) + 1) / (L.card : ℚ))
    (f : ↥L → Fin m → F) :
    Proxigap.listSize C δ f = Proxigap.listSize C ((j : ℚ) / (L.card : ℚ)) f := by
  have hcard : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  refine congrArg Set.ncard (Set.ext fun c => ?_)
  constructor
  · rintro ⟨hc, hd⟩
    refine ⟨hc, ?_⟩
    rw [Proxigap.relDist_eq_hammingDist, hcard] at hd ⊢
    have hlt : ((hammingDist f c : ℚ)) / (L.card : ℚ) < ((j : ℚ) + 1) / (L.card : ℚ) :=
      lt_of_le_of_lt hd hδ
    rw [div_lt_div_iff_of_pos_right hN] at hlt
    have hij : (hammingDist f c : ℕ) ≤ j := by
      exact_mod_cast Nat.lt_succ_iff.mp (by exact_mod_cast hlt)
    gcongr
  · rintro ⟨hc, hd⟩
    exact ⟨hc, le_trans hd hj⟩

/-- Admissibility depends only on the grid interval. -/
theorem listBoundHoldsFor_iff_grid {L : Finset F} {k m : ℕ} {ε : ℚ}
    (hL : 0 < L.card) {j : ℕ} {δ : ℚ}
    (hj : (j : ℚ) / (L.card : ℚ) ≤ δ) (hδ : δ < ((j : ℚ) + 1) / (L.card : ℚ)) :
    ListBoundHoldsFor F L k m δ ε
      ↔ ListBoundHoldsFor F L k m ((j : ℚ) / (L.card : ℚ)) ε := by
  constructor <;> intro h f
  · rw [← listSize_eq_of_grid _ hL hj hδ f]; exact h f
  · rw [listSize_eq_of_grid _ hL hj hδ f]; exact h f

end Grid

/-! ## 3. The resolution requirement is unsatisfiable as written -/

section Attainment

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **No `δ*_C` satisfies the paper's resolution requirement, for any code.**

Whatever `δ* ≥ 0` is proposed: if it is admissible then so is every slightly
larger `δ` in the same grid interval (`listBoundHoldsFor_iff_grid`), which
violates the second clause; if it is not admissible the first clause fails.

The admissible set is a union of half-open intervals `[j/n, (j+1)/n)` and has no
maximum in `ℚ`.  "The largest `δ` such that …" is idiomatic for the threshold
and everyone means the achievable radii; a literal formalization does not get
to. -/
theorem no_isDeltaStar {L : Finset F} {k m : ℕ} (hL : 0 < L.card)
    {δstar : ℚ} (hδ0 : 0 ≤ δstar) : ¬ IsDeltaStar F L k m δstar := by
  rintro ⟨h1, h2⟩
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  set j : ℕ := ⌊δstar * (L.card : ℚ)⌋₊ with hjdef
  have hprod : (0 : ℚ) ≤ δstar * (L.card : ℚ) := by positivity
  have hjle : (j : ℚ) ≤ δstar * (L.card : ℚ) := Nat.floor_le hprod
  have hjlt : δstar * (L.card : ℚ) < (j : ℚ) + 1 := Nat.lt_floor_add_one _
  have hlo : (j : ℚ) / (L.card : ℚ) ≤ δstar := by
    rw [div_le_iff₀ hN]; exact hjle
  have hhi : δstar < ((j : ℚ) + 1) / (L.card : ℚ) := by
    rw [lt_div_iff₀ hN]; exact hjlt
  obtain ⟨δ, hd1, hd2⟩ := exists_between hhi
  refine h2 δ hd1 ?_
  rw [listBoundHoldsFor_iff_grid hL (le_trans hlo hd1.le) hd2]
  exact (listBoundHoldsFor_iff_grid hL hlo hhi).mp h1

/-! ## 4. The repair: quantify over the grid -/

/-- **The grid version of the resolution requirement**: the largest index `j`
with `j/n` admissible. -/
def IsDeltaStarGrid (F : Type*) [Field F] [Fintype F] [DecidableEq F]
    (L : Finset F) (k m : ℕ) (j : ℕ) : Prop :=
  ListBoundHoldsFor F L k m ((j : ℚ) / (L.card : ℚ)) Proxigap.εstar ∧
    ∀ i : ℕ, j < i →
      ¬ ListBoundHoldsFor F L k m ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar

/-- **And it exists.**  As soon as `δ = 0` is admissible — the paper's own side
condition, `|F|` large enough that `ε*·|F| ≥ 1` — and some radius is not, there
is a largest admissible grid index. -/
theorem exists_isDeltaStarGrid {L : Finset F} {k m : ℕ} (hL : 0 < L.card)
    (h0 : ListBoundHoldsFor F L k m 0 Proxigap.εstar)
    (hbad : ∃ i : ℕ, ¬ ListBoundHoldsFor F L k m ((i : ℚ) / (L.card : ℚ))
      Proxigap.εstar) :
    ∃ j : ℕ, IsDeltaStarGrid F L k m j := by
  classical
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  obtain ⟨i₀, hi₀⟩ := hbad
  have hfind := Nat.find_spec (p := fun i => ¬ ListBoundHoldsFor F L k m
    ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩
  set N := Nat.find (p := fun i => ¬ ListBoundHoldsFor F L k m
    ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩ with hNdef
  have hNpos : 0 < N := by
    rcases Nat.eq_zero_or_pos N with h | h
    · exfalso
      rw [h] at hfind
      simp only [Nat.cast_zero, zero_div] at hfind
      exact hfind h0
    · exact h
  refine ⟨N - 1, ?_, ?_⟩
  · have := Nat.find_min (p := fun i => ¬ ListBoundHoldsFor F L k m
      ((i : ℚ) / (L.card : ℚ)) Proxigap.εstar) ⟨i₀, hi₀⟩ (m := N - 1) (by omega)
    simpa using this
  · intro i hi
    have hNi : N ≤ i := by omega
    intro hcon
    refine hfind (listBoundHoldsFor_antitone ?_ hcon)
    gcongr

end Attainment

/-! ## 5. The negative results, per code -/

section Negative

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **Above capacity, per code, with no number theory.**  The family
`λ·∏_{x∈S}(X−x)` gives `|F|` codewords within `d/n` of the zero word, and
`ε*·|F| < |F|`.  `Capacity.not_listBoundHolds_of_params` needed the Fermat
construction only to supply unboundedly large fields; the paper asks about one
code, and here it is. -/
theorem not_listBoundHoldsFor_above {L : Finset F} {k d m : ℕ} {δ : ℚ}
    (hm : 0 < m) (hd : 0 < d) (hdL : d ≤ L.card) (hk : L.card - d < k)
    (hδ : ((d : ℚ)) / (L.card : ℚ) ≤ δ) :
    ¬ ListBoundHoldsFor F L k m δ Proxigap.εstar := by
  intro h
  have hbig := card_le_listSize_interleave_zero (F := F) (L := L) (k := k) (d := d)
    (m := m) (δ := δ) hm hd hdL hk hδ
  have hFQ : (0 : ℚ) < (Fintype.card F : ℚ) := by
    exact_mod_cast Fintype.card_pos (α := F)
  have hε1 : Proxigap.εstar < 1 := by unfold Proxigap.εstar; norm_num
  have hbigQ : ((Fintype.card F : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun _ _ => (0 : F)) : ℚ) := by exact_mod_cast hbig
  have := h (fun _ _ => (0 : F))
  nlinarith [hFQ, hε1, hbigQ, this]

/-- **At the capacity radius, per code.**  The list around `x ↦ x^k` is `C(n,k)`,
so the code fails as soon as `C(n,k) > ε*·|F|` — a condition on *this* code, no
family required.

At rate `1/2` in the paper's own regime (`|F| < 2^256`) this holds for every
`n ≳ 135`, since `C(n, n/2) ≥ 2^n/(n+1)` and `ε*·|F| < 2^128`. -/
theorem not_listBoundHoldsFor_at_capacity {L : Finset F} {k m : ℕ} {δ : ℚ}
    (hm : 0 < m) (hL : 0 < L.card)
    (hδ : ((L.card - k : ℕ) : ℚ) / (L.card : ℚ) ≤ δ)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ) < (L.card.choose k : ℚ)) :
    ¬ ListBoundHoldsFor F L k m δ Proxigap.εstar := by
  intro h
  have hlist := choose_le_listSize_interleave_capacity (F := F) (L := L) (k := k)
    (m := m) (δ := δ) hm hL hδ
  have hlistQ : ((L.card.choose k : ℕ) : ℚ)
      ≤ (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (fun i _ => capacityWord L k i) : ℚ) := by exact_mod_cast hlist
  have := h (fun i _ => capacityWord L k i)
  linarith [hlistQ, this, hbig]

/-- **The per-code ceiling.**  Any grid answer sits strictly below the capacity
radius, whenever the code is big enough for `C(n,k)` to beat the budget. -/
theorem isDeltaStarGrid_lt_capacity {L : Finset F} {k m j : ℕ}
    (hm : 0 < m) (hL : 0 < L.card)
    (hbig : Proxigap.εstar * (Fintype.card F : ℚ) < (L.card.choose k : ℚ))
    (h : IsDeltaStarGrid F L k m j) : j < L.card - k := by
  by_contra hcon
  have hcon' : L.card - k ≤ j := Nat.not_lt.mp hcon
  have hN : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  refine not_listBoundHoldsFor_at_capacity (F := F) (L := L) (k := k) (m := m)
    (δ := (j : ℚ) / (L.card : ℚ)) hm hL ?_ hbig h.1
  gcongr

end Negative

/-! ## 6. The positive side, per code and sharp -/

section Positive

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **Below Johnson, per code, with an explicit field threshold.**

`ParameterCard.listSize_interleave_below_johnson_le` bounds the interleaved list
by the *field-independent* constant `(1−δ)/((1−δ)² − ρ)`.  So `δ` is admissible
for this code exactly when that constant fits the budget:

```text
        |F|  ≥  (1 − δ) / (ε · ((1−δ)² − ρ))        ⟹        δ admissible.
```

This is the paper's "assuming `|F|` is sufficiently large", made quantitative
and attached to one code rather than hidden behind an `∃ Q₀`. -/
theorem listBoundHoldsFor_below_johnson {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : (k : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2)
    (hF : 1 - δ ≤ ε * (Fintype.card F : ℚ) * ((1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ))) :
    ListBoundHoldsFor F L k m δ ε := by
  intro f
  have h := Proxigap.listSize_interleave_below_johnson_le L k m hk1 hkL f δ hδ0 hδ1 hJ
  have hD : (0 : ℚ) < (1 - δ) ^ 2 - (k : ℚ) / (L.card : ℚ) := by linarith
  exact le_of_mul_le_mul_right (le_trans h hF) hD

/-- **Above Johnson, per code: packing certifies admissibility.**

`WorstCase.listSize_mul_choose_le_interleave` bounds the interleaved list at the
capacity radius by `C(n,k)` — field-free, and with no `m`-th power.  So if that
fits the budget, the capacity radius is admissible.

This is the first admissibility statement in the directory that is *not* below
the Johnson radius. -/
theorem listBoundHoldsFor_at_capacity_of_le (D : Smooth F) {k m : ℕ} {ε : ℚ}
    (hk : k ≤ D.n)
    (hbudget : ((D.n.choose k : ℕ) : ℚ) ≤ ε * (Fintype.card F : ℚ)) :
    ListBoundHoldsFor F D.pts k m (((D.n - k : ℕ) : ℚ) / (D.n : ℚ)) ε := by
  intro f
  have h := D.listSize_mul_choose_le_interleave (k := k) (m := m) (mm := k) hk f
  rw [Nat.choose_self, mul_one] at h
  refine le_trans ?_ hbudget
  exact_mod_cast h

/-- **The capacity radius is decided outright, per code.**

```text
        δ = (n−k)/n  is admissible     ⟺     C(n, k)  ≤  ε*·|F| .
```

Both directions are already proved: `choose_le_listSize_interleave_capacity`
gives the list is *at least* `C(n,k)` there, and
`listSize_mul_choose_le_interleave` gives it is *at most* `C(n,k)`.  So the
capacity-radius list is exactly `C(n,k)` and admissibility is one explicit
inequality between a **field-free** quantity and a **field-scaled** budget.

In the rendering that mismatch looked like an obstruction, because `∀ L` lets
`n` grow with `|F|`.  Per code it is not an obstruction at all — it is the
*criterion*. -/
theorem capacity_admissible_iff (D : Smooth F) {k m : ℕ} {ε : ℚ}
    (hm : 0 < m) (hk : k ≤ D.n) (hn : 0 < D.n) :
    ListBoundHoldsFor F D.pts k m (((D.n - k : ℕ) : ℚ) / (D.n : ℚ)) ε
      ↔ ((D.n.choose k : ℕ) : ℚ) ≤ ε * (Fintype.card F : ℚ) := by
  have hcards : D.pts.card = D.n := D.card_pts
  refine ⟨fun h => ?_, listBoundHoldsFor_at_capacity_of_le D hk⟩
  have hlow := choose_le_listSize_interleave_capacity (F := F) (L := D.pts) (k := k)
    (m := m) (δ := ((D.n - k : ℕ) : ℚ) / (D.n : ℚ)) hm (by rw [hcards]; exact hn)
    (by rw [hcards])
  have := h (fun i _ => capacityWord D.pts k i)
  rw [hcards] at hlow
  exact le_trans (by exact_mod_cast hlow) this

/-- **Where the grid answer sits relative to capacity, decided by one
inequality.**  `C(n,k) ≤ ε*·|F|` iff the answer reaches the capacity radius. -/
theorem isDeltaStarGrid_capacity_iff (D : Smooth F) {k m j : ℕ}
    (hm : 0 < m) (hk : k ≤ D.n) (hn : 0 < D.n)
    (h : IsDeltaStarGrid F D.pts k m j) :
    D.n - k ≤ j ↔ ((D.n.choose k : ℕ) : ℚ) ≤ Proxigap.εstar * (Fintype.card F : ℚ) := by
  have hcards : D.pts.card = D.n := D.card_pts
  have hnQ : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
  constructor
  · intro hle
    refine (capacity_admissible_iff D hm hk hn).mp ?_
    refine listBoundHoldsFor_antitone ?_ h.1
    rw [hcards]
    gcongr
  · intro hbudget
    by_contra hcon
    refine h.2 (D.n - k) (by omega) ?_
    rw [hcards]
    exact (capacity_admissible_iff D hm hk hn).mpr hbudget

/-! ## 7. A complete resolution, for the codes where one is available -/

/-- **The grand list-decoding challenge, resolved.**

For any smooth-domain Reed–Solomon code whose capacity-radius list fits the
budget,

```text
        C(n, k)  ≤  ε*·|F|        ⟹        δ*_C  =  (n − k)/n  =  1 − ρ .
```

Both halves of the paper's resolution requirement, at one code:

* `j = n − k` is admissible — `listBoundHoldsFor_at_capacity_of_le`, the packing
  bound for `C^{≡m}`;
* every larger grid radius fails — `not_listBoundHoldsFor_above` with the
  Singleton family at `d = n − k + 1`.

So `δ*_C` sits exactly *at* the Singleton/capacity radius: not below it, because
packing certifies the whole way up; not at or above the next grid point, because
`|F|` codewords already sit there.

**What this is not.**  It answers the *per-code* question `IsDeltaStarGrid`, not
the prize.  `Proxigap.GrandListChallengeAnswer` quantifies over *every* smooth
domain at the rate, including arbitrarily large `n`, and only the uniform
statement implies the per-code one (`listBoundHoldsFor_of_listBoundHolds`) — never
the converse.  Since the hypothesis `C(n,k) ≤ ε*·|F|` confines this to `n ≤ 128`
at `ρ = 1/2`, it settles a family of codes and contributes nothing to the prize.
Its value is a shape statement: for small domains the Singleton bound is the whole
answer, and the Johnson-to-capacity window is empty.

**When it applies.**  The hypothesis is one explicit inequality between a
field-free quantity and a field-scaled budget.  At rate `1/2` in the paper's own
regime (`ε* = 2^{−128}`, `|F| < 2^256`) the budget is `2^128` and
`C(n, n/2) ≤ 2^128` holds exactly for `n ≤ 130`; on a smooth domain `n = 2^v`
that is `n ≤ 128` (`C(128,64) = 2^124`), and it fails from `n = 256` on
(`C(256,128) ≈ 2^252`).  Past the threshold `isDeltaStarGrid_lt_capacity` takes
over: the answer drops strictly below capacity, into the window this directory
cannot yet see into. -/
theorem isDeltaStarGrid_eq_capacity (D : Smooth F) {k m : ℕ}
    (hm : 0 < m) (hk1 : 0 < k) (hk : k ≤ D.n) (hn : 0 < D.n)
    (hbudget : ((D.n.choose k : ℕ) : ℚ) ≤ Proxigap.εstar * (Fintype.card F : ℚ)) :
    IsDeltaStarGrid F D.pts k m (D.n - k) := by
  have hcards : D.pts.card = D.n := D.card_pts
  have hnQ : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
  refine ⟨?_, ?_⟩
  · rw [hcards]
    exact listBoundHoldsFor_at_capacity_of_le D hk hbudget
  · intro i hi
    refine not_listBoundHoldsFor_above (d := D.n - k + 1) hm (by omega)
      (by rw [hcards]; omega) (by omega) ?_
    rw [hcards]
    gcongr
    exact_mod_cast hi

/-! ## 8. How far below capacity the packing route actually reaches -/

/-- **The packing bound at every agreement level**, not just at `a = k`.

`WorstCase.listSize_mul_choose_le_interleave` says `|Λ| · C(a,k) ≤ C(n,k)` at
agreement `a`, so the radius `(n−a)/n` is admissible as soon as

```text
        C(n, k)  ≤  ε·|F| · C(a, k) .
```

`listBoundHoldsFor_at_capacity_of_le` is the case `a = k`, where `C(k,k) = 1`.
Every step of agreement above `k` multiplies the budget by a binomial, which is
how a code whose capacity radius is *out* of budget still certifies a radius
close to it. -/
theorem listBoundHoldsFor_of_packing (D : Smooth F) {k m a : ℕ} {ε : ℚ}
    (hka : k ≤ a) (ha : a ≤ D.n)
    (hbudget : ((D.n.choose k : ℕ) : ℚ)
      ≤ ε * (Fintype.card F : ℚ) * ((a.choose k : ℕ) : ℚ)) :
    ListBoundHoldsFor F D.pts k m (((D.n - a : ℕ) : ℚ) / (D.n : ℚ)) ε := by
  intro f
  have h := D.listSize_mul_choose_le_interleave (k := k) (m := m) (mm := a) ha f
  have hpos : (0 : ℚ) < ((a.choose k : ℕ) : ℚ) := by
    exact_mod_cast Nat.choose_pos hka
  have hq : (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F D.pts k) m)
      (((D.n - a : ℕ) : ℚ) / (D.n : ℚ)) f : ℚ) * ((a.choose k : ℕ) : ℚ)
      ≤ ((D.n.choose k : ℕ) : ℚ) := by exact_mod_cast h
  exact le_of_mul_le_mul_right (le_trans hq hbudget) hpos

/-- **The gap to capacity, parameterised.**

Write the certified radius as `capacity − t/n`.  Dropping `t` grid steps below
the capacity radius buys exactly a factor `C(k+t, k)` of budget:

```text
        C(n, k)  ≤  ε·|F| · C(k+t, k)      ⟹      (n − k − t)/n  admissible .
```

So the reach of the packing route is governed by the least `t` solving that
inequality — `t = 0` is `capacity_admissible_iff`, and `t` grows only as fast as
the binomial needs it to.  Measured (`experiments/capacity_reach.py`) at
`ρ = 1/2`, `|F| = 2^256`: `t/n = 0` up to `n = 128`, then `0.0076` at `n = 132`,
`0.038` at `n = 160`, `0.148` at `n = 256` — and the route stops beating Johnson
at `n = 332`. -/
theorem listBoundHoldsFor_capacity_sub (D : Smooth F) {k m t : ℕ} {ε : ℚ}
    (ht : k + t ≤ D.n)
    (hbudget : ((D.n.choose k : ℕ) : ℚ)
      ≤ ε * (Fintype.card F : ℚ) * (((k + t).choose k : ℕ) : ℚ)) :
    ListBoundHoldsFor F D.pts k m (((D.n - k - t : ℕ) : ℚ) / (D.n : ℚ)) ε := by
  have h := listBoundHoldsFor_of_packing D (k := k) (m := m) (a := k + t)
    (Nat.le_add_right k t) ht hbudget
  rwa [show D.n - (k + t) = D.n - k - t from by omega] at h

/-- **The packing reach is a lower bound on the grid answer.**  Whatever `δ*_C`
is, it is at least the radius the packing bound certifies. -/
theorem isDeltaStarGrid_ge_packing (D : Smooth F) {k m a j : ℕ}
    (hka : k ≤ a) (ha : a ≤ D.n)
    (hbudget : ((D.n.choose k : ℕ) : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ) * ((a.choose k : ℕ) : ℚ))
    (h : IsDeltaStarGrid F D.pts k m j) :
    D.n - a ≤ j := by
  by_contra hcon
  refine h.2 (D.n - a) (by omega) ?_
  rw [D.card_pts]
  exact listBoundHoldsFor_of_packing D hka ha hbudget

/-- **Above the threshold the capacity radius is not merely unproven — it is
refuted.**

`capacity_admissible_iff` is an *iff*, so once `C(n,k) > ε*·|F|` no argument of
any kind can certify the capacity radius for this code: the explicit word
`x ↦ x^k` already has `C(n,k)` codewords around it
(`choose_le_listSize_interleave_capacity`).  In particular no appeal to the
multiplicative structure of the domain can help — the obstruction is a single
word, and it is the same word on every domain. -/
theorem not_listBoundHoldsFor_at_capacity_of_budget_lt (D : Smooth F) {k m : ℕ} {ε : ℚ}
    (hm : 0 < m) (hk : k ≤ D.n) (hn : 0 < D.n)
    (hbudget : ε * (Fintype.card F : ℚ) < ((D.n.choose k : ℕ) : ℚ)) :
    ¬ ListBoundHoldsFor F D.pts k m (((D.n - k : ℕ) : ℚ) / (D.n : ℚ)) ε := fun h =>
  absurd ((capacity_admissible_iff D hm hk hn).mp h) (not_le.mpr hbudget)

/-- **The dichotomy at the capacity radius, per code.**  Either the binomial fits
the budget and `δ*_C` *is* the capacity radius, or it does not and `δ*_C` is
strictly below it.  There is no third case and no room for a cleverer argument at
that radius. -/
theorem isDeltaStarGrid_lt_capacity_of_budget_lt (D : Smooth F) {k m j : ℕ}
    (hm : 0 < m) (hk : k ≤ D.n) (hn : 0 < D.n)
    (hbudget : Proxigap.εstar * (Fintype.card F : ℚ) < ((D.n.choose k : ℕ) : ℚ))
    (h : IsDeltaStarGrid F D.pts k m j) :
    j < D.n - k := by
  by_contra hcon
  refine not_listBoundHoldsFor_at_capacity_of_budget_lt D hm hk hn hbudget ?_
  have := listBoundHoldsFor_antitone (F := F) (L := D.pts) (k := k) (m := m)
    (δ := ((j : ℚ) / (D.pts.card : ℚ)))
    (δ' := (((D.n - k : ℕ) : ℚ) / (D.n : ℚ))) ?_ h.1
  · exact this
  · rw [D.card_pts]
    have hnQ : (0 : ℚ) < (D.n : ℚ) := by exact_mod_cast hn
    gcongr
    exact_mod_cast Nat.not_lt.mp hcon

end Positive

end Proxigap.Domain
