# **1. BUG VERDICT: METHOD A IS CORRECT.** A faithful Method B agrees with it exactly (crystal `4`,
# max `7`). And the diagnostic is sharp: at `(u=8,k'=4,p=17)` **every** consistent support already
# has all `e_i ≠ 0` and **no** support of size `< b` is ever consistent — so Method B's
# "underdetermined" and "zero-value" branches NEVER FIRE and cannot be the cause. Omitting the
# residual-equation check gives `56`, not `7`. **`7` is exactly the global maximum, which is the
# signature of a per-syndrome counter that is not being reset.**
# **2. THE GAP FAMILY DOES NOT COLLAPSE.** At `u=8` it is `Λ = 7` for **every** `q ∈ {17, 97, 193,
# 257, 449, 769}` — completely `q`-invariant — while the crystal settles at `3` and the dense
# sector collapses to `2`. **Only the gap family survives large `q`; my dense sector winners were
# the pigeonhole term and they are gone by `q = 97`.**
# **3. ⚠ THE EXCESS GROWS WITH `u` — REPORTED FIRST AS INSTRUCTED.** Above the pigeonhole
# crossover the gap family beats the construction by **`1.222` bits at `u=8`** and **`4.312` bits
# at `u=16`** (`715` against `36`, stable over `q = 769, 1009, 2081`). Per-unit-`u` exponent:
# **`0.351 → 0.593`**, and `0.593 > 1/2 = H(ρ)/2`, the construction's own asymptote. **This is an
# exponent change, not a constant factor, and `4.312` bits already exceeds the `4.8`-bit slack's
# margin of safety at `u=16`.** Caveat that must be read with it: both cells have `h = n/u = 1`,
# i.e. **no fold at all**.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic. Contradictions flagged.*

---

## 1. THE COUNTER DISCREPANCY — Method A is right

`(u,k',p) = (8,4,17)`, `b = u−k'−1 = 3`, `Λ` = list at agreement `≥ k'+1`, i.e. weight `≤ b`.
My syndrome convention `M_t = Σ_x f(x)x^t`, `t = 1..b+1`, reproduces the orchestrator's crystal
vector exactly: `f = x^5−x^4 ⟹ M = (0,0,8,−8) = (0,0,8,9)` ✓.

| method | crystal `(0,0,8,9)` | global max |
|---|---|---|
| **A** (bucket all `236673` weight-`≤3` error vectors by syndrome) | **`4`** | **`7`** |
| **B done correctly** (per support, solve all `b+1` equations, require all `e_i ≠ 0`) | **`4`** | **`7`** |
| B with the residual equations skipped | `56` | — |

**A is confirmed by three further independent routes already in the corpus**: the predecessor's
`B_e = H[e]/C(n−e,k)` identity, direct enumeration of all `q^k` codewords
(`experiments/verify_n8.py`), and the subspace reduction of `interleave.py`. All give
`Λ_3 = 7` max and `4` for the staircase/crystal word at `n=8,k=4,q=17`.

**Where the bug is NOT.** Per-weight breakdown, `(consistent supports, of which all `e_i ≠ 0`)`:

| syndrome | `w=0` | `w=1` | `w=2` | `w=3` | `Λ` |
|---|---|---|---|---|---|
| crystal `(0,0,8,9)` | `(0,0)` | `(0,0)` | `(0,0)` | `(4,4)` | `4` |
| gap `(3,0,0,11)` | `(0,0)` | `(0,0)` | `(0,0)` | `(7,7)` | `7` |
| random `(1,2,3,4)` | `(0,0)` | `(0,0)` | `(0,0)` | `(1,1)` | `1` |

> **The entire count sits at `w = b` and "consistent" ⟺ "all `e_i ≠ 0`" at every syndrome.** So the
> two branches Method B is described as special-casing — underdetermined systems, and solutions
> with a zero component — are **vacuous at this cell**. Neither can produce the discrepancy.
> Nor can a convention slip: the crystal vector scores `4` under `t = 1..b+1`, `t = 0..b`,
> reversed `t = b+1..1`, and negative exponents `t = −1..−(b+1)` alike.
> **`7` is exactly the global maximum over all `82817` reachable syndromes. The signature is a
> per-syndrome accumulator that is not reset (or the global max being returned in place of the
> queried value). Testable in one line: does Method B return `7` for *most* syndromes?**

## 2. THE `q`-TREND AT `u = 8` — only the gap family survives

`n=8, k=4, d=3` (the `u=8` rung). Crystal = `𝔽_q` staircase count; gap = max over syndromes
supported on one reflection-orbit pair `\{j, 11−j\}`; dense = max over the `μ_2`-invariant sector.
Pigeonhole crossover is `q ≈ 2^{u/2+1} = 32`.

| `q` | crystal | **gap** | dense sector | annealed | gap/crystal |
|---|---|---|---|---|---|
| `17` | `4` | **`7`** | `4` | `2.834` | `1.750` |
| `97` | `3` | **`7`** | `2` | `0.563` | `2.333` |
| `193` | `3` | **`7`** | `2` | `0.286` | `2.333` |
| `257` | `3` | **`7`** | `2` | `0.216` | `2.333` |
| `449` | `3` | **`7`** | `2` | `0.124` | `2.333` |
| `769` | `3` | **`7`** | `2` | `0.073` | `2.333` |

> **The gap family is `q`-INVARIANT: `Λ = 7` at every field, `17` through `769`, while the
> annealed background falls by `39×`.** The crystal settles at `3 = C(3,2)` once `q > 32`, exactly
> as the char-0/pigeonhole crossover predicts. **The dense sector — my `u=8` overshoot from last
> round — collapses to `2`, BELOW the construction. It was the pigeonhole term, and it is gone.
> That resolves the question I posed: the two objects were not the same, and only the
> orchestrator's gap family is real.**

## 3. ⚠ `u`-SCALING — **the excess grows, and the growth is in the exponent**

`n = u, k = u/2`, radius `d = u/2−1` (the top rung). Crossover `2^{u/2+1}` is `32` at `u=8`
and `512` at `u=16`, so `q ≥ 769` is above it in both.

| `q` | crystal (`𝔽_q`) | **gap** | annealed | gap/crystal | `\log_2` |
|---|---|---|---|---|---|
| `17` | `673` | `715` | `460.16` | `1.062` | `0.087` |
| `97` | `144` | `715` | `110.49` | `4.965` | `2.312` |
| `257` | `51` | `715` | `43.43` | `14.020` | `3.809` |
| `769` | `38` | `715` | `14.76` | `18.816` | `4.234` |
| `1009` | `36` | `715` | `11.27` | `19.861` | **`4.312`** |
| `2081` | `36` | `715` | `5.48` | `19.861` | **`4.312`** |

`Λ_{\text{gap}} = 715` is `q`-invariant again (`17` → `2081`, background down `84×`), and the ratio
**saturates at `19.861 = 4.312` bits** once the crystal reaches its char-0 value `≈ C(7,4) = 35`.

> ### The two-point `u`-ladder, both above crossover
> | `u` | gap `Λ` | crystal (large `q`) | **excess (bits)** | per-`u` exponent, gap | per-`u`, crystal |
> |---|---|---|---|---|---|
> | `8` | `7` | `3` | **`1.222`** | `0.3509` | `0.1981` |
> | `16` | `715` | `36` | **`4.312`** | **`0.5926`** | `0.3231` |
>
> **The excess is not a constant factor: it grows `×3.5` per doubling of `u`, and the gap family's
> per-unit-`u` exponent `0.5926` already EXCEEDS `1/2 = H(ρ)/2`, which is the coset
> construction's asymptote.** If that persists, the construction branch of the master formula is
> too small at every rung and `δ^*` moves down — the extremal clause of the stratified conjecture
> breaks.

**THE CAVEAT, which is large and must be read with the table.** Both rungs have `h = n/u = 1`:
they are the *top* rung, where the "fold" is trivial and the invariant sector is the whole
syndrome space. They are therefore not fold rungs in the prize's sense (`u = 256`, `h = 4096`).
The fold cells I can reach are annealed-dominated and say nothing: at `n=32, u=16` (`h=2`,
`d=14`, `q=97`) the gap family gives `50688` against annealed `43673` — `1.16×` background. At
`n=32, u=32` (`h=1`, `d=15`, `q=97`, partial: `1` of `10` shard-words) the gap family gives
**`17678835`** against `𝔽_q` crystal `5832207` and annealed `5036246` — but `q=97` is far below
that rung's crossover `2^{17}`, so the comparison is pigeonhole-contaminated and the `u=32` point
**cannot be added to the ladder** at any `q` I can build a field table for
(`q > 131072` needs a `1.4×10^{10}`-entry table).

> **So: two points, both at `h=1`, both above crossover, showing an exponent change. That is
> enough to report loudly and not enough to bank.** The measurement that would settle it is
> `u = 32` at `h = 1` (`n=32, k=16, d=15`) with `q > 2^{17}` — which needs a field implementation
> that does not tabulate `𝔽_q`, and `nw_mitm.py` already only needs `ADD/MUL` on scalars, so this
> is a `~1` day change, not a new algorithm.

## 4. Standing

**BIT-GAIN 0.0000.** No bound moves. One script is adjudicated, one of my own findings is retired,
one new risk is opened.

Owned: **Method A vindicated** and the failure localised (both of Method B's special-case branches
are provably vacuous at that cell; `7` is the global max, so the fault is a state/reset bug, not
consistency handling); the **`q`-trend at `u=8`** showing the gap family `q`-invariant at `7`
through `q=769` while the crystal settles at `3` and **the dense sector collapses to `2`** —
**retiring my own `u=8` sector overshoot as the pigeonhole term**; and the **`u`-ladder** `1.222 →
4.312` bits of excess with per-`u` exponent `0.351 → 0.593 > 1/2`.

**Not claimed:** that `715` is the maximum over all syndromes at `n=16` (`17^8 = 7×10^9`
cosets — it is the maximum over the gap family, exact on `32` torus-classes); anything at a genuine
fold rung (`h > 1`) above crossover; the `u=32` point (`1/40` words, wrong field regime); that the
two-point exponent trend continues.

**What I would do next, in this order:** (1) drop the `𝔽_q` multiplication table from `Ctx` so
`q > 10^5` is reachable — that alone converts the `u=32`, `h=1` cell into the third ladder point
and decides the exponent question; (2) failing that, `u=16` at `h=2` (`n=32, k=16, d=14`) with
`q ≥ 769`, which is above that rung's crossover and is a genuine fold.
