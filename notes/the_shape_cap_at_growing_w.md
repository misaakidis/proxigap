# The shape cap at growing `w`: degree **exactly `w`**, independent of `m` — and its degeneracy locus is **exactly the core-invisible locus**

*2026-07-27. Carrying the `w = 2` shape cap to the regime `(R★)` actually lives in. The theorem
generalises cleanly and the constant is `w`, not `2`. The better news is conceptual: the degeneracy is
not "blocks" by coincidence — it is **`E_w`-vanishing**, i.e. core-invisibility, which is the exact
object the corpus already removes. The cap therefore needs no hypothesis of its own. It remains a
reformulation, and I say so.*

---

## 1. `[THM — the shape cap at growing `w`]`

Syndrome `E_w(S) = (p₁, …, p_w)`; blocks are cosets of `μ_{d₀}`, `d₀` = least power of two exceeding
`w`. Fix a **shape** `(r₂, …, r_{m−w+1}) ∈ μ_n^{m−w}` and write

```text
      S   =  { x, r₂x, …, r_{m−w+1}x }  ∪  { y₁, …, y_{w−1} } ,        |S| = m ,
      R_k =  1 + Σ_j r_j^k                                              (k = 1 … w) .
```

Then `p_k = x^k R_k + Σ_i y_i^k`, so with

```text
      q_k(x)  :=  p_k − x^k R_k
```

the `q_k` are the power sums of the `w−1` unknowns `y_i`. But `w−1` values are already determined (as
a multiset) by their first `w−1` power sums — Newton — so the `w`-th equation collapses to a single
consistency condition in `x`:

```text
      ┌───────────────────────────────────────────────────────────────┐
      │   C_w(x)  :=  q_w(x)  −  N_w( q₁(x), …, q_{w−1}(x) )  =  0    │
      └───────────────────────────────────────────────────────────────┘
```

with `N_w` the Newton relation giving the `w`-th power sum of `w−1` variables from the first `w−1`.
Assigning `q_k` weight `k` makes `N_w` weighted-homogeneous of weight `w`, and `deg_x q_k = k`, so

> ### `deg C_w = w` — **independent of `m`.** Hence at most `w` subsets `S` per (shape, syndrome),
> for every `m`.

`w = 2` recovers the earlier quadratic exactly: `q₂ = q₁²` is
`x²(R₁² + R₂) − 2p₁R₁x + (p₁² − p₂) = 0`.
`w = 3`: `2q₃ = 3q₁q₂ − q₁³`, leading coefficient `−(2R₃ + 3R₁R₂ + R₁³)`.

`[VERIFIED AS POLYNOMIAL IDENTITIES, w = 2 … 7]` `deg C_w = w` exactly at every `w`, and
`lead(C_w) = D_w(R)` — the same expression with the syndrome zeroed. `7/7`.

`[VERIFIED NUMERICALLY, block-free]` max per (shape, syndrome), `n = 16` and `n = 32`:

| `w` | `d₀` | `m = w+1` | `w+2` | `w+3` | `w+4` | cap |
|---|---|---|---|---|---|---|
| 2 | 4 | 1 | 2 | 2 | 2 | **⩽ 2** |
| 3 | 4 | 1 | 1 | 1 | 1 | **⩽ 3** |
| 4 | 8 | 1 | 1 | 1 | 1 | **⩽ 4** |

---

## 2. `[THM — the degeneracy is core-invisibility]`

`C_w` drops degree exactly when `D_w(R) = 0`, and unwinding `D_w`:

> ```text
>       D_w(R) = 0
>   ⟺  (−R₁, …, −R_w) are the first w power sums of SOME multiset of w−1 elements
>   ⟺  the shape extends by w−1 elements to an m-set with VANISHING E_w .
> ```

Since `R_k` **is** the `k`-th power sum of the shape `{1, r₂, …, r_{m−w+1}}`, the middle line says the
shape's power-sum vector is cancelled by `w−1` further elements. That is precisely
**core-invisibility**.

`[VERIFIED — 300/300 shapes at each of `(n,w) = (32,2), (32,3), (16,2), (16,3)`]` `D_w(R) = 0` agrees
with explicit realisability as `w−1` power sums, with **zero** mismatches.

**Blocks are the basic examples.** A `μ_{d₀}`-coset has `p_k = 0` for `k = 1 … d₀−1 ⊇ 1 … w`, since
`d₀ > w`. Concretely at `w = 2`: the shape `{1, i, −i}` has `(R₁, R₂) = (1, −1)`, so `D₂ = R₁² + R₂ = 0`;
completing it by `−1` gives `{1, i, −i, −1}` — the full block, with `(p₁, p₂) = (0,0)`.

> ### The cap's obstruction set is **exactly** the object `(R★)`'s block-freeness is designed to
> remove. The cap needs **no hypothesis of its own** — it is compatible with `(R★)` by construction.

`[THIS ALSO CLOSES A GAP IN MY OWN EARLIER NOTE]` `the_cap_transports_in_m_as_a_reformulation.md`
claimed the degeneracy locus was the block locus "verified at every `m`". That evidence was **vacuous
for `m ⩾ 5`**: the locus is codimension 1, so a fraction `≈ 1/p` of shapes, and random sampling found
degenerate shapes only at `m = 4`. Constructing them explicitly (solve `2s² + 2As + (A²+B) = 0` for the
last ratio) gives 12 degenerate shapes at each `m = 4 … 8`, and **all over-counts are blocky at every
`m`** — so the claim survives, now on real evidence.

---

## 3. `[WHAT IT BUYS, AND WHAT IT STILL DOES NOT]`

**Buys.** The fibre equation has degree `w`, not `m` and not `w!`. In the regime `(R★)` lives in —
`γ ≍ 1/log n`, `d₀ ≈ 2n/log n`, so `w ≍ n/log n` — the per-shape fibre is bounded by

```text
      w  ≍  n / log n   =   poly(n) .
```

**That is a `poly(n)` bound of exactly the type `(R★)` asks for, uniform in `m`, on the right stratum.**

**Does not buy.** It is still **per shape**, and shapes range over `μ_n^{m−w}`:

```text
      Ψ_m  ⩽  w · n^{m−w} ,
```

astronomically worse than trivial at `m = n/2`, `w ≍ n/log n` (`n^{0.4n}` strata). And the reduction
is reversible — each `S` realises `C(m, w−1)(m−w+1)` shapes — so "number of realised shapes at `z`" is
equivalent to `Ψ_m` up to that factor.

> **So it remains reformulation number ten, now with a `w`-controlled degree.** The corpus's standing
> fact is untouched: *nine exact reformulations and zero inequalities.* What has changed is that the
> reformulation now lives at the right `w`, with the right constant, and with no extra hypothesis.

---

## 4. What would turn it into an inequality

The whole loss is the union over shapes. The bound becomes real the moment one can show

> **the number of shapes realised at a single syndrome `z` is `poly(n)`** — equivalently, that the
> `C(m,w−1)(m−w+1)` shapes coming from the subsets over `z` collapse to few distinct ones.

That is now the sharp statement, and it is *not* obviously the same problem: it asks about coincidences
among ratio-vectors of syndrome-mates, not about the mates themselves. It is where I would look next.

---

## 5. Status

| item | tag |
|---|---|
| **`C_w(x) = q_w − N_w(q₁,…,q_{w−1})` has `deg_x = w`, independent of `m`** | **[THM + VERIFIED as identities, `w = 2…7`]** |
| ⟹ **at most `w` subsets per (shape, syndrome), every `m`** | **[THM]** |
| numerically block-free: cap `⩽ 2, 3, 4` at `w = 2, 3, 4`, `n = 16, 32`, `m = w+1 … w+4` | **[VERIFIED]** |
| **`D_w(R) = 0 ⟺ shape extends by `w−1` elements to a set with vanishing `E_w`** | **[THM + VERIFIED 300/300 ×4]** |
| ⟹ **degeneracy locus = core-invisible locus; blocks are the basic case** | **[DERIV — the conceptual gain]** |
| ⟹ the cap needs **no hypothesis of its own**; it is compatible with `(R★)` by construction | **[DERIV]** |
| `[FIXES MY EARLIER EVIDENCE]` degenerate shapes now **constructed** at `m = 4…8`; all over-counts blocky | **[VERIFIED — the earlier check was vacuous for `m ⩾ 5`]** |
| at `(R★)`'s `w ≍ n/log n` the per-shape fibre bound is `poly(n)` — the right type | **[DERIV]** |
| **still per-shape over `n^{m−w}` strata, and reversible ⟹ still a reformulation** | **[DERIV — honest]** |
| **sharp next statement: are `poly(n)` shapes realised at a single syndrome?** | **[NEXT]** |
