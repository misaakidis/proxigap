# FRI fold of an erasure pattern, 2026-11-18

Harness `experiments/o026zzp_fri_erasure.py` (PASS, about ten seconds). Exact arithmetic in `Q(i)`. The norm identity of section 52 is not used. Patterns are not split into pure and mixed. Equidistribution modulo `p` is not used.

The equality does not hold, and the structured claim does not follow. The smallest counterexample is at `N = 4`, `k = 2`, four challenges `z = (0, 1, 2, 3)`: erase exponents `{0, 1, 2}` in the row `z = 3` and erase nothing elsewhere. That pattern has `δ = 1`. Both image sectors are a single erased point on `μ_2` and have `δ = 0`.

The dimension identity proposed in its place fails as well, when the pin rank is taken on the projection. Section 5 records that disagreement. Section 6 restricts the rank to the shortened code. Section 7 is that identity for every erasure pattern. The list of challenges that make the pin rank positive is not the count of section 42.

## 1. The two codes `[P]`

`RS[k](μ_N)` is the evaluation of polynomials of degree less than `k`, with `k` even. The sum code on the grid of `M` challenges is a row from that code plus a column from `span{1, z}`. Write `D = (M − 2)(N − k)` for the dimension of the dual, the tensor code of section 40. For an erasure pattern `E` with agreement `S`,

- `h¹(S)` is the dimension of that tensor code shortened to `S`,
- `δ(E) = |E| − D + h¹(S)` is the dimension of the sum-code words supported on `E`.

The second line is rank-nullity: the parity checks supported on `S` leave rank `D − h¹` on `E`. The pattern is uncorrectable when `δ(E) > 0`. On the one-cell pattern, the three-point pattern and the saturated row, every column meets at least three rows, so the free-line deficit of section 40 is zero and `δ` is the non-trivial gluing dimension. `[T]` the primal kernel reproduces `δ` for those three patterns, and for the three-point pattern and its image at challenges `(0, 1, 2, 5)` as well.

## 2. The fold is an equalizer `[P]`

Let `s(y)² = y` and write a function on `μ_N` as `f(s) = α(y) + s β(y)`, `f(−s) = α(y) − s β(y)`. The pairing on a fibre is

    ∑_{s, −s} f U = 2 (α u + y β v),

so `f` lies in `RS[k]⊥` if and only if `α` lies in `RS[k/2]⊥` and `y β` lies in `RS[k/2]⊥`. The two column conditions at `s` and at `−s` are together the column conditions of `α` and of `β`. Multiplication by `y` is an isomorphism of the twisted sector onto the untwisted one: `y` is a unit, constant on each column, and it preserves supports.

The support does not split the same way. On the agreement `S`, a fibre with neither point kept forces `α = β = 0`; a fibre with both points kept leaves `(α, β)` free; a fibre with only one point kept imposes `α = ± s β`. The image erasure pattern, the same one for both sectors, is therefore the double erasure: an image point is erased only when both points of its fibre are erased. The shortened code is the equalizer of the spin conditions inside the sum of the two sector codes,

    0 → H_N(S) → H(π(S)) ⊕ H^y(π(S)).

It is not the sum itself. The spin factor `s = √y` is not a character of `μ_{N/2}`: `2r ≡ 1 mod N/2` has no solution for `N ≥ 4` a power of two, so the spin is not a monomial change of the lower Reed–Solomon code.

`[T]` One erased cell, row `z = 3` at exponent `0`. The double-erasure image is empty, each full sector has dimension `2`, and the one pin is an independent condition: the equalizer has dimension `3`, which is `h¹`. Here `δ = 0`. `[T]` The three-point pattern of section 3 has `h¹ = 2 = 1 + 1`, so on that pattern the pin condition is dependent and the equalizer is the whole product. `[T]` The saturated row, all four exponents erased, is a pullback: `h¹ = 2` and each image sector has dimension `1`.

## 3. The counterexample `[X]`

Domain points `1, i, −1, −i` at exponents `0, 1, 2, 3`. Erase `{0, 1, 2}` in the single row `z = 3`.

The dual of `RS[2]` on `μ_4` is spanned by the functions `x` and `x²`: the monomial `x^j` is orthogonal to `1` and to `x` precisely for `j ∈ {1, 2}`. A function supported at one point is orthogonal to neither, so every shortened word vanishes on all of row `z = 3`. The other three rows are then a scalar function `c` in that dual, times

    v = (z_2 − z_1, z_0 − z_2, z_1 − z_0) = (1, −2, 1).

All three entries of `v` are nonzero, and `c` contributes dimension `2`. Thus `h¹ = 2`. With `D = 4` and `|E| = 3`,

    δ = 3 − 4 + 2 = 1.

The same count at challenges `(0, 1, 2, 5)` gives `v = (4, −5, 1)`, still with three nonzero entries, and the same dimensions. `[T]` both monomials `x` and `x²`, scaled by `(1, −2, 1, 0)`, lie in the shortened code and are independent, and the primal kernel has dimension `1`.

The fibre `{1, −1}` is erased entirely. The fibre `{i, −i}` loses only `i`. The double-erasure image is the point `1` of `μ_2`, in the same row. On `μ_2` the untwisted dual is one-dimensional, spanned by `(1, −1)`, and the twist orthogonal to `y` is spanned by `(1, 1)`. The same one-point argument kills the erased row, and the three kept rows contribute dimension `1`. That equals `D' − |E'| = 2 − 1`, so each sector has `δ = 0`. `[T]` the primal kernel on the image is zero, for both the original challenges and `(0, 1, 2, 5)`.

The pattern is uncorrectable. Both image patterns are correctable. It is not constant on the fibres of `x ↦ x²`.

`[T]` Every one of the `697` erasure patterns with at most three cells was computed in `Q(i)`. None of the `137` patterns with at most two cells has `δ` above the free-line deficit. The only patterns with at most three cells, positive non-trivial dimension, and both image sectors of dimension `δ = 0`, are the sixteen patterns that erase three points of a single row: four choices of the row and four choices of the omitted point. Each has `δ = 1` and image dimensions `(1, 1)`.

The saturated row does descend. Erasing all four exponents in row `z = 3` gives `δ = 2`, and each image sector, the whole row erased on `μ_2`, has `δ = 1`. That pattern is a pullback of an uncorrectable pattern. The three-point pattern is the same row with the pin left in, and the failure is not.

## 4. The structured claim does not follow `[X]`

Section 40 asks which erasure patterns with at most `t` cells in a row are correctable for the sum code. The proposed induction was that shortening to a pattern and then folding equals folding and then shortening to the two image patterns, spins acting as units, so that an uncorrectable pattern is a pullback of an uncorrectable pattern and the base is the sector count of section 42.

The three-point pattern is the obstruction. On it the equalizer is already the full sum of the two image codes, which is what "spins acting as units" would have given, and the pattern is uncorrectable while both of those codes are correctable. One erased cell shows the other failure of the same sentence: the equalizer is a proper subspace, dimensions `3` against `2 + 2`, but that pattern is correctable and is not the one recorded above. In neither reading are the uncorrectable patterns the pullbacks of the uncorrectable patterns one level down. The sector count of section 42 is not reached, and the lines of section 18 are not used.

The prize is not proved.

## 5. The pin-rank identity fails `[X]`

The proposed identity, for every erasure pattern, was

    δ_N(E) = δ_{N/2}(even image) + δ_{N/2}(odd image) + rank(pin conditions).

The even image and the odd image are the two sectors of the double-erasure pattern: an image point is erased only when both points of its fibre are erased. A pin is a fibre with one point erased. It contributes the condition `A = ± s B` on a pair of words of the lower sum code, with `s` the erased point of the fibre. The rank is the rank of these conditions on the sum code supported on the any-erasure projection, the pattern that erases an image point as soon as one point of its fibre is erased.

`[T]` With that rank the one-cell pattern reads `0 = 0 + 0 + 0`: its projection is a single point of `μ_2`, the code supported there is zero, and the condition has rank `0`. The three-point pattern reads `1 = 0 + 0 + 1`. The saturated row reads `2 = 1 + 1 + 0`.

The identity is false. The smallest disagreement is at `N = 4`, `k = 2`, three challenges `z = (0, 1, 2)`: erase exponents `{0, 1}` in the row `z = 2` and erase nothing elsewhere. The pattern has two cells.

The double-erasure image is empty, so each sector has `δ = 0`. The projection erases both points of `μ_2` in the row `z = 2`. A word supported there vanishes at `z = 0` and at `z = 1`, so its column part is zero, and the row is a constant. The supported code is the line of words `(c, c)` on that row. The erased points are `1` and `i`, and the kept point of each fibre is zero, so the pins are `A = B` at `y = 1` and `A = i B` at `y = −1`. On the coefficients `(a, b)` of `(a w, b w)` these are the rows `(1, −1)` and `(1, −i)`, which are independent. The rank is `2`.

Upstairs the same two columns meet all three rows. A column from `span{1, z}` that vanishes at two challenges is zero, and the degree-`< 2` polynomial on the erased row then vanishes at the kept points `−1` and `−i`, so it is zero. Hence `δ = 0`. `[T]` The primal kernel upstairs has dimension `0`. On the empty image each sector dual, shortened to the full agreement, has dimension `D' = 1`, and `δ = 0 − 1 + 1 = 0`. The supported word on the projection is `(0, 0, 0, 0, 1, 1)`, and the two pin rows have rank `2`.

The three numbers are `0`, `0`, and `2`. `[T]` Every one of the `256` patterns on two challenges satisfies the identity, and every pattern with at most one cell on three challenges does too. This two-cell pattern is the first disagreement.

The identity does not hold for every erasure pattern when the rank is taken on the projection. The count of challenges that make that rank positive stops here. The same identity with the rank restricted to the shortened code is section 6.

The prize is not proved.

## 6. The pin rank on the shortened code `[P]`

The rank in section 5 was the rank of the pin coordinates on the sum code supported on the any-erasure projection. On the two-cell pattern that code is the line of words `(c, c)`, and the pins are independent on it. That line is not the image of the shortened code. The shortened code is the equalizer: the words of the upstairs sum code supported on the erasure. The corrected rank is the rank of the pin coordinates on that space. A pin is a fibre with one point erased, and its coordinate is the value at the erased cell.

`[T]` Exponents `{0, 1}` erased in the row `z = 2`, challenges `(0, 1, 2)`. The shortened code is zero, so the restricted rank is `0`. Both images are empty. The triple is `(0, 0, 0)`.

`[T]` Exponents `{0, 1, 2}` erased in the row `z = 3`, challenges `(0, 1, 2, 3)`. The shortened code is one-dimensional, with values `(1, 1+i, i, 0)` on that row at the points `(1, i, −1, −i)` and with every other row zero. The only pin is the cell at `i`, where the value is `1+i`. The restricted rank is `1`. Both images have `δ = 0`. The triple is `(1, 0, 1)`.

`[T]` The saturated row, all four exponents erased in the row `z = 3`, has no pin, so the restricted rank is `0`. Each image has `δ = 1`. The triple is `(2, 1, 0)`.

The corrected identity, for an arbitrary erasure pattern `E`, is

    δ_N(E) = δ(even image) + δ(odd image) + rank(pins on the shortened code).

The even image and the odd image are the two sectors of the double-erasure pattern `Δ`.

`[P]` Let `F` be the cells of `E` that lie in a fully erased fibre, and let `P` be the pin cells. A word supported on `E` vanishes on `P` if and only if it is supported on `F`. Evaluation of the shortened code on `P` therefore has kernel the shortened code of `F`, and

    δ(E) = δ(F) + rank(pins on the shortened code).

`[P]` If `E` is itself a union of fibres, the fold is an isomorphism onto the product of the two lower sum codes, and the two factors are the same code. Let `k` be even and the characteristic not `2`. A row polynomial of degree less than `k` is uniquely `Q(x²) + x R(x²)` with both `Q` and `R` of degree less than `k/2`. On a fibre the two column values `(α_s, α_{−s})` map to

    (α_s + α_{−s})/2, (α_s − α_{−s})/(2s),

and this map is invertible; the same holds for `β`. The even word and the odd word are therefore independent words of the lower sum code `RS[k/2]` plus the column pencil, and they vanish off `Δ` precisely when the upstairs word vanishes off the fibres. Hence `δ(E) = δ(Δ) + δ(Δ)`.

The two paragraphs are the identity at every `N = 2^m`. The step that carries a general pattern to every order is the fold isomorphism for unions of fibres; it is the second paragraph.

`[T]` The pin columns were ranked directly, in `Q(i)`, on all `4096` patterns at `N = 4`, `k = 2`, three challenges. Every union of fibres was ranked at `N = 4`, `k = 2`, four challenges (`256` patterns, in `Q(i)`) and at `N = 8`, `k = 2`, two challenges and three challenges (`256 + 4096` patterns, in `Q(ζ_8)`). Each agrees with the identity. By the first paragraph, every pattern at those orders agrees.

The prize is not proved.

## 7. Every pattern `[P]`

Section 6 supplies the two pieces and they are not reproved here. For an arbitrary erasure pattern `E`, let `F` be the cells of `E` that lie in a fully erased fibre, and let the rank be the rank of the pin coordinates on the shortened code. Then `δ(E) = δ(F) + rank`. The set `F` is a union of fibres, and the double-erasure image of `E` is the image of `F`, so the fold isomorphism on `F` is `δ(F) = δ(even) + δ(odd)`. Substituting gives, for every erasure pattern,

    δ_N(E) = δ_{N/2}(even) + δ_{N/2}(odd) + rank(pins on the shortened code).

`[P]` If `δ(E) > 0`, then the even image has positive dimension, or the odd image does, or the pin rank is positive. A positive image dimension is an uncorrectable pattern one level down.

`[T]` At `N = 8`, `k = 2`, four challenges `(0, 1, 2, 3)`, the three numbers were computed directly from a basis of the shortened code, over `F_65537`. The identity holds for all `41449` patterns with at most four erased cells, for all `65536` patterns supported on two of the four rows, and for `20000` patterns with all four rows occupied, of which `19276` have positive pin rank. In `Q(ζ_8)` the row with exponents `{0, 1, 2, 3, 4, 5, 6}` erased has triple `(1, 0, 1)`, the saturated row has `(2, 1, 0)`, and those two rows together have `(3, 1, 1)`.

`[X]` The challenges at which the pin rank is positive are not the values `s = ±α`, one per fibre, and they are not the count of section 42. The three-point pattern, exponents `{0, 1, 2}` in one row, has pin rank `1` at challenges `(0, 1, 2, 3)` and at `(0, 1, 2, 5)`. Over `F_65537` the same pattern has dimension `1` and pin rank `1` at all `65534` values of the fourth challenge distinct from the first three. One fibre does not contribute one challenge.

The prize is not proved.
