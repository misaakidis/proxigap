# PRIZE ROUND 611 — THE LADDER BITES, THE CONJECTURE HOLDS: the accounting ladder is validated on all 495 actual deaths (zero violations) and **kills the `u ≢ v (mod 8)` half of the Boolean family at every scale tested** — the family's congruence CLIMBS ONE BIT (mod 4 to exist, mod 8 to survive the ladder; at `h = 8` no mod-8 pair exists, so the family dies entirely); the ladder is strictly deeper than the Boolean phase; and the ONE-BRACKET CONJECTURE IS CONFIRMED EXHAUSTIVELY AT `n = 32` — zero core deaths over all 43M pair-free child pairs, only `(4,2)` monomial-partner deaths

**2026-08-27. Experimental round (freeze lifted) + analysis.** Scripts:
`experiments/r611_{ladder,pattern,onebracket,confirm}.py`. Three results, each decisive for its
thread; the symbolic targets they set are stated at the end.

---

## 1. The accounting ladder is validated `[M; exhaustive]`

All record-3 deaths at `n = 8` (`m ≤ 8`: 27 deaths) and `n = 16` (`m ≤ 7`: 468 deaths) —
non-pair-free, since pair-free deaths do not exist there — satisfy **every line** of R610's
ladder: 495 deaths, zero violations. The derivation stands.

## 2. THE MOD-8 REFINEMENT — the ladder kills inside `𝔅` `[M; complete at four scales]`

Evaluating the residue-mass (support-only) ladder on every Boolean-family member:

| `h` | members | ladder-killed | survivors | law |
|---|---|---|---|---|
| 8 | 4 | **4** | 0 | no `u ≡ v (8)` pair exists |
| 16 | 24 | **16** | 8 | survive ⟺ `u ≡ v (mod 8)` |
| 32 | 112 | **64** | 48 | same, zero exceptions |
| 64 | 480 | **256** | 224 | same, zero exceptions |

All failures are at the **top line** (`Σ_T ⌊\text{cellsum}/h⌋ ≢ C(m,3)/2`). Hence:

> ### **the ladder-killed members can never die, at their conductor — and the family's defining congruence climbs one bit: `u ≡ v (mod 4)` to pass the Boolean phase (R590), `u ≡ v (mod 8)` to pass the accounting ladder.** The ladder kills strictly inside `𝔅`: it is **independent of and deeper than the Boolean phase** (R610 §4's question, settled). The `h = 16` survivors were scanned over all `2^{10}` words each: zero exact deaths (consistent with B166) — the survivors await the next layer.

**The congruence-climbing conjecture** `[new]`: the mod-4 accounting level (summing the exact
per-pair conditions, R610 §6(c)) should force `u ≡ v (mod 16)`, and each further level one more
bit — the cascade empties the family at every conductor once the congruence exceeds the range.
The first two rungs of the cascade are now theorems-at-scale (R590's mod 4; this round's mod 8).

## 3. THE ONE-BRACKET CONJECTURE CONFIRMED AT `n = 32` `[M; exhaustive]`

Via exact ring division and a hash-join over `e₂(B)` values, the census covers **all** pair-free
child pairs at parent conductor 32 (children on `μ_{16}`; 6,432 × 6,561 pairs decided):

> ### `X₃ = 0` occurs **only** at `(α, β) = (4, 2)` — 288 deaths, every one with a monomial partner. **Zero deaths on the core (`α, β ≥ 3`).** The one-bracket conjecture (R594 §4) holds exhaustively at the largest scale tested: on the core, a single bracket never dies, and the seam lemma needs no simultaneity there.

## 4. The symbolic targets these results set

**(a) The mod-8 theorem** — prove `Σ_T ⌊\text{cellsum}/h⌋ ≡ C(m,3)/2 (mod 2) ⟺ u ≡ v (mod 8)`
on the family, parametrically: a three-strata staircase computation with a measured answer to
aim at; closing it kills half the family at every conductor by a proof, not a census. **(b) The
mod-4 ladder** — derive the second-order accounting identity and test the mod-16 prediction.
**(c) The one-bracket lemma** — with the core now exhaustively clean at two scales, the
monomial-shadow route (R595) gains priority: prove that a bracket death forces the partner
factor to be a monomial (`β ≤ 2`), and the seam closes without simultaneity.

## 5. Fences

§1–§3 are measurements: exhaustive at their stated scales, and only there (the mod-8 law is a
theorem-shaped pattern with four-scale confirmation, not yet a theorem; the one-bracket
statement is exhaustive at `n ≤ 32` and open beyond). The congruence cascade beyond mod 8 is
conjecture. Nothing here touches the per-prime side or the assembly.

**The prize is not proved.**
