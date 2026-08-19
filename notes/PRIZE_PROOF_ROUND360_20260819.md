# THE PRIZE — ROUND 360 (proved + measured): **the rung is the sparsity depth of the vanishing polynomial — and mixtures die at rung 2** — (360-A, **proved**, generalizing 359-A) for `ℒ = μ_n`, word `w = x^{s_0}`, `k = s_0 - a`: `\;|Λ(w)| = \#\{S : |S| = s_0,\; e_1(S) = \cdots = e_a(S) = 0\}\;` **exactly**, since the interpolant is `x^{s_0} - V_S(x)` and its degree drops below `k` precisely when the top `a` elementary symmetric functions vanish; (360-B) a union of `μ_d`-cosets has `V_S = Q(X^d)`, hence `e_1 = \cdots = e_{d-1} = 0` **automatically** — so **the rung a family reaches is `d-1`, the sparsity depth of its vanishing polynomial**, and the campaign's availability ladder `\binom{n/d}{s_0/d}` is *derived*, not posited; (360-C, **measured exactly at four orders, eight data points**) at **rung 1** the family is the *full crystal* (all zero-sum sets, mixtures included — `24, 70, 128, 1420`), but at **rung `≥ 2` it collapses exactly onto the ladder** `\bigcup_{d ≥ a+1}\{μ_d\text{-unions}\}` with its inclusion–exclusion: `n = 24` gives `70+20-2 = 88` at `a=2` and `20+6-2 = 24` at `a=3`, both matching to the unit — **so R359 §4's open question is answered: mixed crystal members contribute nothing beyond rung 1**; and (360-D, a further deflation of my own R358-C) since the list side at rung `≥ 2` is `2^{n/3}` at best (`3`-smooth) versus `2^{n/4}` (two-power) and **both sit `42` and `63` bits below the allowance**, while rung 1 is attacked at `2^{243.66}` on *every* domain by R125's product-fiber word, **the radix choice does not affect the list challenge's answer at all** — the surviving radix question is confined to the MCA pencil, and is unanalyzed

**2026-08-19.** Proved + computed (`experiments/rung_ladder_radix_20260819.py`). Answers the
question left open in R359 §4. Continues the deflation begun in R359-C.

---

## 1. 360-A — the rung-`a` realization theorem

> **Theorem.** `ℒ = μ_n`, `w(x) = x^{s_0}`, `k = s_0 - a` with `1 ≤ a < s_0 ≤ n`. Then for
> `|S| = s_0`: `S` is an agreement set of `w` **iff** `e_1(S) = \cdots = e_a(S) = 0`; agreement
> never exceeds `s_0`; distinct such `S` give distinct codewords. Hence
> ### `\;|Λ(𝒞, 1-\tfrac{s_0}{n},\, w)| \;=\; \#\{S : |S| = s_0,\ e_1(S) = \cdots = e_a(S) = 0\}\;` **exactly.**
>
> *Proof.* `V_S(X) = X^{s_0} - e_1X^{s_0-1} + e_2X^{s_0-2} - \cdots`, so the unique interpolant of
> `w|_S` of degree `< s_0` is `x^{s_0} - V_S(x)`, whose coefficients in degrees
> `s_0-1, \dots, s_0-a` are `\pm e_1,\dots,\pm e_a`. Degree `< k = s_0 - a` iff all of them vanish.
> `\deg(w-c) = s_0` exactly for any codeword `c`, so agreement `≤ s_0`. Distinct `S` give distinct
> `V_S`, hence distinct codewords. `∎`

## 2. 360-B — the rung is the sparsity depth [proved]

> If `S` is a union of cosets of the order-`d` subgroup then `V_S(X) = \prod_j (X^d - c_j) =
> Q(X^d)`: every coefficient outside degrees `≡ 0 \bmod d` vanishes, so
> `e_1 = \cdots = e_{d-1} = 0` **automatically**.
>
> ### **The rung such a family reaches is `a = d-1` — the sparsity depth of `V_S` — and its size is `\binom{n/d}{s_0/d}`.** This *derives* the campaign's availability ladder (`THE_REDUCTION` §2's `δ = 1-ρ-(d+1)/n`, family `\binom{n/d}{\cdot}`), which had been posited from the C.5/C.7 window.

Corollary, and the reason the prize's parameters are what they are: with `s_0 ≈ n/2` the family is
`≈ 2^{n/d}`, and the allowance is `2^{n/2-1}` on the ray — so **only `d ≤ 2` can ever reach it**,
i.e. only rung `a ≤ 1`, and `d = 2` misses by exactly the loop.

## 3. 360-C — measured: mixtures are a rung-1 phenomenon only

Exhaustive over all `\binom{n}{s_0}` subsets, real field arithmetic (`p ≡ 1 \bmod n`, `p > 10^6`),
`s_0 = n/2`:

| `n` | factorization | **rung 1** | **rung 2** | **rung 3** |
|---|---|---|---|---|
| 12 | `2^2\cdot3` | **24** | **6** | **2** |
| 16 | `2^4` | **70** | **6** | **6** |
| 18 | `2\cdot3^2` | **128** | **20** | **2** |
| 24 | `2^3\cdot3` | **1420** | **88** | **24** |

Against the ladder `\bigcup_{d\,≥\,a+1,\ d\mid n,\ d\mid s_0}\{μ_d\text{-unions}\}`:

| | rung 2 predicted | measured | rung 3 predicted | measured |
|---|---|---|---|---|
| 12 | `d{=}3`: 6 (`d{=}6`: 2 nested) | **6** ✓ | `d{=}6`: 2 | **2** ✓ |
| 16 | `d{=}4`: 6 (`d{=}8`: 2 nested) | **6** ✓ | 6 | **6** ✓ |
| 18 | `d{=}3`: 20 (`d{=}9`: 2 nested) | **20** ✓ | `d{=}9`: 2 | **2** ✓ |
| 24 | `d{=}3`:70 ∪ `d{=}4`:20, meeting in `d{=}12`:2 → `70+20-2 = 88` | **88** ✓ | `20+6-2 = 24` | **24** ✓ |

> ### **Answer to R359 §4: no.** At rung 1 the family is the *full crystal* — zero-sum sets,
> mixtures of pairs and triples included (`128` at `n = 18` against the ladder's `20`). At rung
> `≥ 2` the count collapses **exactly** onto the `μ_d`-coset ladder, inclusion–exclusion and all.
> A mixture's `V_S` is not `Q(X^d)` for any `d`, so only `e_1` vanishes structurally: **mixtures
> buy one rung and no more.**

*(Structural conjecture, `8/8` confirmations: `e_1(S) = e_2(S) = 0` — equivalently `p_1 = p_2 = 0`
by Newton — holds **iff** `S` is a union of `μ_d`-cosets with `d ≥ 3`. Not proved; a
Conway–Jones-flavoured question, and the natural next theorem here.)*

## 4. 360-D — the design claim, deflated to what survives [corrects R358-C further]

At rung `≥ 2` the largest list family is `\binom{n/d}{s_0/d}` for the least admissible `d ≥ a+1`:

| domain type | best `d` at rung 2 | family | at `n = 256` | vs allowance `2^{127}` |
|---|---|---|---|---|
| two-power | `4` | `≈2^{n/4}` | `2^{64}` | **63 bits short** |
| `3`-smooth | `3` | `≈2^{n/3}` | `2^{85.3}` | **42 bits short** |

So `3`-smooth does win at rung 2 — by `2^{n/12} = 21` bits — **and it does not matter**: both are
far below the allowance. Meanwhile **rung 1 is attacked on every domain**, by R125's product-fiber
word at `2^{243.66}`, which needs no crystal at all.

> ### **Therefore: the radix choice does not affect the *list* challenge's answer.** Rung 1 is
> lost regardless; rung 2 is safe regardless (from the ladder). R358-C's design claim, already
> withdrawn as a margin statement in R359-C, is now **empty on the list side**. What remains is
> the **MCA** side: the `2.85`-bit margin lives in the antipodal *pencil* at threshold 130, whose
> parity structure is two-power-specific and whose `3`-smooth analogue **has not been analysed**.
> That, and only that, is the surviving radix question.

## 5. Status

```
360-A  PROVED: |Lambda(x^{s0})| = #{S : e_1 = ... = e_a = 0}, exactly, any rung a.
360-B  PROVED: mu_d-coset unions have V_S = Q(X^d) => rung d-1; the availability ladder is
       DERIVED, and only d <= 2 can reach the allowance on the ray.
360-C  MEASURED (exact, 8/8): rung 1 = the full crystal (mixtures included); rung >= 2 = the
       ladder exactly, with inclusion-exclusion.  R359 §4 ANSWERED: mixtures buy one rung only.
       Conjecture (8/8, unproved): e_1 = e_2 = 0 iff S is a union of mu_d-cosets, d >= 3.
360-D  R358-C deflated further: radix is IRRELEVANT to the list challenge's answer (rung 1
       attacked on every domain by R125; rung 2 safe on every domain by the ladder).
       Surviving question: the MCA antipodal pencil's 3-smooth analogue -- unanalysed.
OPEN   the prize's own items, untouched: (H)/287-B, T3, T4, T5, PrizeFieldInhabited.
```

## Fences

360-A and 360-B are proved in full above; 360-B's corollary uses the ray (`\log_2p ≈ n`) and the
Gaussian family estimate, both standard in the campaign and heuristic in the `\sqrt{}` factor.
360-C's table is exhaustive and exact over the stated `(n, s_0)`; the "collapses exactly onto the
ladder" statement is a **measurement at four orders and two rungs**, not a theorem — the structural
conjecture is flagged as such and is the natural next target. 360-D's `21`-bit gain and the
`63`/`42`-bit shortfalls are leading-term arithmetic (`2^{n/d}`, ignoring the `\sqrt{}`); the claim
that rung 1 is attacked on every domain is R125's construction, which needs only a torsion-valued
product coordinate and so exists for every `n`. The MCA statement is a statement of *scope*: the
antipodal pencil's `3`-smooth analogue was not computed here. No claim bears on the open items.

**The prize is not proved.** But the ladder is no longer an assumption: the rung a family can
reach is the sparsity depth of its vanishing polynomial, mixtures have depth one and stop there,
and the availability law — only `d ≤ 2` reaches the allowance — now falls out of a two-line
degree count instead of being read off a window.
