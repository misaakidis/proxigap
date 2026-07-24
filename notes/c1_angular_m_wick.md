# Angular M Wick — phase scramble vs mass

*2026-07-24. Script: `experiments/c1_angular_m_wick.py`. C1 [OPEN].*

Follow-up to HC₂ / U-stat explore: probe **phases** of `B_M`, not `|B|`.

---

## Headline

On dens≥6 `F<0.9` mid-band (114 cells):

| probe | corr with `E₄ᴹ` | separates SOFT? |
|---|---|---|
| `phCancel` | 0.37 | mild (SOFT 0.081 vs liq 0.047) |
| `unitWick` / `cosMean` | ≈0 | **no** (all ~Wick 3 / ~0) |
| `z_null` (σ vs scramble) | 0.19 | **no** (all ≫4σ) |
| `align = \|E₄ᴹ\| / mean\|E₄ᴹ_rand\|` | 0.99 | calibrated scale, see below |

**Mechanism (SOFT vs liquid neighbor):**

| cell | `E₄ᴹ/S₂ᴹ²` | `align_vs_null` | read |
|---|---|---|---|
| `(24,8,73)` liquid | 0.31 | **0.10** | phases **beat** random null |
| `(24,7,73)` SOFT | **3.82** | **1.27** | phases ≈ **as bad as** random |
| `(22,11,89)` hiC | 11.63 | **3.85** | phases **worse** than random |

Mass-matched scramble of `arg B_M` yields `|E₄ᴹ_rand|/S₂² ∼ 3` across cells.
Liquids cancel down to ≪ that; SOFT sits at the null floor; only tiny-F / hiC
over-align. So SOFT is **loss of M-phase cancellation**, not a
super-coherent phase lock relative to `|B|`-only noise.

`unitWick ≈ 3` everywhere: equalizing `|B|` destroys the Soft signal —
confirms disease lives in **joint (mass × phase)**, but mass alone (prior
Gowers/L⁴) is insufficient and unit phases alone are too.

---

## Implication for P0

Alive attack stays:

1. **Structured phase Wick** for the actual Newton/`ψ` args of `B_M`
   (not random-null empirics; not `|B|` majorants; not unit-phase forms).
2. **U-stat Hoeffding** on primal collisions (bypass dual phases).

Dead as separators: `unitWick`, `cosMean`, raw `z_null`.
`align_vs_null` is a useful diagnostic calibration, not an independent
certificate predicate (tracks `|E₄ᴹ|` once null scale ∼3 is universal).

---

## Status

Angular explore **supports** Soft = failed M cancellation vs liquid
super-cancellation; does not yet give a proveable cut beyond `E₄ᴹ` itself.
Next: structured character-sum Err on M-quadruples, or U-stat kernels.
