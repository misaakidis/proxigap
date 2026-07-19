/-
Proxigap: the `m ≤ w` injective regime of the `E_w` max-fiber — `Λ_max = 1`.

`notes/core_object.md` frames the list face as the max-fiber problem for the
truncated power-sum map `E_w` on `m`-subsets of `μ_{2^v}`; `coding_reframe.md`
notes the MDS/injective regime "`m ≤ w ⇒ Λ_max = 1`".  This module machine-checks
it on the canonical `Rigidity.fiber` object: when the number of retained power
sums `w` is at least the subset size `m` (and `1,…,m` are invertible), the fiber
of `E_w` over any `z` has at most one element — `m` power sums determine `m`
points, so no two distinct `m`-subsets share their first `w ≥ m` power sums.

It is the direct application of the general-`w` rigidity
(`Proxigap.psum_determines_multiset`, two index types) to the two subsets
`M, M' ↪ 𝔽` via the coercions `↥M → 𝔽`, `↥M' → 𝔽` — no ordering of the field is
used.  Standard axioms only.  Narrow-import module (`Rigidity` +
`PowerSumRigidity`); **root-wired** via `Proxigap.lean` (line 34).  (The header
previously said "not root-wired"; that was stale.)
-/
import Proxigap.Rigidity
import Proxigap.PowerSumRigidity

set_option linter.unusedSectionVars false

namespace Proxigap

open Finset

variable {F : Type*} [Field F] [DecidableEq F]

/-- The coercion `↥S → 𝔽` recovers the underlying multiset `S.val`. -/
theorem map_coe_univ_val (S : Finset F) :
    Multiset.map (fun x : ↥S => (x : F)) (univ : Finset ↥S).val = S.val := by
  rw [Finset.univ_eq_attach]
  have h := congrArg Finset.val (Finset.attach_map_val (s := S))
  rw [Finset.map_val] at h
  exact h

/-- **`E_w` is injective on `m`-subsets when `m ≤ w`.**  For `m`-subsets `M, M'`
of `𝔽` with `m ≤ w` and `1,…,m` invertible, equal power-sum feature vectors
`E_w(M) = E_w(M')` force `M = M'` — `m` power sums pin `m` points
(`Proxigap.psum_determines_multiset` applied to `↥M`, `↥M'`; no ordering of `𝔽`). -/
theorem Ew_eq_imp_eq {m w : ℕ} (hmw : m ≤ w)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ m → (k : F) ≠ 0)
    {M M' : Finset F} (hMcard : M.card = m) (hM'card : M'.card = m)
    (h : Rigidity.Ew w M = Rigidity.Ew w M') : M = M' := by
  classical
  have hpow : ∀ k : ℕ, 1 ≤ k → k ≤ m →
      (∑ x : ↥M, ((x : F)) ^ k) = ∑ x : ↥M', ((x : F)) ^ k := by
    intro k hk1 hkm
    have hjw : k - 1 < w := by omega
    have eM : (∑ x : ↥M, ((x : F)) ^ k) = Rigidity.Ew w M ⟨k - 1, hjw⟩ := by
      rw [Finset.sum_coe_sort M (fun a => a ^ k)]
      simp only [Rigidity.Ew]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      congr 1; omega
    have eM' : (∑ x : ↥M', ((x : F)) ^ k) = Rigidity.Ew w M' ⟨k - 1, hjw⟩ := by
      rw [Finset.sum_coe_sort M' (fun a => a ^ k)]
      simp only [Rigidity.Ew]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      congr 1; omega
    rw [eM, eM', h]
  have key := psum_determines_multiset (σa := ↥M) (σb := ↥M') (w := m)
    (by rw [Fintype.card_coe]; exact hMcard) (by rw [Fintype.card_coe]; exact hM'card)
    (fun x => (x : F)) (fun x => (x : F)) hchar hpow
  rw [map_coe_univ_val M, map_coe_univ_val M'] at key
  exact Finset.val_injective key

/-- **`Λ_max = 1` for `m ≤ w`.**  The fiber of `E_w` over any `z` among the
`m`-subsets of `D` contains at most one element (the MDS/injective regime
`m ≤ w ⇒ Λ_max = 1` of `core_object.md`/`coding_reframe.md`). -/
theorem card_fiber_le_one {D : Finset F} {m w : ℕ} (hmw : m ≤ w)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ m → (k : F) ≠ 0) (z : Fin w → F) :
    (Rigidity.fiber D m w z).card ≤ 1 := by
  classical
  rw [Finset.card_le_one]
  intro M hM M' hM'
  simp only [Rigidity.fiber, mem_filter, Finset.mem_powersetCard] at hM hM'
  exact Ew_eq_imp_eq hmw hchar hM.1.2 hM'.1.2 (hM.2.trans hM'.2.symm)

/-- **Base-case `R_w` control: the second moment is diagonal-exact for `m ≤ w`.**
The fiber-collision count (`= Σ_z X_z² = R_w`) of `E_w` on the `m`-subsets of `D`
equals the number of `m`-subsets — i.e. the only collisions are the diagonal
`(M, M)`, no accidental off-diagonal.  This is the exact base value the geometric
`R_w = C(s,w)(w!)² + lower` asymptotics must reduce to, machine-checked. -/
theorem collisions_eq_diagonal {D : Finset F} {m w : ℕ} (hmw : m ≤ w)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ m → (k : F) ≠ 0) :
    (((D.powersetCard m) ×ˢ (D.powersetCard m)).filter
        (fun p => Rigidity.Ew w p.1 = Rigidity.Ew w p.2)).card
      = (D.powersetCard m).card := by
  classical
  have hset : ((D.powersetCard m) ×ˢ (D.powersetCard m)).filter
        (fun p => Rigidity.Ew w p.1 = Rigidity.Ew w p.2)
      = (D.powersetCard m).diag := by
    ext ⟨M, M'⟩
    simp only [mem_filter, mem_product, Finset.mem_diag]
    constructor
    · rintro ⟨⟨hM, hM'⟩, hE⟩
      exact ⟨hM, Ew_eq_imp_eq hmw hchar (Finset.mem_powersetCard.mp hM).2
        (Finset.mem_powersetCard.mp hM').2 hE⟩
    · rintro ⟨hM, rfl⟩
      exact ⟨⟨hM, hM⟩, rfl⟩
  rw [hset, Finset.diag_card]

/-- **The fiber second moment is the collision count: `Σ_z X_z² = R_w`.**  For any
domain and any `w`, the number of ordered `m`-subset pairs with equal `E_w`
feature (`= R_w`, the moment-curve energy) equals the sum of squared fiber sizes
`Σ_z |E_w^{-1}(z)|²` over the image.  The exact "second-moment = energy" identity
the two-fluid law splits; `collisions_eq_diagonal` is its `m ≤ w` base value. -/
theorem fiber_sq_sum_eq_collisions {D : Finset F} {m w : ℕ} :
    (((D.powersetCard m) ×ˢ (D.powersetCard m)).filter
        (fun p => Rigidity.Ew w p.1 = Rigidity.Ew w p.2)).card
      = ∑ z ∈ (D.powersetCard m).image (Rigidity.Ew w),
          (Rigidity.fiber D m w z).card ^ 2 := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise
    (f := fun p => Rigidity.Ew w p.1) (t := (D.powersetCard m).image (Rigidity.Ew w))
    (fun p hp => Finset.mem_image.mpr ⟨p.1, (mem_product.mp (mem_filter.mp hp).1).1, rfl⟩)]
  refine Finset.sum_congr rfl (fun z _ => ?_)
  rw [sq, ← Finset.card_product]
  congr 1
  ext ⟨M, M'⟩
  simp only [mem_filter, mem_product, Rigidity.fiber]
  constructor
  · rintro ⟨⟨⟨hM, hM'⟩, hEq⟩, hz⟩
    exact ⟨⟨hM, hz⟩, hM', hEq ▸ hz⟩
  · rintro ⟨⟨hM, hMz⟩, hM', hM'z⟩
    exact ⟨⟨⟨hM, hM'⟩, hMz.trans hM'z.symm⟩, hMz⟩

/-- The **elementary-symmetric** feature map `E_w^{esym}(M) = (e₁(M),…,e_w(M))`,
the coordinate change of `Rigidity.Ew` (power sums) via Newton–Girard. -/
noncomputable def Esym (w : ℕ) (M : Finset F) : Fin w → F :=
  fun j => M.val.esymm ((j : ℕ) + 1)

/-- **Newton–Girard fiber refinement (char-dependent half).**  When `1,…,w` are
invertible, equal power-sum feature `E_w(M) = E_w(M')` forces equal
elementary-symmetric feature `Esym(M) = Esym(M')`.  So the `E_w`-fiber partition
refines the `Esym`-fiber partition; with the unconditional converse (elementary
symmetric ⟹ power sums, standard Newton) the two feature maps have **coinciding
fibers** — i.e. `Λ_max` is the same whether the list face is read through power
sums or elementary symmetrics, validating `core_object.md`'s use of power sums.
No cardinality hypothesis: holds for subsets of any size. -/
theorem Esym_eq_of_Ew_eq {w : ℕ} (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    {M M' : Finset F} (h : Rigidity.Ew w M = Rigidity.Ew w M') : Esym w M = Esym w M' := by
  classical
  have hpow : ∀ k : ℕ, 1 ≤ k → k ≤ w →
      (∑ x : ↥M, ((x : F)) ^ k) = ∑ x : ↥M', ((x : F)) ^ k := by
    intro k hk1 hkw
    have hjw : k - 1 < w := by omega
    have eM : (∑ x : ↥M, ((x : F)) ^ k) = Rigidity.Ew w M ⟨k - 1, hjw⟩ := by
      rw [Finset.sum_coe_sort M (fun a => a ^ k)]
      simp only [Rigidity.Ew]
      refine Finset.sum_congr rfl (fun a _ => ?_); congr 1; omega
    have eM' : (∑ x : ↥M', ((x : F)) ^ k) = Rigidity.Ew w M' ⟨k - 1, hjw⟩ := by
      rw [Finset.sum_coe_sort M' (fun a => a ^ k)]
      simp only [Rigidity.Ew]
      refine Finset.sum_congr rfl (fun a _ => ?_); congr 1; omega
    rw [eM, eM', h]
  have hesym := esymm_eq_of_psum_eq_le (fun x : ↥M => (x : F)) (fun x : ↥M' => (x : F))
    hchar hpow
  funext j
  have hj1 : (j : ℕ) + 1 ≤ w := j.isLt
  have hval := hesym ((j : ℕ) + 1) hj1
  rw [map_coe_univ_val M, map_coe_univ_val M'] at hval
  simpa only [Esym] using hval

/-- **Collision separation (the L1 foundation of the interior-band route).**  Two
*distinct* `m`-subsets with equal `E_w` feature are **far apart**: they differ in
more than `w` positions, `|M ∖ M'| ≥ w + 1` (so `|M △ M'| ≥ 2(w+1) > 2w`).  Because
if `|M∖M'| = |M'∖M| = j ≤ w`, the `j`-sets `A = M∖M'`, `B = M'∖M` share their first
`j ≤ w` power sums (the common part `M∩M'` cancels), so `j` power sums pin `j`
points (`psum_determines_multiset`) forcing `A = B`; but `A, B` are disjoint, so
`A = ∅` and `M = M'`.  This is what makes the interior second-moment route dodge
`√q`: colliding pairs are separated, so each collision is a polynomial
root-counting constraint, never a character sum (`objects.md` L1). -/
theorem collision_separation {m w : ℕ}
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ w → (k : F) ≠ 0)
    {M M' : Finset F} (hMcard : M.card = m) (hM'card : M'.card = m)
    (hne : M ≠ M') (h : Rigidity.Ew w M = Rigidity.Ew w M') :
    w + 1 ≤ (M \ M').card := by
  classical
  by_contra hlt
  have hjw : (M \ M').card ≤ w := by omega
  have hcardeq : M.card = M'.card := by rw [hMcard, hM'card]
  have hBj : (M' \ M).card = (M \ M').card := (Finset.card_sdiff_comm hcardeq).symm
  -- disjointness of the two difference sets
  have hdisj : Disjoint (M \ M') (M' \ M) := by
    rw [Finset.disjoint_left]
    intro a ha hb
    rw [Finset.mem_sdiff] at ha hb
    exact ha.2 hb.1
  -- shared power sums up to order j = |M∖M'|
  have hpow : ∀ i : ℕ, 1 ≤ i → i ≤ (M \ M').card →
      (∑ x : ↥(M \ M'), ((x : F)) ^ i) = ∑ x : ↥(M' \ M), ((x : F)) ^ i := by
    intro i hi1 hij
    have hiw : i - 1 < w := by omega
    have hMi : (∑ a ∈ M, a ^ i) = ∑ a ∈ M', a ^ i := by
      have hval := congrFun h ⟨i - 1, hiw⟩
      simp only [Rigidity.Ew] at hval
      rwa [show i - 1 + 1 = i from by omega] at hval
    have hsM : (∑ a ∈ M, a ^ i) = (∑ a ∈ M \ M', a ^ i) + ∑ a ∈ M ∩ M', a ^ i := by
      rw [← Finset.sum_union (Finset.disjoint_sdiff_inter M M'), Finset.sdiff_union_inter]
    have hsM' : (∑ a ∈ M', a ^ i) = (∑ a ∈ M' \ M, a ^ i) + ∑ a ∈ M ∩ M', a ^ i := by
      rw [Finset.inter_comm M M', ← Finset.sum_union (Finset.disjoint_sdiff_inter M' M),
        Finset.sdiff_union_inter]
    rw [Finset.sum_coe_sort (M \ M') (fun a => a ^ i),
      Finset.sum_coe_sort (M' \ M) (fun a => a ^ i)]
    rw [hsM, hsM'] at hMi
    exact add_right_cancel hMi
  -- rigidity forces the two difference sets equal
  have key := psum_determines_multiset (σa := ↥(M \ M')) (σb := ↥(M' \ M))
    (w := (M \ M').card) (by rw [Fintype.card_coe]) (by rw [Fintype.card_coe]; exact hBj)
    (fun x => (x : F)) (fun x => (x : F))
    (fun k hk1 hkj => hchar k hk1 (hkj.trans hjw)) hpow
  rw [map_coe_univ_val (M \ M'), map_coe_univ_val (M' \ M)] at key
  have hAB : M \ M' = M' \ M := Finset.val_injective key
  -- disjoint + equal ⟹ empty ⟹ M ⊆ M' ⟹ M = M', contradiction
  have hself : Disjoint (M \ M') (M \ M') := hAB.symm ▸ hdisj
  have hAempty : M \ M' = ∅ := by simpa using disjoint_self.mp hself
  exact hne (Finset.eq_of_subset_of_card_le (Finset.sdiff_eq_empty_iff_subset.mp hAempty)
    (by rw [hMcard, hM'card]))

end Proxigap
