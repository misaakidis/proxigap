# **THE EXACT PAIR LEMMA SURVIVES. All `5` raw failures collapse under the level-exactness filter,
# and both of your predictions land.** Evaluation pin: `\text{RAW}(715,4290,0,7) →
# \text{EXACT}(0,0,715,0)` — **its only word is deep, so it has zero exact level-1 words and
# `4290` raw pairs become `0`**. Product pin: **unchanged**, `m_O ≡ 1` on all `715` orbits, a
# perfect transversal. The `5` random spread-`7` syndromes that failed raw now have
# `\text{pairs} ≈ 75–114` against `\text{misses} ≈ 380–406` — **`\text{pairs} ≤ \text{misses}` in
# every row, with a `3–5×` margin.** **No exact-form violation. The sharp shell conjecture
# `Λ_{\max} = C(u,b)/u` is not refuted by this record.**
# **2-adic profile: low 2-adic order dominates, as predicted** — pair directions `γ = h^s` split
# `v_2(s) = 0,1,2,3 → 462, 214, 101, 46`. But **per available direction the rate is nearly flat**
# (`57.8, 53.5, 50.5, 46.0`), so the dominance is direction-multiplicity, not a strong preference.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, full `11440`-subset sweep.*

## 1. Raw vs exact, `u=16`, `q=17`, `b=7`, `715` orbits

Exactness filter: a `7`-subset `B` counts only if the unique coset element supported in `B` has
support **exactly** `B` (all `7` error values nonzero) — i.e. agreement exactly `k+1 = 9`, not more.

| row | RAW (hit / pairs / misses / max `m_O`) | **EXACT** (hit / pairs / misses / max `m_O`) | exact `\text{pairs} ≤ \text{misses}` |
|---|---|---|---|
| **product pin (gap)** | `(715, 0, 0, 1)` | **`(715, 0, 0, 1)`** | ✔ (unchanged, as predicted) |
| monomial `a_{10}` (1-sparse) | `(42, 630, 673, 16)` | `(22, 330, 693, 16)` | ✔ |
| **evaluation pin (wt-`1`)** | `(715, 4290, 0, 7)` | **`(0, 0, 715, 0)`** | ✔ (**collapses to nothing**, as predicted) |
| adjacent 2-sparse `t=\{1,2\}` | `(673, 0, 42, 1)` | `(673, 0, 42, 1)` | ✔ (unchanged) |
| adjacent 2-sparse `t=\{4,5\}` | `(641, 30, 74, 16)` | `(455, 16, 260, 9)` | ✔ |

## 2. The five raw failures — **all five collapse**

Same seeds, same values (`default_rng(0)`, `100` draws, the `5` with raw `\text{pairs} >
\text{misses}` reproduced identically):

| # | `c` | RAW | **EXACT** | exact verdict |
|---|---|---|---|---|
| `0` | `(15,5,15,11,15,3,12,16)` | `(442, 277, 273, 5)` | `(315, 114, 400, 4)` | ✔ `114 ≤ 400` |
| `1` | `(3,8,5,3,15,13,2,15)` | `(484, 301, 231, 5)` | `(314, 101, 401, 4)` | ✔ `101 ≤ 401` |
| `2` | `(1,9,3,10,0,14,16,2)` | `(489, 296, 226, 4)` | `(316, 89, 399, 4)` | ✔ `89 ≤ 399` |
| `3` | `(4,11,6,5,1,12,0,7)` | `(501, 294, 214, 5)` | `(335, 75, 380, 4)` | ✔ `75 ≤ 380` |
| `4` | `(14,13,7,10,12,11,8,15)` | `(484, 293, 231, 5)` | `(309, 98, 406, 4)` | ✔ `98 ≤ 406` |

> **Every raw failure inverts under the filter: pairs fall by `2.6–3.9×` and misses rise by
> `1.5–1.8×`, so each row crosses from `\text{pairs} > \text{misses}` to `\text{pairs} ≤
> \text{misses}` with a `3–5×` margin. The exact max `m_O` drops to `4` in all five.**
> **`\text{EXACT PAIRS} ≤ \text{EXACT MISSES}` holds in `10/10` rows measured.**
> **No exact-form violation: the sharp shell conjecture `Λ_{\max} = C(u,b)/u` is not refuted.**

The specification error was diagnosed exactly right: the evaluation pin's `4290` raw pairs are one
deep word counted many ways, and it carries **zero** exact level-1 words. The rows that were
already clean (product pin, adjacent `t=\{1,2\}`) are bit-identical under the filter, confirming
the filter does nothing where nothing is deep.

## 3. 2-adic profile of the realised pair directions

For each exact-level orbit with `m_O ≥ 2`, the direction `γ = h^{\,s}` carrying one member to
another, binned by `v_2(s)` (equivalently the multiplicative order `16/2^{v_2(s)}`), pooled over
all ten rows — `823` pair directions:

| `v_2(s)` | order of `γ` | # pair directions | # available directions `s` | **per-direction rate** |
|---|---|---|---|---|
| `0` | `16` | **`462`** | `8` | `57.8` |
| `1` | `8` | `214` | `4` | `53.5` |
| `2` | `4` | `101` | `2` | `50.5` |
| `3` | `2` | `46` | `1` | `46.0` |

> **Low 2-adic order dominates the raw counts — `56%` at `v_2 = 0`, halving with each step —
> confirming the parity-splitting prediction's direction.** But the per-available-direction rate is
> **nearly flat** (`57.8 → 46.0`, a `1.26×` spread across four strata), so the profile's shape is
> almost entirely the multiplicity of directions at each 2-adic level, with only a mild genuine
> preference for odd shifts. **The parity split is real but weak; the counting is carried by
> `\#\{s : v_2(s) = j\} = 8,4,2,1`.**

## 4. Standing

**BIT-GAIN 0.0000.** One conjecture returns from refuted to unrefuted.

Owned: the **level-exact pairs/misses table** over the full `11440`-subset / `715`-orbit sweep at
`u=16, q=17` — both named predictions confirmed (evaluation pin `→ (0,0,715,0)`; product pin
unchanged at a perfect transversal `m_O ≡ 1`), **all five raw failures collapsing with a `3–5×`
margin**, and `\text{pairs} ≤ \text{misses}` in `10/10` exact rows; and the **2-adic pair-direction
profile** `462/214/101/46` with the observation that per-direction rates are nearly flat, so the
dominance is multiplicity rather than preference.

**Not claimed:** anything at `u ≠ 16` or `q ≠ 17`; that `10` rows constitute proof — the exact Pair
Lemma is **unrefuted on the full measured record**, which is what was asked, not established.
