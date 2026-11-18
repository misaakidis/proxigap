# The scroll has more points than the rational count

*2026-11-18. Harness `experiments/o026zzv_equi_points.py` (PASS, under a second).*

H1, as in the scroll note §43 and §51, says that a configuration on `μ_N` which is nonsingular in characteristic 0 is singular modulo a split prime with slack `−j` for at most `K p^{−j}` of its placements, with `K` independent of the configuration. The proposed proof was one identity, with equidistribution as the conclusion. Lang–Weil counts the `F_p`-points of a variety of dimension `d` as `p^d + O(p^{d−1/2})`, and the square root is the Johnson wall. A rational normal scroll is ruled by linear spaces over `P^1`. The rulings over the `F_p`-points of the base are themselves defined over `F_p`, so once they are listed the count has no square-root term.

`[P]` **The rational count at degree 2.** The rational normal curve of degree 2 is

    (s : t) ↦ (s² : s t : t²).

The image lies on the conic `Y² = XZ`. In the opposite direction, a point `(X : Y : Z)` of the conic is the image of `(X : Y)` when `(X, Y) ≠ (0, 0)`, and of `(Y : Z)` otherwise. If `X = 0`, then `Y = 0`, so the second rule returns `(0 : 1)`. Where both rules apply, `Y ≠ 0` and `X/Y = Y/Z`, so they agree. The two maps are inverse, and the number of `F_p`-points is `p + 1`. The leading constant is 1. The `+1` is already the whole lower term; a sum over the fibres of `x ↦ x²` is not a further correction to this number.

`[P]` **Nothing smaller than `N = 8` can exceed it.** For `t = 1` and `c = 2` the only minor is one binary quadratic on `P^1`. Its three coefficients are the `2 × 2` minors of the `2 × 3` matrix with rows `(a_0, a_1, a_2)` and `(b_0, b_1, b_2)`, so the form is identically zero if and only if the two syndromes are parallel. A nonzero binary quadratic has at most two zeros in `P^1`, and those zeros are the points of the scroll. For `c = 1` there is no `2 × 2` minor, and the locus is the ambient projective space, with `(p^{t+1} − 1)/(p − 1)` points. At `N = 4` those are the only shapes with `w < N`. Neither exceeds the rational count.

`[T]` The smallest split prime at the next power of 2 is `p = 17`, `N = 8`, `k = 4`, `t = 2`, `c = 2`. The scroll lies in `P^2` and is one homogeneous equation of degree 2. The words supported at `{0}` and at `{1}` have syndromes `(1, 1, 1, 1)` and `(9, 13, 15, 16)`. Every coordinate is nonzero, so neither syndrome is supported on a single residue class modulo `m | 8` with `m > 1`, and §42 gives this pencil no sector ruling. The degree-2 form is not zero. The scroll has 35 points of `P^2(F_17)`. The rational count is 18. The words supported at `{0, 1}` and at `{0, 2}` have syndromes `(10, 14, 16, 0)` and `(14, 0, 5, 2)`, are not a sector pencil, and the scroll has 18 points, so the rational count is attained on the same domain. At `N = 4`, `p = 5`, the binary maximum is 2 and the codimension-0 pencils fill `P^t`.

`[X]` **The identity fails.** Outside the sector rulings — there are none to remove — this scroll has 35 points, and a rational scroll of the same degree has `p + 1 = 18`. That count is already closed: the four fibres of `x ↦ x²` do not contribute a further exact error on top of it. The same degree on the same domain is also attained with 18 points, so the two pencils do not share one leading constant. H1 does not follow. The extra points are not classified. The prize is not proved.

## The discriminant does not decide the count

A degree-2 Hankel scroll in `P^2` is one quadratic form `Q` on the locator `(λ_0 : λ_1 : λ_2)`. Over an odd finite field the determinant of its symmetric matrix separates the smooth conics, but a vanishing determinant still allows three reduced types.

`[P]` **What the determinant sees.** Let `M` be the symmetric matrix of `Q`, so `Q(λ) = λ^T M λ`, and let `Δ = det M`. If `rank M = 3`, the conic is smooth. A nondegenerate ternary quadratic over `F_p`, `p` odd, represents zero: after diagonalization, the sets of values of two unary squares each have `(p+1)/2` elements and therefore meet. Projection from that point is a bijection with `P^1`, so there are `p + 1` points. If `Q` is a product of two distinct linear forms over `F_p`, the zero set is two lines and has `2(p + 1) − 1 = 2p + 1` points. If `Q` is the square of one linear form, the zero set is that line and has `p + 1` points. If `rank M = 2` and the binary form on a complement of the radical has no root in `F_p`, the only zero is the radical point, and the count is `1`.

`[T]` **The two named conics.** For the syndromes `(1, 1, 1, 1)` and `(9, 13, 15, 16)`,

    Q = 4 (λ_0 + λ_1 + λ_2)(λ_0 + 9 λ_1 + 13 λ_2)

in `F_17`. The factors are distinct, `Δ = 0`, and the count is `2·17 + 1 = 35`. For the syndromes `(10, 14, 16, 0)` and `(14, 0, 5, 2)` the matrix is

    [[ 8, 15,  9 ],
     [ 15,  2, 14 ],
     [  9, 14, 15 ]]

with `Δ = 3 ≠ 0`, and the count is `18 = p + 1`.

`[X]` **A third count.** The same prime, `p = 17`, splits for `N = 8`. The words `(6, 6, 13, 12, 0, 0, 0, 0)` and `(13, 7, 0, 4, 0, 0, 0, 0)` have syndromes `(1, 0, 1, 1)` and `(0, 1, 1, 2)`. The matrix of that conic is

    [[ 1,  9, 10 ],
     [ 9, 16,  8 ],
     [ 10,  8,  1 ]]

with `Δ = 0` and rank `2`, and the zero set has exactly one point of `P^2(F_17)`. That is neither `p + 1` nor `2p + 1`. The discriminant vanishes for this conic and for the 35-point conic, so it does not determine the count, and it does not determine `K`. H1 for degree 2 does not follow. The points on the factored conic are not classified further. Every weight and window larger than this conic is untouched. The prize is not proved.

## The rank and the splitting decide the count

The determinant vanishes for both the 35-point conic and the one-point conic. The count is fixed by the rank of the symmetric matrix, and, when that rank is 2, by whether the form factors into linear forms over `F_p`.

`[P]` **No other point count.** Let `Q` be a quadratic form in three variables over `F_p`, `p` odd, with symmetric matrix `M`. The rank of `M` is 0, 1, 2, or 3. If the rank is 3, `Q` represents zero, and projection from a zero is a bijection with `P^1`, so the zero set has `p + 1` points. If the rank is 1, then `Q` is a nonzero scalar times the square of one linear form, and the zero set is that line, again `p + 1` points. If the rank is 2 and `Q` is a product of two distinct linear forms over `F_p`, the zero set is their union and has `2(p + 1) − 1 = 2p + 1` points. If the rank is 2 and the binary form on a complement of the radical has nonsquare discriminant, that binary form has no root in `F_p`, and the only zero in `P^2` is the radical point, so the count is `1`. A vanishing binary discriminant would drop the rank to 1. The zero form, rank 0, is not a conic: its zero set is all of `P^2`. A nonzero ternary quadratic therefore has no point count other than `1`, `p + 1`, and `2p + 1`. The rank-1 count is the same count as the rank-3 count.

`[P]` **Every length-4 Hankel conic has one of these counts.** The single 2×2 minor of a length-4 pair is the quadratic form on `(λ_0 : λ_1 : λ_2)` whose coefficients are the Plücker coordinates `p_{01}`, `p_{12}`, `p_{23}`, `p_{02}`, `p_{13}`, and `p_{03} − p_{12}`. These six numbers vanish together precisely when every 2×2 minor of the two syndrome rows vanishes, which is the case of parallel syndromes. An independent pair therefore gives a nonzero ternary quadratic. A split prime for `μ_8` is odd, so the count is `1`, `p + 1`, or `2p + 1`. There is no fourth count.

`[T]` **The three examples, by rank.** At `p = 17` the syndromes `(10, 14, 16, 0)` and `(14, 0, 5, 2)` give rank 3 and `18 = p + 1` points. The syndromes `(1, 1, 1, 1)` and `(9, 13, 15, 16)` give rank 2, the product `4(λ_0 + λ_1 + λ_2)(λ_0 + 9λ_1 + 13λ_2)`, and `35 = 2p + 1` points; on a complement of the radical the binary discriminant is the square `13`. The syndromes `(1, 0, 1, 1)` and `(0, 1, 1, 2)` give rank 2 and exactly one point; on the same normalization the binary discriminant is the nonsquare `14`.

`[P]` **H1 for this conic.** The count is exact: `p + 1` for rank 3, `2p + 1` for split rank 2, and `1` for non-split rank 2. A rank-1 form has the same count `p + 1`. There is no square-root error. The coefficient of `p` is `1` or `2` according to the rank and the splitting, and the non-split form contributes only the vertex, so `K` is `1` or `2`. Both linear forms have all three coefficients nonzero, so neither is a sector equation, and the pair of lines is a larger set than a sector ruling. Every weight and window larger than this conic remains open. The prize is not proved.

## The rank does not determine a larger scroll

A Hankel scroll is the common zero locus of the `2 × 2` minors of `[Λ ⋆ a | Λ ⋆ b]`. For `c = 2` there is one minor, and the count is the count of that one quadratic form. For `c = 3` there are three minors. The proposed count of a rank-`r` scroll was `p^{d−1}` times the count of a rank-`r` quadric in `P^1` or `P^2`. A complete intersection of two rank-3 quadrics in `P^2` is the comparison.

`[T]` **Three rank-3 minors.** At `N = 8`, `p = 17`, the words supported at `{0, 1}` and at `{0, 2}` have length-5 syndromes `(10, 14, 16, 0, 9)` and `(14, 0, 5, 2, 14)`. The stacked Hankel matrix of the two syndromes has rank `3`. Each of the three minors is a quadratic form of rank `3` on `P^2`, with `18 = p + 1` points. The first minor is the smooth conic already recorded. Any two of the minors meet in `4` points.

`[X]` **Not the complete-intersection count.** The three minors together have `3` points, `(1 : 11 : 8)`, `(1 : 12 : 4)`, and `(1 : 14 : 2)`. A complete intersection of two rank-3 quadrics in `P^2` has `4` points, and each pair of minors attains that number. The third quadric removes one of the four. The scroll therefore has a point count other than the complete intersection of the same rank. The rank of the key equation, which agrees with the rank of each minor, does not determine the count. The same rank as the smooth conic occurs here, so a change of rank is not what separates the two counts. H1 for a scroll cut by more than one minor does not follow. The prize is not proved.
