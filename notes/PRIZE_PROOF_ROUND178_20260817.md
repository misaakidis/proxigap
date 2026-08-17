# THE PRIZE — ROUND 178: rethinking the ℓ⁰ thread of R168–R171 — **R169 §4 is wrong** (the sparsity certificate is *not* the MDS/arc property), the two ℓ⁰ minima are unrelated, and Lemma 178-A closes the sparse-flatness counterattack

**2026-08-17.** Asked to re-examine what was going on with ℓ⁰ (support/sparsity) across R168–R171.
It ran through all four rounds, and re-reading it turns up one genuine error.

## 1. What the ℓ⁰ thread actually was

| round | the ℓ⁰ move |
|---|---|
| **R168** | relations were counted in an **ℓ² ball** (`‖d‖² ≤ 4m`). Measured loose by **2910×** |
| **R169** | corrected: the exact threshold is `μ(d) = ‖d‖₁/2`, and the needed input was restated as a **sparsity certificate** — *no relation among the `αⁱ` of small support and small entries* |
| **R170** | the ℓ² certificate is AM–GM on a Mahler measure; **priced at `e^γ` and closed**, resting on the measurement that short vectors are *flatness-typical* |
| **R171** | the code's ℓ⁰ minimum — the **spark** — is maximal (`= n−k+1`), which *is* MDS, and Theorem 171-A is its order-3 consequence |

Two ℓ⁰ minima appear, and R169 §4 asserted they were the same thing.

## 2. The correction: they are unrelated

R169 §4 said:

> *"An ℓ¹ bound is a **sparse-relation statement**, and downstairs it is exactly the arc/MDS
> property: a short-support relation among the domain points is a degenerate configuration on the
> rational normal curve."*

**That is wrong.** The two objects are:

| | the code's spark | the relation lattice's bounded-entry ℓ⁰ minimum |
|---|---|---|
| lives in | `𝔽_p`, vectors `v(x) = (x^k,…,x^{n−1})` | `ℤ`, coefficient vectors `d` with `\|d_i\| ≤ 2` |
| statement | any `n−k` of the `v(x)` are independent | no `d ∈ 𝔭∖0` of small support |
| status | **always true**, for every domain and every `p` (Vandermonde) | **false for a positive density of `p`** — R173b measured 4/60 primes carrying a support-small relation at `μ ≤ 4` |

A property that holds for *every* `p` cannot imply one that fails for a positive fraction of them.
The identification is definitively false; MDS says nothing about small-integer relations among the
scalars `αⁱ`. **R169 §4's "downstairs form is the arc/MDS property" must be struck.**

**Where the certificate actually lives.** A sparse relation says `α` is a root mod `p` of a
sparse, height-`≤2` integer polynomial `D` of degree `< 128` — equivalently `p \| Res(D, Φ_256)`.
So the ℓ⁰ certificate is a **sparse-resultant / height** question (R170's frame), not a coding
one. It has no downstairs counterpart.

## 3. A smaller rethink: `μ` is a *weighted ℓ⁰*, not really an ℓ¹ norm

`μ(d) = Σ_i w(d_i)` with `w(0)=0`, `w(±1)=½`, `w(±2)=1` — a coordinate-additive **cost per
nonzero**, which coincides with `‖d‖₁/2` only because the difference alphabet is exactly
`{−2..2}`. Calling it ℓ¹ is correct but hides that the natural object is a weighted support. This
is not cosmetic: it is why R173-A's union bound organises correctly as a sum over `(c,o)` shapes
rather than over norms, and why `‖d‖₁ ≥ ‖d‖₀` was the right bridge to a support bound.

## 4. The sparse-flatness counterattack — proved, and then closed

R170's closure rests on short vectors being *flatness-typical*. The natural ℓ⁰ counterattack is
that a **sparse** vector cannot be flat, so AM–GM is never tight. Half of that is a theorem:

> **Lemma 178-A (proved).** No `d ∈ 𝔭∖0` with support `< h` is exactly flat.
> *Proof.* `|D(ζ^j)|²` has Fourier coefficients the negacyclic autocorrelations `A_k`, so flat
> ⟺ `A_k = 0` for all `k ≠ 0`. The negacyclic shift preserves `𝔭` and acts **freely** (R173-A
> step 6), so rotate `d` until its support lies in a non-wrapping window. The extreme lag
> `k* = i_max − i_min` is then realised by the single pair `(i_min, i_max)`, giving
> `A_{k*} = d_{i_min}d_{i_max} ≠ 0`. ∎

Verified: at all four primes the rotated extreme-lag autocorrelation is nonzero
(`experiments/prize_round178_sparseflat_20260817.py`).

**But it buys nothing.** The AM–GM deficit is `≈ h·Var/(2N²)` nats with `N = ‖d‖₂²` and
`Var = Σ_{k≠0}A_k²`. Measured:

| `p` | `N` | `Var` | **`Var/N²`** | deficit |
|---|---|---|---|---|
| `10⁶+33` | 9 | 100.0 | **1.235** | 10.86 bits |
| `10⁷+481` | 11 | 50.0 | **0.413** | 8.84 bits |
| `10⁸+193` | 19 | 374.0 | **1.036** | 14.82 bits |
| `10⁹+33` | 19 | 152.0 | **0.421** | 8.17 bits |

(random sparse vectors: median `Var/N² = 0.645`, range `0.056–2.555`.)

> ### `Var/N²` is already of order 1, so the sparse-flatness deficit *is* the `e^γ` deficit R170 measured — it reproduces the closure from a second direction rather than beating it. Ruling out **exact** flatness gains no usable margin.

## 5. What the rethink leaves

- One claim struck (R169 §4's MDS identification) — a conflation of two unrelated ℓ⁰ minima.
- One lemma gained (178-A), and one more route closed with its reason measured: **ℓ⁰ structure
  cannot beat AM–GM either.** R170's `e^γ` now has two independent confirmations.
- The ℓ⁰ certificate is re-homed in sparse-resultant/height theory, where the only working tool
  remains R173-A's union bound — which R173b showed is *tight*, and which dies at `M ≈ 43`.

So the ℓ⁰ thread is exhausted on both flanks: **counting is tight and finite (R173b), and the
analytic side is capped at `e^γ` (R170, now twice)**. Anything further must come from alignment
(R168's clique) or from the classification side (174-A′), not from sparsity.

## Fences

§2's refutation is a logical incompatibility argument plus R173b's measurement — decisive. §3 is
a reframing, not a result. §4's Lemma 178-A is proved (the free action is R173-A step 6, proved
there) and its verification is four primes at `h = 16`; the quantitative verdict rests on the same
four plus 200 random vectors, at one size. **No bound moved. The prize is not proved.**
