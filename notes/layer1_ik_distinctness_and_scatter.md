# `A0(5)` for general `(i,k)`, a refuted conjecture, and where the scatter comes from

*2026-07-20. Three results, one of them negative and one of them a correction to
my own reading. `experiments/layer1_ik_distinctness.py`.*

---

## 1. `A0(5)` analogue: measured for `(i,k) ≠ (1,2)` `[MEASURED]`

`a0_distinctness_theorem.md` proves distinctness at `(1,2)` via
`D_χ(j,j') = Σ_{t≠0} T_j(t)\overline{T_{j'}(t)}\overline{χ(t)}`: an isomorphism
forces `|D_χ| = p(p−1) ∼ p²`, and `|D_χ| ≤ 2p^{3/2}` kills it. Its Step A reduces
the scan to two candidate `χ` using `det 𝓕_j`, which I do **not** know for
general `(i,k)`.

So rather than assume candidates, scan **all** characters: reindexing `t = g^m`
turns `χ`-twisting into a DFT over `ℤ/(p−1)`, so one FFT gives every `D_χ` at
once. Strictly stronger than the two-candidate version, and determinant-free.

Diagnostic `max_χ|D_χ| / p^{3/2}` — `O(1)` means distinct, `∼√p` means not:

| `(i,k)` | `p = 4093` | `16381` | `65537` | control `j=j'` |
|---|---|---|---|---|
| `(1,2)` **calib** | **2.00** | **2.00** | **2.00** | `= √p` exactly |
| `(1,3)` | 2.96 | 2.99 | 2.98 | `= √p` |
| `(2,3)` | 5.15 | 6.49 | 6.02 | `= √p` |
| `(1,4)` | 3.64 | 3.78 | 3.86 | `= √p` |

The control `j = j'` returns `63.96 / 127.98 / 255.99` against `√p =
64 / 128 / 256` — the "isomorphic" value, to five digits. And the `(1,2)`
calibration returns **exactly 2.00**, reproducing the theorem's constant.

> **The `A0(5)` analogue holds numerically at `(1,3)`, `(2,3)`, `(1,4)`**: the
> diagnostic is `O(1)` and flat in `p`, against a control that is `√p`. The
> ledger row can move from *not attempted* to **measured**.

## 2. A conjecture I proposed and refuted `[REFUTED]`

The first four constants — `2.00, 2.98, 3.86, 6.02` at `(1,2), (1,3), (1,4),
(2,3)` — look exactly like `i·k`. Pre-registered on four untested cases:

| `(i,k)` | `(1,5)` | `(2,5)` | `(3,4)` | `(3,5)` |
|---|---|---|---|---|
| predicted `i·k` | 5 | 10 | 12 | 15 |
| measured | 4.1 / 4.5 | 6.3 / 6.6 | 7.3 / 4.7 | 6.8 / 4.8 |
| ratio | 0.83 / 0.91 | 0.63 / 0.66 | 0.61 / 0.39 | 0.46 / 0.32 |

**Refuted.** The ratio drifts from `0.9` to `0.32`; `i·k` is not the constant.
Four points suggested it and the next four killed it. What survives is only the
weaker statement of §1: the constant is `O(1)` and does not grow with `p`
(largest value seen anywhere: `7.3`).

## 3. The `(1,4)` "slightly high" is noise — and my reading of it was a 3-point artifact

`layer1_rank_k4_settled.md` §4 noted `(1,4)`'s `m₁₀/m₂⁵` point estimates "sit
slightly high (`122.0` against `119`)". Tested over eight primes to `1.6·10⁶`,
with `(1,3)` as a control whose target `103` is known:

| | mean deviation | SE | significance |
|---|---|---|---|
| `(1,3)` control | **+0.02** | 0.19 | `+0.10σ` |
| `(1,4)` | **+0.40** | 1.31 | **`+0.31σ`** |

**Not significant.** The `(1,4)` deviations scatter both ways
(`−2.6, +6.0, +5.8, +0.8, −3.8, −1.2, −2.3, +0.5`); the three primes in the
earlier note happened to land positive. That is the same small-sample trap as the
`(2,3)` "decreasing in `p`" reading — this time in my own observation, and caught
only because it was questioned.

This also *strengthens* §2 of that note: over eight primes `(1,4)` sits at
`119.4 ± 1.3`, on the rank-4 target, far from rank 3's `103`.

## 4. Where the scatter comes from `[PARTLY DERIVED]`

Its **size** is partly derivable. `E|K|^{2m} = #{σ ∈ S_m : LIS ≤ r}`, so

    Var(|K|^10) = #{LIS ≤ r in S₁₀} − (#{LIS ≤ r in S₅})²

| rank | `E|K|¹⁰` | `E|K|²⁰` | `sd(|K|¹⁰)` |
|---|---|---|---|
| 3 | 103 | 586 590 | 758.9 |
| 4 | 119 | 2 190 688 | 1475.3 |

predicting a scatter ratio `(1,4)/(1,3)` of **1.9**. Observed: **6.9**. The iid
CLT under-predicts by `3.6×`, and the reason is measurable — `m₁₀` is
**extreme-value dominated**:

| `(i,k)` | `p` | `max\|K\|` | share of `m₁₀` from top 1 `t` | top 10 | top 1 % |
|---|---|---|---|---|---|
| `(1,3)` | 65537 | 2.88 | 0.6 % | 3.7 % | 56 % |
| `(1,4)` | 65537 | 3.35 | **2.2 %** | **10.3 %** | 69 % |

`|K| ≤ r`, so one `t` near the maximum contributes `r¹⁰/p` — at rank 4 that is
`10⁶/p`, against a mean of `119`. The effective sample size is far below `p`, and
worsens with rank. So the variance is derivable but the CLT constant is not: the
statistic is tail-dominated and the `t` are not independent.

## 5. Not established

- §1 is **evidence**, not proof. `|D_χ|` being `O(p^{3/2})` at three primes is
  what the theorem's bound *predicts*; it is not the bound. The `(i,k)` analogue
  of Step A (the determinant reduction) is still missing, and without it there is
  no theorem — only a determinant-free scan that happens to come out right.
- The constant in §1 has no known form; §2 refuted my only candidate.
- §4 explains the *order* of the scatter, not its value; "extreme-value
  dominated" is a diagnosis, not a formula.
- Nothing here bears on `A0(1)` (irreducibility) or `A0(4)` (determinant), which
  remain the two rows with no measurement at all.
