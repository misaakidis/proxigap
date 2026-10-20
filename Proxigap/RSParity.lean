/-
Proxigap: Reed–Solomon codes by their parity checks, and the apolar-window statements for `RS[F, D, k]`.

`Proxigap.Apolar` proves Sylvester's key equation, the rank-one criterion, the one-point lemma and the
padding lemma for any linear code, and the Hankel form for the generalized Reed–Solomon code
`grsCode D v r` given by the parity checks `Σ_{x ∈ D} v(x) f(x) x^j = 0`, `j < r`.  This module connects
them to the evaluation code `RSCode F D k` of `Proxigap.Code`:

* `sum_rsWeight_eval` — the Lagrange identity `Σ_{x∈D} v(x) P(x) = [X^{n−1}] P` for `deg P < n = |D|`,
  `v(x) = ∏_{y ≠ x} (x − y)⁻¹`;
* `rsCode_eq_grsCode` — **`RS[F, D, k] = GRS(D, v, n − k)`** (`k ≤ n`): the dual of RS is GRS;
* `rs_key_equation` — **Sylvester's key equation for Reed–Solomon codes**: a word agrees with
  `RS[F, D, k]` off `T` iff the `σ_T`-window of its syndrome vanishes in the first `n − k − |T|` positions;
* `exists_rs_badAt_iff` — a bad challenge with error set `T` exists iff the `2 × (n − k − |T|)` window
  has a nonzero `w`-row and all `2 × 2` minors vanish;
* `rs_distGT` — `d(RS) = n − k + 1` (in the form `DistGT … (n − k)`), hence
* `rs_one_point_dichotomy` (margin `a ≥ 2`, i.e. `|T₀| + 3 ≤ n − k`) and `rs_padding`
  (`|T₀| + 2 ≤ n − k`) for Reed–Solomon codes on any evaluation set of any field.

Standard axioms, no `sorry`.
-/
import Proxigap.ApolarWindow
import Proxigap.Code
import Mathlib.LinearAlgebra.Lagrange

namespace Proxigap.Apolar

open Finset Polynomial

variable {F : Type*} [Field F] [DecidableEq F]

/-- The RS parity-check weights `v(x) = ∏_{y ∈ D, y ≠ x} (x − y)⁻¹`. -/
noncomputable def rsWeight (D : Finset F) (x : F) : F := (∏ y ∈ D.erase x, (x - y))⁻¹

theorem rsWeight_ne_zero (D : Finset F) {x : F} : rsWeight D x ≠ 0 := by
  rw [rsWeight]
  refine inv_ne_zero (prod_ne_zero_iff.mpr fun y hy => sub_ne_zero.mpr fun h => ?_)
  exact (mem_erase.mp hy).1 h.symm

/-- **Lagrange identity.**  For `deg P < |D|`: `Σ_{x ∈ D} v(x) P(x) = [X^{|D|−1}] P`. -/
theorem sum_rsWeight_eval (D : Finset F) {P : F[X]} (hP : P.degree < D.card) :
    ∑ x ∈ D, rsWeight D x * P.eval x = P.coeff (D.card - 1) := by
  rw [Lagrange.coeff_eq_sum (s := D) (v := id) (Set.injOn_id _) hP]
  refine sum_congr rfl fun x _ => ?_
  simp only [id, rsWeight, div_eq_mul_inv]
  ring

/-- `RS[F, D, k] ⊆ GRS(D, v, |D| − k)`. -/
theorem rsCode_subset_grsCode (D : Finset F) (k : ℕ) :
    RSCode F D k ⊆ (grsCode D (rsWeight D) (D.card - k) : Set (↥D → F)) := by
  intro f hf'
  obtain ⟨p, hp, hf⟩ := hf'
  show ∀ j < D.card - k, synd D (rsWeight D) f j = 0
  intro j hj
  have hlow : ∀ m, k + j ≤ m → (p * X ^ j).coeff m = 0 := by
    intro m hm
    rw [coeff_mul_X_pow', if_pos (by omega)]
    exact (degree_lt_iff_coeff_zero p k).mp hp _ (by omega)
  have hdeg : (p * X ^ j).degree < ((D.card : ℕ) : WithBot ℕ) :=
    (degree_lt_iff_coeff_zero _ _).mpr fun m hm => hlow m (by omega)
  have hsum := sum_rsWeight_eval D hdeg
  simp only [eval_mul, eval_pow, eval_X] at hsum
  have hrw : synd D (rsWeight D) f j = ∑ x ∈ D, rsWeight D x * (p.eval x * x ^ j) := by
    rw [synd_apply, ← sum_coe_sort D (fun x => rsWeight D x * (p.eval x * x ^ j))]
    refine sum_congr rfl fun x _ => ?_
    rw [hf x]
    ring
  rw [hrw, hsum]
  exact hlow _ (by omega)

/-- `GRS(D, v, |D| − k) ⊆ RS[F, D, k]` for `k ≤ |D|`: the triangular argument on the coefficients of the
interpolant. -/
theorem grsCode_subset_rsCode (D : Finset F) {k : ℕ} (hk : k ≤ D.card) :
    (grsCode D (rsWeight D) (D.card - k) : Set (↥D → F)) ⊆ RSCode F D k := by
  intro f hf
  set g : F → F := fun y => if h : y ∈ D then f ⟨y, h⟩ else 0 with hg
  set P : F[X] := Lagrange.interpolate D id g with hP
  have hPdeg : P.degree < ((D.card : ℕ) : WithBot ℕ) := Lagrange.degree_interpolate_lt _ (Set.injOn_id _)
  have hPeval : ∀ x : ↥D, P.eval (x : F) = f x := by
    intro x
    have := Lagrange.eval_interpolate_at_node g (s := D) (v := id) (Set.injOn_id _) x.2
    simpa [hP, hg] using this
  -- claim(i): all coefficients of index `≥ |D| − i` vanish, for `i ≤ |D| − k`
  have claim : ∀ i, i ≤ D.card - k → ∀ m, D.card - i ≤ m → P.coeff m = 0 := by
    intro i
    induction i with
    | zero => intro _ m hm; exact (degree_lt_iff_coeff_zero P _).mp hPdeg m (by omega)
    | succ i ih =>
      intro hi m hm
      have ih' := ih (by omega)
      by_cases hm' : D.card - i ≤ m
      · exact ih' m hm'
      · have hmeq : m = D.card - 1 - i := by omega
        have hdeg : (P * X ^ i).degree < ((D.card : ℕ) : WithBot ℕ) := by
          refine (degree_lt_iff_coeff_zero _ _).mpr fun m' hm'' => ?_
          rw [coeff_mul_X_pow']
          split_ifs with h
          · exact ih' _ (by omega)
          · rfl
        have hsy : ∑ x ∈ D, rsWeight D x * (P.eval x * x ^ i) = 0 := by
          have h0 : synd D (rsWeight D) f i = 0 := hf i (by omega)
          rw [synd_apply] at h0
          rw [← sum_coe_sort D (fun x => rsWeight D x * (P.eval x * x ^ i)), ← h0]
          refine sum_congr rfl fun x _ => ?_
          rw [hPeval x]
          ring
        have hsum := sum_rsWeight_eval D hdeg
        simp only [eval_mul, eval_pow, eval_X] at hsum
        rw [hsy, coeff_mul_X_pow', if_pos (by omega)] at hsum
        rw [hmeq, show D.card - 1 - i = D.card - 1 - i from rfl]
        exact hsum.symm
  refine ⟨P, (degree_lt_iff_coeff_zero P k).mpr fun m hm => claim (D.card - k) le_rfl m
    (by omega), fun x => (hPeval x).symm⟩

/-- **`RS[F, D, k]` is the generalized Reed–Solomon code with parity checks
`Σ_x v(x) f(x) x^j = 0`, `j < |D| − k`** (`k ≤ |D|`). -/
theorem rsCode_eq_grsCode (D : Finset F) {k : ℕ} (hk : k ≤ D.card) :
    RSCode F D k = (grsCode D (rsWeight D) (D.card - k) : Set (↥D → F)) :=
  Set.Subset.antisymm (rsCode_subset_grsCode D k) (grsCode_subset_rsCode D hk)

/-- `RS[F, D, k]` as a submodule: the GRS code with the RS weights and `|D| − k` checks. -/
noncomputable abbrev rsSub (D : Finset F) (k : ℕ) : Submodule F (↥D → F) :=
  grsCode D (rsWeight D) (D.card - k)

theorem coe_rsSub (D : Finset F) {k : ℕ} (hk : k ≤ D.card) :
    (rsSub D k : Set (↥D → F)) = RSCode F D k :=
  (rsCode_eq_grsCode D hk).symm

/-- **Sylvester's key equation for Reed–Solomon codes.**  A word `f` on `D` agrees with `RS[F, D, k]`
off the error set `T` iff `Σ_i [X^i]σ_T · s_{i+j}(f) = 0` for all `j` with `j + |T| < |D| − k`. -/
theorem rs_key_equation (D : Finset F) {k : ℕ} (hk : k ≤ D.card) (T : Finset ↥D) (f : ↥D → F) :
    AgreesOn (RSCode F D k) Tᶜ f ↔
      ∀ j, j + T.card < D.card - k → win (locator (pts T)) (synd D (rsWeight D) f) j = 0 := by
  rw [rsCode_eq_grsCode D hk]
  exact grs_key_equation D _ _ (fun _ _ => rsWeight_ne_zero D) T f

/-- **Bad ⟺ rank exactly one, Reed–Solomon.**  Some challenge `γ` is bad for the line `u + γ w` with
error set `T` (Def. 4.3) iff the window `[U; W]` of `σ_T` (`U_j`, `W_j` the windows of the syndromes of
`u`, `w`, `j + |T| < |D| − k`) has a nonzero `w`-row and all `2 × 2` minors vanish. -/
theorem exists_rs_badAt_iff (D : Finset F) (k : ℕ) (T : Finset ↥D) (u w : ↥D → F) :
    (∃ γ, BadAt (rsSub D k) T u w γ) ↔
      ((∃ j, j + T.card < D.card - k ∧ win (locator (pts T)) (synd D (rsWeight D) w) j ≠ 0) ∧
        ∀ i j, i + T.card < D.card - k → j + T.card < D.card - k →
          win (locator (pts T)) (synd D (rsWeight D) u) i *
              win (locator (pts T)) (synd D (rsWeight D) w) j =
            win (locator (pts T)) (synd D (rsWeight D) u) j *
              win (locator (pts T)) (synd D (rsWeight D) w) i) :=
  exists_grs_badAt_iff D _ _ (fun _ _ => rsWeight_ne_zero D) T u w

/-- **`d(RS[F, D, k]) ≥ |D| − k + 1`**: a nonzero codeword has more than `|D| − k` nonzero entries. -/
theorem rs_distGT (D : Finset F) {k : ℕ} (hk : k ≤ D.card) :
    DistGT (rsSub D k) (D.card - k) := by
  intro c hc hcard
  have hcRS : c ∈ RSCode F D k := by
    rw [rsCode_eq_grsCode D hk]
    exact hc
  obtain ⟨p, hp, hcp⟩ := hcRS
  -- the zeros of `c` number at least `k`, so `p` vanishes on `≥ k` points
  set Z : Finset ↥D := univ.filter fun i => c i = 0 with hZ
  have hZcard : k ≤ Z.card := by
    have h := card_filter_add_card_filter_not (s := (univ : Finset ↥D)) (fun i => c i = 0)
    rw [card_univ, Fintype.card_coe, ← hZ] at h
    simp only [ne_eq] at hcard
    omega
  have hp0 : p = 0 := by
    refine eq_zero_of_degree_lt_of_eval_finset_eq_zero (s := pts Z) ?_ ?_
    · rw [card_pts]
      exact lt_of_lt_of_le hp (by exact_mod_cast hZcard)
    · intro x hx
      obtain ⟨y, hy, rfl⟩ := mem_map.mp hx
      simp only [Function.Embedding.coe_subtype]
      rw [← hcp y]
      exact (mem_filter.mp hy).2
  funext i
  rw [hcp i, hp0, eval_zero, Pi.zero_apply]

open scoped Classical in
/-- **One-point dichotomy for Reed–Solomon codes** (margin `a ≥ 2`: `|T₀| + 3 ≤ |D| − k`). -/
theorem rs_one_point_dichotomy (D : Finset F) {k : ℕ} (hk : k ≤ D.card) (T₀ : Finset ↥D)
    (ha : T₀.card + 3 ≤ D.card - k) (u w : ↥D → F) :
    (T₀ᶜ.filter fun x => ∃ γ, BadAt (rsSub D k) (insert x T₀) u w γ).card
        ≤ 2 ∨
      (∃ γ, BadAt (rsSub D k) T₀ u w γ) ∨
      PairAgreesOn (RSCode F D k) T₀ᶜ u w ∨
      AgreesOn (RSCode F D k) T₀ᶜ w := by
  have hd : DistGT (rsSub D k) (T₀.card + 3) := by
    intro c hc hcard
    exact rs_distGT D hk c hc (hcard.trans ha)
  have h := one_point_dichotomy _ T₀ hd u w
  rwa [coe_rsSub D hk] at h

open scoped Classical in
/-- **Padding for Reed–Solomon codes** (`|T₀| + 2 ≤ |D| − k`): a bad error set `T₀` with challenge `γ`
stays bad with the same `γ` after adding any point outside it, with at most one exception. -/
theorem rs_padding (D : Finset F) {k : ℕ} (hk : k ≤ D.card) (T₀ : Finset ↥D)
    (ha : T₀.card + 2 ≤ D.card - k) {u w : ↥D → F} {γ : F}
    (hbad : BadAt (rsSub D k) T₀ u w γ) :
    (T₀ᶜ.filter fun x => ¬ BadAt (rsSub D k) (insert x T₀) u w γ).card
      ≤ 1 := by
  have hd : DistGT (rsSub D k) (T₀.card + 2) := by
    intro c hc hcard
    exact rs_distGT D hk c hc (hcard.trans ha)
  exact padding _ T₀ hd hbad

end Proxigap.Apolar
