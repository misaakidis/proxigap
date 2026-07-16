/-
Proxigap: the list-size partition function and its moments.

The list size `Λ(C, δ, f) = #{c ∈ C : Δ(f, c) ≤ δ}` is literally a
zero-temperature partition function over the codewords, and the
list-decoding "phase transition" that hides `δ*` is where its (quenched)
free energy becomes non-analytic.  This file formalizes the *annealed*
core — the first and second moments of `Λ` over a uniformly random received
word — as exact double-counting identities.

* **First moment** (`sum_listCount`): `∑_f Λ(f) = ∑_{c ∈ C} vol(c)`, where
  `vol(c)` is the number of words within `δ` of `c`.  Dividing by `|𝔽|ⁿ`
  gives `E[Λ] = |C|·Vol/|𝔽|ⁿ` (the ball volume is the same around every `c`).
  The **annealed threshold** — where `E[Λ]` crosses 1 — is the capacity
  radius, and this is why *typical* words decode almost to capacity.

* **Second moment** (`sum_listCount_sq`): `∑_f Λ(f)² = ∑_{c,c' ∈ C}
  coVol(c, c')`, the pair count.  `coVol(c, c')` depends only on the
  distance `d(c, c')`, so `E[Λ²]` is governed by the code's **weight
  enumerator** — known in closed form for (MDS) Reed–Solomon codes.

* **Annealed union bound** (`card_nonemptyList_le`): the number of words
  with a *nonempty* list is at most the total ball volume `∑_c vol(c)`.

**What is rigorous vs. open.**  The identities here are exact and give the
annealed (average) picture: typical lists are small up to near capacity.
The Proximity Prize's `δ*` is a *worst-case* quantity, set by structured
"deep-hole" centers rather than random `f`.  There, the relevant count is
not the weight enumerator but the collinear/subgroup structure of the
evaluation domain — Shkredov's collinear-quadruple `Q(G)` / additive energy
`E⁺(G)`.  Turning the annealed second moment into the worst-case (quenched)
bound that would pin `δ*` is the open research problem; these identities are
the scaffold it would plug into.  See `notes/subset-sum-law.md` and the
bracket `J(δ_min) ≤ δ* ≤ capacity − Θ(1/log|𝔽|)` (`Proxigap.Johnson`,
`Proxigap.Cartography`).
-/
import Proxigap.Basic

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {α : Type*} [DecidableEq α] [Fintype α]

/-- The list-size partition function: the number of codewords of `C` within
relative distance `δ` of the received word `f`. -/
def listCount (C : Finset (ι → α)) (δ : ℚ) (f : ι → α) : ℕ :=
  (C.filter fun c => relDist f c ≤ δ).card

/-- `vol(c)`: the number of words within relative distance `δ` of `c` — the
Hamming ball volume around `c`. -/
def ballVol (δ : ℚ) (c : ι → α) : ℕ :=
  (univ.filter fun f => relDist f c ≤ δ).card

/-- `coVol(c, c')`: the number of words within `δ` of *both* `c` and `c'`. -/
def coBallVol (δ : ℚ) (c c' : ι → α) : ℕ :=
  (univ.filter fun f => relDist f c ≤ δ ∧ relDist f c' ≤ δ).card

/-- **First moment / annealed identity.**  Summing the list size over all
received words counts, for each codeword, the words in its ball:
`∑_f Λ(f) = ∑_{c ∈ C} vol(c)`. -/
theorem sum_listCount (C : Finset (ι → α)) (δ : ℚ) :
    ∑ f : ι → α, listCount C δ f = ∑ c ∈ C, ballVol δ c := by
  classical
  simp only [listCount, ballVol, Finset.card_filter]
  rw [Finset.sum_comm]

/-- **Second moment identity.**  `∑_f Λ(f)² = ∑_{c,c' ∈ C} coVol(c, c')`. -/
theorem sum_listCount_sq (C : Finset (ι → α)) (δ : ℚ) :
    ∑ f : ι → α, (listCount C δ f) ^ 2 = ∑ c ∈ C, ∑ c' ∈ C, coBallVol δ c c' := by
  classical
  have hind : ∀ f c c' : ι → α,
      (if relDist f c ≤ δ then (1 : ℕ) else 0) * (if relDist f c' ≤ δ then 1 else 0)
        = if (relDist f c ≤ δ ∧ relDist f c' ≤ δ) then 1 else 0 := by
    intro f c c'
    by_cases h1 : relDist f c ≤ δ <;> by_cases h2 : relDist f c' ≤ δ <;> simp [h1, h2]
  calc ∑ f : ι → α, (listCount C δ f) ^ 2
      = ∑ f : ι → α, ∑ c ∈ C, ∑ c' ∈ C,
          (if relDist f c ≤ δ then (1 : ℕ) else 0) * (if relDist f c' ≤ δ then 1 else 0) := by
        simp only [listCount, Finset.card_filter, sq]
        simp_rw [Finset.sum_mul_sum]
    _ = ∑ f : ι → α, ∑ c ∈ C, ∑ c' ∈ C,
          (if (relDist f c ≤ δ ∧ relDist f c' ≤ δ) then (1 : ℕ) else 0) := by
        simp_rw [hind]
    _ = ∑ c ∈ C, ∑ f : ι → α, ∑ c' ∈ C,
          (if (relDist f c ≤ δ ∧ relDist f c' ≤ δ) then (1 : ℕ) else 0) := by
        rw [Finset.sum_comm]
    _ = ∑ c ∈ C, ∑ c' ∈ C, ∑ f : ι → α,
          (if (relDist f c ≤ δ ∧ relDist f c' ≤ δ) then (1 : ℕ) else 0) := by
        refine Finset.sum_congr rfl fun c _ => ?_; rw [Finset.sum_comm]
    _ = ∑ c ∈ C, ∑ c' ∈ C, coBallVol δ c c' := by
        simp only [coBallVol, Finset.card_filter]

/-- **Annealed union bound.**  The number of received words with a nonempty
list is at most the total ball volume.  Hence when `∑_c vol(c) < |𝔽|ⁿ`,
almost every word decodes uniquely — the annealed reason typical words are
easy up to the capacity radius. -/
theorem card_nonemptyList_le (C : Finset (ι → α)) (δ : ℚ) :
    (univ.filter fun f => 1 ≤ listCount C δ f).card ≤ ∑ c ∈ C, ballVol δ c := by
  classical
  calc (univ.filter fun f => 1 ≤ listCount C δ f).card
      = ∑ f : ι → α, if 1 ≤ listCount C δ f then 1 else 0 := by rw [Finset.card_filter]
    _ ≤ ∑ f : ι → α, listCount C δ f :=
        Finset.sum_le_sum fun f _ => by
          by_cases h : 1 ≤ listCount C δ f <;> simp [h]
    _ = ∑ c ∈ C, ballVol δ c := sum_listCount C δ

/-- **The second-moment method (Paley–Zygmund), sum form.**  The number of
received words with a nonempty list is at least the first moment squared
over the second moment:

    `#{f : Λ(f) ≥ 1} · ∑_f Λ(f)²  ≥  (∑_f Λ(f))²`,

i.e. `Pr[Λ > 0] ≥ E[Λ]²/E[Λ²]`.  This is the physics/probabilist lever that
turns the moment identities (`sum_listCount`, `sum_listCount_sq`) into a
statement about *typical* behavior; the proof is Cauchy–Schwarz on the
support of `Λ`.  Together with `card_nonemptyList_le` it sandwiches the
covered-word count between the two moments — the annealed location of the
list-decoding transition. -/
theorem paley_zygmund (C : Finset (ι → α)) (δ : ℚ) :
    (∑ f : ι → α, listCount C δ f) ^ 2
      ≤ (univ.filter fun f => 1 ≤ listCount C δ f).card
          * ∑ f : ι → α, (listCount C δ f) ^ 2 := by
  classical
  set A : Finset (ι → α) := univ.filter fun f => 1 ≤ listCount C δ f with hA
  -- Λ vanishes off the support A, so the full sums restrict to A
  have hzero : ∀ f ∈ (univ : Finset (ι → α)), f ∉ A → listCount C δ f = 0 := by
    intro f _ hf
    rw [hA, Finset.mem_filter] at hf
    push_neg at hf
    exact Nat.lt_one_iff.mp (hf (Finset.mem_univ f))
  have hsum1 : ∑ f : ι → α, listCount C δ f = ∑ f ∈ A, listCount C δ f :=
    (Finset.sum_subset (Finset.filter_subset _ _) hzero).symm
  have hsum2 : ∑ f : ι → α, (listCount C δ f) ^ 2 = ∑ f ∈ A, (listCount C δ f) ^ 2 :=
    (Finset.sum_subset (Finset.filter_subset _ _)
      (fun f hf hfA => by rw [hzero f hf hfA]; ring)).symm
  rw [hsum1, hsum2, ← Nat.cast_le (α := ℚ)]
  push_cast
  exact sq_sum_le_card_mul_sum_sq (s := A) (f := fun f => (listCount C δ f : ℚ))

end Proxigap
