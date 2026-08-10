# THE LEVEL LADDER CLOSES: the field sweep returns the registered prediction to the unit — **the
# level-2 maximum at `u = 16` falls `32 → 9 → 8 → 7 → 7` across `p = 17, 97, 257, 769, 2081` and
# stops dead on the lifted rung-8 shell, with the `q = 17` and `q = 97` rows EXHAUSTIVE over all
# `17 192` and `532 392` three-sparse classes and the 1-/2-sparse rows exhaustive at every field.
# Nothing anywhere exceeds `7`.** The 1-sparse family reads identically `0` from `q = 97` onward —
# **Theorem A's parity argument confirmed at four fields** — and the maximum is carried by the
# 2-sparse family, which is exactly the `(∏, Σ)` shape Theorem 6 forces. **[M-x]**
#
# And the sweep hands over one more theorem for free. The antipodal argument never used the level:
# it only needs *some* window of `c` to be end-supported, which Theorem 6 guarantees the moment any
# pin is multiplicative. Running it at every level at once:
#
# > **Theorem 8 (the level ladder, char 0).** At `ρ = 1/2`, for every level `j ≥ 2`, the char-0
# > level-`j` stratum of any syndrome with a multiplicative window lies inside a single sum-fibre,
# > hence has size `≤ C(2P₀+j, P₀)` with `P₀ = ⌊(u/2−j)/2⌋` — **`≤ C(128,63) = 2^{124.15}` at the
# > prize rung, for EVERY `j ≥ 2` simultaneously, 3.85 bits under budget, with no product pin and no
# > equidistribution input.** The cap is monotone decreasing in `j`. **[P]**
#
# **`J2` — "the level-`j` ladder stays under budget through the interval", open since the sharp
# candidate was posed — is therefore CLOSED in characteristic zero, at all levels at once.**

*Adjudication of `EXPT_the_level2_field_sweep.md` (`f9c1008`) plus one analytical extension. Short
round. **[P]** proved, **[M-x]** the experimentalist's, exhaustive where marked.*

---

## 1. LEDGER — the sweep

| `q` | 3-sparse coverage | 1-sp | 2-sp | 3-sp | **max** | excess over `7` | accident mean |
|---|---|---|---|---|---|---|---|
| 17 | exhaustive `17 192` | 32 | 32 | 32 | **32** | 25 | 29.44 |
| 97 | exhaustive `532 392` | **0** | 9 | 9 | **9** | 2 | 5.16 |
| 257 | `150k` random | **0** | 8 | 8 | **8** | 1 | 1.95 |
| 769 | `150k` random | **0** | **7** | **7** | **7** | **0** | 0.651 |
| 2081 | `150k` random | **0** | **7** | **7** | **7** | **0** | 0.241 |

- **The maximality claim is not refuted.** The tower theorem computed the `(∏,Σ)` family; the sweep
  says no other class beats it, exhaustively at two fields and over the full 1-/2-sparse families at
  all five. The scanner was validated against the previous engine on 300 syndromes and reproduces
  the banked `32`.
- **Theorem A gets a fourth, fifth, sixth and seventh field.** The 1-sparse family — two consecutive
  `σ`'s vanishing, of which one always has `C(a,j)` odd — is identically `0` at every `q ≥ 97`.
- **The carrier is the shape the theorem predicts.** At `u = 16, a = 6, b+1 = 8`, the extremal
  2-sparse syndrome is supported at `{0,6} = {0,a}`: window `0` is multiplicative (`∏A = P`) and
  window `1` collapses to the single entry `λ_{a−1}`, i.e. `Σ_{α∈A}α = 0`. That is Theorem 6's
  forced pair, and it is what attains the maximum.

## 2. THE ACCIDENT RATIO — and the caveat, amplified rather than softened

| `q` | max `− 7` | mean `C(16,6)/(16q)` | max/mean |
|---|---|---|---|
| 17 | 25 | 29.44 | 0.849 |
| 97 | 2 | 5.16 | 0.388 |
| 257 | 1 | 1.95 | 0.513 |
| 769 / 2081 | 0 / 0 | 0.651 / 0.241 | 0 / 0 |

The accident maximum never exceeds its own mean at any field tested, against the `~2^{10}` headroom
the prize instantiation needs. **The agent's caveat is correct and I want it stated more strongly
than they stated it:** every row here has a mean of order `1`–`30`, so a single syndrome *cannot*
sit far above it — the sweep measures the law's shape, not its tail. **The prize regime has mean
`2^{96.63}` against a `2^{128}` ceiling, and a tail excursion is precisely the event that would live
there and be invisible here. Five clean rows are evidence for the exponent, not for the tail.** The
missing tool is unchanged and unweakened: square-root cancellation for the subset-sum Gauss sum
`e_a({ψ(β)}_{β∈μ_u})`.

The one genuine improvement to the risk: after Theorem 8 the accident term is no longer the only
thing standing between the level ladder and the budget at levels `≥ 3` — the char-0 cap alone clears
budget at every level, so the accident exposure is confined to how far mod-`p` strata can rise above
the char-0 stratum, at a single level, with `3.85` bits of unconditional room beneath them.

## 3. THEOREM 8 — the ladder at every level

Setup as in `ORCH_the_tower_theorem.md`: `b = u/2−1`, level `j` means `a = |A| = u/2 − j`.

*Proof.* By Theorem 6, if any window of `c` is multiplicative (support `{0,a}`), then the adjacent
window is end-supported at `{a−1,a}` or `{0,1}` and reads `Σ_{α∈A}α = const` or
`Σ_{α∈A}α^{−1} = const` — a sum pin on `A` or on `A^{−1}` (inversion permutes `μ_u` and preserves
antipodal pairs, so the two cases are the same statement). The level-`j` stratum therefore lies in a
single fibre of a sum map. By Corollary 7.2 that fibre is an antipodal-swap class of size
`C(P₀+P₁, P₀)`, and here `u − 2a = 2j` gives `P₁ = P₀ + j`, so the fibre is `C(2P₀+j, P₀)` with
`P₀ ≤ ⌊a/2⌋`. ∎

At `u = 256`: `j = 2,3,4,5,6,7,8 → 2^{124.15}, 2^{123.13}, 2^{124.08}, 2^{123.04}, 2^{123.97},
2^{122.90}, 2^{123.81}`, all below `C(128,63) = 2^{124.15} < 2^{128}`. Odd levels are cheaper than
even ones for a structural reason worth recording: **`a` odd forbids full pairing, so no lifted
stratum exists at odd levels at all** — the tower steps two levels at a time, which is the same
parity that makes the fold a `2`-power phenomenon.

## 4. Standing

**BIT-GAIN 0.0000** on banked bounds (level 2 was already at `2^{117.15}`); the movement is in the
open perimeter. **`J2` closes in char 0** — the level-`j` ladder no longer needs level-by-level
argument, one antipodal cap covers all of it. The candidate `δ* = 520191/2^{20}` now stands on:
`J1` (proved for the shell coset at the top scale), `J2` (proved, char 0, this round), `J3`
(derived, kill-tested), residue (i) level 2 (proved, char 0), with the residual exposure being the
mod-`p` accident tail at the prize rung and the non-aligned sector.

**Owned:** Theorem 8 and its proof; the amplified caveat on §2 (the sweep does not test the tail and
should not be cited as if it did); the reading of the odd-level parity.

**Not claimed:** the maximality of the `(∏,Σ)` family over *all* syndromes at large `q` (measured
exhaustively only at `q ≤ 97` and over 1-/2-sparse elsewhere — this is evidence, not a theorem);
the accident tail; anything at `u = 32` this round, where the sweep was blocked.

**Dispatched:** the blocker is an engineering one and worth clearing — the measurement context
tabulates `𝔽_q` as a `q × q` array, which dies at `q = 12289` (`1.5×10^8` entries) and `q = 65537`
(`4.3×10^9`), while the meet-in-the-middle machinery only ever needs scalar add/multiply. Table-free
prime-field arithmetic unlocks the decisive `u = 32` row — **`715` predicted against the `151 880`
measured at `q = 97`, a `200×` drop driven purely by `q`, where a null result would be
unmistakable** — plus the `q = 65537` row at `u = 16` and the banked `u = 32` ladder point.
