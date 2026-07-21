# Extremal-incompatibility at `ρ ≤ 1`: the `s^{2/3}` branch is the `3|s` locus

*2026-07-20. Attacking the best-next lemma of `targetE_conic_density_aware.md`:
at critical density, drop CZ's `s^{2/3}` branch for the collision pencil.
Experiment: `experiments/targetE_extremal_incompatibility.py`. **Outcome: the
lemma splits cleanly on `3|s`. When `3|s`, `max N = 2s` exactly (cube triples —
Stepanov-scale and worse). When `3∤s` (incl. all FFT `s=2^v`), `N/s^{2/3}`
decays with fitted `δ ≈ 0.39` over `s=16…128`, and `N/(s²/p)` stays `O(1)`.
So GV/CZ extremals at prize are exactly the char-0 `3|s` obstruction already
named in the handoff — not a generic density-blind ceiling for the prize
domain.** Does not yet prove `O(1)`; does relocate the `s^{2/3}` term.*

## The proposed lemma (sharpened)

> **Conjecture (extremal-incompatibility, prize form).** Let
> `N(u,v) = #(μ_s² ∩ C_{u,v})` for the disc-`−3` collision pencil. If
> `s ≤ √p` and `3 ∤ s`, then
> `max_{u,v} N(u,v) ≤ C_ε\, s^{2/3−δ}` for some absolute `δ > 0`
> (measured `δ ≈ 0.39`), or stronger `≤ C (s²/p)(\log s)^C`.

Equivalently: CZ's `max(C s^{2/3}, C' s²/p)` is governed by the **density**
branch on the prize domain `s=2^v`, `s ≍ √p`.

## Measured split at `ρ ≈ 1`

### When `3|s`: `max N = 2s` exactly

| `s` | `p` | `ρ` | `maxN` | `N/s` | `N/s^{2/3}` |
|---|---|---|---|---|---|
| 12 | 157 | 0.96 | 24 | **2.000** | 4.58 |
| 15 | 211 | 1.03 | 30 | **2.000** | 4.93 |
| 21 | 421 | 1.02 | 42 | **2.000** | 5.52 |
| 24 | 577 | 1.00 | 48 | **2.000** | 5.77 |
| 36 | 1297 | 1.00 | 72 | **2.000** | 6.60 |
| 48 | 2161 | 1.03 | 96 | **2.000** | 7.27 |
| 60 | 3541 | 1.01 | 120 | **2.000** | 7.83 |
| 63 | 3907 | 1.01 | 126 | **2.000** | 7.96 |
| 72 | 5113 | 1.01 | 144 | **2.000** | 8.32 |

Every tested `3|s` point has `N/s = 2` to three decimals — the **cube-triple**
locus (`max N = 2s`), already identified in `handoff_targetE_layer2_2026-07-20.md`
as the char-0 obstruction present iff `3|s`. This *is* a Stepanov-scale (in fact
linear) extremal, and it is **classified**, not a mystery density-blind
configuration.

### When `3∤s`: `N/s^{2/3}` decays; density ratio stays `O(1)`

| `s` | `3|s` | `p` | `maxN` | `N/s^{2/3}` | `N/(s²/p)` |
|---|---|---|---|---|---|
| 8 | N | 73 | 7 | 1.750 | 8.0 |
| 16 | N | 257 | 9 | 1.417 | 9.0 |
| 20 | N | 401 | 11 | 1.493 | 11.0 |
| 28 | N | 757 | 11 | 1.193 | 10.6 |
| 32 | N | 929 | 11 | 1.091 | 10.0 |
| 40 | N | 1601 | 13 | 1.111 | 13.0 |
| 56 | N | 3137 | 14 | 0.956 | 14.0 |
| 64 | N | 4289 | 13 | 0.813 | 13.6 |
| 80 | N | 6481 | 14 | 0.754 | 14.2 |
| 128 | N | 16001 | 16 | 0.630 | 15.6 |

**2-power fit** (`s=16…128`): `N/s^{2/3} ∼ s^{-0.394}` (`δ ≈ 0.39`).
Raw `maxN` grows slowly (`7→16` over `8→128`); `N/(s²/p)` stays in `[8,16]`.

### Fixed-`s` density sweep (earlier run)

At fixed `s∈{16,32,64}`, `N/s^{2/3}` **increases** with `ρ` (toward the
Stepanov ceiling when dense) and **drops** as `ρ→1/2`. Consistent with
“extremals need density,” not with a `ρ`-blind `s^{2/3}` law on this pencil.

## What this changes

| claim | status |
|---|---|
| CZ `s^{2/3}` extremals occur on this pencil at `ρ≤1` when `3|s` | **[MEASURED]** — as `N=2s`, classified |
| same extremals when `3∤s` / FFT domain | **[NO evidence]** — ratio decays, `δ≈0.39` |
| `max N = O(1)` at prize (`3∤s`) | **[OPEN]** — data compatible with slow growth or log×density |
| `max N ≪ s^{2/3}` at prize (`3∤s`) | **[PLAUSIBLE]** — would give `R_3 ≤ s^{3.28}` (`< s^{11/3}`) |

So the “drop the `s^{2/3}` branch at `ρ≤1`” lemma is **false as a blanket
statement** (counterexamples: every `3|s`), and **plausible restricted to
`3∤s`** — which is exactly the prize / FFT hypothesis already forced by the
cube-triple analysis.

## Proof shape — partial progress

See `notes/targetE_extremal_proof_attempt.md`:

1. **`N(0,0) ∈ {0,2s}` by `3∤s`/`3|s`** — **[THEOREM]**.
2. **`3|s` ⇒ `max N ≥ 2s` at `(0,0)`** — **[THEOREM]**; at `ρ≈1` equality
   measured.
3. **Residual Conjecture B:** `3∤s`, `(u,v)≠(0,0)`, `s≤√p` ⇒
   `N(u,v) = o(s^{2/3})`. Char-0 input fully spent; this is pure mod-`p`.

## Honest scope

- **Not a theorem.** Fit `δ≈0.39` over four doublings; `N/(s²/p)` still
  drifts up (`8→16`), so pure `O(1)` is not yet forced by the data.
- **Does not beat `s^{11/3}` by itself** until some `δ>0` is proved.
- **Does pin the obstruction:** the Stepanov-sharp examples on this pencil
  at critical density are exactly the already-classified `3|s` cubes, not a
  separate density-blind family. The prize domain avoids them.

## Status

| item | status |
|---|---|
| `3|s` ⇒ `max N = 2s` at `ρ≈1` (many `s`) | **[MEASURED]** — exact |
| `3∤s` ⇒ `N/s^{2/3}` decaying at `ρ≈1` | **[MEASURED]** — `δ≈0.39` on `2^v` |
| `3∤s` ⇒ `N/(s²/p)=O(1)` | **[MEASURED]** — range `[8,16]`, mild drift |
| extremal-incompatibility for `3∤s` | **[OPEN]** — conjecture above |
| `max N=O(1)` / Target E | **[OPEN]** — unchanged endpoint |
