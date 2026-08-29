/-
Proxigap: correlated agreement for degree-`ℓ` curves at the **full**
unique-decoding radius `δ_min/2`.

`Proxigap.CurveAgreement` prices the curve family `u(γ) = Σ_j γ^j u_j` by
elementary counting, and pays for it with a radius `δ < δ_min/(ℓ+2)`.  This
module runs the [BCIKS20] section 4.3 argument instead and reaches
`k + 2t ≤ n`, i.e. exactly the unique-decoding radius `δ < δ_min/2`, at the
cost of a larger — but still polynomial — soundness constant.  The folding
factor no longer shrinks the admissible test radius, only the constant.

**The argument.**  Let `W_y(Z) = Σ_j u_j(y) Z^j` be the *formal* word: one
polynomial of degree `≤ ℓ` per evaluation point.  Build the Berlekamp-Welch
matrix `M(Z)` over `𝔽[Z]` for that word, with numerator budget
`dN = n − t − 1` and error budget `t`, so the unknowns number `n + 1` while
the equations number `n` — **one row short of square**.

1. Square it up by *duplicating one row*: index the rows by a map onto `L`
   that repeats a single point.  The determinant then vanishes for free
   (`Matrix.det_zero_of_row_eq`), and the kernel is unchanged.  No root count
   on the determinant is needed — this is what buys the last evaluation
   point, i.e. `k + 2t ≤ n` rather than `k + 2t + 1 ≤ n`.
2. At one good challenge the Berlekamp-Welch solution space is *exactly*
   one-dimensional — this is where "exactly `t` errors" is used, and it is
   needed at **one** challenge only, so `t` is taken to be the maximum error
   count over the good set.  So
   `Proxigap.adjugate_ne_zero_of_ker_le_one` gives `adjugate M ≠ 0`, and a
   column of the adjugate is a kernel vector over `𝔽[Z]` whose entries have
   `Z`-degree `≤ ℓ(t+1)` (only the `t+1` locator columns carry `Z`).
3. Read it out: the formal locator `E` has at most `t` roots in `L`, and off
   those roots each surviving challenge sees `u(γ)` agree with its codeword.
   Lagrange interpolation *in the evaluation variable* over `k` surviving
   points, plus a root count *in the challenge variable*, pins the whole
   curve to a single codeword tuple.

No formal division, no pseudo-division, no Polishchuk–Spielman.  The one
genuinely new ingredient — that step 2 needs and mathlib lacks — is
`Proxigap.adjugate_ne_zero_of_ker_le_one`.

**The constant.**  `(k+2)·ℓ(e+1) + ℓ`.  Only *one* challenge needs the exact
error count, so `t` may be taken to be the maximum error count over the good
set and no pigeonhole over error counts is needed.
The elementary constant `ℓ(e+1)` is **not** the target: it is refuted above
the elementary band by `Proxigap.CurveSharpLimit`.  The target is `ℓ·n`
([BCIKS20] Thm 1.5), which exhaustive search
(`experiments/curve_sharp_constant_limit.py`) finds to be the truth at the
boundary.  What this module buys is the radius.

* `curveWord`, `formalWord` — the fold and its formal counterpart.
* `exists_curve_correlated_agreement` — **the theorem**, at a fixed exact
  error count.
* `exists_curve_correlated_agreement_of_close` — the same from mere
  `δ`-closeness, with `t` the maximum error count.
-/
import Proxigap.FormalBWSolution
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Combinatorics.Pigeonhole

namespace Proxigap

open Finset Polynomial Matrix

variable {F : Type*} [Field F] [DecidableEq F]

/-! ### The fold and its formal counterpart -/

/-- The degree-`ℓ` curve `u` folded at the challenge `γ`. -/
def curveWord (ℓ : ℕ) (u : Fin (ℓ + 1) → F → F) (γ : F) : F → F :=
  fun y => ∑ j : Fin (ℓ + 1), u j y * γ ^ (j : ℕ)

/-- The **formal word**: one polynomial `W_y(Z) = Σ_j u_j(y) Z^j` of degree
`≤ ℓ` per evaluation point `y`.  Specializing `Z := γ` recovers the fold. -/
noncomputable def formalWord (ℓ : ℕ) (u : Fin (ℓ + 1) → F → F) (y : F) : F[X] :=
  polyOfCoeffs (fun j : Fin (ℓ + 1) => u j y)

omit [DecidableEq F] in
theorem formalWord_eval (ℓ : ℕ) (u : Fin (ℓ + 1) → F → F) (y γ : F) :
    (formalWord ℓ u y).eval γ = curveWord ℓ u γ y :=
  polyOfCoeffs_eval _ _

omit [DecidableEq F] in
theorem formalWord_natDegree_le (ℓ : ℕ) (u : Fin (ℓ + 1) → F → F) (y : F) :
    (formalWord ℓ u y).natDegree ≤ ℓ :=
  natDegree_le_iff_degree_le.mpr (polyOfCoeffs_degree_le _)

omit [DecidableEq F] in
theorem formalWord_coeff (ℓ : ℕ) (u : Fin (ℓ + 1) → F → F) (y : F) (j : Fin (ℓ + 1)) :
    (formalWord ℓ u y).coeff (j : ℕ) = u j y :=
  coeff_polyOfCoeffs _ _

/-! ### Small degree helpers -/

omit [DecidableEq F] in
theorem degree_le_pred_of_degree_lt {p : F[X]} {k : ℕ} (h : p.degree < (k : ℕ)) :
    p.degree ≤ ((k - 1 : ℕ) : ℕ) := by
  refine natDegree_le_iff_degree_le.mp ?_
  rcases eq_or_ne p 0 with rfl | h0
  · simp
  · have := (natDegree_lt_iff_degree_lt h0).mpr h
    omega

/-- Evaluating the inner variable of a coefficient-bounded formal polynomial
keeps the degree bound. -/
theorem natDegree_eval_C_polyOfCoeffs_le {R : Type*} [CommRing R] {m : ℕ}
    (c : Fin m → Polynomial R) (y : R) (D : ℕ) (hc : ∀ a, (c a).natDegree ≤ D) :
    ((polyOfCoeffs c).eval (Polynomial.C y)).natDegree ≤ D := by
  rw [polyOfCoeffs_eval]
  refine natDegree_sum_le_of_forall_le _ _ fun a _ => ?_
  refine le_trans natDegree_mul_le ?_
  rw [← Polynomial.C_pow, natDegree_C, Nat.add_zero]
  exact hc a

omit [DecidableEq F] in
theorem eval_interpolate_eq_sum [DecidableEq F] (S₀ : Finset F) (r : F → F) (y : F) :
    (Lagrange.interpolate S₀ id r).eval y
      = ∑ y' ∈ S₀, r y' * (Lagrange.basis S₀ id y').eval y := by
  rw [Lagrange.interpolate_apply, eval_finsetSum]
  exact Finset.sum_congr rfl fun y' _ => by rw [eval_mul, eval_C]

/-! ### The theorem -/

set_option maxHeartbeats 2000000 in
/-- **Correlated agreement for degree-`ℓ` curves at the unique-decoding
radius.**  Let `L` be an evaluation domain of size `n`, and let the curve
`u(γ) = Σ_j γ^j u_j` fold, at every challenge in `T`, to a word with at most
`t` errors against a codeword `Q γ` of degree `< k`, the bound `t` being
*attained* at some challenge of `T`.  If `k + 2t ≤ n` — the unique-decoding
radius, with nothing subtracted — and `T` is larger than
`(k+2)·ℓ(t+1) + ℓ`, then all `ℓ+1` coefficient words agree with one codeword
tuple off at most `t` positions.

No factor `ℓ` appears in the radius condition, only in the constant.

Only **one** challenge needs the exact error count `t` — the one where the
Berlekamp-Welch corank must be `1`.  Taking `t` to be the maximum error
count over `T` therefore costs nothing, which is why no pigeonhole over
error counts appears.

The matrix is deliberately *one row short of square*: with numerator budget
`dN = n − t − 1` the unknowns number `n + 1` while the equations number `n`.
Duplicating one row squares it up and makes the determinant vanish for free
(`Matrix.det_zero_of_row_eq`) — no root count on the determinant is needed,
and the kernel of the squared-up matrix is the kernel of the original. -/
theorem exists_curve_correlated_agreement
    (L : Finset F) (k t ℓ : ℕ) (u : Fin (ℓ + 1) → F → F)
    (hk : 1 ≤ k) (hn : k + 2 * t ≤ L.card)
    (T : Finset F) (Q : F → F[X]) (D : F → Finset F)
    (hQdeg : ∀ γ ∈ T, (Q γ).degree < (k : ℕ))
    (hDsub : ∀ γ ∈ T, D γ ⊆ L)
    (hDcard : ∀ γ ∈ T, (D γ).card ≤ t)
    (hDmax : ∃ γ₀ ∈ T, (D γ₀).card = t)
    (hDerr : ∀ γ ∈ T, ∀ y ∈ D γ, curveWord ℓ u γ y ≠ (Q γ).eval y)
    (hDagree : ∀ γ ∈ T, ∀ y ∈ L, y ∉ D γ → curveWord ℓ u γ y = (Q γ).eval y)
    (hT : (k + 2) * (ℓ * (t + 1)) + ℓ < T.card) :
    ∃ (c : Fin (ℓ + 1) → F[X]) (S : Finset F),
      (∀ j, (c j).degree < (k : ℕ)) ∧ S ⊆ L ∧ L.card - t ≤ S.card ∧
        ∀ y ∈ S, ∀ j, u j y = (c j).eval y := by
  classical
  set n := L.card with hndef
  set dN := n - t - 1 with hdNdef
  set Dg : ℕ := ℓ * (t + 1) with hDgdef
  have hnpos : 0 < n := by omega
  have hbud : (k - 1) + t ≤ dN := by omega
  have hcross : dN + t < n := by omega
  have hdNlt : dN < n := by omega
  -- ## The row map: `L` enumerated with exactly one repetition
  haveI : Nonempty (BWIdx dN t) := ⟨Sum.inl 0⟩
  have hcardBW : Fintype.card (BWIdx dN t) = n + 1 := by
    simp only [BWIdx, Fintype.card_sum, Fintype.card_fin]
    omega
  obtain ⟨eL⟩ : Nonempty ({y // y ∈ L} ≃ Fin n) :=
    ⟨Fintype.equivFinOfCardEq (by rw [Fintype.card_coe])⟩
  obtain ⟨eB⟩ : Nonempty (BWIdx dN t ≃ Fin (n + 1)) :=
    ⟨Fintype.equivFinOfCardEq hcardBW⟩
  set clip : Fin (n + 1) → Fin n :=
    fun j => if h : (j : ℕ) < n then ⟨(j : ℕ), h⟩ else ⟨0, hnpos⟩ with hclipdef
  set pt : BWIdx dN t → F := fun i => ((eL.symm (clip (eB i)) : {y // y ∈ L}) : F)
    with hptdef
  have hptmem : ∀ i, pt i ∈ L := fun i => (eL.symm (clip (eB i))).2
  have hptimg : Finset.image pt Finset.univ = L := by
    refine Finset.Subset.antisymm (fun y hy => ?_) (fun y hy => ?_)
    · obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hy; exact hptmem i
    · refine Finset.mem_image.mpr ⟨eB.symm ⟨((eL ⟨y, hy⟩ : Fin n) : ℕ),
        Nat.lt_succ_of_lt (eL ⟨y, hy⟩).2⟩, Finset.mem_univ _, ?_⟩
      rw [hptdef]
      simp only [Equiv.apply_symm_apply, hclipdef, dif_pos (eL ⟨y, hy⟩).2]
      rw [Fin.eta, Equiv.symm_apply_apply]
  -- the repeated row
  set i₁ : BWIdx dN t := eB.symm ⟨n, Nat.lt_succ_self n⟩ with hi₁def
  set i₂ : BWIdx dN t := eB.symm ⟨0, Nat.succ_pos n⟩ with hi₂def
  have hine : i₁ ≠ i₂ := by
    intro h
    have h2 : (⟨n, Nat.lt_succ_self n⟩ : Fin (n + 1)) = ⟨0, Nat.succ_pos n⟩ :=
      eB.symm.injective h
    have h3 : n = 0 := congrArg Fin.val h2
    omega
  have hieq : pt i₁ = pt i₂ := by
    rw [hptdef, hi₁def, hi₂def]
    simp only [Equiv.apply_symm_apply, hclipdef]
    rw [dif_neg (by omega), dif_pos hnpos]
  -- ## The formal matrix over `F[Z]`
  set Xc : BWIdx dN t → F[X] := fun i => Polynomial.C (pt i) with hXcdef
  set Wc : BWIdx dN t → F[X] := fun i => formalWord ℓ u (pt i) with hWcdef
  set M : Matrix (BWIdx dN t) (BWIdx dN t) F[X] := bwMatrix dN t Xc Wc with hMdef
  have hXdeg : ∀ i, (Xc i).natDegree = 0 := fun i => by rw [hXcdef]; exact natDegree_C _
  have hWdeg : ∀ i, (Wc i).natDegree ≤ ℓ := fun i => by
    rw [hWcdef]; exact formalWord_natDegree_le ℓ u (pt i)
  have hMadjdeg : ∀ i j, (M.adjugate i j).natDegree ≤ Dg := fun i j => by
    rw [hMdef, hDgdef]; exact natDegree_adjugate_bwMatrix_le ℓ Xc Wc hXdeg hWdeg i j
  -- specialization at a challenge
  have hspec : ∀ γ : F, M.map (Polynomial.evalRingHom γ)
      = bwMatrix dN t pt (fun i => curveWord ℓ u γ (pt i)) := by
    intro γ
    have h1 : (fun i => (Polynomial.evalRingHom γ) (Xc i)) = pt := by
      funext i; rw [hXcdef]; simp
    have h2 : (fun i => (Polynomial.evalRingHom γ) (Wc i))
        = fun i => curveWord ℓ u γ (pt i) := by
      funext i; rw [hWcdef]
      exact formalWord_eval ℓ u (pt i) γ
    rw [hMdef, bwMatrix_map, h1, h2]
  -- ## Step 1: the duplicated row kills the determinant
  have hMdet0 : M.det = 0 := by
    refine Matrix.det_zero_of_row_eq hine (funext fun j => ?_)
    rw [hMdef]
    simp only [bwMatrix]
    rw [show Xc i₁ = Xc i₂ by rw [hXcdef]; simp only [hieq],
      show Wc i₁ = Wc i₂ by rw [hWcdef]; simp only [hieq]]
  -- ## Step 2: the adjugate does not vanish, because the kernel is a line
  obtain ⟨γ₀, hγ₀, hγ₀card⟩ := hDmax
  have hconst : ∀ E hq : F[X], E = bwLocator (D γ₀) * hq → E.degree ≤ (t : ℕ) →
      hq = Polynomial.C (hq.coeff 0) := by
    intro E hq hE hEdeg
    rcases eq_or_ne hq 0 with rfl | h0
    · simp
    · refine (Polynomial.eq_C_of_natDegree_le_zero ?_)
      have hΛ : bwLocator (D γ₀) ≠ 0 := bwLocator_ne_zero _
      have hnd : E.natDegree = (D γ₀).card + hq.natDegree := by
        rw [hE, natDegree_mul hΛ h0, bwLocator_natDegree]
      have : E.natDegree ≤ t := natDegree_le_iff_degree_le.mpr hEdeg
      rw [hγ₀card] at hnd
      omega
  have hadj : M.adjugate ≠ 0 := by
    intro hzero
    have hMγ : (M.map (Polynomial.evalRingHom γ₀)).adjugate ≠ 0 := by
      rw [hspec γ₀]
      refine adjugate_ne_zero_of_ker_le_one _ ?_
      intro v w hvne hv hw
      have hvBW := isBW_of_mulVec_eq_zero pt (curveWord ℓ u γ₀) v hv
      have hwBW := isBW_of_mulVec_eq_zero pt (curveWord ℓ u γ₀) w hw
      rw [hptimg] at hvBW hwBW
      obtain ⟨hqv, hqv1, hqv2⟩ := bw_eq_bwLocator_mul hvBW (Q γ₀)
        (degree_le_pred_of_degree_lt (hQdeg γ₀ hγ₀)) (D γ₀) (le_of_eq hγ₀card)
        (hDsub γ₀ hγ₀) (hDerr γ₀ hγ₀) (fun y hy hyD => hDagree γ₀ hγ₀ y hy hyD) hbud hcross
      obtain ⟨hqw, hqw1, hqw2⟩ := bw_eq_bwLocator_mul hwBW (Q γ₀)
        (degree_le_pred_of_degree_lt (hQdeg γ₀ hγ₀)) (D γ₀) (le_of_eq hγ₀card)
        (hDsub γ₀ hγ₀) (hDerr γ₀ hγ₀) (fun y hy hyD => hDagree γ₀ hγ₀ y hy hyD) hbud hcross
      have hcv := hconst _ _ hqv1 hvBW.2.1
      have hcw := hconst _ _ hqw1 hwBW.2.1
      set av := hqv.coeff 0 with havdef
      set aw := hqw.coeff 0 with hawdef
      have havne : av ≠ 0 := by
        intro h0
        refine hvne (funext fun i => ?_)
        have hqv0 : hqv = 0 := by rw [hcv, h0, map_zero]
        have hE0 : polyOfCoeffs (fun b => v (Sum.inr b)) = 0 := by rw [hqv1, hqv0, mul_zero]
        have hN0 : polyOfCoeffs (fun a => v (Sum.inl a)) = 0 := by
          rw [hqv2, hqv0, mul_zero, mul_zero]
        cases i with
        | inl a => exact congrFun ((polyOfCoeffs_eq_zero_iff _).mp hN0) a
        | inr b => exact congrFun ((polyOfCoeffs_eq_zero_iff _).mp hE0) b
      refine ⟨aw / av, funext fun i => ?_⟩
      have hmul : Polynomial.C (aw / av) * Polynomial.C av = Polynomial.C aw := by
        rw [← Polynomial.C_mul, div_mul_cancel₀ _ havne]
      have hEeq : polyOfCoeffs (fun b => w (Sum.inr b))
          = Polynomial.C (aw / av) * polyOfCoeffs (fun b => v (Sum.inr b)) := by
        rw [hqw1, hqv1, hcv, hcw, ← mul_assoc, mul_comm (Polynomial.C (aw / av)),
          mul_assoc, hmul]
      have hNeq : polyOfCoeffs (fun a => w (Sum.inl a))
          = Polynomial.C (aw / av) * polyOfCoeffs (fun a => v (Sum.inl a)) := by
        rw [hqw2, ← hqw1, hEeq, hqv1, hqv2]
        ring
      cases i with
      | inl a =>
        have := congrArg (fun p : F[X] => p.coeff (a : ℕ)) hNeq
        simpa [coeff_polyOfCoeffs, Polynomial.coeff_C_mul, Pi.smul_apply, smul_eq_mul] using this
      | inr b =>
        have := congrArg (fun p : F[X] => p.coeff (b : ℕ)) hEeq
        simpa [coeff_polyOfCoeffs, Polynomial.coeff_C_mul, Pi.smul_apply, smul_eq_mul] using this
    refine hMγ ?_
    have := RingHom.map_adjugate (Polynomial.evalRingHom γ₀) M
    rw [RingHom.mapMatrix_apply, RingHom.mapMatrix_apply] at this
    rw [← this, hzero]
    simp
  -- ## Step 3: the degree-bounded formal kernel vector
  obtain ⟨vk, hvkne, hvk, hvkdeg⟩ := exists_kernel_of_det_eq_zero M Dg hMdet0 hadj hMadjdeg
  set Npoly : Polynomial F[X] := polyOfCoeffs (fun a => vk (Sum.inl a)) with hNpolydef
  set Epoly : Polynomial F[X] := polyOfCoeffs (fun b => vk (Sum.inr b)) with hEpolydef
  have hkey : ∀ y ∈ L,
      Npoly.eval (Polynomial.C y) = formalWord ℓ u y * Epoly.eval (Polynomial.C y) := by
    intro y hy
    have hy' : y ∈ Finset.image pt Finset.univ := by rw [hptimg]; exact hy
    obtain ⟨i, -, hxi⟩ := Finset.mem_image.mp hy'
    have h := congrFun hvk i
    rw [hMdef, bwMatrix_mulVec_apply] at h
    simp only [Pi.zero_apply] at h
    rw [← hxi, hNpolydef, hEpolydef]
    rw [hXcdef, hWcdef] at h
    exact sub_eq_zero.mp h
  -- `E` is not the zero polynomial
  have hNdeg : Npoly.natDegree ≤ dN :=
    natDegree_le_iff_degree_le.mpr (by rw [hNpolydef]; exact polyOfCoeffs_degree_le _)
  have hEdeg : Epoly.natDegree ≤ t :=
    natDegree_le_iff_degree_le.mpr (by rw [hEpolydef]; exact polyOfCoeffs_degree_le _)
  have hEne : Epoly ≠ 0 := by
    intro hE
    have hNz : Npoly = 0 := by
      refine eq_zero_of_card_lt_of_eval_eq_zero (Z := L.image Polynomial.C) ?_ ?_
      · intro z hz
        obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hz
        rw [hkey y hy, hE]; simp
      · rw [Finset.card_image_of_injective _ Polynomial.C_injective]; omega
    refine hvkne (funext fun i => ?_)
    cases i with
    | inl a => exact congrFun ((polyOfCoeffs_eq_zero_iff _).mp (hNpolydef ▸ hNz)) a
    | inr b => exact congrFun ((polyOfCoeffs_eq_zero_iff _).mp (hEpolydef ▸ hE)) b
  -- ## Step 4: the surviving positions
  set D₀ : Finset F := L.filter (fun y => Epoly.eval (Polynomial.C y) = 0) with hD0def
  have hD0card : D₀.card ≤ t := by
    have hsub : (D₀.image Polynomial.C).val ⊆ Epoly.roots := by
      intro z hz
      obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp (Finset.mem_val.mp hz)
      exact (Polynomial.mem_roots hEne).mpr (Finset.mem_filter.mp hy).2
    have h := Polynomial.card_le_degree_of_subset_roots hsub
    rw [Finset.card_image_of_injective _ Polynomial.C_injective] at h
    omega
  set S : Finset F := L \ D₀ with hSdef
  have hSsub : S ⊆ L := Finset.sdiff_subset
  have hScard : n - t ≤ S.card := by
    have h1 : D₀ ⊆ L := Finset.filter_subset _ _
    have h2 : S.card + D₀.card = n := by
      rw [hSdef, hndef]; exact Finset.card_sdiff_add_card_eq_card h1
    omega
  have hSne : ∀ y ∈ S, Epoly.eval (Polynomial.C y) ≠ 0 := by
    intro y hy
    have hmem := Finset.mem_sdiff.mp hy
    intro h0
    exact hmem.2 (Finset.mem_filter.mpr ⟨hmem.1, h0⟩)
  have hEyDeg : ∀ y : F, (Epoly.eval (Polynomial.C y)).natDegree ≤ Dg := by
    intro y
    rw [hEpolydef]
    exact natDegree_eval_C_polyOfCoeffs_le _ _ Dg (fun b => hvkdeg (Sum.inr b))
  obtain ⟨S₀, hS₀sub, hS₀card⟩ := Finset.exists_subset_card_eq (s := S) (n := k) (by omega)
  -- ## Step 5: the challenges that see the `k` interpolation nodes
  obtain ⟨i₀, hi₀⟩ : ∃ i, vk i ≠ 0 := by
    by_contra hc
    exact hvkne (funext fun i => not_not.mp (fun h => hc ⟨i, h⟩))
  set Prd : F[X] := (vk i₀) * ∏ y ∈ S₀, (Epoly.eval (Polynomial.C y)) with hPrddef
  have hPrdne : Prd ≠ 0 :=
    mul_ne_zero hi₀ (Finset.prod_ne_zero_iff.mpr fun y hy => hSne y (hS₀sub hy))
  have hPrddeg : Prd.natDegree ≤ (k + 1) * Dg := by
    have h1 : (∏ y ∈ S₀, (Epoly.eval (Polynomial.C y))).natDegree ≤ ∑ _y ∈ S₀, Dg :=
      le_trans (natDegree_prod_le _ _) (Finset.sum_le_sum fun y _ => hEyDeg y)
    rw [Finset.sum_const, smul_eq_mul, hS₀card] at h1
    have h3 : Prd.natDegree ≤ (vk i₀).natDegree
        + (∏ y ∈ S₀, (Epoly.eval (Polynomial.C y))).natDegree := by
      rw [hPrddef]; exact natDegree_mul_le
    have h4 := hvkdeg i₀
    calc Prd.natDegree ≤ Dg + k * Dg := by omega
      _ = (k + 1) * Dg := by ring
  set Good : Finset F := T.filter (fun γ => ¬ (Prd.eval γ = 0)) with hGooddef
  have hGoodcard : T.card ≤ Good.card + (k + 1) * Dg := by
    have h1 : (T.filter fun γ => Prd.eval γ = 0).card ≤ Prd.natDegree := card_roots_le hPrdne T
    have h2 : (T.filter fun γ => Prd.eval γ = 0).card + Good.card = T.card := by
      rw [hGooddef]; exact Finset.card_filter_add_card_filter_not _
    omega
  -- ## Step 6: at every such challenge the fold agrees with its codeword
  have hgood : ∀ γ ∈ Good, ∀ y ∈ L, (Epoly.eval (Polynomial.C y)).eval γ ≠ 0 →
      curveWord ℓ u γ y = (Q γ).eval y := by
    intro γ hγ y hy hEy0
    have hγT : γ ∈ T := (Finset.mem_filter.mp hγ).1
    have hPg : Prd.eval γ ≠ 0 := (Finset.mem_filter.mp hγ).2
    have hv0 : (vk i₀).eval γ ≠ 0 := by
      rw [hPrddef, eval_mul] at hPg
      exact fun h => hPg (by rw [h, zero_mul])
    set Nγ := Npoly.map (Polynomial.evalRingHom γ) with hNγdef
    set Eγ := Epoly.map (Polynomial.evalRingHom γ) with hEγdef
    have hNγ : Nγ = polyOfCoeffs (fun a => (vk (Sum.inl a)).eval γ) := by
      rw [hNγdef, hNpolydef, polyOfCoeffs_map]; rfl
    have hEγ : Eγ = polyOfCoeffs (fun b => (vk (Sum.inr b)).eval γ) := by
      rw [hEγdef, hEpolydef, polyOfCoeffs_map]; rfl
    have hBW : IsBW L t dN (curveWord ℓ u γ) Nγ Eγ := by
      refine ⟨by rw [hNγ]; exact polyOfCoeffs_degree_le _,
        by rw [hEγ]; exact polyOfCoeffs_degree_le _, fun z hz => ?_⟩
      have h1 : Nγ.eval z = Polynomial.eval γ (Npoly.eval (Polynomial.C z)) :=
        (eval_map_eval_C Npoly z γ).symm
      have h2 : Eγ.eval z = Polynomial.eval γ (Epoly.eval (Polynomial.C z)) :=
        (eval_map_eval_C Epoly z γ).symm
      rw [h1, h2, hkey z hz, eval_mul, formalWord_eval]
    have hne : ¬ (Nγ = 0 ∧ Eγ = 0) := by
      rintro ⟨hN0, hE0⟩
      refine hv0 ?_
      cases i₀ with
      | inl a =>
        have := congrFun ((polyOfCoeffs_eq_zero_iff _).mp (hNγ ▸ hN0)) a
        simpa using this
      | inr b =>
        have := congrFun ((polyOfCoeffs_eq_zero_iff _).mp (hEγ ▸ hE0)) b
        simpa using this
    have hNE : Nγ = Q γ * Eγ := bw_eq_mul_of_locator hBW (Q γ)
      (degree_le_pred_of_degree_lt (hQdeg γ hγT)) (D γ) (hDcard γ hγT)
      (fun z hz hzD => hDagree γ hγT z hz hzD) hbud hcross
    have hEy : Eγ.eval y ≠ 0 := by
      rw [hEγdef, ← eval_map_eval_C]
      exact hEy0
    have hev := hBW.2.2 y hy
    rw [hNE, eval_mul] at hev
    exact (mul_right_cancel₀ hEy hev).symm
  have hgoodS₀ : ∀ γ ∈ Good, ∀ y ∈ S₀, curveWord ℓ u γ y = (Q γ).eval y := by
    intro γ hγ y hy
    have hPg : Prd.eval γ ≠ 0 := (Finset.mem_filter.mp hγ).2
    refine hgood γ hγ y (hSsub (hS₀sub hy)) ?_
    rw [hPrddef, eval_mul, eval_prod] at hPg
    exact fun h => hPg (by rw [Finset.prod_eq_zero hy h, mul_zero])
  -- ## Step 7: read the codeword tuple off by interpolation
  have hInj : Set.InjOn (id : F → F) ↑S₀ := fun a _ b _ h => h
  refine ⟨fun j => Lagrange.interpolate S₀ id (fun y => u j y), S, fun j => ?_,
    hSsub, by omega, fun y hy j => ?_⟩
  · have h := Lagrange.degree_interpolate_lt (s := S₀) (v := (id : F → F))
      (fun y => u j y) hInj
    rwa [hS₀card] at h
  · set Gy : Finset F :=
      Good.filter (fun γ => ¬ ((Epoly.eval (Polynomial.C y)).eval γ = 0)) with hGydef
    have hGycard : ℓ < Gy.card := by
      have h1 : (Good.filter fun γ => (Epoly.eval (Polynomial.C y)).eval γ = 0).card
          ≤ (Epoly.eval (Polynomial.C y)).natDegree := card_roots_le (hSne y hy) Good
      have h2 : (Good.filter fun γ => (Epoly.eval (Polynomial.C y)).eval γ = 0).card
          + Gy.card = Good.card := by
        rw [hGydef]; exact Finset.card_filter_add_card_filter_not _
      have h3 := hEyDeg y
      have h4 : (k + 1) * Dg + Dg = (k + 2) * Dg := by ring
      omega
    set bb : F → F := fun y' => (Lagrange.basis S₀ id y').eval y with hbbdef
    set A : F[X] := formalWord ℓ u y
      - ∑ y' ∈ S₀, Polynomial.C (bb y') * formalWord ℓ u y' with hAdef
    have hAdeg : A.natDegree ≤ ℓ := by
      refine le_trans (natDegree_sub_le _ _) (max_le (formalWord_natDegree_le ℓ u y) ?_)
      refine natDegree_sum_le_of_forall_le _ _ fun y' _ => ?_
      refine le_trans natDegree_mul_le ?_
      rw [natDegree_C, Nat.zero_add]
      exact formalWord_natDegree_le ℓ u y'
    have hAzero : ∀ γ ∈ Gy, A.eval γ = 0 := by
      intro γ hγ
      have hγG : γ ∈ Good := (Finset.mem_filter.mp hγ).1
      have hγT : γ ∈ T := (Finset.mem_filter.mp hγG).1
      have hQint : Q γ = Lagrange.interpolate S₀ id (curveWord ℓ u γ) :=
        Lagrange.eq_interpolate_of_eval_eq _ hInj (by rw [hS₀card]; exact hQdeg γ hγT)
          (fun y' hy' => (hgoodS₀ γ hγG y' hy').symm)
      have hQy : (Q γ).eval y = ∑ y' ∈ S₀, curveWord ℓ u γ y' * bb y' := by
        rw [hQint, eval_interpolate_eq_sum]
      rw [hAdef, eval_sub, eval_finsetSum, formalWord_eval]
      have hsum : ∑ y' ∈ S₀, (Polynomial.C (bb y') * formalWord ℓ u y').eval γ
          = ∑ y' ∈ S₀, curveWord ℓ u γ y' * bb y' := by
        refine Finset.sum_congr rfl fun y' _ => ?_
        rw [eval_mul, eval_C, formalWord_eval, mul_comm]
      rw [hsum, ← hQy, hgood γ hγG y (hSsub hy) (Finset.mem_filter.mp hγ).2, sub_self]
    have hA0 : A = 0 := eq_zero_of_card_lt_of_eval_eq_zero hAzero (by omega)
    have hcoeff := congrArg (fun p : F[X] => p.coeff (j : ℕ)) hA0
    simp only [hAdef, Polynomial.coeff_sub, finsetSum_coeff, Polynomial.coeff_C_mul,
      formalWord_coeff, Polynomial.coeff_zero] at hcoeff
    rw [eval_interpolate_eq_sum]
    have hcomm : ∑ y' ∈ S₀, u j y' * (Lagrange.basis S₀ id y').eval y
        = ∑ y' ∈ S₀, bb y' * u j y' := by
      refine Finset.sum_congr rfl fun y' _ => ?_
      rw [hbbdef]; ring
    rw [hcomm]
    exact sub_eq_zero.mp hcoeff

/-! ### From mere closeness -/

/-- **Correlated agreement from mere closeness.**  Take `t` to be the largest
error count occurring in `G`: it is attained, so the Berlekamp-Welch corank
is exactly `1` there, and every other challenge only needs its error count to
be *at most* `t`, which it is by construction.  So no pigeonhole over error
counts is needed and the constant carries no factor `e+1`. -/
theorem exists_curve_correlated_agreement_of_close
    (L : Finset F) (k e ℓ : ℕ) (u : Fin (ℓ + 1) → F → F)
    (hk : 1 ≤ k) (hn : k + 2 * e ≤ L.card)
    (G : Finset F)
    (hG : ∀ γ ∈ G, ∃ Q : F[X], Q.degree < (k : ℕ) ∧
      (L.filter fun y => ¬ (curveWord ℓ u γ y = Q.eval y)).card ≤ e)
    (hcard : (k + 2) * (ℓ * (e + 1)) + ℓ < G.card) :
    ∃ (c : Fin (ℓ + 1) → F[X]) (S : Finset F),
      (∀ j, (c j).degree < (k : ℕ)) ∧ S ⊆ L ∧ L.card - e ≤ S.card ∧
        ∀ y ∈ S, ∀ j, u j y = (c j).eval y := by
  classical
  choose! Qf hQf1 hQf2 using hG
  set Df : F → Finset F :=
    fun γ => L.filter (fun y => ¬ (curveWord ℓ u γ y = (Qf γ).eval y)) with hDfdef
  have hGne : G.Nonempty := Finset.card_pos.mp (by omega)
  set cards : Finset ℕ := G.image (fun γ => (Df γ).card) with hcardsdef
  have hcardsne : cards.Nonempty := hGne.image _
  set t : ℕ := cards.max' hcardsne with htdef
  obtain ⟨γ₀, hγ₀G, hγ₀card⟩ : ∃ γ₀ ∈ G, (Df γ₀).card = t := by
    have hmem : t ∈ G.image (fun γ => (Df γ).card) := by
      rw [htdef, ← hcardsdef]; exact cards.max'_mem hcardsne
    obtain ⟨γ₀, hγ₀, hγ₀eq⟩ := Finset.mem_image.mp hmem
    exact ⟨γ₀, hγ₀, hγ₀eq⟩
  have hle : ∀ γ ∈ G, (Df γ).card ≤ t :=
    fun γ hγ => cards.le_max' _ (Finset.mem_image.mpr ⟨γ, hγ, rfl⟩)
  have hte : t ≤ e := by rw [← hγ₀card]; exact hQf2 γ₀ hγ₀G
  have hmono : (k + 2) * (ℓ * (t + 1)) + ℓ ≤ (k + 2) * (ℓ * (e + 1)) + ℓ := by
    have : ℓ * (t + 1) ≤ ℓ * (e + 1) := Nat.mul_le_mul_left _ (by omega)
    exact Nat.add_le_add_right (Nat.mul_le_mul_left _ this) _
  obtain ⟨c, S, hcdeg, hSsub, hScard, hagree⟩ :=
    exists_curve_correlated_agreement L k t ℓ u hk (by omega) G Qf Df
      hQf1 (fun _ _ => Finset.filter_subset _ _) hle ⟨γ₀, hγ₀G, hγ₀card⟩
      (fun γ _ y hy => (Finset.mem_filter.mp hy).2)
      (fun _ _ y hy hyD => by
        by_contra hc
        exact hyD (Finset.mem_filter.mpr ⟨hy, hc⟩))
      (by omega)
  exact ⟨c, S, hcdeg, hSsub, by omega, hagree⟩

end Proxigap


