/-
# Proxigap.Domain.Embedding — the list as a Euclidean configuration, and the whole PSD family

**Naming warning.** Classical *multidimensional scaling* is abbreviated MDS, and
in this repository `MDS` already means **Maximum Distance Separable** — it is all
over `Ladder.lean` and the higher-order MDS story.  This module is named for the
construction, not the acronym, and the two must never be run together.

## What multidimensional scaling says here

`Extremal.lean` wrote the lower-end story in cosine and Gram-matrix language —
the list is a spherical code in a cone, Johnson is Rankin — but it never built
the embedding.  Classical (Torgerson) scaling is exactly that construction:
double-centre the squared-distance matrix, `B = −½·J·D⁽²⁾·J`, and the
configuration embeds in Euclidean space **iff `B` is positive semidefinite**
(Schoenberg).  So the question "is my distance matrix Euclidean" has a
linear-algebraic answer, and for us the answer is *yes, always*.

`emb` is the embedding, and it is elementary: send a word `x` to its indicator
`(i,a) ↦ [x i = a]` in `(ι × α) → ℚ`.  Then

```text
        Σ_p (emb x p − emb y p)²  =  2·d_H(x, y)             sq_dist_emb
```

so `√d_H` is a Euclidean metric with an explicit embedding, no analysis and no
square roots — everything stays in `ℚ`.  Centring at the received word `f` gives
`v_c = emb c − emb f` and the Gram entries come out with no halves at all:

```text
        ⟨v_c, v_{c'}⟩  =  d(f,c) + d(f,c') − d(c,c')          inner_centered
```

## The point: `Coupling.lean` used one test vector out of infinitely many

Positive semidefiniteness is `Σ_{c,c'} u_c·u_{c'}·⟨v_c, v_{c'}⟩ ≥ 0` for **every**
`u`, and `gram_psd` proves it the honest way — it is a sum of squares.  The
Johnson/Rankin step in `Coupling.lean` is the single instance `u ≡ 1`
(`gram_psd_ones`).  Every other `u` is a constraint we have never used, and a `u`
that weights codewords by their distance to `f` genuinely **couples different
spheres** — which is exactly what `Terwilliger.lean` asked for and `Cocycle.lean`
failed to supply.

## And the nonnegative half of the family still collapses

This is worked on paper, **not** formalized here, and is recorded as the reason
not to spend more on it.  Take `u ≥ 0` and expand `gram_psd` using only
`d(c,c') ≥ d_min`; the result is

```text
        U·Σ u_c·d(f,c)  ≥  d_min·(U² − Σ u_c²)/2 ,        U = Σ u_c .
```

Restricting `u` to the indicator of a subset `T` gives
`2·Σ_{c∈T} d(f,c) ≥ (|T| − 1)·d_min` — a genuine family coupling different
spheres.  But if every codeword sits at radius `≤ e` this yields
`U²·(d_min − 2e) ≤ d_min·Σ u_c²`, and Cauchy–Schwarz says `U²/Σ u_c²` is
**maximised at constant `u`**.  So among nonnegative test vectors the all-ones
vector is already optimal, and no subset constraint improves the bound.
`Extremal.lean` proved the adversary sits at the balanced configuration, which is
exactly where every member of this family agrees.

That is the fourth independent route to the same wall, and the first one that
says *why* in terms of the test vector rather than the bound.

## What is left — and it is not PSD

The Gram entries are also **nonnegative**: `⟨v_c, v_{c'}⟩ = d(f,c) + d(f,c') −
d(c,c') ≥ 0` is the triangle inequality (`inner_centered_nonneg`).  So the true
constraint set is *doubly nonnegative* — PSD **and** entrywise nonnegative — which
is strictly smaller than PSD alone and is not a spectral condition.  Optimising
over doubly nonnegative matrices is exactly where Schrijver's semidefinite bound
lives and where no sum of Rankin-type inequalities can reach.  This module
supplies the cone; it does not optimise over it.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.Extremal

namespace Proxigap.Domain

open Finset

/-! ## 1. Hamming space is Euclidean, explicitly and rationally -/

section Embed

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The indicator embedding of a word: `x ↦ ((i,a) ↦ [x i = a])`. -/
def emb (x : ι → α) : ι × α → ℚ := fun p => if x p.1 = p.2 then 1 else 0

/-- **`√d_H` is a Euclidean metric.**  The squared Euclidean distance between the
indicator embeddings is twice the Hamming distance — an isometry up to the
constant, with no square roots anywhere. -/
theorem sq_dist_emb (x y : ι → α) :
    ∑ p : ι × α, (emb x p - emb y p) ^ 2 = 2 * (hammingDist x y : ℚ) := by
  classical
  rw [Fintype.sum_prod_type]
  have hrow : ∀ i : ι, ∑ a : α, (emb x (i, a) - emb y (i, a)) ^ 2
      = if x i = y i then (0 : ℚ) else 2 := by
    intro i
    by_cases h : x i = y i
    · rw [if_pos h]
      refine Finset.sum_eq_zero fun a _ => ?_
      simp [emb, h]
    · rw [if_neg h]
      have hterm : ∀ a : α, (emb x (i, a) - emb y (i, a)) ^ 2
          = (if x i = a then (1 : ℚ) else 0) + (if y i = a then (1 : ℚ) else 0) := by
        intro a
        by_cases h1 : x i = a <;> by_cases h2 : y i = a
        · exact absurd (h1.trans h2.symm) h
        · simp [emb, h1, h2]
        · simp [emb, h1, h2]
        · simp [emb, h1, h2]
      rw [Finset.sum_congr rfl fun a _ => hterm a, Finset.sum_add_distrib,
        Finset.sum_ite_eq univ (x i) (fun _ => (1 : ℚ)),
        Finset.sum_ite_eq univ (y i) (fun _ => (1 : ℚ))]
      simp
      norm_num
  rw [Finset.sum_congr rfl fun i _ => hrow i, hammingDist, Finset.card_filter]
  push_cast
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by by_cases h : x i = y i <;> simp [h]

/-! ## 2. Centring at the received word -/

/-- `v_c = emb c − emb f`, the configuration centred at the received word. -/
def centered (f c : ι → α) : ι × α → ℚ := fun p => emb c p - emb f p

/-- **The Gram entries, with no halves.**

```text
        ⟨v_c, v_{c'}⟩  =  d(f,c) + d(f,c') − d(c,c') .
```

Polarisation applied to `sq_dist_emb`; the factor `2` on both sides cancels. -/
theorem inner_centered (f c c' : ι → α) :
    ∑ p : ι × α, centered f c p * centered f c' p
      = (hammingDist f c : ℚ) + (hammingDist f c' : ℚ) - (hammingDist c c' : ℚ) := by
  classical
  have hc : ∑ p : ι × α, centered f c p ^ 2 = 2 * (hammingDist f c : ℚ) := by
    rw [← sq_dist_emb f c]
    exact Finset.sum_congr rfl fun p _ => by simp only [centered]; ring
  have hc' : ∑ p : ι × α, centered f c' p ^ 2 = 2 * (hammingDist f c' : ℚ) := by
    rw [← sq_dist_emb f c']
    exact Finset.sum_congr rfl fun p _ => by simp only [centered]; ring
  have hcc' : ∑ p : ι × α, (centered f c p - centered f c' p) ^ 2
      = 2 * (hammingDist c c' : ℚ) := by
    rw [← sq_dist_emb c c']
    exact Finset.sum_congr rfl fun p _ => by simp only [centered]; ring
  have hexp : ∑ p : ι × α, (centered f c p - centered f c' p) ^ 2
      = (∑ p : ι × α, centered f c p ^ 2) + (∑ p : ι × α, centered f c' p ^ 2)
        - 2 * ∑ p : ι × α, centered f c p * centered f c' p := by
    rw [← Finset.sum_add_distrib, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun p _ => by ring
  rw [hcc', hc, hc'] at hexp
  linarith

/-- **The Gram entries are nonnegative** — the triangle inequality.  Together with
`gram_psd` this makes the constraint set *doubly nonnegative*, which is strictly
smaller than PSD and is not a spectral condition. -/
theorem inner_centered_nonneg (f c c' : ι → α) :
    0 ≤ ∑ p : ι × α, centered f c p * centered f c' p := by
  rw [inner_centered]
  have htri : hammingDist c c' ≤ hammingDist c f + hammingDist f c' :=
    hammingDist_triangle c f c'
  have hcf : hammingDist c f = hammingDist f c := hammingDist_comm c f
  rw [hcf] at htri
  have : (hammingDist c c' : ℚ) ≤ (hammingDist f c : ℚ) + (hammingDist f c' : ℚ) := by
    exact_mod_cast htri
  linarith

/-! ## 3. The whole PSD family, and the one member Johnson uses -/

/-- **Positive semidefiniteness of the Gram matrix**, proved the honest way: it is
a sum of squares.  This is *one constraint per test vector `u`*, and
`Coupling.lean` uses exactly one of them. -/
theorem gram_psd (f : ι → α) (Λ : Finset (ι → α)) (u : (ι → α) → ℚ) :
    0 ≤ ∑ c ∈ Λ, ∑ c' ∈ Λ, u c * u c'
        * ((hammingDist f c : ℚ) + (hammingDist f c' : ℚ) - (hammingDist c c' : ℚ)) := by
  classical
  have hexp : ∀ p : ι × α, (∑ c ∈ Λ, u c * centered f c p) ^ 2
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, u c * u c' * (centered f c p * centered f c' p) := by
    intro p
    rw [sq, Finset.sum_mul_sum]
    exact Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun c' _ => by ring
  have hkey : ∑ p : ι × α, (∑ c ∈ Λ, u c * centered f c p) ^ 2
      = ∑ c ∈ Λ, ∑ c' ∈ Λ, u c * u c'
        * ((hammingDist f c : ℚ) + (hammingDist f c' : ℚ) - (hammingDist c c' : ℚ)) := by
    rw [Finset.sum_congr rfl fun p _ => hexp p, Finset.sum_comm]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun c' _ => ?_
    rw [← Finset.mul_sum, inner_centered]
  rw [← hkey]
  exact Finset.sum_nonneg fun p _ => sq_nonneg _

/-- **The all-ones test vector — the member `Coupling.lean` uses.**  Everything at
the lower end in this directory is this single instance of `gram_psd`. -/
theorem gram_psd_ones (f : ι → α) (Λ : Finset (ι → α)) :
    0 ≤ ∑ c ∈ Λ, ∑ c' ∈ Λ,
        ((hammingDist f c : ℚ) + (hammingDist f c' : ℚ) - (hammingDist c c' : ℚ)) := by
  have h := gram_psd f Λ (fun _ => 1)
  simpa using h

end Embed

end Proxigap.Domain
