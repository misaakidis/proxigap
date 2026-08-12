# W1 run: the sampler fails, an exact second moment replaces it — and it refutes
# "δ* is the annealed radius"

*W1 was: MCMC over cosets to reach the `n`-direction that exhaustive enumeration
(`q^{n−k}`) put out of reach. **The sampler works and is provably unbiased, then dies at
`n ≥ 32` for a reason worth recording.** Its replacement is strictly better than the plan —
the second moment turns out to be *exactly* computable at any `n` — and carrying it to the
prize overturns a banked conclusion.*

Script `experiments/w1_coset_mcmc.py`, data `notes/data_w1_coset_mcmc.txt`.

---

## 1. The estimator, and an honesty fix to what I claimed

`ACC.COSETID` says every `r`-subset `T` carries exactly one coset vector `e_T`. Sampling `T`
uniformly therefore gives `P(e_T = e) = C(n−wt(e), r−wt(e))/C(n,r)` — the identity read as a
probability distribution — so with `g(j) = C(n,r)/C(n−j,r−j)`,

> **`Λ(s,t) = E_T[ 1{wt(e_T) ≤ t}·g(wt(e_T)) ]`, unbiased, exactly.**

**Validated** against exhaustive truth on 6 cells (`q,n,k` = 13,6,3 / 17,8,4 / 17,8,5):
per-coset mean relative error **0.3–3%**, max 9.7%.

> **HONESTY FIX.** Last round I wrote the identity *"doubles as a built-in correctness check
> on every sampled state"*. **It does not.** The identity is the *normalisation* that makes
> the estimator unbiased, so it holds automatically and cannot also be an independent test.
> The real validation is the exhaustive comparison above.

## 2. Why W1-as-designed fails **[negative result, recorded]**

For a uniform coset, `e_T = H_T^{-1}s` is essentially uniform in `𝔽_q^r`, so
`wt(e_T) ~ Bin(r, 1−1/q)` — concentrated at `r`. The estimator only fires when
`wt(e_T) ≤ t`, and below capacity that probability collapses:

| `n` | `q` | `r` | `t` | annealed | MC mean | Var/mean |
|---|---|---|---|---|---|---|
| 8 | 11 | 4 | 3 | 4.02 | 4.08 | 0.28 |
| 16 | 17 | 8 | 6 | 19.93 | 19.99 | 0.85 |
| 32 | 37 | 16 | 12 | 88.11 | 86.13 | **199.9** |
| 64 | 67 | 32 | 24 | 434.10 | **0.0000** | — |

> **The uniform-`T` proposal is exponentially mismatched to the target.** `P(Bin(32, 66/67)
> ≤ 24)` is ~11 standard deviations out. **Importance sampling from the identity is the
> wrong sampler below capacity**, and no amount of compute fixes it — a better proposal
> would have to sample `T` biased toward low-weight `e_T`, which is syndrome decoding, i.e.
> NP-hard. **W1 as specified is dead.**

## 3. The replacement: the second moment is exact, at any `n` **[P + M]**

`E[Λ²] = q^{−r}·#{(e,e′) : wt ≤ t, e−e′ ∈ C} = q^{−r}·Σ_w A_C(w)·N(w,t)`, with `A_C` the MDS
weight enumerator and, for a fixed `c` of weight `w` (split the support: `a` coords with
`e_i = 0`, `b` with `e_i = −c_i`, rest both-nonzero; `j` nonzero off-support),

> **`N(w,t) = Σ_{a,b} C(w,a)C(w−a,b)(q−2)^{w−a−b} Σ_{j ≤ t−w+min(a,b)} C(n−w,j)(q−1)^j`.**

**Validated: reproduces the enumerated `(μ, Var)` to every printed digit, 6/6 cells.**
No sampling anywhere.

## 4. The `n`-direction, at last — fixed `q = 257`, rate 1/2, `t = r − b`

*(My first family took `q ≈ n`, which confounds the axes and lets `μ` collapse — `log₂μ`
went 8.76 → 5.33 → −16.66. Corrected to fixed `q`.)*

| `n` | `b=0` Fano | `b=1` | `b=2` | extrapolated `(Λ_max−μ)/μ` at `b=0` |
|---|---|---|---|---|
| 16 | 0.187 | 0.785 | 0.990 | 3.6·10⁻² |
| 32 | 0.456 | 0.490 | 0.863 | 3.8·10⁻⁴ |
| 64 | 0.382 | 0.562 | 0.545 | 9.1·10⁻⁹ |
| 128 | 0.460 | 0.482 | 0.546 | 4.2·10⁻¹⁸ |
| 256 | 0.445 | 0.494 | 0.485 | **4.2·10⁻³⁷** |

> **The Fano factor is SUB-Poissonian (≈ 0.45–0.55) and flat in `n`** — the loads are
> *negatively* correlated, better than ideal hashing — and the extrapolated excess of the
> quenched maximum over the annealed mean falls **doubly-exponentially in `n`**. This is the
> `n`-direction `ORCH_the_middle_strata.md` left open, now answered (as an extrapolation
> from exact moments) rather than measured at `n ≤ 8`.

## 5. Carried to the prize — and the reversal

`n = 2^20`, `log₂q = 252.15`, `ρ = 1/2`, conservative `Fano ≤ 1`:

| `b` | `δ` | `log₂μ` | `log₂` extrapolated excess | |
|---|---|---|---|---|
| 0 | 0.500000 | 1048576 | −524274 | capacity |
| 4096 | 0.496094 | 15723 | −7848 | crystal gap |
| **4157** | 0.496036 | **341** | **−157** | **gas gap** |
| **8192** | **0.492188** | **−1017222** | — | **KKH gap (`ACC.KKHPROPER`)** |

**Two things fall out, and the second is the round's real output.**

**(a)** Wherever `μ ≫ 1` — i.e. at and above the gas radius — the extrapolated excess is
`2^{−157}` or smaller. `ACC.COSETID` *proved* `ratio − 1 ≤ r/q = 2^{−233}` at `b = 0` only;
this extends the same conclusion to `b > 0`, conditionally.

**(b) REFUTED — a banked reading.** `ORCH_the_middle_strata.md` §5 concluded *"`δ*` is the
annealed radius, i.e. the gas radius of `ACC.PHASE`"*, on three converging lines. But
`ACC.KKHPROPER` puts `δ* ≤ 0.4921875`, and **at that radius the annealed count is
`2^{−1017222}`** — the expected number of codewords within `δn` of a random word is zero to
a million bits, yet KKH exhibits a word with `2^{232}` of them.

> **`δ*` is not the annealed radius. It sits a million bits below it, and the list there is
> entirely structural.** "The truth is the mean" is exactly right where `μ ≫ 1` — §4 and §5(a)
> make that quantitative — and exactly wrong at `δ*`. The two halves of the corpus's
> intuition were both correct about different radii, and the identification of those radii
> was the error.

## 6. Standing

**Proved [P]:** the unbiased estimator; the closed form for `N(w,t)` and hence for `E[Λ²]`
of any MDS code.

**Measured [M]:** estimator validated to 0.3–3% (6 cells); `E[Λ²]` validated to all digits
(6 cells); Fano 0.38–0.55, flat in `n`, at `n = 16…256`; the doubly-exponential collapse of
the extrapolated excess.

**NEGATIVE — W1 as designed:** the uniform-`T` sampler is exponentially mismatched below
capacity and returns exactly 0 at `n = 64`. A better proposal is syndrome decoding.

**CORRECTED — mine:** the "identity as built-in check" claim; and the first `q ≈ n` family,
which confounded the axes.

**REFUTED — banked:** `ORCH_the_middle_strata.md` §5's identification of `δ*` with the
annealed radius.

**Fences.** The extreme-value step treats coset loads as independent draws — that is
`ACC.PHASE`'s "the gas is ideal", supported by the sub-Poisson Fano but **assumed, not
proved**. The prize row uses `Fano ≤ 1` because the exact pair count is `O(n³)`. Nothing
here is a bound on `Λ_max`; §4–5 are extrapolations from exact moments.
