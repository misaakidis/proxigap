/-
Proxigap: the two grand challenges **per code**, as [ABF26] (ePrint 2026/680)
states them on page 5, with the paper's side conditions.

Why this module exists (2026-10-20 audit).  `Proxigap.Challenges` renders the
challenges *uniformly*: `MCABoundHolds ρ δ ε` asks for the MCA bound on every
smooth domain of every sufficiently large field at once.  The paper's challenge
is per code: "we are given `C := RS[F, L, k]` … determine the largest `δ*_C`",
with the regime `k ≤ 2^40`, `|F| < 2^256`.  The uniform rendering is a different
statement, and for MCA a degenerate one: a smooth domain of small index in its
field (e.g. `μ_{2^m} ⊂ F_p` for a Proth prime `p = c·2^m + 1`, `c` small) makes
Lemma 4.16 (`mcaError_ge_of_linear`) give `ε_mca ≥ ⌊δn⌋/|F| ≈ δ/c > 2^{-128}`
for every `δ ≥ c·2^{-128}`; such primes exist for every `m` tested up to 400
(Proth's theorem), so `MCABoundHolds ρ δ εstar` fails for every `Q₀ ≤ 2^{400}`
and every `δ ≥ 2^{-117}`.  The faithful per-code predicates already live in
`Proxigap.Domain.PerCode` / `Proxigap.Domain.MCA` (`IsDeltaStar`,
`IsMCADeltaStar`, with grid repairs for the "largest δ" clause — [ABF26]
Remark 4.2 — in `Proxigap.Domain.MCAGrid`); this module names them in the
paper's words and adds the regime.  The uniform definitions are kept (about
thirty downstream theorems use them) and documented as such.
-/
import Proxigap.Domain.MCA
import Proxigap.Domain.PerCode
import Proxigap.Domain.MCAGrid

namespace Proxigap.PerCodeChallenge

open Proxigap Proxigap.Domain

variable (F : Type*) [Field F] [Fintype F] [DecidableEq F]

/-- The regime of [ABF26] p. 5: smooth `L`, rate in `{1/2, 1/4, 1/8, 1/16}`,
`k ≤ 2^40`, `|F| < 2^256`. -/
structure PrizeRegime (L : Finset F) (k : ℕ) : Prop where
  smooth : IsSmoothDomain F L
  rate : ((k : ℚ) / (L.card : ℚ)) ∈ prizeRates
  k_le : k ≤ 2 ^ 40
  field_lt : Fintype.card F < 2 ^ 256

/-- **The grand MCA challenge, per code** (boxed statement, p. 5, plus the
sentence after the box): `δ*` is admissible for `RS[F, L, k]` at `ε* = 2^{-128}`,
and every larger radius is not.  Literally `Proxigap.Domain.IsMCADeltaStar`. -/
def GrandMCAChallengeAnswerFor (L : Finset F) (k : ℕ) (δstar : ℚ) : Prop :=
  MCABoundHoldsFor F L k δstar εstar ∧
    ∀ δ : ℚ, δstar < δ → ¬ MCABoundHoldsFor F L k δ εstar

/-- **The grand list-decoding challenge, per code** (boxed statement, p. 5).
Literally `Proxigap.Domain.IsDeltaStar`. -/
def GrandListChallengeAnswerFor (L : Finset F) (k m : ℕ) (δstar : ℚ) : Prop :=
  ListBoundHoldsFor F L k m δstar εstar ∧
    ∀ δ : ℚ, δstar < δ → ¬ ListBoundHoldsFor F L k m δ εstar

/-- The MCA challenge restricted to the paper's regime. -/
def GrandMCAChallengeAnswerInRegime (L : Finset F) (k : ℕ) (δstar : ℚ) : Prop :=
  PrizeRegime F L k ∧ GrandMCAChallengeAnswerFor F L k δstar

/-- The list challenge restricted to the paper's regime. -/
def GrandListChallengeAnswerInRegime (L : Finset F) (k m : ℕ) (δstar : ℚ) : Prop :=
  PrizeRegime F L k ∧ GrandListChallengeAnswerFor F L k m δstar

theorem grandMCA_eq_isMCADeltaStar (L : Finset F) (k : ℕ) (δstar : ℚ) :
    GrandMCAChallengeAnswerFor F L k δstar ↔ IsMCADeltaStar F L k δstar := Iff.rfl

theorem grandList_eq_isDeltaStar (L : Finset F) (k m : ℕ) (δstar : ℚ) :
    GrandListChallengeAnswerFor F L k m δstar ↔ IsDeltaStar F L k m δstar := Iff.rfl

/-- The uniform rendering of `Proxigap.Challenges` implies the per-code
statement's first clause on every sufficiently large field; never conversely.
(`MCABoundHolds` quantifies over `F : Type` only, hence the explicit universe.) -/
theorem mcaBoundHoldsFor_of_uniform (F : Type) [Field F] [Fintype F] [DecidableEq F]
    {ρ δ : ℚ} (h : MCABoundHolds ρ δ εstar)
    (L : Finset F) (hL : IsSmoothDomain F L) (k : ℕ) (hk : (k : ℚ) = ρ * (L.card : ℚ)) :
    ∃ Q₀ : ℕ, Q₀ ≤ Fintype.card F → MCABoundHoldsFor F L k δ εstar := by
  obtain ⟨Q₀, hQ⟩ := h
  exact ⟨Q₀, fun hc => hQ F hc L hL k hk⟩

end Proxigap.PerCodeChallenge
