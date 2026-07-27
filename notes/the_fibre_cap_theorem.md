# The fibre cap theorem: product and ratio **do** cap at 2 — but *per parameter*, which is exactly why quadrature is special and why `3 ∤ n` is what keeps the fibre bounded

*2026-07-27. Following the quadrature cap of `h3_sits_on_a_quadrature_pair.md`. Both remaining
families cap by the **same** mechanism — a quadratic pinned by the syndrome — and the single theorem
that produces all of them also produces the cube obstruction as its degenerate case. The answer to
"does this close `h ⩾ 4`?" is **no**, and the reason is sharp: the caps are per parameter, and only
*pinned* parameters give absolute caps.*

---

## 1. `[THM — the fibre caps]`

Fix a syndrome `z = (e₁, e₂)` and consider multisets `A ⊆ μ_n` over `z`.

### (i) Product — cap 2, unconditionally

If `A` contains a 2-subset `P` with `π_P = c`, write `σ_P` for its sum. Then `α = e₁ − σ_P` and
`e₂ = π_P + ασ_P` give

```text
      σ_P²  −  e₁ σ_P  +  (e₂ − c)  =  0 .
```

**Monic in `σ_P`, with no degenerate case.** At most 2 roots; each `σ_P` with `π_P = c` determines the
pair `P` as the roots of `T² − σ_P T + c`, hence determines `A`.

> **For every `c`, at most 2 multisets over `z` contain a 2-subset of product `c`.**

### (ii) Ratio — cap 2, provided `1 + r + r² ≠ 0`

If `A` contains a 2-subset of ratio `r`, then `A = {x, rx, e₁ − x(1+r)}`, and imposing `e₂`:

```text
      e₂ = r x² + (e₁ − x(1+r))·x(1+r)
         ⟹      x²(1 + r + r²)  −  e₁ x (1+r)  +  e₂  =  0 .
```

> **For every `r` with `1 + r + r² ≠ 0`, at most 2 multisets over `z` contain a 2-subset of ratio `r`.**

### (iii) `[THE DEGENERATE CASE IS THE CUBE OBSTRUCTION]`

`1 + r + r² = 0` ⟺ `r` has order 3. Since `r = a/b` with `a, b ∈ μ_n`, this requires **`3 | n`**. And
at `z = (0,0)` the equation becomes `0 = 0` — *every* `x ∈ μ_n` works:

```text
      h(0,0) = n/3         (the cube obstruction of hmax_is_O1_what_is_provable.md §2)
```

> ### The cube obstruction is not a separate phenomenon. It is **exactly** the degeneracy of the
> ratio-cap quadratic, and `(C3)` is the hypothesis that removes it.

`[VERIFIED — brute force over EVERY syndrome, 18 (n,p) pairs]`

| | `3 ∤ n` (`n = 16…128, 88, 112`) | `3 ∣ n` (`n = 24, 48, 96`) |
|---|---|---|
| max multisets sharing a **ratio** | **2** | **8 / 16 / 32 = `n/3`** |
| max multisets sharing a **product** | **2** | **2** |

**The product cap survives the cube degeneracy** — precisely as the monic quadratic predicts, and a
sharp confirmation that the two mechanisms are distinct.

---

## 2. `[THE POINT]` pinned versus free parameters

The cap is **per parameter value**. Whether that yields an *absolute* cap per syndrome depends on
whether the parameter is fixed by the family's definition:

| family | parameter | pinned? | cap per syndrome |
|---|---|---|---|
| **negation-in-a-multiset** `{x,−x,e₁}` | `r = −1` | **pinned** | **1** — `x² = −e₂`, and `x, −x` give the *same* multiset |
| **quadrature** `{u, iu, α}` | `r = ±i` (needs `4 ∣ n`) | **pinned** | **2** |
| *(order-3)* `{x, ωx, ω²x}` | `r = ω` (needs `3 ∣ n`) | pinned | **`n/3` — the cap FAILS** |
| **ratio** | `r` free in `μ_n` | **no** | 2 *per `r`*, no absolute bound |
| **product / swap** | `c` free | **no** | 2 *per `c`*, no absolute bound |

`[VERIFIED — 12/12 (n,p)]` `r = −1` attains exactly **1** at every prime tested; `r = ±i`, generic
`r`, and every `c` attain **2**.

> ### At `n = 2^v` there are exactly **two** pinned ratios: `r = −1` (cap 1) and `r = ±i` (cap 2).
> The third candidate, `r` of order 3, is the one whose cap is `n/3` — and it is exactly the one
> `3 ∤ n` excludes. **`(C3)` is precisely the hypothesis that leaves only bounded pinned classes.**

---

## 3. `[SO IT DOES NOT CLOSE h ⩾ 4]`

Each multiset `A = {a,b,c}` has **3** ratio classes (`a/b, a/c, b/c` up to inversion) and **3**
product classes (`ab, ac, bc`). For each, the *partner* is determined as the second root of the
corresponding quadratic — so `A` has at most 3 ratio-partners and at most 3 product-partners, each
present or absent according to whether that root and its third element land in `μ_n`.

> **A triangle — three multisets pairwise family-related — needs only three *different* parameter
> values, and the per-parameter caps say nothing against it.** The caps constrain the family graph on
> a fibre; they do not bound it.

So the question raised at the end of `h3_sits_on_a_quadrature_pair.md` §4 — whether `h = 4` can be
built from two family pairs — **remains open**. What the caps do settle is the *quadrature* route:
since `r = ±i` is pinned with cap 2, an `h ⩾ 4` syndrome cannot be built from quadrature alone.

`[EMPIRICALLY UNDERPOWERED, and I will not pretend otherwise]` All 5 known `h ⩾ 3` events carry
exactly **1** family edge. A search for a 2-edge syndrome found none — but at `3 ∣ n`, `n ⩽ 60`,
there are **no** `h ⩾ 3` syndromes at all outside the degenerate `(0,0)`, and the `h ⩾ 3` rate is
`≈ 0.02` orbits per window. The sample cannot distinguish "impossible" from "rare".

---

## 4. Status

| item | tag |
|---|---|
| **product: `σ_P² − e₁σ_P + (e₂−c) = 0` ⟹ cap 2 per `c`, unconditionally** | **[THM + VERIFIED]** |
| **ratio: `x²(1+r+r²) − e₁x(1+r) + e₂ = 0` ⟹ cap 2 per `r`, if `1+r+r² ≠ 0`** | **[THM + VERIFIED]** |
| **`1+r+r² = 0` ⟺ `r` of order 3 ⟺ `3 ∣ n`; at `(0,0)` it is `0=0` ⟹ `h = n/3`** | **[THM — the cube obstruction IS this degeneracy]** |
| max multisets per ratio: `2` for `3∤n`, `n/3` for `3∣n` (`8/16/32`) | **[VERIFIED, 18 (n,p)]** |
| max multisets per product: `2` **always, including `3∣n`** | **[VERIFIED — the two mechanisms are distinct]** |
| `r = −1` is pinned with cap **1** (`x² = −e₂`, `x` and `−x` give the same multiset) | **[THM + VERIFIED 12/12]** |
| `r = ±i` (quadrature) is pinned with cap **2** | **[THM + VERIFIED]** |
| **at `n = 2^v` the pinned ratios are exactly `−1` and `±i`; the unbounded one needs `3∣n`** | **[DERIV — what (C3) buys]** |
| product and ratio have **free** parameters ⟹ **no absolute cap** | **[DERIV]** |
| ⟹ **a family triangle is not excluded; `h ⩾ 4` via two family pairs stays open** | **[DERIV — the honest answer]** |
| `h ⩾ 4` via quadrature alone **is** excluded (pinned, cap 2) | **[DERIV]** |
| 5/5 known `h ⩾ 3` events have exactly 1 family edge; search for 2-edge found none | **[MEASURED — underpowered]** |
