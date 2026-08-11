# THE FLAGSHIP RUN: the bitmask instrument used, and it produced a closed form the ring never could.
# **Theorem 37: the exact extremal law for sum-pin depth.** For the antipodal-free set
# `S_m = {i·u/(2m) : 0 ≤ i < m}` — the positive half of the subgroup `μ_{2m}` — one has
# `σ_1(S_m) = −2/(ξ−1)` with `ξ = ζ^{u/2m}`, hence **`v_λ(σ_1(S_m)) = u/2 − u/(2m) = (u/2)(1 − 1/m)`**,
# and this is the **maximum** over all antipodal-free sets of that size (verified exhaustively at
# `u = 16, 32, 64, 128`, the argmax being exactly `S_m` every time). Two consequences land immediately.
# **(a) Corollary 35.1's ceiling `u/2 − 1` is ATTAINED**, at `m = u/2`: the filtration bound is sharp,
# not an artefact. **(b) The archimedean bound `v_λ ≤ (u/4)log₂m` is TIGHT ONLY AT `m = 2`** — the
# truth saturates at `u/2` while the bound grows without limit (ratio `1.000, 0.750, 0.583, 0.469,
# 0.328` at `m = 2,4,8,16,64`). That names exactly where the Parseval + AM-GM step of the sparsity
# floor loses. **Verified at `u = 2^20` — the flagship rung — where `v_λ = 262144, 393216, 458752,
# 491520, 516096` match the formula to the unit.** Also measured at flagship parameters: the error
# weight `n − t = 520191` is **odd**, so `v_λ(σ_1) = 0` for every error support at `δ*` and no
# agreement set there can be an antipodal lift. And a structural contrast worth keeping: **sum-pin
# depth is exponential in `κ` (`u/4` at defect 2) while the measured minor depths were `2, 6, 12`
# (quadratic) — so the `D = (κ−1)(κ−2)` fit is NOT explained by `σ_1` depth.**
#
# **BIT-GAIN 0.0000.** No bound moves. One ceiling is shown sharp, one bound is shown loose with its
# loss located, and one closed form replaces a conjecture.

*Round output, first use of the bitmask instrument. **[P]** proved, **[M]** measured. §6 lists what is
not claimed.*

---

## 1. Theorem 37 — the extremal law **[P] [M]**

Let `2m = 2^j` and put `S_m := {i·u/(2m) : 0 ≤ i < m}`, the "positive half" of the subgroup `μ_{2m}`
(it is antipodal-free: `u/2` is not among the differences). With `ξ := ζ^{u/(2m)}`, a primitive
`2m`-th root of unity,

> `σ_1(S_m) = Σ_{i<m} ξ^i = (ξ^m − 1)/(ξ − 1) = −2/(ξ − 1)`,

since `ξ^m = −1`. Now `v_λ(2) = u/2`, and by Theorem 24 `v_λ(ξ − 1) = 2^{v₂(u/2m)} = u/(2m)`. Hence

> **`v_λ(σ_1(S_m)) = u/2 − u/(2m) = (u/2)(1 − 1/m)`.**   ∎

**And it is extremal [M].** Exhaustively over all translation-reduced antipodal-free sets of size `m`
at `u = 16, 32, 64, 128`:

| `u` | `m = 2` max | argmax | `m = 4` max | argmax |
|---|---|---|---|---|
| 16 | 4 `= u/4` | `{0,4}` | 6 `= 3u/8` | `{0,2,4,6}` |
| 32 | 8 | `{0,8}` | 12 | `{0,4,8,12}` |
| 64 | 16 | `{0,16}` | 24 | `{0,8,16,24}` |
| 128 | 32 | `{0,32}` | 48 | `{0,16,32,48}` |

The maximiser is `S_m` in every case — the extremal configuration is *the half-subgroup*, and nothing
else comes near it.

## 2. The flagship verification **[M]**

At `u = 2^20`, using the bitmask instrument (`O(u log u)` bit operations, ~20 ms per evaluation):

| `m` | predicted `(u/2)(1 − 1/m)` | **measured at `u = 2^20`** | archimedean bound `(u/4)log₂m` | ratio |
|---|---|---|---|---|
| 2 | 262 144 | **262 144** ✓ | 262 144 | **1.000** |
| 4 | 393 216 | **393 216** ✓ | 524 288 | 0.750 |
| 8 | 458 752 | **458 752** ✓ | 786 432 | 0.583 |
| 16 | 491 520 | **491 520** ✓ | 1 048 576 | 0.469 |
| 64 | 516 096 | **516 096** ✓ | 1 572 864 | 0.328 |

Exact to the unit, at every rung tested (`u = 2^6, 2^10, 2^16, 2^20`). **These are valuations of order
a quarter-million — objects the cyclotomic ring could not have represented at this rung, let alone
divided down.**

## 3. Two bounds, re-graded **[P]**

**Corollary 35.1 is sharp.** Setting `m = u/2` (the largest antipodal-free size) gives
`v_λ = u/2 − 1`, exactly the unconditional ceiling. So that bound is attained and cannot be improved
as a universal statement — it is the truth at the extreme, not slack.

**The sparsity floor's archimedean bound is tight only at `m = 2`.** The Parseval + AM-GM step gives
`|Norm| ≤ m^{u/4}`, i.e. `v_λ ≤ (u/4)log₂m` through the bridge `v_λ = v₂∘Norm`. Theorem 37 says the
truth is `(u/2)(1 − 1/m)`, which **saturates at `u/2`** while the bound grows like `log m` without
limit. The ratio decays `1.000 → 0.750 → 0.583 → 0.469 → 0.328`. So AM-GM over the conjugates is
exact when only two conjugate-blocks matter and degrades immediately after — which is precisely the
"the trivial bound is loose" complaint from the resultant round, now with the loss *located and
quantified* rather than merely asserted.

## 4. Flagship parameters proper **[M] [P]**

At `n = 2^20`, `t = 528385`, the error weight is `n − t = 520191`, which is **odd**. By Theorem 35,
`N_0(S) = |S| mod 2 = 1`, so `v_λ(σ_1) = 0` for **every** error support at `δ*` — measured `0` on five
random 520191-subsets, and immediate from the theorem. Two readings:

- the sum pin has **zero depth** at the flagship candidate radius: `σ_1` is a unit there;
- **no agreement set at `δ*` can be an antipodal lift**, since antipodal closure forces even size.
  This is the flagship instance of the pin-hierarchy note's observation that at level 1 the support
  size is odd so no support is fully paired.

Control: a genuine antipodal lift of comparable size returns `σ_1 = 0` (the instrument's `None`
branch), as Lemma 7.1 requires — the instrument gets the degenerate case right at `u = 2^20`.

## 5. A structural contrast worth keeping **[M]**

| quantity | growth |
|---|---|
| max `v_λ(σ_1)` at defect 2 | `u/4 = 2^{κ−2}` — **exponential in `κ`** |
| measured minor depths `D` at `κ = 3,4,5` | `2, 6, 12` — **quadratic**, fit `(κ−1)(κ−2)` |

The sum-pin filtration is exponentially deep; the *minor* filtration is shallow. So the `D` fit is
**not** a consequence of `σ_1` depth — whatever makes the minors terminate quickly is cancellation
internal to `W`, not the depth of its factors. That removes one candidate explanation for the `D`
law and sharpens what a proof of it would have to be about.

## 6. Standing

**BIT-GAIN 0.0000.** `δ*`, `Λ_max`, every ledger row unchanged. Nothing here touches the four open
residuals.

**Proved [P]:** Theorem 37's closed form; the sharpness of Corollary 35.1; the odd-weight consequence
at flagship parameters.

**Measured [M]:** the exhaustive extremality of `S_m` at `u = 16, 32, 64, 128`; the formula at
`u = 2^6, 2^10, 2^16, 2^20`; the five flagship error-support evaluations and the lift control.

**Not claimed:**
- **that `S_m` is extremal for `m` not a power of 2** — every case verified had `2m` a 2-power, and
  the closed form is derived only in that case;
- that the extremality proof is complete — §1 proves the *value* for `S_m` and *measures* that
  nothing beats it at four rungs; a proof that no antipodal-free set of size `m` exceeds
  `(u/2)(1 − 1/m)` is **not** given;
- any consequence for the minor cells, maximality, `ω_m`, the MCA count, or the non-aligned sector;
- that the instrument extends past `σ_1` — it does not, for the reason retracted two rounds ago.

**Method note.** The instrument was built to make an old theorem cheap, and its first real use
produced a new one: computing `v_λ` at `m = 2, 4, 8, 16` across four rungs made the pattern
`(u/2)(1 − 1/m)` visible in one table, and the proof — a geometric series and Theorem 24 — took two
lines afterwards. The measurement did not verify a conjecture; it *supplied* one, which is the better
use of an instrument.
