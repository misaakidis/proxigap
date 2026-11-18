# The degree of the Hankel scroll, against lines on the split locus

Working note for one route. No scoreboard row. The files of the scroll picture, the
norm descent, and the handoff are untouched.
**Status: the prize is not proved.** Harnesses:
`experiments/o026zzn_scroll_degree.py` and
`experiments/o026zzaa_directrix_mobius.py` (both PASS, under a second).
Tags follow `AGENTS.md`. Section 7 is the count on a line contained in the
scroll. The three-point line of §4 is the test of that count.

The route was: the bad challenges are a line meeting the Hankel scroll, a scroll of
codimension `c − 1` and degree `c` meets a line in `c` points unless the line lies in
a ruling, and on `μ_N` the only lines that meet the split locus in more points than
this degree are the rulings pulled back from a sector quotient (§42, §50 of the scroll
note). Equidistribution modulo `p` is not used. The identity `D = u · Norm(D_0, D_1)`
is not used.

## 1. A line meets the scroll in at most two points `[P]` / `[X]`

`[P]` **The minor bound.** Let `M(Λ)` be a `c × 2` matrix whose entries are linear
forms on the locator space `P^t`, and let `Σ = {Λ : rank M(Λ) ≤ 1}`. Each `2 × 2`
minor is a homogeneous quadratic form. On a line, with homogeneous coordinate
`[s : u]`, the minor restricts to a homogeneous polynomial of degree at most `2`.
If the line is not contained in `Σ`, some minor is not the zero polynomial on the
line, and that polynomial has at most two roots. The line meets `Σ` in at most two
points.

The same bound holds for a Hankel scroll: the entries of `Λ ⋆ a` and `Λ ⋆ b` are
linear in the coefficients of `Λ`, so the minors are again quadratic. The bound does
not use the evaluation set, the characteristic, or the value of `c`.

`[P]` **The degree is the complementary count.** The Segre variety
`P^1 × P^{c−1} ⊂ P^{2c−1}` of rank-`1` matrices of size `2 × c` has codimension
`c − 1`. Its degree is `c`. For `c = 3` the ambient space is `P^5` and a complementary
linear space is a plane. The plane
`a = (x, y, z)`, `b = (y, z, x)` cuts the Segre in the three points where
`y^2 = xz`, `x^2 = yz`, `z^2 = xy`. The chart `z = 0` is empty. In the chart `z = 1`
the system is `x = y^2` and `y^3 = 1`. Three reduced points, so the degree is `3`.

`[X]` **"A scroll of degree `c` meets a line in `c` points."** A line is a
complementary linear space only when `c − 1 = 1`, that is `c = 2`. For `c = 3` the
secant through the rank-`1` matrices `E_{00}` and `E_{11}` is
```
(1 − λ) E_{00} + λ E_{11} = \begin{pmatrix} 1−λ & 0 & 0 \\ 0 & λ & 0 \end{pmatrix}.
```
The only nonzero minor is `λ(1 − λ)`. The line meets the Segre in the two points
`λ = 0` and `λ = 1`, and in no third point. The two points lie on neither ruling:
their `P^1`-coordinates are `[1:0]` and `[0:1]`, and their `P^2`-coordinates are
`[1:0:0]` and `[0:1:0]`.

The same number `2`, on a Hankel scroll of excess `3`: syndromes
`a = (−2,−2,−2,−2,−2)` and `b = (−2,−2,−2,−1,−2)`, line `Λ = 1 + sX` in the
locator plane of degree `2`. The three minors restrict to `0`, `−2s(s+1)`,
`−2s(s+1)`. The roots are `s = 0` and `s = −1`. The minors are not all zero, so the
line is not contained in the scroll.

## 2. A line contained in the scroll carries a Möbius coordinate `[P]`

Parametrize the line by `Λ(s) = F + s E`. The two columns `C_a(s)` and `C_b(s)` are
affine-linear in `s`. If the line lies in `Σ`, they are parallel for every `s`. Take
a linear form `φ` on the column space with `φ(C_b)` not identically zero. Then
```
z(s) = − φ(C_a(s)) / φ(C_b(s))
```
is a ratio of two polynomials of degree at most `1`. Either `z` is constant, and the
line lies in the single ruling `K_z`, or `z` is a Möbius isomorphism of the line with
the challenge line. In the second case distinct points of the line lie in distinct
rulings. The line meets every ruling it meets in one point. It is a directrix of the
scroll, not a line of a ruling.

A directrix contained in `Σ` is invisible to the degree. The intersection cycle is
the whole line.

## 3. The sector line is a directrix `[P]` / `[T]`

`[P]` Let `Λ = A + B X^m` and let the syndrome `s` be supported on the indices
congruent to `r` modulo `m`. Then
```
(Λ ⋆ s)_j = A s_j + B s_{j+m},
```
which vanishes unless `j ≡ r \pmod m`. A window of `m` consecutive indices contains
one such `j`. For excess `c = m` the star product has a single coordinate, the two
columns are parallel for every `(A : B)`, and the line `span{1, X^m}` lies in `Σ`.
The challenge on that line is the ratio of two linear forms in `(A : B)`.

The split points on the line are `X^m − η` for `η ∈ μ_{N/m}`, one locator for each
coset of `μ_m`. There are `N/m` of them. For a nondegenerate sector pencil of
quotient excess `1` and `t' = 1`, §42 of the scroll note says the challenge is a
Möbius function of the coset and the `N/m` values are distinct. The line is then a
directrix: `N/m` rulings, one split point on each.

`[T]` The smallest case `N = 8`, `m = 2`, `c = 2`. The four locators are
`X^2 − 1`, `X^2 − ζ^2`, `X^2 + 1`, `X^2 − ζ^6`. For the odd syndromes
`a = (0, 1, 0, 4)` and `b = (0, 3, 0, 1)`, row `j = 0` of the star product is
identically zero, the single minor vanishes for every `(A, B)`, and the four ratios
are distinct in `Z[ζ_8]`. On a general locator `λ_0 + λ_1 X + λ_2 X^2` the one
minor is `−11 λ_1 λ_2`, so `Σ` is the pair of lines `λ_1 = 0` and `λ_2 = 0`. The
fold line is the component `λ_1 = 0`, and the challenge is nonconstant along it.
Four challenges on a scroll of degree `2`.

## 4. Lines on the split locus that exceed two points `[P]` / `[T]` / `[X]`

The split locus `𝔏` is the set of locators `∏_{α ∈ T}(X − α)` of the `t`-subsets of
`μ_N`, read in `P^t`. This section takes `t = 2`, so the ambient space is `P^2` and
a line is a hyperplane.

`[P]` **Three constructions.** Each line below contains only the points named.
- *Evaluation.* For fixed `α ∈ μ_N` and varying `β ≠ α`,
  `(X − α)(X − β) = (X − α)X − β(X − α)` lies in `span{(X − α)X, X − α}`. Every
  polynomial on the line is divisible by `X − α`, so every split point on it is a
  pair through `α`. There are `N − 1` such pairs.
- *Fold.* `X^2 − η` for `η ∈ μ_{N/2}` lies in `span{1, X^2}`. A polynomial on this
  line is a scalar times `X^2 − η`, and it splits into two distinct points of `μ_N`
  precisely for `η ∈ μ_{N/2}`: the `N/2` antipodal pairs. This is the directrix of
  §3 at `m = 2`.
- *Mirror.* For fixed `δ ∈ μ_N`,
  `(X − α)(X − δ/α) = X^2 − (α + δ α^{−1})X + δ` lies in `span{X^2 + δ, X}`. Every
  split polynomial on the line has constant term / leading term equal to `δ`, so
  its roots multiply to `δ`. The involution `α ↦ δ/α` has two fixed points when
  `δ` is a square in `μ_N` and none otherwise. Since `N` is a power of `2`, the
  squares are the unique subgroup of index `2`, so there are `N/2` squares, and
  the line contains `(N − 2)/2` or `N/2` points of `𝔏` according as `δ` is or is
  not a square.

`[X]` **Minimal counterexample to the classification.** `N = 4`, `t = 2`, the
evaluation line through the point `1`. Exponents are written in `Z/4Z`. In `Z[i]`
the coefficient rows of `(X − 1)(X − i)`, `X^2 − 1` and `(X − 1)(X + i)` have
determinant `0`. Against the first two rows, the other three pair-locators have
determinants `−4`, `−2 − 2i` and `−4i`. The line contains exactly the exponent pairs
`(0,1)`, `(0,2)`, `(0,3)`. Three points is more than the two points of §1.

This line is not a pullback from a sector quotient. The only `m > 1` dividing both
`N = 4` and `t = 2` is `m = 2`. The pullback `span{1, X^2}` contains the two
antipodal pairs `(0,2)` and `(1,3)`, and no third pair. §42 and §50 produce the
cosets of `μ_m` and the challenge polynomial of that full set. The three pairs
through one point are not those cosets.

Below this there is no counterexample of the same shape: for `t = 1` the locator
space is `P^1`.

`[X]` **The same excess outside the three constructions.** `N = 8`, the pairs
`(0,1)`, `(2,6)`, `(3,4)`. These are the three supports whose group-ring minor is
the element `2X(1 − X^2)(1 + X^4)` of the scroll note, §52. Here only the
collinearity is used. The `3 × 3` determinant of their coefficient vectors in
`Z[ζ_8]` is `0`, and an enumeration of all `28` pair-locators shows that no fourth
lies on the line. The three sets have empty intersection, so the line is not an
evaluation line. Their exponent sums are `1`, `0` and `7`, so the products of the
roots are three distinct elements of `μ_8` and the line is not a mirror line. Only
`(2,6)` is antipodal, so the line is not the fold line. It meets `𝔏` in three
points.

`[T]` **Census of lines meeting the pair-locus in at least three points.** Collinearity
is the vanishing of a `3 × 3` minor. In the basis of `Z[ζ_{2^m}]` each entry of a
pair-locator has `l_1`-norm at most `2` (a root of unity, or a sum of two), each
Leibniz term has `l_1`-norm at most `8`, and the minor has `l_1`-norm at most `48`.
Vanishing modulo `65537` is vanishing in characteristic `0`. The lines, counted
exactly, are

| `N` | sizes |
|---|---|
| `4` | `3: 4` |
| `8` | `3: 20`, `4: 5`, `7: 8` |
| `16` | `3: 544`, `7: 8`, `8: 9`, `15: 16` |
| `32` | `3: 6720`, `15: 16`, `16: 17`, `31: 32` |

The constructed families account for every line of size greater than `3`: `N`
evaluation lines of size `N − 1`, one fold line of size `N/2`, `N/2` mirror lines of
size `N/2` and `N/2` mirror lines of size `(N − 2)/2`. At `N = 4` the four lines of
size `3` are the four evaluation lines, and the fold line has size `2`. At `N = 8`
the square mirrors have size `3`, and `16` lines of size `3` lie outside the three
families; the triple above is one of them. At `N = 16` and `N = 32` every mirror has
size at least `7`, and every line of size `3` lies outside the three families: `544`
and `6720` lines.

The census is a finite check. It is not a classification at every `N`.

## 5. The squaring map does not select these lines `[P]` / `[X]`

`[P]` The two directions of `x ↦ x^2` are different maps on the locator space.
The pullback `ψ(A + BY) = A + B X^2` is linear in the coefficients. It carries the
lower `P^1` onto the fold line of §4, and each downstairs point `η` has two square
roots, which is why the locator upstairs is a `2`-set. The Graeffe map is the other
direction: `P = A(X^2) + X B(X^2)` goes to `A(Y)^2 − Y B(Y)^2`, quadratic forms.
On the fold line, `B = 0` and `A = Y − η` up to the sign of `η`, so the image is
`(Y − η)^2`. As `η` varies this traces a conic, the Veronese image of the lower
line.

`[X]` **Neither the sector line nor the asymmetric line is carried to a line.**
The images of `X^2 − 1`, `X^2 − ζ^2` and `X^2 + 1` have determinant `−8` in
`Z[ζ_8]`. The images of the three locators of §4 have determinant `8ζ^2`. Both are
nonzero, so in both cases the three image points are not collinear. The fibre
cardinality of `x ↦ x^2` builds the sector directrix. It does not cut the
asymmetric line down to that directrix, and the quadratic Graeffe map does not send
either line to a line one level below.

The even/odd decomposition of a minor is the identity retracted in §52–53. It is not
used here. The two appearances of the number `2` stay separate: the degree of a
`2 × 2` minor, and the cardinality of a fibre of `x ↦ x^2`.

## 6. The structured claim does not follow from the degree `[D]`

The structured claim, with equidistribution left out, is a bound in characteristic
`0` on the bad challenges of a pencil with no vertex: at most the maximum, over
levels of the `2`-power tower, of the number of invariant supports of quotient
excess `1`, and at most the Schubert count when every quotient has excess greater
than `1`. Lines in the space of codewords carry at most `t + 1` challenges and count
twice (scroll note, §18).

The degree `c` counts the points of `Σ` on a linear space of dimension `c − 1`, when
that intersection is finite. The bad challenges are the parameters `z` whose ruling
`K_z` meets `𝔏`. A line meets `Σ` in at most two points unless the line is contained
in `Σ`, and a line contained in `Σ` is either one ruling or a directrix (§1, §2).
One ruling contributes one challenge. A directrix contributes one challenge for each
of its points of `𝔏`.

The sector directrix of §3 is contained in `Σ` and contributes `N/m` challenges. For
`c = m` and `N > m^2` this is larger than the degree. The first case is §3's pencil
at `N = 8`, with four challenges. A bound of `c` on the number of bad challenges is
false on the pencils §42 already gives.

The Schubert count is a count of lines in the space of codewords. The degree of `Σ`
does not produce it.

Among lines in the locator space, exceeding two points of `𝔏` is not confined to the
sector directrices. At `N = 4` the evaluation line has three points and the fold
line has two. At `N = 8` a line with no base point, no fixed product and no
antipodal structure has three points. The degree of the scroll does not name these
lines, and the squaring map does not remove them.

Equidistribution modulo `p` was not used. The structured claim does not follow from
the degree alone. The prize is not proved.

## 7. The challenge coordinate is one Möbius function `[P]` / `[T]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

The degree `c` counts the points of `Σ` on a complementary linear space of
dimension `c − 1`. On a line contained in `Σ` the challenges are the ruling
parameters of the points of the line.

`[P]` **The ratio.** Let `Λ(t) = F + t E` be an affine coordinate on a line
contained in `Σ_{a,b}`. The columns `C(t) = Λ(t) ⋆ a` and `D(t) = Λ(t) ⋆ b`
have coordinates of degree at most `1`: the star product is linear in the
locator, and the locator is linear in `t`. Every `2 × 2` minor vanishes as a
polynomial in `t`.

If a coordinate `D_j` is not the zero polynomial,
```
z(t) = − C_j(t) / D_j(t)
```
is a ratio of two polynomials of degree at most `1`. For any other index `k`
the identity `C_j D_k − C_k D_j = 0` gives the same ratio wherever `D_k` is
nonzero, so `z` is independent of the row. A ratio of affine linear polynomials
is a Möbius function of `t`, and `Λ(t)` lies in the ruling of challenge `z(t)`.
The constant functions are included. A constant value is the case in which the
line lies in one ruling.

If every coordinate of `D` vanishes and some coordinate of `C` does not, the
same ratio with the columns exchanged is the constant point `z = ∞`.

If both columns are the zero polynomial, the line lies in the vertex and every
challenge occurs at every point of the line. The ratio is then undefined. The
two pencils below have a defined ratio.

`[T]` **The three-point line.** The pairs through the point `1` on `μ_4` are
the split points of
```
Λ(β) = (X − 1)(X − β),
```
at `β ∈ {i, −1, −i}`. The coefficients are `(β, −(1+β), 1)`, and
```
(Λ ⋆ s)_j = β (s_j − s_{j+1}) + (s_{j+2} − s_{j+1}).
```
For the syndromes `a = (1, 0, 0)` and `b = (0, 0, 1)`,
```
Λ ⋆ a = β,   Λ ⋆ b = 1,   z(β) = −β.
```
The challenges at the three split points are `−i`, `1` and `i`. The three
values are distinct, so the image has three points.

The same line lies in a scroll of excess `2`. For
`a = (1, 0, −1, −2)` and `b = (3, 1, −1, −3)` the two rows are
`(β − 1, β − 1)` and `(2(β − 1), 2(β − 1))`. The minor vanishes identically.
On the locator `1` the minor is `1`, so the scroll is a proper subvariety of
the locator plane. At each of the three split points the columns are nonzero
and `z(β) = −1/2`. The constant `−1/2` is a Möbius function, and its image has
one point.

For the constant syndromes `(1, 1, 1)` and `(1, 1, 1)` both columns vanish at
the three split points. That pencil places the line in the vertex, which is
the undefined ratio above.

`[D]` **The bound on this line.** The challenges coming from the split points
are the image of their line coordinates under one Möbius function. The image
of a finite set under a Möbius function has cardinality at most the cardinality
of the set. The number of challenges is therefore at most the number of split
points. For `z(β) = −β` the image of `{i, −1, −i}` is `{−i, 1, i}`, so the two
numbers are equal, and both equal `3`. That is the size of a Möbius image. It
is the shape of the count in §42 of the scroll note, one value of a Möbius
function on each invariant support, with distinct values at weight one, and of
the weight-one count in §58, the four bad challenges being the values of
`z(α) = (iα − 1)/2` on `μ_4`.

`[P]` **Every line in the scroll.** The same ratio is the challenge coordinate
of every line that lies in a Hankel scroll and does not lie in the vertex. The
argument is the degree of the two columns and the vanishing of the minors. The
three-point line is the test of the formula, not a hypothesis: on that line the
coordinate is `−β` for the first pencil and the constant `−1/2` for the second.
Every such line has this shape.

Equidistribution modulo `p` was not used. The bound on the challenges carried
by one line is the number of split points of `μ_N` on that line. The prize is
not proved.

## 8. One scroll can contain two such lines `[X]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[X]` **At most one line of three split points in a scroll.** The syndromes
`a = (1, 0, 0)` and `b = (0, 0, 1)` of §7, on `μ_4`. The matrix `Λ ⋆ a | Λ ⋆ b`
has one row, so its rank is at most `1` at every locator and the scroll is the
locator plane. The only smaller domain `μ_2` has a single pair-locator. On
`μ_4` the same scroll contains two distinct lines, each meeting the split locus
in three points, and none of those points lies in the vertex. The split
locators in this scroll are therefore not collinear, and one Möbius function on
one line does not account for every challenge of the pencil. The prize is not
proved.

## 9. Two challenge sets, and the bound on their union `[T]` / `[X]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[T]` **The second line, same syndromes.** Take `a = (1, 0, 0)` and
`b = (0, 0, 1)` as in §7 and §8. On the line of pairs through `−1`,
```
Λ(β) = (X + 1)(X − β),
```
the coefficients are `(−β, 1 − β, 1)`. The columns are `−β` and `1`, so
```
z(β) = β.
```
At `β ∈ {1, i, −i}` the challenges are `{1, i, −i}`. The challenges on the
line through `1` are `{−i, 1, i}`. The union of the two sets is
`{1, i, −i}`, a subset of `μ_4`.

On every monic pair-locator the same syndromes give `z = −λ_0 = −αβ`. The
products of two distinct points of `μ_4` are all of `μ_4`, and so are the
challenges. The union of the challenges of the split points in this scroll is
`μ_4`, the image of `u ↦ −u`. For this pencil the number of challenges is `N`.

`[X]` **Not for every scroll.** The syndromes `a = (0, 1, 0)` and
`b = (0, 0, 1)`, again on `μ_4`. On the line through `1` the columns are
`−(1+β)` and `1`, so `z(β) = 1 + β`, with values `{1+i, 0, 1−i}`. On the line
through `−1` the columns are `1 − β` and `1`, so `z(β) = β − 1`, with values
`{0, −1+i, −1−i}`. The union has five points. A Möbius image of `μ_4` has one
point or four, so this union is not contained in any such image. The two
coordinates are not restrictions of one function of `β`: at `β = i` they take
the values `1+i` and `−1+i`. The bound of `N` on the number of challenges does
not hold for every scroll. The prize is not proved.

## 10. At most one challenge per split locator `[P]` / `[T]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[P]` **One root.** For a locator `Λ` the key equation is
```
Λ ⋆ (a + zb) = (Λ ⋆ a) + z (Λ ⋆ b) = 0.
```
The left side is affine-linear in `z`. Two distinct roots force both columns to
vanish, and then every challenge is a root. Otherwise there is at most one
root: `z = −(Λ ⋆ a)/(Λ ⋆ b)` when `Λ ⋆ b ≠ 0`, and no root when `Λ ⋆ b = 0`
and `Λ ⋆ a ≠ 0`. A vertex-free pencil has no split locator in the vertex, so
each of the `C(N, t)` split locators contributes at most one bad challenge.
That is the §42 count for the trivial group. The sector saving, a count below
`C(N, t)`, is not this theorem: it counts the invariant supports of a
nontrivial quotient.

`[T]` **The five values use six locators.** For `a = (0, 1, 0)` and
`b = (0, 0, 1)` every monic pair has `Λ ⋆ b = λ_2 = 1`, so each pair has one
finite challenge `z = −λ_1`. The pair `{i, −i}` has locator `X^2 + 1`, hence
`λ_1 = 0`, `Λ ⋆ a = 0` and `z = 0`. The pair `{1, −1}` has locator `X^2 − 1`
and the same vanishing `λ_1 = 0`, hence the same challenge. All six pairs
contribute one challenge, and these two share it. The image has five points.

The constant pencil `u = (0, 0, 1, 4)`, `v = (0, 1, 2, 3)` on `μ_4`, recorded
in `notes/ROUTE_DOUBLE_ANGLE_20261118.md`, is vertex-free and has six bad
challenges. The bound `C(4, 2) = 6` is attained. The prize is not proved.

## 11. Sector substitution `[P]` / `[T]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[P]` **The identity.** Let `m` divide `N`, let `Λ(X) = Λ'(X^m)`, and let the
syndrome `s` be supported on the indices `j ≡ r (mod m)`. Write `s'_t = s_{r+mt}`
and `λ'_{k}` for the coefficients of `Λ'`. Then `λ_i = 0` unless `m` divides
`i`, and
```
(Λ ⋆ s)_j = Σ_k λ'_k s_{j+mk}.
```
Every index `j+mk` is congruent to `j` modulo `m`, so the entry is `0` when
`j ≢ r (mod m)`. When `j = r+mt`,
```
(Λ ⋆ s)_{r+mt} = Σ_k λ'_k s'_{t+k} = (Λ' ⋆ s')_t.
```
The same holds for every residue `r`. If both `a` and `b` are supported on the
class `r`, the nonzero rows of `Λ ⋆ (a+zb)` are the rows of
`Λ' ⋆ (a'+zb')`. The scalar `z` is the §42 ratio of `Λ'` against the decimated
syndromes. A union of fibres of `x ↦ x^m` has locator `Λ_{T'}(X^m)`, so its
challenge is the challenge of the image locator `Λ_{T'}`. These locators
contribute at most as many challenges as there are image locators.

`[T]` **The shared value `z = 0`.** Take `m = 2` and `a = (0, 1, 0)`, supported
on the odd class. Row `0` is even, so the identity gives `(Λ ⋆ a)_0 = 0` for
every polynomial in `X^2`. Both `X^2 − 1` and `X^2 + 1` have `λ_1 = 0`. Against
`b = (0, 0, 1)` one has `(Λ ⋆ b)_0 = 1`, hence `z = 0` for both locators.

What remains is a pencil whose syndromes are not supported on one residue class.
Equidistribution modulo `p` was not used. The prize is not proved.

## 12. The class summands can cancel `[X]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[X]` **The output supports need not be disjoint.** Every syndrome splits as
`s = Σ_r s^{(r)}` with `s^{(r)}` supported on class `r`, and
`Λ ⋆ s = Σ_r Λ ⋆ s^{(r)}`. For an arbitrary locator the summands need not occupy
different rows. The smallest domain with two classes is `N = 2`, `m = 2`. The
locator `Λ = 1 + X` and the syndrome `s = (1, −1)` have
```
s^{(0)} = (1, 0), \qquad s^{(1)} = (0, −1).
```
The output window is the single row
```
(Λ ⋆ s)_0 = 1 + (−1) = 0,
```
while `(Λ ⋆ s^{(0)})_0 = 1` and `(Λ ⋆ s^{(1)})_0 = −1`. The sum vanishes and a
summand does not. A bad challenge is not a common root of the sector ratios.
The prize is not proved.

## 13. Cancellation does not raise the degree `[P]` / `[T]`

Harness `experiments/o026zzaa_directrix_mobius.py` (PASS, under a second).

`[P]` **The sum stays linear.** Split the syndromes by residue class. Convolution
is linear, so
```
Λ ⋆ (a + zb) = Σ_r Λ ⋆ (a^{(r)} + z b^{(r)})
             = Σ_r (Λ ⋆ a^{(r)}) + z Σ_r (Λ ⋆ b^{(r)})
             = (Λ ⋆ a) + z (Λ ⋆ b).
```
Each class contribution is affine-linear in `z`, and so is the sum. Cancellation
can make a coefficient of this polynomial zero. It cannot raise the degree above
`1`. Two distinct roots force both coefficients to vanish, which is a vertex.
A vertex-free pencil therefore still has at most one finite challenge per split
locator, and at most `C(N, t)` bad challenges. The sector saving is stricter
than this bound and is not implied by it.

`[T]` **The same locator, with a second syndrome.** Take `Λ = 1 + X`,
`a = (1, 0)` and `b = (0, −1)`. The output row is the polynomial `1 − z`. Its
only root is `z = 1`. There `a + b = (1, −1)`, the class contributions are `1`
and `−1`, and the row is `1 + (−1) = 0`.

Equidistribution modulo `p` was not used. The prize is not proved.

## 14. One challenge per image locator `[P]`

`[P]` **Sector pencils.** Let both syndromes be supported on one class `r` modulo
`m`, and let every locator under consideration satisfy `Λ(X) = Λ'(X^m)`. By §11
the nonzero rows of `Λ ⋆ (a + zb)` are the key equation of `Λ'` against the
decimated syndromes, and `z` is the §42 ratio of that image locator. By §13 the
equation is linear in `z`, so an image locator contributes at most one finite
challenge unless both image columns vanish. The number of bad challenges is
therefore at most the number of image supports. For quotient excess `1` that is
the §42 count, and it meets the lower bound of that section. The shared root
`z = 0` of `X^2 − 1` and `X^2 + 1` is the equality case of two locators, one
image.

What remains is a syndrome that meets two classes. Equidistribution modulo `p`
was not used. The prize is not proved.

## 15. Cancellation is not a sector value `[P]` / `[X]`

`[T]` **The pencil is vertex-free.** For `Λ = 1 + X`, `a = (1, 0)` and
`b = (0, −1)`, the two columns are the constants `1` and `−1`. Neither column
is the zero vector.

`[P]` A vertex-free pencil has at most one finite challenge per split locator,
whether or not the classes cancel. A sector pencil has at most one per image
locator.

`[X]` **A bad challenge need not be a root of any single residue class.** At
the root `z = 1` the classes contribute `1` and `−1`, neither zero, so `z = 1`
is not a §42 value of either class. The `N = 2` pencil is the counterexample
to “every characteristic-0 bad challenge is a section 42 value of a sector
quotient.”

The cancellation root is still the one root of a linear polynomial, so it does
not increase the count. The prize is not proved.

## 16. The same challenge is one bilinear condition `[P]` / `[D]`

`[P]` **The identity.** Suppose `Λ ⋆ b` and `Γ ⋆ b` are nonzero scalars, so both
locators have a finite challenge,
```
z(Λ) = −(Λ ⋆ a)/(Λ ⋆ b), \qquad z(Γ) = −(Γ ⋆ a)/(Γ ⋆ b).
```
These ratios are equal if and only if
```
(Λ ⋆ a)(Γ ⋆ b) − (Λ ⋆ b)(Γ ⋆ a) = 0.
```
The form is bilinear because the star product is linear in the locator. The
number of distinct challenges is the number of distinct ratios, which this
bilinear form cuts by identifying locators.

`[T]` **The shared root `z = 0`.** For `a = (0, 1, 0)` and `b = (0, 0, 1)`,
`X^2 − 1` has columns `0` and `1`, and `X^2 + 1` has columns `0` and `1`. The
bilinear form is `0 · 1 − 1 · 0 = 0`.

`[D]` **A shared challenge that is not a sector pair.** For `a = (1, 0)` and
`b = (0, −1)`, the locator `1 + X` has columns `1` and `−1`, hence challenge
`z = 1`. The locator `1 + X + X^2` has the same columns, hence the same
challenge, and the bilinear form is `1 · (−1) − (−1) · 1 = 0`. The locator
`1 + X` is not a polynomial in `X^m` for any `m > 1`, so this pair is not a
pair of sector locators. Equidistribution modulo `p` was not used. The prize is
not proved.
