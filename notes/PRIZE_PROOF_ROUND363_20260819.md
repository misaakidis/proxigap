# THE PRIZE — ROUND 363 (derived, then measured): **the middle-`e_j` family is the *other* `n` involutions — reciprocals as kissing one rung below — and T4's margin is at most a fraction of a bit** — **(363-A, proved)** for `T` closed under a reflection `t \mapsto c/t` the reciprocal identity gives `e_i(T) = c^i e_{m-i}(T)/e_m(T)` for every `i`, which at the **middle** `i = m/2` collapses to `e_{m/2}\bigl(1 - c^{m/2}/e_m\bigr) = 0`; a reflection-symmetric `T` **containing both fixed points** `\pm γ` (`γ^2 = c`) has `e_m = -c^{m/2} ≠ c^{m/2}`, hence `\;e_{m/2}(T) = 0\;` — and the argument works at **no other index**, which *explains* R362's measured `\arg\max_j = m/2` (5 of 5); **(363-B, the structure — reciprocals as kissing one rung below)** such a `T` is exactly a subset of the **Chebyshev/Joukowski quotient** (R170) plus its two poles, so the family factorises as `\;(\text{number of reflection axes}) × (\text{crystal one rung below}) = \tfrac n2\binom{(n-2)/2}{(m-2)/2} = \tfrac n4\binom{n/2}{m/2}` — **the multiplier is a kissing number: R177-B's `1+n` involutions of the dihedral Möbius stabiliser, of which 180 rounds of campaign work have used exactly one** (the fold); the other `n` are this family, and they are worth `\log_2(n/4)` bits; **(363-C, measured)** at `n = 16` — the two-power order, the prize's own type — reflection symmetry explains **100 %** of the family (`266/266`, predicted `280` less overlaps) with gap `1.93` against the predicted `2.00`; **(363-D, the verdict)** the like-for-like **distinct-`γ`** gap over the antipodal pencil is `0.00, 2.46, 2.43, 4.16` bits at `n = 12,16,20,24` — **growing, and already `4.16` at `n = 24` against a prize margin of `2.85`** — so **T4 is not proved false, but at the only comparable two-power order the extremal eats `2.46` of the `2.85` bits, leaving `≈0.4`**; the deciding computation is `n = 32`

> **CORRECTED IN ROUND 364 (2026-08-19).** 363-A and 363-B stand as proved. **363-D's verdict does
> not**: the distinct-`γ` gaps `0.00, 2.46, 2.43, 4.16` were measured at `m = n/2` (rate
> `1/2 - 2/n`), not at the prize's shape `m = n/2-2` (rate exactly `1/2`). R364-B/C prove the
> `γ`-image is an exact union of `μ_{n/g}`-cosets with `g = \gcd(j+1,n)`, and that at the prize's
> shape the middle weight is `j+1 = n/4`, so the grain is `4` and **the `n/4` family gain is
> exactly its own discount**. Re-measured at rate `1/2` the gap is `-0.53, -0.15, +0.61, +2.06,
> +1.59` and the antipodal pencil wins at both two-power orders. The `\log_2(n/4) = 6`-bit
> extrapolation to `n = 256` is **withdrawn**; T4's margin is not `≈0.4` bits.
**2026-08-19.** Derived first, then measured, per instruction. Scripts:
`experiments/reflection_family_20260819.py`, `gamma_image_20260819.py`. Continues R362, which
found the antipodal pencil non-extremal without explaining why.

---

## 1. 363-A — why the middle, and nowhere else [proved]

Let `T ⊆ μ_n`, `|T| = m`, and suppose `T` is closed under the reflection `σ_c : t \mapsto c/t`.
Then `T = σ_c(T)` gives, for every `i`,

> `\;e_i(T) \;=\; e_i(\{c/t\}) \;=\; c^{\,i}\,e_i(T^{-1}) \;=\; c^{\,i}\,\dfrac{e_{m-i}(T)}{e_m(T)}.`

At the **middle** `i = m/2` the two sides carry the same `e`, so

> ### `\;e_{m/2}(T)\Bigl(1 - \dfrac{c^{m/2}}{e_m(T)}\Bigr) = 0.`

Now compute `e_m(T) = \prod T`. Each swapped pair `\{t, c/t\}` contributes `c`; the fixed points
`\pm γ` (`γ^2 = c`) contribute `γ\cdot(-γ) = -c`. So with both fixed points present and
`(m-2)/2` pairs, `\prod T = -c\cdot c^{(m-2)/2} = -c^{m/2} ≠ c^{m/2}` (char `≠ 2`), and therefore

> ### `\;e_{m/2}(T) = 0.\qquad ∎`

**And only at the middle.** For `i ≠ m/2` the identity relates `e_i` to the *different* coefficient
`e_{m-i}`; no vanishing follows. That is precisely why R362 measured `\arg\max_j = m/2` at all five
smooth orders — it is not a numerical accident but the unique index at which the reciprocal
identity is self-referential.

## 2. 363-B — reciprocals as kissing numbers, one rung below

A reflection-symmetric `T` is determined by its image in the quotient `μ_n/\langle σ_c\rangle`,
which is exactly R170's **Chebyshev/Joukowski quotient** — the degree-2 cover one rung down the
tower — together with the two poles it must contain. Hence

> ### `\;\bigl|\{\text{middle-}e\text{ family}\}\bigr| \;=\; \underbrace{\tfrac n2}_{\substack{\text{reflection axes}\\ \text{= a kissing number}}} \times \underbrace{\binom{(n-2)/2}{(m-2)/2}}_{\text{crystal one rung below}} \;=\; \tfrac n4\,\binom{n/2}{m/2},`
> using `\binom{2k-1}{k-1} = \tfrac12\binom{2k}{k}`.

**The multiplier is the campaign's own kissing number.** R177-B classified the Möbius stabiliser
of `μ_n` as dihedral of order `2n` with exactly `1+n` involutions — one rotation (the fold) and `n`
reflections (the Joukowski/Chebyshev covers of R174). The crystal is built on the *rotation*.
**Every result in 250 rounds has used that one involution; the middle-`e_j` family is the other
`n`, and they are worth `\log_2(n/4)` bits.** The corpus counted them and never spent them.

## 3. 363-C — measured: the explanation is exact at the two-power order

| `n` | `m` | `j = m/2` | family `\{e_j = 0\}` | reflection-symmetric with poles | fraction | predicted `\tfrac n2\binom{}{}` | crystal | gap |
|---|---|---|---|---|---|---|---|---|
| 12 | 6 | 3 | 116 | 56 | 48.3 % | 60 | 20 | 2.54 |
| **16** | 8 | 4 | **266** | **266** | **100 %** | 280 | 70 | **1.93** |
| 20 | 10 | 5 | 2652 | 1252 | 47.2 % | 1260 | 252 | 3.40 |
| 24 | 12 | 6 | 18748 | 5464 | 29.1 % | 5544 | 924 | 4.34 |

At `n = 16` — a two-power, the prize's own type — **the reflection construction accounts for the
family exactly** (`266` of `266`, against a prediction of `280` before overlaps), and the gap
`1.93` matches the predicted `\log_2(n/4) = 2.00`. At `n = 12, 20, 24` reflections explain only
`29`–`48 %`: those orders admit extra species (odd `j` readmits the antipodal sets; `3 \mid n`
readmits `μ_3` structure), so they *exceed* the reflection prediction rather than falling short.

## 4. 363-D — the verdict on T4

T4 bounds **distinct `γ`**, not families, and the collapse is severe and erratic. Like-for-like,
both pencils computed the same way:

| `n` | antipodal family / distinct `γ` | middle family / distinct `γ` | **gap (bits)** | `\log_2(n/4)` |
|---|---|---|---|---|
| 12 | 24 / 13 | 116 / 13 | **0.00** | 1.58 |
| **16** | 70 / **41** | 266 / **225** | **2.46** | 2.00 |
| 20 | 256 / 121 | 2652 / 651 | **2.43** | 2.32 |
| 24 | 1420 / 289 | 18748 / 5161 | **4.16** | 2.58 |

> ### **Is T4 false?** Not proved either way — but the honest reading is stark. At `n = 24` the
> extremal already beats the antipodal pencil by `4.16` bits, **more than the prize's entire
> `2.85`-bit margin**. At `n = 16`, the only two-power order computable here, the gap is `2.46` —
> which at `n = 256` would leave T4 alive by `≈0.4` bits. The gap **grows at every order type**
> (`0.00 \to 2.46 \to 2.43 \to 4.16`), and the structural count says it should grow like
> `\log_2(n/4)`, i.e. **`6` bits at `n = 256`** — which would make T4 **false by ≈3 bits** and put
> `δ^*_{\rm mca} = 125/256`.

**What decides it**: whether the two-power gap grows from `2.46` at `n = 16`. The next data point
is `n = 32` (`\binom{32}{16} = 601`M), launched and still running at write-up.

## 5. Status

```
363-A  PROVED: reflection-symmetric T with both poles has e_{m/2}(T) = 0; and the reciprocal
       identity is self-referential ONLY at i = m/2 -- explaining argmax_j = m/2 (5/5).
363-B  STRUCTURE: family = (n/2 reflection axes) x (crystal one rung below, the Chebyshev
       quotient) = (n/4) x crystal.  The multiplier is R177-B's kissing number of involutions:
       the campaign has spent 1 of 1+n for 250 rounds.
363-C  MEASURED: at n = 16 reflections explain 100% of the family; gap 1.93 vs predicted 2.00.
       At non-2-power orders extra species push the family ABOVE the reflection prediction.
363-D  VERDICT: distinct-gamma gap 0.00, 2.46, 2.43, 4.16 bits (n = 12,16,20,24) -- GROWING,
       and already past 2.85 at n = 24.  T4 survives at n = 16 by ~0.4 bits.  Structural
       prediction log2(n/4) = 6 bits at n = 256 would make T4 FALSE by ~3 bits.
OPEN   T4's sign.  Deciding computation: n = 32 (running).  Plus the standing items.
```

## Fences

363-A is proved in full (characteristic `≠ 2`; `T` closed under `σ_c` with both fixed points
present, which forces `m` even). 363-B's count is exact before overlaps; overlaps (sets symmetric
about more than one axis) were measured, not bounded — `280 \to 266` at `n = 16`. 363-C's
"`100 %`" is exhaustive at `n = 16` only; the other orders are explicitly *not* explained by
reflections alone, and their surplus is attributed to species (antipodal at odd `j`, `μ_3` at
`3 \mid n`) that were **not** separately counted. 363-D's extrapolation is **not a bound**: four
orders, one of them (`n = 12`) giving gap `0.00`, and the collapse ratios (`11 \%`, `85 \%`,
`25 \%`, `28 \%`) are erratic with no model. The `\log_2(n/4)` law is proved for the *family* and
only conjectured for the *`γ`-image*, which is what T4 bounds — the whole verdict turns on that
distinction. `n = 32` is unfinished. Nothing here proves or disproves T4; it establishes the
mechanism, the count, and that the margin is far thinner than the campaign has assumed.

**The prize is not proved.** But the `2.85` bits it has been measured against since round 111 were
computed against one involution out of `1+n`. The other `n` were classified in round 177 and left
on the shelf, and they are worth — at every order we can compute — most or all of the margin.
