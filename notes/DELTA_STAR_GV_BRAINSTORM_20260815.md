# BRAINSTORM — δ* versus the GV radius: the half-coordinate law, and a correction to the season's identification
**2026-08-15.** The season has said since the sandwich round that "δ* = the q-ary GV radius,
matched to 1e-6". Stress-testing that at the resolution the prize actually asks about (the
integer radius `t`, since `δ = t/n` is quantized) changes the statement.

> **Finding 1 (correction).** At the prize instance, `t_GV = t* + 1` at rates **1/2, 1/4, 1/8**,
> and `t_GV = t*` only at rate **1/16**. So at three of four rates the GV radius is one
> coordinate *above* the prize threshold, and the intervening radius is **below GV yet already
> unsafe** (`μ ≤ 1` but `qμ > 2^{127}`; Part A margins there: 87.1 / 49.1 / 99.5 bits).
> "δ* = GV" is right asymptotically and **wrong at finite `n` at the integer resolution.**
>
> **Finding 2 (the half-coordinate law).** Exactly:
> **`H_q(δ*) = (1−ρ) − (1 − 127/b)/n`**, `b = log₂q` — the GV condition with its right-hand side
> lowered by one coordinate's worth of entropy, minus the 127 bits of allowance. At `b = 255`
> that is `(1−ρ) − 0.502/n`: **δ\* is half a coordinate below GV.** The season's mysterious
> "1e-6" is literally `128/(n·b) = 4.79×10⁻⁷`.
>
> **Finding 3 (the phase).** Because the systematic shift is ~half a step, whether `t*` and
> `t_GV` coincide is decided by the *fractional position* of the GV crossing on the integer
> lattice — a phase, not a structure. Measured distances to GV: 1.160 / 1.311 / 1.113 / 0.591
> steps.
>
> **Finding 4 (field dependence).** `δ*`, the gap to GV, and the slack all depend on `b`, not
> just `ρ`. At rate 1/16 the slack under `2^{127}` runs
> `173.6 (b=248), 151.8, 118.0, 72.3, 14.5 (b=252), 193.9, 113.1, 20.4 (b=255), 167.7 (b=256)`.
> **Which rate is "hardest" is a property of `(ρ, q)`, not of `ρ`.**
>
> **Finding 5 (a banked-ledger correction).** The banked `log₂(qμ)` values were computed with the
> leading entropy term `nH₂(δ)` and no Stirling correction; the exact values are lower by
> `½log₂(2πnδ(1−δ))` = **10.3 / 10.1 / 9.7 / 9.3 bits** (predicted and measured agree to 0.1).
> `s*` is unchanged (4113/3358/2261/1409 — cross-checked exactly), but the slacks are
> **167.9 / 204.3 / 152.7 / 20.4 bits**, not the banked 157.6/194.2/142.9/11.1. The rate-1/16
> knife-edge is **20.4 bits**, not 11.1.

---

## 1. Why GV at all — and why not Johnson or capacity

`ε_mca` is a *probability over γ*: it asks whether a **typical** point of a line has a codeword
within `t`. The typical-word threshold for "any codeword within radius `t` exists" is exactly
where the syndrome density `μ` crosses 1 — the GV radius. Johnson governs worst-case **list
sizes**; capacity governs where lists stop being controlled at all. The prize's quantity is a
measure, so it lands on GV, not on either of the others. The ladder at the prize instance:

| rate | Johnson `1−√ρ` | δ* = t*/n | GV = t_GV/n | capacity `1−ρ` |
|---|---|---|---|---|
| 1/2 | 0.292893219 | 0.496077538 | 0.496078491 | 0.5 |
| 1/4 | 0.500000000 | 0.746797562 | 0.746798515 | 0.75 |
| 1/8 | 0.646446609 | 0.872843742 | 0.872844696 | 0.875 |
| 1/16 | 0.750000000 | 0.936156273 | 0.936156273 | 0.9375 |

δ* sits a hair under GV and a clear distance under capacity — consistent with [CS25] (mutual
correlated agreement fails *up to capacity*) and with [Kam26] (subgroup counterexamples give
`poly(n)` close points, which never reach `2^{127}` and so cannot move δ*).

## 2. The reframing: ε* is "half a field", so δ* is the square-root radius

`ε* = 2^{−128}` and `q ≈ 2^{255}`, so **`ε* ≈ q^{−1/2}`**. The prize therefore asks:

> *at what radius does the syndrome density cross `q^{−1/2}` (rather than GV's `1`)?*

Density changes by a factor `q` per unit step of `t`, so a `√q` change in the target is **half a
step** in radius. That single observation produces Findings 1–3 at once, and it re-lands the
season's recurring square-root-cancellation motif in the *definition* of the threshold rather
than in its proof.

## 3. What the correction changes for the program

- **"Prove the safe half up to GV" is the wrong target.** At three rates there is a radius that
  is below GV and already unsafe. The correct target is the integer `t*`, defined by the
  half-coordinate law, and nothing else.
- **The open statement (★) gets slightly easier.** The required concentration factor at rate
  1/16, `b = 255`, is `2^{20.4}` (not `2^{11.1}`); the other rates need `2^{152}`–`2^{204}`.
- **The knife-edge is an accident.** At `b = 253` the rate-1/16 slack is 193.9 bits; at `b = 252`
  it is 14.5. Any claimed δ* must be stated per `(ρ, q)` — a prize submission that reports a
  rate-indexed answer without fixing the field is under-specified.
- **The determination is discretely robust.** One step moves `qμ` by 251–255 bits, so knowing the
  adversarial maximum to within `2^{150}` pins `t*` at three of four rates. Only the
  phase-unlucky rate needs sharp control. That is the most encouraging structural fact the
  program has: the prize does not require a tight bound, only a bound tighter than one step.

## 4. Loose ends worth chasing

1. **Is the phase equidistributed?** Sweeping `(n, ρ, b)` and looking at the fractional part of
   the GV crossing on the integer lattice — is it Weyl-equidistributed, or does the 2-power
   structure of `n = 2^20` and `b ≈ 255` bias it? If biased, "δ* = GV" may be *systematically*
   right or wrong for STARK-shaped parameters.
2. **The exact ε_mca at t\*.** Everything here is about the entropy floor `qμ`. The true
   `ε_mca(t*)` is `max B/q`, and (★) is exactly the claim that it does not exceed the floor by
   more than the slack. The half-coordinate law says how much slack there is; it says nothing
   about whether it is enough.
3. **Other ε\*.** For an `ε* = q^{−c}` the law reads `H_q(δ*) = (1−ρ) − (1 − c)/n`: the threshold
   moves by `c` coordinates. At `c = 1` (i.e. `ε* = 1/q`, one bad slope allowed) δ* is exactly one
   coordinate below GV; at `c → 0` it converges to GV from below. **The prize's `c = 127/255 ≈ ½`
   is the midpoint of that family** — worth noting when generalizing the result.

## 5. Fences

All numbers computed with `lgamma`-based exact binomial logs (absolute error `≲10⁻⁹` bits) at
`n = 2^20`, `b` as stated; `s*` values reproduce the banked ledger exactly, which cross-validates
both. The half-coordinate law is an identity given `Vol(t) ≈ C(n,t)(q−1)^t ≈ q^{nH_q(δ)}` (the
one-term approximation to the ball volume; the omitted lower-order terms are `O(t/(q(n−t)))`
relative — utterly negligible at `q = 2^{255}`). The Stirling correction is derived and matched
numerically. Findings 1, 3, 4 concern the *entropy floor*, which is a lower bound on the
adversarial maximum: they fix where the threshold **must** be if (★) holds, and they do not
prove (★). **The prize is not proved.** HANDOFF untouched per instruction.
