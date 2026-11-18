# The subgroup character sum does not factor through the fold

*2026-11-18. Harness `experiments/o026zzu_equi_charsum.py` (PASS, under a second).*

One identity was proposed for H1. A minor of the key equation, evaluated on `μ_N`, is a character sum on the subgroup. Weil's bound, after the subgroup is completed to `F_p`, is a square root and stops at the Johnson radius `1 − √(1 − δ)`. The domain is a group of exponent a power of 2, a split prime places `μ_N` in `F_p`, and `x ↦ x²` is a surjection `μ_N → μ_{N/2}` with fibres `{x, −x}`. The sum over `μ_N` was to factor through the norm of `Q(ζ_N)/Q(ζ_{N/2})`, or through a Gauss sum of the fibre, into a sum of the same shape over `μ_{N/2}`. Iteration would double the cancellation at each fold, with no equidistribution left as a hypothesis. The key number is 2.

The identity is false at the first fold. H1 does not follow. The prize is not proved.

## 1. The sum

Let `p` be an odd prime, `N` a power of 2 dividing `p − 1`, and `ψ(t) = exp(2πi t / p)`. For a minor `D` write `D(x)` for its image in `F_p` at `x ∈ μ_N`. The sum in question is

```
S(D) = Σ_{x ∈ μ_N} ψ(D(x)).
```

The minor of the singletons `{0}` and `{1}` is `D = X − 1`. Then `D(x) = −1 + x`, the even part is the constant `A = −1`, and the odd part is the constant `B = 1`. The norm form of the quadratic step is `A² − y B² = 1 − y`. In the subfield, `Y = −1`, and the field norm of `X − 1` is the rational integer `2`.

The bound recorded for this shape of sum, prize note §218(d), writes the indicator of `μ_N` as an average of multiplicative characters. Weil's estimate on each complete sum returns `|S| ≤ (deg) √p`. That is the square-root barrier.

`[D]` **The field identity that does factor.** The Hasse–Davenport relation writes a Gauss sum on `F_{q^n}` as a power of a Gauss sum on `F_q`: `τ(χ ∘ Norm) = (−1)^{n−1} τ(χ)^n`. The squared length of the lifted sum is `q^n`, the square root of the size of the field it sums over. The sum runs over the field. On a split prime both points of a fibre `{x, −x}` already lie in `F_p`, so that extension is not the domain of `S(D)`. The relation keeps the square root.

## 2. Grouping by fibres `[P]`

The squaring map has fibres `{s, −s}`. For an arbitrary phase,

```
S = Σ_{y ∈ μ_{N/2}} ( ψ(A(y) + s B(y)) + ψ(A(y) − s B(y)) ),   s² = y.
```

For `D = X − 1` the inner sum is `ψ(−1) (ψ(s) + ψ(−s))`, with squared length `2 + ζ^{2s} + ζ^{−2s}`. `[T]` the decomposition holds, as an equality of elements of `Z[ζ_p]`, at every prime `p ≡ 1 (mod 4)` below 200.

## 3. The two fibres have different lengths `[P]`

Let `i ∈ F_p` satisfy `i² = −1`. The fibre over `y = 1` is `{1, −1}`, with values `0` and `−2`, squared length `2 + ζ² + ζ^{−2}`. The fibre over `y = −1` is `{i, −i}`, with values `i − 1` and `−i − 1`, squared length `2 + ζ^{2i} + ζ^{−2i}`.

If `ζ^a + ζ^{−a} = ζ^b + ζ^{−b}`, then `ζ^a` is a root of `(X − ζ^b)(X − ζ^{−b})`, so `a ≡ ±b (mod p)`. The two squared lengths are equal if and only if `2 ≡ ±2i (mod p)`, hence `i ≡ ±1 (mod p)`. Either congruence squares to `1 ≡ −1`. For an odd prime the lengths differ.

At `p = 5` one has `i = 2`. Write `η = ζ + ζ⁴` and `η₂ = ζ² + ζ³`. Then `η + η₂ = −1`, and `(ζ + ζ⁴)² = 2 + η₂ = 1 − η`, so `(1 + 2η)² = 1 + 4η + 4(1 − η) = 5`. The canonical forms of the two squared lengths are `2 + ζ² + ζ³ = 1 − η` and `1 − ζ² − ζ³ = 2 + η`. With `√5` the root `1 + 2η`, these are `(3 − √5)/2` and `(3 + √5)/2`.

`[X]` **No Gauss sum of the fibre.** A factor `τ · ψ(Φ(y))` with `τ` independent of `y` has the same squared length on every fibre. The two fibres of this minor do not. `[T]` the canonical elements differ at all 21 split primes below 200.

## 4. The sum is not a Gauss multiple of any sum of the same shape on `μ_2` `[P]`

At `p = 5` the set `μ_4` is `F_5^×`, the values of `x − 1` are `{0, 1, 2, 3}`, and

```
S = −ζ⁴,    |S|² = 1.
```

A sum of the same shape on `μ_2 = {1, −1}` is `L = Σ_y ψ(α + β y)`. Its squared length is `4` when `β = 0`, and one of `(3 ± √5)/2` otherwise. The three ratios `|S|² / |L|²` are

```
1/4,    (3 + √5)/2,    (3 − √5)/2.
```

A quadratic Gauss sum has squared length `5`, a constant fibre factor `√2` has squared length `2`, and a root of unity has squared length `1`. The ratio `1/4` equals none of these. Each equation `(3 ± √5)/2 ∈ {1, 2, 5}` rearranges to `√5 ∈ {−7, −1, 1, 7}`, and none of those squares is `5`.

The norm form `1 − y` is one of these twenty-five phases. Its squared length is `(3 − √5)/2`, and the ratio against `|S|²` is `(3 + √5)/2`. The field norm `2`, summed on `μ_2`, is the constant phase `2ψ(2)`. The unique scalar taking it to `S` is

```
S / (2ψ(2)) = −ζ² / 2,
```

of squared length `1/4`. The ring of integers of `Q(ζ_5)` is `Z[ζ_5]`, and the coefficient of `ζ²` in `−ζ²/2` is `1/2`, so this scalar is not an algebraic integer and is not a Gauss sum.

`[T]` At `p = 13`, where `μ_4` is a proper subgroup of `F_13^×`, the squared length of `S` is not a rational number, while `|2ψ(2)|² = 4`. The factor against the constant norm then has squared length outside `Q`.

## 5. The quadratic character on the lower subgroup `[P]`

Let `N ≥ 4` be a power of 2 dividing `p − 1`. Every `x ∈ μ_{N/2}` has order dividing `N/2`. Since `N/2` divides `(p − 1)/2`, one has `x^{(p−1)/2} = 1`. The Legendre symbol is identically `1` on `μ_{N/2}`. Reading the quadratic Gauss sum of `F_p` on the lower domain contributes the constant `1`, with no character of the fibre. `[T]` checked for `N ∈ {4, 8, 16}` at every eligible prime below 200.

`[T]` The same minor with the Legendre symbol in place of `ψ`. At `p = 5`,

```
Σ_{x ∈ μ_4} ((x − 1)/5) = −1,    Σ_{y ∈ μ_2} ((1 − y)/5) = −1,    2·(2/5) = −2.
```

The factor in `−1 = τ·(−1)` is `τ = 1`. The quadratic Gauss sum at `5` is `√5`. At `p = 17` the two sums are `−1` and `+1`.

## 6. H1 does not follow

`[X]` The factorization fails for `N = 4` and the minor `X − 1`, at the smallest split prime `p = 5`. There is nothing to iterate, and the cancellation does not double. H1, the uniform bound `K p^{−j}` on the proportion of split primes or of pencils for which a configuration that is nonsingular in characteristic 0 becomes singular of slack `−j`, is not a consequence of this identity. Equidistribution remains a hypothesis. The prize is not proved.

## 7. The product of the two fibre lengths

A single Gauss factor does not come out of the fibre sum. The remaining identity was the product of the squared lengths. For `D = X − 1`, write `F_+` and `F_-` for the sums on the fibres `{1, −1}` and `{i, −i}`. The proposal is

```
|F_+|² · |F_-|² = |S|²,
```

first for this minor, and then for every monomial minor `X^a − X^b`. Equality would mean that the fold multiplies lengths and preserves the Weil square root, rather than doubling the cancellation.

`[T]` **The check at `p = 5`.** The squared lengths are `(3 − √5)/2` and `(3 + √5)/2`. Their product is `1`, and `|S|² = 1`.

`[X]` **The same minor at `p = 13`.** Here `i = 5`, since `5² = 25 ≡ −1`. The values of `x − 1` are `0, 11` on `{1, −1}` and `4, 7` on `{5, 8}`.

```
|F_+|² = 2 + ζ² + ζ¹¹,    |F_-|² = 2 + ζ³ + ζ¹⁰.
```

Their product, reduced by `1 + ζ + … + ζ¹² = 0`, has canonical coefficients

```
(3, 0, 1, 1, −1, 0, −1, −1, 0, −1, 1, 1, 0).
```

The sum is `S = 1 + ζ¹¹ + ζ⁴ + ζ⁷`, and `|S|² = S · S̄` has canonical coefficients

```
(4, 0, 1, 1, 2, 0, 2, 2, 0, 2, 1, 1, 0).
```

The coefficient of `ζ⁴` is `−1` in the product and `2` in `|S|²`. The two elements of `Z[ζ_13]` are distinct, so the product of the fibre lengths is not `|S|²`.

The expansion is the check. For the product, `(2 + ζ² + ζ¹¹)(2 + ζ³ + ζ¹⁰)` contributes one `ζ¹²`, and clearing that term subtracts `1` from every coefficient of `1, ζ, …, ζ¹¹`, which produces the `−1` on `ζ⁴`. For `|S|²`, the sixteen products of `{1, ζ¹¹, ζ⁴, ζ⁷}` with `{1, ζ², ζ⁶, ζ⁹}` include `ζ⁴` twice and no `ζ¹²`.

This is the minor `X − 1` itself. The identity stops here, before any other monomial.

`[X]` **Johnson.** The product of the fibre lengths is not the squared length of the sum, so the fold does not preserve the Weil square root and does not double the cancellation. Johnson remains the square-root barrier. H1 stays a hypothesis. Equidistribution is not an input and is not a conclusion. The prize is not proved.

## 8. The phase of the two fibre sums

The lengths at `p = 5` are squares, `((√5 − 1)/2)²` and `((√5 + 1)/2)²`, and those square roots differ by `1`. That is a statement about the absolute values. The sums themselves carry a phase.

`[P]` **One common phase.** Let `i ∈ F_p` satisfy `i² = −1`, and write `ζ = exp(2πi / p)`, so that `ψ(t) = ζ^t`. The values of `x − 1` are `0, −2` on `{1, −1}` and `i − 1, −i − 1` on `{i, −i}`. Therefore

```
F_+ = 1 + ζ^{−2} = ζ^{−1} (ζ + ζ^{−1}),
F_- = ζ^{i − 1} + ζ^{−i − 1} = ζ^{−1} (ζ^i + ζ^{−i}).
```

The two factors `ζ + ζ^{−1} = 2 cos(2π/p)` and `ζ^i + ζ^{−i} = 2 cos(2π i / p)` lie in the real subfield. The fibre sums are those real numbers times the common phase `ζ^{−1}`. For `p > 2` that phase is not real, so neither fibre sum is real. Their Hermitian product is the product of the real factors,

```
F_+ · F̄_- = (ζ + ζ^{−1})(ζ^i + ζ^{−i}),
```

which is fixed by conjugation. The relative phase is `0` or `π`, according to the sign of this product in the embedding `ψ`. In that embedding `S = ζ^{−1}(A + B)` with `A, B` the two real factors, so `|S| = |A + B|`.

`[P]` **The sign.** For `p ≥ 5` one has `0 < 1/p < 1/4`, so `A = 2 cos(2π/p) > 0`. Take the root with `0 < i < p/2`. Then `2π i / p` lies in `(0, π)`, and `B = 2 cos(2π i / p)` is negative if and only if `π/2 < 2π i / p`, that is `i > p/4`. When `B < 0` the factors are opposite, `|S| = ||F_+| − |F_-||`, and the cross term in `|S|²` is `−2 |F_+| |F_-|`. When `B > 0` the factors have the same sign and `|S| = |F_+| + |F_-|`.

`[P]` **At `p = 5` the factors are opposite.** Here `i = 2 > 5/4`. As in §3, `ζ + ζ⁴ = (√5 − 1)/2` and `ζ² + ζ³ = (−√5 − 1)/2`. The sums are

```
F_+ = 1 + ζ³,    F_- = ζ + ζ²,
```

with canonical coefficients `(1, 0, 0, 1, 0)` and `(0, 1, 1, 0, 0)`. The product of the real factors is `−1`, so `F_+ · F̄_- = −1 = −|F_+| |F_-|`. Hence `|S| = ||F_+| − |F_-|| = 1`, and the cross term is `−2 |F_+| |F_-|`.

`[T]` **At `p = 13` the same phase is opposite.** Here `i = 5` and `4 · 5 = 20 > 13`, so `5 > 13/4`. The sums are

```
F_+ = 1 + ζ¹¹,    F_- = ζ⁴ + ζ⁷,
```

with canonical coefficients `(1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0)` and `(0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0)`. Neither equals its conjugate: `1 + ζ¹¹` is conjugate to `1 + ζ²`, and `ζ⁴ + ζ⁷` is conjugate to `ζ⁶ + ζ⁹`. The Hermitian product is `ζ⁴ + ζ⁶ + ζ⁷ + ζ⁹`, canonical coefficients `(0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0)`. Its sign in `ψ` is the sign of `B`, which is negative, so the factors are opposite, `|S| = ||F_+| − |F_-||`, and the cross term is `−2 |F_+| |F_-|`. That is cancellation between the two fibres, at this prime.

`[X]` **The opposite sign is not independent of `p`.** At `p = 17` one has `i = 4` and `4 · 4 = 16 < 17`, so `4 < 17/4`. Both cosines are positive in `ψ`. The fibre sums are positive real multiples of the same `ζ^{−1}`, and `|S| = |F_+| + |F_-|`. The cross term is `+2 |F_+| |F_-|`.

`|S| = |2 cos(2π/p) + 2 cos(2π i / p)| ≤ 4` for every split prime. This is the trivial bound on four terms of absolute value `1`. It equals the difference of the lengths only for those primes with `i > p/4`. It is not a bound on the sums that enter H1. H1 stays open. Equidistribution is not an input. Johnson is not improved. The prize is not proved.

## 9. The trace recurrence

The product of the fibre lengths is the norm of the quadratic step, and it failed. The trace is the double-angle formula. For `η = ζ + ζ^{−1}`,

```
η² − 2 = ζ² + ζ^{−2}.
```

`[P]` Expanding the square gives `ζ² + 2 + ζ^{−2} − 2`. Iterating the map `T(x) = x² − 2` gives `T^k(η) = ζ^{2^k} + ζ^{−2^k}`. Each Galois conjugate is `2 cos(2π a 2^k / p)` for `a` coprime to `p`, so the house of every iterate is at most `2`. The identity does not depend on the sign of either cosine. `[T]` It holds in `Z[ζ_p]` at `p = 3`, `p = 5`, and `p = 17`.

`[X]` **The sum over `μ_{2^n}` is not an iterate.** Write `S_n = Σ_{x ∈ μ_{2^n}} ψ(x − 1) = ζ^{−1} Σ_{x ∈ μ_{2^n}} ζ^x`, for `2^n | (p − 1)`. A polynomial in `η` is fixed by `ζ ↦ ζ^{−1}`. For `n = 1`,

```
S_1 = 1 + ζ^{−2}.
```

Its conjugate is `1 + ζ²`. These are equal only if `ζ⁴ = 1`, so only for `p = 2`. For every odd prime, `S_1` is not a polynomial in `η`.

The smallest case is `p = 3`, `n = 1`. Here `μ_2 = {1, 2}`, the sum is `1 + ζ`, and `η = ζ + ζ² = −1`. The map fixes `−1`, so the orbit is `{−1}`. The canonical form of the sum is `(1, 1, 0)`, and the canonical form of `−1` is `(−1, 0, 0)`.

The named checks fail in the same way. At `p = 5`, `n = 1`, the sum is `1 + ζ³`, canonical coefficients `(1, 0, 0, 1, 0)`. The orbit is `η = (√5 − 1)/2` and `η² − 2 = (−√5 − 1)/2`. At `p = 17`, `n = 1`, the sum is `1 + ζ^{15}` and the orbit has four elements, none equal to the sum.

The same rejection covers the Gauss period `Σ_{x ∈ μ_{2^n}} ζ^x`, which is real and therefore does lie in `Z[η]`. For `n = 1` it equals `η`. For `n = 2` the smallest prime is `p = 5`, where `μ_4 = F_5^×` and the period is `−1`. Neither iterate equals `−1`: `(√5 − 1)/2 + (−√5 − 1)/2 = −1` is the sum of the two iterates, not a value of the iteration. The character sum at this pair is `−ζ⁴`, canonical coefficients `(1, 1, 1, 1, 0)`, also outside the orbit.

The house bound applies to `T^k(η)` and not to `S_n`. It is not a bound on the sums in the key equation, and it is not known to lie under the Johnson square root. H1 stays open. Equidistribution is not an input. The prize is not proved.

## 10. Close

`[D]` The period `T^k(η) = ζ^{2^k} + ζ^{−2^k}` is the trace along the doubling orbit. The sum coming from a minor of the key equation is that period read after the character has been replaced by `ψ` translated by `−1`. Multiplication by a root of unity preserves the house, so every such shift of `T^k(η)` still has house at most `2`. The trace bound does not estimate this character sum for the prize. The argument that is used is the linearity of the key equation, `(A_e + A_o) + z (B_e + B_o) = 0`, which has one root unless both coefficients vanish, and the count of roots does not depend on the size of either coefficient. A Weil estimate of a character sum would enter only in a probabilistic count of those coefficients, which the linear argument does not make. H1 therefore reduces to the common vanishing of the two coefficients, which is checked elsewhere, and not to a bound on character sums. The prize is not proved.
