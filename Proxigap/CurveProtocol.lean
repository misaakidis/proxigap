/-
Proxigap: the **curve-batched** form of Construction 6.9 [ABF26], and its
soundness in the unique-decoding regime.

`Proxigap.Protocol` formalizes Construction 6.9 for a *pair* of committed
words folded with one challenge, `f₁ + γ·f₂`.  Deployed provers batch more
than two: FRI at folding factor `2^t` folds `2^t` phase words with the
*powers* `1, γ, …, γ^{2^t−1}` of a single challenge, and an AIR batches its
constraint quotients as `∑_j α^j·q_j`.  That is a degree-`ℓ` curve, not a
line, and it is strictly weaker: one challenge and its powers can be
annihilated by a degree-`ℓ` polynomial, so `ℓ` challenges can be won instead
of one.

This module states the curve-batched protocol and prices it exactly.

* `CurveValid`, `curveWinningFrac`, `CurveBatchSoundnessLE` / `…GE` — the
  arity-`(ℓ+1)` analogues of `PairValid`, `winningFrac`,
  `BatchSoundnessLE` / `BatchSoundnessGE`.
* `curveBatchSoundnessLE_of_ud` — **upper bound**: soundness error
  `ℓ·n/|F|` at `(ℓ+2)·δ < δ_min`, for any injective encoder of a code with
  minimum relative distance `δ_min`.
* `curveBatchSoundnessGE_of_roots` — **matching lower bound**: an invalid
  instance accepted on exactly the roots of the claim polynomial, so the
  error is `≥ ℓ/|F|` whenever the field has `ℓ` of them.  The factor `ℓ` is
  real, not an artifact of the proof.
* `curveBatchSoundnessLE_RS_uniqueDecode` and the concrete cards
  `F97.curve_batch_soundness_uniqueDecode` (`ℓ = 2, 3`) and
  `KoalaBear.curve_batch_soundness_fold16` (`ℓ = 15`, i.e. FRI folding
  factor 16, on a production field).

**The parameter lesson, stated once.**  Batching `ℓ+1` words with powers of
one challenge costs a factor `ℓ` in the soundness error, and — *for this
module's proof technique* — a factor `(ℓ+2)/3` in the admissible test radius
relative to the two-word card of `Proxigap.ProximityGap`.  The radius factor
is an artifact: `Proxigap.CurveUDCard` removes it entirely.  Over 𝔽₉₇ with `n = 32` that already makes
`ℓ = 4` vacuous (`4·32/97 > 1`); over KoalaBear folding factor 16 is fine at
`≈ 2^-20`, but only for `δ < δ_min/17`.

**Honest scope.**  Same as `Proxigap.CurveAgreement`: the unique-decoding
sub-band `δ < δ_min/(ℓ+2)`, where the constant `ℓ(⌊δn⌋+1)` is sharp.  The
*radius* restriction is lifted in `Proxigap.CurveUDCard`
(`curveBatchSoundnessLE_RS_fullRadius`), which reaches `δ < δ_min/2` for
every arity at a worse constant.  Neither supersedes the other.  No Johnson,
no capacity, no bearing on either grand challenge's `δ*`.
-/
import Proxigap.CurveAgreement
import Proxigap.Instances.KoalaBear

namespace Proxigap

open Finset Matrix

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]
variable {κ : Type*} [Fintype κ] [DecidableEq κ]
variable {ℓ : ℕ}

/-! ### The curve-batched relation -/

/-- Validity of the curve instance `(v, μ)` with implicit input
`f = (f_0, …, f_ℓ)`: the tuple is `δ`-close (in the interleaved metric) to
encodings of messages satisfying *all* `ℓ+1` claimed linear values.  The
`ℓ = 1` case is `PairValid`. -/
def CurveValid (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ : ℚ) (v : κ → F)
    (μ : Fin (ℓ + 1) → F) (f : Fin (ℓ + 1) → (ι → F)) : Prop :=
  ∃ m : Fin (ℓ + 1) → (κ → F),
    relDist (curveTuple f) (curveTuple fun j => enc (m j)) ≤ δ ∧
    ∀ j, dotProduct v (m j) = μ j

/-- The winning fraction of the curve-batched verifier: the fraction of
challenges `γ` for which the folded word `∑_j γ^j·f_j` satisfies the folded
claim `∑_j γ^j·μ_j`.  The `ℓ = 1` case is `winningFrac`. -/
noncomputable def curveWinningFrac (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ : ℚ)
    (f : Fin (ℓ + 1) → (ι → F)) (v : κ → F) (μ : Fin (ℓ + 1) → F) : ℚ :=
  by classical exact
    ((univ.filter fun γ : F =>
        Rel1Mem enc δ v (∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * μ j)
          (curveEval f γ)).card : ℚ) / (Fintype.card F : ℚ)

/-- The curve-batched protocol has soundness error at most `ε`. -/
def CurveBatchSoundnessLE (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ ε : ℚ) : Prop :=
  ∀ (f : Fin (ℓ + 1) → (ι → F)) (v : κ → F) (μ : Fin (ℓ + 1) → F),
    ¬ CurveValid enc ℓ δ v μ f → curveWinningFrac enc ℓ δ f v μ ≤ ε

/-- The curve-batched protocol has soundness error at least `ε`: some
*invalid* instance is accepted on an `ε`-fraction of the challenges. -/
def CurveBatchSoundnessGE (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ ε : ℚ) : Prop :=
  ∃ (f : Fin (ℓ + 1) → (ι → F)) (v : κ → F) (μ : Fin (ℓ + 1) → F),
    ¬ CurveValid enc ℓ δ v μ f ∧ ε ≤ curveWinningFrac enc ℓ δ f v μ

omit [DecidableEq ι] [DecidableEq κ] in
/-- Soundness bounds are upper bounds, hence monotone in `ε`. -/
theorem CurveBatchSoundnessLE.mono {enc : (κ → F) →ₗ[F] (ι → F)} {ℓ : ℕ} {δ ε ε' : ℚ}
    (h : CurveBatchSoundnessLE enc ℓ δ ε) (hle : ε ≤ ε') :
    CurveBatchSoundnessLE enc ℓ δ ε' :=
  fun f v μ hinv => le_trans (h f v μ hinv) hle

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] [Fintype κ] [DecidableEq κ] in
/-- The encoder commutes with curve evaluation: encoding the curve of
messages gives the curve of encodings. -/
theorem enc_curveEval (enc : (κ → F) →ₗ[F] (ι → F)) (m : Fin (ℓ + 1) → (κ → F))
    (γ : F) : enc (curveEval m γ) = curveEval (fun j => enc (m j)) γ := by
  rw [curveEval_eq_sum_smul, curveEval_eq_sum_smul, map_sum]
  exact Finset.sum_congr rfl fun j _ => by rw [map_smul]

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] [DecidableEq κ] in
/-- The claimed value of a curve of messages is the curve of the claimed
values — the verifier's folded claim is exactly what an honest prover
computes. -/
theorem dotProduct_curveEval (v : κ → F) (m : Fin (ℓ + 1) → (κ → F)) (γ : F) :
    dotProduct v (curveEval m γ) = ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * dotProduct v (m j) := by
  simp only [dotProduct, curveEval, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

/-! ### Upper bound: soundness of curve batching below `δ_min/(ℓ+2)` -/

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] [Fintype κ] [DecidableEq κ] in
/-- The `(ℓ+2)·δ < δ_min` radius implies the `2δ < δ_min` unique-decoding
condition that `curveBatchSoundnessLE_of_card_bound` actually needs. -/
theorem two_mul_lt_of_curve_radius {ℓ : ℕ} {δ δmin : ℚ} (hδ0 : 0 ≤ δ)
    (htri : ((ℓ : ℚ) + 2) * δ < δmin) : 2 * δ < δmin := by
  have hℓ0 : (0 : ℚ) ≤ (ℓ : ℚ) := by positivity
  nlinarith

omit [DecidableEq ι] [DecidableEq κ] in
/-- **Soundness of the curve-batched Construction 6.9 in the unique-decoding
regime.**  For an injective encoder of a code with minimum relative distance
`δ_min`, and `(ℓ+2)·δ < δ_min`, every invalid curve instance is accepted on
at most an `ℓ·n/|F|` fraction of the challenges.

Two cases, both `ℓ`-fold versions of `batchSoundnessLE_of_rvw`'s:

* the coefficient tuple is far from every encoded tuple — then every winning
  challenge is a curve-CA-bad challenge, and `card_le_of_forall_curveCloseTo`
  caps them at `ℓ·n`;
* the tuple is `δ`-close to a (then unique) encoded tuple `enc ∘ m` — then
  invalidity gives some `⟨v, m_j⟩ ≠ μ_j`, every winning challenge satisfies
  `∑_j γ^j·(⟨v, m_j⟩ − μ_j) = 0`, and `card_curve_roots_le` caps them at `ℓ`.

At `ℓ = 1` the constant is `n/|F|`, sharpening `batchSoundnessLE_RS_uniqueDecode`'s
`(n+1)/|F|`. -/
theorem curveBatchSoundnessLE_of_card_bound
    (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ δmin : ℚ) (B : ℕ)
    (hδ0 : 0 ≤ δ) (h2δ : 2 * δ < δmin)
    (hℓB : ℓ ≤ B)
    (hinj : Function.Injective enc)
    (hdist : ∀ c ∈ Set.range enc, ∀ c' ∈ Set.range enc, c ≠ c' → δmin ≤ relDist c c')
    (hB : ∀ u : Fin (ℓ + 1) → (ι → F), ¬ TupleCloseTo (Set.range enc) δ u →
      ∀ T : Finset F, (∀ γ ∈ T, CloseTo (Set.range enc) δ (curveEval u γ)) →
        T.card ≤ B) :
    CurveBatchSoundnessLE enc ℓ δ ((B : ℚ) / (Fintype.card F : ℚ)) := by
  classical
  intro f v μ hinv
  have hFpos : (0 : ℚ) < (Fintype.card F : ℚ) := by exact_mod_cast Fintype.card_pos
  set C : Submodule F (ι → F) := LinearMap.range enc with hC
  have hCset : (C : Set (ι → F)) = Set.range enc := rfl
  unfold curveWinningFrac
  rw [div_le_div_iff_of_pos_right hFpos]
  have hbound : (univ.filter fun γ : F =>
      Rel1Mem enc δ v (∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * μ j)
        (curveEval f γ)).card ≤ B := by
    by_cases hp : TupleCloseTo (C : Set (ι → F)) δ f
    · -- close: the message tuple is unique, and the claim is a degree-`ℓ` equation
      obtain ⟨cw, hcwC, hd⟩ := hp
      choose m hm using fun j => Set.mem_range.mp (hcwC j)
      have hcw : (fun j => enc (m j)) = cw := funext hm
      have hdm : relDist (curveTuple f) (curveTuple fun j => enc (m j)) ≤ δ := by
        rw [hcw]; exact hd
      -- the fold of `f` is `δ`-close to the encoding of the folded message
      have hfold : ∀ γ : F, relDist (curveEval f γ) (enc (curveEval m γ)) ≤ δ := by
        intro γ
        obtain ⟨S, hScard, hSag⟩ := exists_agreeSet_of_relDist_le hdm
        refine relDist_le_of_eqOn hδ0 hScard fun i hi => ?_
        rw [enc_curveEval, curveEval_apply, curveEval_apply]
        refine Finset.sum_congr rfl fun j _ => ?_
        have hij := congrFun (hSag i hi) j
        rw [show curveTuple f i j = f j i from rfl,
          show curveTuple (fun j => enc (m j)) i j = enc (m j) i from rfl] at hij
        rw [hij]
      -- unique decoding: any `δ`-close encoding IS the folded message
      have hwin_msg : ∀ (γ : F) (m' : κ → F),
          relDist (curveEval f γ) (enc m') ≤ δ → m' = curveEval m γ := by
        intro γ m' hm'
        refine hinj ?_
        by_contra hne
        have hge := hdist (enc m') (Set.mem_range_self m')
          (enc (curveEval m γ)) (Set.mem_range_self _) hne
        have ht := relDist_triangle (enc m') (curveEval f γ) (enc (curveEval m γ))
        have hcm := relDist_comm (enc m') (curveEval f γ)
        linarith [hfold γ, hm']
      -- invalidity forces a mismatched claim
      have hmis : ∃ j₀ : Fin (ℓ + 1), dotProduct v (m j₀) ≠ μ j₀ := by
        by_contra hall
        exact hinv ⟨m, hdm, fun j => not_not.mp fun hj => hall ⟨j, hj⟩⟩
      obtain ⟨j₀, hj₀⟩ := hmis
      have hane : (fun j => dotProduct v (m j) - μ j) ≠ (0 : Fin (ℓ + 1) → F) := by
        intro h
        exact hj₀ (sub_eq_zero.mp (by simpa using congrFun h j₀))
      have hroots : ∀ γ ∈ (univ.filter fun γ : F =>
          Rel1Mem enc δ v (∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * μ j) (curveEval f γ)),
          ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * (dotProduct v (m j) - μ j) = 0 := by
        intro γ hγ
        obtain ⟨m', hm'd, hm'dot⟩ := (mem_filter.mp hγ).2
        have hm'eq : m' = curveEval m γ := hwin_msg γ m' hm'd
        subst hm'eq
        rw [dotProduct_curveEval] at hm'dot
        rw [← sub_eq_zero] at hm'dot
        rw [← hm'dot, ← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun j _ => by ring
      exact le_trans (card_curve_roots_le ℓ _ hane _ hroots) hℓB
    · -- far: every winning challenge is a curve-CA-bad challenge
      refine hB f ?_ _ ?_
      · rw [← hCset]; exact hp
      · intro γ hγ
        obtain ⟨m', hm'd, -⟩ := (mem_filter.mp hγ).2
        exact ⟨enc m', Set.mem_range_self m', hm'd⟩
  exact_mod_cast hbound

omit [DecidableEq κ] in
/-- **Soundness of the curve-batched Construction 6.9, `ℓ·n/|F|` form.** -/
theorem curveBatchSoundnessLE_of_ud
    (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hn : 0 < Fintype.card ι)
    (hinj : Function.Injective enc)
    (hdist : ∀ c ∈ Set.range enc, ∀ c' ∈ Set.range enc, c ≠ c' → δmin ≤ relDist c c') :
    CurveBatchSoundnessLE enc ℓ δ
      ((ℓ * Fintype.card ι : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curveBatchSoundnessLE_of_card_bound enc ℓ δ δmin (ℓ * Fintype.card ι)
    hδ0 (two_mul_lt_of_curve_radius hδ0 htri) (by nlinarith [hn]) hinj hdist
    fun u hfar T hT =>
      card_le_of_forall_curveCloseTo (LinearMap.range enc) δ δmin hδ0 htri hdist u hfar T hT
  simpa using h

omit [DecidableEq κ] in
/-- **Sharp soundness of the curve-batched Construction 6.9.**  Error
`ℓ·(⌊δn⌋+1)/|F|` — better than `curveBatchSoundnessLE_of_ud` by a factor
`≈ 1/δ`, and matching what `experiments/curve_batching_ud.py` attains. -/
theorem curveBatchSoundnessLE_of_ud_sharp
    (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ δmin : ℚ)
    (hδ0 : 0 ≤ δ) (htri : ((ℓ : ℚ) + 2) * δ < δmin)
    (hinj : Function.Injective enc)
    (hdist : ∀ c ∈ Set.range enc, ∀ c' ∈ Set.range enc, c ≠ c' → δmin ≤ relDist c c') :
    CurveBatchSoundnessLE enc ℓ δ
      ((ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  have h := curveBatchSoundnessLE_of_card_bound enc ℓ δ δmin
    (ℓ * (⌊δ * (Fintype.card ι : ℚ)⌋₊ + 1)) hδ0 (two_mul_lt_of_curve_radius hδ0 htri)
    (by nlinarith) hinj hdist
    fun u hfar T hT =>
      card_le_of_forall_curveCloseTo_sharp (LinearMap.range enc) δ δmin hδ0 htri
        hdist u hfar T hT
  simpa using h

/-! ### `ℓ = 1`: the curve-batched protocol IS Construction 6.9 -/

omit [DecidableEq ι] [DecidableEq κ] in
/-- **At arity two the curve protocol is the pair protocol.**  A degree-`1`
curve is the line `f₁ + γ·f₂` (`curveEval_one`) and the `Fin 2` tuple metric
is the pair metric (`relDist_curveTuple_two`), so any curve-batched soundness
bound at `ℓ = 1` is a `BatchSoundnessLE` bound.  This is what lets the
`δ_min/2` card of `Proxigap.CurveUDCard` strengthen the *line* chain. -/
theorem batchSoundnessLE_of_curve_one (enc : (κ → F) →ₗ[F] (ι → F)) (δ ε : ℚ)
    (h : CurveBatchSoundnessLE enc 1 δ ε) : BatchSoundnessLE enc δ ε := by
  classical
  intro f₁ f₂ v μ₁ μ₂ hinv
  have hne : ¬ CurveValid enc 1 δ v ![μ₁, μ₂] ![f₁, f₂] := by
    rintro ⟨m, hd, hdot⟩
    have hfun : (fun j => enc (m j)) = ![enc (m 0), enc (m 1)] := by
      funext j; fin_cases j <;> rfl
    rw [hfun, relDist_curveTuple_two] at hd
    exact hinv ⟨m 0, m 1, hd, by simpa using hdot 0, by simpa using hdot 1⟩
  have hfrac : curveWinningFrac enc 1 δ ![f₁, f₂] v ![μ₁, μ₂]
      = winningFrac enc δ f₁ f₂ v μ₁ μ₂ := by
    unfold curveWinningFrac winningFrac
    refine congrArg (fun m : ℕ => (m : ℚ) / (Fintype.card F : ℚ)) ?_
    refine congrArg Finset.card ?_
    refine Finset.filter_congr fun γ _ => ?_
    rw [curveEval_one]
    simp [Fin.sum_univ_two]
  rw [← hfrac]
  exact h ![f₁, f₂] v ![μ₁, μ₂] hne

/-! ### Lower bound: the factor `ℓ` is real -/

omit [DecidableEq ι] [DecidableEq κ] in
/-- Interface lemma: a set `T` of winning challenges lower-bounds the curve
winning fraction (the curve analogue of `le_winningFrac`). -/
theorem le_curveWinningFrac (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ : ℚ)
    (f : Fin (ℓ + 1) → (ι → F)) (v : κ → F) (μ : Fin (ℓ + 1) → F) (T : Finset F)
    (hwin : ∀ γ ∈ T,
      Rel1Mem enc δ v (∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * μ j) (curveEval f γ)) :
    (T.card : ℚ) / (Fintype.card F : ℚ) ≤ curveWinningFrac enc ℓ δ f v μ := by
  classical
  unfold curveWinningFrac
  rw [div_eq_mul_inv, div_eq_mul_inv]
  refine mul_le_mul_of_nonneg_right ?_ (by positivity)
  refine Nat.cast_le.mpr (Finset.card_le_card fun γ hγ => ?_)
  exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hwin γ hγ⟩

omit [DecidableEq ι] [DecidableEq κ] in
/-- **The `ℓ` is not an artifact.**  Take the all-zero committed tuple and a
claim vector `μ ≠ 0` whose claim polynomial `∑_j μ_j·X^j` vanishes on a set
`R` of challenges.  The instance is invalid (the only `δ`-close message
tuple is `0`, which claims `μ = 0`), yet the verifier accepts on all of `R`.

Taking `μ` to be the coefficients of a degree-`ℓ` polynomial with `ℓ`
distinct roots gives soundness error `≥ ℓ/|F|` — so curve batching really is
`ℓ` times worse than batching with `ℓ` independent challenges, and
`curveBatchSoundnessLE_of_ud`'s `ℓ·n/|F|` is tight in `ℓ`. -/
theorem curveBatchSoundnessGE_of_roots
    (enc : (κ → F) →ₗ[F] (ι → F)) (ℓ : ℕ) (δ : ℚ) (hδ0 : 0 ≤ δ)
    (hzero : ∀ m : κ → F, relDist (0 : ι → F) (enc m) ≤ δ → m = 0)
    (v : κ → F) (μ : Fin (ℓ + 1) → F) (hμ : μ ≠ 0)
    (R : Finset F) (hR : ∀ γ ∈ R, ∑ j : Fin (ℓ + 1), γ ^ (j : ℕ) * μ j = 0) :
    CurveBatchSoundnessGE enc ℓ δ ((R.card : ℚ) / (Fintype.card F : ℚ)) := by
  have hcurve0 : ∀ γ : F,
      curveEval (fun _ : Fin (ℓ + 1) => (0 : ι → F)) γ = (0 : ι → F) := by
    intro γ; funext i; simp [curveEval]
  refine ⟨fun _ => 0, v, μ, ?_, ?_⟩
  · -- invalid: every `δ`-close message tuple is `0`, whose claims are all `0`
    rintro ⟨m, hd, hdot⟩
    refine hμ (funext fun j => ?_)
    have hrow : relDist (0 : ι → F) (enc (m j)) ≤ δ :=
      le_trans (relDist_coeff_le_curveTuple (fun _ : Fin (ℓ + 1) => (0 : ι → F))
        (fun j => enc (m j)) j) hd
    have hmj : m j = 0 := hzero (m j) hrow
    rw [Pi.zero_apply, ← hdot j, hmj]
    simp
  · -- yet accepted on every root of the claim polynomial
    refine le_curveWinningFrac enc ℓ δ _ v μ R fun γ hγ => ⟨0, ?_, ?_⟩
    · rw [hcurve0 γ, map_zero]
      simpa [relDist_eq_div] using hδ0
    · rw [hR γ hγ]
      simp

/-! ### Reed–Solomon cards -/

/-- **Protocol soundness number for curve-batched RS.**  Batching `ℓ+1`
Reed–Solomon words with the powers of one challenge is sound with error
`ℓ·n/|F|`, provided the test radius satisfies `δ < δ_min/(ℓ+2)`.

`ℓ = 1` recovers the two-word regime `δ < δ_min/3` with the sharper constant
`n/|F|` (`batchSoundnessLE_RS_uniqueDecode` gives `(n+1)/|F|`). -/
theorem curveBatchSoundnessLE_RS_uniqueDecode (L : Finset F) (k ℓ : ℕ)
    (hL : 0 < L.card) (hk : 1 ≤ k) (hkL : k ≤ L.card) (δ : ℚ)
    (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / ((ℓ : ℚ) + 2)) :
    CurveBatchSoundnessLE (RSEnc L k) ℓ δ
      ((ℓ * L.card : ℚ) / (Fintype.card F : ℚ)) := by
  have hinj := RSEnc_injective L k hL hkL
  have hℓ2 : (0 : ℚ) < (ℓ : ℚ) + 2 := by positivity
  have htri : ((ℓ : ℚ) + 2) * δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by
    have := (lt_div_iff₀ hℓ2).mp hUD
    linarith
  have hdist : ∀ c ∈ Set.range (RSEnc L k), ∀ c' ∈ Set.range (RSEnc L k), c ≠ c' →
      1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist c c' := by
    intro c hc c' hc' hne
    rw [range_RSEnc_eq L k (Nat.succ_le_iff.mp hk)] at hc hc'
    exact RSCode_relDist_ge L k hL c c' hc hc' hne
  have h := curveBatchSoundnessLE_of_ud (RSEnc L k) ℓ δ
    (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) hδ0 htri
    (by simpa [Fintype.card_coe] using hL) hinj hdist
  simpa [Fintype.card_coe] using h

/-- **Sharp protocol soundness number for curve-batched RS.**  Error
`ℓ·(⌊δn⌋+1)/|F|` rather than `ℓ·n/|F|` — a factor `≈ 1/δ` better, and the
value the measurement attains. -/
theorem curveBatchSoundnessLE_RS_uniqueDecode_sharp (L : Finset F) (k ℓ : ℕ)
    (hL : 0 < L.card) (hk : 1 ≤ k) (hkL : k ≤ L.card) (δ : ℚ)
    (hδ0 : 0 ≤ δ)
    (hUD : δ < (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) / ((ℓ : ℚ) + 2)) :
    CurveBatchSoundnessLE (RSEnc L k) ℓ δ
      ((ℓ * (⌊δ * (L.card : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  have hinj := RSEnc_injective L k hL hkL
  have hℓ2 : (0 : ℚ) < (ℓ : ℚ) + 2 := by positivity
  have htri : ((ℓ : ℚ) + 2) * δ < 1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) := by
    have := (lt_div_iff₀ hℓ2).mp hUD
    linarith
  have hdist : ∀ c ∈ Set.range (RSEnc L k), ∀ c' ∈ Set.range (RSEnc L k), c ≠ c' →
      1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ relDist c c' := by
    intro c hc c' hc' hne
    rw [range_RSEnc_eq L k (Nat.succ_le_iff.mp hk)] at hc hc'
    exact RSCode_relDist_ge L k hL c c' hc hc' hne
  have h := curveBatchSoundnessLE_of_ud_sharp (RSEnc L k) ℓ δ
    (1 - ((k - 1 : ℕ) : ℚ) / (L.card : ℚ)) hδ0 htri hinj hdist
  simpa [Fintype.card_coe] using h

/-! ### The smooth-domain statement

The grand challenges of `Proxigap.Challenges` quantify over *smooth*
evaluation domains (Definition 2.12, `IsSmoothDomain`).  This is the
curve-batching statement in that shape: unique decoding for degree-`ℓ`
curves, on every smooth domain, at every rate. -/

/-- **Curve batching is sound on every smooth domain below `δ_min/(ℓ+2)`.**
For every field, every smooth evaluation domain `L`, and every dimension `k`
realizing rate `ρ`, the curve-batched Construction 6.9 over `RS[F, L, k]` has
soundness error at most `ℓ·n/|F|` at any `δ < (1−ρ)/(ℓ+2)`.

This is the module's headline in the prize's own quantification: a
machine-checked positive answer for *curves* over *smooth domains*, in the
unique-decoding regime.  The rate is used only through `1 − ρ ≤ δ_min`, so
the statement is uniform in the field and the domain. -/
theorem curveBatchSoundnessLE_smoothDomain (ρ δ : ℚ) (ℓ : ℕ)
    (hρ1 : ρ ≤ 1) (hδ0 : 0 ≤ δ) (hδ : δ < (1 - ρ) / ((ℓ : ℚ) + 2)) :
    ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
      ∀ L : Finset F, IsSmoothDomain F L →
        ∀ k : ℕ, 1 ≤ k → (k : ℚ) = ρ * (L.card : ℚ) →
          CurveBatchSoundnessLE (RSEnc L k) ℓ δ
            ((ℓ * L.card : ℚ) / (Fintype.card F : ℚ)) := by
  intro F _ _ _ L hsmooth k hk hkρ
  have hLpos : 0 < L.card := hsmooth.card_pos
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  have hkL : k ≤ L.card := by
    have : (k : ℚ) ≤ (L.card : ℚ) := by rw [hkρ]; nlinarith [hLQ, hρ1]
    exact_mod_cast this
  refine curveBatchSoundnessLE_RS_uniqueDecode L k ℓ hLpos hk hkL δ hδ0 ?_
  have hℓ2 : (0 : ℚ) < (ℓ : ℚ) + 2 := by positivity
  have hmono : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ ρ := by
    have hkk : ((k - 1 : ℕ) : ℚ) ≤ (k : ℚ) := by exact_mod_cast Nat.sub_le k 1
    rw [div_le_iff₀ hLQ]
    linarith [hkk, hkρ]
  refine lt_of_lt_of_le hδ ?_
  exact div_le_div_of_nonneg_right (by linarith) (le_of_lt hℓ2)

/-- **Sharp smooth-domain statement.**  Same quantification as
`curveBatchSoundnessLE_smoothDomain`, with the incidence-counted error
`ℓ·(⌊δn⌋+1)/|F|`. -/
theorem curveBatchSoundnessLE_smoothDomain_sharp (ρ δ : ℚ) (ℓ : ℕ)
    (hρ1 : ρ ≤ 1) (hδ0 : 0 ≤ δ) (hδ : δ < (1 - ρ) / ((ℓ : ℚ) + 2)) :
    ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
      ∀ L : Finset F, IsSmoothDomain F L →
        ∀ k : ℕ, 1 ≤ k → (k : ℚ) = ρ * (L.card : ℚ) →
          CurveBatchSoundnessLE (RSEnc L k) ℓ δ
            ((ℓ * (⌊δ * (L.card : ℚ)⌋₊ + 1) : ℚ) / (Fintype.card F : ℚ)) := by
  intro F _ _ _ L hsmooth k hk hkρ
  have hLpos : 0 < L.card := hsmooth.card_pos
  have hLQ : (0 : ℚ) < (L.card : ℚ) := by exact_mod_cast hLpos
  have hkL : k ≤ L.card := by
    have : (k : ℚ) ≤ (L.card : ℚ) := by rw [hkρ]; nlinarith [hLQ, hρ1]
    exact_mod_cast this
  refine curveBatchSoundnessLE_RS_uniqueDecode_sharp L k ℓ hLpos hk hkL δ hδ0 ?_
  have hℓ2 : (0 : ℚ) < (ℓ : ℚ) + 2 := by positivity
  have hmono : ((k - 1 : ℕ) : ℚ) / (L.card : ℚ) ≤ ρ := by
    have hkk : ((k - 1 : ℕ) : ℚ) ≤ (k : ℚ) := by exact_mod_cast Nat.sub_le k 1
    rw [div_le_iff₀ hLQ]
    linarith [hkk, hkρ]
  refine lt_of_lt_of_le hδ ?_
  exact div_le_div_of_nonneg_right (by linarith) (le_of_lt hℓ2)

/-! ### Concrete cards -/

namespace F97

/-- **𝔽₉₇ curve card, `ℓ = 2` (three words, one challenge).**  `δ_min = 23/32`,
so `δ = 1/6 < δ_min/4 = 23/128`; soundness error `64/97`.  Compare the
two-word card `batch_soundness_uniqueDecode` (`δ = 1/5`, error `33/97`): the
extra word costs both radius and error. -/
theorem curve_batch_soundness_two :
    CurveBatchSoundnessLE (RSEnc L 10) 2 (1 / 6) ((64 : ℚ) / 97) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode (F := F) L 10 2
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 6) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  norm_num [ZMod.card]

/-- **𝔽₉₇ curve card, `ℓ = 3` — the vacuity edge.**  `δ = 1/8 < δ_min/5 = 23/160`
gives error `96/97`: still a theorem, but one more word (`ℓ = 4`, error
`128/97 > 1`) says nothing at all.  Over a small field, powers-of-one-challenge
batching runs out at four words. -/
theorem curve_batch_soundness_three :
    CurveBatchSoundnessLE (RSEnc L 10) 3 (1 / 8) ((96 : ℚ) / 97) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode (F := F) L 10 3
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 8) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  norm_num [ZMod.card]

/-- **𝔽₉₇ curve card, `ℓ = 2`, sharp.**  The incidence count replaces `ℓ·n`
by `ℓ·(⌊δn⌋+1) = 2·6 = 12`: soundness error `12/97` instead of `64/97`. -/
theorem curve_batch_soundness_two_sharp :
    CurveBatchSoundnessLE (RSEnc L 10) 2 (1 / 6) ((12 : ℚ) / 97) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode_sharp (F := F) L 10 2
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 6) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  have hfl : ⌊(1 / 6 : ℚ) * ((32 : ℕ) : ℚ)⌋₊ = 5 := by
    rw [Nat.floor_eq_iff (by norm_num)]
    norm_num
  rw [hfl]
  norm_num [ZMod.card]

/-- **𝔽₉₇ curve card, `ℓ = 3`, sharp.**  `ℓ·(⌊δn⌋+1) = 3·5 = 15`, so `15/97`
instead of `96/97`: at the sharp constant `ℓ = 3` is nowhere near the vacuity
edge that the `ℓ·n` form suggested. -/
theorem curve_batch_soundness_three_sharp :
    CurveBatchSoundnessLE (RSEnc L 10) 3 (1 / 8) ((15 : ℚ) / 97) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode_sharp (F := F) L 10 3
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 8) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  have hfl : ⌊(1 / 8 : ℚ) * ((32 : ℕ) : ℚ)⌋₊ = 4 := by
    rw [Nat.floor_eq_iff (by norm_num)]
    norm_num
  rw [hfl]
  norm_num [ZMod.card]

/-- **𝔽₉₇ matching attack at `ℓ = 2`.**  The claim vector `μ = (0, −1, 1)`
makes the folded claim `γ² − γ`, which vanishes at `γ ∈ {0, 1}`: an invalid
instance accepted on `2/97` of the challenges.  So at `ℓ = 2` the soundness
error is between `2/97` and `64/97` — the linear-in-`ℓ` lower bound of
`curveBatchSoundnessGE_of_roots`, realized. -/
theorem curve_batch_soundness_ge_two :
    CurveBatchSoundnessGE (RSEnc L 10) 2 (1 / 6) ((2 : ℚ) / 97) := by
  have hL : 0 < L.card := by rw [L_card]; norm_num
  have hkL : (10 : ℕ) ≤ L.card := by rw [L_card]; norm_num
  have hzero : ∀ m : Fin 10 → F, relDist (0 : ↥L → F) (RSEnc L 10 m) ≤ 1 / 6 → m = 0 := by
    intro m hm
    by_contra hm0
    have hne : RSEnc L 10 0 ≠ RSEnc L 10 m :=
      fun h => hm0 (RSEnc_injective L 10 hL hkL h).symm
    have hd := RSCode_relDist_ge L 10 hL (RSEnc L 10 0) (RSEnc L 10 m)
      (RSEnc_mem_code L 10 0) (RSEnc_mem_code L 10 m) hne
    rw [map_zero, L_card] at hd
    norm_num at hd
    linarith
  have e0 : (![0, -1, 1] : Fin 3 → F) 0 = 0 := rfl
  have e1 : (![0, -1, 1] : Fin 3 → F) 1 = -1 := rfl
  have e2 : (![0, -1, 1] : Fin 3 → F) 2 = 1 := rfl
  have hμ : (![0, -1, 1] : Fin 3 → F) ≠ 0 := by
    intro h
    have h1 : (-1 : F) = 0 := by rw [← e1, h]; rfl
    exact absurd h1 (by decide)
  have hval : ∀ γ : F,
      ∑ j : Fin 3, γ ^ (j : ℕ) * (![0, -1, 1] : Fin 3 → F) j = γ ^ 2 - γ := by
    intro γ
    rw [Fin.sum_univ_three, e0, e1, e2]
    norm_num
    ring
  have hR : ∀ γ ∈ ({0, 1} : Finset F),
      ∑ j : Fin 3, γ ^ (j : ℕ) * (![0, -1, 1] : Fin 3 → F) j = 0 := by
    intro γ hγ
    rw [hval γ]
    simp only [Finset.mem_insert, Finset.mem_singleton] at hγ
    rcases hγ with rfl | rfl <;> ring
  have hcard : ({0, 1} : Finset F).card = 2 :=
    Finset.card_pair (by decide)
  have h := curveBatchSoundnessGE_of_roots (RSEnc L 10) 2 (1 / 6) (by norm_num)
    hzero 0 ![0, -1, 1] hμ {0, 1} hR
  rw [hcard] at h
  norm_num [ZMod.card] at h ⊢
  exact h

end F97

namespace KoalaBear

/-- **KoalaBear card at FRI folding factor 16 (`ℓ = 15`).**  A production
field (`q = 2130706433`), rate `1/2` on `n = 128`: `δ_min = 65/128`, so one
round that folds sixteen phase words with the powers of a single challenge
is sound at error `1920/q ≈ 2^-20`, but only for `δ < δ_min/17 = 65/2176`.

This is the deployment-shaped statement the module exists for: it prices the
folding factor.  Unlike `Interface.KoalaBear.batch_soundness_one_of_ca`, it
is unconditional — no admissibility hypothesis. -/
theorem curve_batch_soundness_fold16 :
    CurveBatchSoundnessLE (RSEnc L 64) 15 (1 / 34)
      ((1920 : ℚ) / 2130706433) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode (F := F) L 64 15
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 34) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  norm_num [ZMod.card]

/-- **KoalaBear at FRI folding factor 16, sharp.**  `ℓ·(⌊δn⌋+1) = 15·4 = 60`,
so `60/q ≈ 2⁻²⁵` instead of `1920/q ≈ 2⁻²⁰` — the incidence count is worth
five bits of soundness at these parameters. -/
theorem curve_batch_soundness_fold16_sharp :
    CurveBatchSoundnessLE (RSEnc L 64) 15 (1 / 34) ((60 : ℚ) / 2130706433) := by
  have h := curveBatchSoundnessLE_RS_uniqueDecode_sharp (F := F) L 64 15
    (by rw [L_card]; norm_num) (by norm_num) (by rw [L_card]; norm_num)
    (1 / 34) (by norm_num) (by rw [L_card]; norm_num)
  refine h.mono ?_
  rw [L_card]
  have hfl : ⌊(1 / 34 : ℚ) * ((128 : ℕ) : ℚ)⌋₊ = 3 := by
    rw [Nat.floor_eq_iff (by norm_num)]
    norm_num
  rw [hfl]
  norm_num [ZMod.card]

end KoalaBear

end Proxigap
