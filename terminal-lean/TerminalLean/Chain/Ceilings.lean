/-
# TerminalLean.Chain.Ceilings — C9 and C10 at the prize calibration

**What this file says, in plain mathematics.**  CHAIN C9 reduces the whole
instance question to **four inequalities in `(n, ρ, Q, E)`**, and insists that
they be read *exactly*, not to leading order:

> *"That correction is not cosmetic — it is what decides the instance": at
> `(n,ρ,Q,E) = (256,½,255,128)` the leading forms of the first two give
> `256 ≤ 255` and `256 ≤ 254`, both false, while the exact ones give
> `251.63 < 255` and `124.15 ≤ 127`, both true.  The prize's entire margin is
> the Stirling correction of a central binomial coefficient.*

This file discharges the exact forms as **integer** inequalities, kernel-checked
(`decide` on `choose = descFactorial / factorial`, the trick already used for
`Obligations.choose_256_128_lt`).  No floating point, no Stirling estimate, no
`native_decide`.

At the prize calibration `n = 256`, `ρ = 1/2`, `Q = 255`, `E = 128`, so
`A = Q − E = 127`; and at the answer point `a = 2`: `κ = 128`, `s = κ + a = 130`,
`m = n − s = 126`, `h = n/2 = 128`.

| CHAIN C9 row | exact form | here | verdict |
|---|---|---|---|
| collapse `n ≤ Q/H(ρ)` | `log₂C(n,s) < Q` | `C(256,130) < 2²⁵⁵` | **holds** |
| census `n ≤ 2A/H(ρ)` | `log₂C(h,m/2) ≤ A` | `C(128,63) < 2¹²⁷` | **holds**, by `≈ 2.8` bits |
| attack `nH(ρ) − log₂n > A+1` | `log₂[C(n,κ+1)/n] > A+1` | `256·2¹²⁸ < C(256,129)` | **holds** |
| cleanness `(n/4)log₂(n/4) ≤ Q` | — | `384 ≤ 255` | **FAILS** |

The last row is the honest one: **C4's weight floor does not certify cleanness
at the prize**, by a margin of `384 − 255 = 129` bits.  That is exactly why K3
("cleanness at the named prime") is an open item of Part D rather than a
corollary of C4 — and why CHAIN C5 insists the question be *computed* for the
named `p`, not averaged over primes.

`ceiling_band_*` then corroborate C10's octave at this calibration: the
previous power of two is **not attacked** and the next one **fails the census**,
so `256` is the only length at which the question is live.
-/
-- Targeted imports (the monolithic `import Mathlib` OOMs 16 GB machines).
import TerminalLean.Instance
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic

namespace TerminalLean.Chain

open TerminalLean

/-! ### C9 — the four ceilings at `(n, ρ, Q, E) = (256, ½, 255, 128)` -/

set_option maxRecDepth 8000 in
/-- **C9, collapse row.**  `log₂ C(n, s) < Q` at `s = 130`: the pigeonhole of
A13 has room, so `ε_pg = ε_ca` with no proximity loss.  (CHAIN's `251.63 < 255`;
the leading-order form `n ≤ Q/H(ρ)` reads `256 ≤ 255` and is *false*.)

*Redundancy note.*  This is C9's **nominal** form (`Q = 255`).  The row is
already discharged *robustly* — for every admissible `p`, at every threshold —
by the pre-existing `Obligations.choose_lt_card` (`C(256,s) < p`), which is
what `Obligations.certified_collapse` actually uses. -/
theorem ceiling_collapse : Nat.choose 256 130 < 2 ^ 255 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

set_option maxRecDepth 8000 in
/-- **C9, census row.**  `log₂ C(h, m/2) ≤ A` at `h = 128`, `m/2 = 63`,
`A = 127`: the antipodal enumerator of B15 fits inside the allowance, so safety
at rung 2 is *conceivable*.  (CHAIN's `124.15 ≤ 127`; the leading-order form
reads `256 ≤ 254` and is *false*.)

*Robustness.*  `2^A` here is the nominal `2^127`; the true allowance is
`p/2^128 > 2^126`.  `census_within_allowance` below states the row against the
actual allowance, for every admissible prime. -/
theorem ceiling_census : Nat.choose 128 63 < 2 ^ 127 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

set_option maxRecDepth 8000 in
/-- **C9, attack row.**  `C(n, κ+1)/n > 2^{A+1}` at `n = 256`, `κ+1 = 129`:
rung 1 is killed outright by C6's unconditional attack. -/
theorem ceiling_attack : 256 * 2 ^ 128 < Nat.choose 256 129 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

/-- **C9, cleanness row — it FAILS at the prize.**  C4's weight floor gives
`w ≥ p^{4/n}`, hence *no accident at all* once `(n/4)·log₂(n/4) ≤ Q`; at
`n = 256` that asks `64·6 = 384 ≤ 255`, which is false by `129` bits.

So the prime's cleanness is **not** discharged by size at this instance: K3 is
a genuinely open item, decidable per instance (C5) but not implied by C4.  This
is the "structural deficit" of CHAIN C4's closing sentence — *"the norm route is
saturated: the residual deficit is structural, not a missing trick."* -/
theorem ceiling_cleanness_fails : ¬ (64 * 6 ≤ 255) := by decide

/-! ### The census margin, exactly

CHAIN C7's budget is a **ratio**: safety needs `X + log₂(1+Θ) ≤ A` with
`X = log₂ C(h, m/2)`.  Pinning `X` between consecutive powers of two turns
CHAIN's `124.15` into a machine-checked bracket, and the honest headroom
`A − X ∈ (2, 3)` bits into an integer statement.

**This headroom is the quantity C7's R435 amendment measures against.**  B44's
reflection stratum contributes `log₂(1+Θ) ≈ log₂(n/4) ≈ 6` bits at the crystal
pencil, which is `≫` the `2`-to-`3` bits proved here: so the *family-level*
budget is true but **insufficient**, and the operative budget is image-level by
the two-horn rule (B32/B44).  The bracket below is therefore not "the safety
margin" — it is the exact size of the room the two-horn accounting has to work
in. -/

set_option maxRecDepth 8000 in
/-- `2¹²⁴ < C(128,63)`: the enumerator is not smaller than CHAIN says. -/
theorem census_lower : 2 ^ 124 < Nat.choose 128 63 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

set_option maxRecDepth 8000 in
/-- `C(128,63) < 2¹²⁵`: so `X = log₂ C(128,63) ∈ (124, 125)` — CHAIN's
`124.15` — and the headroom at the prize is `A − X < 3` bits.
(CHAIN C13: *"a margin of `x` bits is really a distance `Δn` to a cliff"*.) -/
theorem census_upper : Nat.choose 128 63 < 2 ^ 125 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

/-- The headroom is strictly between 2 and 3 bits: `2 < A − X < 3`.  Compare
B44's `≈ 6` bits of deep-stratum excess — the gap the two-horn budget must
close. -/
theorem census_margin_lt_three : 4 * Nat.choose 128 63 < 2 ^ 127 := by
  calc 4 * Nat.choose 128 63 < 4 * 2 ^ 125 := by
        exact (Nat.mul_lt_mul_left (by norm_num)).2 census_upper
    _ = 2 ^ 127 := by norm_num

theorem census_margin_gt_two : 2 ^ 126 < 4 * Nat.choose 128 63 := by
  calc (2 : ℕ) ^ 126 = 4 * 2 ^ 124 := by norm_num
    _ < 4 * Nat.choose 128 63 := by exact (Nat.mul_lt_mul_left (by norm_num)).2 census_lower

/-- **The census row against the real allowance.**  For *every* admissible
prize field — not just the nominal `Q = 255` — the antipodal enumerator
`Ξ₀ = C(h, m/2) = C(128,63)` is **within** the allowance `ε*·|𝔽| = p/2^128`:

`2^128 · C(128,63) ≤ p`.

This is C9's census row in the library's own predicate, and it is the precise
sense in which "safety at rung 2 is conceivable" at the prize.  It does *not*
say safety holds: by C7's R435 amendment the family-level budget also has to
absorb `log₂(1+Θ)`, and B44 puts `≈ 6` bits there against the `2`-to-`3` bits
of headroom bracketed above. -/
theorem census_within_allowance (P : PrizeField) :
    P.WithinAllowance (Nat.choose 128 63) := by
  refine le_trans ?_ (le_of_lt P.lower)
  calc 2 ^ 128 * Nat.choose 128 63 ≤ 2 ^ 128 * 2 ^ 125 :=
        Nat.mul_le_mul_left _ (le_of_lt census_upper)
    _ ≤ 2 ^ 254 := by norm_num

/-! ### C10 — the octave, at this calibration

CHAIN C10: *the band contains at most one power of two*, and at the prize
calibration the unique one is `256` (`n_min ≈ 139`, `n_max = 261`).  The two
neighbouring powers of two are excluded for **different** reasons, and both
exclusions are integer facts. -/

set_option maxRecDepth 8000 in
/-- **The previous power of two is not attacked.**  At `n = 128`, `κ = 64`,
C6's census `C(128,65)/128` is below `2^{A+1} = 2¹²⁹` (CHAIN's `≈ 117 < 129`),
so rung 1 survives there and `128` is below the band's lower edge. -/
theorem band_below : Nat.choose 128 65 < 128 * 2 ^ 128 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

set_option maxRecDepth 8000 in
/-- **The next power of two fails the census.**  At `n = 512` the answer
point has `h = 256`, `m/2 = 127`, and `C(256,127)` already exceeds the whole
allowance `2^A = 2¹²⁷` — the safety half is *false* there, which is CHAIN
C13's cliff. -/
theorem band_above : 2 ^ 127 < Nat.choose 256 127 := by
  rw [Nat.choose_eq_descFactorial_div_factorial]
  decide

end TerminalLean.Chain
