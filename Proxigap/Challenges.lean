/-
Proxigap: the two grand challenges of the Proximity Prize, stated formally.

Reference formalization of the boxed statements on page 5 of [ABF26]
(ePrint 2026/680) / https://proximityprize.org/.

Both challenges quantify over all sufficiently large fields, all smooth
evaluation domains, and all dimensions realizing a given constant rate
`ρ ∈ {1/2, 1/4, 1/8, 1/16}`, with error target `ε* = 2^{-128}`.

`MCABoundHolds ρ δ ε` is the assertion that `δ` is *admissible* for the MCA
challenge at rate `ρ`; the challenge itself is to determine
`δ*_C = sup {δ | MCABoundHolds ρ δ ε*}` — pinned down here by the pair
(`GrandMCAChallengeAnswer`).  Similarly for list decoding.

**Correction (2026-10-20 audit; nothing below is changed, the definitions are
used downstream).**  The predicates in this file are *uniform* over all smooth
domains of all sufficiently large fields.  The paper's challenge is **per code**
(`δ*_C` for a given `C = RS[F, L, k]`, regime `k ≤ 2^40`, `|F| < 2^256`); its
"assuming `|F|` sufficiently large" is a per-code caveat, not a uniform prefix.
The uniform MCA rendering is degenerate: for a smooth domain of small index in
its field (Proth primes `p = c·2^m + 1`), Lemma 4.16 below gives
`ε_mca ≥ ⌊δn⌋/|F| ≈ δ/c > ε*`, so `MCABoundHolds ρ δ εstar` fails for every
`Q₀ ≤ 2^{400}` and every `δ ≥ 2^{-117}`.  The faithful statements are
`Proxigap.Domain.IsMCADeltaStar` / `IsDeltaStar` (and their grid versions, since
the literal "largest δ" has no solution on the `1/n`-grid — Remark 4.2), named
in the paper's words with the regime in `Proxigap.PerCodeChallenge`.  The
uniform list predicate is not degenerate (lists below Johnson are field-free),
but it loses the field dependence of `δ*_C`.
-/
import Proxigap.Agreement

namespace Proxigap

/-- The error target of both grand challenges: `ε* = 2^{-128}`. -/
def εstar : ℚ := 1 / 2 ^ 128

/-- `δ` is admissible for the grand MCA challenge at rate `ρ` and error
target `ε`: for every sufficiently large field `F`, every smooth evaluation
domain `L ⊆ F`, and every dimension `k` realizing rate `ρ`, the
Reed–Solomon code `RS[F, L, k]` has MCA error at most `ε` at distance `δ`. -/
def MCABoundHolds (ρ δ ε : ℚ) : Prop :=
  ∃ Q₀ : ℕ, ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
    Q₀ ≤ Fintype.card F →
      ∀ L : Finset F, IsSmoothDomain F L →
        ∀ k : ℕ, (k : ℚ) = ρ * (L.card : ℚ) →
          MCAErrorLE (RSCode F L k) δ ε

/-- **The grand MCA challenge** ([ABF26], page 5) at rate `ρ`: determine the
largest `δ*` such that `ε_mca(C, δ*) ≤ ε*`.  `δstar` answers it if `δstar`
is admissible and no larger distance is. -/
def GrandMCAChallengeAnswer (ρ δstar : ℚ) : Prop :=
  MCABoundHolds ρ δstar εstar ∧ ∀ δ : ℚ, δstar < δ → ¬ MCABoundHolds ρ δ εstar

/-- `δ` is admissible for the grand list decoding challenge at rate `ρ`,
interleaving `m`, and error target `ε`:  for every sufficiently large field
and smooth-domain RS code of rate `ρ`, the `m`-interleaved code satisfies
`|Λ(C^{≡m}, δ)| ≤ ε·|F|`. -/
def ListBoundHolds (ρ : ℚ) (m : ℕ) (δ ε : ℚ) : Prop :=
  ∃ Q₀ : ℕ, ∀ (F : Type) [Field F] [Fintype F] [DecidableEq F],
    Q₀ ≤ Fintype.card F →
      ∀ L : Finset F, IsSmoothDomain F L →
        ∀ k : ℕ, (k : ℚ) = ρ * (L.card : ℚ) →
          ∀ f : ↥L → Fin m → F,
            (listSize (interleave (RSCode F L k) m) δ f : ℚ) ≤ ε * (Fintype.card F : ℚ)

/-- **The grand list decoding challenge** ([ABF26], page 5) at rate `ρ` and
constant interleaving `m`. -/
def GrandListChallengeAnswer (ρ : ℚ) (m : ℕ) (δstar : ℚ) : Prop :=
  ListBoundHolds ρ m δstar εstar ∧ ∀ δ : ℚ, δstar < δ → ¬ ListBoundHolds ρ m δ εstar

/-- The rates the prize asks about. -/
def prizeRates : List ℚ := [1/2, 1/4, 1/8, 1/16]

/-!
Known brackets for `δ*` (Table 1 and Sections 3–4 of [ABF26]):

* `δ* ≥ J(δ_min) − o(1)` (Johnson radius): [BCIKS20], with MCA error
  `n·poly(1/η)/|F|` by [BCHKS25, Hab25, BCGM25].
* Any `δ` within `O(1/log n)` of capacity `δ_min` fails with polynomially
  many bad challenges over prime fields with smooth domains
  ([KKH26, CGHLL26, Kam26] — see `Proxigap.KKH`), which rules out
  poly-error bounds there but *not* the `ε*·|F|` form asked above.
* `ε_mca(C, δ) ≥ min(⌊δn⌋/|F|, 1)` for every linear code
  ([ABF26], Lemma 4.16 — see `mcaError_ge_of_linear`).
-/

end Proxigap
