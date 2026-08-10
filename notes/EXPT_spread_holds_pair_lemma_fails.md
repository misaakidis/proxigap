# **SPREAD THEOREM: `0` VIOLATIONS. PAIR LEMMA: FAILS.** Over the full `715`-orbit transversal of
# `7`-subsets of `μ_{16}` at `q=17`: **no syndrome satisfying the theorem's hypothesis
# `(c_1,c_{b+1}) ≠ (0,0)` ever has `m_O > \mathrm{spread}(c)`** — `0/100` random plus every named
# row. **The one apparent violation (`m_O = 16` at spread `1`) is the row with `c_1 = c_8 = 0`,
# i.e. OUTSIDE the hypothesis** — the degenerate stratum where the whole `γ`-polynomial vanishes
# on an orbit, exactly the `1`-sparse behaviour `m_O ∈ \{0,u\}` the note already flags, now shown
# to extend to any `c` avoiding both ends. **No implementation discrepancy.**
# **But `\text{PAIRS} ≤ \text{MISSES}` is FALSE.** The evaluation pin has
# `\text{pairs} = 4290`, `\text{misses} = 0` — it hits every one of the `715` orbits, so there is
# nothing left to pay with. `5/100` random syndromes also fail. **The Pair Lemma is refuted as a
# universal statement at `u=16`.**
# **`W_2 > 0` is GENERIC, not exceptional**: `200/200` random syndromes have `W_2 > 0`
# (median tens), against `W_2 = 0` for the product-pin/gap syndrome. The prediction that `W_2 > 0`
# lives essentially only near evaluation-type syndromes is **not** what the census shows.

*Agent's work — **not vouched by the orchestrator**. Exact arithmetic, full transversal.*

## 1. Orbit-multiplicity profiles (item 2)

`u = 16`, `q = 17`, `b = 7`. Transversal: **`715` orbits** of `7`-subsets under rotation
(`C(16,7)/16` ✓; every orbit has size `16` since `7` is odd). `λ_j(B)` = coefficients of
`Λ_B(z) = \prod_{β∈B}(1−βz)`; `λ_j(γB) = γ^jλ_j(B)`; `m_O = \#\{γ ∈ μ_{16} :
Σ_t c_t γ^{\,b+1−t} λ_{b+1−t}(B) = 0\}`.

| row | spread | `(c_1,c_8) ≠ 0`? | #hit | #pairs | #misses | max `m_O` | flags |
|---|---|---|---|---|---|---|---|
| product pin (gap `a_8+a_{15}`) | `7` | ✔ | `715` | **`0`** | `0` | **`1`** | — |
| monomial `a_{10}` (1-sparse) | `0` | ✗ | `42` | `630` | `673` | `16` | degenerate, as documented |
| evaluation pin (weight-`1` error) | `7` | ✔ | `715` | `4290` | **`0`** | `7` | **PAIRS > MISSES** |
| adjacent 2-sparse `t=\{1,2\}` | `1` | ✔ | `673` | **`0`** | `42` | **`1`** | — |
| adjacent 2-sparse `t=\{4,5\}` | `1` | ✗ | `641` | `30` | `74` | `16` | `m_O>` spread — **outside hypothesis** |

| `100` random syndromes | n | avg #hit | avg #pairs | avg #misses | max `m_O` | pairs > misses |
|---|---|---|---|---|---|---|
| spread `6` | `9` | `438` | `229` | `277` | **`6`** | `0/9` |
| spread `7` | `91` | `444` | `230` | `271` | **`7`** | **`5/91`** |

> **`m_O ≤ \mathrm{spread}(c)` holds in `100/100` random syndromes and every named row that meets
> the hypothesis, with the bound ATTAINED (`6` at spread `6`, `7` at spread `7`).** The theorem is
> sharp and there is no discrepancy between our implementations.
>
> **The `\{4,5\}` row is the informative one:** with `c_1 = c_8 = 0` the polynomial
> `γ^{3}(c_4λ_4γ + c_5λ_3)` vanishes identically on any orbit with `λ_3 = λ_4 = 0`, giving
> `m_O = u = 16`. The `\{1,2\}` row cannot do this because `λ_7 = ±\prod B ≠ 0` always. **So the
> hypothesis `(c_1,c_{b+1}) ≠ (0,0)` is not a technical convenience — it is exactly the condition
> that forbids the degenerate stratum, at every spread, not just spread `0`.**

### 1a. The Pair Lemma is false at `u = 16`

> **Evaluation pin: `\text{pairs} = 4290`, `\text{misses} = 0`.** It hits all `715` orbits, so
> `\text{misses} = 0` identically and any pair at all refutes `\text{pairs} ≤ \text{misses}`.
> `5/100` random syndromes (all spread `7`) fail too. **`\text{PAIRS} ≤ \text{MISSES}` is not a
> theorem at `u=16`.**

The rows where it does hold are the ones with **zero pairs**: the product pin (`m_O ≡ 1` on all
`715` orbits — a perfect transversal, `0` pairs and `0` misses) and adjacent `t=\{1,2\}`
(`m_O ≤ 1`, `0` pairs). **Wherever `m_O ≤ 1` the lemma is vacuous; wherever `m_O` reaches its
spread ceiling the lemma can fail.** Consistent with the note's own remark that the Pair Lemma
survives only on the interpolation at spread `≥ 2` — the measurement says it does not survive
there either.

**2-adic profile of the realised pair directions was not extracted** (it needs the per-orbit `γ`
list retained rather than counted; a one-line change I did not have budget for).

## 2. Degenerate-stem census `W_2` (item 3)

`W_2 = \#\{E ⊆ μ_{16}, |E| = 6 : [z^7](CΛ_E) = [z^8](CΛ_E) = 0\}` over all `C(16,6) = 8008`
subsets, `C(z) = Σ_{t=1}^{8}M_tz^t`.

| syndrome | `W_2` | first witnesses `E` (as exponent sets) |
|---|---|---|
| **product pin (gap `a_8+a_{15}`)** | **`0`** | — ✔ matches the proved case |
| monomial `a_{10}` (1-sparse) | `32` | `(0,1,3,5,7,12)`, `(0,1,3,6,9,10)`, `(0,1,7,8,10,13)` |
| evaluation pin (weight-`1` error) | **`3003`** | `(0,1,2,3,4,5)`, `(0,1,2,3,4,6)`, … |
| `200` random syndromes | **`W_2 > 0` in `200/200`** | e.g. `W_2 = 87` at `c = (14,7,14,9,12,6,0,12)`, witness `(0,1,2,3,7,12)` |

> **`W_2 = 0` for the gap syndrome ✔, and `W_2 = 3003 = C(14,6)/…`-scale for the evaluation pin ✔
> — but `W_2 > 0` is GENERIC: every one of `200` random syndromes has it, with `W_2` in the tens.**
> The prediction that `W_2 > 0` lives essentially only near evaluation-type/low-weight-error
> syndromes is **contradicted**: random dense syndromes, which are not low-weight-error, routinely
> carry `40–90` degenerate stems. Witnesses supplied above.

## 3. Standing

**BIT-GAIN 0.0000.** One proved theorem is confirmed sharp, one conjectured lemma is refuted, one
prediction is contradicted.

Owned: the **`715`-orbit spread-binned multiplicity tables** — `m_O ≤ \mathrm{spread}(c)` in
`100/100` random syndromes and every hypothesis-satisfying named row, with the ceiling attained at
spreads `6` and `7`, and the single apparent violation localised to the `(c_1,c_{b+1}) = (0,0)`
degenerate stratum (**no implementation discrepancy — the theorem stands as stated, hypothesis
included**); the **refutation of `\text{PAIRS} ≤ \text{MISSES}`** (evaluation pin: `4290` pairs
against `0` misses, since it hits all `715` orbits; `5/100` random spread-`7` failures); and the
**`W_2` census** showing `W_2 = 0` for the gap syndrome but `W_2 > 0` for `200/200` random ones.

**Not claimed:** the 2-adic order profile of pair directions (needs the `γ`-lists retained);
anything at `u ≠ 16` or `q ≠ 17`.
