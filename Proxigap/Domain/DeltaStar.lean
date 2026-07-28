/-
# Proxigap.Domain.DeltaStar — everything the directory knows about `δ*_C`, in one statement

The results of this directory are scattered across seven modules and no single
theorem says what they jointly pin down.  This module is that theorem.

## The object

`IsDeltaStarGrid F L k m j` (`PerCode`) is the paper's resolution requirement,
repaired onto the grid `δ ∈ {0, 1/n, …, 1}` that [ABF26] Remark 4.2 states
explicitly: `j/n` is admissible and no larger grid radius is.  So `j` *is* the
answer to the grand list-decoding challenge for one code, as an integer.

## One shape for every refutation

Every negative result in the directory says "this grid radius is not
admissible", and each of them bounds `j` through the same two-line argument
(`isDeltaStarGrid_lt_of_not`): if `r ≤ j` then admissibility at `j/n` would
descend to `r/n`.  Four instances now compose:

```text
  Singleton        j <  n − k + 1            not_listBoundHoldsFor_above
  capacity iff     j <  n − k                (when C(n,k) > ε*·|F|)
  KKH coset        j <  n − k − (c−1)        Tower.isDeltaStarGrid_lt_coset_of_eq
  first moment     j <  n − k − t            FirstMoment, no construction at all
```

and from below, the packing bound certifies a radius outright:

```text
  packing          n − a ≤ j                 whenever C(n,k) ≤ ε*·|F|·C(a,k)
```

## The bracket

`isDeltaStarGrid_bracket` puts the two sides together: the answer to the grand
challenge for this code lies in `[n − a, r)`.  Everything the directory has
proved about `δ*_C` is that interval, and `experiments/capacity_reach.py` and
`experiments/first_moment_vs_kkh.py` say how wide it is — at `ρ = 1/2`,
`|F| = 2^256`, `n = 2^20` it is `[0.0001, 0.4961)`, or `[0.2929, 0.4961)` once
Johnson is used for the lower end.

## What would close it

`isDeltaStarGrid_eq_of_adjacent`: **when the two ends are adjacent, the challenge
is resolved.**  `r = (n − a) + 1` forces `j = n − a` outright.  That is the exact
shape a resolution has to take, and it is not hypothetical — it is what happens
at `n ≤ 128`, where packing reaches the capacity radius and the capacity iff
refutes the next one, which is `PerCode.isDeltaStarGrid_eq_capacity` seen as the
degenerate case of the bracket.

## And why the two challenges have budgets `|F|` apart

`listBudget_iff_fraction`: `|Λ| ≤ ε·|F|` and `|Λ|/|F| ≤ ε` are the same
condition.  [ABF26] Lemma 6.8 writes a protocol error as
`ε_mca(C,δ) + |Λ(C^{≡2},δ)|/|F|`, so the list challenge's apparently generous
budget `ε*·|F| ≈ 2^128` and the MCA challenge's apparently brutal budget
`ε* = 2^{−128}` are *the same budget* on the two summands.  The asymmetry is an
artifact of which side of the division the quantity is stated on.  (Lemma 6.8
itself is not formalized here — only the arithmetic that explains the shape.)

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Domain.FirstMoment
import Proxigap.Domain.Tower

namespace Proxigap.Domain

open Finset

section Bracket

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ## 1. Every refutation bounds the answer, by the same argument -/

/-- **The shape of every negative result.**

If the grid radius `r/n` is not admissible, then the answer is below `r` —
because admissibility at `j/n` descends to every smaller grid radius
(`listBoundHoldsFor_antitone`). -/
theorem isDeltaStarGrid_lt_of_not {L : Finset F} {k m j r : ℕ} (hn : 0 < L.card)
    (hbad : ¬ ListBoundHoldsFor F L k m ((r : ℚ) / (L.card : ℚ)) Proxigap.εstar)
    (h : IsDeltaStarGrid F L k m j) :
    j < r := by
  by_contra hcon
  have hrj : r ≤ j := Nat.not_lt.mp hcon
  have hnQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hn
  refine hbad (listBoundHoldsFor_antitone ?_ h.1)
  gcongr

/-! ## 2. The first moment, on the grid -/

omit [Field F] [Fintype F] [DecidableEq F] in
/-- An information set exists as soon as `k ≤ n`. -/
theorem exists_infoSet {L : Finset F} {k : ℕ} (hk : k ≤ L.card) :
    ∃ I : Finset ↥L, I.card = k := by
  classical
  obtain ⟨I, -, hI⟩ := Finset.exists_subset_card_eq
    (s := (univ : Finset ↥L)) (n := k)
    (by rw [Finset.card_univ, Fintype.card_coe]; exact hk)
  exact ⟨I, hI⟩

/-- **The first-moment refutation, as a bound on the answer.**

No adversarial construction: if the *average* list size at radius `r/n` already
exceeds the budget, the answer is below `r`. -/
theorem isDeltaStarGrid_lt_firstMoment {L : Finset F} {k m j r : ℕ} {M : ℕ}
    (hm : 0 < m) (hn : 0 < L.card) (hk : k ≤ L.card)
    (hM : Proxigap.εstar * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ L.card
      < Fintype.card F ^ k * (L.card.choose r * (Fintype.card F - 1) ^ r))
    (h : IsDeltaStarGrid F L k m j) :
    j < r := by
  obtain ⟨I, hI⟩ := exists_infoSet hk
  exact isDeltaStarGrid_lt_of_not hn
    (not_listBoundHoldsFor_of_firstMoment hm I hI (le_refl _) hM hbig) h

/-! ## 3. `δ = 0` is admissible exactly when the budget reaches `1` -/

/-- **The paper's own side condition, as a theorem.**  The zero radius is
admissible as soon as `ε·|F| ≥ 1`, by packing at full agreement.

Together with `MCA.no_mca_admissible_of_field_lt` (`|F| < 2^128` leaves no MCA
radius at all) this is the floor of both challenges. -/
theorem listBoundHoldsFor_zero (D : Smooth F) {k m : ℕ} {ε : ℚ}
    (hk : k ≤ D.n) (hε : 1 ≤ ε * (Fintype.card F : ℚ)) :
    ListBoundHoldsFor F D.pts k m 0 ε := by
  have hpos : (0 : ℚ) < ((D.n.choose k : ℕ) : ℚ) := by
    exact_mod_cast Nat.choose_pos hk
  have hbudget : ((D.n.choose k : ℕ) : ℚ)
      ≤ ε * (Fintype.card F : ℚ) * ((D.n.choose k : ℕ) : ℚ) := by
    calc ((D.n.choose k : ℕ) : ℚ)
        = 1 * ((D.n.choose k : ℕ) : ℚ) := (one_mul _).symm
      _ ≤ ε * (Fintype.card F : ℚ) * ((D.n.choose k : ℕ) : ℚ) :=
          mul_le_mul_of_nonneg_right hε (le_of_lt hpos)
  have h := listBoundHoldsFor_of_packing D (k := k) (m := m) (a := D.n) (ε := ε)
    hk (le_refl _) hbudget
  rwa [show ((D.n - D.n : ℕ) : ℚ) / (D.n : ℚ) = 0 by simp] at h

/-! ## 4. The bracket -/

/-- **Everything the directory knows about `δ*_C`, in one statement.**

The answer to the grand list-decoding challenge for this code lies in
`[n − a, r)`, where

* `n − a` is any radius the **packing** bound certifies —
  `C(n,k) ≤ ε*·|F|·C(a,k)`;
* `r` is any radius the **first moment** refutes —
  `M·|F|^n < |F|^k·C(n,r)·(|F|−1)^r` for some `M ≥ ε*·|F|`.

Neither hypothesis mentions a construction, and neither mentions the
multiplicative structure of the domain. -/
theorem isDeltaStarGrid_bracket (D : Smooth F) {k m j a r : ℕ} {M : ℕ}
    (hm : 0 < m) (hn : 0 < D.n) (hka : k ≤ a) (ha : a ≤ D.n)
    (hpack : ((D.n.choose k : ℕ) : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ) * ((a.choose k : ℕ) : ℚ))
    (hM : Proxigap.εstar * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ D.n
      < Fintype.card F ^ k * (D.n.choose r * (Fintype.card F - 1) ^ r))
    (h : IsDeltaStarGrid F D.pts k m j) :
    D.n - a ≤ j ∧ j < r := by
  have hcards : D.pts.card = D.n := D.card_pts
  refine ⟨isDeltaStarGrid_ge_packing D hka ha hpack h, ?_⟩
  refine isDeltaStarGrid_lt_firstMoment (M := M) hm (by rw [hcards]; exact hn)
    (by rw [hcards]; exact le_trans hka ha) hM ?_ h
  rw [hcards]
  exact hbig

/-! ## 5. What a resolution has to look like -/

/-- **When the two ends are adjacent, the challenge is resolved.**

A bracket `[n−a, r)` with `r = (n−a) + 1` forces `j = n − a`.  This is the exact
shape any resolution must take, and it is not hypothetical:
`PerCode.isDeltaStarGrid_eq_capacity` is this statement at `a = k`, where
packing reaches the capacity radius and the capacity *iff* refutes the next
one. -/
theorem isDeltaStarGrid_eq_of_adjacent {j a r : ℕ}
    (hbracket : a ≤ j ∧ j < r) (hadj : r = a + 1) :
    j = a := by
  omega

/-- The bracket, collapsed. -/
theorem isDeltaStarGrid_eq_of_bracket (D : Smooth F) {k m j a r : ℕ} {M : ℕ}
    (hm : 0 < m) (hn : 0 < D.n) (hka : k ≤ a) (ha : a ≤ D.n)
    (hpack : ((D.n.choose k : ℕ) : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ) * ((a.choose k : ℕ) : ℚ))
    (hM : Proxigap.εstar * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ D.n
      < Fintype.card F ^ k * (D.n.choose r * (Fintype.card F - 1) ^ r))
    (hadj : r = (D.n - a) + 1)
    (h : IsDeltaStarGrid F D.pts k m j) :
    j = D.n - a :=
  isDeltaStarGrid_eq_of_adjacent
    (isDeltaStarGrid_bracket D hm hn hka ha hpack hM hbig h) hadj

/-! ## 6. The answer exists, and it lies in the bracket -/

/-- **There is an answer, and here is where it sits.**

`exists_isDeltaStarGrid` needs a radius that works (`δ = 0`, from
`listBoundHoldsFor_zero`) and one that does not (the first moment supplies it
with no construction).  So for every smooth code in the regime the grand
challenge *has* an integer answer, and the bracket locates it. -/
theorem exists_isDeltaStarGrid_bracket (D : Smooth F) {k m a r : ℕ} {M : ℕ}
    (hm : 0 < m) (hn : 0 < D.n) (hka : k ≤ a) (ha : a ≤ D.n)
    (hε : 1 ≤ Proxigap.εstar * (Fintype.card F : ℚ))
    (hpack : ((D.n.choose k : ℕ) : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ) * ((a.choose k : ℕ) : ℚ))
    (hM : Proxigap.εstar * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ D.n
      < Fintype.card F ^ k * (D.n.choose r * (Fintype.card F - 1) ^ r)) :
    ∃ j : ℕ, IsDeltaStarGrid F D.pts k m j ∧ D.n - a ≤ j ∧ j < r := by
  classical
  have hcards : D.pts.card = D.n := D.card_pts
  have hk : k ≤ D.n := le_trans hka ha
  obtain ⟨I, hI⟩ := exists_infoSet (L := D.pts) (k := k) (by rw [hcards]; exact hk)
  have hbad : ¬ ListBoundHoldsFor F D.pts k m ((r : ℚ) / (D.pts.card : ℚ))
      Proxigap.εstar :=
    not_listBoundHoldsFor_of_firstMoment hm I hI (le_refl _) hM (by rw [hcards]; exact hbig)
  obtain ⟨j, hj⟩ := exists_isDeltaStarGrid (L := D.pts) (k := k) (m := m)
    (by rw [hcards]; exact hn)
    (listBoundHoldsFor_zero D hk hε) ⟨r, hbad⟩
  exact ⟨j, hj, isDeltaStarGrid_bracket D hm hn hka ha hpack hM hbig hj⟩

/-! ## 7. Why the two grand challenges have budgets `|F|` apart -/

omit [Field F] [DecidableEq F] in
/-- **The list budget is a fraction budget in disguise.**

[ABF26] Lemma 6.8 writes a protocol error as
`ε_mca(C,δ) + |Λ(C^{≡2},δ)|/|F|`.  The list challenge's `|Λ| ≤ ε*·|F|` and the
MCA challenge's `ε_mca ≤ ε*` are therefore the *same* bound applied to the two
summands — the apparent asymmetry (`2^128` against `2^{−128}`) is entirely an
artifact of which side of the division each quantity is stated on. -/
theorem listBudget_iff_fraction {ε : ℚ} (Λ : ℕ)
    (hF : (0 : ℚ) < (Fintype.card F : ℚ)) :
    ((Λ : ℚ) ≤ ε * (Fintype.card F : ℚ)) ↔ ((Λ : ℚ) / (Fintype.card F : ℚ) ≤ ε) := by
  rw [div_le_iff₀ hF]

omit [Field F] [DecidableEq F] in
/-- Both challenges met at the same `ε` bound the sum by `2ε` — the shape of
Lemma 6.8's conclusion, as arithmetic. -/
theorem sum_budget {ε emca : ℚ} (Λ : ℕ) (hF : (0 : ℚ) < (Fintype.card F : ℚ))
    (hmca : emca ≤ ε) (hlist : (Λ : ℚ) ≤ ε * (Fintype.card F : ℚ)) :
    emca + (Λ : ℚ) / (Fintype.card F : ℚ) ≤ 2 * ε := by
  have h := (listBudget_iff_fraction (ε := ε) Λ hF).mp hlist
  linarith

end Bracket

end Proxigap.Domain
