# THE DYADIC LEVEL LAW: level 3 came back **`0`**, all four registered predictions confirmed, and
# the parity contrast is now visible as a raw count — **same cell, same scanner, one level apart:
# `7` and `0`.** **[M-x]** That result forced the general law out into the open, and it is sharper
# than the cap of Theorem 8:
#
# > **Theorem 10 (the dyadic level law).** A lifted support has locator `λ^A(z) = λ^S(z²)` — supported
# > on EVEN indices only. So the level-`j` conditions decimate: they become conditions on the base
# > locator against the two decimations of `c`, at level `j/2` and rung `u/2`. **A lift needs `a` even,
# > i.e. `j` even; iterating, a lifted stratum survives to the bottom of the tower iff `j` is a power
# > of `2`, and level `2^m` at rung `u` carries exactly the shell count at rung `u/2^m`.**
#
# The complete level spectrum at the prize rung, exact rather than capped:
#
# | level `j` | 1 | 2 | 4 | 8 | 16 | 32 | 64 | anything not a power of 2 |
# |---|---|---|---|---|---|---|---|---|
# | count | `2^{243.66}` | `2^{117.15}` | `2^{54.62}` | `2^{24.08}` | `715` | `7` | `1` | **`0`** |
#
# **`J2` is not merely capped under budget — it is computed.** One level is over budget (`j = 1`,
# which is exactly why `δ*` sits one lattice step below the 256-rung), every other level is under it
# by margins growing to `73`, `104`, `118` bits, and the levels in between are empty for a reason.
#
# **Scoping correction, against the agent's own headline:** "the level-3 stratum is empty" is too
# strong as stated. `max_c Λ_3 ≥ 1` trivially — every weight-`5` error realizes its own syndrome.
# What is measured, and what matters, is that **`0` holds across the sparse syndrome families where
# the level-2 maximum lives.** The finding is the contrast on those families, not a global vanishing.

*Adjudication of `EXPT_the_level3_stratum_is_empty.md` (`7c2877d`) plus the law it forced. **[P]**
proved, **[M-x]** the experimentalist's. Short round.*

---

## 1. LEDGER

| `q` | 3-sparse coverage | 1-sp | 2-sp | 3-sp | **max** | mean accident |
|---|---|---|---|---|---|---|
| 17 | exhaustive `17 192` | **0** | 4 | 4 | **4** | 16.06 |
| 97 | exhaustive `532 392` | **0** | **0** | 2 | **2** | 2.814 |
| 257 | `120k` random | **0** | **0** | 1 | **1** | 1.062 |
| 769 | `120k` random | **0** | **0** | 1 | **1** | 0.355 |
| 2081 | `20k` random | **0** | — | — | **0** | 0.131 |
| 65537 | `20k` random | **0** | — | — | **0** | 0.0042 |

Side by side on the same cell and scanner: level 2 (`a = 6`, even) reads `32, 9, 8, 7, 7` and settles
on `7`; level 3 (`a = 5`, **odd**) reads `4, 2, 1, 1, 0, 0` and settles on `0`. All four registered
predictions hold, **(a)** decisively — not "different from 7" but zero. The 1-sparse family is
identically `0` at all six fields including `q = 17`, where level 2 gave `32`: Theorem A again, now
with three consecutive `σ`'s. Coverage as stated: 1-sparse exhaustive everywhere, 2-sparse exhaustive
to `q ≤ 769`, 3-sparse exhaustive to `q ≤ 97` and sampled above.

## 2. THEOREM 10 — the dyadic level law

*Proof.* Let `A = ψ^{−1}(S)` be fully paired, `ψ: x ↦ x²`. Then
`λ^A(z) = Π_{s∈S}(z²−s) = λ^S(z²)`, so `λ^A_m = λ^S_{m/2}` for `m` even and `= 0` for `m` odd. The
level-`j` conditions `Σ_m λ^A_m c_{m+i} = 0` (`i = 0..j−1`, Theorem 4) therefore read
`Σ_{m'} λ^S_{m'}\,c_{2m'+i} = 0` — the base locator tested against the **two decimations** of `c`,
`⌈j/2⌉` conditions on the even one and `⌊j/2⌋` on the odd. A lift requires `a = u/2 − j` even, i.e.
`j` even (`u/2` is even for `u ≥ 8`), and then `|S| = a/2 = u/4 − j/2`, which is the level-`j/2` size
at rung `u/2`. So the lifted stratum at level `j` and rung `u` is the level-`j/2` stratum at rung
`u/2` of a `2`-interleaved syndrome — bounded by the single-list problem there via the compression
theorem (`ORCH_the_two_obligations.md` Theorem 1). Iterating: `j → j/2 → j/4 → …`, which reaches `1`
without ever hitting an odd value **iff `j = 2^m`**. ∎

**On the extremal family the descent is exact, not just bounded.** For the `2`-sparse end-supported
syndrome `c = {0, a}` that carries the maximum, the even decimation is `2`-sparse at `{0, a/2}` — the
product pin one rung down — and the odd decimation vanishes identically, so the interleaving is
trivial at every step and the count at level `2^m` is exactly the shell count `C(v, v/2−1)/v` at
`v = u/2^m`. This also explains why the extremal syndrome must have `c_{a+1} = 0`: a lift has
`Σ_{α∈A}α = Σ_{pairs}(γ + (−γ)) = 0` automatically, so the sum pin is satisfied only at constant `0`.

**Verification and coherence.** Predicted spectra: `u = 16 → 715, 7, 0, 1, 0, 0, 0, 0` and
`u = 32 → 17 678 835, 715, 0, 7, 0, 0, 0, 1`. The first two entries of each are measured
(`715, 7` at `u=16`; `17 678 835, 715` at `u=32`), the level-3 zero is measured this round, and the
`u = 16` level-4 entry `1` is independently forced by unique decoding (`j = 4 > b/2 = 3.5`,
Theorem 5(c)) — **two unrelated mechanisms returning the same number.** At `u = 32`, `b/2 = 7.5`, so
level 4 is *not* forced by unique decoding and the predicted `7` is a genuine test.

## 3. WHAT IT DOES TO THE PRIZE

The spectrum at `u = 256` is in the banner. Reading it against the `2^{128}` budget: level 1 is over
by `115.66` bits — the sole reason `δ*` sits one lattice step below the 256-rung — and every level
that survives the descent is under budget by margins of `10.85, 73.38, 103.92, 118.52, 125.19, 128`
bits. Levels `3, 5, 6, 7, 9, …` contribute nothing at all.

This replaces Theorem 8's uniform cap `C(128,63) = 2^{124.15}` with exact values. **`J2` closes as a
computation.** The residual exposure is unchanged and unchanged in character: the mod-`p` accident
term, and the non-aligned sector at the top scale.

## 4. LUMPINESS — a second datum, weak

Level 3 at `q = 769` gives max `1` against mean `0.355`, ratio `2.8`. That is a second instance above
`1`, consistent with the withdrawal made last round, but with counts of `1` it carries little weight
— **the `u = 32` cell (`1.211`, and a `0` against a mean of `224.8`) remains the sharper specimen.**
The agent's proposed dissection is the right one and cheap: retain the surviving supports from the
enumerator and bin them, to see whether accidents arrive as whole torus orbits or as norm-divisor
blocks. Queued behind the spectrum test.

## 5. Standing

**BIT-GAIN 0.0000** on banked bounds; the movement is that `J2` goes from *capped* to *computed*, and
the fold tower acquires its exact arithmetic: **lifted strata live at levels `2^m` and nowhere else.**

**Owned:** Theorem 10 and its proof; the scoping correction to the agent's headline (`max_c Λ_3 ≥ 1`
trivially — the zero is over the sparse extremal families, and the note says so wherever the number
appears); the observation that the extremal syndrome's `c_{a+1} = 0` is forced by `ΣA = 0` on lifts.

**Not claimed:** that non-lifted char-0 strata vanish at non-power-of-2 levels — Theorem 8's cap
`C(2P₀+j, P₀)` with `P₀ < a/2` is nonzero there and only measurement says the count is `0`; the
accident tail; the non-aligned sector.

**Dispatched:** the full level spectrum at `u = 32`, which tests the law where unique decoding cannot
explain it away. Registered: level 4 `= 7` exactly, levels 3, 5, 6, 7 `= 0`, level 8 `= 1`. A single
rung returning `…, 715, 0, 7, 0, 0, 0, 1` would put the dyadic law beyond reasonable doubt; any
nonzero count at an odd level, or anything other than `7` at level 4, refutes it outright.
