# THE PRIZE — ROUND 173b: two questions about 173-A answered by measurement — the exceptional set is **real and the union bound is tight to ~12 %**, and the `−1` offset was a ceiling-vs-median rounding convention

**2026-08-17.** Two questions on Theorem 173-A: *why not all admissible primes?* and *why did
every measured `min μ` land one below the prediction?* Both answered by measuring the actual
distribution of `min μ(p)` over 60 primes near `10⁷` at `h = 16`
(`experiments/prize_round173b_exceptional_20260817.py`).

## The measurement

`λ(M) = P(M)/(2h·p)` = the expected number of relation **orbits** with `μ ≤ M`.

| `M` | `λ(M)` | Poisson `1−e^{−λ}` | **measured fraction with `min μ ≤ M`** |
|---|---|---|---|
| 3 | 0.0045 | 0.0045 | 0.000 (0/60) |
| 4 | 0.0752 | 0.0725 | **0.0667 (4/60)** |
| 5 | 0.7381 | 0.5220 | **0.5167 (31/60)** |
| 6 | 4.5753 | 0.9897 | 1.000 (60/60) |

The Poisson model is essentially exact: `0.0725` vs `0.0667` at `M=4`, `0.522` vs `0.517` at
`M=5`.

## Q1 — why not all primes: because bad primes genuinely exist, in the predicted abundance

At `M = 4`, **4 of 60 primes really do have a relation with `μ ≤ 4`**, against a union-bound
ceiling of `λ = 7.5 %`. So:

> ### The exceptional set is not an artifact of the union bound — it is real, and the bound is tight to within ~12 %.

Consequently `2^{−9.3}` at `M = 40` is *approximately the true density of bad primes*, not
recoverable slack. At `M = 40` roughly `2^{231.9}` admissible primes genuinely carry a relation
with `μ ≤ 40`; **no argument can make 173-A hold for all of them.** The only statements valid for
*every* admissible prime are structural ones — the ℓ² certificate, which gives `m ≤ 3` and which
R170 priced and closed at `e^γ`.

**The practical corollary matters more than it looks.** The prize fixes *one* field. For a
concrete `(p, α)`, `min μ` is a finite lattice computation (dimension 128, the same computation
the campaign flagged for 111-A), so the right move for the actual prize instance is to **verify**
`min μ` rather than prove it — and the measurement above says a random admissible prime passes at
`M = 40` with probability `1 − 2^{−9.3}`.

## Q2 — the `−1` offset was a rounding convention, not a discrepancy

R173's predictor was *"the first `M` with `λ(M) ≥ 1"* — a **ceiling**. The correct point estimate
for the *median* of `min μ` is where `λ(M) ≈ ln 2 = 0.693`. Because `λ` grows by a factor of ~3–6
per unit of `M`, the two crossings routinely land on different integers, so the ceiling predictor
runs systematically one high. With the median predictor:

| `p` (h=16) | ceiling `λ≥1` (R173) | **median `λ≥ln2`** | measured |
|---|---|---|---|
| `10⁶+33` | 5 | **4** | 4 |
| `10⁷+481` | 6 | **5** | 5 |
| `10⁸+193` | 7 | **7** | 7 |
| `10⁹+33` | 9 | **9** | 8 |

Three exact, one off by one — ordinary Poisson noise for a single sample. And in the 60-prime
run the measured median is **5**, exactly where `λ = ln 2` sits.

**Nothing in Theorem 173-A changes**: the theorem bounds the *bad* set from above and never used
the predictor; the predictor was only the sanity check, and it is now correctly calibrated.

## Fences

60 primes at one size (`~10⁷`), `h = 16`; the Poisson agreement is strong but is a single window.
`min μ` computed exactly by meet-in-the-middle over `{−2..2}^16` with the parity constraint. The
extrapolation of "union bound is tight" from `h = 16` to `h = 128` is an inference from the
Poisson fit, not a proof. **Theorem 173-A stands as stated; the prize is not proved.**
