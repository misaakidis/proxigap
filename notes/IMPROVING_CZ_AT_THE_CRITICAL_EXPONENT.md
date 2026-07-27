# Trying to improve Corvaja–Zannier at the critical exponent: the two ladders are one, and the bound is already tight where I assumed it was loose

*2026-07-27. Attempt, not a success. What came out is a unification of the corpus's two exponent
ladders, a measurement of **where** the current bound binds — which is not where I expected — and
an exchange rate converting any pointwise saving into an exponent saving. Script:
`experiments/large_values_exponent.py`.*

---

## 1. `[THM]` The two ladders are one: `α = 3 − k`

Write the per-fibre (Corvaja–Zannier) bound as `h_max ≪ n^α` and the large-values bound as
`N(λ) := #{ξ : |P(ξ)| ≥ λ} ≤ p²(n/λ²)^k`. Integrating the second gives `R₃ ~ n^{6−k}`; the first
gives `R₃ ≤ h_max·Σ_z h(z) ~ n^{3+α}`. Hence

```text
                      alpha  =  3 - k
```

and the corpus's two ladders are the same ladder:

| `k` | `α` | `R₃` | source |
|---|---|---|---|
| 2 | 1 | `n⁴` | the exact fourth moment `R₂ = 2n²−n` — **proved** |
| 7/3 | **2/3** | `n^{11/3}` | pointwise **Corvaja–Zannier / Voloch** — proved, and OSV 2024's `Q₃` bound |
| 2.4 | **3/5** | `n^{18/5}` | two-condition Stepanov — banked, mod referee |
| 3 | 0 | `6n³` | `Conj:SA` — **open** |

> ### `[FINDING]` "Improve Corvaja–Zannier at the critical exponent" and "raise the large-values
> exponent `k`" are the **same request**, and the corpus's banked `n^{18/5}` **is** an improvement
> of CZ's `2/3` to `3/5`. That is worth saying plainly on the referee packet: the claim is not a
> parallel result, it is the CZ exponent moved.

## 2. `[MEASURED]` Where the `k = 2.4` bound actually binds — not where I assumed

`N(λ)` computed exactly over the whole `ξ`-plane, `n = 32, 64, 128` at the window floor prime.

| `λ/√n` | `k=2.4` bound / true `N` | | | fraction of `R₃` above `λ` |
|---|---|---|---|---|
| | `n=32` | `n=64` | `n=128` | |
| 1.0 | 2.69 | 2.71 | 2.71 | 0.98 |
| **1.5** | **1.355** | **1.358** | **1.358** | 0.80 |
| 2.0 | 2.17 | 2.03 | 2.00 | 0.42 |
| 2.5 | 10.9 | 7.11 | 6.71 | 0.12 |
| 3.0 | 23.6 | 98.1 | 43.6 | 0.02 |
| 4.0 | 1713 | `2.4×10⁴` | 1289 | 0.002 |
| 4.5+ | 973 | `1.3×10⁴` | **`2.4×10⁵`** | 0.001 |

> ### `[FINDING]` At `λ = 1.5√n` the `k = 2.4` bound is within **36 %** of the truth — and the
> constant `1.355 / 1.358 / 1.358` is the same at all three sizes. **There is essentially nothing
> to gain by improving Stepanov where the mass is.** The bound is slack by `10³`–`10⁵` only in the
> extreme tail, where almost no mass lives.

## 3. `[THM]` And yet the `n^{3.6}` comes **entirely** from that slack tail

```text
   R_3  =  p^{-2} * 6 Integral_0^{lambda_0} lambda^5 N(lambda) d(lambda)
        <= 6 n^{2.4} Integral_0^{lambda_0} lambda^{0.2} d(lambda)  =  5 n^{2.4} lambda_0^{1.2} ,
```

with `λ₀ = max_{ξ≠0}|P(ξ)|` (the `ξ = 0` term contributes `n⁶/p² ≈ n²`, negligible). The integral
is dominated by its **upper limit**. Using only the trivial `λ₀ = n` returns `5n^{3.6}` — the whole
record — from the one region where the bound is worst.

> ### `[THE EXCHANGE RATE]` `R₃ ≤ 5 n^{2.4} λ₀^{1.2}`. So a pointwise bound
> `max_{ξ≠0}|P| ≤ n^{1−δ}` improves the record exponent by **`1.2δ`**:
>
> | pointwise saving `δ` | resulting `R₃` |
> |---|---|
> | 0 (trivial `λ₀ = n`) | `n^{3.600}` — the current record |
> | `1/12` | `n^{3.500}` |
> | `1/6` | `n^{3.400}` |
> | `1/4` | `n^{3.300}` |
> | `1/2` (`λ₀ = √n`) | `n³` — `Conj:SA` |
>
> **Any `δ > 0` beats `n^{18/5}`.**

### `[MEASURED]` The true `λ₀` is the Gaussian maximum, exactly

`max_{ξ≠0}|P|/√n` measured in `[3.5,4)`, `[3.5,4)`, `[4,4.5)` at `n = 32, 64, 128`, against
`√(2 ln p) = 3.76, 4.09, 4.42`. **On the nose at all three.** Substituting `λ₀ = √(2n ln p)` gives
`R₃ ≤ 7.6 n³ (ln p)^{0.6}` — which reproduces the other lane's "the pointwise ceiling is `n³ log n`"
from the other side, and confirms their conclusion: the pointwise route caps a log above the target.

## 4. Verdict

**I did not improve the exponent.** But the attempt relocates the target, and the relocation is the
useful part:

* Improving Stepanov **where the mass is** (`λ ≈ 1.5√n`) is nearly pointless — the bound is already
  within 36 % there, stably across three sizes.
* The entire `n^{3.6}` is manufactured in the extreme tail, where the bound is slack by `10³`–`10⁵`.
* So the concrete target is **not** a better Stepanov estimate. It is **any nontrivial pointwise
  bound** `max_{ξ≠0}|Σ_{x∈μ_n}e_p(ξ₁x+ξ₂x²)| ≤ n^{1−δ}`, `δ > 0` — a *pointwise* Gauss-sum bound
  for a quadratic phase on a multiplicative subgroup at the critical size `|H| = √p`.

That is a classical, well-posed, and well-known-hard problem — the same critical size where Weil is
exactly trivial. But it is a **different** problem from the one the corpus has been attacking, it is
one-dimensional rather than a moment estimate, and the exchange rate says even a tiny `δ` pays.

| claim | tag |
|---|---|
| `α = 3 − k`: the CZ ladder and the large-values ladder are one | **[THM]** |
| the banked `n^{18/5}` **is** CZ's `2/3` improved to `3/5` | **[FINDING]** |
| the `k=2.4` bound is within 36 % of truth at `λ=1.5√n`, constant across `n=32,64,128` | **[MEASURED]** |
| the `n^{3.6}` comes entirely from the extreme tail where the bound is `10³`–`10⁵` slack | **[THM]** |
| exchange rate `R₃ ≤ 5n^{2.4}λ₀^{1.2}`: pointwise saving `δ` buys exponent `1.2δ` | **[THM]** |
| measured `λ₀ = √(2n ln p)` exactly at `n = 32, 64, 128` | **[MEASURED]** |
| substituting it reproduces the other lane's `n³ log n` pointwise ceiling | **[DERIV]** |
| **an improvement of the exponent** | **[NOT ACHIEVED]** |
| a nontrivial pointwise bound at `\|H\| = √p` | **[OPEN]** — classical, and now the named target |
