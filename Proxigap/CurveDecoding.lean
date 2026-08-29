/-
Proxigap: curve-decoding — the degree-ℓ generalization of lines.

Reference formalization of the framework of [GGSW26] (Goyal–Guruswami–Sun–
Wootters, *Locality of Curve-Decoding and Improved Proximity Gaps*,
arXiv:2607.08516) and [GG25].  A degree-`ℓ` *curve* in `(ι → F)` is
`u(α) = Σ_{j=0}^ℓ u_j · α^j` with coefficient words `u_0, …, u_ℓ`; lines are
the `ℓ = 1` case.  Curve-decodability (Def 2.7) implies proximity gaps, and
is the property behind the near-capacity bounds for subspace-design and
random codes.

**Scope / honest caveat.**  The GGSW/GG25 improved lower bounds (proximity
gaps to `1 − R − 2η`, i.e. above the Johnson radius) hold for *subspace-
design codes* (folded RS, multiplicity codes) and *random* ensembles
(random linear, RS with **random** evaluation points, LDPC) — **not** for
the smooth-domain plain Reed–Solomon codes of the Proximity Prize, whose
best proven lower bound remains the Johnson radius (`Proxigap.Johnson`,
`Proxigap.Bracket`).  That caveat stands: nothing here or downstream raises
the smooth-domain bracket, and the full quantitative threshold (Thm 1.2 of
[GGSW26]) rests on the row-span-constrained LCL framework and probabilistic
ensemble arguments, a major separate formalization.

**What the curve track does prove.**  Below the unique-decoding radius the
curve family is fully priced, in `Proxigap.CurveAgreement` and
`Proxigap.CurveProtocol`: for `(ℓ+2)·δ < δ_min` a linear code has curve
correlated agreement with **no proximity loss** and error `ℓ·n/|F|`
(`curveCAErrorLE_ud`), hence the honest curve proximity-gap dichotomy
`CurvePGErrorLE C ℓ δ (ℓ·n/|F|)` (`curvePGErrorLE_ud`); the curve-batched
form of Construction 6.9 has soundness error `ℓ·n/|F|`
(`curveBatchSoundnessLE_of_ud`), on every smooth domain
(`curveBatchSoundnessLE_smoothDomain`); and the factor `ℓ` is matched from
below by an explicit attack (`curveBatchSoundnessGE_of_roots`).  So this
module is the definitional scaffold *and* the entry point of a proved
unique-decoding chain — it is no longer inert.

**And the radius is no longer `δ_min/(ℓ+2)`.**  `Proxigap.CurveUniqueDecoding`
and `Proxigap.CurveUDCard` reach the *full* unique-decoding radius
`δ < δ_min/2`, for every arity, by the formal Berlekamp-Welch route; the
folding factor is paid for in the soundness constant alone.  The two bands
are incomparable — `CurveAgreement` has the better constant `ℓ(⌊δn⌋+1)` where
it applies — and both are kept.
-/
import Proxigap.Agreement

namespace Proxigap

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- Evaluate a degree-`≤ℓ` curve (given by its `ℓ+1` coefficient words
`u_0, …, u_ℓ : ι → F`) at `α`: `u(α) i = Σ_j u_j i · α^j`. -/
def curveEval (u : Fin (ℓ + 1) → (ι → F)) (α : F) : ι → F :=
  fun i => ∑ j : Fin (ℓ + 1), u j i * α ^ (j : ℕ)

/-- The fraction of `α ∈ F` for which the curve point `u(α)` is `δ`-close to
`C` — the degree-`ℓ` analogue of `lineCloseFrac`. -/
noncomputable def curveCloseFrac (C : Set (ι → F)) (δ : ℚ)
    (u : Fin (ℓ + 1) → (ι → F)) : ℚ :=
  by classical exact
    ((univ.filter fun α : F => CloseTo C δ (curveEval u α)).card : ℚ) /
      (Fintype.card F : ℚ)

/-- Definition 1.1 of [GGSW26] with proximity loss `γ = 0`: `C` has an
`(ℓ, δ, ε)` proximity gap for degree-`ℓ` curves — every curve is either
`ε`-rarely close to `C`, or entirely close. -/
def CurvePGErrorLE (C : Set (ι → F)) (ℓ : ℕ) (δ ε : ℚ) : Prop :=
  ∀ u : Fin (ℓ + 1) → (ι → F),
    curveCloseFrac C δ u ≤ ε ∨ curveCloseFrac C δ u = 1

/-- Definition 2.7 of [GGSW26]: `C` is `(ℓ, δ, a, b)`-**curve-decodable** if
whenever `≥ a` curve points `u(α)` are each `δ`-close to a codeword `f(α)`,
then `≥ b` of the `f(α)` lie on a common degree-`ℓ` *codeword curve* (a curve
all of whose coefficients are codewords).  Curve-decodability implies
proximity gaps ([GG25], Thm 2.9); it is the property behind the
near-capacity bounds for subspace-design and random codes. -/
def CurveDecodable (C : Set (ι → F)) (ℓ : ℕ) (δ : ℚ) (a b : ℕ) : Prop :=
  ∀ (u : Fin (ℓ + 1) → (ι → F)) (A : Finset F) (f : F → (ι → F)),
    a ≤ A.card →
    (∀ α ∈ A, f α ∈ C ∧ relDist (curveEval u α) (f α) ≤ δ) →
    ∃ c : Fin (ℓ + 1) → (ι → F), (∀ j, c j ∈ C) ∧
      b ≤ (A.filter fun α => f α = curveEval c α).card

/-! ### ℓ = 1 recovers lines -/

omit [Fintype ι] [DecidableEq ι] [Fintype F] [DecidableEq F] in
/-- A degree-`1` curve is exactly a line: `u(α) = u₀ + α · u₁`. -/
theorem curveEval_one (u : Fin 2 → (ι → F)) (α : F) :
    curveEval u α = u 0 + α • u 1 := by
  funext i
  simp only [curveEval, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  rw [Fin.sum_univ_two]
  simp only [Fin.val_zero, Fin.val_one, pow_zero, pow_one, mul_one]
  ring

omit [DecidableEq ι] in
/-- The degree-`1` curve close-fraction is the line close-fraction of its two
coefficient words. -/
theorem curveCloseFrac_one (C : Set (ι → F)) (δ : ℚ) (u : Fin 2 → (ι → F)) :
    curveCloseFrac C δ u = lineCloseFrac C δ (u 0) (u 1) := by
  classical
  unfold curveCloseFrac lineCloseFrac
  have hfilter : (univ.filter fun α : F => CloseTo C δ (curveEval u α))
      = (univ.filter fun γ : F => CloseTo C δ (u 0 + γ • u 1)) :=
    Finset.filter_congr fun α _ => by rw [curveEval_one]
  rw [hfilter]

omit [DecidableEq ι] in
/-- **Sanity check: curve-decoding at ℓ = 1 is our line proximity gap.**
`CurvePGErrorLE C 1 δ ε` (Def 1.1 for degree-1 curves) is exactly
`PGErrorLE C δ ε` (the line proximity-gap dichotomy of `Proxigap.Agreement`). -/
theorem curvePGErrorLE_one_iff (C : Set (ι → F)) (δ ε : ℚ) :
    CurvePGErrorLE C 1 δ ε ↔ PGErrorLE C δ ε := by
  constructor
  · intro h f₁ f₂
    have := h ![f₁, f₂]
    simpa [curveCloseFrac_one] using this
  · intro h u
    rw [curveCloseFrac_one]
    exact h (u 0) (u 1)

end Proxigap
