/-
# Proxigap.Domain.Lower — the lower end of the bracket, and why it stops where it does

`DeltaStar.isDeltaStarGrid_bracket` takes its lower end from the packing bound,
which at deployed block lengths certifies `δ = 0.0001` against a capacity of
`0.5`.  The real lower end is **Johnson**, already proved in this repository
(`Proxigap/Johnson.lean`, `Proxigap/Bracket.lean`) but only for the base code and
only in the uniform track.  This module wires it into the per-code bracket, and
then proves the thing that matters more: **the Johnson route cannot be pushed
further by spending the budget.**

## Johnson, per code, interleaved

Two distinct interleaved codewords differ in some slot, and interleaved distance
dominates row distance (`Interleaving.relDist_row_le_of_interleave`), so
`C^{≡m}` has the same relative minimum distance as `C`
(`interleave_relDist_ge`).  Johnson then applies verbatim to the interleaved
code:

```text
        |Λ(C^{≡m}, δ, f)| · ((1−δ)² − (k−1)/n)  ≤  (1 − (k−1)/n) − δ .
```

`listBoundHoldsFor_of_johnson` turns that into the challenge's own predicate, and
`isDeltaStarGrid_ge_johnson` into a lower bound on the grid answer.  The bracket
becomes `[Johnson, first moment)` — at `ρ = 1/2`, `|F| = 2^256`, `n = 2^20`,
`[0.2929, 0.4961)`.

## And why that is where it stops, at any budget

The certificate the method needs is

```text
        (1 − K) − δ  ≤  ε·|F| · ((1−δ)² − K) ,        K = (k−1)/n .
```

Since the left side is positive below the minimum distance, the certificate
**forces `(1−δ)² > K` outright** (`johnson_certifies_lt_radius`): whatever the
budget, the Johnson route only ever certifies radii strictly below
`1 − √((k−1)/n)`.  Quantitatively `johnson_excess_ge` says the shortfall in the
square is at least `((1−K) − δ)/(ε·|F|)`, so at `ε*·|F| = 2^128` the budget buys
about `2^{−128}` of radius.

That is the asymmetry that keeps the gap open:

```text
        upper side   the budget decides everything      gain 1/log₂|F| = 1/256
        lower side   the budget buys nothing            gain O(2^{−128})
```

The two ends of the bracket are sensitive to completely different parameters,
which is why no amount of tuning `ε*` or `|F|` will bring them together.  Closing
the lower side requires beating Johnson — an *arithmetic* argument, since
`JOHNSON.THREE.CONSTRAINTS` records that GV = Johnson caps every distance-only
method exactly there, and `BlockPacking` and `Delsarte` have now closed the two
cheapest candidates.

Standard axioms; zero `sorry`; no `native_decide`.
-/
import Proxigap.Bracket
import Proxigap.Interleaving
import Proxigap.Domain.DeltaStar

namespace Proxigap.Domain

open Finset

section Johnson

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ## 1. The interleaved code has the same minimum distance -/

omit [Fintype F] in
/-- **`C^{≡m}` is as far apart as `C`.**  Two distinct interleaved codewords
differ in some slot; that slot is a pair of distinct base codewords, and
interleaved distance dominates row distance. -/
theorem interleave_relDist_ge (L : Finset F) (k m : ℕ) (hL : 0 < L.card)
    {c c' : ↥L → Fin m → F}
    (hc : c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m)
    (hc' : c' ∈ Proxigap.interleave (Proxigap.RSCode F L k) m)
    (hne : c ≠ c') :
    1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ Proxigap.relDist c c' := by
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  obtain ⟨j, hj⟩ := Function.ne_iff.mp hi₀
  have hrow : (fun i => c i j) ≠ (fun i => c' i j) := fun h => hj (congrFun h i₀)
  exact le_trans
    (Proxigap.RSCode_relDist_ge L k hL _ _ (hc j) (hc' j) hrow)
    (Proxigap.relDist_row_le_of_interleave c c' j)

/-- **Johnson for the interleaved code**, per code and per received word. -/
theorem johnson_interleave_listBound (L : Finset F) (k m : ℕ)
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card)
    (f : ↥L → Fin m → F) (δ : ℚ) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2) :
    (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f : ℚ)
        * ((1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))
      ≤ (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ := by
  classical
  have hL : 0 < L.card := lt_of_lt_of_le hk1 hkL
  have hcard : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hn : 0 < Fintype.card ↥L := by rw [hcard]; exact hL
  set dm : ℚ := 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) with hdm
  set Sset : Set (↥L → Fin m → F) :=
    {c | c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m ∧ Proxigap.relDist f c ≤ δ}
    with hSset
  have hfin : Sset.Finite := Set.toFinite _
  set S : Finset (↥L → Fin m → F) := hfin.toFinset with hSdef
  have hmemS : ∀ c, c ∈ S ↔
      c ∈ Proxigap.interleave (Proxigap.RSCode F L k) m ∧ Proxigap.relDist f c ≤ δ := by
    intro c; rw [hSdef, hfin.mem_toFinset, hSset, Set.mem_setOf_eq]
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  have hsq_le : (1 - δ) ^ 2 ≤ 1 - δ := by
    nlinarith [mul_nonneg hδ0 (by linarith : (0:ℚ) ≤ 1 - δ)]
  have hlt : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < 1 - δ := lt_of_lt_of_le hJ hsq_le
  have hδdm : δ ≤ dm := by rw [hdm]; linarith
  have hdm1 : dm ≤ 1 := by
    rw [hdm]
    have : (0 : ℚ) ≤ ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by positivity
    linarith
  have hJ' : 1 - dm < (1 - δ) ^ 2 := by rw [hdm]; simpa using hJ
  have hcore := Proxigap.johnson_listBound f S δ dm hn hδ0 hδdm hdm1
    (fun c hc => ((hmemS c).mp hc).2)
    (fun c hc c' hc' hne =>
      interleave_relDist_ge L k m hL ((hmemS c).mp hc).1 ((hmemS c').mp hc').1 hne)
    hJ'
  have hlistcard :
      (Proxigap.listSize (Proxigap.interleave (Proxigap.RSCode F L k) m) δ f : ℚ)
        = (S.card : ℚ) := by
    rw [Proxigap.listSize, hSdef]
    norm_cast
    exact Set.ncard_eq_toFinset_card Sset hfin
  rw [hlistcard]
  have h1dm : 1 - dm = ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by rw [hdm]; ring
  rw [h1dm] at hcore
  exact hcore

/-! ## 2. Johnson in the challenge's own predicate -/

/-- **Johnson certifies a radius.**

If the Johnson quotient fits the budget — `(1−K) − δ ≤ ε·|F|·((1−δ)² − K)` with
`K = (k−1)/n` — then `δ` is admissible for this code. -/
theorem listBoundHoldsFor_of_johnson {L : Finset F} {k m : ℕ} {δ ε : ℚ}
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2)
    (hbudget : (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ
      ≤ ε * (Fintype.card F : ℚ)
        * ((1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))) :
    ListBoundHoldsFor F L k m δ ε := by
  intro f
  have hA : (0 : ℚ) < (1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by linarith
  have h := johnson_interleave_listBound L k m hk1 hkL f δ hδ0 hδ1 hJ
  exact le_of_mul_le_mul_right (le_trans h hbudget) hA

/-- **The grid lower bound.**  Whatever the answer is, it is at least any index
Johnson certifies. -/
theorem isDeltaStarGrid_ge_johnson {L : Finset F} {k m i j : ℕ}
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card) (hn : 0 < L.card) (hi : i ≤ L.card)
    (hJ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - (i : ℚ) / (L.card : ℚ)) ^ 2)
    (hbudget : (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - (i : ℚ) / (L.card : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ)
        * ((1 - (i : ℚ) / (L.card : ℚ)) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)))
    (h : IsDeltaStarGrid F L k m j) :
    i ≤ j := by
  by_contra hcon
  have hnQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hn
  refine h.2 i (Nat.not_le.mp hcon) ?_
  refine listBoundHoldsFor_of_johnson hk1 hkL (by positivity) ?_ hJ hbudget
  rw [div_le_one hnQ]
  exact_mod_cast hi

/-! ## 3. The budget buys nothing here -/

omit [Field F] [DecidableEq F] in
/-- **The Johnson route never reaches the Johnson radius, at any budget.**

The certificate it needs already forces `(1−δ)² > (k−1)/n` — the left-hand side
is positive below the minimum distance and the budget is positive, so the factor
it multiplies must be positive too.  No choice of `ε` or `|F|` changes this. -/
theorem johnson_certifies_lt_radius {L : Finset F} {k : ℕ} {δ ε : ℚ}
    (hB : (0 : ℚ) < ε * (Fintype.card F : ℚ))
    (hpos : 0 < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ)
    (hbudget : (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ
      ≤ ε * (Fintype.card F : ℚ)
        * ((1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))) :
    ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2 := by
  by_contra hcon
  have hle : (1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ 0 := by
    linarith [not_lt.mp hcon]
  nlinarith

omit [Field F] [DecidableEq F] in
/-- **How little the budget buys**, quantitatively: the shortfall of `(1−δ)²`
below the Johnson threshold is at least `((1−K) − δ)/(ε·|F|)`.

At `ε*·|F| = 2^128` that is about `2^{−128}` — against the `1/log₂|F| = 1/256`
that the same budget is worth on the *upper* side (`FirstMoment`).  The two ends
of the bracket answer to different parameters, which is why tuning the budget
cannot bring them together. -/
theorem johnson_excess_ge {L : Finset F} {k : ℕ} {δ ε : ℚ}
    (hB : (0 : ℚ) < ε * (Fintype.card F : ℚ))
    (hbudget : (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ
      ≤ ε * (Fintype.card F : ℚ)
        * ((1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))) :
    ((1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ) / (ε * (Fintype.card F : ℚ))
      ≤ (1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by
  rw [div_le_iff₀ hB]
  linarith [hbudget]

/-! ## 4. The bracket, with the real lower end -/

/-- **The bracket, Johnson below and the first moment above.**

At `ρ = 1/2`, `|F| = 2^256`, `n = 2^20` this reads `[0.2929, 0.4961)` — against
`[0.0001, 0.4961)` for the packing-based version.  The remaining interval is
`98.1%` of the classical Johnson-to-capacity window, and both ends are now known
to be immovable by their own methods: the lower one by
`johnson_certifies_lt_radius`, the upper one by `Delsarte.average_le_sum_autocorr`. -/
theorem isDeltaStarGrid_bracket_johnson (D : Smooth F) {k m j i r : ℕ} {M : ℕ}
    (hm : 0 < m) (hn : 0 < D.n) (hk1 : 1 ≤ k) (hkn : k ≤ D.n) (hi : i ≤ D.n)
    (hJ : ((k - 1 : ℕ) : ℚ) / (D.pts.card : ℚ)
      < (1 - (i : ℚ) / (D.pts.card : ℚ)) ^ 2)
    (hbudget : (1 - ((k - 1 : ℕ) : ℚ) / (D.pts.card : ℚ)) - (i : ℚ) / (D.pts.card : ℚ)
      ≤ Proxigap.εstar * (Fintype.card F : ℚ)
        * ((1 - (i : ℚ) / (D.pts.card : ℚ)) ^ 2
            - ((k - 1 : ℕ) : ℚ) / (D.pts.card : ℚ)))
    (hM : Proxigap.εstar * (Fintype.card F : ℚ) ≤ (M : ℚ))
    (hbig : M * Fintype.card F ^ D.n
      < Fintype.card F ^ k * (D.n.choose r * (Fintype.card F - 1) ^ r))
    (h : IsDeltaStarGrid F D.pts k m j) :
    i ≤ j ∧ j < r := by
  have hcards : D.pts.card = D.n := D.card_pts
  refine ⟨isDeltaStarGrid_ge_johnson hk1 (by rw [hcards]; exact hkn)
    (by rw [hcards]; exact hn) (by rw [hcards]; exact hi) hJ hbudget h, ?_⟩
  refine isDeltaStarGrid_lt_firstMoment (M := M) hm (by rw [hcards]; exact hn)
    (by rw [hcards]; exact hkn) hM ?_ h
  rw [hcards]
  exact hbig

end Johnson

end Proxigap.Domain
