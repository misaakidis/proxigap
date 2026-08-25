# PRIZE ROUND 534 — prime accidents are norm divisibility: `|N(v)| ≤ w^{L/2}` by Parseval + AM-GM, the weight floor **derived**, and equality = **flatness** — R404, R405 and R413 are one mechanism

**2026-08-25. Analytical + exhaustive enumeration at rank 8.** The dirty side of the census — the
configurations admissible mod `𝔭` but not over `ℤ[ζ]` — turns out to be governed by a single
elementary fact about norms. Three of the program's long-standing objects (R404's weight floor,
R405's flatness requirement, R413's TIV) collapse into one mechanism, and the erratic behaviour
of our accident estimates gets an exact explanation.

---

## 1. What a prime accident *is* `[P — identification]`

A configuration is admissible mod `𝔭` but not over `ℤ[ζ]` exactly when **`p` divides the norm of
a short vector**: `p \mid N(v)` for some nonzero ternary `v`.

> ### The norms `\{N(v)\}` are a **fixed finite set of integers determined by the ring alone** — they know nothing about `p`. So the accident structure is not a stochastic process; it is **pure divisibility of a precomputed list**.

That single observation explains the two behaviours we kept measuring: the clean census is exactly
`p`-independent (no norm is ever consulted — a clean build never wraps), while the dirty census is
erratic (divisibility is erratic).

## 2. The bound, in two lines `[P; verified attained]`

**Parseval.** For `v = Σc_iζ^i` of weight `w` in `ℤ[ζ_{2L}]`, summing over the `L` primitive
conjugates: `Σ_σ |σ(v)|^2 = L·w` *(verified exactly at `L = 4, 8`)*.

**AM-GM.** Hence `∏_σ|σ(v)|^2 ≤ \big(\tfrac1L Σ_σ|σ(v)|^2\big)^L = w^L`, so

> ### `|N(v)| ≤ w^{L/2}` — and the bound is **attained**: measured `\max |N(v)|/w^{L/2} = 1.0000`, with `w{=}2 → 16 = 2^4`, `w{=}3 → 81 = 3^4`, `w{=}7 → 2401 = 7^4` at `L = 8`.

## 3. Three consequences

**(i) The weight floor, derived.** `p ≤ |N(v)| ≤ w^{L/2}` gives

> ### `w ≥ p^{2/L}` — **R404's weight floor**, which had been carried as a measured law, now two lines.

**(ii) A hard threshold.** `p > L^{L/2}` ⟹ **no accidents at all**, rigorously. At `L = 8` the
bound is `4096` and the largest norm actually occurring is `2401`.

**(iii) Equality is flatness — R405 explained.** AM-GM is equality exactly when all conjugates
have the same modulus, i.e. when `v` is **spectrally flat**. So the vectors of maximal norm are
precisely the flat ones:

> ### **Large primes need flat vectors** — only flatness maximises the norm, and only a large norm can be divisible by a large prime.

R405 concluded "accidents must be spectrally flat (circulant-Hadamard)" from a different
direction and never explained why. It is the AM-GM equality condition. **R404's floor, R405's
flatness and R413's TIV are one mechanism seen from three sides.**

## 4. The data `[M — exhaustive at rank 8]`

All `3^8 − 1 = 6560` nonzero ternary vectors; norms range `1 … 2401`; **zero vectors of norm 0**
(the antichain, confirmed).

| `p` | accidents (`p \mid N(v)`) | per embedding | naive `3^8/p` |
|---|---|---|---|
| 17 | 2560 | 320 | 386 — **Fermat, 6.6× excess** |
| 97 | 512 | 64 | 68 |
| 193 | 256 | 32 | 34 |
| **257** | **0** | 0 | 26 — **Fermat, zero** |
| 353 | 256 | 32 | 19 |
| **449** | **0** | 0 | 15 |
| 577 | 128 | 16 | 11 |
| 641, 673, 769, 929, 977 | 0 | 0 | 7–10 |

**Independent cross-check.** Counting non-antipodal zero-sum subsets of `μ_{16}` directly: 480
(97), 192 (193), **0 (257)**, 96 (353), **0 (449)**, 64 (577) — **zero exactly at the primes that
divide no norm**, and the antipodally-closed count is **255 at every prime**. Two different
computations, one mechanism.

## 5. Why our estimates misbehaved `[calibration — important]`

There are `3^L` vectors and their norms live in `[1, L^{L/2}]`. At toy sizes those counts are
comparable (`6560` vectors, norms `≤ 2401`), so hits are lumpy and divisibility dominates — hence
Fermat primes at both extremes (`17`: 6.6× excess; `257`: zero). At large `L` the norm range
vastly exceeds the vector count, hits become sparse and independent, and the Poisson estimate
becomes accurate.

> ### **The Poisson heuristic is asymptotically right and locally meaningless** — and every toy-scale check we have of the dirty side sits in the regime where it fails. Any claim resting on "expected ≈ measured" at these sizes must be fenced.

Consequence for an earlier discussion claim: the **converse** ("admissible ⟹ coset union") is
**prime-dependent** — it fails at 97, 193, 353, 577 and holds at 257, 449, exactly tracking
divisibility. It is neither "definitively false" nor "a small-prime artifact that disappears";
it is a divisibility question, and the answer is per-prime.

## 6. Deployed parameters

`L = 128`: the bound is `128^{64} = 2^{448} > p = 2^{256}`, so accidents are **possible** in
principle. The *typical* norm is `(w/e^γ)^{L/2} ≈ 2^{394}`, comfortably above `p`, and the
expected count is `2^{−53}`.

So the residue survives, but it is now entirely concrete: **does `p` divide the norm of some
flat-ish ternary vector of weight `≥ p^{2/L} = 16` at rank 128?** A finite, checkable,
low-density lattice question about one named prime.

## Fences

§§1–3 are proved as displayed; the Parseval identity and the attainment of the AM-GM bound are
verified exhaustively at `L = 4, 8`. §4 is exhaustive enumeration at rank 8 only. §5 is a
**calibration finding about our own method**, and it retroactively fences every toy-scale
measurement of the dirty side in this program. §6's figures are the asymptotic estimate whose
local unreliability is this round's own subject. Nothing here closes the residue. **The prize is
not proved.**
