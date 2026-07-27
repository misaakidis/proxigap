/-
Proxigap: Reed–Solomon minimum distance and the δ* bracket.

Ties the two proved envelopes to actual Reed–Solomon codes:

* `RSCode_agreement_le` / `RSCode_relDist_ge`: the MDS minimum distance —
  distinct degree-`<k` codewords agree on at most `k−1` of the `n` points,
  so their relative distance is `≥ (n−k+1)/n`.
* `johnson_RS_listBound`: feeding that minimum distance into the worst-case
  Johnson bound (`Proxigap.Johnson`) gives, for every Reed–Solomon code and
  every received word, a list size bounded by a constant at any radius below
  the Johnson radius — the **lower envelope** `δ* ≥ J(δ_min)` for the prize's
  `δ*`, now a theorem about `RSCode` itself.

Together with `Proxigap.Cartography`'s certified upper envelope this brackets
the open `δ*`:  `J(δ_min) ≤ δ*(ρ) ≤ capacity(ρ) − Θ(1/log|𝔽|)`.

The upper edge `capacity − Θ(1/log|𝔽|)` is the **list-decoding capacity**
`δ_LDC = H_q⁻¹(1−ρ)` (the radius where the q-ary entropy `H_q(δ) = 1−ρ`):
[Crites–Stewart, ePrint 2025/2046] **disprove** the up-to-capacity
conjectures (CA, MCA-from-WHIR, list-decodability-from-DEEP-FRI) and propose
minimal modifications "up to the list-decoding capacity bound"; reading that as
exactly `δ* = δ_LDC` is this file's interpretation, not a verified quotation, and `(1−ρ) − δ_LDC = Θ(1/log q)` (→ `ln 2 / log q` at `ρ=1/2`;
see `notes/verify_plan.py`).  The lower edge `J(δ_min)` is the classical
Johnson floor formalized here, and it remains the best proven lower bound
**for the smooth-domain plain Reed–Solomon codes of the prize**.  Curve-
decoding ([GG25], [Goyal–Guruswami–Sun–Wootters, arXiv:2607.08516]) raises
the floor above Johnson only for *subspace-design* codes (folded RS,
multiplicity codes) and *random* ensembles (random-evaluation RS, random
linear/LDPC) — **not** for smooth-domain plain RS, whose sub-capacity
behaviour is exactly the open problem.  See `Proxigap.CurveDecoding` for the
curve-decoding definitions and the ℓ=1-recovers-lines sanity check.
-/
import Proxigap.Johnson
import Proxigap.Code

namespace Proxigap

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-- **MDS agreement bound.**  Two distinct Reed–Solomon codewords of
degree `< k` agree on at most `k − 1` evaluation points. -/
theorem RSCode_agreement_le (L : Finset F) (k : ℕ)
    (c c' : ↥L → F) (hc : c ∈ RSCode F L k) (hc' : c' ∈ RSCode F L k) (hne : c ≠ c') :
    (univ.filter fun x : ↥L => c x = c' x).card ≤ k - 1 := by
  classical
  obtain ⟨p, hpdeg, hp⟩ := hc
  obtain ⟨p', hp'deg, hp'⟩ := hc'
  have hpp : p ≠ p' := fun h => hne (funext fun x => by rw [hp x, h, ← hp' x])
  set q : Polynomial F := p - p' with hq
  have hq0 : q ≠ 0 := sub_ne_zero.mpr hpp
  have hqd : q.degree < (k : WithBot ℕ) :=
    lt_of_le_of_lt (degree_sub_le p p') (max_lt hpdeg hp'deg)
  have hqnd : q.natDegree < k := (natDegree_lt_iff_degree_lt hq0).mpr hqd
  have hroot : ∀ x : ↥L, c x = c' x → q.eval (x : F) = 0 := by
    intro x hx
    rw [hq, eval_sub, ← hp x, ← hp' x, hx, sub_self]
  calc (univ.filter fun x : ↥L => c x = c' x).card
      ≤ q.roots.toFinset.card :=
        Finset.card_le_card_of_injOn (fun x => (x : F))
          (fun x hx => Multiset.mem_toFinset.mpr
            (mem_roots'.mpr ⟨hq0, hroot x (Finset.mem_filter.mp hx).2⟩))
          (fun x _ y _ hxy => Subtype.ext hxy)
    _ ≤ q.natDegree := le_trans (Multiset.toFinset_card_le _) (card_roots' q)
    _ ≤ k - 1 := by omega

/-- **MDS distance.**  Distinct Reed–Solomon codewords are at relative
distance `≥ 1 − (k−1)/n = (n−k+1)/n`. -/
theorem RSCode_relDist_ge (L : Finset F) (k : ℕ) (hL : 0 < L.card)
    (c c' : ↥L → F) (hc : c ∈ RSCode F L k) (hc' : c' ∈ RSCode F L k) (hne : c ≠ c') :
    1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist c c' := by
  have hcard : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hn : 0 < Fintype.card ↥L := by rw [hcard]; exact hL
  have h := le_relDist_of_agree_le (f := c) (g := c') hn
    (RSCode_agreement_le L k c c' hc hc' hne)
  rwa [hcard] at h

/-- **The Johnson lower envelope for Reed–Solomon codes.**  For any
Reed–Solomon code `RS[F, L, k]` (`1 ≤ k ≤ n = |L|`) and any received word,
at any radius `δ ∈ [0,1]` below the Johnson radius — expressed sqrt-free as
`(k−1)/n < (1−δ)²` — the list size obeys

    `|Λ| · ((1−δ)² − (k−1)/n) ≤ (1 − (k−1)/n) − δ`,

hence `|Λ| ≤ ((1−(k−1)/n) − δ)/((1−δ)² − (k−1)/n)`, a constant independent
of `n` (it is `≤ 1/((1−δ)² − ρ)`).  So below Johnson every list is small —
the rigorous lower bracket `δ* ≥ J(δ_min)`. -/
theorem johnson_RS_listBound [Fintype F] (L : Finset F) (k : ℕ)
    (hk1 : 1 ≤ k) (hkL : k ≤ L.card)
    (f : ↥L → F) (δ : ℚ) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1)
    (hJ : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < (1 - δ) ^ 2) :
    (listSize (RSCode F L k) δ f : ℚ)
        * ((1 - δ) ^ 2 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ))
      ≤ (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) - δ := by
  classical
  have hL : 0 < L.card := lt_of_lt_of_le hk1 hkL
  have hcard : Fintype.card ↥L = L.card := Fintype.card_coe L
  have hn : 0 < Fintype.card ↥L := by rw [hcard]; exact hL
  set dm : ℚ := 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) with hdm
  -- the list as a finite set / finset
  set Sset : Set (↥L → F) := {c | c ∈ RSCode F L k ∧ relDist f c ≤ δ} with hSset
  have hfin : Sset.Finite := Set.toFinite _
  set S : Finset (↥L → F) := hfin.toFinset with hSdef
  have hmemS : ∀ c, c ∈ S ↔ c ∈ RSCode F L k ∧ relDist f c ≤ δ := by
    intro c; rw [hSdef, hfin.mem_toFinset, hSset, Set.mem_setOf_eq]
  -- Johnson hypotheses
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hL
  have hsq_le : (1 - δ) ^ 2 ≤ 1 - δ := by nlinarith [mul_nonneg hδ0 (by linarith : (0:ℚ) ≤ 1 - δ)]
  have hlt : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) < 1 - δ := lt_of_lt_of_le hJ hsq_le
  have hδdm : δ ≤ dm := by rw [hdm]; linarith
  have hdm1 : dm ≤ 1 := by
    rw [hdm]; have : (0:ℚ) ≤ ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by positivity
    linarith
  have hJ' : 1 - dm < (1 - δ) ^ 2 := by rw [hdm]; simpa using hJ
  have hcore := johnson_listBound f S δ dm hn hδ0 hδdm hdm1
    (fun c hc => ((hmemS c).mp hc).2)
    (fun c hc c' hc' hne =>
      RSCode_relDist_ge L k hL c c' ((hmemS c).mp hc).1 ((hmemS c').mp hc').1 hne)
    hJ'
  -- rewrite S.card = listSize and 1 - dm = (k-1)/n
  have hlistcard : (listSize (RSCode F L k) δ f : ℚ) = (S.card : ℚ) := by
    rw [listSize, hSdef]
    norm_cast
    exact Set.ncard_eq_toFinset_card Sset hfin
  rw [hlistcard]
  have h1dm : 1 - dm = ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by rw [hdm]; ring
  rw [h1dm] at hcore
  exact hcore

end Proxigap
