# THE PRIZE — ROUND 92: the allowance table, an exact measurement at the prize's own parameters, and where the risk actually sits
**2026-08-16.** R91 reduced everything to `max_λ Σ_b C(h−b,(s−b)/2)·T_b(λ) < 2^{127}` at
`h=128, s=130`. This round asks, per `b`, *how much concentration is tolerated*, measures the
answer exactly where it can, and locates the binding row. Script
`experiments/prize_round92_allowance_20260816.py`.

> **A. THE BINDING ROW IS `b = 64`, NOT `b = 2`.** Defining the allowance
> `A_b := 2^{127}/C(128−b,(130−b)/2)` and the margin `A_b / E[T_b]`:
>
> | `b` | `log₂ A_b` | `log₂ E[T_b]` | **margin** |
> |---|---|---|---|
> | 0 (crystal) | 2.85 | −255.00 | 2^{257.9} |
> | 2 | 4.84 | −240.01 | 2^{244.9} |
> | **64** | **66.38** | **−66.83** | **2^{133.2}** ← tightest |
> | 126 | 127.00 | −116.01 | 2^{243.0} |
>
> **B. AND `b = 2` IS EXACTLY MEASURABLE AT `n = 256`, `p ≈ 2^{255}` — the prize's own
> parameters.** All `4·C(128,2) = 32,512` values `±α^i ± α^j` are **distinct**, at every field
> size from `2^{32}` to `2^{255}`:
>
> > **`max_λ T_2(λ) = 1`** against an allowance of `28.6`.
>
> **C. AND THAT CERTIFIES THE LATTICE.** A weight-`2b` ternary vector *is* a collision of two
> `T_b` values, so distinctness at weight `≤ 3` gives: **`L_p` contains no nonzero ternary vector
> of weight `≤ 6` at `n=256, p≈2^{255}`** (measured over all `2,763,776` weight-`≤3` values),
> hence **`T_b ≡ 1` exactly for `b ≤ 3`.**
>
> **D. BUT THIS COVERS THE LOOSEST ROWS.** `b ≤ 3` are the rows with `2^{245}` of margin. The
> binding row `b = 64` has `C(128,64)2^{64} = 2^{188.2}` ternary vectors and is unenumerable. **The
> measurement is exact and at the right parameters, and it is not where the risk is.**

---

## 1. The allowance

`A_b = 2^{127}/C(128−b,(130−b)/2)` is how large `T_b(λ)` may be before that term alone reaches the
attack threshold. Only even `b` contributes (`s−b` must be even).

| `b` | `C(h−b,(s−b)/2)` | allowance `A_b` | trivial ceiling `C(h,b)2^b` | uniform average |
|---|---|---|---|---|
| 0 | `2^{124.15}` | `2^{2.85}` | `2^{0}` | `2^{−255}` |
| 2 | `2^{122.16}` | `2^{4.84}` | `2^{14.99}` | `2^{−240.0}` |
| 4 | `2^{120.17}` | `2^{6.83}` | `2^{27.35}` | `2^{−227.7}` |
| 8 | `2^{116.19}` | `2^{10.81}` | `2^{48.38}` | `2^{−206.6}` |
| 32 | `2^{92.35}` | `2^{34.65}` | `2^{132.22}` | `2^{−122.8}` |
| 64 | `2^{60.62}` | `2^{66.38}` | `2^{188.17}` | `2^{−66.8}` |

The allowance grows with `b` and so does the population, so the honest diagnostic is the **margin**
`A_b/E[T_b]`, minimised at **`b = 64`: `2^{133.2}`**. The `b=0` and `b=2` rows carry `2^{258}` and
`2^{245}`. So an adversary who wants the rung must concentrate the *middle* of the ternary
spectrum, not its short vectors.

## 2. `b = 2`, exactly, at the prize's parameters

A `b=2` ternary vector has value `±α^i ± α^j`, so there are only `32,512` — computable at any field
size. And it has a clean algebraic meaning:

`α^i + α^j = λ ⟺ α^i(1+α^{j−i}) = λ ⟺ α^i = λ/(1+α^t)`, so

> **`T_2(λ) = #{y ∈ μ_n : (1+y)^n = λ^n}`** — an `H ∩ (H+1)`-type count.

| `p` | `#values` | `distinct` | `max_λ T_2` |
|---|---|---|---|
| `≈2^{32}` | 32,512 | **32,512** | **1** |
| `≈2^{64}` | 32,512 | **32,512** | **1** |
| `≈2^{128}` | 32,512 | **32,512** | **1** |
| `≈2^{200}` | 32,512 | **32,512** | **1** |
| **`≈2^{255}`** | 32,512 | **32,512** | **1** |

**Every value distinct, at five field sizes spanning `2^{223}`.**

> **And here is the calibration that matters.** The best available theorem for this exact quantity
> is the Heath-Brown–Konyagin/Stepanov bound `|H ∩ (H+1)| ≪ n^{2/3} = 40.3`. The allowance is
> `28.6`. **So even at the one row where a theorem exists, the literature falls short by a factor
> 1.4 — while the truth is 1.** The gap between provable and true is a factor 40 in the most
> favourable case in the whole table.

## 3. The lattice certificate that follows

A nonzero ternary vector of weight `2b` in `L_p` is exactly a collision between two `T_b` values
with disjoint support. Storing every value of weight `≤ 3` (`2,763,776` of them, all distinct) and
looking for `v` with `−v` present on a disjoint support:

> **0 nonzero ternary vectors of weight `≤ 6` in `L_p`, at `n = 256`, `p ≈ 2^{255}`.**
> Hence `T_1 = T_2 = T_3 ≡ 1` **exactly**, at the prize's own parameters.

This is the first statement in the programme that is both *exact* and *at the deployed `n` and
`|𝔽|`* — everything previous extrapolated from `n ≤ 64`. Its scope is `b ≤ 3`.

## 4. What it is worth, stated honestly

The expected number of ternary vectors of weight `≤ 6` is `Σ_{w≤6}C(128,w)2^w/p ≈ 2^{−216.7}`.
**So the measurement confirms something that was expected with probability `1 − 2^{−216.7}`.** It
is a genuine check — the certificate could have failed, and an exceptional prime would have shown
up here first — but it is not surprising, and it does not touch `b ≈ 64`, where `2^{188.2}` vectors
live and the margin is `2^{133.2}`.

**Net:** the tightest row has `2^{133}` of margin under the uniform model, the loosest rows are now
verified exactly at the prize's parameters, and no row is verified where the margin is smallest.

## 5. Fences

The allowance table assumes the `q=1` rung at resolution 256 with `r=130`, carrying R83 §4's
one-index ambiguity; at `r=129` the numbers shift by `≈0.03` bits. `E[T_b]` is the **uniform**
expectation — it is a model, and the whole open problem is whether the truth follows it, so the
"margin" column must not be read as a bound. §2's measurement is exact and exhaustive over the
`b=2` vectors; §3's over weight `≤ 3` — both at a *single* prime per field size, chosen as the
least prime `≡ 1 mod 256` above the target, not a random one. §2's Heath-Brown–Konyagin comparison
uses the bound's *scale* `n^{2/3}`, not a version with explicit constants, so "short by a factor
1.4" is indicative, not a proved inequality. §3's `b ≤ 3` conclusion uses only even `b` in the
downstream sum, so its operative content is `T_2 ≡ 1`. **No row with `b ≥ 4` is verified, the
binding row is untouched, and the prize is not proved.**
