/-
Proxigap: a square matrix whose kernel is at most one-dimensional has a
nonzero adjugate.

This is the linear-algebra step the [BCIKS20] section 4.3 argument needs and
mathlib does not have: "corank ≤ 1 ⟹ some `(n−1)×(n−1)` minor is nonzero".
Mathlib has the easy direction (`Matrix.exists_mulVec_eq_zero_iff`: a square
matrix over a domain is singular iff it kills a nonzero vector) but nothing
relating *rank* to *minors*.

Why it is wanted.  When `det M = 0`, `Matrix.mul_adjugate` says every column
of `adjugate M` lies in `ker M`, and the entries of the adjugate are
`(n−1)×(n−1)` determinants — so they inherit any degree bound the entries of
`M` carry.  That is how one produces a kernel vector *with controlled
degrees*.  The construction is worthless unless the adjugate is nonzero,
which is what this file supplies.

The proof is the standard hyperplane argument, kept free of submatrix
bookkeeping: pick `j₀` with `v j₀ ≠ 0` for a kernel vector `v`; the coordinate
hyperplane `S = {c | c j₀ = 0}` then meets `ker M` trivially, so `M` maps `S`
isomorphically onto a hyperplane `W`; take a functional `φ` vanishing on `W`
and a coordinate `i₀` where `φ` is nonzero; then `M` with row `i₀` replaced by
`e_{j₀}` is nonsingular, and that determinant *is* an entry of the adjugate
(`Matrix.adjugate_apply`).
-/
import Proxigap.Basic
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Proxigap

open Matrix

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {K : Type*} [Field K]

set_option maxRecDepth 8000 in
/-- **Corank ≤ 1 forces a nonzero adjugate.**  If every kernel vector of the
square matrix `M` is a scalar multiple of one fixed nonzero kernel vector,
then `adjugate M ≠ 0` — i.e. some `(n−1)×(n−1)` minor of `M` is nonzero.

The hypothesis is phrased as "any two kernel vectors are proportional, given
one of them is nonzero", which is exactly what Berlekamp–Welch
cross-multiplication supplies. -/
theorem adjugate_ne_zero_of_ker_le_one [Nonempty ι] (M : Matrix ι ι K)
    (hone : ∀ v w : ι → K, v ≠ 0 → M *ᵥ v = 0 → M *ᵥ w = 0 → ∃ a : K, w = a • v) :
    M.adjugate ≠ 0 := by
  classical
  by_cases hdet : M.det = 0
  · -- singular: corank is exactly one, and the hyperplane argument applies
    obtain ⟨v, hv0, hMv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
    obtain ⟨j₀, hj₀⟩ : ∃ j, v j ≠ 0 := by
      by_contra hc
      refine hv0 (funext fun j => ?_)
      simpa using not_not.mp fun h => hc ⟨j, by simpa using h⟩
    -- the coordinate hyperplane meets the kernel trivially
    have hS : ∀ c : ι → K, M *ᵥ c = 0 → c j₀ = 0 → c = 0 := by
      intro c hc hcj
      obtain ⟨a, rfl⟩ := hone v c hv0 hMv hc
      have hz : a * v j₀ = 0 := by simpa using hcj
      rcases mul_eq_zero.mp hz with h | h
      · rw [h, zero_smul]
      · exact absurd h hj₀
    set S : Submodule K (ι → K) :=
      LinearMap.ker (LinearMap.proj j₀ : (ι → K) →ₗ[K] K) with hSdef
    have hmemS : ∀ c : ι → K, c ∈ S ↔ c j₀ = 0 := fun _ => Iff.rfl
    have hPsurj : Function.Surjective (LinearMap.proj j₀ : (ι → K) →ₗ[K] K) := fun a =>
      ⟨Pi.single j₀ a, by simp⟩
    have hdimpi : Module.finrank K (ι → K) = Fintype.card ι :=
      Module.finrank_fintype_fun_eq_card K
    have hSfr : Module.finrank K S + 1 = Fintype.card ι := by
      have h := LinearMap.finrank_range_add_finrank_ker
        (LinearMap.proj j₀ : (ι → K) →ₗ[K] K)
      rw [LinearMap.range_eq_top.mpr hPsurj, hdimpi] at h
      simpa [hSdef, add_comm, Module.finrank_self] using h
    set g : S →ₗ[K] (ι → K) := M.mulVecLin.domRestrict S with hgdef
    have hgapply : ∀ c : S, g c = M *ᵥ (c : ι → K) := fun c => rfl
    have hginj : Function.Injective g := by
      rw [← LinearMap.ker_eq_bot]
      refine (Submodule.eq_bot_iff _).mpr fun c hc => ?_
      have h1 : M *ᵥ (c : ι → K) = 0 := by
        rw [← hgapply c]; exact LinearMap.mem_ker.mp hc
      exact Subtype.ext (hS (c : ι → K) h1 ((hmemS _).mp c.2))
    set W : Submodule K (ι → K) := LinearMap.range g with hWdef
    have hWfr : Module.finrank K W + 1 = Fintype.card ι := by
      have h := LinearMap.finrank_range_add_finrank_ker g
      rw [LinearMap.ker_eq_bot.mpr hginj] at h
      simp only [finrank_bot, add_zero] at h
      rw [hWdef, h]
      exact hSfr
    have hcard1 : 1 ≤ Fintype.card ι := Fintype.card_pos
    have hWlt : W < ⊤ := by
      refine Submodule.lt_top_of_finrank_lt_finrank ?_
      rw [hdimpi]
      omega
    -- some coordinate vector escapes the hyperplane `W`
    obtain ⟨i₀, hi₀⟩ : ∃ i, (Pi.single i (1 : K)) ∉ W := by
      by_contra hc
      push Not at hc
      have htop : W = ⊤ := by
        refine eq_top_iff.mpr fun x _ => ?_
        have hx : x = ∑ i, Pi.single i (x i) := (Finset.univ_sum_single x).symm
        rw [hx]
        refine Submodule.sum_mem _ fun i _ => ?_
        have hsm : (Pi.single i (x i) : ι → K) = (x i) • Pi.single i (1 : K) := by
          funext j; by_cases h : i = j <;> simp [h]
        rw [hsm]
        exact Submodule.smul_mem _ _ (hc i)
      exact absurd htop (ne_of_lt hWlt)
    -- the row-replaced matrix is nonsingular
    have hdet2 : (M.updateRow i₀ (Pi.single j₀ (1 : K))).det ≠ 0 := by
      intro hd
      obtain ⟨c, hc0, hcv⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hd
      have hcj : c j₀ = 0 := by
        have h := congrFun hcv i₀
        simpa [Matrix.mulVec, Matrix.updateRow_self, single_dotProduct] using h
      have hrows : ∀ r, r ≠ i₀ → (M *ᵥ c) r = 0 := by
        intro r hr
        have h := congrFun hcv r
        simpa [Matrix.mulVec, Matrix.updateRow_ne hr] using h
      set t : K := (M *ᵥ c) i₀ with htdef
      have hsingle : M *ᵥ c = t • (Pi.single i₀ (1 : K)) := by
        funext r
        by_cases h : r = i₀
        · subst h; simp [htdef]
        · rw [hrows r h]; simp [h]
      have hmem : M *ᵥ c ∈ W := ⟨⟨c, (hmemS c).mpr hcj⟩, rfl⟩
      have hi0 : t = 0 := by
        by_contra ht
        refine hi₀ ?_
        have hinv : (Pi.single i₀ (1 : K)) = t⁻¹ • (M *ᵥ c) := by
          rw [hsingle, smul_smul, inv_mul_cancel₀ ht, one_smul]
        rw [hinv]
        exact Submodule.smul_mem _ _ hmem
      have hzero : M *ᵥ c = 0 := by rw [hsingle, hi0, zero_smul]
      exact hc0 (hS c hzero hcj)
    intro h0
    refine hdet2 ?_
    rw [← Matrix.adjugate_apply M j₀ i₀, h0]
    rfl
  · -- nonsingular: the adjugate is a two-sided inverse up to `det`
    intro h0
    have h := M.adjugate_mul
    rw [h0, Matrix.zero_mul] at h
    have h2 := congrFun (congrFun h (Classical.arbitrary ι)) (Classical.arbitrary ι)
    simp only [Matrix.zero_apply, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul,
      mul_one] at h2
    exact hdet h2.symm

end Proxigap
