/-
Proxigap: the formal Berlekamp-Welch matrix, and its determinant's degree.

The square BW system for a word `w` on `n` points: unknowns are the `dN+1`
coefficients of `N` and the `t+1` coefficients of `E`, so with
`(dN+1) + (t+1) = n` the matrix is **square** and its determinant detects
solvability (`Matrix.exists_mulVec_eq_zero_iff`).

Over `𝔽[Z]`, with the word `w` given by polynomials of `Z`-degree `≤ ℓ`, only
the `t+1` "E-columns" carry `Z`, so **`deg_Z det ≤ ℓ(t+1)`** — and the same
bound holds for every entry of the adjugate, since those are determinants of
row-updated matrices with the same column structure.  That is what turns
"many good challenges" into a *degree-bounded* formal solution.

* `natDegree_det_le_of_cols` — the determinant degree bound, for any square
  polynomial matrix with a designated set of "heavy" columns.
* `bwMatrix`, `bwMatrix_mulVec_apply` — the matrix and the dictionary between
  its kernel and Berlekamp-Welch pairs.
* `natDegree_det_bwMatrix_le`, `natDegree_adjugate_bwMatrix_le` — the bounds.
-/
import Proxigap.BerlekampWelch
import Proxigap.CorankOne

namespace Proxigap

open Finset Polynomial Matrix

/-! ### Determinant degree from a designated set of heavy columns -/

variable {F : Type*} [Field F]

/-- **Determinant degree bound.**  If every entry in the columns of `S` has
degree `≤ ℓ` and every entry outside `S` is a constant, the determinant has
degree `≤ ℓ·|S|`: each permutation contributes exactly one entry per column. -/
theorem natDegree_det_le_of_cols {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι F[X]) (S : Finset ι) (ℓ : ℕ)
    (hin : ∀ i, ∀ j ∈ S, (A i j).natDegree ≤ ℓ)
    (hout : ∀ i, ∀ j ∉ S, (A i j).natDegree = 0) :
    A.det.natDegree ≤ ℓ * S.card := by
  classical
  rw [Matrix.det_apply]
  refine natDegree_sum_le_of_forall_le _ _ fun σ _ => ?_
  refine le_trans (natDegree_smul_le _ _) ?_
  refine le_trans (natDegree_prod_le _ _) ?_
  have hsplit : ∑ j : ι, (A (σ j) j).natDegree
      = (∑ j ∈ S, (A (σ j) j).natDegree) + ∑ j ∈ univ \ S, (A (σ j) j).natDegree := by
    rw [← Finset.sum_sdiff (Finset.subset_univ S), add_comm]
  rw [hsplit]
  have h1 : (∑ j ∈ S, (A (σ j) j).natDegree) ≤ ℓ * S.card := by
    calc (∑ j ∈ S, (A (σ j) j).natDegree) ≤ ∑ _j ∈ S, ℓ :=
          Finset.sum_le_sum fun j hj => hin (σ j) j hj
      _ = S.card * ℓ := by rw [Finset.sum_const, smul_eq_mul]
      _ = ℓ * S.card := Nat.mul_comm _ _
  have h2 : (∑ j ∈ univ \ S, (A (σ j) j).natDegree) = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    exact hout (σ j) j (Finset.mem_sdiff.mp hj).2
  omega

/-! ### The square Berlekamp-Welch matrix -/

/-- The index type of the square BW system: `dN+1` numerator coefficients and
`t+1` locator coefficients. -/
abbrev BWIdx (dN t : ℕ) : Type := Fin (dN + 1) ⊕ Fin (t + 1)

variable {R : Type*} [CommRing R]

/-- The polynomial with the given coefficient vector. -/
noncomputable def polyOfCoeffs {m : ℕ} (c : Fin m → R) : Polynomial R :=
  ∑ a : Fin m, Polynomial.C (c a) * Polynomial.X ^ (a : ℕ)

theorem polyOfCoeffs_eval {m : ℕ} (c : Fin m → R) (r : R) :
    (polyOfCoeffs c).eval r = ∑ a : Fin m, c a * r ^ (a : ℕ) := by
  unfold polyOfCoeffs
  rw [eval_finsetSum]
  exact Finset.sum_congr rfl fun a _ => by rw [eval_mul, eval_C, eval_pow, eval_X]

theorem polyOfCoeffs_degree_lt {m : ℕ} (c : Fin m → R) :
    (polyOfCoeffs c).degree < (m : ℕ) := by
  unfold polyOfCoeffs
  refine lt_of_le_of_lt (degree_sum_le _ _) ?_
  rcases Nat.eq_zero_or_pos m with hm | hm
  · subst hm; simp
  · rw [Finset.sup_lt_iff (by exact_mod_cast WithBot.bot_lt_coe m)]
    intro a _
    exact lt_of_le_of_lt (degree_C_mul_X_pow_le _ _) (by exact_mod_cast a.2)

/-- The `m+1`-coefficient version, in the `≤ m` form that `IsBW` wants. -/
theorem polyOfCoeffs_degree_le {m : ℕ} (c : Fin (m + 1) → R) :
    (polyOfCoeffs c).degree ≤ (m : ℕ) := by
  unfold polyOfCoeffs
  refine (degree_sum_le _ _).trans ?_
  refine Finset.sup_le fun a _ => ?_
  exact (degree_C_mul_X_pow_le _ _).trans (by exact_mod_cast Nat.le_of_lt_succ a.2)

/-- **The square Berlekamp-Welch matrix** for the word `w` at the points `x`. -/
noncomputable def bwMatrix (dN t : ℕ) (x w : BWIdx dN t → R) :
    Matrix (BWIdx dN t) (BWIdx dN t) R :=
  fun i j => Sum.elim (fun a : Fin (dN + 1) => (x i) ^ (a : ℕ))
    (fun b : Fin (t + 1) => - w i * (x i) ^ (b : ℕ)) j

/-- **The kernel dictionary.**  A vector is in the kernel of the BW matrix
exactly when the two polynomials it encodes satisfy the key equation at every
point. -/
theorem bwMatrix_mulVec_apply (dN t : ℕ) (x w v : BWIdx dN t → R)
    (i : BWIdx dN t) :
    (bwMatrix dN t x w *ᵥ v) i
      = (polyOfCoeffs (fun a => v (Sum.inl a))).eval (x i)
        - w i * (polyOfCoeffs (fun b => v (Sum.inr b))).eval (x i) := by
  classical
  rw [Matrix.mulVec, dotProduct, Fintype.sum_sum_type]
  simp only [bwMatrix, Sum.elim_inl, Sum.elim_inr]
  rw [polyOfCoeffs_eval, polyOfCoeffs_eval, Finset.mul_sum, sub_eq_add_neg,
    ← Finset.sum_neg_distrib]
  refine congrArg₂ (· + ·) (Finset.sum_congr rfl fun a _ => by ring)
    (Finset.sum_congr rfl fun b _ => by ring)

/-! ### The heavy columns of the BW matrix -/

variable {dN t : ℕ}

/-- The `E`-columns: the only ones carrying the word. -/
noncomputable def eCols (dN t : ℕ) : Finset (BWIdx dN t) :=
  Finset.univ.image (Sum.inr : Fin (t + 1) → BWIdx dN t)

theorem card_eCols (dN t : ℕ) : (eCols dN t).card = t + 1 := by
  classical
  unfold eCols
  rw [Finset.card_image_of_injective _ Sum.inr_injective, Finset.card_univ, Fintype.card_fin]

theorem mem_eCols_iff (j : BWIdx dN t) : j ∈ eCols dN t ↔ ∃ b, j = Sum.inr b := by
  classical
  unfold eCols
  simp [eq_comm]

/-- The degree hypotheses that make the determinant bound apply: only the
`E`-columns carry `Z`. -/
theorem natDegree_det_bwMatrix_le (ℓ : ℕ) (x w : BWIdx dN t → F[X])
    (hx : ∀ i, (x i).natDegree = 0) (hw : ∀ i, (w i).natDegree ≤ ℓ) :
    (bwMatrix dN t x w).det.natDegree ≤ ℓ * (t + 1) := by
  classical
  have h : (bwMatrix dN t x w).det.natDegree ≤ ℓ * (eCols dN t).card := by
   refine natDegree_det_le_of_cols _ (eCols dN t) ℓ (fun i j hj => ?_) (fun i j hj => ?_)
   · obtain ⟨b, rfl⟩ := (mem_eCols_iff j).mp hj
     simp only [bwMatrix, Sum.elim_inr]
     refine le_trans (natDegree_mul_le) ?_
     rw [natDegree_neg, natDegree_pow, hx i]
     simpa using hw i
   · cases j with
     | inl a =>
       simp only [bwMatrix, Sum.elim_inl]
       rw [natDegree_pow, hx i, Nat.mul_zero]
     | inr b => exact absurd ((mem_eCols_iff _).mpr ⟨b, rfl⟩) hj
  rwa [card_eCols] at h

theorem natDegree_adjugate_bwMatrix_le (ℓ : ℕ) (x w : BWIdx dN t → F[X])
    (hx : ∀ i, (x i).natDegree = 0) (hw : ∀ i, (w i).natDegree ≤ ℓ)
    (i j : BWIdx dN t) :
    ((bwMatrix dN t x w).adjugate i j).natDegree ≤ ℓ * (t + 1) := by
  classical
  rw [Matrix.adjugate_apply]
  have h : (((bwMatrix dN t x w).updateRow j (Pi.single i 1)).det).natDegree
      ≤ ℓ * (eCols dN t).card := by
   refine natDegree_det_le_of_cols _ (eCols dN t) ℓ (fun i' j' hj' => ?_) (fun i' j' hj' => ?_)
   · rcases eq_or_ne i' j with rfl | hne
     · rw [Matrix.updateRow_self]
       by_cases hij : i = j'
       · subst hij; simp
       · simp [hij]
     · rw [Matrix.updateRow_ne hne]
       obtain ⟨b, rfl⟩ := (mem_eCols_iff j').mp hj'
       simp only [bwMatrix, Sum.elim_inr]
       refine le_trans (natDegree_mul_le) ?_
       rw [natDegree_neg, natDegree_pow, hx i']
       simpa using hw i'
   · rcases eq_or_ne i' j with rfl | hne
     · rw [Matrix.updateRow_self]
       by_cases hij : i = j'
       · subst hij; simp
       · simp [hij]
     · rw [Matrix.updateRow_ne hne]
       cases j' with
       | inl a =>
         simp only [bwMatrix, Sum.elim_inl]
         rw [natDegree_pow, hx i', Nat.mul_zero]
       | inr b => exact absurd ((mem_eCols_iff _).mpr ⟨b, rfl⟩) hj'
  rwa [card_eCols] at h

/-! ### From a vanishing determinant to a degree-bounded kernel vector -/

/-- **The adjugate supplies the kernel vector.**  When the determinant
vanishes and the adjugate does not, a nonzero column of the adjugate is a
kernel vector, and it inherits the adjugate's degree bound. -/
theorem exists_kernel_of_det_eq_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι F[X]) (D : ℕ) (hdet : A.det = 0) (hadj : A.adjugate ≠ 0)
    (hdeg : ∀ i j, (A.adjugate i j).natDegree ≤ D) :
    ∃ v : ι → F[X], v ≠ 0 ∧ A *ᵥ v = 0 ∧ ∀ i, (v i).natDegree ≤ D := by
  classical
  obtain ⟨i₀, j₀, hij⟩ : ∃ i j, A.adjugate i j ≠ 0 := by
    by_contra hc
    refine hadj (funext fun i => funext fun j => ?_)
    simpa using not_not.mp fun h => hc ⟨i, j, h⟩
  refine ⟨fun i => A.adjugate i j₀, fun h => hij (congrFun h i₀), ?_, fun i => hdeg i j₀⟩
  funext i
  have h := congrFun (congrFun (Matrix.mul_adjugate A) i) j₀
  rw [hdet] at h
  simpa [Matrix.mulVec, dotProduct, Matrix.mul_apply] using h

end Proxigap
