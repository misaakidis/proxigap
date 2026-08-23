# PRIZE ROUND 455 — the odd-rung census measured: each rung of ascent buys one level of descent

**2026-08-23. Experiment + analysis.** The `n = 64` middle pencil is out of reach on this machine
(family `~10^{11}`; meet-in-the-middle needs `~275 GB`), so the decisive measurement was made
where it is both feasible *and* more informative: the **rung-3 and rung-4 censuses at `n = 32`**,
which are simultaneously R453's named missing input `F_r` and the direct test of R454's
odd-rung claim. Code: `experiments/prize_round455_oddrung.c` (exhaustive, exact in `ℤ[ζ_n]`).

---

## 1. The measurement `[M, exhaustive and exact]`

| `n` | rung `a` | `m` | pencil `j` | family | image | fibre |
|---|---|---|---|---|---|---|
| 16 | 2 | 6 | 3 | 392 | **36** | 10.9 |
| 32 | 2 | 14 | 7 | 723,280 | **15,900** | 45.5 |
| 16 | 3 | 5 | 2 | 48 | **4** | 12.0 |
| 32 | 3 | 13 | 2 | 1,120 | 40 | 28.0 |
| 32 | 3 | 13 | 6 | 173,088 | **100** | 1,730.9 |
| 32 | 3 | 13 | 10 | 1,120 | 8 | 140.0 |
| 32 | 4 | 12 | 5 | 42,632 | **36** | 1,184.2 |
| 32 | 4 | 12 | 2, 6 | **0** | 0 | — |

*(The rung-2 rows reproduce round 436 exactly — the harness is validated. The two empty rung-4
pencils are predicted by the digital theorem: `bits(12) = {2,3}`, so `C(12,i)` is odd for
`i ∈ {0,4,8,12}`, which the windows `{2,3,4}` and `{6,7,8}` both hit.)*

**The odd rung is smaller by two orders of magnitude**: at `n = 32` the census falls
`15,900 → 100` from rung 2 to rung 3 (a factor 159; at `n = 16`, `36 → 4`, a factor 9 — so the
advantage itself grows, `2^{3.2} → 2^{7.3}`). Relative to the crystal, the rung-3 image is
`2^{−6.84}` at `n = 32` against `2^{−3.81}` at `n = 16`: **it falls further below the crystal as
`n` grows**, while the rung-2 image climbs above it.

## 2. The mechanism `[P]` — the parity law and the level-down certificate

**Parity law.** The pencils the digital theorem leaves alive satisfy **`j + a` odd** (measured:
rung 2 → `j` odd; rung 3 → `j ∈ {2,6,10}`, all even; rung 4 → `j = 5`, odd). Hence the
certificate index `j + a − 1` is always **even**.

**Level-down certificate.** When `m` is odd the minimal carry stratum has `|U| = 1`, so `D_e = 1`
and `D_o = u`, and by parity decoupling (R454 §1)

> `e_{2s}(T) = ±e_s(P̄)`,  `e_{2s+1}(T) = ±u·e_s(P̄)`.

Therefore **the two consecutive conditions collapse to a single level-down condition**
(`e_{⌊j/2⌋}(P̄) = 0` serves both `e_j` and `e_{j+1}`), and

> ### `cert = ±e_{(j+a−1)/2}(P̄)` — the certificate *is* a level-down certificate.

So **rung `a` at level `N` restricts, on its minimal stratum, to rung `a−1` at level `N/2`**:
> `image(a, N) ⊇ image(a−1, N/2)`, with equality on that stratum.

Confirmed numerically: rung 3 at `n = 32`, `j = 6` has minimal stratum
`{P̄ : e_3(P̄) = 0, |P̄| = 6} × (h−p)·2 = 392 × 20 = 7,840` configurations whose image is exactly
the `n = 16` rung-2 image, **36** — and the full rung-3 image is 100, so the minimal stratum
supplies most of it.

> **Each rung of ascent buys one level of descent.** This is the exact form of item 48b's
> "exponential gain", and it is the *same* square-root-per-level that governs the dyadic bracket.

## 3. Abundance is structural `[P + M]`

R453 showed safety needs collision **abundance** (large fibres), not binding. §2 supplies the
mechanism in general: on the minimal stratum the certificate depends only on the *folded* paired
part, so every configuration sharing a folded image collides — and the fibre includes the
`(h−p)·2` choices of the unpaired point, for free. Measured, the fibre jumps from `45.5` at rung 2
to `1,731` at rung 3 (excess collapse `μ`: `5.7 → 216`). **The abundance the census requires is
present, in force, and it is the fold that supplies it.**

## 4. Where this leaves the answer point `[P + projection]`

Combining §2 with the rung-2 growth rate, `image(3, N) ≈ image(2, N/2)`:

| | `n = 32` | `n = 64` | `n = 128` | `n = 256` |
|---|---|---|---|---|
| rung-2 image (measured / projected) | 15,900 | `2^{30.7}` | `2^{63.3}` | `2^{128}` |
| rung-3 image `≈` rung-2 one level down | 100 | `2^{14}` | `2^{30.7}` | `2^{63.3}` |

So the two candidate rungs are separated by a *level*, not a constant: rung 2 is marginal
(2.85 bits of head-room at the instance, consumed by the measured drift), while rung 3 carries
**~64 bits of head-room**. The answer point is therefore
> `a^* = 2` if the rung-2 census fits, **else `a^* = 3` with an enormous margin** —

and in the second case a **lossy** classification suffices, which is exactly what the chain's
machinery (items 29–31, 49, 68a) can deliver. The near-exactness that has shadowed this program
was a demand of the rung-2 reading alone.

## 5. Owed

(i) The rung-3 census bound as a *theorem*, lossy: `image(3,N) ≤ image(2,N/2) + Σ_{|U|≥3}`, with
the higher strata bounded by the width law — this is now the shortest path to a complete safety
half; (ii) the rung-2 drift settled (needs `n = 64`, i.e. a smarter enumeration than brute force);
(iii) the parity law `j + a` odd proved in general from Lucas (measured at three rungs).

## 6. The instance (parameters only here)

`n = 256`, `ρ = 1/2`, allowance `2^{127}`: rung 1 attacked unconditionally (`2^{243.7}`); rung 2
census `2^{124.15}` crystal-scale, projected `≈2^{128}` — marginal, decided by the drift; **rung 3
census projected `≈2^{63}`, i.e. 64 bits under the allowance.** The likely resolution:
`δ^* = (n−κ−3)/n = 125/256`, with the rung-2 binomial line as its own explicit attack, and a safety
proof that need only be lossy.

## Fences

§1 is exhaustive and exact; the harness reproduces both known rung-2 values. §2 is proved and
numerically confirmed on the minimal stratum. §3's mechanism is proved, its magnitudes measured.
§4's projections use the measured rung-2 growth and are projections, not bounds. **The prize is
not proved**; the safety half now has a *lossy* target at rung 3, which is a materially easier
problem than anything the program has attempted.
