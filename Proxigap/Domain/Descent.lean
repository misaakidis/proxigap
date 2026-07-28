/-
# Proxigap.Domain.Descent — the divisor lattice, and which way bounds travel

For every divisor `d ∣ n` the power map

```text
        ψ_d : μ_n → μ_{n/d} ,        x ↦ x^d
```

is exactly `d`-to-1 (`Tower.card_fibre_powImage`; its fibres are the blocks).
Pre-composition with it, `φ ↦ φ ∘ ψ_d`, is the subject of this module.  Three
facts, and they are all elementary:

| fact | statement |
|---|---|
| it maps codewords to codewords | `powDescend_mem_RSCode`, under `d·(k'−1) < k` |
| it is injective | `powDescend_injective` (`ψ_d` is onto) |
| it preserves **relative** distance *exactly* | `relDist_powDescend` |

The third is the one that matters, and it is an equality, not an inequality:
the disagreement set upstairs is the `ψ_d`-preimage of the disagreement set
downstairs, so its cardinality is multiplied by `d` — and so is the block
length.  Hence

```text
        |Λ(RS[F, μ_{n/d}, k'], δ, φ)|  ≤  |Λ(RS[F, μ_n, k], δ, φ∘ψ_d)|
```

for **every** `φ` and **every** `δ` (`listSize_le_powDescend`).

## What this buys, and what it does not

`Λ_max` at fixed rate and fixed radius is **monotone along the divisor lattice
of one field**.  Since the grand challenge's budget `ε*·|F|` depends only on
`F`, not on the block length, and since interleaving is inert (`Interleave`),
the challenge predicates transport:

```text
     ListBoundHoldsFor F μ_n     k  m δ ε   ⟹   ListBoundHoldsFor F μ_{n/d} k' m δ ε
```

(`listBoundHoldsFor_powDescend`), i.e. **admissibility descends and violations
lift**.  So a witness constructed at *any* rung of the lattice, over the prize
field, is a witness at the prize block length `n = 2^20`.

**Only lower bounds lift.**  The image of `powDescend` is the set of words
fixed by the rotation subgroup `μ_d ⊆ μ_n`, a vanishingly small part of
`↥μ_n → F`; a list upstairs may contain codewords that are not descents of
anything.  So an *upper* bound proved at a rung says nothing at the top, and
the grid corollary `isDeltaStarGrid_lt_powDescend` is correspondingly
one-sided: it bounds the top index `j` by `d·(j'+1)`, never the reverse.

## The families this explains

`Tower.kkhCodeword L m r S = X^{mr} − ∏_{α∈S}(X^m − α)` is precisely the
descent along `ψ_m` of the elementary family `{X^r − σ_S : S ⊆ μ_s, |S| = r}`
at the received word `X^r` on `μ_s`, `s = n/m`; `Tower.kkhWord = x^{mr}` is the
descent of `X^r`.  The rung code is `RS[F, μ_s, r]` at rate `r/s = k/n = ρ` —
the *same* rate, because `m ∣ k` at a 2-power rate — and the rung radius is
`1 − r/s = 1 − ρ`.  That is the structural reason
`KKH.C6.VACUOUS.AT.PRIZE.RATES` holds: the descent transports the rung's radius
unchanged, and the rung's own radius is already `δ_min`.

Read together with `Tower.isDeltaStarGrid_lt_coset_of_eq`, the whole upper end
is governed by the smallest usable rung:

```text
        δ*_C  <  (1 − ρ) − 1/u_min + 1/n ,
        u_min = min { u = 2^a : C(u−1, ρu) > ε*·|F| } ,
```

`u_min = 256` at the prize parameters (`C(127,64) = 2^{123.17}` falls `4.8`
bits short of `ε*·|F| = 2^128`, so `u = 128` is unusable).  This module
formalizes the transport; the `u_min` law itself is arithmetic and stays prose.

## A naming distinction

`Rescale.pullback` is the **bijective** cousin: pre-composition with an
equivalence `ι ≃ ι'`, for which `listSize` is an *equality*
(`Rescale.listSize_pullback`) because no information is lost.  `powDescend` is
pre-composition with a `d`-to-1 map, and gives an *inequality*.  Same word in
mathematics, different operation — the names are kept apart deliberately.

corpus: `DESCENT.DIVISOR.MONOTONE`.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Tower

namespace Proxigap.Domain

open Finset

/-! ## 1. The descent map -/

section Descent

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- **The descent of a word along `ψ_d : x ↦ x^d`.**

`powDescend d hmap φ` is `φ ∘ ψ_d`, where `hmap` witnesses that `ψ_d` really
lands in `G` (for the smooth instantiation, `G = D.powImage d = μ_{n/d}` and
`hmap` is `Smooth.pow_mem_powImage`).

Compare `Rescale.pullback`, which is the same construction along a *bijection*
and therefore preserves `listSize` exactly; this one is `d`-to-1. -/
def powDescend {α : Type*} {L G : Finset F} (d : ℕ) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (φ : ↥G → α) : ↥L → α :=
  fun i => φ ⟨(i : F) ^ d, hmap (i : F) i.2⟩

omit [Fintype F] [DecidableEq F] in
/-- Evaluating a descent at a point whose `d`-th power is named. -/
theorem powDescend_eq {α : Type*} {L G : Finset F} {d : ℕ}
    {hmap : ∀ x ∈ L, x ^ d ∈ G} {φ : ↥G → α} {x : F} (hx : x ∈ L) {a : ↥G}
    (hxa : x ^ d = (a : F)) :
    powDescend d hmap φ ⟨x, hx⟩ = φ a := by
  unfold powDescend
  congr 1
  exact Subtype.ext hxa

omit [Fintype F] in
/-- **The descent is injective**, because `ψ_d` is onto `G`: the fibre over
every `α ∈ G` has `d > 0` points, so a descent determines its source. -/
theorem powDescend_injective {α : Type*} {L G : Finset F} {d : ℕ} (hd : 0 < d)
    (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d) :
    Function.Injective (powDescend (α := α) (L := L) (G := G) d hmap) := by
  classical
  intro φ φ' h
  funext a
  obtain ⟨x, hx⟩ : (L.filter fun x => x ^ d = (a : F)).Nonempty := by
    rw [← Finset.card_pos, hfib (a : F) a.2]; exact hd
  obtain ⟨hxL, hxa⟩ := Finset.mem_filter.mp hx
  have h1 := congrFun h ⟨x, hxL⟩
  rwa [powDescend_eq hxL hxa, powDescend_eq hxL hxa] at h1

/-! ## 2. Agreement transports exactly -/

/-- **The disagreement set upstairs is the `ψ_d`-preimage of the one
downstairs**, hence exactly `d` times as large. -/
theorem card_filter_powDescend_ne {α : Type*} [DecidableEq α]
    {L G : Finset F} {d : ℕ} (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (φ ψ : ↥G → α) :
    ((univ : Finset ↥L).filter
        fun i => powDescend d hmap φ i ≠ powDescend d hmap ψ i).card
      = d * ((univ : Finset ↥G).filter fun a => φ a ≠ ψ a).card := by
  classical
  set T : Finset ↥G := (univ : Finset ↥G).filter (fun a => φ a ≠ ψ a) with hT
  set S : Finset F := T.image (fun a : ↥G => (a : F)) with hS
  have hSG : S ⊆ G := by
    intro x hx
    obtain ⟨a, -, rfl⟩ := Finset.mem_image.mp hx
    exact a.2
  have hScard : S.card = T.card :=
    Finset.card_image_of_injective T Subtype.val_injective
  have hcongr : ((univ : Finset ↥L).filter
        fun i => powDescend d hmap φ i ≠ powDescend d hmap ψ i)
      = (univ : Finset ↥L).filter fun i : ↥L => (i : F) ^ d ∈ S := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro hne
      exact Finset.mem_image.mpr
        ⟨⟨(i : F) ^ d, hmap (i : F) i.2⟩,
          Finset.mem_filter.mpr ⟨Finset.mem_univ _, hne⟩, rfl⟩
    · intro hx
      obtain ⟨a, ha, hav⟩ := Finset.mem_image.mp hx
      have hae : (⟨(i : F) ^ d, hmap (i : F) i.2⟩ : ↥G) = a := Subtype.ext hav.symm
      show powDescend d hmap φ i ≠ powDescend d hmap ψ i
      unfold powDescend
      rw [hae]
      exact (Finset.mem_filter.mp ha).2
  rw [hcongr, card_filter_coe L (fun x => x ^ d ∈ S),
    card_preimage_eq hfib hSG hScard]

omit [Fintype F] in
/-- **The block lengths are in the same ratio**: `|L| = d·|G|`, the total
fibre count. -/
theorem card_mul_of_fibre {L G : Finset F} {d : ℕ} (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d) :
    L.card = d * G.card := by
  classical
  have h := card_preimage_eq (L := L) (G := G) (S := G) (m := d) (r := G.card)
    hfib (Finset.Subset.refl G) rfl
  rwa [Finset.filter_true_of_mem hmap] at h

omit [Field F] [Fintype F] [DecidableEq F] in
private theorem cast_mul_div_mul {d a b : ℕ} (hd : d ≠ 0) :
    ((d * a : ℕ) : ℚ) / ((d * b : ℕ) : ℚ) = (a : ℚ) / (b : ℚ) := by
  have hd' : (d : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hd
  push_cast
  exact mul_div_mul_left _ _ hd'

/-- **Relative distance is preserved exactly.**  Both the numerator and the
denominator are multiplied by `d`.  This is the whole content of the module:
the descent is an isometry for the *fractional* Hamming metric even though it
is not a bijection. -/
theorem relDist_powDescend {α : Type*} [DecidableEq α] {L G : Finset F} {d : ℕ}
    (hd : 0 < d) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (φ ψ : ↥G → α) :
    Proxigap.relDist (powDescend d hmap φ) (powDescend d hmap ψ)
      = Proxigap.relDist φ ψ := by
  classical
  rw [Proxigap.relDist_eq_div, Proxigap.relDist_eq_div, Fintype.card_coe,
    Fintype.card_coe, card_filter_powDescend_ne hmap hfib φ ψ,
    card_mul_of_fibre hmap hfib, cast_mul_div_mul hd.ne']

/-! ## 3. Codewords descend -/

omit [Fintype F] [DecidableEq F] in
/-- **The descent of a codeword is a codeword.**  `P ∘ X^d` has `d` times the
degree of `P`, so `deg P < k'` gives `deg (P ∘ X^d) ≤ d·(k'−1) < k`.

At a 2-power rate `d ∣ k`, so `k' = k/d` is admissible and the rate is
preserved exactly (`Smooth.descent_rate`); in general the largest admissible
`k'` is `⌈k/d⌉`, and the rung then sits at a *higher* rate. -/
theorem powDescend_mem_RSCode {L G : Finset F} {d k' k : ℕ}
    (hmap : ∀ x ∈ L, x ^ d ∈ G) (hk : d * (k' - 1) < k) {φ : ↥G → F}
    (hφ : φ ∈ Proxigap.RSCode F G k') :
    powDescend d hmap φ ∈ Proxigap.RSCode F L k := by
  classical
  obtain ⟨P, hdeg, hval⟩ := hφ
  refine ⟨P.comp (Polynomial.X ^ d), ?_, fun i => ?_⟩
  · have hnat : (P.comp (Polynomial.X ^ d)).natDegree ≤ (k' - 1) * d := by
      refine le_trans Polynomial.natDegree_comp_le ?_
      rw [Polynomial.natDegree_X_pow]
      refine Nat.mul_le_mul_right d ?_
      rcases eq_or_ne P 0 with rfl | hP
      · simp
      · have hlt := (Polynomial.natDegree_lt_iff_degree_lt hP).mpr hdeg
        omega
    have hlt : (P.comp (Polynomial.X ^ d)).natDegree < k :=
      lt_of_le_of_lt hnat (by rwa [Nat.mul_comm])
    exact lt_of_le_of_lt Polynomial.degree_le_natDegree (by exact_mod_cast hlt)
  · unfold powDescend
    rw [Polynomial.eval_comp]
    simp only [Polynomial.eval_pow, Polynomial.eval_X]
    exact hval _

omit [Fintype F] [DecidableEq F] in
/-- The interleaved form: descent acts slotwise. -/
theorem powDescend_mem_interleave {L G : Finset F} {d k' k m : ℕ}
    (hmap : ∀ x ∈ L, x ^ d ∈ G) (hk : d * (k' - 1) < k)
    {u : ↥G → Fin m → F}
    (hu : u ∈ Proxigap.interleave (Proxigap.RSCode F G k') m) :
    powDescend d hmap u ∈ Proxigap.interleave (Proxigap.RSCode F L k) m := by
  intro j
  have hslot : (fun i : ↥L => powDescend d hmap u i j)
      = powDescend d hmap (fun a : ↥G => u a j) := rfl
  rw [hslot]
  exact powDescend_mem_RSCode hmap hk (hu j)

/-! ## 4. The theorem: list sizes are monotone along the descent -/

/-- **The general form.**  Any code `C` downstairs whose descents land in a
code `C'` upstairs has its lists embedded in the lists upstairs, at the same
radius. -/
theorem listSize_le_of_powDescend {α : Type*} [DecidableEq α] [Finite α]
    {L G : Finset F} {d : ℕ} (hd : 0 < d) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    {C : Set (↥G → α)} {C' : Set (↥L → α)}
    (hCC : ∀ c ∈ C, powDescend d hmap c ∈ C') (δ : ℚ) (φ : ↥G → α) :
    Proxigap.listSize C δ φ
      ≤ Proxigap.listSize C' δ (powDescend d hmap φ) := by
  classical
  have hinj : Function.Injective (powDescend (α := α) (L := L) (G := G) d hmap) :=
    powDescend_injective hd hmap hfib
  have hsub : (powDescend d hmap) '' {c ∈ C | Proxigap.relDist φ c ≤ δ}
      ⊆ {c ∈ C' | Proxigap.relDist (powDescend d hmap φ) c ≤ δ} := by
    rintro _ ⟨c, ⟨hcC, hcd⟩, rfl⟩
    exact ⟨hCC c hcC, by rwa [relDist_powDescend hd hmap hfib]⟩
  calc Proxigap.listSize C δ φ
      = ((powDescend d hmap) '' {c ∈ C | Proxigap.relDist φ c ≤ δ}).ncard :=
        (Set.ncard_image_of_injective _ hinj).symm
    _ ≤ Proxigap.listSize C' δ (powDescend d hmap φ) :=
        Set.ncard_le_ncard hsub (Set.toFinite _)

/-- **`Λ_max` is monotone along the divisor lattice.**

```text
        |Λ(RS[F, G, k'], δ, φ)|  ≤  |Λ(RS[F, L, k], δ, φ∘ψ_d)| .
```

Only this direction is available: the right-hand list may contain codewords
that are not descents. -/
theorem listSize_le_powDescend {L G : Finset F} {d k' k : ℕ} (hd : 0 < d)
    (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (hk : d * (k' - 1) < k) (δ : ℚ) (φ : ↥G → F) :
    Proxigap.listSize (Proxigap.RSCode F G k') δ φ
      ≤ Proxigap.listSize (Proxigap.RSCode F L k) δ (powDescend d hmap φ) :=
  listSize_le_of_powDescend hd hmap hfib
    (fun _ hc => powDescend_mem_RSCode hmap hk hc) δ φ

/-- The interleaved form, which is what the challenge predicate quantifies. -/
theorem listSize_le_powDescend_interleave {L G : Finset F} {d k' k m : ℕ}
    (hd : 0 < d) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (hk : d * (k' - 1) < k) (δ : ℚ) (φ : ↥G → Fin m → F) :
    Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F G k') m) δ φ
      ≤ Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ
          (powDescend d hmap φ) :=
  listSize_le_of_powDescend hd hmap hfib
    (fun _ hc => powDescend_mem_interleave hmap hk hc) δ φ

/-! ## 5. The challenge predicates -/

/-- **Admissibility descends; violations lift.**  The budget `ε·|F|` does not
see the block length, so a list bound at the top is a list bound at every
rung — and, contrapositively, a rung witness is a witness at the top. -/
theorem listBoundHoldsFor_powDescend {L G : Finset F} {d k' k m : ℕ} {δ ε : ℚ}
    (hd : 0 < d) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (hk : d * (k' - 1) < k) (H : ListBoundHoldsFor F L k m δ ε) :
    ListBoundHoldsFor F G k' m δ ε := by
  intro φ
  refine le_trans ?_ (H (powDescend d hmap φ))
  exact_mod_cast listSize_le_powDescend_interleave hd hmap hfib hk δ φ

/-- **The grid form of `δ*(v)` non-increasing.**

If `j` resolves the challenge at the top and `j'` resolves it at the rung, then
`j < d·(j'+1)`: on the common real scale, `δ*` at the top is below `δ*` at the
rung plus one *rung* grid step.  The rung's failure at `(j'+1)/|G|` lifts to a
failure at the top at the equal radius `d(j'+1)/|L|`. -/
theorem isDeltaStarGrid_lt_powDescend {L G : Finset F} {d k' k m j j' : ℕ}
    (hd : 0 < d) (hmap : ∀ x ∈ L, x ^ d ∈ G)
    (hfib : ∀ a ∈ G, (L.filter fun x => x ^ d = a).card = d)
    (hk : d * (k' - 1) < k)
    (hbig : IsDeltaStarGrid F L k m j) (hsmall : IsDeltaStarGrid F G k' m j') :
    j < d * (j' + 1) := by
  classical
  by_contra hcon
  replace hcon : d * (j' + 1) ≤ j := Nat.not_lt.mp hcon
  have hcard : L.card = d * G.card := card_mul_of_fibre hmap hfib
  have hrad : ((d * (j' + 1) : ℕ) : ℚ) / (L.card : ℚ)
      = ((j' + 1 : ℕ) : ℚ) / (G.card : ℚ) := by
    rw [hcard, cast_mul_div_mul hd.ne']
  have hle : ((d * (j' + 1) : ℕ) : ℚ) / (L.card : ℚ) ≤ (j : ℚ) / (L.card : ℚ) := by
    gcongr
  have h1 : ListBoundHoldsFor F L k m
      (((d * (j' + 1) : ℕ) : ℚ) / (L.card : ℚ)) Proxigap.εstar :=
    listBoundHoldsFor_antitone hle hbig.1
  have h2 : ListBoundHoldsFor F G k' m
      (((j' + 1 : ℕ) : ℚ) / (G.card : ℚ)) Proxigap.εstar := by
    rw [← hrad]
    exact listBoundHoldsFor_powDescend hd hmap hfib hk h1
  exact hsmall.2 (j' + 1) (Nat.lt_succ_self j') (by exact_mod_cast h2)

end Descent

/-! ## 6. The smooth instantiation: `ψ_d : μ_n → μ_{n/d}` -/

section SmoothDescent

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

namespace Smooth

variable (D : Smooth F)

omit [Fintype F] in
/-- `ψ_d` lands in `μ_{n/d}`: every point of `μ_n` lies in some block, and a
block's `d`-th power is the corresponding point of the image. -/
theorem pow_mem_powImage {d : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) :
    ∀ x ∈ D.pts, x ^ d ∈ D.powImage d := by
  intro x hx
  obtain ⟨j, hj, hxb⟩ := D.exists_mem_block hd hd0 hx
  exact Finset.mem_image.mpr
    ⟨j, Finset.mem_range.mpr hj, (D.pow_block hd hxb).symm⟩

omit [Fintype F] in
/-- **The rate is preserved exactly when `d ∣ k`** — which, at a 2-power block
length and a 2-power rate, is every divisor of `n` below `k`. -/
theorem descent_rate {d k' k : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d) (hk : k = d * k') :
    (k' : ℚ) / ((D.powImage d).card : ℚ) = (k : ℚ) / (D.pts.card : ℚ) := by
  rw [D.card_powImage hd hd0, D.card_pts, hk, ← D.blockCount_mul hd,
    Nat.mul_comm (D.blockCount d) d]
  exact (cast_mul_div_mul hd0.ne').symm

/-- **`Λ_max` is monotone along the divisor lattice of `μ_n`.** -/
theorem listSize_le_powDescend_smooth {d k' k : ℕ} (hd : d ∣ D.n) (hd0 : 0 < d)
    (hk : d * (k' - 1) < k) (δ : ℚ) (φ : ↥(D.powImage d) → F) :
    Proxigap.listSize (Proxigap.RSCode F (D.powImage d) k') δ φ
      ≤ Proxigap.listSize (Proxigap.RSCode F D.pts k) δ
          (powDescend d (D.pow_mem_powImage hd hd0) φ) :=
  listSize_le_powDescend hd0 (D.pow_mem_powImage hd hd0)
    (D.card_fibre_powImage hd hd0) hk δ φ

/-- **Admissibility descends from `μ_n` to `μ_{n/d}`, in the same field.**
Contrapositively: a list-challenge violation at *any* rung of the divisor
lattice is a violation at the full length `n`. -/
theorem listBoundHoldsFor_powDescend_smooth {d k' k m : ℕ} {δ ε : ℚ}
    (hd : d ∣ D.n) (hd0 : 0 < d) (hk : d * (k' - 1) < k)
    (H : ListBoundHoldsFor F D.pts k m δ ε) :
    ListBoundHoldsFor F (D.powImage d) k' m δ ε :=
  listBoundHoldsFor_powDescend hd0 (D.pow_mem_powImage hd hd0)
    (D.card_fibre_powImage hd hd0) hk H

/-- **`δ*` is non-increasing along the divisor lattice**, in grid form. -/
theorem isDeltaStarGrid_lt_powDescend_smooth {d k' k m j j' : ℕ}
    (hd : d ∣ D.n) (hd0 : 0 < d) (hk : d * (k' - 1) < k)
    (hbig : IsDeltaStarGrid F D.pts k m j)
    (hsmall : IsDeltaStarGrid F (D.powImage d) k' m j') :
    j < d * (j' + 1) :=
  isDeltaStarGrid_lt_powDescend hd0 (D.pow_mem_powImage hd hd0)
    (D.card_fibre_powImage hd hd0) hk hbig hsmall

end Smooth

end SmoothDescent

end Proxigap.Domain
