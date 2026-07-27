# Bounding the number of shapes at one syndrome is **strictly harder** than the target — and stratify-and-union provably cannot produce an inequality

*2026-07-27. I proposed "bound the number of distinct shapes realised at a single syndrome" as the
statement that would turn the shape cap into an inequality. **It is the wrong direction.** `T(z)`
exceeds `N(z)` by the full combinatorial factor, so bounding it is harder than the target and yields a
weaker conclusion. The measurement also exposes a scope error in my own theorem from one message
earlier, and `(C3)` turns out to be doing work for a **third** distinct reason.*

---

## 1. `[THM — the stratification cannot win]`

Let each `m`-subset `S` over a syndrome `z` be assigned a non-empty set `Σ(S)` of strata, with
`|Σ(S)| ⩾ D` for every `S`, and suppose each stratum carries at most `c` subsets over `z` (the cap).
Count incidences `I = Σ_S |Σ(S)| = Σ_σ mult(σ)`:

```text
      D · N(z)   ⩽   I   ⩽   c · T(z)          ⟹        T(z)  ⩾  (D/c) · N(z) .
```

> ### The number of **realised** strata exceeds `N(z)` by the factor `D/c`. Any bound obtained by
> union-bounding over realised strata is lossy by exactly that factor — even if one could restrict to
> the non-empty strata for free.

For the shape stratification, `D` = the number of distinct shapes per subset
(`⩽ C(m,w−1)(m−w+1)`, `= m(m−1)` at `w = 2`) and `c = w`, so

```text
      T(z) / N(z)   ⩾   C(m, w−1)(m−w+1) / w .
```

`[MEASURED — `w = 2`, block-free, extremal syndrome]`

| `n` | `m` | `max N` | `T` at that `z` | **`T/N`** | `m(m−1)` | bound `m(m−1)/2` |
|---|---|---|---|---|---|---|
| 16 | 4 | 2 | 21 | **10.5** | 12 | 6 ✓ |
| 16 | 5 | 2 | 36 | **18.0** | 20 | 10 ✓ |
| 16 | 6 | 3 | 75 | **25.0** | 30 | 15 ✓ |
| 16 | 7 | 3 | 126 | **42.0** | 42 | 21 ✓ |
| 20 | 4 | 1 | 9 | **9.0** | 12 | 6 ✓ |
| 20 | 6 | 3 | 85 | **28.3** | 30 | 15 ✓ |
| 20 | 7 | 4 | 168 | **42.0** | 42 | 21 ✓ |

`T/N` sits just below `m(m−1)` throughout.

**Corollary (the only escape, and it is empty).** To make `D = 1` one needs a **canonical form** —
one designated realisation per subset. Then `T ⩽ N` and `N ⩽ cT` give `N ⩽ cN`: the statement
"`T ⩽ poly`" becomes **exactly** the target "`N ⩽ poly`", with no gain at all.

> ### So the shape stratification — and any stratification of this shape — can only *re-express* the
> target. It provably cannot produce an inequality. This prices out the line of work of the last
> several rounds.

---

## 2. `[THE ONE ANOMALOUS ROW, and it is a correction to my own theorem]`

`n = 20`, `m = 5` gave `T/N = 1.0` — `N = 4`, `T = 4`, apparently beating the bound. Diagnosed:

```text
      z = (0,0) ,   the four subsets are the four  μ₅-cosets  of  μ₂₀ ,
      all BLOCK-FREE,  all with  D₂ = R₁² + R₂ = 0 ,  and 4 subsets share one shape (cap w = 2).
```

The cap is not violated — it simply **does not apply**, because these shapes are degenerate. But that
exposes an error of scope in `the_shape_cap_at_growing_w.md` §2, where I wrote that the cap "needs no
hypothesis of its own; it is compatible with `(R★)` by construction".

> ### `[CORRECTION]` That is true at `n = 2^v`, and **false in general.**
> A subgroup coset `μ_d` with `d > w` is core-invisible (`p_k = 0` for `k < d`), hence degenerate.
> At `n = 2^v` every such `d` is a power of two with `d ⩾ d₀`, so `μ_d ⊇ μ_{d₀}` and the coset
> **contains a block** — block-freeness removes it. When `n` has an odd factor `q > w`, the
> `μ_q`-cosets are core-invisible and **block-free**, and the cap fails on them. `n = 20`, `q = 5`
> is exactly that.

---

## 3. `[(C3) IS NOW DOING WORK FOR A THIRD DISTINCT REASON]`

| # | mechanism | what `3 ∤ n` / `n = 2^v` buys |
|---|---|---|
| 1 | ratio cap at `m = 3` degenerates when `1 + r + r² = 0` | `r` of order 3 needs `3 ∣ n`; at `(0,0)` it gives `h = n/3` |
| 2 | the order-4 (quadrature) mechanism | available precisely because `4 ∣ 2^v`; the order-6 one is unavailable since `6 ∤ 2^v` |
| 3 | **subgroup-coset degeneracies of the shape cap** | at `n = 2^v` every `μ_d`, `d > w`, contains a block; at general `n` odd-order cosets are block-free and break the cap |

Three independent appearances, none of them cosmetic. This is the clearest case in the corpus that
`n = 2^v` is load-bearing rather than a convenience.

---

## 4. What is left standing

- **The cap theorem itself** (`deg C_w = w`, independent of `m`) — unaffected, and verified as
  polynomial identities for `w = 2…7`.
- **The degeneracy characterisation** (`D_w(R) = 0 ⟺` the shape extends to a core-invisible set) —
  unaffected; the `μ₅`-coset case *confirms* it, since `μ₅` is core-invisible.
- **What dies**: the hope of extracting an inequality from the shape stratification, by any route
  through the count of realised strata.

`[WHAT I WOULD DO INSTEAD]` §1 says every stratification pays `D/c`. So a bound must come from
something that is **not** a union over a stratification — which is precisely the corpus's own
diagnosis (`HANDOFF_2026-07-21.md` §3: inequalities come from interpolation, degree/root-counting,
positivity, or an external algebraic relation, *all exhausted*). This note adds a fifth exhausted
route: **stratify-and-cap**, now with the exact loss factor `C(m,w−1)(m−w+1)/w`.

---

## 5. Status

| item | tag |
|---|---|
| **`T(z) ⩾ (D/c)·N(z)` for any stratification with cap `c` and `D` strata per subset** | **[THM]** |
| for shapes: `T/N ⩾ C(m,w−1)(m−w+1)/w`; measured `T/N = 9 … 42` vs `m(m−1) = 12 … 42` | **[THM + MEASURED]** |
| ⟹ **bounding `T` is strictly harder than the target and gives a weaker conclusion** | **[DERIV — the route is dead]** |
| canonical form (`D = 1`) makes the statement **exactly** the target — no gain | **[DERIV]** |
| ⟹ **stratify-and-cap provably cannot produce an inequality**; loss factor is explicit | **[DERIV — a fifth exhausted route]** |
| `[CORRECTS MY OWN §2]` the cap **does** need a hypothesis: block-freeness suffices only at `n = 2^v` | **[CORRECTION]** |
| at `n = 20` the four `μ₅`-cosets are core-invisible, **block-free**, degenerate, and break the cap | **[MEASURED — the witness]** |
| **`(C3)` is load-bearing for a third distinct reason** (subgroup-coset degeneracies) | **[DERIV]** |
| the cap theorem and the degeneracy characterisation are unaffected | **[STANDS]** |
