# Literature check on the pointwise target: what exists, what does not, and the exact reformulation that names the right papers

*2026-07-27. `CZ.EXCHANGE.RATE` says any pointwise saving `δ` in `max_{ξ≠0}|P(ξ)| ≤ n^{1−δ}` buys
`1.2δ` on the record exponent, so any `δ > 0` beats `n^{18/5}`. I derived that rate but never
checked whether such a bound exists. This is the check. **Verdict: not found for our phase, and the
two closest results fail for the same reason everything else does.***

---

## 1. `[THM]` The exact reformulation — our object is a **sparse binomial sum over the full field**

With `d = (p−1)/n`, as `x` runs over `F_p^×` the value `x^d` runs over `μ_n`, each hit `d` times:

```text
        Sum_{x in F_p^x} e_p( a x^d + b x^{2d} )  =  d * Sum_{y in mu_n} e_p( a y + b y^2 )
                                                  =  d * P(a, b) .
```

> ### `P(ξ₁,ξ₂)` is, up to the factor `d`, the **binomial exponential sum**
> `Σ_x e_p(ξ₁x^d + ξ₂x^{2d})` with exponents `(k,l) = (2d, d)` and `d ≈ √p`.

That is a named and studied class, and it tells us exactly which literature to consult — which the
corpus had not done for this object.

## 2. What the literature gives, evaluated at our parameters

### 2.1 Linear phase — a genuine saving exists, and it does not help

For the **linear** phase (`ξ₂ = 0`), Di Benedetto–Garaev–Garcia–Gonzalez-Sanchez–Shparlinski–Trujillo
give, for `|H| = H > p^{1/4}`,

```text
        max_{(a,p)=1} | Sum_{x in H} e_p(ax) |  <=  H^{1 - 31/2880 + o(1)} .
```

`H = n ≈ √p` satisfies `H > p^{1/4}`, so **this is a nontrivial pointwise bound at our subgroup
size**, with `δ = 31/2880 ≈ 0.0108`. Applying the exchange rate would give `n^{3.587}`, beating
`n^{18/5} = n^{3.600}`.

> ### `[BUT]` It applies only on the line `ξ₂ = 0`, which is `p−1` of the `p²` points, and `λ₀` is a
> **max over all `ξ ≠ 0`**. The scaling action `σ_c(ξ) = (cξ₁, c²ξ₂)` never moves a point with
> `ξ₂ ≠ 0` onto that line, so there is no way to transport the bound. **It does not apply.**

### 2.2 Binomial phase — Cochrane–Pinner applies in range, and comes out exactly trivial

Cochrane–Pinner (*Stepanov's method applied to binomial exponential sums*, Q. J. Math. **54**
(2003) 243–255): for `1 ≤ l < k < (1/32)(p−1)^{2/3}`,

```text
        | Sum_{x=1}^{p-1} e_p(a x^k + b x^l) |  <<  max{1, l * Delta^{-1/3}}^{1/4} k^{1/4} p^{3/4} ,
                                                    Delta = (k-l)/(k, l, p-1) .
```

Our case is `k = 2d`, `l = d`, and `(k,l,p−1) = d`, so `Δ = 1` and `max{1, lΔ^{−1/3}} = d`.

**The range condition is satisfied at deployed parameters:** `2d < (p−1)^{2/3}/32` with `d ≈ √p`
needs `p > 64⁶ ≈ 6.9×10^{10}`, and the deployed box is `p ≈ 2^{200}`. So the theorem applies. But

```text
        |P|  =  (1/d) |Sum_x ...|  <<  (1/d) * d^{1/4} (2d)^{1/4} p^{3/4}
                                    =  2^{1/4} p^{3/4} / d^{1/2}
                                    =  2^{1/4} n^{3/2} / n^{1/2}  =  2^{1/4} n ,
```

using `p ≈ n²` and `d ≈ n`.

> ### `[FINDING]` **Cochrane–Pinner is exactly trivial at `n = √p`** — the same `n = √p` coincidence
> as Weil, as Deligne/Katz equidistribution, and as the Jacobi-sum bound on `k₁`. Four independent
> tools, all exactly trivial at the same point. That is now a pattern, not a run of bad luck.

## 3. Verdict, and what it changes

**No nontrivial pointwise bound for our phase at `|μ_n| = √p` was found.** So the `1.2δ` exchange
rate has nothing to consume, and the record is not improved by this route today.

What the check *does* deliver:

1. **The right name for the object.** `Σ_x e_p(ax^d + bx^{2d})` with `d ≈ √p` — a binomial
   exponential sum with very large exponents. Anyone continuing should search that literature
   (Cochrane–Pinner 2003 and 2011; Shparlinski–Wang, *Exponential sums with sparse polynomials*;
   Macourt–Shkredov–Shparlinski on trinomials), not the list-decoding or moment literature.
2. **A concrete near-miss to keep.** The linear case *does* have `δ = 31/2880` at our subgroup size.
   If anyone extends the BGK/sum-product machinery from a linear to a binomial phase over a
   subgroup, the exchange rate converts it immediately: `δ = 31/2880` would give `n^{3.587}`.
   **That is the single most specific open door this corpus has.**
3. **The `n = √p` pattern, now with four witnesses.** Weil, Deligne/Katz, Jacobi sums on `k₁`, and
   Cochrane–Pinner all return exactly the trivial bound at `n = √p`, each for its own reason. The
   parameter shape, not the method, is the obstruction.

| claim | tag |
|---|---|
| `Σ_x e_p(ax^d + bx^{2d}) = d·P(a,b)`: our object is a sparse binomial sum | **[THM]** |
| DGGGST gives `δ = 31/2880` for the **linear** phase at `\|H\| > p^{1/4}` | **[CITED]** |
| …but only on `ξ₂ = 0`, which the scaling action cannot reach | **[THM]** — it does not apply |
| Cochrane–Pinner applies at deployed `p` and returns exactly `2^{1/4}n` — trivial | **[DERIV]** |
| a nontrivial pointwise bound for the binomial phase at `d ≈ √p` | **[NOT FOUND]** |
| extending BGK from linear to binomial phase over a subgroup | **[OPEN]** — worth `n^{3.587}` immediately |

*Sources consulted: [Kowalski, *Exponential sums over small subgroups, revisited*](https://arxiv.org/abs/2401.04756);
[Cochrane–Pinner, *Stepanov's Method Applied to Binomial Exponential Sums*](https://academic.oup.com/qjmath/article/54/3/243/1511923/Stepanovs-Method-Applied-to-Binomial-Exponential);
[New estimates for exponential sums over multiplicative subgroups and intervals](https://arxiv.org/pdf/2003.06165);
[Bounds on exponential sums over small multiplicative subgroups](https://arxiv.org/abs/0705.4573).
The DGGGST constant `31/2880` is taken from a search summary and **has not been verified against the
paper itself** — flagged, because the whole near-miss in §3.2 rests on it.*
