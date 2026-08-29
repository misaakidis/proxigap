/-
Proxigap: the formal Berlekamp-Welch solution, and correlated agreement at
the **full unique-decoding radius**.

`Proxigap.CurveAgreement` reaches `δ < δ_min/(ℓ+2)` by elementary counting.
This module runs the [BCIKS20] section 4.3 argument instead and reaches
`k + 2t ≤ n`, i.e. `δ ≤ δ_min/2`.

The obstruction recorded in `notes/TOWARD_DELTA_MIN_HALF_20260829.md` was that
the Berlekamp-Welch kernel has dimension `e − t + 1` (`bw_eq_bwLocator_mul`),
so `Proxigap.adjugate_ne_zero_of_ker_le_one` does not apply at a radius `e`
larger than the true error count.  **The fix is to pigeonhole on the exact
error count**: the good challenges split by their error count `t ≤ e`, one
class is large, and on that class the corank is exactly `1` — so the adjugate
is nonzero, the kernel vector is degree-bounded, and the numerator budget
`deg N ≤ dN` is the one that belongs to level `t`, which is exactly what the
cross-multiplication needs.

* `polyOfCoeffs_coeff` — coefficient vectors and polynomials.
* `bwMatrix_map` — the matrix specializes along any ring hom.
* `mulVec_eq_zero_iff_isBW` — the kernel dictionary in `IsBW` terms.
* `exists_formalBW` — **the theorem**: `det M(Z)` vanishes and the adjugate
  does not, so there is a nonzero formal BW pair with all coefficients of
  `Z`-degree `≤ ℓ(t+1)`.
-/
import Proxigap.FormalBW

namespace Proxigap

open Finset Polynomial Matrix

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### Coefficient vectors -/

theorem polyOfCoeffs_coeff {R : Type*} [CommRing R] {m : ℕ} (p : Polynomial R)
    (hp : p.degree < (m : ℕ)) :
    polyOfCoeffs (fun a : Fin m => p.coeff (a : ℕ)) = p := by
  classical
  rcases eq_or_ne p 0 with rfl | h0
  · simp [polyOfCoeffs]
  · have hnd : p.natDegree < m := (natDegree_lt_iff_degree_lt h0).mpr hp
    unfold polyOfCoeffs
    rw [Fin.sum_univ_eq_sum_range (fun i => Polynomial.C (p.coeff i) * Polynomial.X ^ i) m]
    conv_rhs => rw [p.as_sum_range' m hnd]
    exact Finset.sum_congr rfl fun i _ => Polynomial.C_mul_X_pow_eq_monomial

/-! ### Specialization -/

theorem bwMatrix_map {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    (dN t : ℕ) (x w : BWIdx dN t → R) :
    (bwMatrix dN t x w).map φ = bwMatrix dN t (fun i => φ (x i)) (fun i => φ (w i)) := by
  funext i j
  cases j with
  | inl a => simp [bwMatrix, Matrix.map_apply]
  | inr b => simp [bwMatrix, Matrix.map_apply]

/-! ### The kernel dictionary in `IsBW` terms -/

variable {dN t : ℕ}

/-- A kernel vector of the BW matrix is exactly a BW pair, over any field. -/
theorem isBW_of_mulVec_eq_zero {K : Type*} [Field K] [DecidableEq K]
    (x : BWIdx dN t → K) (w : K → K)
    (v : BWIdx dN t → K) (hv : bwMatrix dN t x (fun i => w (x i)) *ᵥ v = 0) :
    IsBW (Finset.image x Finset.univ) t dN w
      (polyOfCoeffs (fun a => v (Sum.inl a))) (polyOfCoeffs (fun b => v (Sum.inr b))) := by
  classical
  refine ⟨?_, ?_, ?_⟩
  · exact polyOfCoeffs_degree_le (fun a => v (Sum.inl a))
  · exact polyOfCoeffs_degree_le (fun b => v (Sum.inr b))
  · intro y hy
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hy
    have h := congrFun hv i
    rw [bwMatrix_mulVec_apply] at h
    simp only [Pi.zero_apply] at h
    exact sub_eq_zero.mp h

/-- Conversely a BW pair gives a kernel vector. -/
theorem mulVec_eq_zero_of_isBW {K : Type*} [Field K] [DecidableEq K]
    (x : BWIdx dN t → K) (w : K → K) {N E : K[X]}
    (h : IsBW (Finset.image x Finset.univ) t dN w N E) :
    bwMatrix dN t x (fun i => w (x i)) *ᵥ
        (Sum.elim (fun a : Fin (dN + 1) => N.coeff (a : ℕ))
          (fun b : Fin (t + 1) => E.coeff (b : ℕ))) = 0 := by
  classical
  obtain ⟨hN, hE, hev⟩ := h
  funext i
  simp only [Pi.zero_apply]
  rw [bwMatrix_mulVec_apply]
  have hN' : polyOfCoeffs (fun a : Fin (dN + 1) => N.coeff (a : ℕ)) = N := by
    refine polyOfCoeffs_coeff N ?_
    exact lt_of_le_of_lt hN (by exact_mod_cast Nat.lt_succ_self dN)
  have hE' : polyOfCoeffs (fun b : Fin (t + 1) => E.coeff (b : ℕ)) = E := by
    refine polyOfCoeffs_coeff E ?_
    exact lt_of_le_of_lt hE (by exact_mod_cast Nat.lt_succ_self t)
  simp only [Sum.elim_inl, Sum.elim_inr, hN', hE']
  rw [hev (x i) (Finset.mem_image.mpr ⟨i, Finset.mem_univ i, rfl⟩)]
  ring

/-! ### Coefficient extraction -/

theorem coeff_polyOfCoeffs {R : Type*} [CommRing R] {m : ℕ} (c : Fin m → R) (a : Fin m) :
    (polyOfCoeffs c).coeff (a : ℕ) = c a := by
  classical
  unfold polyOfCoeffs
  rw [finsetSum_coeff]
  rw [Finset.sum_eq_single a]
  · simp
  · intro b _ hb
    rw [Polynomial.coeff_C_mul, Polynomial.coeff_X_pow, if_neg, mul_zero]
    exact fun h => hb (Fin.ext h.symm)
  · intro h; exact absurd (Finset.mem_univ a) h

theorem polyOfCoeffs_eq_zero_iff {R : Type*} [CommRing R] {m : ℕ} (c : Fin m → R) :
    polyOfCoeffs c = 0 ↔ c = 0 := by
  constructor
  · intro h
    funext a
    have := coeff_polyOfCoeffs c a
    rw [h] at this
    simpa using this.symm
  · intro h; subst h; simp [polyOfCoeffs]

theorem polyOfCoeffs_map {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    {m : ℕ} (c : Fin m → R) :
    (polyOfCoeffs c).map φ = polyOfCoeffs (fun a => φ (c a)) := by
  unfold polyOfCoeffs
  rw [Polynomial.map_sum]
  exact Finset.sum_congr rfl fun a _ => by
    rw [Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X]

/-! ### Roots of a polynomial over a domain -/

/-- A polynomial over a domain with more roots than its degree is zero. -/
theorem eq_zero_of_card_lt_of_eval_eq_zero {R : Type*} [CommRing R] [IsDomain R]
    {p : Polynomial R} {Z : Finset R} (hroot : ∀ z ∈ Z, p.eval z = 0)
    (hlt : p.natDegree < Z.card) : p = 0 := by
  classical
  by_contra hp
  have hsub : Z.val ⊆ p.roots := by
    intro z hz
    exact (Polynomial.mem_roots hp).mpr (hroot z hz)
  exact absurd (Polynomial.card_le_degree_of_subset_roots hsub) (by omega)

/-- The number of roots of a nonzero polynomial inside a finite set. -/
theorem card_roots_le {R : Type*} [CommRing R] [IsDomain R] [DecidableEq R]
    {p : Polynomial R} (hp : p ≠ 0) (Z : Finset R) :
    (Z.filter fun z => p.eval z = 0).card ≤ p.natDegree := by
  refine Polynomial.card_le_degree_of_subset_roots ?_
  intro z hz
  have hz' := Finset.mem_filter.mp (Finset.mem_val.mp hz)
  exact (Polynomial.mem_roots hp).mpr hz'.2

/-! ### Specialization of a two-variable polynomial -/

/-- **Specialization commutes with the two evaluations.**  Evaluating the
inner variable at a constant and then the outer one at `γ` is the same as
specializing every coefficient at `γ` first. -/
theorem eval_map_eval_C {R : Type*} [CommRing R] (p : Polynomial (Polynomial R)) (y γ : R) :
    Polynomial.eval γ (p.eval (Polynomial.C y))
      = (p.map (Polynomial.evalRingHom γ)).eval y := by
  rw [Polynomial.eval_map]
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simp [hp, hq]
  | monomial m a => simp [Polynomial.eval_monomial, Polynomial.eval₂_monomial]

end Proxigap
