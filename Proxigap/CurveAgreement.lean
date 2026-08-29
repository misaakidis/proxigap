/-
Proxigap: correlated agreement and proximity gaps for **curves**, in the
unique-decoding regime.

`Proxigap.CurveDecoding` defines the degree-`ℓ` curve family
`u(γ) = ∑_{j≤ℓ} γ^j·u_j` of [GGSW26]/[GG25] (the `ℱ_curves` of [ABF26] §1)
and `Proxigap.CurveDichotomy` supplies its pointwise algebra.  This module
supplies the quantitative half, for `δ` below the unique-decoding radius.

The curve family is not an abstraction: it is what deployed provers run.

* **FRI at folding factor `2^t`.** A round writes
  `f(x) = ∑_{j<2^t} x^j·f_j(x^{2^t})` and folds to `∑_j γ^j·f_j` — a
  degree-`(2^t − 1)` curve driven by **one** challenge, not `2^t` independent
  ones.
* **AIR.** The composition polynomial batches the constraint quotients as
  `∑_j α^j·q_j` — a curve of degree `#constraints − 1`.

**Results.**  For a linear code with minimum relative distance `δ_min`, at
`(ℓ+2)·δ < δ_min`:

* `curveCAErrorLE_ud` — correlated agreement for curves with **no proximity
  loss** (`δ_int = δ_fld = δ`) and error `ℓ·n/|F|`;
* `curvePGErrorLE_ud` — the honest proximity-gap dichotomy for curves, same
  error;
* `caErrorLE_ud_noloss`, `pgErrorLE_ud` — the `ℓ = 1` specializations, which
  are already sharper than `caErrorLE_rvw` (whose conclusion carries the
  `(δ, 2δ)` proximity loss).

**Honest scope.**  This is the sub-band `δ < δ_min/(ℓ+2)`, not the full
unique-decoding radius `δ_min/2`.  It reaches the *constant* of [BCIKS20]
Thm 1.5 (`ℓ·ε` with `ε = n/|F|`) on a smaller band, by an elementary
argument — and in the sharp form `ℓ(⌊δn⌋+1)`, which
`experiments/curve_batching_ud.py` attains exactly.

The **radius** restriction is lifted by `Proxigap.CurveUniqueDecoding` and
`Proxigap.CurveUDCard`, which reach `δ < δ_min/2` for every arity by the
formal Berlekamp–Welch route, at a worse constant
(`(e+1)((k+2)ℓ(e+1)+ℓ)`).  Neither band supersedes the other and both are
kept.  Nothing in either touches the Johnson radius, capacity, or either
grand challenge's `δ*`.

Standard axioms only; the new mathlib input is `Mathlib.LinearAlgebra.Lagrange`
(interpolation in the *challenge* variable, which is what replaces the
explicit `2 × 2` solve of `pairCloseTo_two_mul_of_two_folds`).
-/
import Proxigap.CurveDecoding
import Proxigap.CurveDichotomy
import Proxigap.ProximityGap
import Proxigap.Interleaving
import Mathlib.LinearAlgebra.Lagrange

namespace Proxigap

open Finset Polynomial

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {ℓ : ℕ}

/-! ### Curve coefficient tuples

A curve is given by its `ℓ+1` coefficient words `u : Fin (ℓ+1) → (ι → F)`.
Distances between coefficient tuples are measured through the transpose
`curveTuple`, which lands in `ι → Fin (ℓ+1) → F` — the encoding used by
`Proxigap.interleave`, so the interleaved-code API applies verbatim. -/

/-- The interleaved (transposed) form of a curve's coefficient words:
`curveTuple u i j = u j i`. -/
def curveTuple (u : Fin (ℓ + 1) → (ι → F)) : ι → Fin (ℓ + 1) → F :=
  fun i j => u j i

omit [Fintype ι] [DecidableEq ι] [Field F] [Fintype F] [DecidableEq F] in
/-- `curveTuple` lands in the interleaved code exactly when every coefficient
word is a codeword. -/
theorem curveTuple_mem_interleave (C : Set (ι → F)) (u : Fin (ℓ + 1) → (ι → F)) :
    curveTuple u ∈ interleave C (ℓ + 1) ↔ ∀ j, u j ∈ C := Iff.rfl

omit [DecidableEq ι] [Field F] [Fintype F] in
/-- A single coefficient word is at most as far from its partner as the whole
tuple (`relDist_row_le_of_interleave` in curve coordinates). -/
theorem relDist_coeff_le_curveTuple (u c : Fin (ℓ + 1) → (ι → F)) (j : Fin (ℓ + 1)) :
    relDist (u j) (c j) ≤ relDist (curveTuple u) (curveTuple c) :=
  relDist_row_le_of_interleave (curveTuple u) (curveTuple c) j

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- Curve evaluation in the `γ^j · u_j` order of `Proxigap.CurveDichotomy`
(`curveEval` itself is written `u_j · γ^j`). -/
theorem curveEval_apply (u : Fin (ℓ + 1) → (ι → F)) (γ : F) (i : ι) :
    curveEval u γ i = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * u j i := by
  simp only [curveEval]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- A curve point is the corresponding `F`-linear combination of the
coefficient words. -/
theorem curveEval_eq_sum_smul (u : Fin (ℓ + 1) → (ι → F)) (γ : F) :
    curveEval u γ = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) • u j := by
  funext i
  simp only [curveEval, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  exact Finset.sum_congr rfl fun j _ => mul_comm _ _

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- **A codeword curve stays in the code.**  Every point of a curve whose
coefficient words are codewords is a codeword — this is exactly the
linearity that makes the proximity-gap dichotomy possible. -/
theorem curveEval_mem (C : Submodule F (ι → F)) {u : Fin (ℓ + 1) → (ι → F)}
    (hu : ∀ j, u j ∈ C) (γ : F) : curveEval u γ ∈ C := by
  rw [curveEval_eq_sum_smul]
  exact Submodule.sum_mem _ fun j _ => Submodule.smul_mem _ _ (hu j)

/-- The coefficient tuple `(u_0, …, u_ℓ)` is `δ`-close to `C^{≡ℓ+1}`.
The `ℓ = 1` case is `PairCloseTo` (see `tupleCloseTo_two_iff`). -/
def TupleCloseTo (C : Set (ι → F)) (δ : ℚ) (u : Fin (ℓ + 1) → (ι → F)) : Prop :=
  ∃ c : Fin (ℓ + 1) → (ι → F), (∀ j, c j ∈ C) ∧
    relDist (curveTuple u) (curveTuple c) ≤ δ

/-- The coefficient tuple agrees with a codeword tuple everywhere on `S`.
The `ℓ = 1` case is `PairAgreesOn`. -/
def TupleAgreesOn (C : Set (ι → F)) (S : Finset ι) (u : Fin (ℓ + 1) → (ι → F)) : Prop :=
  ∃ c : Fin (ℓ + 1) → (ι → F), (∀ j, c j ∈ C) ∧ ∀ i ∈ S, ∀ j, u j i = c j i

omit [DecidableEq ι] [Field F] [Fintype F] in
/-- Agreement on a large enough set is closeness (the tuple analogue of
`pairCloseTo_of_pairAgreesOn`). -/
theorem tupleCloseTo_of_tupleAgreesOn {C : Set (ι → F)} {S : Finset ι} {δ : ℚ}
    {u : Fin (ℓ + 1) → (ι → F)} (hδ0 : 0 ≤ δ)
    (hcard : (1 - δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ))
    (h : TupleAgreesOn C S u) : TupleCloseTo C δ u := by
  obtain ⟨c, hc, hag⟩ := h
  exact ⟨c, hc, relDist_le_of_eqOn hδ0 hcard fun i hi => funext fun j => hag i hi j⟩

/-! ### Curve correlated-agreement error -/

/-- Bad-event fraction of Definition 4.1 of [ABF26] with the line family
replaced by degree-`ℓ` curves: the fraction of challenges `γ` at which the
curve point is `δ_fld`-close to `C` while the *whole* coefficient tuple is
farther than `δ_int` from `C^{≡ℓ+1}`. -/
noncomputable def curveCABadFrac (C : Set (ι → F)) (δfld δint : ℚ)
    (u : Fin (ℓ + 1) → (ι → F)) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F =>
        CloseTo C δfld (curveEval u γ) ∧ ¬ TupleCloseTo C δint u).card : ℚ) /
      (Fintype.card F : ℚ)

/-- `ε_ca^{(ℓ)}(C, δ_fld, δ_int) ≤ ε` — the curve analogue of `CAErrorLE`. -/
def CurveCAErrorLE (C : Set (ι → F)) (ℓ : ℕ) (δfld δint ε : ℚ) : Prop :=
  ∀ u : Fin (ℓ + 1) → (ι → F), curveCABadFrac C δfld δint u ≤ ε

/-- `ε_ca^{(ℓ)}(C, δ_fld, δ_int) ≥ ε` — the curve analogue of `CAErrorGE`. -/
def CurveCAErrorGE (C : Set (ι → F)) (ℓ : ℕ) (δfld δint ε : ℚ) : Prop :=
  ∃ u : Fin (ℓ + 1) → (ι → F), ε ≤ curveCABadFrac C δfld δint u

/-! ### Step 1: intersecting many agreement sets -/

omit [Field F] [Fintype F] [DecidableEq F] in
/-- Intersecting the agreement sets of `|s|` pairs: if every pair is
`δ`-close, the coordinates where **all** of them agree still form a set of
size `≥ (1 − |s|·δ)·n`.  The `|s| = 2` case is the `S₁ ∩ S₂` step of
`pairCloseTo_two_mul_of_two_folds`. -/
theorem exists_common_agreeSet {α : Type*} [DecidableEq α]
    (s : Finset F) (f g : F → (ι → α)) {δ : ℚ}
    (h : ∀ γ ∈ s, relDist (f γ) (g γ) ≤ δ) :
    ∃ S : Finset ι,
      (1 - (s.card : ℚ) * δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
      ∀ i ∈ S, ∀ γ ∈ s, f γ i = g γ i := by
  classical
  set D : F → Finset ι := fun γ => univ.filter fun i => f γ i ≠ g γ i with hD
  have hDcard : ∀ γ ∈ s, ((D γ).card : ℚ) ≤ δ * (Fintype.card ι : ℚ) := by
    intro γ hγ
    rcases Nat.eq_zero_or_pos (Fintype.card ι) with hz | hpos
    · have hle : (D γ).card ≤ Fintype.card ι := by
        simpa [hD, Finset.card_univ] using Finset.card_le_card (Finset.filter_subset
          (fun i => f γ i ≠ g γ i) (univ : Finset ι))
      rw [hz] at hle
      have h0 : (D γ).card = 0 := Nat.le_zero.mp hle
      rw [h0, hz]
      norm_num
    · have hq : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hpos
      have hrel := h γ hγ
      rw [relDist_eq_div, div_le_iff₀ hq] at hrel
      simpa [hD] using hrel
  have hBle : ((s.biUnion D).card : ℚ) ≤ (s.card : ℚ) * (δ * (Fintype.card ι : ℚ)) := by
    calc ((s.biUnion D).card : ℚ) ≤ ((∑ γ ∈ s, (D γ).card : ℕ) : ℚ) := by
          exact_mod_cast Finset.card_biUnion_le
      _ = ∑ γ ∈ s, ((D γ).card : ℚ) := by push_cast; ring
      _ ≤ ∑ γ ∈ s, (δ * (Fintype.card ι : ℚ)) := Finset.sum_le_sum hDcard
      _ = (s.card : ℚ) * (δ * (Fintype.card ι : ℚ)) := by
          rw [Finset.sum_const, nsmul_eq_mul]
  refine ⟨(s.biUnion D)ᶜ, ?_, ?_⟩
  · have hsub : (s.biUnion D).card ≤ Fintype.card ι := by
      simpa [Finset.card_univ] using Finset.card_le_univ (s.biUnion D)
    have hcompl : (((s.biUnion D)ᶜ).card : ℚ)
        = (Fintype.card ι : ℚ) - ((s.biUnion D).card : ℚ) := by
      rw [Finset.card_compl]
      exact Nat.cast_sub hsub
    rw [hcompl]
    nlinarith [hBle]
  · intro i hi γ hγ
    rw [Finset.mem_compl] at hi
    have hiD : i ∉ D γ := fun hiD => hi (Finset.mem_biUnion.mpr ⟨γ, hγ, hiD⟩)
    simpa [hD] using hiD

/-! ### Step 2: curve interpolation — `ℓ+1` good challenges pin the tuple -/

omit [Fintype F] in
/-- **Curve interpolation.**  If `ℓ+1` *distinct* challenges `γ ∈ s` each
carry the curve point `u(γ)` to within `δ` of a codeword `c γ`, then the
coefficient tuple agrees with a *codeword* tuple on a set of size
`≥ (1 − (ℓ+1)·δ)·n`.

The witnessing tuple is the Lagrange interpolant of the decoded codewords in
the challenge variable: its `j`-th entry is `∑_{t∈s} λ_{t,j}·c_t` with
`λ_{t,j}` the `j`-th coefficient of the `t`-th Lagrange basis polynomial, an
`F`-linear combination of codewords and hence a codeword.

Generalizes `pairCloseTo_two_mul_of_two_folds` (`ℓ = 1`, where the
interpolation is the explicit `2 × 2` solve `g₂ = (γ₁−γ₂)⁻¹(c₁−c₂)`,
`g₁ = c₁ − γ₁·g₂`). -/
theorem exists_tupleAgreesOn_of_curve_challenges
    (C : Submodule F (ι → F)) (δ : ℚ) (u : Fin (ℓ + 1) → (ι → F))
    (s : Finset F) (hs : s.card = ℓ + 1) (c : F → (ι → F))
    (hc : ∀ γ ∈ s, c γ ∈ C)
    (hclose : ∀ γ ∈ s, relDist (curveEval u γ) (c γ) ≤ δ) :
    ∃ g : Fin (ℓ + 1) → (ι → F), (∀ j, g j ∈ C) ∧
      ∃ S : Finset ι,
        (1 - ((ℓ : ℚ) + 1) * δ) * (Fintype.card ι : ℚ) ≤ (S.card : ℚ) ∧
        ∀ i ∈ S, ∀ j, u j i = g j i := by
  classical
  obtain ⟨S, hScard, hSag⟩ :=
    exists_common_agreeSet (ι := ι) s (fun γ => curveEval u γ) c hclose
  rw [hs] at hScard
  refine ⟨fun j => ∑ t ∈ s, (Lagrange.basis s id t).coeff (j : ℕ) • c t, ?_, S, ?_, ?_⟩
  · intro j
    exact Submodule.sum_mem _ fun t ht => Submodule.smul_mem _ _ (hc t ht)
  · push_cast at hScard ⊢
    linarith
  · intro i hi j
    -- the coefficient polynomial of the curve at coordinate `i`
    set P : F[X] := ∑ m : Fin (ℓ + 1), Polynomial.C (u m i) * X ^ (m : ℕ) with hP
    have hnd : P.natDegree ≤ ℓ := by
      rw [hP]; exact curvePoly_natDegree_le ℓ fun m => u m i
    have hdeg : P.degree < (s.card : ℕ) := by
      rw [hs]
      calc P.degree ≤ (P.natDegree : WithBot ℕ) := Polynomial.degree_le_natDegree
        _ ≤ ((ℓ : ℕ) : WithBot ℕ) := by exact_mod_cast hnd
        _ < (((ℓ + 1 : ℕ)) : WithBot ℕ) := by exact_mod_cast Nat.lt_succ_self ℓ
    have hev : ∀ t ∈ s, P.eval (id t) = c t i := by
      intro t ht
      rw [hP, id_eq, ← curveVal_eq_eval, ← curveEval_apply u t i]
      exact hSag i hi t ht
    have hPeq : P = Lagrange.interpolate s id (fun t => c t i) :=
      Lagrange.eq_interpolate_of_eval_eq (r := fun t => c t i)
        (hvs := Set.injOn_id _) (degree_f_lt := hdeg) (eval_f := hev)
    have hcoeff : P.coeff (j : ℕ)
        = ∑ t ∈ s, c t i * (Lagrange.basis s id t).coeff (j : ℕ) := by
      rw [hPeq, Lagrange.interpolate_apply, finsetSum_coeff]
      exact Finset.sum_congr rfl fun t _ => by rw [coeff_C_mul]
    have hu : P.coeff (j : ℕ) = u j i := by
      rw [hP]; exact curvePoly_coeff ℓ (fun m => u m i) j
    rw [← hu, hcoeff]
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    exact Finset.sum_congr rfl fun t _ => mul_comm _ _

/-! ### Step 3: the curve challenge cap -/

omit [DecidableEq ι] in
/-- **Curve challenge cap.**  If the coefficient tuple is strictly farther
than `δ` from the codeword tuple `(c_0, …, c_ℓ)`, then at most `ℓ·n`
challenges make the curve point `δ`-close to the corresponding point of the
codeword curve.

Each good challenge must be explained by a coordinate at which the two
tuples differ, and at such a coordinate the value equation is a nonzero
polynomial of degree `≤ ℓ` in the challenge — so the explanation map is at
most `ℓ`-to-one.  This is the summed form of the sporadic challenge cap
`∑_γ spor_γ ≤ ℓ·(n − |Z|)` promised by `card_agree_challenges_le`; `ℓ = 1`
is `card_fold_line_close_le`. -/
theorem card_fold_curve_close_le (u c : Fin (ℓ + 1) → (ι → F)) (δ : ℚ)
    (hη : δ < relDist (curveTuple u) (curveTuple c)) :
    (univ.filter fun γ : F =>
      relDist (curveEval u γ) (curveEval c γ) ≤ δ).card ≤ ℓ * Fintype.card ι := by
  classical
  set D : Finset ι := univ.filter fun i => curveTuple u i ≠ curveTuple c i with hD
  set R : ι → Finset F := fun i => univ.filter fun γ : F =>
      ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * (u j i - c j i) = 0 with hR
  have hsub : (univ.filter fun γ : F => relDist (curveEval u γ) (curveEval c γ) ≤ δ)
      ⊆ D.biUnion R := by
    intro γ hγ
    have hle : relDist (curveEval u γ) (curveEval c γ) ≤ δ := (mem_filter.mp hγ).2
    by_contra hnot
    have hall : ∀ i ∈ D, curveEval u γ i ≠ curveEval c γ i := by
      intro i hi hEq
      refine hnot (Finset.mem_biUnion.mpr ⟨i, hi, ?_⟩)
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      have h1 : ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * u j i
          = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * c j i := by
        rw [← curveEval_apply u γ i, ← curveEval_apply c γ i]; exact hEq
      rw [← sub_eq_zero, ← Finset.sum_sub_distrib] at h1
      rw [← h1]
      exact Finset.sum_congr rfl fun j _ => by ring
    have hDsub : D ⊆ univ.filter fun i => curveEval u γ i ≠ curveEval c γ i :=
      fun i hi => mem_filter.mpr ⟨mem_univ _, hall i hi⟩
    have hmono : relDist (curveTuple u) (curveTuple c)
        ≤ relDist (curveEval u γ) (curveEval c γ) := by
      rw [relDist_eq_div, relDist_eq_div]
      exact div_le_div_of_nonneg_right (by exact_mod_cast card_le_card hDsub)
        (by positivity)
    linarith
  have hRcard : ∀ i ∈ D, (R i).card ≤ ℓ := by
    intro i hi
    have hne : (fun j => u j i) ≠ (fun j => c j i) := (mem_filter.mp hi).2
    have hane : (fun j => u j i - c j i) ≠ (0 : Fin (ℓ + 1) → F) := by
      intro h
      refine hne (funext fun j => ?_)
      have hj := congrFun h j
      simpa [sub_eq_zero] using hj
    exact card_curve_roots_le ℓ (fun j => u j i - c j i) hane (R i)
      fun γ hγ => (mem_filter.mp hγ).2
  calc (univ.filter fun γ : F =>
          relDist (curveEval u γ) (curveEval c γ) ≤ δ).card
      ≤ (D.biUnion R).card := Finset.card_le_card hsub
    _ ≤ ∑ i ∈ D, (R i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ D, ℓ := Finset.sum_le_sum hRcard
    _ = D.card * ℓ := by rw [Finset.sum_const, smul_eq_mul]
    _ ≤ Fintype.card ι * ℓ :=
        Nat.mul_le_mul_right ℓ (by simpa [Finset.card_univ] using Finset.card_le_univ D)
    _ = ℓ * Fintype.card ι := Nat.mul_comm _ _

omit [DecidableEq ι] in
/-- **Sharp curve challenge cap.**  The same hypothesis as
`card_fold_curve_close_le`, but counted by incidences instead of by
coordinates: at most `ℓ·(⌊δ·n⌋ + 1)` challenges bring the curve points within
`δ`.

Write `e = ⌊δ·n⌋` for the absolute error budget and `D` for the
tuple-disagreement set, so `|D| ≥ e + 1`.  A good challenge `γ` may miss at
most `e` coordinates of `D`, so it must *annihilate* at least `|D| − e` of
the difference polynomials; each of those polynomials is annihilated by at
most `ℓ` challenges.  Double counting the incidences gives
`|G|·(|D| − e) ≤ ℓ·|D|`, and `|D| ≥ e+1` turns that into `|G| ≤ ℓ·(e+1)`.

This is sharp: `experiments/curve_batching_ud.py` attains `ℓ·(e+1)` exactly,
with a codeword tuple corrupted on `e+1` coordinates whose difference
polynomials have pairwise disjoint root sets. -/
theorem card_fold_curve_close_le_sharp (u c : Fin (ℓ + 1) → (ι → F)) (δ : ℚ)
    (hδ0 : 0 ≤ δ) (hη : δ < relDist (curveTuple u) (curveTuple c)) :
    (univ.filter fun γ : F =>
      relDist (curveEval u γ) (curveEval c γ) ≤ δ).card
      ≤ ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) := by
  classical
  set e : ℕ := ⌊δ * (Fintype.card ι : ℚ)⌋₊ with he
  set D : Finset ι := univ.filter fun i => curveTuple u i ≠ curveTuple c i with hD
  set G : Finset F := univ.filter fun γ : F =>
    relDist (curveEval u γ) (curveEval c γ) ≤ δ with hG
  set Pr : F → ι → Prop := fun γ i =>
    ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * (u j i - c j i) = 0 with hPr
  -- the coordinatewise difference of the folds is the difference polynomial
  have hdiff : ∀ (γ : F) (i : ι),
      curveEval u γ i - curveEval c γ i
        = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * (u j i - c j i) := by
    intro γ i
    rw [curveEval_apply, curveEval_apply, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  have hn : 0 < Fintype.card ι := by
    by_contra hcon
    have hz : Fintype.card ι = 0 := Nat.le_zero.mp (Nat.not_lt.mp hcon)
    rw [relDist_eq_div, hz] at hη
    simp only [Nat.cast_zero, div_zero] at hη
    linarith
  have hnQ : (0 : ℚ) < (Fintype.card ι : ℚ) := by exact_mod_cast hn
  have hδn0 : (0 : ℚ) ≤ δ * (Fintype.card ι : ℚ) := by positivity
  -- (b) the disagreement set exceeds the error budget
  have hDcard : e + 1 ≤ D.card := by
    have hlt : δ * (Fintype.card ι : ℚ) < (D.card : ℚ) := by
      rw [relDist_eq_div] at hη
      rw [lt_div_iff₀ hnQ] at hη
      exact hη
    exact Nat.succ_le_of_lt ((Nat.floor_lt hδn0).mpr hlt)
  obtain ⟨r, hr⟩ : ∃ r, D.card = e + r + 1 := ⟨D.card - e - 1, by omega⟩
  -- (c) each good challenge annihilates all but `e` of the difference polynomials
  have hrow : ∀ γ ∈ G, r + 1 ≤ (D.filter fun i => Pr γ i).card := by
    intro γ hγ
    have hle : relDist (curveEval u γ) (curveEval c γ) ≤ δ := (mem_filter.mp hγ).2
    have hmiss : (D.filter fun i => ¬ Pr γ i).card ≤ e := by
      have hsub : (D.filter fun i => ¬ Pr γ i)
          ⊆ univ.filter fun i => curveEval u γ i ≠ curveEval c γ i := by
        intro i hi
        refine mem_filter.mpr ⟨mem_univ _, fun hEq => (mem_filter.mp hi).2 ?_⟩
        show (∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * (u j i - c j i)) = 0
        rw [← hdiff γ i, hEq, sub_self]
      have hcast : ((univ.filter fun i => curveEval u γ i ≠ curveEval c γ i).card : ℚ)
          ≤ δ * (Fintype.card ι : ℚ) := by
        rw [relDist_eq_div, div_le_iff₀ hnQ] at hle
        exact hle
      exact le_trans (Finset.card_le_card hsub) (Nat.le_floor hcast)
    have hsplit := Finset.card_filter_add_card_filter_not
      (s := D) (p := fun i => Pr γ i)
    omega
  -- (d) each difference polynomial is annihilated by at most `ℓ` challenges
  have hcol : ∀ i ∈ D, (G.filter fun γ => Pr γ i).card ≤ ℓ := by
    intro i hi
    have hne : (fun j => u j i) ≠ (fun j => c j i) := (mem_filter.mp hi).2
    have hane : (fun j => u j i - c j i) ≠ (0 : Fin (ℓ + 1) → F) := by
      intro h
      refine hne (funext fun j => ?_)
      have hj := congrFun h j
      simpa [sub_eq_zero] using hj
    exact card_curve_roots_le ℓ (fun j => u j i - c j i) hane _
      fun γ hγ => (mem_filter.mp hγ).2
  -- double count the incidences
  have hswap : ∑ γ ∈ G, (D.filter fun i => Pr γ i).card
      = ∑ i ∈ D, (G.filter fun γ => Pr γ i).card := by
    simp_rw [Finset.card_filter]
    exact Finset.sum_comm
  have hlow : G.card * (r + 1) ≤ ∑ γ ∈ G, (D.filter fun i => Pr γ i).card := by
    simpa [smul_eq_mul] using Finset.card_nsmul_le_sum G _ (r + 1) hrow
  have hhigh : ∑ i ∈ D, (G.filter fun γ => Pr γ i).card ≤ D.card * ℓ := by
    simpa [smul_eq_mul] using Finset.sum_le_card_nsmul D _ ℓ hcol
  have hkey : G.card * (r + 1) ≤ ℓ * (e + 1) * (r + 1) := by
    have h1 : G.card * (r + 1) ≤ (e + r + 1) * ℓ := by
      rw [← hr]; exact le_trans (le_trans hlow (le_of_eq hswap)) hhigh
    have h2 : (e + r + 1) * ℓ ≤ ℓ * (e + 1) * (r + 1) := by
      have hexp : ℓ * (e + 1) * (r + 1) = (e + r + 1) * ℓ + ℓ * (e * r) := by ring
      rw [hexp]
      exact Nat.le_add_right _ _
    exact le_trans h1 h2
  exact Nat.le_of_mul_le_mul_right hkey (Nat.succ_pos r)

/-! ### Step 4: curve correlated agreement, with no proximity loss -/

omit [Fintype F] in
/-- **The structural core.**  For a linear code whose distinct codewords are
`≥ δmin` apart and `(ℓ+2)·δ < δmin`: if the coefficient tuple is *not*
`δ`-close to `C^{≡ℓ+1}`, then `ℓ+1` good challenges already produce a single
codeword tuple `g`, far from `u`, that explains **every** good challenge at
radius `δ`.

Note the radius is the same `δ` on both sides: unlike the RVW half-threshold
bound `caErrorLE_rvw`, there is **no proximity loss**.  The `(ℓ+1)δ` produced
by interpolation is removed by unique decoding — the interpolated codeword
curve is within `(ℓ+2)δ < δmin` of every decoded witness, hence equal to it.
Feeding `g` to a challenge cap gives the two counting corollaries below. -/
theorem exists_codeword_tuple_explaining
    (C : Submodule F (ι → F)) (δ δmin : ℚ) (hδ0 : 0 ≤ δ)
    (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c')
    (u : Fin (ℓ + 1) → (ι → F))
    (hfar : ¬ TupleCloseTo (C : Set (ι → F)) δ u)
    (T : Finset F) (hT : ∀ γ ∈ T, CloseTo (C : Set (ι → F)) δ (curveEval u γ))
    (hTge : ℓ + 1 ≤ T.card) :
    ∃ g : Fin (ℓ + 1) → (ι → F), (∀ j, g j ∈ C) ∧
      δ < relDist (curveTuple u) (curveTuple g) ∧
      ∀ γ ∈ T, relDist (curveEval u γ) (curveEval g γ) ≤ δ := by
  classical
  obtain ⟨s, hsT, hscard⟩ := Finset.exists_subset_card_eq hTge
  have hgood : ∀ γ ∈ s, ∃ z : ι → F, z ∈ (C : Set (ι → F)) ∧
      relDist (curveEval u γ) z ≤ δ := by
    intro γ hγ
    obtain ⟨z, hz1, hz2⟩ := hT γ (hsT hγ)
    exact ⟨z, hz1, hz2⟩
  choose! w hwC hwd using hgood
  obtain ⟨g, hgC, S, hScard, hSag⟩ :=
    exists_tupleAgreesOn_of_curve_challenges C δ u s hscard w hwC hwd
  -- the interpolant explains the curve everywhere, at radius `(ℓ+1)δ`
  have hℓ1 : (0 : ℚ) ≤ ((ℓ : ℚ) + 1) * δ := by positivity
  have hgfold : ∀ γ : F, relDist (curveEval u γ) (curveEval g γ) ≤ ((ℓ : ℚ) + 1) * δ := by
    intro γ
    refine relDist_le_of_eqOn hℓ1 hScard fun i hi => ?_
    rw [curveEval_apply, curveEval_apply]
    exact Finset.sum_congr rfl fun j _ => by rw [hSag i hi j]
  refine ⟨g, hgC, ?_, ?_⟩
  · exact lt_of_not_ge fun hd => hfar ⟨g, hgC, hd⟩
  · -- unique decoding identifies the interpolant with every decoded witness
    intro γ hγ
    obtain ⟨z, hzC, hzd⟩ := hT γ hγ
    have hgmem : curveEval g γ ∈ (C : Set (ι → F)) := curveEval_mem C hgC γ
    have hzg : z = curveEval g γ := by
      by_contra hne
      have hd := hdist z hzC (curveEval g γ) hgmem hne
      have h1 := relDist_triangle z (curveEval u γ) (curveEval g γ)
      have h2 : relDist z (curveEval u γ) = relDist (curveEval u γ) z :=
        relDist_comm z (curveEval u γ)
      linarith [hgfold γ, hzd, hd, htri]
    rw [← hzg]; exact hzd

/-- **The core unique-decoding curve bound, sharp form.**  If the coefficient
tuple is not `δ`-close to `C^{≡ℓ+1}`, then **any** set of challenges carrying
the curve into `C` has at most `ℓ·(⌊δ·n⌋ + 1)` elements.

This is the bound the measurement attains (`experiments/curve_batching_ud.py`);
`card_le_of_forall_curveCloseTo` is the weaker `ℓ·n` form, which is the shape
the literature states ([BCIKS20] Thm 1.5, error `ℓ·ε` with `ε = n/|F|`). -/
theorem card_le_of_forall_curveCloseTo_sharp
    (C : Submodule F (ι → F)) (δ δmin : ℚ) (hδ0 : 0 ≤ δ)
    (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c')
    (u : Fin (ℓ + 1) → (ι → F))
    (hfar : ¬ TupleCloseTo (C : Set (ι → F)) δ u)
    (T : Finset F) (hT : ∀ γ ∈ T, CloseTo (C : Set (ι → F)) δ (curveEval u γ)) :
    T.card ≤ ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) := by
  classical
  by_contra hcard
  have hlt : ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) < T.card := lt_of_not_ge hcard
  have hTge : ℓ + 1 ≤ T.card := by
    have h2 : ℓ ≤ ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) := by nlinarith
    exact Nat.succ_le_of_lt (Nat.lt_of_le_of_lt h2 hlt)
  obtain ⟨g, hgC, hfarg, hexp⟩ :=
    exists_codeword_tuple_explaining C δ δmin hδ0 htri hdist u hfar T hT hTge
  have hTsub : T ⊆ univ.filter fun γ : F =>
      relDist (curveEval u γ) (curveEval g γ) ≤ δ :=
    fun γ hγ => mem_filter.mpr ⟨mem_univ _, hexp γ hγ⟩
  have hbound := card_fold_curve_close_le_sharp u g δ hδ0 hfarg
  exact absurd (le_trans (Finset.card_le_card hTsub) hbound) (by omega)

/-- **The core unique-decoding curve bound, `ℓ·n` form.**  The shape of
[BCIKS20] Thm 1.5.  Sharpened by `card_le_of_forall_curveCloseTo_sharp`. -/
theorem card_le_of_forall_curveCloseTo
    (C : Submodule F (ι → F)) (δ δmin : ℚ) (hδ0 : 0 ≤ δ)
    (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c')
    (u : Fin (ℓ + 1) → (ι → F))
    (hfar : ¬ TupleCloseTo (C : Set (ι → F)) δ u)
    (T : Finset F) (hT : ∀ γ ∈ T, CloseTo (C : Set (ι → F)) δ (curveEval u γ)) :
    T.card ≤ ℓ * Fintype.card ι := by
  classical
  by_contra hcard
  have hlt : ℓ * Fintype.card ι < T.card := lt_of_not_ge hcard
  -- the degenerate case `n = 0` is impossible: there everything is `0`-close
  have hn : 0 < Fintype.card ι := by
    rcases Nat.eq_zero_or_pos (Fintype.card ι) with hz | hpos
    · exfalso
      refine hfar ⟨fun _ => 0, fun _ => C.zero_mem, ?_⟩
      have hzero : relDist (curveTuple u)
          (curveTuple (fun _ : Fin (ℓ + 1) => (0 : ι → F))) = 0 := by
        rw [relDist_eq_div, hz]
        simp
      rw [hzero]; exact hδ0
    · exact hpos
  have hTge : ℓ + 1 ≤ T.card := by
    have h2 : ℓ ≤ ℓ * Fintype.card ι := by nlinarith [hn]
    exact Nat.succ_le_of_lt (Nat.lt_of_le_of_lt h2 hlt)
  obtain ⟨g, hgC, hfarg, hexp⟩ :=
    exists_codeword_tuple_explaining C δ δmin hδ0 htri hdist u hfar T hT hTge
  have hTsub : T ⊆ univ.filter fun γ : F =>
      relDist (curveEval u γ) (curveEval g γ) ≤ δ :=
    fun γ hγ => mem_filter.mpr ⟨mem_univ _, hexp γ hγ⟩
  have hbound := card_fold_curve_close_le u g δ hfarg
  exact absurd (le_trans (Finset.card_le_card hTsub) hbound) (by omega)

omit [DecidableEq ι] in
/-- Packaging: any uniform cap `B` on the good-challenge set of a far tuple
is a curve correlated-agreement bound with error `B/|F|`, at equal radii. -/
theorem curveCAErrorLE_of_card_bound (C : Set (ι → F)) (ℓ : ℕ) (δ : ℚ) (B : ℕ)
    (hB : ∀ u : Fin (ℓ + 1) → (ι → F), ¬ TupleCloseTo C δ u →
      ∀ T : Finset F, (∀ γ ∈ T, CloseTo C δ (curveEval u γ)) → T.card ≤ B) :
    CurveCAErrorLE C ℓ δ δ ((B : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro u
  have hFpos : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  unfold curveCABadFrac
  rw [div_le_div_iff_of_pos_right hFpos]
  have hbound : (univ.filter fun γ : F =>
      CloseTo C δ (curveEval u γ) ∧ ¬ TupleCloseTo C δ u).card ≤ B := by
    by_cases hp : TupleCloseTo C δ u
    · have hempty : (univ.filter fun γ : F =>
          CloseTo C δ (curveEval u γ) ∧ ¬ TupleCloseTo C δ u) = ∅ :=
        filter_eq_empty_iff.mpr fun _ _ hγ => hγ.2 hp
      rw [hempty]
      simp
    · exact hB u hp _ fun γ hγ => (mem_filter.mp hγ).2.1
  exact_mod_cast hbound

omit [DecidableEq ι] in
/-- Packaging: the same cap gives the curve proximity-gap dichotomy.  The
`= 1` branch uses that a codeword curve is pointwise a codeword
(`curveEval_mem`), so one agreement set explains every challenge at once —
this is the curve analogue of `pgErrorLE_of_caErrorLE` (Fact 4.5). -/
theorem curvePGErrorLE_of_card_bound (C : Submodule F (ι → F)) (ℓ : ℕ) (δ : ℚ)
    (B : ℕ) (hδ0 : 0 ≤ δ)
    (hB : ∀ u : Fin (ℓ + 1) → (ι → F), ¬ TupleCloseTo (C : Set (ι → F)) δ u →
      ∀ T : Finset F, (∀ γ ∈ T, CloseTo (C : Set (ι → F)) δ (curveEval u γ)) →
        T.card ≤ B) :
    CurvePGErrorLE (C : Set (ι → F)) ℓ δ ((B : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro u
  by_cases hp : TupleCloseTo (C : Set (ι → F)) δ u
  · right
    obtain ⟨g, hgC, hd⟩ := hp
    obtain ⟨S, hcard, hagree⟩ := exists_agreeSet_of_relDist_le hd
    unfold curveCloseFrac
    have hall : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (curveEval u γ)) = univ := by
      refine Finset.eq_univ_iff_forall.mpr fun γ =>
        Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
      refine ⟨curveEval g γ, curveEval_mem C hgC γ,
        relDist_le_of_eqOn hδ0 hcard fun i hi => ?_⟩
      rw [curveEval_apply, curveEval_apply]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hij := congrFun (hagree i hi) j
      rw [show curveTuple u i j = u j i from rfl, show curveTuple g i j = g j i from rfl] at hij
      rw [hij]
    rw [hall, Finset.card_univ, div_self (by positivity)]
  · left
    refine le_trans (le_of_eq ?_)
      (curveCAErrorLE_of_card_bound (C : Set (ι → F)) ℓ δ B hB u)
    unfold curveCloseFrac curveCABadFrac
    have hfilter : (univ.filter fun γ : F =>
        CloseTo (C : Set (ι → F)) δ (curveEval u γ))
        = univ.filter fun γ : F =>
            CloseTo (C : Set (ι → F)) δ (curveEval u γ) ∧
              ¬ TupleCloseTo (C : Set (ι → F)) δ u :=
      Finset.filter_congr fun γ _ => (and_iff_left hp).symm
    rw [hfilter]

/-- **Curve correlated agreement in the unique-decoding regime, with no
proximity loss.**  `ε_ca^{(ℓ)}(C, δ, δ) ≤ ℓ·n/|F|` whenever `(ℓ+2)·δ < δmin`
— the shape of [BCIKS20] Thm 1.5.

For `ℓ = 1` this is `caErrorLE_ud_noloss`: the equal-radius statement that
`caErrorLE_rvw` (error `1/|F|`, but only at interior radius `2δ`) does not
give, and it is what makes the honest proximity-gap dichotomy
`curvePGErrorLE_ud` available.  Sharpened by `curveCAErrorLE_ud_sharp`. -/
theorem curveCAErrorLE_ud (C : Submodule F (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CurveCAErrorLE (C : Set (ι → F)) ℓ δ δ
      ((ℓ * Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curveCAErrorLE_of_card_bound (C : Set (ι → F)) ℓ δ (ℓ * Fintype.card ι)
    fun u hfar T hT => card_le_of_forall_curveCloseTo C δ δmin hδ0 htri hdist u hfar T hT
  simpa using h

/-- **Sharp curve correlated agreement.**  `ε_ca^{(ℓ)}(C, δ, δ) ≤ ℓ·(⌊δn⌋+1)/|F|`
— the bound the measurement attains, better than `curveCAErrorLE_ud` by a
factor `≈ 1/δ`. -/
theorem curveCAErrorLE_ud_sharp (C : Submodule F (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CurveCAErrorLE (C : Set (ι → F)) ℓ δ δ
      ((ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curveCAErrorLE_of_card_bound (C : Set (ι → F)) ℓ δ
    (ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1))
    fun u hfar T hT =>
      card_le_of_forall_curveCloseTo_sharp C δ δmin hδ0 htri hdist u hfar T hT
  simpa using h

/-- **The curve proximity gap in the unique-decoding regime.**  For
`(ℓ+2)·δ < δmin`, every degree-`ℓ` curve is either `ℓ·n/|F|`-rarely
`δ`-close to `C`, or **entirely** `δ`-close — with no proximity loss on
either branch.  Sharpened by `curvePGErrorLE_ud_sharp`. -/
theorem curvePGErrorLE_ud (C : Submodule F (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CurvePGErrorLE (C : Set (ι → F)) ℓ δ
      ((ℓ * Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curvePGErrorLE_of_card_bound C ℓ δ (ℓ * Fintype.card ι) hδ0
    fun u hfar T hT => card_le_of_forall_curveCloseTo C δ δmin hδ0 htri hdist u hfar T hT
  simpa using h

/-- **Sharp curve proximity gap.**  Error `ℓ·(⌊δn⌋+1)/|F|`. -/
theorem curvePGErrorLE_ud_sharp (C : Submodule F (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CurvePGErrorLE (C : Set (ι → F)) ℓ δ
      ((ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curvePGErrorLE_of_card_bound C ℓ δ
    (ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1)) hδ0
    fun u hfar T hT =>
      card_le_of_forall_curveCloseTo_sharp C δ δmin hδ0 htri hdist u hfar T hT
  simpa using h

/-! ### `ℓ = 1`: the line specializations

At `ℓ = 1` the curve family is the line family, and the results above are
strictly stronger than what `Proxigap.ProximityGap` records: `caErrorLE_rvw`
gives error `1/|F|` only at the *loosened* interior radius `2δ`, whereas
below `δmin/3` the loss is unnecessary. -/

omit [DecidableEq ι] [Field F] [Fintype F] in
/-- The `Fin 2`-tuple metric agrees with the `Prod` pair metric used by
`PairCloseTo`. -/
theorem relDist_curveTuple_two (f₁ f₂ c₁ c₂ : ι → F) :
    relDist (curveTuple ![f₁, f₂]) (curveTuple ![c₁, c₂])
      = relDist (fun i => (f₁ i, f₂ i)) (fun i => (c₁ i, c₂ i)) := by
  classical
  have key : ∀ i : ι,
      (curveTuple ![f₁, f₂] i = curveTuple ![c₁, c₂] i)
        ↔ ((f₁ i, f₂ i) = (c₁ i, c₂ i)) := by
    intro i
    constructor
    · intro h
      have h0 := congrFun h 0
      have h1 := congrFun h 1
      simp only [curveTuple, Matrix.cons_val_zero, Matrix.cons_val_one] at h0 h1
      exact Prod.ext h0 h1
    · intro h
      have h0 : f₁ i = c₁ i := congrArg Prod.fst h
      have h1 : f₂ i = c₂ i := congrArg Prod.snd h
      funext j
      fin_cases j
      · simpa [curveTuple] using h0
      · simpa [curveTuple] using h1
  rw [relDist_eq_div, relDist_eq_div]
  refine congrArg (fun m : ℕ => (m : ℚ) / (Fintype.card ι : ℚ)) ?_
  refine congrArg Finset.card ?_
  exact Finset.filter_congr fun i _ => by rw [ne_eq, ne_eq, key i]

omit [DecidableEq ι] [Field F] [Fintype F] in
/-- `TupleCloseTo` at `ℓ = 1` is `PairCloseTo`. -/
theorem tupleCloseTo_two_iff (C : Set (ι → F)) (δ : ℚ) (f₁ f₂ : ι → F) :
    TupleCloseTo C δ ![f₁, f₂] ↔ PairCloseTo C δ f₁ f₂ := by
  constructor
  · rintro ⟨c, hc, hd⟩
    refine ⟨c 0, hc 0, c 1, hc 1, ?_⟩
    have hrw : curveTuple c = curveTuple ![c 0, c 1] := by
      funext i j; fin_cases j <;> simp [curveTuple]
    rw [hrw, relDist_curveTuple_two] at hd
    exact hd
  · rintro ⟨c₁, hc₁, c₂, hc₂, hd⟩
    refine ⟨![c₁, c₂], ?_, ?_⟩
    · intro j
      fin_cases j
      · simpa using hc₁
      · simpa using hc₂
    · rw [relDist_curveTuple_two]; exact hd

/-- **Line correlated agreement below `δmin/3`, with no proximity loss.**
`ε_ca(C, δ, δ) ≤ n/|F|` — the `ℓ = 1` case of `curveCAErrorLE_ud`.  The repo's
`caErrorLE_rvw` gives the smaller error `1/|F|` but only at interior radius
`2δ`; this is the equal-radius statement, which is what feeds a genuine
proximity gap. -/
theorem caErrorLE_ud_noloss (C : Submodule F (ι → F)) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : 3 * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CAErrorLE (C : Set (ι → F)) δ δ
      ((Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  have hcurve := curveCAErrorLE_ud C 1 δ δmin hδ0 (by push_cast; linarith) hdist ![f₁, f₂]
  refine le_trans (le_of_eq ?_) (le_trans hcurve (le_of_eq ?_))
  · unfold caBadFrac curveCABadFrac
    refine congrArg (fun m : ℕ => (m : ℚ) / (Fintype.card F : ℚ)) ?_
    refine congrArg Finset.card ?_
    refine Finset.filter_congr fun γ _ => ?_
    rw [curveEval_one, tupleCloseTo_two_iff]
    simp
  · push_cast; ring

/-- **Sharp line correlated agreement below `δmin/3`.**  `ε_ca(C, δ, δ) ≤
(⌊δn⌋+1)/|F|` — better than both `caErrorLE_rvw`'s loosened radius and
`caErrorLE_ud_noloss`'s `n/|F|`. -/
theorem caErrorLE_ud_noloss_sharp (C : Submodule F (ι → F)) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : 3 * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    CAErrorLE (C : Set (ι → F)) δ δ
      (((⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1 : ℕ) : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f₁ f₂
  have hcurve :=
    curveCAErrorLE_ud_sharp C 1 δ δmin hδ0 (by push_cast; linarith) hdist ![f₁, f₂]
  refine le_trans (le_of_eq ?_) (le_trans hcurve (le_of_eq ?_))
  · unfold caBadFrac curveCABadFrac
    refine congrArg (fun m : ℕ => (m : ℚ) / (Fintype.card F : ℚ)) ?_
    refine congrArg Finset.card ?_
    refine Finset.filter_congr fun γ _ => ?_
    rw [curveEval_one, tupleCloseTo_two_iff]
    simp
  · push_cast; ring

/-- **Sharp line proximity gap below `δmin/3`.**  `ε_pg(C, δ) ≤ (⌊δn⌋+1)/|F|`. -/
theorem pgErrorLE_ud_sharp (C : Submodule F (ι → F)) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : 3 * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    PGErrorLE (C : Set (ι → F)) δ
      (((⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1 : ℕ) : ℚ) / (Fintype.card F : ℚ)) :=
  pgErrorLE_of_caErrorLE C δ _ hδ0 (caErrorLE_ud_noloss_sharp C δ δmin hδ0 htri hdist)

/-- **The line proximity gap below `δmin/3`.**  `ε_pg(C, δ) ≤ n/|F|` — the
`ℓ = 1` case of `curvePGErrorLE_ud`, and the repo's first unconditional
`PGErrorLE` for a general linear code. -/
theorem pgErrorLE_ud (C : Submodule F (ι → F)) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : 3 * δ < δmin)
    (hdist : ∀ c ∈ (C : Set (ι → F)), ∀ c' ∈ (C : Set (ι → F)), c ≠ c' →
      δmin ≤ relDist c c') :
    PGErrorLE (C : Set (ι → F)) δ ((Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) :=
  pgErrorLE_of_caErrorLE C δ _ hδ0 (caErrorLE_ud_noloss C δ δmin hδ0 htri hdist)

end Proxigap
