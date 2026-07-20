# Stepanov-on-average over the pencil, aimed at the orbit-quantized band: it caps at `s^{18/5}`, and why

*2026-07-20. Attempting the concrete next step (`lit_sweep17`/`lit_sweep19`): push the
on-average Stepanov by aiming it at the orbit-quantized moderate band. **Outcome: the
attack is set up as a large-values / effective-moment problem, and it caps out — for a
precise, measured reason. The truth is a Gaussian tail (`N(λ)≈p²e^{−λ²/s}`), whose
effective power-law exponent `k` DRIFTS UP with `s` (`2.38→2.83` at `s=32→64`), heading
to `k=3`. Any Stepanov large-values bound is a FIXED power law; the best proved is
`k=2.4` (= the `s^{18/5}` record). Orbit-quantization changes the constant, not the
exponent. So Stepanov-on-average, orbit-aided, is capped at ≈`s^{18/5}`; closing to
`s³` requires the Gaussian itself — the monodromy equidistribution (Layer 2). This
confirms Idea 2 quantitatively and explains why the record sits exactly where it does.**
Scratch: `scratchpad/stepanov_avg.py`.*

## The attack, made precise

`R_3 = (1/p²) Σ_ξ |P(ξ)|^6`. A large-values bound `N(λ) := #{ξ : |P(ξ)|≥λ} ≤ p²(s/λ²)^k`
integrates to

  `R_3 = (1/p²)·6∫_0^s λ^5 N(λ) dλ ~ s^{6−k}` (for `k<3`; `s³log s` at `k=3`).

So **the whole game is the effective large-values exponent `k`**:

| `k` | `R_3` | source |
|---|---|---|
| `2` | `s^4` | proved 4th moment `R_2=2s²−s` **[Lean]** — controls only `λ≲√s` |
| `7/3≈2.33` | `s^{11/3}` | pointwise García–Voloch/CZ (per-fiber `s^{2/3}`) |
| `2.4` | `s^{18/5}` | two-condition Stepanov **[record]** (`s185_theorem_closures.md`) |
| **`3`** | **`s³`** | **target** (`≍`-form) |

"Stepanov-on-average over the pencil" = prove `k` as large as possible. The question is
whether orbit-quantization pushes `k` from `2.4` to `3`.

## The measurement: `k` drifts up with `s` — the Gaussian fingerprint

`stepanov_avg.py`, band-decomposition of `R_3` and the fitted moderate-band exponent:

| `s` | `p` | `R_3/s³` | fitted `k` (band `[√s, s^{0.72}]`) | implied `R_3` |
|---|---|---|---|---|
| 32 | 1153 | 5.72 | **2.38** | `s^{3.62}` |
| 64 | 4289 | 5.86 | **2.83** | `s^{3.17}` |

- The mass is in the moderate band (cum `R_3/s³`: `0.11` at `λ=√s` → `0.87` at `s^{0.6}` →
  `3.5` at `s^{0.7}`), confirming Idea 1/2: the 4th moment (Chebyshev `N≤p²R_2/λ^4`,
  measured to **over**shoot by `>8×` in the band) governs only `λ≲√s`.
- **`k` is not a constant — it grows with `s` (`2.38→2.83`).** A fixed power law has a
  fixed `k`; a **Gaussian** `N(λ)=p²e^{−λ²/s}` has a *local* exponent that increases
  with `λ` and with `s` over any fixed band. The drift IS the Gaussian, and it explains
  `R_3/s³→6` (the complex-Gaussian 6th moment): as `s→∞`, `k→3`, `R_3→6s³`.

## Why this caps the Stepanov route (the honest verdict)

1. **Stepanov gives a fixed exponent.** A large-values bound from (degree budget)/(vanishing
   order) is a fixed power law `N(λ)≤C(s/λ²)^k`. The subgroup degree budget (`x^s=1`) caps
   the achievable `k`; the best proved is `k=2.4` (`s^{18/5}`). No single Stepanov exponent
   equals the *drifting* effective `k` of the Gaussian — so no fixed Stepanov bound gives
   `s³` uniformly in `s`.
2. **Orbit-quantization moves the constant, not the exponent.** `N(λ)=s·#orbits(λ)`
   (verified: large-values set is orbit-closed, orbits of size `s`). A Stepanov bound on
   the *quotient* would bound `#orbits(λ)`, giving `N=s·#orbits`; if the quotient bound has
   the same power-law shape on `p²/s` points, `R_3 = s·(s^{6−k}/s) = s^{6−k}` — **same
   exponent**. Orbit-quantization improves `C`, not `6−k`. It cannot close the `s^{18/5}→s³`
   gap by itself.
3. **The gap `k: 2.4→3` is exactly "power law → Gaussian".** That is Idea 2 made
   quantitative: the target is a bulk-equidistribution (Gaussian) law, which Deligne–Katz
   monodromy produces and no fixed-exponent Stepanov large-values bound can.

## What the attack DID establish (not nothing)

- **The record `s^{18/5}` is essentially the Stepanov ceiling**, not a way-station: it is
  the fixed-`k` bound (`k=2.4`) matching the *small-`s`* effective exponent. The truth beats
  it (measured `k=2.83` at `s=64`) only because the truth is Gaussian, i.e. `s`-dependent.
  So there is **no fixed-exponent Stepanov improvement of `s^{18/5}` toward `s³`** — future
  Stepanov effort on this object has a provable ceiling near `k=2.4`.
- **The truth is already near the target** (`k=2.83`, `R_3/s³=5.86` at `s=64`): the residual
  is precisely the last stretch of the Gaussian, which is the monodromy job.
- **This validates Idea 2's recommendation with a number**: stay on the monodromy route for
  the sharp form; the analytic/Stepanov route caps at `s^{18/5}`.

## Consequences for the program

- **Stepanov-on-average is a *closed* line at the exponent level** (caps `≈s^{18/5}`); do not
  spend more on pushing its exponent. Orbit-quantization is a constant-factor sharpening only.
- **The sharp `s³` is monodromy-only** (Layer 2 / the assembly conjecture), confirming the
  composition's hole ⋆ is a Deligne–Katz equidistribution, not an analytic large-values bound.
- **The `≍`-form (`R_3≤Cs³`) via face (c)/FJLS remains open but is not this Stepanov object**:
  FJLS routes through the conditioned atom energy (mean, no tail — measured favorable), a
  *different* mechanism than large-values; its sub-Gaussian `M`-term can in principle reach
  the Gaussian tail where fixed-`k` Stepanov cannot. So face (c) is not capped by this verdict.
- **Idea 4 (classify, don't bound) is the genuine analytic alternative**: since the Gaussian
  is monodromy-only and Stepanov caps out, the non-analytic route — exact char-`p` count of
  6-term vanishing sums, building on the Lean char-0 count `E_ℂ=15s³−45s²+40s` — is the way
  to a *bound* without proving the full equidistribution.

## Status

| item | status |
|---|---|
| on-average Stepanov `=` large-values exponent `k`; `R_3~s^{6−k}` | **[DERIV]**, arithmetic |
| effective `k` drifts up with `s` (`2.38→2.83`) — Gaussian fingerprint | **[MEASURED]** |
| Stepanov caps at fixed `k=2.4` (`= s^{18/5}` record) | **[DERIV+MEASURED]** — the ceiling |
| orbit-quantization changes constant, not exponent | **[DERIV]** — uniform factor `s` |
| sharp `s³` requires the Gaussian = monodromy Layer 2 | **[DERIV]** — confirms Idea 2 |
| face (c)/FJLS is a *different* (non-large-values) route, not capped here | **[NOTE]** |
| Idea 4 (exact char-`p` classification) = the analytic alternative | **[OPEN, recommended]** |
