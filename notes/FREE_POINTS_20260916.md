# R1 — the free points, measured

*2026-09-16. Harness `experiments/ns1003ep_freepoints.py` (`PASS P1 P2 P3`, 0.2 s). Baseline
re-run `experiments/o026cz_ground_truth16.py` (253 s, `OK`). Scratch `fp.py`, `fp4.py` → `fp.log`.*

---

## 1. Three corrections to how I named R1

**R1 is not unnamed — it is `(S1-rec)`** (O026 §§126(d), 127). §133's own bullets already state my
"links 5–7" for the tractable case:

> *"if `Y ⊆ μ_n` (the free points fall on the polygon) then `1_T + 1_{R̂} − 1_Y` is an integer
> function on `μ_n` with spectral gap `[1, d−1]`, hence `n/M_d`-periodic"* … *"(S1-rec)'s twist is
> `Y` off the polygon."*

**`r = 0` is `d = a`, the bottom gap**, which §125's descent already handles; and §131(e) carries a
do-not-repeat against the middle gap: ***"Newton–Galois for `d > a` gives classes, not a count."***

**And most of R1 at `n = 16` was already computed.** `o026cz_ground_truth16.py` enumerates **every**
line at `n = 16, k = 8` over `𝔽_17`. **I should not have called R1 untouched.** Re-run here, it
reproduces in full (253 s, `OK`):

| rung | `t` | pierced lines | max census |
|---|---|---|---|
| 6 | 2 | 30 977 | **1** |
| 5 | 3 | 2 324 737 | **1** |
| 4 | 4 | 114 458 257 | **4** |

with its own assertion passing: *"every maximal line is the coordinate line `X^4` or a two-term line
`X^6 − wX^2`"*.

## 2. What is new: the R1 read-out

That harness does not stratify by `r = d − a` or report periodicity. This one does.

**Census by `r`, exhaustive (scratch `fp.py`):** at rung 6 the max census is **1 at every `r`**
(0, 1); at rung 5, **1 at every `r`** (0, 1, 2). Where the census is trivial, the free points change
nothing.

**Rung 4 — the only rung whose census exceeds 1:**

| line | `d` | `r = d−a` | census | # pierce | # periodic |
|---|---|---|---|---|---|
| `X^4` (coordinate) | 4 | **0** | **4** | 4 | **4 — all** |
| `X^6 − wX^2`, `w ∈ \{2,8,9,15\}` | 6 | **2** | **4** | 4 | **4 — all** |
| `X^6 − wX^2`, `w ∈ \{1,4,13,16\}` | 6 | 2 | 3 | 3 | 3 — all |
| `X^5` (control) | 5 | 1 | **0** | 0 | — |
| `X^7` (control) | 7 | 3 | **0** | 0 | — |

Three findings:

1. **The maximum is attained at `r = 0` *and* at `r = 2`.** The free points neither raise nor lower
   it. (The `w ∈ \{2,8,9,15\}` split is confirmed independently by the ground truth's own top-8
   listing, which gives `w = 2, 9, 8, 15`.)
2. **Every piercing set, at `r = 0` and `r = 2` alike, is periodic** — that is the chain's
   conclusion (pierced ⟹ periodic), holding at both values of `r`.
3. **Odd `r` carries no pierced sets at all** — the `r = 1` and `r = 3` controls have census 0, not
   merely small.

## 3. `[X]` Two corrections, both mine, both caught by the asserts

1. A scratch run sampled only `w ∈ \{1,4,16,13\}` — which are **exactly the census-3 values** — and I
   concluded that `r = 2` gives 3, *"strictly less"* than `r = 0`. **False**: `w ∈ \{2,8,9,15\}` give
   4.
2. That wrong claim was itself offered as a *correction* of a right one. `o026cz`'s docstring, which
   lists the coordinate line **and** the two-term lines together as extremal, **was correct all
   along**, and the ground-truth re-run asserts it.

Recorded rather than quietly fixed. The lesson is the one this campaign keeps relearning: a
four-point sample of a structured family is not the family.

## 4. What this settles, and what it does not

**It does not close `(S1-rec)`** — a named keystone with two dead routes recorded against it. One
conductor, one prime, and the `r = 1, 3` words tested were single monomials.

**What it says** is that at `n = 16` the free points are not where the census comes from: the
maximum sits at `r = 0` and is *matched*, not beaten, at `r = 2`; and pierced ⟹ periodic holds at
both. If `(S1-rec)` is going to bite, it does not bite here.

Unchanged: S1e, S3 (`≈2^{84}` nodes, "finite and decided, out of reach"), S4, and the protocol
assert crystalline owes (`notes/PRIZE_PROOF_O026_20260902.md:3796-3799`).

## Fence

§1's quotations are from O026 §§125, 126(d), 127, 131(e), 133 with their tags. The baseline table is
`o026cz_ground_truth16.py` re-run here, reporting its actual exit status. §2 is `[T]`: the `r`
stratification is exhaustive over all lines at rungs 6 and 5 (scratch `fp.py`, numpy), and the rung-4
table is computed exhaustively over all `C(16,4) = 1820` candidate sets per line, stdlib, in the
committed harness. Nothing here is proved for general `n`.

**The prize is not proved.**
