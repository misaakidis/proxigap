# Double-angle map, 2026-11-18

Working note. The geometric statement tested below is false, and so is the strengthening
that the bad supports of one pencil are fibres of a single circle involution. The degree
bound of at most `N` bad challenges is false at `N = 4`. One bad challenge per pair
fails for the constants. Vanishing of the antipodal numerator is not the even-or-odd
condition. The numerator vanishes exactly when the even and odd increments of a pair
are parallel. With no vertex, the number of bad challenges is at most the number of
orbits. A nonzero `Λ ⋆ b` need not give one challenge. **The prize is not proved.**
Harness: `experiments/o026zzq_double_angle.py` (PASS, under a second). Equidistribution
modulo `p` is not used. The norm product retracted in the scroll note is not used.

## The statement

On `μ_N`, `N = 2^n`, view the domain as the vertices of the regular `N`-gon, or as their
images on the conic `XY = Z^2`. The fold `x ↦ x^2` is duplication in the group law. The
relation `ζ^{N/2} = −1` is the antipode. A sector quotient is the image polygon.

The statement under test: a pencil with no vertex meets the bad set only in chords that are
unions of fibres of some iterate of the double-angle map, and the number of such challenges
equals the number of chords of the image polygon.

A codeword is a polynomial of degree less than `k` on the parameter line, a rational function
of degree less than `k`. Agreement off a set `T` is a linear condition on that function.

## Duplication `[P]`

**Circle.** The points `μ_N` lie on the unit circle in `C`. The line through `a` and `b` contains
the origin if and only if `b = −a`. A point of the line is `(1 − t) a + t b`. This is `0` only
for `b = ((t − 1)/t) a`, and modulus `1` forces `|t − 1| = |t|`, hence `t = 1/2` and `b = −a`.
The line through `1` and `i` misses the origin: `s · 1 + (1 − s) · i = 0` asks for `s = 0` and
`1 − s = 0` together.

**Conic.** Parametrize `XY = Z^2` by `ι(u) = [u^2 : 1 : u]`. The group law transported from
the parameter is `ι(u) + ι(v) = ι(uv)`, with identity `ι(1)`. The unique element of order `2`
is `ι(−1)`, and `ι(u) + ι(−1) = ι(−u)`. Duplication is `ι(u) ↦ ι(u^2)`.

The three points `ι(a)`, `ι(b)` and the centre `V = [0 : 0 : 1]` are collinear if and only if

    det [ a^2  1  a ;  b^2  1  b ;  0  0  1 ]  =  a^2 − b^2

vanishes. The polynomial identity is the expansion of that determinant `[T]`. For `a ≠ b` on
`μ_N` the vanishing is `b = −a`. The polygon chords through `V` are the fibres of one
doubling: `N/2` diameters, each the pair `{ι(x), ι(x) + ι(−1)}`. On `μ_N` for
`N = 4, 8, 16, 32` the same vanishing is the exponent test `2(a − b) ≡ 0 (mod N)` `[T]`.

A union of fibres of the iterate `x ↦ x^{2^j}` is a set of exponents invariant under
translation by `N/2^j`. The identity iterate is excluded: its fibres are points, and every set
would be allowed.

**Fold.** Write `U(x) = u(x^2) + x v(x^2)`. The line in the `(s, Y)`-plane through the lifted
points `(x, U(x))` and `(−x, U(−x))` has slope

    (U(x) − U(−x)) / (x − (−x))  =  (2 x v(x^2)) / (2 x)  =  v(x^2).

The denominator `2x` is the antipode: the two parameters differ by `−1`, and the difference of
the parameters is `2x`. Clearing it gives the identity in `Z[s, x, u, v]`

    2x (u − x v) + (s + x) (2 x v)  =  2x (u + s v),

so the line takes the value `u + s v` at the abscissa `s`. That value is the fold at challenge
`s` on the image point `x^2`. `[T]` the cleared polynomial is zero. This is the geometric form
of one FRI step, and the chord it reads is a diameter.

## The square `[X]`

Smallest configuration. `N = 4`, points `1, i, −1, −i` in that order, `k = 1` (constants),
`t = 2`, excess `c = 1`. The pencil is

    u = (0, 0, 0, 1),    v = (0, 1, 2, 0).

No vertex: there is no pair of points on which both functions are constant. The pencil is not
a single word modulo constants. The first three values of `u` are equal and the fourth is not,
while the first three values of `v` are `0, 1, 2`. `[P]`

The bad challenges are exactly `z ∈ {0, 1/2, 1}`. `[T]`

| `z` | word | agreement with a constant |
|---|---|---|
| `0` | `(0, 0, 0, 1)` | value `0` on the exponents `{0, 1, 2}` |
| `1/2` | `(0, 1/2, 1, 1)` | value `1` on the exponents `{2, 3}` |
| `1` | `(0, 1, 2, 1)` | value `1` on the exponents `{1, 3}` |

At `z = 1/2` the error support is the chord `{1, i}`, and the agreement set is the chord
`{−1, −i}`. Each has centre determinant `2` on the conic. `[T]` Neither exponent set is
invariant under translation by `2` or by `1`, so neither is a union of fibres of `x ↦ x^2`
or of `x ↦ x^4`. `[T]`

The three codewords are the constants `0`, `1`, `1`. An affine pencil `A + z B` of constants
with these values at `z = 0` and `z = 1/2` would take the value `2` at `z = 1`. `[P]`

Three challenges. The square has `C(4, 2) = 6` chords. One doubling has image `μ_2`, two
vertices, one chord. Two doublings leave a point, and a point determines no chord. The count
`3` equals none of `6`, `1`, `0`.

This pencil has excess `1`. Scroll note §42, with the trivial group, already allows one rational
value on every `2`-set, six of them. The square refutes the double-angle restriction, and it
sits inside that excess-`1` count.

## The octagon `[P]` `[X]`

Smallest configuration with excess greater than `1`. `N = 8`, `k = 4`, so `w = 4`, `t = 2`,
`c = 2`. Let `u` be the indicator of the exponent set `{0, 1}`, and let `v` be the exponent,
`v(ζ^j) = j`.

**Root bound.** Let `P` be a polynomial of degree less than `4`, not zero. Then `P` has at most
three roots on `μ_8`. The indicator vanishes at six points, so it disagrees with `P` in at
least three of them. It disagrees with the zero polynomial at exactly `{0, 1}`. Every `2`-point
indicator, whether or not the chord contains the origin, is at distance exactly `2` from the
code, with that exact support. The degree bound is the same for every `2`-point set.

**The pencil.** At `z = 0` the word is the indicator, the codeword is `0`, and the error support
is `{1, ζ}`. The centre determinant is the field element `1 − ζ^2 = 1 − i`. Its norm from
`Q(ζ_8)` to `Q` is `4`. `[T]`

For each of the `\binom{8}{2} = 28` chords, agreement of `u + z v` with a polynomial of degree
less than `4` off that chord is a `6 × 5` linear system over `Q(ζ_8)`. In the regular
representation this is a `24 × 20` integer matrix, augmented by the indicator column. On the
chord `{0, 1}` both ranks are `20`, and one `20 × 20` minor equals `4096 = 2^{12}`. The only
solution is `z = 0` and the zero polynomial. On each of the other twenty-seven chords the
augmented rank is one larger than the coefficient rank, so the system is inconsistent over `Q`.
`[T]` No chord has a free variable `z`, so the pencil has no vertex at `t = 2`.

The minor `2^{12}` is a unit at every odd prime. For every prime at which a primitive `8`th root
exists, the chord `{1, ζ}` remains a bad chord with that unique explanation. The vanishing of
the other twenty-seven systems is proved over `Q`.

The exponent set `{0, 1}` is not invariant under translation by `4`, by `2`, or by `1`. It is
not a union of fibres of `x ↦ x^2`, of `x ↦ x^4`, or of `x ↦ x^8`. It meets both fibres of
`x ↦ x^4`, the even exponents and the odd ones.

One bad challenge. The image under one doubling is the square, which has six chords. The count
`1` is not `6`. The image under two doublings is a `2`-point set and has one chord; the
preimage of a fibre of `x ↦ x^4` has four points, and `{0, 1}` is not one of those fibres.

**Not a sector pencil.** The monomial syndromes of a word are `s_m = Σ_j w(j) ζ^{mj}`. For the
indicator, `s_m = 1 + ζ^m`, which is nonzero for `m = 0, 1, 2, 3` because `ζ^4 = −1` is the
first power equal to `−1`. For the exponent, `Σ_{j < 8} j = 28` and, for `x^8 = 1` with `x ≠ 1`,

    Σ_{j < 8} j x^j  =  x (1 − 8 x^7 + 7 x^8) / (1 − x)^2  =  −8 / (1 − x),

since `x^7 = x^{−1}`. In particular `−8 / (1 − ζ) = −4(1 + ζ + ζ^2 + ζ^3)`, because
`(1 − ζ)(1 + ζ + ζ^2 + ζ^3) = 1 − ζ^4 = 2`. All four frequencies of both words are nonzero
`[T]`. In the basis `1, ζ, ζ^2, ζ^3` the exponent has frequency-`0` syndrome `28` and
frequency-`1` syndrome `−4(1, 1, 1, 1)`. The pencil meets every residue class of frequencies
modulo `2` and modulo `4`.

The line bound of scroll note §18 at these parameters allows

    (w − 2)(t + 1) / (c − 1)  =  6

challenges, and `σ + 2r ≤ 2(w − 2)/(c − 1) = 4`. One singleton lies under both. Scroll note §42
gives one rational value per invariant support when the quotient excess is `1`. Here the ambient
excess is `2`, and the support is not invariant under any positive `2`-power translation, so
that count does not list this chord.

## The structured claim `[D]`

The structured claim is the upper bound left open by scroll note §42 and §53: in characteristic
`0`, a pencil with no vertex has no more bad challenges than the excess-`1` sector counts
(one rational value per invariant support, and exactly `N/m` for a single coset) together with
the lines of §18 (at most `t + 1` challenges on a line, a line counted twice).

The double-angle statement is false on the square, where the chord `{1, i}` is bad, and false
on the octagon, where the only bad chord has centre norm `4` and the challenge count is `1`
against the six chords of the image square. A false statement does not yield the bound.

The geometry that stands is the identification in scroll note §20 and §37. Central chords are
the fibres of duplication, and the value of the graph line at the challenge is the fold. A
support invariant under the antipode becomes a support on the image polygon, and the pencil
becomes the quotient pencil: a change of coordinates along the tower, reproducing the quotient
theorem on a saturated support. The root bound gives the indicator of `{1, ζ}` the same
distance as the indicator of a diameter, and the rank computation makes that chord the bad set
of a vertex-free pencil. The duplication map accounts for saturated supports. The line bound
of §18 is a separate count.

Both witnesses lie inside the room the structured claim leaves open. The square has three
challenges, and the excess-`1` count for the trivial group allows six. The octagon has one
challenge, and the line bound allows six. The configurations leave the claim open.

The prize is not proved.

## One involution `[X]`

A `2`-point set is a fibre of some circle-preserving involution. The statement that would
bound a pencil is: every bad support of that pencil is a fibre of one involution in the
Möbius group of the circle. `[P]` The fibres of one involution are pairwise disjoint, and a
pairing of `μ_N` therefore has at most `N/2` pairs. That count is available only when the
bad supports are among the fibres of one such map.

On the square pencil above, the minimal error support at each bad challenge is the set of
points where the word differs from a codeword of degree less than `1`. `[T]`

| `z` | word | codeword | error support |
|---|---|---|---|
| `0` | `(0, 0, 0, 1)` | `0` | `{−i}` |
| `1/2` | `(0, 1/2, 1, 1)` | `1` | `{1, i}` |
| `1` | `(0, 1, 2, 1)` | `1` | `{1, −1}` |

`{1, i}` and `{1, −1}` meet at `1`. Fibres of one map are disjoint, so these two supports are
not fibres of one involution. The support at `z = 0` is a single point. No choice arises at
`z = 1/2` or at `z = 1`: each of those words takes three distinct values, and only one value
occurs twice.

This pencil is a counterexample to the one-involution statement. The bound of `N/2` bad
supports does not follow. The prize is not proved.

## Directrix `[X]`

A line in the space of locators has the shape `Λ(t) = F + t E`. Along such a line the
challenge of the scroll is one ratio of degree at most `1` in `t`. The square pencil meets
that description only if its three minimal locators are collinear.

The monic locator is `Λ_T = ∏_{α ∈ T} (X − α)`. `[T]`

| `z` | error support | locator |
|---|---|---|
| `0` | `{−i}` | `X + i` |
| `1/2` | `{1, i}` | `(X − 1)(X − i) = X^2 − (1 + i) X + i` |
| `1` | `{1, −1}` | `X^2 − 1` |

In the basis `1, X, X^2` the coefficient matrix is

    |  i   1   0 |
    |  i  −1−i  1 |
    | −1   0   1 |

and its determinant is `−2i`. `[T]` The three vectors are linearly independent, so they do
not lie on a line `F + t E`. The challenges `0`, `1/2`, `1` are not one degree-`1` ratio
along a directrix through these locators.

The involution retraction stands. This is a separate counterexample, to the directrix
reading of the same pencil. The prize is not proved.

## Degree of the eliminant `[X]`

A challenge `z` is bad when `u + z v` agrees with a polynomial of degree less than `k` on at
least `k + 1` points of `μ_N`. A vertex is one set of that size on which both `u` and `v`
agree with codewords, so the set works for every challenge. The eliminant is the polynomial
in `Z` with those bad challenges as its roots.

Each set `S` of size `k + 1` imposes one condition, affine in `z`: the determinant with
columns `1, x, …, x^{k−1}` and the column `u + z v` is `A_S + z B_S`. A vertex-free pencil
has `A_S + z B_S` not identically zero. Each such set contributes at most one root.

`[P]` For `N < 4` and `1 ≤ k < N` one has `C(N, k + 1) ≤ N`: the only cases are `C(2, 2) = 1`,
`C(3, 2) = 3` and `C(3, 3) = 1`. A vertex-free pencil on fewer than four points therefore has
at most `N` bad challenges.

`[X]` The bound fails at `N = 4`, for `RS[1]`, the constants. On `μ_4` in the order
`1, i, −1, −i` take

    u = (0, 0, 1, 4),    v = (0, 1, 2, 3).

`v` is injective, so no two points carry equal values of both words, and there is no vertex.
Two positions agree for

    z = (u_j − u_i) / (v_i − v_j),

and these six values are

    0, −1/2, −4/3, −1, −2, −3.

`[T]` At each of them the repeated value occurs on exactly one pair. The square-free
eliminant is

    Z (2Z + 1) (3Z + 4) (Z + 1) (Z + 2) (Z + 3),

of degree `6`. Since `6 > 4`, a vertex-free pencil can have more than `N` bad challenges.
The check pencil of degree `3` on this domain sits under the bound; it does not force the
degree. The prize is not proved.

## One challenge per pair `[X]`

For `RS[1]` the codewords are the constants. A challenge `z` is bad when `u + z v` takes
the same value at two distinct points.

`[P]` If `v(x) ≠ v(y)`, the two points agree if and only if

    z(x, y) = (u(x) − u(y)) / (v(y) − v(x)).

The difference of the two values is

    (u(x) + z v(x)) − (u(y) + z v(y)) = (u(x) − u(y)) − z (v(y) − v(x)),

so it vanishes exactly at that slope. A vertex-free pencil has no pair on which both words are constant. If
`v(x) = v(y)` on such a pencil, then `u(x) ≠ u(y)`, and that pair agrees for no `z`.
Every bad challenge is therefore the slope of at least one pair, and there are at most
`C(N, 2)` of them.

`[X]` The slope need not belong to exactly one pair. On `μ_4` in the order `1, i, −1, −i`
take

    u = (0, 1, 0, 1),    v = (0, 1, 2, 3).

`v` is injective, so no pair has both words constant, and there is no vertex. `[T]` The
pairs `{1, −1}` and `{i, −i}` both give slope `0`. At that challenge the word is
`(0, 1, 0, 1)`: the first pair carries the value `0` and the second carries the value `1`.
The four points do not make either word constant on a common support. The same pencil
repeats the slope `−1` on `{1, i}` and `{−1, −i}`, where the word is `(0, 0, −2, −2)`.

A repeated slope is a count on the set of pairs. It does not give the saving for a
nontrivial quotient. The prize is not proved.

## Antipodal numerator `[X]`

The numerator of `z(x, y) − z(−x, −y)` is

    (u(x) − u(y))(v(−y) − v(−x)) − (u(−x) − u(−y))(v(y) − v(x)).

Split `u = u_e + u_o` and `v = v_e + v_o` into even and odd parts under `x ↦ −x`, and set

    A = u_e(x) − u_e(y),   B = u_o(x) − u_o(y),
    C = v_e(y) − v_e(x),   D = v_o(y) − v_o(x).

Then `u(x) − u(y) = A + B`, `u(−x) − u(−y) = A − B`, `v(−y) − v(−x) = C − D` and
`v(y) − v(x) = C + D`. The numerator is

    (A + B)(C − D) − (A − B)(C + D) = 2(BC − AD).

`[P]` Twice the numerator is therefore

    ((u(x) − u(−x)) − (u(y) − u(−y))) ((v(y) + v(−y)) − (v(x) + v(−x)))
  − ((u(x) + u(−x)) − (u(y) + u(−y))) ((v(y) − v(−y)) − (v(x) − v(−x))).

If `u` and `v` are both even, then `B = D = 0`. If both are odd, then `A = C = 0`. In
either case the numerator is `0`. Passing to an invertible linear combination does not
change the test: it asks whether the span lies in the even functions or in the odd
functions.

`[T]` For `u = (0, 1, 0, 1)` and `v = (0, 1, 2, 3)` on `1, i, −1, −i`, the word `u` is
even, so both sides `u(x) − u(−x)` and `u(y) − u(−y)` are `0`. Each fibre slope has
numerator `0` and denominator `2`, hence both fibres give slope `0`. For
`u = (0, 0, 1, 4)` and `v = (0, 1, 2, 3)`, the same numerator at `x = 1`, `y = i` equals
`3`: the first product is `3 · 2` and the second product is `0`.

`[X]` The numerator can vanish for every pair without the span being even or odd. Take

    u = (1, 1, 1, 1),    v = (0, 1, 2, 3).

The two words are linearly independent. `v` is injective, so no support carries both a
constant `u` and a constant `v`, and there is no vertex. Every numerator is `0`, since
`u(x) − u(y) = 0`. A general element of the span is

    (p, p + q, p + 2q, p + 3q).

The even obstructions are `−2q, −2q`, so the element is even only for `q = 0`. The odd
obstructions are `2p + 2q, 2p + 4q`, so the element is odd only for `p = q = 0`. No
invertible linear combination is both even or both odd. The prize is not proved.

## Proportional increments `[X]`

The factored numerator vanishes exactly when the increments of

    (u(x) − u(−x), u(x) + u(−x))    and    (v(x) − v(−x), v(x) + v(−x))

have determinant zero.

Adding a constant shifts only the even entry. `[P]` If, for some constants `c_u`, `c_v`, the
vectors

    (u(x) − u(−x), u(x) + u(−x) − c_u)    and    (v(x) − v(−x), v(x) + v(−x) − c_v)

are proportional as functions of `x`, then their increments are proportional and the
numerator vanishes for every pair.

`[T]` On `μ_4` in the order `1, i, −1, −i`, with `v = (0, 1, 2, 3)`:

- `u = (1, 1, 1, 1)`. The odd increment is `0` and the even increment is `2`. The constant
  `c_u = 2` makes the first vector `0`, so the criterion holds.
- `u = (0, 1, 0, 1)`. The odd increment is `0`, but the even increment takes the values `0`
  and `2`, while the odd increment of `v` is `−2`. No constants make the two vectors
  proportional. The numerator at `x = 1`, `y = −i` is `4`, so this pencil is not a case of
  identical vanishing.
- `u = (0, 0, 1, 4)`. The odd increments are `−1` and `−4`, against `−2` and `−2` for `v`.
  Any linear relation of the two vectors is trivial, so the criterion fails.

`[X]` Vanishing for every pair does not force the proportionality. Take

    u = (1, 0, −1, 0),    v = (0, 1, 0, −1).

Both words are odd and linearly independent, and no pair carries equal values of both, so
there is no vertex. Both even increments are `0`, hence both products in the factored
numerator are `0`. The odd increments on `1` and `i` are `(2, 0)` and `(0, 2)`. The
pointwise wedges vanish only for `c_u = c_v = 0`, and then `(2, 0)` is not a scalar
multiple of `(0, 0)`.

`[X]` withdrawn. The vectors `(2, 0)` and `(0, 2)` are not the increments of a pair.
Both words are odd, so the even increment of every pair is `0`. The increment vectors
are `(2(u(x) − u(y)), 0)` and `(2(v(x) − v(y)), 0)`, which are parallel, and every
numerator is `0`.

## Parallel increments `[P]`

With

    Δ_o f = (f(x) − f(−x)) − (f(y) − f(−y)),    Δ_e f = (f(x) + f(−x)) − (f(y) + f(−y)),

twice the numerator is `Δ_e u · Δ_o v − Δ_o u · Δ_e v`, which is minus the determinant
of the increment vectors `(Δ_o u, Δ_e u)` and `(Δ_o v, Δ_e v)`. The numerator vanishes
for every pair if and only if those two vectors are parallel for every pair.

`[T]` On `μ_4` in the order `1, i, −1, −i`, with `v = (0, 1, 2, 3)`:

- `u = (1, 1, 1, 1)`. Every odd increment is `0` and every even increment is `0`, so the
  `u`-vector is `0` and the two vectors are parallel. Every numerator is `0`.
- `u = (0, 1, 0, 1)`. At `x = 1`, `y = −i` the increments are `(0, −2)` and `(−4, −2)`,
  and the numerator is `4`. The vectors are not parallel for every pair. The two fibres
  still have slope `0`: `u` is even, so each fibre numerator `u(t) − u(−t)` is `0` and
  each denominator is `2`. The numerator `4` belongs to the other pairing, whose slopes
  are `−1/3` and `1`.
- `u = (0, 0, 1, 4)`. At `x = 1`, `y = i` the increments are `(3, −3)` and `(0, −2)`, and
  the numerator is `3`.

Parallel increments are the condition under which a pair and its antipode share a slope,
so the number of distinct challenges is at most the number of orbits under
`(x, y) ↦ (−x, −y)`. The constant pencil has one challenge and four orbits. The prize is
not proved.

## Orbit bound `[X]`

The counting sentence just stated is false. On `μ_4`, unordered pairs have four orbits
under `{x, y} ↦ {−x, −y}`: the two fibres, and two orbits of size two. `[T]` The constant
pencil `u = (1, 1, 1, 1)`, `v = (0, 1, 2, 3)` meets the hypothesis, has the single
challenge `0`, and `1 ≤ 4`. The pencil `u = (0, 1, 0, 1)`, `v = (0, 1, 2, 3)` has the
same four orbits, but its numerator at `x = 1`, `y = −i` is `4`, so the hypothesis fails
and the bound is not claimed for it.

`[X]` Both words even is enough to make every increment vector parallel: the odd
increments vanish, so both vectors are `(0, Δ_e)`. Take

    u = (0, 1, 0, 1),    v = (1, 0, 1, 0)

in the order `1, i, −1, −i`. These are linearly independent, and `v ≠ 0`. On the fibre
`{1, −1}` both words are constant, with values `(u, v) = (0, 1)`. The same holds on
`{i, −i}`, with values `(1, 0)`. For every challenge `z` the word is `(z, 1, z, 1)`, so
`z` is bad. There are four orbits and every scalar is a bad challenge. Parallel
increments do not bound the number of challenges by the number of orbits. The index-2
count is not obtained, and the same statement for a general subgroup is not claimed.
The prize is not proved.

## Vertex-free orbit count `[P]`

A vertex is a pair on which both words are constant, so the pair agrees for every challenge.
Assume the increment vectors are parallel for every pair, and no pair is a vertex.

A bad challenge is a scalar `z` for which `u + z v` agrees at two points. Those two points
are not a vertex, so `v` takes two values there and

    z = (u(x) − u(y)) / (v(y) − v(x)).

Every bad challenge is therefore the slope of at least one pair. The map
`{x, y} ↦ {−x, −y}` partitions the unordered pairs into orbits of size one or two.

If both denominators `v(y) − v(x)` and `v(−y) − v(−x)` are nonzero, the cleared
numerator is the increment determinant, hence zero, and the two slopes are equal. The
orbit contributes one challenge.

If `v(−y) = v(−x)` while `v(y) ≠ v(x)`, the cleared numerator reduces to
`−(u(−x) − u(−y))(v(y) − v(x))`. Parallelism forces `u(−x) = u(−y)`. The antipodal pair
then carries equal values of both words, so it is a vertex, which is excluded. The
symmetric case is the same.

If both denominators vanish, neither pair has a slope. Vertex-free means the two values
of `u` differ on each pair, so the orbit contributes no challenge.

Each orbit therefore contributes at most one challenge, and the number of distinct bad
challenges is at most the number of orbits. A pair whose denominator vanishes, while the
increments are parallel and the antipodal denominator does not, is a vertex and is
already excluded.

`[T]` The constant pencil `u = (1, 1, 1, 1)`, `v = (0, 1, 2, 3)` has injective `v`, so no
vertex. Every slope is `0`, and there are four orbits, so `1 ≤ 4`. The pencil
`u = (0, 1, 0, 1)`, `v = (1, 0, 1, 0)` has a vertex on each fibre and is excluded. The
prize is not proved.

## Common vanishing `[X]`

For the constants and a pair, the key equation is one slope equation

    (u(x) − u(y)) + z (v(x) − v(y)) = 0.

The coefficient of `z` is the slope denominator. It vanishes with a nonzero constant term
when `v(x) = v(y)` and `u(x) ≠ u(y)`. That pair is not a vertex: a vertex is the common
vanishing of both coefficients.

`[T]` On the pencils with `v = (0, 1, 2, 3)`, the value `v` is injective, so no orbit has a
vanishing denominator. On `u = (0, 1, 0, 1)`, `v = (1, 0, 1, 0)` each fibre has both
coefficients zero, and each fibre is a vertex.

`[X]` The pencil `u = (1, 0, −1, 0)`, `v = (0, 1, 0, −1)`, in the order `1, i, −1, −i`, is
vertex-free: no pair carries equal values of both words. On the fibre `{1, −1}` one has
`v(1) = v(−1) = 0` and `u(1) − u(−1) = 2`. The key equation is `2 = 0`, which has no root,
and the denominator vanishes with a nonzero numerator. A vanishing denominator is not a
vertex in this class. The prize is not proved.

## One locator `[X]`

For one locator the key equation is the system `Λ ⋆ a + z Λ ⋆ b = 0`, one affine row for each
of the `c` checks. A single row has one root, no root, or every root, according as the
coefficient of `z` is nonzero, the constant term alone is nonzero, or both coefficients
vanish. The equation `2 = 0` on the fibre `{1, −1}` is the third of those, for one row.

`[X]` Two rows do not obey the same trichotomy. On `μ_8`, for `RS[4]`, one has `w = 4`,
`t = 2` and `c = 2`. The monic locator of `{1, ζ}` is

    Λ = (X − 1)(X − ζ) = ζ − (1 + ζ) X + X^2,

of degree `2`. Take `a` the indicator of `ζ^2` and `b` the indicator of `ζ^3`. In the basis
of `Q(ζ_8)` the two rows are

    Λ ⋆ a = ((1, 1, −1, 1), (1, −1, 1, 1)),
    Λ ⋆ b = ((−1, 1, 1, 1), (−1, −1, −1, −1)).

Both rows of `Λ ⋆ b` are nonzero, and

    (Λ ⋆ a)_0 (Λ ⋆ b)_1 − (Λ ⋆ a)_1 (Λ ⋆ b)_0 = (2, −2, 2, −2) ≠ 0.

No scalar `z` satisfies both rows. A nonzero `Λ ⋆ b` does not give exactly one challenge.
The prize is not proved.
