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
used.  Standard axioms only.  Isolated module (imports `Rigidity` +
`PowerSumRigidity`), not root-wired.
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

/-- **`E_w` is injective on `m`-subsets when `m ≤ w`: `Λ_max ≤ 1`.**  For a domain
`D ⊆ 𝔽`, retained power-sum count `w ≥ m`, and `1,…,m` invertible in `𝔽`, the
fiber of `E_w` over any `z` contains at most one `m`-subset.  (`m` power sums pin
`m` points — `Proxigap.psum_determines_multiset` applied to `↥M`, `↥M'`.) -/
theorem card_fiber_le_one {D : Finset F} {m w : ℕ} (hmw : m ≤ w)
    (hchar : ∀ k : ℕ, 1 ≤ k → k ≤ m → (k : F) ≠ 0) (z : Fin w → F) :
    (Rigidity.fiber D m w z).card ≤ 1 := by
  classical
  rw [Finset.card_le_one]
  intro M hM M' hM'
  simp only [Rigidity.fiber, mem_filter, Finset.mem_powersetCard] at hM hM'
  obtain ⟨⟨_, hMcard⟩, hMz⟩ := hM
  obtain ⟨⟨_, hM'card⟩, hM'z⟩ := hM'
  -- power sums of M and M' agree up to order m (both read off z via E_w)
  have hpow : ∀ k : ℕ, 1 ≤ k → k ≤ m →
      (∑ x : ↥M, ((x : F)) ^ k) = ∑ x : ↥M', ((x : F)) ^ k := by
    intro k hk1 hkm
    have hjw : k - 1 < w := by omega
    have eM : ∑ a ∈ M, a ^ k = z ⟨k - 1, hjw⟩ := by
      have hval := congrFun hMz ⟨k - 1, hjw⟩
      simp only [Rigidity.Ew] at hval
      rw [← hval]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      congr 1; omega
    have eM' : ∑ a ∈ M', a ^ k = z ⟨k - 1, hjw⟩ := by
      have hval := congrFun hM'z ⟨k - 1, hjw⟩
      simp only [Rigidity.Ew] at hval
      rw [← hval]
      refine Finset.sum_congr rfl (fun a _ => ?_)
      congr 1; omega
    rw [Finset.sum_coe_sort M (fun a => a ^ k), Finset.sum_coe_sort M' (fun a => a ^ k),
      eM, eM']
  -- rigidity: the two subsets have equal underlying multisets, hence are equal
  have key := psum_determines_multiset (σa := ↥M) (σb := ↥M') (w := m)
    (by rw [Fintype.card_coe]; exact hMcard) (by rw [Fintype.card_coe]; exact hM'card)
    (fun x => (x : F)) (fun x => (x : F)) hchar hpow
  rw [map_coe_univ_val M, map_coe_univ_val M'] at key
  exact Finset.val_injective key

end Proxigap
