# Equality, and which proofs transfer

*2026-11-25. A companion to `notes/DEGREE2_LOCATOR_THEOREM_20261125.md`. The degree-`d` bound proved there is the count. The arguments below are the equality case, the radical statement that §96(s) asked of an algebraic closure, and a reading of which classical proofs cross over to this count and which stop. The prize is not proved.*

The notation is that of the companion note. `Y ⊂ F` has `n` elements, `f` has total degree at most `d`, and `B(n, q, d) = \binom{n}{q} − \binom{n−d}{q}`.

## 1. The equality case

**Theorem `[P]`.** Suppose `n ≥ q + d` and `f` vanishes on exactly `B(n, q, d)` of the `q`-subsets. Then there are distinct `α_1, …, α_d ∈ Y` and a scalar `c ≠ 0` such that, on every `q`-subset,

`f(e(P)) = c \prod_{i=1}^{d} \mathrm{ev}_{α_i}(P)`,

where `\mathrm{ev}_α(P) = \prod_{y ∈ P}(α − y)`. A maximum zero set is the family of `q`-subsets that meet a fixed `d`-set. It depends only on those `d` points.

The proof is the equality analysis of the slicing argument, read in the direction used for the Erdős–Ko–Rado theorem and for Chebyshev's equioscillation theorem: the bound is attained only when every inequality is an equality, and those equalities propagate to the base of the induction, where a univariate of degree `d` with `d` roots factors into linear terms.

Let `Z` be the zero set, and write `U = \binom{n}{q−1}`, `V = \binom{n−d}{q−1}`. The hypothesis `n ≥ q + d` gives `V ≥ q ≥ 1` whenever `q ≥ 1`. In particular `B(n, q, d) < \binom{n}{q}`, so a function with this many zeros is not identically zero.

For `q = 1` the evaluation is a univariate of degree at most `d` with exactly `d` roots in `Y`. Those roots are distinct elements `α_i ∈ Y`, and the univariate is `c \prod_i (T − α_i)`. That is the claim.

For `q ≥ 2`, return to the slice `p_S(T) = \sum_{j ≤ d} A_j(S) T^j` of the companion note. The deficit for a leading index `j < d` is `(d − j) V ≥ q`, so `q |Z| ≤ q B(n, q, d) − q` and `|Z|` would be at most the bound minus one. Equality forces the leading index to be `d`, the set `E` of slices that are the zero polynomial to have size exactly `U − V`, and `r(S) = d` for every `S ∉ E`. The coefficient `A_d` then vanishes on exactly `B(n, q−1, d)` of the `(q−1)`-subsets. The inductive hypothesis supplies distinct `α_i ∈ Y` and a scalar `c` with `A_d(S) = c \prod_i \mathrm{ev}_{α_i}(S)`. Write `B_α = \{α_1, …, α_d\}`, so `E` is the set of `(q−1)`-subsets that meet `B_α`.

Every `q`-subset `P` that meets `B_α` lies in `Z`. Indeed `q ≥ 2`, so `P` has a point `w` outside `P ∩ B_α`, and `S = P \ \{w\}` still meets `B_α`. Then `S ∈ E`, the slice `p_S` is the zero polynomial, and `f(P) = 0`. This already accounts for `B(n, q, d)` subsets, so `Z` is exactly the family of `q`-subsets that meet `B_α`.

For `S` missing `B_α` the slice has exactly `d` roots in `Y \ S`, and each such root `z` has `S ∪ \{z\} ∈ Z`, hence `z ∈ B_α`. The root set is exactly `B_α`. The slice is monic of degree `d` up to the leading coefficient `A_d(S)`, so

`p_S(T) = A_d(S) \prod_{α ∈ B_α}(T − α)`.

Both sides are zero when `S` meets `B_α`. Substituting `A_d` and comparing with `\prod_α \mathrm{ev}_α(S ∪ \{z\}) = \prod_α (α − z) \mathrm{ev}_α(S)` gives the scalar `(−1)^d c` on every `q`-subset.

The same leading-term comparison shows that the `d` points are uniquely recoverable from `Z`: they are the points that lie in every member of a maximum subfamily, or equivalently the complement `Y \ B_α` is the union of the `q`-subsets on which `f` does not vanish. Two different `d`-sets determine different families.

## 2. The gap below the bound

**Corollary `[P]`.** If `f` is not a scalar multiple of a product of `d` evaluations, then it vanishes on at most `B(n, q, d) − 1` of the `q`-subsets.

Any failure of equality drops the sliced count `q |Z|` by at least one, and `|Z|` is an integer.

The gap of one subset is sharp. At `(n, q, d) = (5, 2, 2)`, over `F_{11}`, the bound is `7` and the value `6` occurs (`experiments/locator_equality_transfers.py`). At `(6, 2, 2)` and `(7, 2, 2)` the value `B − 1` does not occur: the sliced deficit `n − q + 1 − d` is then strictly larger than `q`, which forbids a drop of one in the leading-coefficient count, and in these two cases the remaining failure mode does not restore it. That finer absence is a computation, not the general gap.

At the answer point `(n, q, d) = (129, 63, 2)` the corollary removes one configuration from the two-star. The two-star has `log₂ = 124.682` and the budget has `log₂ = 126.857`. One configuration is not a margin. The star `\binom{n−1}{q−1}`, which is the equality case at degree `1`, sits about one bit below the two-star. At the aliased quotient `(256, 126)` both the two-star and the star have `log₂` near `251`, about `124` bits over the budget. A stability theorem whose gap is one Schubert step does not reach the budget there.

## 3. The radical statement, without the closure

**Theorem `[P]`.** Suppose `n ≥ q + d` and `f(e(P)) = 0` for every `q`-subset `P ⊂ Y`. Then the polynomial `f(1, X_1, …, X_q) ∈ F[X_1, …, X_q]` is the zero polynomial. If in addition `f` is homogeneous, then `f` itself is the zero polynomial in `F[X_0, …, X_q]`.

The elementary symmetric polynomials are algebraically independent in every characteristic. The leading term of `\prod_{k=1}^{q} e_k^{a_k}`, in lexicographic order with `y_1 > y_2 > ⋯ > y_q`, is

`y_1^{a_1+⋯+a_q} y_2^{a_2+⋯+a_q} ⋯ y_q^{a_q}`,

and these monomials are distinct for distinct exponent vectors `(a_1, …, a_q)`. A nonzero polynomial in the `e_k` therefore has a nonzero leading term as a polynomial in the roots, and the expression of a symmetric polynomial through the `e_k` is unique. No integer is inverted.

Now let `F(y_1, …, y_q) = f(1, e_1, …, e_q)`. The total-degree hypothesis gives `\deg_{y_q} F ≤ d`. If `F` vanishes on every injection from a set of size `q` into `Y`, fix distinct `y_1, …, y_{q−1}`. The resulting univariate in `y_q` has degree at most `d` and has at least `n − (q − 1) ≥ d + 1` roots, so it is the zero polynomial, and each coefficient vanishes on all distinct `(q−1)`-tuples. By induction on `q` those coefficients are the zero polynomials. The case `q = 1` is the univariate statement. Hence `F` is the zero polynomial in the roots, and by the leading-term comparison `f(1, X_1, …, X_q)` is the zero polynomial.

If `f` is homogeneous of degree `d`, expand `f = \sum_{j=0}^{d} X_0^{d−j} f_j(X_1, …, X_q)` with `f_j` homogeneous of degree `j`. Then `\sum_j f_j = 0`. Homogeneous components of different degrees are independent, so each `f_j` is zero, and `f` is zero.

The threshold is sharp. For `q = 2`, `d = 2` the space of polynomials of degree at most `2` in `(e_1, e_2)` has dimension `6`. Its evaluation map on the `2`-subsets of an `n`-set in `F_5` has kernel dimension `3` at `n = 3` (`n = q + d − 1`) and kernel dimension `0` at `n = 4` (`n = q + d`). The same rank is full at `n = 5` and `n = 6`.

A `2 × 2` minor is homogeneous of degree `2`. On a quotient with `n ≥ q + 2`, if the minor vanishes on every `q`-subset then it is the zero polynomial in the locator coefficients. Section §96(s) obtained the same formal vanishing by extending scalars and using that the Vieta map is onto over an algebraic closure. The comparison above stays in `F` and uses only `n ≥ q + d`.

Combined with the dichotomy of the companion note: on one pencil, either some minor is a nonzero function, in which case the bad `q`-subsets number at most the two-star and the equality case says that a count equal to the two-star forces every nonzero minor to be a scalar multiple of one and the same `\mathrm{ev}_α \mathrm{ev}_β`, or every minor is the zero polynomial.

## 4. Degree one is Prony's condition

**Corollary `[P]`.** A nonzero linear form `\sum_{k=0}^{q} c_k e_k` attains `\binom{n−1}{q−1}` if and only if `c_k = λ (−1)^k α^{q−k}` for some `α ∈ Y` and `λ ≠ 0`. The `2 × 2` Hankel minors `c_i c_{j+1} − c_{i+1} c_j` of this sequence all vanish.

This is the equality case at `d = 1`. A univariate with one root, rewritten in the elementary symmetric basis, is an evaluation at that root, and the coefficient sequence of an evaluation is geometric. Vanishing of the Hankel minors is Prony's condition for a single exponential. It is necessary for equality and not sufficient: a geometric sequence whose ratio is not the reciprocal of a point of `Y` still has Hankel rank one, and its zero set is a proper subset of every star.

## 5. Proofs that transfer

**Erdős–Ko–Rado, in the equality direction.** The slicing proof of the degree-`d` bound is a compression: each slice is a polynomial of the same degree on a smaller set, and the count is a weighted shadow. Equality holds only when every slice is itself extremal, which is the same bookkeeping as Katona's proof that a maximum intersecting family is a star. The output is a junta on `d` points rather than a star on one point. For `d = 2` the junta is the two-star already visible in Lane G's Lemma G2.1 as the extremal quadric `\mathrm{ev}_α \mathrm{ev}_β`.

**Chebyshev equioscillation.** A univariate of degree `d` that takes the bound has `d` roots and therefore is the product of those roots. The inductive step says the multivariate extremal is assembled from that univariate with no further choice: the root set `B_α` is independent of the slice `S`. Oscillation at the base, constancy of the roots along the slices.

**The combinatorial nullstellensatz, in the form that kills a polynomial.** Alon's lemma extracts one coefficient and finds a point of a grid where the polynomial is nonzero. The argument in §3 runs the same division in the other direction: more roots than the degree, on a set of injections rather than a grid, so the polynomial is the zero polynomial. The grid is the wrong domain here. The `q`-subsets are the injections `q ↪ Y`, and the symmetric reduction is what replaces the grid. Once that reduction is made, the nullstellensatz proof gives the radical statement with no change in the arithmetic.

**Cayley–Salmon, as the structure step in the pipeline of §39.** The Guth–Katz outline in working note §39 asks for a structure theorem for the rich locus: what can carry many bad points. For a single polynomial of degree `d`, §1 is that theorem. A maximum zero set is a `d`-point junta, and the count inside the junta is the binomial `B(n, q, d)`. The pipeline's counting step, applied to this structure, is the companion note. It does not force the line to be a fold line. It forces the bad family, when it is as large as the degree permits, to be a `d`-star.

## 6. Proofs that stop

The obstructions are specific. Each of these arguments is the right shape for a different constraint, and the constraint is not the one the locator satisfies.

**Hilton–Milner stability.** The second intersecting family is smaller than the star by a definite combinatorial gap. The second zero set of a degree-`d` polynomial is smaller than the junta by one subset, and one subset is sharp. At `(256, 126)` the junta of two points and the junta of one point both lie about `124` bits over `r · 2^{−128}`.

**Nisan–Szegedy.** A boolean function of degree `d` depends on at most `d · 2^{d−1}` coordinates. As a function on the boolean cube, `e_q` has degree `q`, and a polynomial of degree `d` in the `e_k` has boolean degree up to `d q`. At `q = 63`, `d = 2` that degree is `126`, and the junta bound exceeds `n`. The Johnson-scheme degree is the right one, and it is `d`, not `d q`. The equality case is a junta of size `d` for that coarser degree.

**The sunflower lemma.** A family of `r`-sets larger than `q! s^{q}` contains a sunflower. Stirling's bound puts `63!` near `2^{296}`, above the number of `q`-subsets. The hypothesis is never satisfied inside the budget.

**Hoffman and Delsarte, on the Johnson scheme.** The ratio bound controls a set that forbids a relation of the scheme. The two-star contains pairs of every intersection size, so there is no forbidden distance to feed the linear programme. The extremal examples are scheme functions (membership of a point is a relation), and a general polynomial in the `e_k` is not: it sees the field elements, not only the intersection sizes.

**Slice rank, as in the cap-set argument.** Ellenberg–Gijswijt bound a set by writing its indicator through polynomials of low slice rank, and the saving comes from an additive constraint on top of the junta decomposition. The equality case here is already the junta decomposition. There is no further additive condition on a `d`-star. The method ends at the same binomial the slicing produced.

**Bézout.** A curve of degree `q` meets a quadric in at most `2q` points. The split locators are not that curve. They are the image of the configuration space of `q` distinct points, and the two-star lies on the quadric `\mathrm{ev}_α \mathrm{ev}_β`.

**Chevalley–Warning and Ax–Katz.** These give the residue of the number of zeros modulo a power of the characteristic. Working note §96(ff) is that computation for the incidence count: the identity is exact as a congruence and does not bound the integer. The radical statement of §3 is the substitute that stays an identity of polynomials rather than a congruence of counts.

**A Hankel shape does not forbid the junta.** The `2 × 2` minor of two shifted sequences is a polynomial of degree `2`, so the equality case applies to it. Over `F_7`, on the `2`-subsets of a `6`-set, the bound `B = 9` is attained by a Hankel minor (sequences `(1, 2, 5, 5)` and `(0, 1, 2, 5)`), and the value `15` is attained when the two sequences are proportional, which is the zero function. The sizes `10, …, 14` do not occur, which is the dichotomy, and the size `8 = B − 1` does not occur either. The Hankel condition realises both branches of the dichotomy. It does not, by itself, push a maximum zero set off the two-star.

## 7. What this leaves

The count for one polynomial is closed, including its equality case and the formal vanishing that follows from vanishing on every `q`-subset. One pencil is a `d`-star or the full binomial, and a count equal to the `d`-star is a single junta.

The aliased scale is not moved. At `M = 4096` the two-point junta on a `256`-point quotient has `log₂ = 251.200`. Knowing that a maximum family is a junta names the family; it does not shrink it. Shrinking it requires a constraint the degree does not see: the shifts of one channel sequence, applied simultaneously to every minor of the pencil, at `a = 2M + 1`. Section §96(o) measures that constraint at the edge `a = 2M` and finds captures together with a product layer of density `1/n`, not the full junta. The equality case says what a proof of that measurement has to rule out, namely a pair of evaluations, and Prony's condition says how that pair would sit inside a channel, namely as two geometric sequences. The step from a geometric sequence to the vanishing of its shifted minor at `a = 2M + 1` is not in this note.

The count in §7 is a count of supports. A line and a plane meet in a point, and many planes can meet a line at the same point. That is the next derivation.

## 8. How a line meets a plane, and the derivative on the smooth domain

A line and a plane in projective space meet in one point, or else the line lies in the plane. The census is the number of distinct meeting points, not the number of planes.

Let `γ` be the rational normal curve `γ(t) = (1 : t : … : t^q)`, and let `ℓ` be the line through the two curve points `γ(α)` and `γ(β)`, with `α ≠ β`. A point of `ℓ` is `u γ(α) + v γ(β)`. The plane cut out by a linear form `φ` meets `ℓ` where

`u φ(γ(α)) + v φ(γ(β)) = 0`.

For the secant plane of a `q`-subset `S`, the form `φ` is `Q_S(T) = ∏_{y ∈ S}(T − y)`, so `φ(γ(α)) = Q_S(α)`. The meeting point is

`(u : v) = (Q_S(β) : −Q_S(α))`.

The pair `(Q_S(α), Q_S(β))` is one vector in a rank-2 bundle on this line: the fibre is the plane of coefficients `(u, v)`, and the meeting point is the line that vector spans in the fibre. Moving the plane moves the vector. The derivative of that motion is a connection on the bundle. The computation below is that connection, written out.

**Planes through a point of the line.** If `α ∈ S` and `β ∉ S`, then `Q_S(α) = 0` and `Q_S(β) ≠ 0`, because every factor `β − y` has `y ≠ β`. The meeting equation becomes `u Q_S(β) = 0`, so `u = 0`. Every such plane meets `ℓ` at `γ(α)`. Likewise, every plane through `β` and not through `α` meets `ℓ` at `γ(β)`. If both points lie in `S`, both coefficients vanish and the whole line lies in the plane. Those supports do not determine a meeting point; every scalar lies in the plane, which is correlated agreement on that support.

So the star of planes through one point of the line is one challenge, not one challenge per plane. The two-star of supports, which is the equality case of a single minor, meets the line in two points together with the planes that contain the line.

Nothing here used the group law. Distinct points are enough for `Q_S(β) ≠ 0` when `β ∉ S`. Smoothness is the converse, and it is what fails when the domain is not separable. On `μ_n`, with `n` invertible,

`(T^n − 1)' = n T^{n−1} ≠ 0`

at every `n`-th root. The scheme `μ_n` is étale: it has no tangent vector. A plane meets the curve at `α` if and only if `α` is a foot of the plane. No intersection is hidden in a multiple root. In the prize field this holds, because `n` is a power of two and the scalar prime is odd.

**The derivative on the planes that miss both points.** Write `S = U ∪ {s}` with `α, β ∉ S`. Then

`Q_S(α) / Q_S(β) = (Q_U(α) / Q_U(β)) · (α − s)/(β − s)`.

The second factor depends only on the foot that moves. Differentiating in `s`, as a coordinate on the affine line,

`d/ds log(Q_S(α)/Q_S(β)) = 1/(s − α) − 1/(s − β)`.

The right-hand side does not contain `U`. As one foot of the plane rolls, the meeting point moves by a 1-form pulled back from that foot. The rest of the plane does not appear in the tangent. There is no extra infinitesimal freedom in the bulk of the configuration: the connection form is basic.

The form `1/(s − α) − 1/(s − β)` has residue `+1` at `α` and residue `−1` at `β`, and no other pole. Integrating from the empty set,

`Q_S(α)/Q_S(β) = ∏_{s ∈ S} (α − s)/(β − s)`.

The distinct meeting points of the planes that miss both poles are the distinct values of this product.

**The sum of the form, using smoothness.** Let `Q(T) = (T^n − 1)/(T − α)`. Then `Q(α) = n α^{n−1}`. Differentiating the identity `n T^{n−1} = Q(T) + (T − α) Q'(T)` and setting `T = α` gives `2 Q'(α) = n(n − 1) α^{n−2}`. Whenever `2n` is invertible,

`Σ_{s ≠ α} 1/(α − s) = Q'(α)/Q(α) = (n − 1)/(2α)`.

This is the same nonvanishing that makes `μ_n` étale, read as a sum. It is an identity, not a contraction. There is no vector field along the domain to feed a differential inequality: the derivative of `T^n − 1` has already said that the tangent space is zero. The 1-form has been integrated, and what it produces is the product.

**The size of the product set `[T]`.** On a generic ground set the products are all different. In `F_{65537}`, eight generic points give `20` distinct ratios on the `20` triples that miss two marked points. The same count on `μ_8`, for the chord from `1` to the smallest primitive root, is `12`. On `μ_{16}` that chord gives `565` values among the `3003` products of length `6`, with multiplicity at most `47`. On `μ_{32}` it gives `60014` values among `593775` products. At lengths `8` and `10` on that same chord the image is the whole multiplicative group, `65536 = 2^{16}` values, out of `5852925` and `30045015` subsets. Once there are more subsets than field elements, every nonzero value occurs. The collision is real, and the ceiling it hits is the field. Section 10 records the other chords. The largest length-6 image on `μ_{32}` is `62188`.

The savings are about `0.7`, `2.4` and `3.3` bits. They grow much more slowly than the binomial. A product set that loses a few bits by `n = 32` does not bring a quotient of `256` points under a budget of `2^{126.857}`.

The planes through one pole contribute one challenge each. The planes through both poles contain the line. The planes through neither pole contribute the product set, and the smooth domain does not make that set small.

The prize is not proved.

## 9. Coincidence, covariance, and what the smooth domain globalizes

A meeting point can be hit more than once. That repetition is a point coincidence. The rest of this section is the structure that organizes those coincidences: the isomorphism type of the symmetry group, the cohomology of the connection, the syzygy module of the cross factors, and the diffeomorphisms that preserve the domain. Because `μ_n` is étale, its module of derivations is zero, locally and globally. There is no infinitesimal symmetry waiting to be extended. The finite symmetries induced by the ambient line are the dihedral group derived below, and the coincidences that group accounts for are a small part of the ones that were measured.

**Coincidence is one bilinear equation.** Two planes, cut out by `Q_S` and `Q_T`, meet the secant through `γ(α)` and `γ(β)` at the same point if and only if their tractors are parallel:

`Q_S(α) Q_T(β) − Q_S(β) Q_T(α) = 0`.

The left-hand side is the wedge of the two vectors `(Q_S(α), Q_S(β))` and `(Q_T(α), Q_T(β))` in the rank-2 fibre. One bilinear equation. In the cross factors `f(y) = (y − α)/(y − β)` it reads

`∏_{y ∈ S} f(y) = ∏_{y ∈ T} f(y)`.

The factor `f` is a Möbius transformation in the foot `y`, so it is injective: `f(y) = f(z)` forces `y = z`. A coincidence therefore exchanges at least two feet on each side. Every colliding pair measured below has symmetric difference at least `4`.

On a generic ground set the resulting map from subsets to meeting points is bijective, an isomorphism onto its image. Eight generic points of `F_{65537}` give `20` distinct ratios on `20` triples. On `μ_n` the same map has fibers of size greater than `1`. The smooth domain is where the isomorphism fails.

**The ambient automorphisms are the dihedral group `[P]`.** Let `n ≥ 2` be invertible, and let `g(z) = (az + b)/(cz + d)` permute `μ_n`. Then `(az + b)^n − (cz + d)^n` vanishes at the `n` distinct points of `μ_n`. It is not the zero polynomial, since that would make `az + b` a scalar multiple of `cz + d`. A nonzero polynomial with `n` distinct roots has degree at least `n`, and this one has degree at most `n`, so

`(az + b)^n − (cz + d)^n = κ (z^n − 1)`.

The coefficient of `z^{n−1}` is `n (a^{n−1} b − c^{n−1} d)`, and it vanishes. The coefficient of `z^{n−2}` is `C(n, 2) (a^{n−2} b^2 − c^{n−2} d^2)`. In any field where `2n(n − 1)` is invertible, `C(n, 2)` is invertible too, and both coefficients vanish:

`a^{n−1} b = c^{n−1} d`, `a^{n−2} b^2 = c^{n−2} d^2`.

If `a` and `c` were both nonzero, the first relation would give `d/b = (a/c)^{n−1}` after ruling out `b = 0` (which would force `d = 0` and a zero determinant). Substituting into the second relation forces `(a/c)^n = 1` and then `ad = bc`. So `c = 0` or `a = 0`. The scalar prime and `F_{65537}` both invert `2n(n − 1)` for every `n` a power of two that occurs here.

If `c = 0`, then `b = 0` and `g(z) = ζ z` with `ζ ∈ μ_n`. If `a = 0`, then `d = 0` and `g(z) = ζ / z` with `ζ ∈ μ_n`. These `2n` maps are distinct, and every Möbius transformation preserving `μ_n` is one of them. The group is the dihedral group of order `2n`. In `F_{65537}` the count of three-point frames that extend to such a map is exactly `2n`, for `n = 4, 8, 16`. A Möbius transformation is determined by three points, so a local projective frame always extends to a global map of the line. It preserves `μ_n` only for these `2n` frames, out of `n(n − 1)(n − 2)`.

The diffeomorphisms of the affine line are the degree-1 maps `z ↦ az + b`. Inside the dihedral group those are precisely the rotations `z ↦ ζ z`, a cyclic group of order `n`. The inversions move `∞` and are not morphisms of the affine line. Covariance under diffeomorphisms of the line is covariance under this cyclic group.

**The stabilizer of a secant `[P]`.** Fix poles `α ≠ β` in `μ_n`. The rotation `ζ z` preserves the set `{α, β}` only in the trivial way, or, when `n` is even and `β = −α`, by the half-turn `z ↦ −z`. The inversion `z ↦ αβ / z` swaps the two poles for every pair. When the poles are antipodal there is one further inversion, `z ↦ α^2 / z`, and it fixes both poles. So the stabilizer has order `2` for a general chord and order `4` for the antipodal chord. Both orders were checked on `μ_8` and `μ_{16}` for every chord.

**How the stabilizer acts on challenges.** For the swap `g(z) = αβ / z`,

`f(g(y)) = (α/β) / f(y)`,

and therefore

`λ(g(S)) = (α/β)^q / λ(S)`.

The set of meeting points is stable under `λ ↦ c^q / λ`. This pairs points of the line. Two paired values are the same point only when `λ^2 = c^q`. On the antipodal chord the extra involution multiplies every cross factor by `−1`, so it preserves the challenge of `S` when `q` is even and `S` is not invariant. That is a real coincidence coming from a symmetry.

It is a small one. On `μ_{16}`, for products of length `6`, the adjacent chord has `6` colliding pairs related by the stabilizer and `17245` colliding pairs that are not. The antipodal chord has stabilizer order `4`, `1556` symmetry pairs, and `39357` other pairs. The largest fiber there has size `71`. An orbit under a group of order `4` has size at most `4`, so a fiber of size `71` is not an orbit. The same gap appears on the adjacent chord: fibers of size `47`, stabilizer of order `2`.

**Cohomology of the connection.** On the affine line with the two poles removed, the connection form is a derivative:

`1/(s − α) − 1/(s − β) = d/ds log((s − α)/(s − β))`.

Its de Rham class is zero. There is no period to obstruct the integral, and the integral is the product already used in §8. Vanishing of this class is the reason the meeting coordinate is a single-valued function.

The two linear forms `T − α` and `T − β` are coprime, so they are a regular sequence. Their Koszul cohomology vanishes in positive degree. Two distinct poles impose independent conditions. A plane through both poles contains the whole secant, and there is no further degeneracy hidden in a higher syzygy of the two pole equations.

**The syzygy module of the cross factors.** Summing discrete logarithms gives a homomorphism of abelian groups

`⊕_{y ≠ α, β} Z · e_y  →  F^×`, `e_y ↦ f(y)`.

A coincidence of two subsets is an element of the kernel whose coefficients lie in `{-1, 0, 1}` and whose positive support has size `q`. The kernel is the syzygy module of the factors. Since the target is finite, this kernel has rank `n − 2` whenever the image of the map is finite, which it is. A large syzygy module is a large supply of relations. The square-free slice of weight `q` is a different, smaller question, and it is the one the census asks.

The cokernel is the obstruction to the factors generating `F^×`. It is a cyclic group of order equal to the gcd of the discrete logarithms of the `f(y)`. On `μ_{16}` that gcd is `1` for every odd chord and `2` for every even chord, so the products lie in `F^×` or in its unique subgroup of index `2`. On `μ_{32}` the gcd is `1` for every one of the `16` chords. At that size the cokernel is trivial: there is no character left that could confine the products to a proper subgroup. The length-6 image is not itself a subgroup either. `565` does not divide `2^{16}`, and `62188` does not divide `2^{16}`.

**The image depends on the chord `[T]`.** Label the chord by `β = ζ^k`, with `ζ` the smallest primitive `n`-th root in the field and `α = 1`. In `F_{65537}` the number of distinct length-6 products on `μ_{16}` is

| `k` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| image | 565 | 914 | 565 | 654 | 565 | 914 | 565 | 242 |

out of `3003` subsets. The antipodal chord is the small one. On `μ_{32}`, out of `593775` subsets, the sixteen images are

`60014, 62188, 57270, 59134, 58201, 60886, 55292, 55200, 54850, 58066, 55474, 61878, 57662, 61274, 56129, 23300`.

The largest is `62188`, on the chord `k = 2`. The smallest is `23300`, on the antipodal chord. Odd chords are not equal to each other: `60014` and `57662` are both primitive chords. A law that the image depended only on the class of `k` in `(Z/n)^×` holds for these tables at `n ≤ 16` and already fails at `n = 32`.

The saving against the binomial, on the largest chord, is about `3.3` bits. On the antipodal chord it is about `4.7` bits. The stabilizer contributes coincidences counted in the tens or the thousands of pairs, against colliding pairs counted in the tens of thousands, and it never mixes two different values of `λ` into one challenge. The diffeomorphism group preserving the domain has order `n`. The subgroup preserving a secant has order `2` or `4`.

A finite group of that order, acting on a fixed secant, leaves the product set at the size measured above. At `n = 32` that size is still `62188` on the chord an upper bound has to survive.

The prize is not proved.

## 11. The smooth fibre sees the whole remainder

The steps still open are the aliasing cutoff for a general pencil, the number of families on one line, and the supports that fill no fibre. They are three conditions on one object. The object exists because the fibre is smooth.

**The isomorphism `[P]`.** Let `M` be invertible in `F` and let `μ_M ⊂ F^×`. The fibre `F_y = x_y μ_M` is the zero scheme of `X^M − y`. Its derivative is `M X^{M−1}`. On the fibre `x^M = y ≠ 0`, so `M x^{M−1} ≠ 0`. The fibre is `M` distinct points. The character matrix `C_{ρ,t} = ζ^{ρ t}` satisfies `C^* C = M I`, so it is invertible, and the inverse divides by `M`. If

`Ŵ_y(ρ) = Σ_{x ∈ F_y} U(x) x^ρ`,

then

`U(x_y ζ^t) = M^{−1} Σ_ρ Ŵ_y(ρ) (x_y ζ^t)^{−ρ}`.

Every function on the fibre is a unique `M`-tuple `(Ŵ_y(ρ))_ρ`. A full fibre is a function. A hole pattern is a function. A spread support, which meets the fibre in a proper subset, is a function. The quotient point `y` carries the whole fibre in these `M` coordinates. The word `U` on `μ_N` is exactly `M` functions `W_ρ` on `μ_{N/M}`, with `W_ρ(y) = Ŵ_y(ρ)`.

The same matrix identity says what fails when the fibre is not smooth. If `M = 0` in the field, then `C^* C = 0` and `M x^{M−1} = 0`. The roots of `X^M − 1` are not simple, and a hole is not a free coordinate. Smoothness is the statement that the holes are coordinates of the same tuple as the full fibre.

**What the frequencies see `[P]`.** On one fibre, the Fourier transform of the constant function `1` is `M` at frequency `0` and `0` at every other frequency. The Fourier transform of a point mass is a monomial in `ζ`, hence nonzero at every frequency. A full fibre excites one channel. A single occupied point of a fibre excites every channel.

**The window is the interlacing `[P]`.** The syndrome identity `s_{ρ+Mk} = Σ_y y^k W_ρ(y)` says that row `ρ + Mk` is the moment of order `k` of the single quotient function `W_ρ`. The `a` rows of the window are these moments. The number of conditions on `W_ρ` is the number of `j ∈ {0, …, a − 1}` with `j ≡ ρ (mod M)`, which is `⌊(a − 1 − ρ)/M⌋ + 1`. At `a* = 8193` the hit vectors are:

- `M = 8192`: residue `0` is hit twice, and residues `1, …, 8191` once.
- `M = 4096`: residue `0` is hit three times, residues `1, …, 4095` twice, and no residue is hit once.

A constant-row family needs a residue that is hit once. The Planck window has such residues. The sub-Planck window does not. For a general pencil the same hit vector is the whole window: every condition the excess imposes is a condition on one of the `M` functions. A second family is a second rank-1 pattern of this interlacing. A hole is a coordinate of the same functions, recovered by the inverse above. The factor `M` in the hole residue of §96(bb) is the derivative `M x^{M−1}`; it is present exactly when the fibre is smooth, so the hole term stands in the same identity as the full-fibre term.

The coupling does not disappear. The inverse Fourier mixes the `M` functions inside each fibre, so the conditions on a general pencil do not factor into `M` independent quotient problems. The constant-row case is the case in which every function but one vanishes. The general case is the coupled system on the same tuple. Aliasing, a second family, and a spread support are visible there together. Evaluating the coupled system is the remainder of the proof.

The discriminant `Δ_N` is not a discriminant of the domain. Over `Z[1/M]` the group scheme `μ_N` is étale, and the scalar prime is odd, so the domain is smooth at `r`. A prime that increases the number of bad challenges divides the discriminant of the rank locus of `(W_ρ)`, an equation in the functions on the quotient.

The prize is not proved.

## 12. The window crops the axis; the prime splits the mirror planes

The linear algebra at infinity and the linear algebra at `r` begin with the same character lines. The window and the prime then act on different parts of that decomposition.

**The lines `[P]`.** Let `N = 2^{20}`. The scalar prime has `v_2(r − 1) = 32`, so `N` divides `r − 1`. The prime is odd, so `N` is invertible in `F_r`. Thus `X^N − 1` splits into distinct linear factors over `F_r`, and the group algebra of `μ_N` is the sum of the character lines `χ_ρ`. Over `C` the same polynomial splits into the same formal factors. Section 11 applies at `r`: the prime does not collapse a character line and does not collapse a smooth fibre.

**The mirror `[P]`.** Complex conjugation sends `χ_ρ` to `χ_{−ρ}`. Off the two real characters `ρ ∈ {0, N/2}`, the two lines form a real plane. The place at infinity acts as the residue `−1`, and its Frobenius is this mirror. The prize prime acts as the residue `+1`: `r ≡ 1 (mod N)`, so the Frobenius of `r` fixes every point of `μ_N` and every character line stays a line over `F_r`. The dihedral mirror `z ↦ 1/z` remains a symmetry of the embedded domain. It is not the Frobenius. Reduction at `r` adds no identification between `χ_ρ` and `χ_{−ρ}`.

Packet `ρ` is the span of `χ_{ρ + Mk}`. The mirror sends packet `ρ` to packet `M − ρ` and reverses the order of moments inside the packet, and it preserves packet `0`. Conjugation determines the value of a real word on packet `M − ρ` from its value on packet `ρ`. Over `F_r` the two packets are independent coordinates of the `M`-tuple in section 11.

**The window is the mirror-equivariant crop `[P]`.** Write `a − 1 = q M + s` with `0 ≤ s < M`. Residue `ρ` is hit `q + 1` times when `ρ ≤ s` and `q` times when `ρ > s`. This hit vector equals its mirror for every residue if and only if `s = 0` or `s = M − 1`. In the first case only the axis is hit `q + 1` times. In the second every residue is hit `q + 1` times. If `0 < s < M − 1`, then residue `1` is hit `q + 1` times and residue `M − 1` is hit `q` times.

At `a* = 8193` one has `s = 0` for both dyadic scales in the staircase: `M = 8192` gives `q = 1`, and `M = 4096` gives `q = 2`. The extra row sits on the unique packet fixed by the archimedean mirror, and every mirror pair of packets receives the same number of rows. A length with `0 < s < M − 1` would give `ρ` and `M − ρ` different numbers of rows. The prize length does not.

On the quotient of `128` points, the moment forms of orders `0, …, h_ρ − 1` are independent: they are rows of a Vandermonde matrix on distinct points, and `h_ρ ≤ 2 ≤ 128`. The window cuts packet `0` to codimension `2` and every other packet to codimension `1`. The spaces of quotient functions the window does not read have dimensions `126` and `127`. At `M = 4096` the quotient has `256` points, and the same count gives dimensions `253` and `254`.

Inside the axis packet the two kept moments are not a mirror pair. Moment `0` is fixed by `k ↦ −k`. Moment `1` is paired with moment `127`, and moment `127` lies outside the window. The extra row is the moment whose mirror partner the crop has removed.

**The budget cuts between the same two integers `[T]`.** A count `σ` is under the budget when `σ · 2^{128} ≤ r`. The prime satisfies `2^{254} < r < 2^{255}`. Hence `σ = 2^{126}` is under the budget and `σ = 2^{127}` is over it. The `126`-count sits `log_2 r − 254` bits under the line and the `127`-count sits `255 − log_2 r` bits over it. Both gaps lie strictly between `0` and `1` and sum to `1`. Every prime of bit length `255` cuts the dyadic lattice in this same integer gap. The particular prime decides only the fraction.

**The two uses of `126` are different readings `[X]`.** One is the dimension of the functions on the axis packet that the window does not see. The other is a cardinality of challenges. The identification of that unseen space with a set of challenges is not proved, and the coupled system of section 11 is not evaluated.

**Where `r` adds linear relations `[P]`, gates `[T]`.** Let `n = 2^v` with `v ≥ 2`, write `h = n/2`, and let `ζ` be a primitive `n`-th root of unity. For `η = ζ^d`,

`Σ_{k=0}^{n−1} η^k = n` if `η = 1` and `0` otherwise, and `Σ_{k=0}^{n−1} (−η)^k = n` if `η = −1` and `0` otherwise.

The sum over odd `k` is half the difference, so `Σ_{g odd} ζ^{g d}` equals `h` when `n` divides `d`, equals `−h` when `d ≡ n/2 (mod n)`, and equals `0` otherwise. For a coefficient vector of length `h`, no two indices differ by `n/2`, and therefore

`(1/h) Σ_{g odd} |Σ_{b < h} c_b ζ^{g b}|^2 = Σ_{b < h} |c_b|^2`.

If a prime above `r` divides `α = Σ_{b < h} c_b ζ^b` and `2^v` divides `r − 1`, the field norm of `α` is at least `r`. The AM–GM inequality on the `h` embeddings yields `Σ |c_b|^2 ≥ r^{2/h}`.

At the Planck quotient, `v = 7` and `h = 64`, and `r^{2/64}` lies strictly between `249` and `250`. Every vector with entries in `{−1, 0, +1}` has square-mass at most `64`, below the gate. A linear relation of that shape over `F_r` is already a linear relation over `Q(ζ_{128})`. At the sub-Planck quotient, `v = 8` and `h = 128`, the gate lies strictly between `15` and `16`. The inequality says nothing about a trit vector of mass `16` or more. Short sums on the Planck quotient keep the linear algebra of infinity. The sub-Planck packets are where a relation over `F_r` can fail to lift.

The domain stays smooth at `r`. A relation the prime adds is a relation among the quotient functions `W_ρ`.

The prize is not proved.

## 13. A two-moment line meets Γ at its feet, and meets another line off Γ

The assumption that would close the image is that a moment sequence coming from a smooth fibre meets the two-moment condition only on the rulings through the rational normal curve. The assumption is false. Sizes `1` and `2` do not occur, a secant contributes exactly its two feet, and an explicit involution produces a whole line of exterior points.

**The model.** Let `μ_n ⊂ F^×` with `n` invertible, and let `C` run through a `2`-dimensional space of functions on `μ_n`. For a `q`-subset `P` write `Q_P(T) = ∏_{s ∈ P}(T − s)`. The two rows of one packet are

`Σ_y C(y) Q_P(y) = 0`, `Σ_y C(y) y Q_P(y) = 0`.

`Q_P` vanishes on `P`, so both sums run over the complement. Write `U = {y ∉ P : C(y) ≠ 0}`. A point of `Γ` is a function supported at one point of `μ_n`. A secant of `Γ` is the span of two point masses. This is the window of a packet that is hit twice: the Planck axis, and every non-axis packet at the sub-Planck scale. The sub-Planck axis is hit three times, and the third row is a different equation, treated below.

**Sizes 1 and 2 do not occur `[P]`.** If `|U| = 1`, at a point `g`, the first equation is `C(g) Q_P(g) = 0`. Smoothness gives `Q_P(g) ≠ 0`, so `C(g) = 0`. If `|U| = 2`, at `g` and `h`, the coefficient matrix has determinant `(h − g) C(g) C(h) Q_P(g) Q_P(h)`. Each factor is nonzero. The only solution is zero.

**A secant contributes its two feet `[P]`.** For `C = λ_0 δ_g + λ_1 δ_h` the same determinant is `(h − g) Q_P(g) Q_P(h)`. Both factors nonzero excludes a solution. Both zero means `{g, h} ⊂ P`, and every `(λ_0 : λ_1)` works: the line lies in the plane. Exactly one zero forces the opposite coefficient to vanish, and the surviving point of the line is the foot that lies in `P`. The image has size `2`. The supports through one foot share that one point of the line.

**The mirror line `[P]`.** Let `a ≠ b` and let `σ(z) = ab/z`. For `s ≠ a, b`,

`(b − s)/(a − s) · (b − σ(s))/(a − σ(s)) = b/a`.

The two factors on the left are `w(s)` and `w(σ(s))`, and the `s`-dependence cancels. A union `P` of `r` such orbits, disjoint from `{a, b}`, therefore satisfies `Q_P(b)/Q_P(a) = (b/a)^r`. For any third point `c` outside `P ∪ {a, b}`, the points `[1/Q_P(a) : 1/Q_P(b) : 1/Q_P(c)]` lie on the line `a^r X = b^r Y`. The Vieta weights `ω(a) = b − c`, `ω(b) = c − a`, `ω(c) = a − b` are fixed and nonzero. Multiplying coordinates by them is a collineation, so the functions `f(y) = ω(y)/Q_P(y)` on `{a, b, c}`, extended by zero, lie on one line in the space of functions on those three points. Each such `f` has `|U| = 3` and satisfies the two moment equations, because `Σ ω(y) = 0` and `Σ y ω(y) = 0`. The support is three geometric sequences. These points do not lie on `Γ`.

On `μ_n` with `n` even and at least `8`, take `a = 1`, `b = ζ`, `c = ζ^2`. Then `σ(z) = ζ/z`. The orbit of the third pole meets the complement in the single point `ζ^{−1}`, and the remaining complement is `m = n/2 − 2` free orbits. The unions of `r` free orbits are `C(m, r)` subsets of size `q = 2r`, and every one of them lies on this line. At the sub-Planck quotient `n = 256` one has `m = 126`, so a line of two-moment challenges carries the `C(126, 63)` orbit unions of size `126`.

**A third moment rejects the same functions `[P]`.** For the same weights,

`Σ ω(y) y^2 = (a − b)(a − c)(b − c)`,

which is nonzero when `a`, `b`, `c` are distinct. The identity is independent of `P`: the factor `Q_P` cancels out of `Σ f(y) Q_P(y) y^k`, leaving `Σ ω(y) y^k`. The sub-Planck axis asks for moments `0`, `1`, and `2`, so a three-atom function of this form is not a challenge of that packet. A packet hit twice asks only for moments `0` and `1`.

**One defect is an identity `[P]`, and it is the only triple of its shape at the tested orders `[T]`.** With the same poles and `n` even, `n ≥ 16`,

`w(ζ^3) w(ζ^4) w(ζ^{n/2 − 1}) w(ζ^{−1}) = ζ^2`.

Write `w(ζ^k) = ζ (1 − ζ^{k−1})/(1 − ζ^k)`. The product of the four weights contributes `ζ^4`, the factors `(1 − ζ^3)` cancel, and `(1 − ζ^2)/(1 − ζ^4) = 1/(1 + ζ^2)`. The two factors at exponents `n/2` and `n` multiply to `(1 + ζ^2)/ζ^2`, because `ζ^{n/2} = −1`. What remains is `ζ^2`. For the orientation that takes the smaller index on each orbit `{k, 1 − k}`, this is the orbits of `3`, `4`, and `n/2 − 1`, together with the leftover index `n − 1`. At `n = 16, 32, 64` that triple is the only smaller-index triple with product `ζ^2`. At `n = 256` it is one of six: `(3, 4, 127)`, `(4, 40, 76)`, `(15, 74, 102)`, `(32, 73, 122)`, `(44, 95, 110)`, `(75, 103, 112)`.

The line contains more than the orbit unions. An unbalanced selection of orbits can have the same product. The smallest shapes seen are three orbits taken from one side and one from the other, and three taken from one side together with the leftover point. The second shape is the identity above. Adding free orbits to such a seed stays on the same line, because each full orbit multiplies the product by `b/a`.

**Census `[T]`.** In `F_65537`, with poles at powers `0, 1, 2` of the least primitive `n`-th root, the table is `(orbit supports, supports on the line, distinct points)`.

| `n` | `q` | orbits | on the line | distinct |
|---|---|---|---|---|
| 16 | 2 | 6 | 6 | 6 |
| 16 | 4 | 15 | 18 | 18 |
| 16 | 6 | 20 | 27 | 27 |
| 16 | 8 | 15 | 20 | 20 |
| 16 | 10 | 6 | 7 | 7 |
| 32 | 2 | 14 | 14 | 14 |
| 32 | 4 | 91 | 102 | 102 |
| 32 | 6 | 364 | 490 | 482 |
| 32 | 8 | 1001 | 1667 | 1584 |
| 32 | 10 | 2002 | 4081 | 3695 |
| 32 | 12 | 3003 | 7140 | 6175 |
| 32 | 14 | 3432 | 8827 | 7473 |
| 64 | 2 | 30 | 30 | 30 |
| 64 | 4 | 435 | 477 | 474 |
| 64 | 6 | 4060 | 5864 | 5515 |

At `(32, 14)`, the middle binomial of the `14` orbits, the line has `8827` supports and `7473` distinct points against `C(14, 7) = 3432` orbit unions. Distinctness fails inside the orbit unions themselves: `999` of `1001` at `14` orbits choose `4`, `3364` of `3432` at choose `7`, `433` of `435` at `30` orbits choose `2`, `3907` of `4060` at choose `3`, and `21934` of `27405` at choose `4`.

On `μ_8` the maximum depends on the field at one place. Over `F_17`, every `3`-pole pencil (`17192` lines) has no solution of size `1` or `2`. The maxima `(geometric, capture, exterior, forbidden)` are `(2, 3, 4, 0)`, `(2, 3, 4, 0)`, `(2, 3, 5, 0)` and `(2, 3, 1, 0)` at `q = 2, 3, 4, 5`. Over `F_65537` the maximum number of collinear Vieta points of one triple is `3, 4, 5, 1` at those same `q`. The exterior count at `q = 2` moves, from `4` to `3`. The vanishing of sizes `1` and `2` does not move.

**The degree-1 bound on this line does not fit `[P]`.** The condition `Q_P(b) = (b/a)^{q/2} Q_P(a)` is linear in the elementary symmetric coordinates of `P`. The coefficient of `e_0` is `b^q − (b/a)^{q/2} a^q`, which is nonzero when the order of `b/a` does not divide `q/2`. The degree-`1` locator theorem then bounds the supports on the line by `C(|Ω| − 1, q − 1)`, where `Ω` is the complement of the three poles. For the sub-Planck shape, `|Ω| = 253` and `q = 126`, and `C(252, 125) · 2^{128}` exceeds `r`. The orbit decomposition is a special feature of this linear form. The general degree-`1` bound does not put the line under the budget.

**Where the budget stands `[T]`.** `C(126, 63) · 2^{132} < r < C(126, 63) · 2^{133}`. The orbit supports alone sit strictly between `4` and `5` bits under the budget: `log₂ C(126, 63) = 122.183`, and the margin against `log₂ r − 128` is `4.674` bits. Collisions make the image of those particular supports smaller than the binomial. Defect subsets make the whole line larger, and at every computed `q ≥ 4` the line is strictly larger than the orbit binomial. The binomial is not an upper bound on the image. A proved estimate that would place every two-moment line under the budget is not in this section.

The prize is not proved.

## 14. The Planck cutoff is one quantum on the axis

The window length `a* = 8193` meets the dyadic tower at `M = 8192`. That meeting is the Planck scale. One octave coarser, the window misses packets. One octave finer, every packet is hit at least twice, and the singly-hit residues, which are where a constant-row family can live, are gone.

**The integers, and what kind of number each is `[P]`.** Write `N = 2^{20}` and `a* − 1 = 8192`.

At `M = 2^{14} = 16384`, one has `a* − 1 = 0 · M + 8192`. Residues `0, …, 8192` are hit once and residues `8193, …, 16383` are never hit: `8193` packets seen once, `8191` packets not seen, and no packet hit twice.

At `M = 2^{13} = 8192` the quotient has `2^7 = 128` points and the fibre has `2^{13}` points. Residue `0` is hit twice and every other residue once. The spaces of quotient functions the window does not read have dimensions `128 − 2 = 126` and `128 − 1 = 127`.

At `M = 2^{12} = 4096` the quotient has `256` points. Residue `0` is hit three times and every other residue twice. The free orbits of `z ↦ ζ/z` on that quotient, once two orbits have been used as poles, number `256/2 − 2 = 126`.

Thus `128 − 2 = 256/2 − 2`. The unread dimension on the Planck axis and the number of free image-pairs one octave below are the same integer, because one fold doubles the quotient and halving the double returns `128`. Section 12 records that the shared integer does not identify a kernel with a set of challenges.

**Bits, qubits, and the subspace `[D]`.** The integer `126` is three objects.

As a dimension, it is the dimension of a linear subspace of functions on a `128`-point quotient: the functions orthogonal to moments `0` and `1`. A wavefunction on that quotient is a vector of length `128`. The window is the projection onto two coordinates. The orthogonal complement has dimension `126`.

As a qubit register, the same integer counts free orbits one octave down. Each orbit is one qubit, recording whether the image pair fired. The pure unions of `63` orbits out of `126` are the weight-`63` slice of that register, a set of cardinality `C(126, 63)` with `log₂ = 122.183`.

As accessible information, one system whose state space has dimension `126` carries at most `log₂ 126` bits. Since `2^6 ≤ 126 < 2^7`, that cap lies strictly between `6` and `7` bits. The budget `log₂ r − 128` lies strictly between `126` and `127` bits. The cap on one wavefunction in the unread space and the entropy allowed to the list are different scales. The list allowance is the logarithm of the dimension of the `126`-qubit register.

The domain is a `20`-qubit register for the cyclic group of order `2^{20}`, the bits of a discrete logarithm. The Planck fold splits the register into a `13`-qubit fibre and a `7`-qubit quotient, and `13 + 7 = 20`. The identity `C^* C = M I` is the unitarity of the Fourier transform on the fibre. A constant function on the fibre is the outcome in which all `13` frequency qubits read `0`. A point mass is the flat superposition, nonzero at every frequency.

**Energy is the moment index `[D]`.** Moment `k` of packet `ρ` is the amplitude at frequency `ρ + kM`. At the Planck scale the window keeps the ground state of every packet and one further quantum, of frequency `M`, on the axis alone. The archimedean mirror pairs that quantum with a mode the crop has removed. One octave below the cutoff the axis carries frequencies `0, M, 2M` and every other packet carries `0` and `M`. The third quantum is the first one whose amplitude on the Vieta weights of section 13 is `(a − b)(a − c)(b − c)`, which is nonzero.

**The gate falls by a square root per octave `[P]`.** The archimedean bound of section 12 is `r^{1/32}` at the Planck quotient and `r^{1/64}` one octave below, and the second is the square root of the first. The integer brackets are `(249, 250)` and `(15, 16)`. The square of the coarser bracket is `(225, 256)`, which contains `(249, 250)`. A trit vector of squared mass at most `64` lies under the Planck gate, so a linear relation of that shape over `F_r` is already a relation over `Q(ζ_{128})`. One octave down the gate lies between `15` and `16`, and a trit vector of mass `16` can meet it.

**Entropy, the fold, and the Landau truncation `[D]`.** The budget is an entropy. The field has `log₂ r` bits, the soundness parameter spends `128` of them, and the remainder lies strictly between `126` and `127`. The entropy of the pure orbit register is `122.183` bits, which is `4.674` bits under that remainder.

A fold-symmetric line at octave `j` has counting entropy `log₂ L_j = b − D/2^j`: the deficit `D` below the counting bound halves at every doubling of the fold. On the decoder side the same halving starts at the Johnson radius `1 − √ρ`, the radius of one fold, and each further doubling of the block halves the gap from that radius to capacity. The Landau series of the counting problem is an expansion in a fugacity whose coefficients are the moments of a phase on `μ_N`. The Planck window keeps the constant term of every packet and the first cumulant of the axis. The sub-Planck window keeps the second cumulant of the axis. Johnson's bound is the loss of a gap in the pair cumulant, the `2 × 2` Gram matrix of two supports, once a typical overlap meets the window. That series does not see the divergence of `log L` at capacity. The divergence sits one exponential above a Landau expansion, and the fold is the renormalization step that moves toward it. The entropy remainder pays for on the order of `22` such steps, a few bits each. The domain has `20` dyadic digits, and the window integrates out `13` of them in the Planck fibre. The number of folds the entropy can pay for and the number of folds the window resolves are different numbers.

**Images `[D]`.** The involution `z ↦ ab/z` places an image of each lamp. The connection form of section 8 changes sign under the involution, because the product of the two weights is the constant `b/a`. A pair therefore carries no relative entropy. Its qubit records only whether the pair fired. The image of the challenge map is the other image: the set of meeting points. Where the form cancels, the derivative of the meeting point vanishes and many masks determine one challenge. The entropy lost there is a caustic. At the orders computed in section 13 that loss is smaller than a bit, while the defect masks that are not orbit unions add more than a bit, and neither quantity is evaluated at the `256`-point quotient.

The prize is not proved.

## 15. Faithful transport

The mechanism is one nonvanishing. If `n` is invertible, then `T^n − 1` is separable, the fibre maps `x ↦ x^M` are finite étale, and functions on `μ_n` are exactly `M`-tuples of functions on the quotient. A geometric progression of roots is a coset of a subgroup precisely when its length is the order of its ratio, and the power sums of a coset are a character sum. The same nonvanishing says that a longer support has Vandermonde rank equal to its size, so the coset law is the rank-one case.

**Separability `[P]`.** Let `n` be invertible in `F`. Suppose a prime of `F[T]` divides both `T^n − 1` and its derivative `n T^{n−1}`. A common root `α` in a splitting extension would satisfy `α^n = 1` and `n α^{n−1} = 0`. Then `α ≠ 0`, so `n = 0`, which is excluded. The two polynomials are coprime. Therefore `T^n − 1` is separable. In a splitting field it has `n` distinct roots, and the module of Kähler differentials of `F[T]/(T^n − 1)` is generated by `dT` subject to `n T^{n−1} dT = 0`. Both factors `n` and `T` are invertible on the roots, so `dT = 0`. The tangent space of `μ_n` is zero.

The same argument with `X^M − y`, for `y ≠ 0` and `M` invertible, shows that every fibre of `x ↦ x^M` is reduced of degree `M`.

**Inversion `[P]`.** Let `M` divide `n`, let both roots of unity split in `F`, and let `ζ` be primitive of order `M`. Index a fibre `x^M = y` by `x_y ζ^t`. For `U` a function on `μ_n` set

`W_ρ(y) = Σ_{t=0}^{M−1} U(x_y ζ^t) (x_y ζ^t)^ρ`,

and in the other direction

`U(x_y ζ^t) = M^{−1} Σ_{ρ=0}^{M−1} W_ρ(y) (x_y ζ^t)^{−ρ}`.

Substitute the first into the second. The inner sum over `ρ` is

`Σ_{ρ=0}^{M−1} ζ^{(s−t)ρ} = M`

if `s ≡ t (mod M)`, and `0` otherwise. Division by `M` is legal because `M` is invertible, and the right-hand side collapses to `U(x_y ζ^t)`. The two maps are inverse. Hence

`Fun(μ_n) ≅ ⊕_{ρ=0}^{M−1} Fun(μ_{n/M})`.

A function is a pullback along `x ↦ x^M` if and only if `W_ρ = 0` for every `ρ ≠ 0`: the forward formula then reads `U(x) = M^{−1} W_0(x^M)`.

On the ambient line the same integer `M` is the chain rule. For `φ(z) = z^M`,

`dφ/φ = M dz/z`.

Multiplication by `M` is an isomorphism of the cotangent line of `G_m`. Restricting to the torsion subscheme kills that line, which is the computation of the previous paragraph, and the functions survive as the `M` coordinates above. Section 11 records the isomorphism. The identities here are its proof.

**Subgroups `[P]`.** Let `n = 2^v` with `v ≥ 0`, and assume `μ_n` splits into `n` distinct roots. For `0 ≤ j ≤ v` the polynomial `X^{2^j} − 1` divides `X^n − 1` and is separable, so

`G_j = {x ∈ μ_n : x^{2^j} = 1}`

has order `2^j`. These groups are nested. Let `H` be any subgroup, and let `2^a` be the largest order of an element of `H`. Then `H` contains `G_a`. Every element of `H` satisfies `x^{2^a} = 1`, so `H ⊂ G_a`. Thus `H = G_a`. Every subgroup is one term of the fold tower.

**Progressions and cosets `[P]`.** Let `α, ρ ∈ μ_n` and let the order of `ρ` be `m`. The set `{α ρ^j : 0 ≤ j < m}` has `m` distinct points and equals the coset `α ⟨ρ⟩`. A shorter progression, of length `ℓ < m`, is a proper subset of that coset. Its annihilating polynomial `∏_{j<ℓ} (T − α ρ^j)` is separable of degree `ℓ`. No polynomial of lower degree vanishes on those `ℓ` points, so the sequence of power sums `Σ_{j<ℓ} (α ρ^j)^k` satisfies no linear recurrence of order less than `ℓ`.

**Power sums of a coset `[P]`.** Let `H = G_d`, of order `m = 2^d`, and assume `m` is invertible in `F`. For `α ∈ μ_n` and any integer `k`,

`Σ_{x ∈ α H} x^k = α^k Σ_{h ∈ H} h^k`.

The inner sum is the sum of the character `h ↦ h^k`. It equals `m` if `h^k = 1` for every `h ∈ H`, and equals `0` if the character is nontrivial. The exponent of `H` is `m`, so the character is trivial if and only if `m` divides `k`. Therefore the coset sum equals `m α^k` when `m | k`, and equals `0` otherwise. Both values are nonzero in the first case, since `m` and `α` are invertible.

**Which packet sees a coset `[P]`.** Fix the fold `M = 2^m` and a residue `ρ` with `0 ≤ ρ < M`. The frequencies in that packet are `k = ρ + j M`. Let `|H| = 2^d`. The coset sum at frequency `k` is nonzero if and only if `2^d` divides `ρ + j 2^m`.

If `d ≤ m`, then `2^d` divides `2^m`, so the condition is `2^d | ρ`, independent of `j`. The coset is seen in every moment of every such packet, and in no moment of the others.

If `d > m`, then `ρ + j 2^m ≡ 0 (mod 2^d)` forces `ρ ≡ 0 (mod 2^m)`. The only such residue is `ρ = 0`, and the remaining condition is `2^{d−m} | j`. A coset of a group larger than the fibre kernel is seen only on the axis, and only on the moments whose index is a multiple of `2^{d−m}`.

At the Planck fold `m = 13` the axis carries `j = 0` and `j = 1`. For `d > 13` one has `2^{d−13} ≥ 2`, so `j = 0` is seen and `j = 1` is not. The order-zero moment is the cardinality. It is nonzero for every coset, and it is nonzero for every subset whose cardinality is invertible. Vanishing of moment `0` is not a fold detector.

**Rank `[P]`.** Let `S` be a set of distinct nonzero field elements and let `s_k = Σ_{x ∈ S} c_x x^k` with every `c_x ≠ 0`. The matrix `(x^j)_{x ∈ S, 0 ≤ j < |S|}` has trivial kernel: a dependence would be a polynomial of degree less than `|S|` with `|S|` roots. The square Vandermonde is invertible, and the Hankel rank of the sequence, once `|S|` consecutive moments are taken in this way, equals `|S|`. A support of size greater than `h` does not satisfy a recurrence of order `h`. The coset calculus is the case of rank one, a single progression whose length equals the order of its ratio.

**The two quotients `[T]`.** The budget admits a count `σ` when `σ · 2^{128} ≤ r` and excludes it when `σ · 2^{128} > r`. The largest layer of the Planck quotient satisfies

`2^{124} ≤ C(128, 64) < 2^{125}`, `C(128, 64) · 2^{128} < r`.

The two-star on the previous octave, `σ = C(256, 126) − C(254, 126)`, satisfies `2^{251} < σ < 2^{252}` and `σ · 2^{128} > r`. Its base-2 logarithm is `251.200`.

**The boundary `[X]`.** The isomorphism identifies functions on `μ_n` with `M`-tuples of functions on the quotient. It does not identify the set of challenges with the set of subsets of the `128`-point quotient. A general support has Hankel rank equal to its cardinality, and the window holds two or three moments, not `|S|` of them. Forcing that rank down to one is the shifted minor at `a = 2M + 1` named in section 7, and that step is not proved here.

The prize is not proved.

## 16. The odd shift and the mirror root

The core mechanism is a division in the polynomial ring. A monic locator of degree `M − 1`, shifted by `s` places, splits into a low piece and a high piece. The output at a quotient value `β` is the low piece plus `β` times the high piece. Every root of the locator that already lies on the fibre `x^M = β` is a root of that output. The output has degree `M − 1`, so a fibre that holds every root, or every root but two, leaves a cofactor of degree `0` or `1`. The degree-one root is a mirror value. It lies on `μ_N` exactly when one quadratic equation in the remaining root holds, and for an odd shift of an antipodal omission that quadratic is an identity.

**The division `[P]`.** Let `Λ = Σ_{k=0}^{M−1} λ_k x^k` be monic of degree `M − 1`, and let `1 ≤ s < M`. Collecting powers gives

`x^s Λ(x) = A_s(x) + x^M B_s(x)`,

with `deg A_s < M`. The coefficient of `x^{s−1}` in `B_s` is `λ_{M−1} = 1`, so `B_s` is monic of degree `s − 1`. Set `L_β = A_s + β B_s`. Then, as polynomials, for every scalar `β`,

`x^s Λ(x) − L_β(x) = (x^M − β) B_s(x)`.

The leading coefficient of `L_β` is `λ_{M−1−s}`, independent of `β`. Since `B_s` is monic it is not the zero polynomial, and `L_β − L_{β'} = (β − β') B_s`, so distinct quotient values give distinct outputs.

**The root criterion `[P]`.** If `Λ(ρ) = 0`, the identity evaluates to `L_β(ρ) = (β − ρ^M) B_s(ρ)`. Thus `ρ` is a root of the output if and only if `B_s(ρ) = 0` or `ρ^M = β`. Every root of `Λ` on the fibre `x^M = β` is a root of `L_β`.

Call the shift transverse when `B_s(ρ) ≠ 0` at every root of `Λ`. The roots common to `L_β` and `Λ` are then exactly the roots of `Λ` on that one fibre, and a value of `β` that meets `Λ` is the `M`-th power of one of those roots. Distinct fibres determine distinct values. A transverse shift meets `Λ` at most once per occupied fibre.

**The degree ledger `[P]`.** Suppose the shift is transverse, `λ_{M−1−s} ≠ 0`, and the fibre `x^M = β` contains `k` roots of `Λ`. Then `L_β` is divisible by the separable polynomial of degree `k` on those roots, and the cofactor has degree `M − 1 − k`. The output splits into `M − 1` distinct points of `μ_N` if and only if the cofactor does.

**Deficit zero `[P]`.** Let `M` be a power of `2`, let `α^M = β`, and let `Λ = (x^M − β)/(x − α)`, the product over the rest of the fibre. The coefficients are `λ_j = α^{M−1−j}`. For the high piece, the coefficient of `x^t` is `α^{s−1−t}`, so `B_s(x) = (x^s − α^s)/(x − α)`. Comparing coefficients with `α^s Λ` in degrees `≥ s` and in degrees `< s` gives

`L_β = α^s Λ`

for every shift `1 ≤ s < M`. The cofactor is the constant `α^s`. The output is the input.

The same `B_s` vanishes at a root `αζ`, `ζ^M = 1` and `ζ ≠ 1`, if and only if `ζ^s = 1`. Such a `ζ` exists if and only if `gcd(s, M) > 1`. For `M` a power of `2` this is the condition that `s` is even. At the remaining root, `B_s(α) = s α^{s−1}`, and `s ≠ 0` in the field whenever `1 ≤ s < M` and the characteristic exceeds `M`. Therefore the pure kernel is transverse if and only if `s` is odd.

**Deficit two `[P]`.** Let `α` and `γ` be distinct points of one fibre `x^M = β`, let `K` be the rest of that fibre, and let `δ^M ≠ β`. Set

`Λ(x) = (x − δ) (x^M − β) / ((x − α)(x − γ))`.

The roots on the fibre are exactly `K`, a set of size `M − 2`, and they are roots of `L_β`. If the leading coefficient is nonzero, the cofactor is linear. Its root is

`e = αγ D_s / D_{s+1}`, `D_t = (α^t − γ^t) − δ (α^{t−1} − γ^{t−1})`,

whenever `D_{s+1} ≠ 0`. This equals the mirror value `−αγ/δ` if and only if

`α^{s+1} − γ^{s+1} = δ^2 (α^{s−1} − γ^{s−1})`.

The cross terms `δ(α^s − γ^s)` cancel in `δ D_s + D_{s+1}`, and what remains is that difference. When the equality holds, the leading coefficient is nonzero, and `−αγ/δ` is distinct from `K` and from `δ`, the output splits: its roots are `K` together with the mirror value.

**Antipodal omission `[P]`.** Let `M ≥ 2` be even, `γ = −α`, and `δ^M ≠ α^M`. Write `β = α^M`. The quotient `U(x) = (x^M − β)/(x^2 − α^2)` is a polynomial in `x^2`, and `Λ = (x − δ) U` has coefficients

`λ_j = α^{M−1−j}` when `j` is odd, `λ_j = −δ α^{M−2−j}` when `j` is even.

For odd `s` the index `M − 1 − s` is even, so the leading coefficient of `L_β` is `−δ α^{s−1} ≠ 0`. The constant term of `L_β` is `β α^{s−1}`. The monic output has degree `M − 1`, which is odd, so the product of its roots is `β/δ`. The product of the kept roots is `β/α^2`, and the extra root is `α^2/δ`. That is the mirror value `−αγ/δ`, and the quadratic identity holds because `s − 1` and `s + 1` are even. The extra root lies in `μ_N`. It is not in `K` and it is not `δ`: either conclusion would put `δ` on the fibre. The output splits into the kept fibre and the point `α^2/δ`.

For even `s` the same coefficient list matches `α^s Λ` in every degree, so `L_β = α^s Λ`. The output is the input. The root criterion at `δ`, where `δ^M ≠ β` and `L_β(δ) = 0`, forces `B_s(δ) = 0`. An even shift of an antipodal omission reproduces the locator and is not transverse.

**The step a line still needs `[C]`.** A line of the key equation needs two distinct quotient values at which the output splits. On a transverse shift the root criterion allows only the occupied fibres as meeting values. Deficit zero occupies one fibre, and the output there is the input. Deficit two occupies two fibres. The heavy fibre splits precisely on the mirror quadric, and for an odd antipodal omission it splits for every external singleton. The fibre of that singleton has one root of `Λ`, so its cofactor has degree `M − 2`. A fibre of size at most `M − 3` leaves a cofactor of degree at least `2`. A value of `β` that meets no root of `Λ` is a coprime output. Each of those three cofactors is a splitting question of positive degree. The census finds none of them split at the three small horizons, and it finds that every transverse shift there has at most one `β`. The general non-splitting is not proved. If it holds for odd `s`, a transverse odd shift has at most one `β`, and the line does not occur in that regime.

**Census `[T]`.** In `F_65537`, on every locator of degree `M − 1` supported on `μ_n`, every transverse shift has at most one `β` whose output splits, and every split output meets the input. The transverse splits are odd pure kernels, odd antipodal mirrors, and one even family cut out by the same mirror quadric on a non-antipodal pair.

| `(n, M)` | odd kernels | odd antipodal mirrors | even mirror family | non-transverse shifts with two or more `β` |
|---|---|---|---|---|
| `(8, 4)` | `16` | `32` | `16`, all at `s = 2` | `16` |
| `(16, 4)` | `32` | `192` | `32`, all at `s = 2` | `112` |
| `(16, 8)` | `64` | `256` | `64`, all at `s = 4` | `224` |

The odd rows are every antipodal slot: at `(16, 4)` there are `192` of them and at `(16, 8)` there are `256`, each transverse, each with mirror root `α^2/δ`, and each with exactly one split `β`. The singleton fibre of each of those slots contributes exactly one root of the output, the singleton itself. The `112` non-transverse shifts at `(16, 4)` are the `96` even antipodal slots together with the `16` pure kernels at `s = 2`; each even antipodal slot reproduces, and each of those `96` has at least two split values of `β`. At `(16, 8)` every even antipodal slot has exactly one split `β`, so the `224` shifts with two or more values are other non-transverse supports.

A pure kernel has exactly one split `β` at every odd shift on `(16, 4)`, `(16, 8)` and `(32, 8)`, and at every shift on `(16, 8)`. The even escapes with three values are `s = 2` at `(16, 4)` and `s = 4` at `(32, 8)`.

**The quadric past the census `[T]`.** On the fibre of `1`, with the omitted pair not antipodal and the singleton off the fibre, the odd-shift mirror equation has no solution for `(n, M)` among `(16, 4)`, `(16, 8)`, `(32, 8)`, `(32, 16)`, `(64, 16)` and `(64, 32)`. On `μ_128` it has `1024` solutions at `M = 32` and `5120` solutions at `M = 64`, and every one of them splits, with the extra root equal to the mirror value. The antipodal family is the whole odd-shift story at the small horizons. At conductor `128` the quadric is a further family, still one quadratic condition on the singleton.

**Two model relations `[T]`.** In `F_65537` the residue `2` has order `32`, so `1 + 1 + (−2) = 0` is a vanishing sum of `2`-power roots of unity that is not an antipodal pairing. In the scalar field the same test gives `2^{2^{32}} ≠ 1`, so `2` lies outside the `2`-Sylow. Every vanishing sum of `4` elements of `μ_64`, and every vanishing sum of `8` elements, taken as a multiset, is a union of antipodal pairs. That is the range in which the characteristic-zero pairing survives reduction at `r`, for these lengths. It is not a proof for a sum of length `M` at the Planck fold.

The odd shift is the transverse direction: the heavy fibre stays, the singleton moves to `α^2/δ`, and the root criterion leaves the cofactor of every other fibre as the place a second quotient value would have to split. For the shift by one place, section 17 names that cofactor and determines its roots through conductor `2^{24}`. It is not proved inert on the whole scalar `2`-Sylow, and the shifts `s > 1` are untouched. The prize is not proved.

## 17. The butterfly writes the singleton cofactor

The binary instruction of the crystal ISA is the butterfly `(a, b, w) ↦ (a + wb, a − wb)`. On a polynomial it is the polyphase split `p(z) = A(z^2) + z B(z^2)`, and the norm of the two halves is `A(y)^2 − y B(y)^2 = p(z) p(−z)`. For the shift by one place the high piece `B_1` is the constant `1`, so the same split writes the cofactor at the singleton fibre in closed form.

**The scaled cofactor `[P]`.** Let `M = 2m ≥ 2`, let `α^M ≠ δ^M`, and let `Λ(x) = (x − δ)(x^M − α^M)/(x^2 − α^2)`. For the shift `s = 1` the division of section 16 gives `B_1 = 1` and

`L_β(x) = x Λ(x) − x^M + β`.

At `β = δ^M` the value `δ` is a root. Set `x = δ u` and `b = (α/δ)^2`, and write

`S(u) = u(u − 1)(u^M − b^m) − (u^M − 1)(u^2 − b)`,

`T(u) = Σ_{k=0}^{M−2} u^k − Σ_{j=1}^{m−1} b^j u^{M−1−2j}`.

Clearing the denominator `x^2 − α^2` produces `δ^{M+2} S(u)` on the right-hand side. The polynomial identity

`S(u) = −(u − 1)(u^2 − b) T(u)`

holds in `ℤ[b][u]`. Indeed `(u − 1) T(u)` replaces the geometric sum by `u^{M−1} − 1` and the correction by `Σ_{j=1}^{m−1} b^j (u^{2(m−j)} − u^{2(m−j)−1})`, and multiplying through by `u^2 − b` leaves

`(u^2 − b)(u^{M−1} − 1) − b u (u − 1)(u^{M−2} − b^{m−1})`,

which expands to `u^M(u − b) − (u^2 − b) + b^m u(u − 1)`. Adding `S` cancels `b^m u(u − 1)` and leaves `u^{M+1}(u − 1) + u^M(u − b) − (u^2 − b) − (u^M − 1)(u^2 − b) = u^{M+2} − b u^M − u^M(u^2 − b) = 0`. Therefore the cofactor `C` of `L_{δ^M}`, normalised by `C(δ u) = −δ^{M−1} T(u)`, is this `T`.

The even powers `0, 2, …, M − 2` all have coefficient `1`, so the even half is `E(y) = Σ_{i=0}^{m−1} y^i`. The odd power `u^{2i+1}` has coefficient `1 − b^{m−1−i}`. With `O` the polynomial carrying those coefficients, `T(u) = E(u^2) + u O(u^2)` and `T(−u) = E(u^2) − u O(u^2)`, so

`T(u) T(−u) = E(y)^2 − y O(y)^2`, `y = u^2`.

That is the butterfly norm. For `u` a `2`-power root of unity, so is `−u`, and the norm vanishes exactly when `T` does at one of those two points.

**No root on the singleton fibre `[P]`.** Suppose `u^M = 1` and `u ≠ 1`. Then `S(u) = u(u − 1)(1 − b^m)`, so

`T(u) = u (b^m − 1) / (u^2 − b)`,

provided the denominator is nonzero. If `u^2 = b` and `u^M = 1`, then `b^m = 1`. That is `α^M = δ^M`, the case excluded by the singleton lying off the heavy fibre. The numerator is nonzero for the same reason. A root of the cofactor on the fibre `x^M = δ^M` would be a root of `T` on `u^M = 1`. There is none.

**Degree four `[P]`.** For `M = 4` the correction is the single term `b u`, and `T(u) = u^2 + (1 − b) u + 1`. A root `u ≠ 0` is exactly

`b = u + u^{−1} + 1`,

equivalently `u + u^{−1} + 1 − b = 0`.

**The folded signatures `[P]`.** Let `n = 2^v` with `v ≥ 2`, let `ζ` be primitive of order `n`, and let `h = n/2`, so `ζ^h = −1`. Every element of `ℤ[ζ]` is uniquely `Σ_{k<h} c_k ζ^k`: the relation `ζ^{h+k} = −ζ^k` folds the upper half onto the lower half and changes the sign. Two exponents determine the same basis index if and only if they agree modulo `h`. For `α = ζ^x + ζ^{−x} + 1 − ζ^y` the four contributions are `+1` at `x`, `+1` at `−x`, `+1` at `0`, and `−1` at `y`, each folded. If `0 < x < h`, then `−x` lies in the upper half, so the pair `(ζ^x, ζ^{−x})` lands at `x` and at `h − x` with opposite signs, and those indices agree if and only if `x = h/2`. The symmetric statement holds for `h < x < n`. The configurations are therefore:

- `x ≡ 0`. Both copies of `u` sit at `0` with sign `+1`. With the constant, the index `0` carries `+3`, and `−ζ^y` contributes `−1` or, after a fold, `+1`. The nonzero shapes are `(2,)`, `(4,)`, `(−1, 3)` and `(1, 3)`.
- `x ≡ h`. Both copies sit at `0` with sign `−1`. The shapes are `(−2,)`, the zero vector (when `y ≡ h`), `(−1, −1)` and `(−1, 1)`.
- `x ≡ h/2` or `x ≡ 3h/2`. The pair cancels. What remains is `1 − ζ^y`, with shapes `()`, `(2,)`, `(−1, 1)` and `(1, 1)`.
- Otherwise the indices of `ζ^x` and `ζ^{−x}` are distinct, and neither is `0`. A fourth index, distinct from both and from `0`, produces `(−1, −1, 1, 1)` or `(−1, 1, 1, 1)` according to the fold of `y`. A coincidence either cancels one contribution, leaving a two-term signature already listed, or produces `(−2, 1, 1)` or `(−1, 1, 2)`.

No other signature occurs at any conductor. The zero vector is the integral relation: `u` of order `4` and `b = 1`, or `u = b = −1`.

**Which signatures vanish in the scalar field `[P]`.** The zero vector is the excluded fibre `b = ±1`, since `b^2 = a^4 = 1` puts `δ` on the heavy fibre. A single coefficient `±2` or `4` is `±2 ζ^k` or `4`, nonzero in odd characteristic. A signature of two entries `±1` at distinct indices of the half basis would require one power to equal the other or its antipode, and the antipode of a lower-half power is an upper-half power. A signature `(±1, 3)` would require `3` itself to lie in `μ_{2^{32}}`. In the scalar field `3^{2^{32}} ≠ 1`, and the same power of `−3` is not `1`. Each of these signatures is nonzero at every conductor.

The two signatures not covered by that arithmetic are the four-term shapes `(−1, −1, 1, 1)` and `(−1, 1, 1, 1)`, of square-mass `4`, and the shapes `(−2, 1, 1)` and `(−1, 1, 2)`, of square-mass `6`. The second pair vanishes only if `2` is a sum of two elements of `μ_{2^v}`: clearing the common power turns the coefficient `−2` into the constant term of that sum, and a folded sign `−1` is absorbed because `−1` already lies in the group.

**The gate through `μ_{256}` `[P]`, the bracket `[T]`.** Section 12 records that the squared Euclidean mass of the basis coefficients equals the average of `|σ(α)|^2` over the complex embeddings, and that a prime above `r` dividing `α` forces that mass to be at least `r^{2/h}`. Here `h = 2^{v−1}`. At `v = 8` one has `h = 128` and `r^{2/128} = r^{1/64}`, which lies strictly between `15` and `16`. Both surviving masses satisfy `6 < 15`, so a vanishing in the scalar field would already be a vanishing in `ℤ[ζ_{256}]`. The only vanishing signature there is the zero vector. Thus on `μ_{256}` the equation `b = u + u^{−1} + 1` holds only for the excluded pairs, and `T` has no root in `μ_{256}`.

**Census past the gate `[T]`.** In the scalar field the enumeration of `μ_{2^{24}}` finds exactly three elements `u` for which `u + u^{−1} + 1` lies in `μ_{2^{32}}`: the two elements of order `4`, where the value is `1`, and `u = −1`, where the value is `−1`. Every smaller conductor sits inside this group, so the same three elements are the whole solution set through `2^{24}`. The loop performs `2^{24}` steps of one addition and thirty-two squarings and runs in about three minutes. The separate equation `η + ξ = 2` on `μ_{2^{20}}`, which is the mass-`6` reduction, has the single solution `η = ξ = 1`.

**Where the fold stops `[C]`.** Above conductor `2^{24}` the same two signatures are not ruled out. At `v = 9` the gate `r^{1/128}` lies strictly between `3` and `4`, so square-mass `4` and square-mass `6` both sit above it, and the norm of `u + u^{−1} + 1 − b` is not a pure power of `2`: already at conductor `8` that norm has odd prime factors. For `M ≥ 8` the same `T` is a longer sum. At `M = 8` its folded square-mass reaches `64`, above the sub-Planck gate, so the butterfly does not put the general cofactor under the gate. A root of `T` on `μ_N` would be a root of the singleton cofactor off the singleton fibre, and for `M = 4` no such root exists through conductor `2^{24}`. Section 18 settles the characteristic-zero half, at every conductor and for every power-of-two `M`: over `ℂ` the cofactor has no root on the `2`-power torsion off the excluded fibre. The scalar vanishing, past conductor `2^{24}` and for `M > 4`, remains open. Either one in the scalar field would be a second quotient value. The prize is not proved.

## 18. The trace line

The S-plane is the logarithm, `z = e^s`. The fold `z ↦ z^2` is the homothety `s ↦ 2s`, the unit circle is the imaginary axis, and inversion `z ↦ z^{−1}` is the reflection `s ↦ −s`. A Laurent polynomial fixed by that reflection takes real values on the axis, and it is a polynomial in the Chebyshev coordinate of its argument. Each kernel below is of that form. The centered cofactor, divided by the monomial `b^{M/4}`, is the difference of two of them, and that shape does not grow with the conductor. The scalar prime does not see the reflection.

**The centered identity `[P]`.** Let `M = 2^a` with `a ≥ 2`, and write `m = M/2`, so `m/2 = M/4` is an integer. Let

`G(u) = Σ_{k=0}^{M−2} u^k`, `Corr(u, b) = Σ_{j=1}^{m−1} b^j u^{M−1−2j}`,

and `T = G − Corr`, the cofactor polynomial of section 17. Let

`P(u) = Σ_{k=−(m−1)}^{m−1} u^k`, `Q(z) = Σ_{k=−(m/2−1)}^{m/2−1} z^k`.

In the Laurent ring `ℤ[u, u^{−1}, b, b^{−1}]`,

`u^{−(m−1)} G(u) = P(u)`, `u^{−(m−1)} Corr(u, b) = b^{M/4} Q(b u^{−2})`,

and therefore

`u^{−(m−1)} T(u, b) = P(u) − b^{M/4} Q(b u^{−2})`.

Indeed, with `z = b u^{−2}`, the centered correction is `Σ_{j=1}^{m−1} b^j u^{m−2j} = u^m Σ_{j=1}^{m−1} z^j`. The exponents `j − m/2` for `j = 1, …, m − 1` are exactly the integers from `−(m/2 − 1)` to `m/2 − 1`, so `Σ_{j=1}^{m−1} z^j = z^{m/2} Q(z)`, and `u^m z^{m/2} = b^{M/4}`. Both kernels are reciprocal: `P(u^{−1}) = P(u)` and `Q(z^{−1}) = Q(z)`. Each is the Dirichlet kernel of a centred boxcar, a polynomial in the Chebyshev coordinate of its argument. For `M = 4` the short kernel is `Q = 1`, and the identity is `b = u + u^{−1} + 1`.

**The long kernel has no root on a `2`-Sylow `[P]`.** `P(u) = 0` means, after clearing `u^{m−1}`, that `G(u) = 0`, hence `u ≠ 1` and `u^{M−1} = 1`. The order of a `2`-power root of unity is a power of `2`, and `M − 1` is odd, so this forces `u = 1`. At `u = 1` one has `P(1) = M − 1`. In any field whose characteristic does not divide `M − 1`, `P(u) ≠ 0` for every `u` of `2`-power order. The scalar field and `F_{65537}` are such fields. Combined with the identity: if `T(u, b) = 0` and `u` has `2`-power order, then `Q(b u^{−2}) ≠ 0` and

`b^{M/4} = P(u) / Q(b u^{−2})`.

A root of the cofactor on the `2`-power torsion is a point where the ratio of the two reciprocal kernels equals the monomial `b^{M/4}`.

**Reflection forces the excluded fibre `[P]`.** Let `u` and `b` be `2`-power roots of unity in `ℂ`. Complex conjugation is a field automorphism. It sends each of them to its inverse, and it fixes the values of `P` and of `Q`, because both kernels are reciprocal and the inverted argument `u^2/b` of `Q` is the conjugate of `b/u^2`. From `P = b^{M/4} Q` the conjugate equation is `P = b^{−M/4} Q`. Hence `Q (b^{M/4} − b^{−M/4}) = 0`. The kernel `Q` is nonzero by the previous paragraph, so `b^{M/2} = 1`.

That is `α^M = δ^M`, the case excluded by the singleton lying off the heavy fibre. Over `ℂ`, for every `M = 2^a` with `a ≥ 2` and at every conductor, `T` has no zero on `μ_{2^∞} × μ_{2^∞}` outside that fibre. For `M = 2` the correction sum is empty and `T = 1`, so there is no root at all.

**The same zeros at three conductors `[T]`.** Reading the relation in `ℤ[ζ_{2^v}]` and folding into the half basis, the coefficient vector vanishes for `(M, v)` among `(4, 4)`, `(8, 4)`, `(16, 4)`, `(4, 6)`, `(8, 6)`, `(16, 6)`, `(4, 8)` and `(8, 8)` only on the excluded fibre `b^{M/2} = 1`. The number of such pairs is `3` at `M = 4`, `21` at `M = 8` and `105` at `M = 16`, and it is the same number at each of these conductors. At `M = 4` the three pairs are the two elements of order `4`, with value `1`, and `u = −1`, with value `−1`.

**The reflection does not descend `[T]`.** On the imaginary axis the division by `b^{M/4}` cancels the phase of the correction, a homothety of ratio `M/4` on the angle of `b`, and the quotient lies on the trace line. At the scalar prime the `2`-power roots already lie in `F_r`, since `r ≡ 1 (mod 2^{32})`. The automorphism group of a prime field is trivial, so inversion of the polygon does not extend to a field automorphism. In the cyclotomic extension the same fact is Galois-theoretic: Frobenius at a prime above `r` is `σ_r = σ_1`, and `σ_{−1}` sends that prime to a different one. A vanishing at one prime above `r` is not a vanishing at the reflected prime. The logarithm is blind on the same locus: the polygon is Teichmüller, in the kernel of `log_r`.

`F_{65537}^×` is cyclic of order `2^{16}`, so the whole multiplicative group is a `2`-Sylow and the archimedean conclusion has room to fail. For `M = 4`, the value `u + u^{−1} + 1` is `0` only if `u` is a primitive cube root, and a `2`-group has none; it equals `1` for the two solutions of `u^2 = −1` and equals `−1` only at `u = −1`. The other `65533` group elements are roots of `T` with `b^2 ≠ 1`. One of them is `u = 3`, `b = 21850`. For `M = 8`, `u = 2` and `b = 57656` satisfy `T(u, b) = 0` with `b^4 = 10742 ≠ 1`. Relative to the primitive root `3`, these are the pairs of exponents `(1, 47047)` and `(55296, 1591)`. At conductor `2^{16}` the same exponents give nonzero elements of `ℤ[ζ]`, of square-mass `4` and `10`. The prime `65537` kills both. The trace line classifies the roots over `ℂ` and does not classify their reductions.

**What the line leaves open `[C]`.** In the scalar field the identity is still the ratio of the two kernels. For `M = 4` the short kernel is `1`, and the ratio is `u + u^{−1} + 1`, open on `μ_{2^{32}}` past conductor `2^{24}`. For `M ≥ 8` the ratio is a longer kernel in the same line. The conductor has dropped out of the shape of the equation, and it remains in the degree of the field the ratio generates, which is where the mass gate decays. The committee floor, the laminar pair energy of a certificate, is a sublinear functional on a different object: `T` is already a closed form, and there is no further point to adjoin. A scalar root of either kernel ratio would be a second quotient value. The prize is not proved.

## 19. Every odd shift meets the same fibre

Section 16 left the shifts `s > 1` untouched. For an odd shift the singleton cofactor is again a polynomial in the two parameters `u` and `b`. The discrepancy between its correction term and the invert of that term factors through `b^{M/2} − 1`, and the other factor vanishes on the `2`-power torsion only on the diagonal `b = u^2`. The diagonal contributes no zero, so a zero lies on the excluded fibre.

**The scaled cofactor `[P]`.** Let `M = 2^a` with `a ≥ 2`, and write `m = M/2`, so `m` is even and at least `2`. Let `s = 2p + 1` be odd, `0 ≤ p ≤ m − 1`. Write `q = m − 1 − p`, so `p + q = m − 1` is odd and `p − q` is odd. Let `U(x) = (x^M − α^M)/(x^2 − α^2)` and `Λ(x) = (x − δ) U(x)`, with `α^M ≠ δ^M`. The high piece of `x^s Λ` is

`B_s(x) = Σ_{i=0}^{p} α^{2i} x^{s−1−2i} − δ Σ_{i=0}^{p−1} α^{2i} x^{s−2−2i}`.

The first sum contributes the terms of `(x − δ) x^s U` whose degree is at least `M`, namely the indices `i ≤ (s − 1)/2 = p` in `Σ α^{2i} x^{s+M−1−2i}`. The second sum is the same cut for the `−δ` half, and there the cut is `i ≤ p − 1`. Set `x = δ u` and `b = (α/δ)^2`. The cofactor `C` of `L_{δ^M}`, normalised by `L(x) = (x − δ) C(x)`, satisfies

`C(δ u) = δ^{M+s−2} W(u, b)`,

where `W = H − b^p G + R` and

`H = Σ_{j=0}^{q−1} b^{m−1−j} u^{s+2j}`, `G = Σ_{k=0}^{M−2} u^k`, `R = Σ_{i=0}^{p−1} b^{p−1−i} u^{2i+1}`.

An empty range is the zero polynomial, so `p = 0` recovers `W = −T` and the scalar `δ^{M−1}` of section 17. To see the formula, substitute into `C(δ u) = δ^s u^s U(δ u) − δ^{M−1} (u^M − 1)/(u − 1) B_s(δ u)`. The first term is `δ^{M+s−2}` times `SU = Σ_{i=0}^{m−1} b^i u^{s+M−2−2i}`, and `B_s(δ u) = δ^{s−1} (S_1 − S_2)` with

`S_1 = Σ_{i=0}^{p} b^i u^{2(p−i)}`, `S_2 = Σ_{i=0}^{p−1} b^i u^{2(p−i)−1}`.

The index `i = p` in `S_1` is the constant `b^p`, and the rest is `(u − 1) S_2`, so `S_1 − S_2 = b^p + (u − 1) S_2`. The terms of `SU` with `i ≥ p + 1` are `H`, the term `i = p` is `b^p u^{M−1}`, and the terms `i < p` are `u^M S_2`. Hence

`SU − (u^M − 1)/(u − 1) · (S_1 − S_2) = H + b^p u^{M−1} + S_2 − b^p (G + u^{M−1})`,

which is `H − b^p G + S_2`. The reindex `t = p − 1 − i` sends `S_2` to `R`.

**One fibre for every odd shift `[P]`.** The same geometric summation gives the closed form `(b − u^2)(H + R) = N` in `ℤ[b, u]`, with

`N = (b^m − 1) u^{2p+1} − b^{p+1} u^{M−1} + b^p u`.

For the shift by one place, `p = 0` and `H` is the correction of section 17, so `N_1 = (b^m − 1) u − b u^{M−1} + u`. The difference of numerators collapses:

`N − b^p N_1 = (b^m − 1) u (u^{2p} − b^p)`.

The factor `b − u^2` divides `b^p − u^{2p}`, with quotient `Σ_{i=0}^{p−1} b^{p−1−i} u^{2i}`, and `R` is `u` times that quotient. Therefore

`W = b^p W_1 − (b^m − 1) R`

in `ℤ[b, u]`. On the locus `b^m = 1` one has `W = b^p W_1`. The monomial `b^p` is a unit on the roots of unity, so every odd shift has the same zeros there as the shift by one place.

**The inversion discrepancy `[P]`.** Let `K = u^{−(m−1)} (H + R)`, a Laurent polynomial, and write `K^*(u, b) = K(u^{−1}, b^{−1})`. In the Laurent ring,

`(u^2 − b) b^m u^{m−1} (K − b^{2p} K^*) = b^{p+1} u (b^m − 1) (b^p u^{2q} − b^q u^{2p})`.

The check is the expansion of section 17's shape. With `N` as above and `N^*` its invert,

`K − b^{2p} K^* = − (u^{−(m−1)} N + b^{2p+1} u^{m+1} N^*) / (u^2 − b)`.

Clearing `b^m u^{M−1} N^*` produces the polynomial `u^{2q}(1 − b^m) − b^q + b^{q+1} u^{M−2}`, because `M − 2p − 2 = 2q` and `m − p = q + 1`. Substituting that polynomial, the terms `± b^{m+p} u` and `± b^{m+p+1} u^{M−1}` cancel, and what remains is `b^{p+1} u (b^m − 1) (b^p u^{2q} − b^q u^{2p})`.

**Reflection on the torsion `[P]`.** Let `u` and `b` be `2`-power roots of unity in `ℂ`, and suppose `W(u, b) = 0`. The centered geometric sum `P(u) = u^{−(m−1)} G(u)` is reciprocal, and `u^{−(m−1)} W = K − b^p P`, so the root equation is `K = b^p P`. Inversion is complex conjugation on these roots and the coefficients are integers, so `K^* = b^{−p} P` and `K − b^{2p} K^* = 0`.

If `b ≠ u^2`, the cleared identity forces `(b^m − 1)(b^p u^{2q} − b^q u^{2p}) = 0`. The second factor is `b^q u^{2q} ((b/u^2)^{p−q} − 1)`. Here `p − q` is odd and the group is a `2`-group, so `x^{p−q} = 1` implies `x = 1`. That would be `b = u^2`, which was set aside. Hence `b^m = 1`.

If `b = u^2`, substitute into `W`. The powers of `b` collapse and

`W(u, u^2) = u^{2p−1} (q u^M + p − Σ_{k=1}^{M−1} u^k)`.

Call the parenthesis `f(u)`. At `u = 1` it equals `p + q − (M − 1) = −m`. If `u^M = 1` and `u ≠ 1`, the geometric sum `Σ_{k=1}^{M−1} u^k` equals `−1`, so `f(u) = m`. If `u` has order `2M`, then `u^M = −1` and the basis of `ℤ[u]` is `1, u, …, u^{M−1}`, in which the coefficient of `u` in `f` is `−1`. If the order is at least `4M`, the same powers sit inside the half basis of `ℤ[ζ_{2^v}]` without folding, and the coefficient of `u` is again `−1`. Thus `f(u) ≠ 0` for every `2`-power root, and `b = u^2` contributes no torsion zero.

Every zero of every odd-shift cofactor on `μ_{2^∞} × μ_{2^∞}` therefore lies on `b^{M/2} = 1`, the excluded fibre `α^M = δ^M`. On that fibre the zero set is the zero set of `T`.

**The same integral zeros `[T]`.** Folding `W` into the half basis of `ℤ[ζ_{2^v}]`, every odd shift at the conductors of section 18 has off-fibre count `0`. The on-fibre counts are the counts of `T`: `3` at `M = 4`, `21` at `M = 8`, and `105` at `M = 16`, at conductors `16` and `64`, and the same `3` and `21` at conductor `256` for `M = 4` and `M = 8`. The identity on `b^m = 1` makes the agreement of the counts a theorem; the folding checks the off-fibre vectors.

**The duplication polynomial `[P]`.** The same two parameters, for `M = 4`, are `b = u + u^{−1} + 1`. Set `φ_0(Y) = Y − 1` and `φ_{k+1} = φ_k^2 − 2`, so `φ_k(b) = u^{2^k} + u^{−2^k}`. The recurrence `φ_{k+1} − 2 = (φ_k − 2)(φ_k + 2)` and `φ_{k+1} + 2 = φ_k^2`, with `φ_1 − 2 = (Y − 3)(Y + 1)` and `φ_1 + 2 = (Y − 1)^2`, unfolds to

`φ_v(Y) − 2 = (Y − 3)(Y + 1)(Y − 1)^2 ∏_{j=1}^{v−2} φ_j(Y)^2`

for `v ≥ 2`. The orbit of `b = 1` is `0, −2, 2, 2, …` and the orbit of `b = −1` is `−2, 2, 2, …`, so `φ_j(±1) ≠ 0` for `j ≥ 1`. A root of `φ_j` has the form `1 + α + α^{−1}` with `α^{2^{j+1}} = −1`. By section 18 that value is not a `2`-power root of unity. The only common complex roots of `φ_v(Y) − 2` and `Y^{2^v} − 1` are therefore `±1`, and the gcd in `ℚ[Y]` is `Y^2 − 1`.

For `u` of order exactly `2^t` with `t ≥ 2`, the factor `φ_{t−2}(b)` vanishes identically, because `u^{2^{t−2}}` has order `4`. The product records the doubling law. It does not force `b` into the torsion. In the scalar field the orders `2^{25}` through `2^{32}` are exactly the roots of `φ_{23}, …, φ_{30}` inside `μ_{2^{32}}`, which is the open range of section 17. The prime `65537` already kills the coprimeness in odd characteristic.

**What the parameters leave open `[C]`.** The reflection that kills the off-fibre zeros is conjugation. At the scalar prime it is not a field automorphism, for the same reason as in section 18: Frobenius at a prime above `r` is `σ_1`, and `σ_{−1}` moves that prime. The identity `W = b^p W_1 − (b^m − 1) R` holds in `F_r`, and off the fibre it does not reduce an odd shift to the shift by one place. The scalar vanishing of each of these polynomials, past conductor `2^{24}` and for `M > 4`, remains open. A scalar root would be a second quotient value. The prize is not proved.

## 20. The fold unit

The ratio at `M = 4` is one number on the trace line of section 18, `b = u + u^{−1} + 1`. This section treats that number as a cyclotomic unit and reads it by the binary fold. Smoothness, the fold, the trace norm, and the characteristic are identities in every odd characteristic. The angle, the binary product, and the variation of size live on the imaginary axis. The scalar gap stays open.

**The value `±1` in every odd characteristic `[P]`.** In `ℤ[u]`,

`(u^2 + u + 1)^2 − u^2 = (u^2 + 1)(u + 1)^2`.

The left side is `u^2 (b^2 − 1)`. In any integral domain whose characteristic is not `2`, and for `u ≠ 0`, one has `b = ±1` if and only if `u = −1` or `u^2 = −1`. Those are the two excluded points of section 17: order `2`, with value `−1`, and order `4`, with value `1`. The same polynomial identity shows why the characteristic must be odd. In characteristic `2` one has `−1 = 1`, so `u^2 − u + 1 = u^2 + u + 1` and `u^2 − 1 = (u + 1)^2`. The two phenomena that the odd prime separates — the sign of the excluded fibre, and a simple derivative — collapse together.

**Smoothness is the derivative `[P]`.** Write `b = (u^2 + u + 1)/u`. Then

`db/du = (u^2 − 1)/u^2`.

In characteristic not `2` this vanishes if and only if `u^2 = 1`. On the `2`-power torsion those points are `u = 1`, where the original ratio was undefined, and `u = −1`, the excluded value `−1`. At every other `2`-power root the parametrization is étale. A scalar root off the excluded fibre would be a simple root. Smoothness holds in `F_r` and leaves the root in place.

**The fold `[P]`.** In `ℤ[u]`,

`(u^2 + u + 1)(u^2 − u + 1) = u^4 + u^2 + 1`.

Dividing by `u^2` gives the field identity `b(b − 2) = u^2 + u^{−2} + 1`, in any ring where `2 ≠ 0` and `u` is a unit. The right side is the same ratio at `u^2`. One octave lowers the order by exactly one power of `2`.

On the imaginary axis, set `u = e^{iθ} = e^s` with `s = iθ`. The chord factorisation `e^{iα} − e^{iβ} = e^{i(α+β)/2} · 2i · sin((α − β)/2)`, and the universal phase `2i = 2 e^{iπ/2}`, put the same prefactor on `u^3 − 1` and on `u(u − 1)`. It cancels, and

`b = sin(3θ/2) / sin(θ/2) = 1 + 2 cos θ`.

The second equality is the angle addition: `sin(3θ/2)/sin(θ/2) = 2 cos^2(θ/2) + cos θ` and `2 cos^2(θ/2) = 1 + cos θ`. Thus `π/2` enters the chord and drops out of the ratio, which is why `b` is real. At `θ = π/2` one gets `u = i` and `b = 1`. At `θ = π` one gets `u = −1` and `b = −1`, a critical point of `θ ↦ 1 + 2 cos θ` since the derivative `−2 sin θ` vanishes there. At `θ = π/4` one gets `u = e^{iπ/4} = (1 + i)/√2` and `b = 1 + √2`. The fold identity in `ℤ[√2]` is `(1 + √2)(√2 − 1) = 1`, so one octave lands on the excluded value.

**Binary harmonics `[P]`.** The double-angle formula iterates. For every positive integer `n`,

`sin θ = 2^n sin(θ/2^n) ∏_{k=1}^n cos(θ/2^k)`.

The factors `cos(θ/2^k)` are the harmonics at the dyadic frequencies. Dividing by `θ` and sending `n` to infinity on the archimedean place gives `sin θ / θ = ∏_{k≥1} cos(θ/2^k)`. From `log cos φ = −φ^2/2 + O(φ^4)` the partial sum of logarithms has quadratic term `−(θ^2/2) ∑_{k=1}^n 4^{−k}`, and the geometric sum equals `(1 − 4^{−n})/3`, so the coefficient tends to `−1/6`. That is the quadratic term of `log(sin θ / θ)`. The full sine product evaluates the same coefficient as `π^2/6`, the Basel value `[D]`. The series that produces it is archimedean: the `r`-adic exponential converges only in a neighbourhood of `1` and does not reach a nontrivial Teichmüller point.

**The trace polynomial `[P]`.** Let `θ_v = 2 cos(2π/2^v)` and let `Q_v` be the monic polynomial whose roots are the numbers `2 cos(2π k/2^v)` for `k` odd. There are `2^{v−2}` of them, the Galois orbit of `θ_v`. The doubling map `β ↦ β^2 − 2` sends the orbit onto the orbit one conductor down, two-to-one by `β ↦ −β`, and the orbit is stable under negation. Therefore `Q_2(Y) = Y` and

`Q_v(Y) = Q_{v−1}(Y^2 − 2)`.

Clearing the denominator, `X^{2^{v−2}} Q_v(X + X^{−1}) = X^{2^{v−1}} + 1`, the cyclotomic polynomial `Φ_{2^v}`. In particular `Q_v(−1) = Q_2(−1) = −1` at every conductor: the norm computation is a constant on the trace coordinate and does not read `v`.

Set `η_v = 1 + θ_v`. Then `Norm(η_v) = (−1)^{deg} Q_v(−1)`. The degree is `1` at `v = 2`, where `η_2 = 1` and the norm is `1`. For `v ≥ 3` the degree `2^{v−2}` is even and the norm is `−1`. So `η_v` is a unit. The same evaluations give `Q_v(0) = 2` and `Q_v(−2) = 2` for `v ≥ 4`, and `Q_3(0) = −2`, `Q_3(−2) = 2`. Hence `Norm(η_v − 1)` and `Norm(η_v + 1)` are `±2`. The only prime that divides either difference is `2`.

**The product in the scalar field `[P]`.** Let the characteristic be an odd prime, and suppose the field contains a primitive `2^v`-th root `u`. The trace `θ = u + u^{−1}` folds, after `v − 2` applications of `β ↦ β^2 − 2`, to `u^{2^{v−2}} + u^{−2^{v−2}}`. That root has order `4`, so it equals a root of `X^2 + 1` and the folded trace is `0`. Thus `Q_v(θ) = 0`. Distinct pairs `{u, u^{−1}}` give distinct traces, and there are exactly `deg Q_v` of them, so `Q_v` splits into distinct linear factors. The product of `1 + θ` over those pairs is `(−1)^{deg} Q_v(−1)`. For `v = 2` the degree is odd and the product is `1`, the excluded value at order `4`. For `v ≥ 3` the degree is even and the product is `−1`.

The characteristic of a ring is the non-negative generator of the kernel of the unique map from `ℤ`. It is `0` on the trace ring `ℤ[θ_v]` and it is the prime `r` on the scalar field. In `F_r` the splitting applies at every `v ≤ 32`, because `v_2(r − 1) = 32` and `r` is odd. For `3 ≤ v ≤ 32` the product of the kernel ratio over the pairs of exact order `2^v` is `−1`. None of the factors is `0`, because `r` would then divide `Norm(η_v) = −1`. None is `±1`, because `r` would then divide a norm `±2`. The values `±1` occur at orders `2` and `4`, which is the polynomial criterion above, now also the statement that an odd prime does not divide those norms.

**Entropy of the unit `[P]`.** The absolute value of the norm is `1`, so the product of the archimedean sizes of the conjugates is `1` and the sum of their logarithms is `0`. The degree `2^{v−2}` is exponential in the number of bits of the conductor, and the relation that computes the norm is the single evaluation `Q_v(−1) = −1`. One trace coordinate carries it. The field `ℚ(ζ_{2^v})^+` is totally real, and the only real roots of unity are `±1`. Since `η_v` is neither, for `v ≥ 3`, the unit `η_v` is not a root of unity. The principal conjugate is `1 + 2 cos(2π/2^v)`. For `v ≥ 3` the angle `2π/2^v` lies in `(0, π/2)`, so this conjugate is strictly larger than `1`, and some other conjugate is strictly smaller than `1`. The principal size increases to `3`. The limit `3` is the value of the ratio at `u = 1`, and section 17 records that `3^{2^{32}} ≠ 1` in `F_r`.

**Temperature `[D]`.** A unit has valuation `0` at every prime, so every non-archimedean absolute value of `η_v`, including every prime above `r`, equals `1`. The variation of size that separates `η_v` from a root of unity is archimedean. On the scalar torsion the `r`-adic logarithm vanishes for the reason in section 18: the Teichmüller lift lies in the torsion factor of `ℤ_r^×`. A Boltzmann weight built from a local size is constant at every finite place. The place where the weight varies, and where the angle `s = iθ` exists, is the imaginary axis.

**The next octave leaves the scalar field `[P]`.** The valuation `v_2(r − 1) = 32` means `r ≡ 1 + 2^{32} (mod 2^{33})`. Then `r^2 ≡ 1 (mod 2^{33})` and `r ≢ ±1 (mod 2^{33})`, so Frobenius at `r` has order `2` on `ℚ(ζ_{2^{33}})` and its image has order `2` on the real subfield. The radical `1 + 2 cos(2π/2^{33})` does not lie in `F_r`. The binary nest meets the scalar field at every octave through `2^{32}` and leaves it at the next one.

**Where the fold does not induct `[C]`.** Suppose `b = u + u^{−1} + 1` lies in `μ_{2^{32}}` and `u` has order `2^t` with `t ≥ 3`. The identity `b(b − 2) = u^2 + u^{−2} + 1` writes `b − 2` as the ratio at `u^2`, divided by `b`. The ratio at `u^2` is torsion only in the case the inductive hypothesis was meant to forbid, and a single torsion value whose double lies outside the Sylow satisfies the identity without producing a second torsion point. The distance-`2` equation `η − ξ = 2` on the Sylow is the special case in which both the value and its double are torsion. Section 17 settles that equation on `μ_{2^{20}}`: the only solution of `η + ξ = 2` is `1 + 1`, so the only solution of `η − ξ = 2` in that range is the excluded point `b = 1`. Past conductor `2^{20}` the distance remains open, and it does not cover a first torsion value at a higher order. The same holds for the odd shifts, whose complex zeros already lie on `b^{M/2} = 1` and whose scalar reductions are not reduced to `M = 4` off that fibre. The orders `2^{25}` through `2^{32}` remain open. A scalar root would be a second quotient value. The prize is not proved.

## 21. The syn-anti norm

The value `1 + u + u^2` and the value `1 - u` are the two binary splittings of the same octave. One is the kernel ratio. The other is the factor `1 + g` in the cyclotomic product. Each has an identity that is proved in every odd characteristic, and each leaves an odd part. The odd part is a resultant. It is not a power of `2`.

**The H-component `[P]`.** Let the characteristic be odd and let `u` be a unit. Write `syn(u) = 1 + u + u^2` and `δ(u) = (1 - u)^N` with `N` a power of `2`, at least `4`, wherever the powers are defined. Then

`syn(u)^N = δ(u^3) / δ(u)`, `δ(u) δ(-u) = δ(u^2)`, `δ(u^{-1}) = δ(u)`.

The first holds for `u ≠ 1`, because `syn(u) = (1 - u^3)/(1 - u)` and a `2`-group has no element of order `3`. The second holds for `u^2 ≠ 1`, because `(1 - u)(1 + u) = 1 - u^2`. The third holds because `1 - u^{-1} = -u^{-1}(1 - u)` and `(-u^{-1})^N = 1`. So `syn(u)` is an `N`-th root of unity if and only if `δ(u^3) = δ(u)`. The doubling identity is the same shape as the product `(u^2 + u + 1)(u^2 - u + 1) = u^4 + u^2 + 1` of section 20, read on the linear factor `1 - u` instead of on `syn`. It constrains `δ`. An even solution of `f(k) + f(k + N/2) = f(2k)` on `ℤ/16ℤ \ {0}` has four free values, so the identity does not force `δ(u^3) = δ(u)`.

**The Lucas polynomial `[P]`.** Let `k ≥ 2`, `M = 2^{k-2}`, and let `U_n(Z)` be the sequence `U_0 = 2`, `U_1 = 2Z + 1`, `U_n = (2Z + 1) U_{n-1} - Z^2 U_{n-2}`. Doubling is `U_{2n} = U_n^2 - 2 Z^{2n}`. Set

`Ψ_k(Z) = Z^{2M} + U_M(Z) + 1`.

Then `Ψ_k(X - 1)` is the monic polynomial `∏ (X - (1 + ζ + ζ^2))` over primitive `2^k`-th roots `ζ`. At `k = 2` it is `X^2 + 1`. At `k = 3` it is `X^4 - 4X^3 + 8X^2 - 4X + 1`.

The proof is a resultant. A primitive `ζ` has square `ω = ζ^2` running over the roots of `T^M + 1 = 0`, which is `Φ_{2^{k-1}}`. The two values `ζ + ζ^2` and `-ζ + ζ^2` are the roots of `(Z - ω)^2 = ω`. Equivalently `ω` is a root of `T^2 - (2Z + 1)T + Z^2`. The resultant of `T^M + 1` and that quadratic equals `(ω_+^M + 1)(ω_-^M + 1)`, the swap of the two resultants has sign `+1`, and the power sums of `ω_±` are the sequence `U`. Each primitive `ζ` appears once. Through conductor `2^6` the polynomial is separable.

**The prime part is the cofactor resultant `[P]`.** Section 20 shows that `1 + 2 cos(2π/2^v)` is not a root of unity for `v ≥ 3`. Since `1 + ζ + ζ^2 = ζ(1 + 2 cos θ)`, the same holds for it. For `N = 2^s` with `s ≥ 2`, the only common complex roots of `(Y^2 + Y + 1)^N - 1` and `Y^N - 1` are `Y = -1` and `Y = ±i`, and they are simple: the derivative `N(Y^2 + Y + 1)^{N-1}(2Y + 1)` is nonzero there. In `ℚ[Y]` the gcd is `(Y + 1)(Y^2 + 1)`. Let `Q_s` be the monic quotient in `ℤ[Y]`, and let `R_s` be the resultant of `Q_s` and `Y^N - 1`.

The quotient is coprime to the excluded factor except at `2` and `5`. At a simple root, `Q_s` is the ratio of derivatives. That gives `Q_s(-1) = -2^{s-1}` and `Q_s(i) = 2^{s-2}(-3 - i)`, so

`Res(Q_s, (Y + 1)(Y^2 + 1)) = 5 · 2^{3s - 4}`.

Let `q` be a prime with `q ≡ 1 (mod 2^s)`, `s ≥ 2`, and `q ≠ 5`. Then `Y^N - 1` splits into distinct linear factors over `F_q`, and `Q_s` does not vanish at `Y = -1` or at `Y = ±i`. A common root of `Q_s` and `Y^N - 1` is therefore an exotic root in `F_q`. Hence `q` divides `R_s` if and only if `μ_{2^s}` in `F_q` contains a solution of `1 + u + u^2 ∈ μ_{2^s}` outside the excluded fibre. The scalar prime is such a prime for every `s ≤ 32`.

**The odd part through conductor `64` `[T]`.** The resultants are negative, and

`R_2 = -2^4 · 5^2`,

`R_3 = -2^{19} · 3^4 · 5^2 · 41`,

`R_4 = -2^{52} · 3^4 · 5^2 · 17^{13} · 41 · 113^2 · 193`,

`R_5 = -2^{121} · 3^4 · 5^2 · 17^{13} · 41 · 97^8 · 113^2 · 193^5 · 257^4 · 449^2 · 577^4 · 641^6 · 673^2 · 929^2 · 1217^2 · 2113^2 · 32993^2 · 21523361`.

Each ratio `R_s / R_{s-1}` for `3 ≤ s ≤ 5` is a positive integer, and the odd part of the ratio is greater than `1`. The `2`-adic valuation on this range is `9 · 2^{s-1} - 3s - 8`. At `s = 6` the resultant is negative and has `2295` bits. Each of the ratios through `s = 5` introduces an odd prime. The prime `65537` is the positive control in the other direction: in `F_{65537}` the residue `3` satisfies `1 + 3 + 3^2 = 13`, and both `3` and `13` lie in `μ_{2^{16}}`, with `3^4 ≠ 1`.

**A product that is a power of `2` `[P]`.** Let a field contain the distinct `N`-th roots of unity, with `N` even and invertible. The quotient `(X^N - 1)/(X + 1)` evaluates at `X = -1` to the derivative `N(-1)^{N-1}`. The same evaluation is `(-1)^{N-1} ∏_{g ≠ -1} (1 + g)`. Therefore

`∏_{g^N = 1, g ≠ -1} (1 + g) = N`.

In the scalar field, `N = 2^{32}` and `2^{2^{37}} ≠ 1`. The integer `2^{32}` does not lie in the Sylow, so the factors `1 + g` do not all lie in the Sylow. The identity fixes their product and leaves each factor free.

**A sample of the shape `Φ_{12}` `[T]`.** Every prime `p = Φ_{12}(-2^a · odd)` with `2 ≤ a ≤ 9`, `odd < 80`, and `p < 2^{50}`, forty primes, has Sylow valuation at most `18`. On each of them the census finds no exotic value of `1 + u + u^2` and no solution of `1 + u ∈ μ_{2^v}`. The sum of `N^2/p` over the forty primes is about `1.10`, and the largest term is about `1.06`, at `p = 241`. The count zero sits at the scale of the random model.

**What remains open `[C]`.** For the scalar prime, an exotic solution of order dividing `2^s` exists if and only if `r` divides `R_s`. The factorisations through `s = 5` show that each ratio introduces an odd prime, and at `s = 6` the resultant has `2295` bits. The factorisations stop before `s = 25`. The doubling identity leaves a space of H-components, and the product of `1 + g` leaves each factor free. The orders `2^{25}` through `2^{32}` remain open. A scalar root would be a second quotient value. The prize is not proved.

## 22. The trit fold, and the charge on the unread cycle

A folded signature has coefficients in `{−1, 0, +1}`, and a collision raises one of them to `±2`. A coefficient in that alphabet squares to `0` or `1`, so the square-mass of a pure trit vector is the number of nonzero places. The gate in section 12 compares that integer with `r^{2/h}`. The sign at one inverse fold is the automorphism `ζ ↦ −ζ` of the antiperiodic basis `Z^h = −1`. The relative norm under that automorphism is the fold of `1 + ζ + ζ^2 − ζ^t`, and the square-mass of the norm is the integer the gate can read. It is not a spin quantum number of the syndrome space.

**The fold `[P]`.** Let `k ≥ 3`, let `ζ` be a primitive `2^k`-th root, and let `σ` send `ζ` to `−ζ`. Then `σ` fixes `w = ζ^2`, and `σ(ζ^t) = (−1)^t ζ^t`. Write `m = 2^{k−2}`, so the fixed field has degree `m` and `w^m = −1`.

For `t = 2s`,

`(1 + ζ + ζ^2 − ζ^t)(1 − ζ + ζ^2 − ζ^t) = (1 + w − w^s)^2 − w = 1 + w + w^2 − 2w^s − 2w^{s+1} + w^{2s}`.

For `t = 2s + 1`,

`(1 + ζ + ζ^2 − ζ^t)(1 − ζ + ζ^2 + ζ^t) = (1 + w)^2 − w(1 − w^s)^2 = 1 + w + w^2 + 2w^{s+1} − w^{2s+1}`.

Both products lie in `ℤ[w]`.

**The collisions `[P]`.** In the power basis of length `m`, two exponents determine the same coefficient if and only if they are congruent modulo `m`. For `m ≥ 8` the constant exponents `0, 1, 2` are distinct. On the even side the six exponents are `0, 1, 2, s, s+1, 2s`. Since `m` is even, `2s ≡ 1 (mod m)` has no solution, and the pairs that do meet are exactly the twelve residues

`s ∈ {0, 1, 2, m/2, m/2+1, m−1, m, m+1, m+2, 3m/2, 3m/2+1, 2m−1}`.

These twelve are distinct for `m ≥ 8`. Off them the six coefficients `1, 1, 1, −2, −2, 1` sit in six different basis positions and the square-mass is `1+1+1+4+4+1 = 12`. Reducing the twelve residues gives

| `s` | basis vector | mass |
|---|---|---|
| `0` | `w^2 − w` | `2` |
| `1` | `1 − w` | `2` |
| `2` | `1 + w − w^2 − 2w^3 + w^4` | `8` |
| `m/2` | `w + w^2 − 2w^{m/2} − 2w^{m/2+1}` | `10` |
| `m/2+1` | `1 + w − 2w^{m/2+1} − 2w^{m/2+2}` | `10` |
| `m−1` | `3 + w + w^2 − w^{m−2} − 2w^{m−1}` | `16` |
| `m` | `4 + 3w + w^2` | `26` |
| `m+1` | `1 + 3w + 4w^2` | `26` |
| `m+2` | `1 + w + 3w^2 + 2w^3 + w^4` | `16` |
| `3m/2` | `w + w^2 + 2w^{m/2} + 2w^{m/2+1}` | `10` |
| `3m/2+1` | `1 + w + 2w^{m/2+1} + 2w^{m/2+2}` | `10` |
| `2m−1` | `−1 + w + w^2 − w^{m−2} + 2w^{m−1}` | `8` |

On the odd side the five exponents are `0, 1, 2, s+1, 2s+1`. The translate `s+1` meets `{0, 1, 2}` at `s ∈ {2m−1, 0, 1, m−1, m, m+1}`. Since `m` is even, `2s+1 ≡ 0 (mod m)` and `2s+1 ≡ 2 (mod m)` have no solution, and `2s+1 ≡ 1 (mod m)` is `s ∈ {0, m/2, m, 3m/2}`. The two moving exponents meet each other only for `s ≡ 0 (mod m)`. The exceptional set is therefore

`s ∈ {0, 1, m/2, m−1, m, m+1, 3m/2, 2m−1}`,

eight distinct residues for `m ≥ 8`. Off them the square-mass is `1+1+1+4+1 = 8`. The eight reductions are `1+2w+w^2`, `1+w+3w^2−w^3`, `1+2w+w^2+2w^{m/2+1}`, `−1+w+w^2+w^{m−1}`, `1−2w+w^2`, `1+w−w^2−w^3`, `1+2w+w^2−2w^{m/2+1}` and `3+w+w^2+w^{m−1}`, of square-masses `6, 12, 10, 4, 6, 4, 10, 12`. Every odd norm therefore has square-mass at most `12`, and every even norm has square-mass at most `26`, with square-mass greater than `12` only at `s = m−1, m, m+1, m+2`.

**The four heavy residues `[P]`, the quartics `[T]`.** The two vectors of mass `26` are `w^2 + 3w + 4` and `4w^2 + 3w + 1`. One further fold `w ↦ −w`, with `z = w^2`, sends them to

`(4 + 3w + w^2)(4 − 3w + w^2) = 16 − z + z^2`, `(1 + 3w + 4w^2)(1 − 3w + 4w^2) = 1 − z + 16z^2`.

Each has square-mass `256 + 1 + 1 = 258`. Both quadratics have discriminant `1 − 64 = −63`. Now `−63 = −1 · 7 · 9` and `9` is a square, so `(−63/r) = (−1/r)(7/r)`. The scalar prime satisfies `r ≡ 1 (mod 4)`, hence `(−1/r) = 1`, and the exponent `(7−1)(r−1)/4` is even, hence `(7/r) = (r/7)`. The same division gives `r ≡ 3 (mod 7)`, so `(r/7) = (3/7)`. The squares modulo `7` are `0, 1, 2, 4`, and `3` is not among them, so `(3/7) = −1` and `(−63/r) = −1`. Neither quadratic has a root in `F_r`, and therefore neither mass-`26` vector does.

The vector at `s = m+2` is already `1 + w + 3w^2 + 2w^3 + w^4`. The vector at `s = m−1` is `3 + w + w^2 − w^{m−2} − 2w^{m−1}`. Since `w^m = −1`, this is `w^{−2}(1 + 2w + 3w^2 + w^3 + w^4)`, and `w^{−2}` is a unit of the Sylow. In `F_r[X]` the gcd of either quartic with `X^{2^{32}} − 1` is `1`. Neither mass-`16` vector has a root in the scalar `2`-Sylow. The same gcd is `1` for `X − 2` and is the full polynomial for `X − 1` and for `X^2 + 1`.

**Where `12` sits against the gate `[P]`.** Section 12 puts `r^{2/128} = r^{1/64}` strictly between `15` and `16`, and section 17 puts `r^{2/256} = r^{1/128}` strictly between `3` and `4`. Square-mass `12` lies under the first and over the second. The fixed field of one fold of `ℚ(ζ_{2^k})` has degree `2^{k−2}`. That degree is at most `128` for `k ≤ 9` and equals `256` at `k = 10`.

Thus let `ζ` be a primitive `2^9`-th root. For every `t`, the fold of `1 + ζ + ζ^2 − ζ^t` is a nonzero element of `ℤ[ζ_{256}]`. Off the four heavy residues its square-mass is at most `12`, hence strictly under `r^{2/128}`, so no prime above `r` divides it, and none divides `1 + ζ + ζ^2 − ζ^t`. At the four heavy residues the fold is one of the four vectors above, none of which has a root in the Sylow. Every Gal(ℚ(ζ_{512})/ℚ)-conjugate is the same statement at another primitive root. Therefore `1 + ζ + ζ^2` is not a power of `ζ`. The excluded fibre of section 17, `u = −1` and the two elements of order `4`, lies in `μ_{256}` and is not a primitive `2^9`-th root. Membership of `u + u^{−1} + 1` in the full group `μ_{2^{32}}`, for `u` of order `2^9`, remains the census of section 17.

At order `2^{10}` the same fold lands in degree `256`, where the gate lies below `4` and the generic square-mass is `12`. The trit bound of section 17 stops one octave earlier: the surviving signatures have square-mass `4` and `6`, which lie under the gate at degree `128` and over the gate at degree `256`.

**The next folds `[T]`.** On the groups of order `128`, `256` and `512`, a second fold has primitive square-mass at most `258`. Exactly two group elements attain `258`, the two quadratics above, and exactly four have primitive square-mass under `16`. Every coefficient vector at this step has content `1`. A third fold has exactly six elements of primitive square-mass under `249`, of masses `2`, `6` and `20`, and the maximum is `66498`. Square-mass `258` lies over `r^{1/32}`, which lies between `249` and `250`. The second fold therefore clears a degree-`64` gate except at the two quadratics, which the discriminant has already removed, and it does not clear a degree-`128` gate. The third fold does not clear the Planck gate.

**The charge on the unread cycle `[P]`.** Let `φ(d) = d(n − d)` on the cycle of `n` points, indices modulo `n`. The second difference is

`2φ(d) − φ(d+1) − φ(d−1) = 2` for `d ≠ 0`, and `−2(n−1)` at `d = 0`,

which is `−2n(δ_0 − 1/n)`. The sum of `φ` is `n(n^2 − 1)/6`, so its mean is `(n^2 − 1)/6`. Constants lie in the kernel of the Laplacian, and the mean-zero potential of the neutral charge `δ_0 − 1/n` is

`G(d) = (n^2 − 1)/(12n) − d(n − d)/(2n)`.

The self-energy is the value at the origin, `(n^2 − 1)/(12n)`. At `n = 128` this is `5461/512`. Since `5461 < 15 · 512`, the self-energy lies under the sub-Planck gate.

Section 12 evaluates `Σ_{k < n} η^k`. For `χ_k(y) = y^k` that evaluation says `Σ χ_k` is `n` at `k ≡ 0` and `Σ y χ_k` is `n` at `k ≡ −1`. The window keeps moments `0` and `1` and drops moment `127`, the mirror of the dipole. The unread space contains the dropped mode. The two dipole modes have the same Laplacian eigenvalue, `2 − ζ − ζ^{−1}` at a primitive `n`-th root `ζ`, equal to `4 sin^2(π/n)`, and that value is the smallest positive eigenvalue of the cycle. The mode is one basis character, so its square-mass in the cyclotomic basis is `1`. The three-atom weights of section 13 already lie in this kernel: their total charge and their first moment vanish, and their third moment does not. The potential of any such charge is its convolution against `G`. The self-energy `5461/512` does not raise the square-mass the gate reads.

**What the fold does not reach `[C]`.** One fold proves that `1 + ζ + ζ^2` is not a power of a primitive `2^9`-th root. The generic square-mass remains `12` at every larger conductor, and at degree `256` the gate lies below `4`. A further fold replaces `12` by integers whose primitive square-mass reaches `258` and then `66498`, both over the Planck gate. The orders `2^{10}` through `2^{32}`, read in the full Sylow, remain open. A scalar root would be a second quotient value. The prize is not proved.

## 23. Status

| claim | tag |
|---|---|
| equality: exactly `B(n, q, d)` zeros, `n ≥ q + d`, forces a product of `d` evaluations | `[P]` |
| a non-product vanishes on at most `B − 1` subsets; the value `B − 1` occurs at `(5, 2, 2)` | `[P]`, sharpness `[T]` |
| vanishing on every `q`-subset, `n ≥ q + d`, forces `f(1, X_1, …, X_q) = 0`; homogeneous `f` is then the zero polynomial | `[P]` |
| the evaluation map in degree `≤ 2` on pairs has a kernel at `n = 3` and none at `n ≥ 4` | `[T]` |
| degree `1` equality is Prony's condition on the coefficient sequence | `[P]` |
| a Hankel minor on the `2`-subsets of a `6`-set attains both the two-star and the full set | `[T]` |
| the aliased two-star is brought under the budget by the junta statement | `[X]` the junta is the two-star |
| a plane through exactly one of the two points of a secant meets the secant at that point; a plane through both contains the line | `[P]` |
| moving one foot of the plane changes the meeting coordinate by `1/(s−α) − 1/(s−β)`, independent of the rest of the plane | `[P]` |
| on `μ_n`, with `2n` invertible, `Σ_{s ≠ α} 1/(α − s) = (n − 1)/(2α)` | `[P]` |
| the product set of the cross factors is injective on a generic 8-set and strictly smaller on `μ_8`, `μ_16`, `μ_32`; at lengths 8 and 10 on `μ_32` it fills `F_{65537}^×` | `[T]` |
| those collisions bring the aliased quotient under the budget | `[X]` the saving at `n = 32` is a few bits |
| the Möbius transformations preserving `μ_n`, for `n` invertible, are `z ↦ ζ z` and `z ↦ ζ/z` | `[P]` |
| the stabilizer of a chord has order `2`, and order `4` when the poles are antipodal; it acts on challenges by `λ ↦ c^q/λ` | `[P]` |
| the de Rham class of the connection form vanishes off the two poles, and `(T−α, T−β)` is a regular sequence | `[P]` |
| on `μ_{32}` every chord has cross factors generating all of `F_{65537}^×`; the length-6 images run from `23300` to `62188` | `[T]` |
| the dihedral stabilizer accounts for the measured coincidences | `[X]` on `μ_{16}`, length `6`, the non-symmetry pairs are `17245` against `6`, and `39357` against `1556` |
| with `M` invertible, functions on a fibre `F_y` are the `M` Fourier coordinates `Ŵ_y(ρ)`, by `C^* C = M I` | `[P]` |
| a constant function on the fibre excites only frequency `0`; a point mass excites every frequency | `[P]` |
| at `a* = 8193` the Planck window hits residue `0` twice and the others once; the sub-Planck window hits no residue once | `[P]` |
| that isomorphism evaluates the coupled system | `[X]` aliasing, a second family, and a spread support are conditions on the same `M` functions, and the count is not evaluated |
| `v_2(r − 1) = 32`, so the character lines of `μ_N` over `F_r` are the lines of `X^N − 1` over `C` | `[P]`, valuation `[T]` |
| at `a* = 8193` the hit vector is mirror-symmetric, and the extra row lies on the axis packet `ρ = 0` | `[P]` |
| the unread function spaces have dimensions `126` and `127`; the budget admits `2^{126}` and excludes `2^{127}` | `[T]` |
| the unread dimension `126` is a count of challenges | `[X]` one is a kernel dimension and the other is a cardinality |
| the Planck gate `r^{1/32}` lies between `249` and `250`, so a trit vector of mass `≤ 64` that vanishes in `F_r` already vanishes over `Q(ζ_{128})`; the sub-Planck gate lies between `15` and `16` | `[T]` |
| a two-moment condition on a smooth quotient has no solution with exterior support of size `1` or `2` | `[P]` |
| a secant of `Γ` contributes exactly its two feet | `[P]` |
| unions of `r` orbits of `z ↦ ab/z` lie on one line and are exterior two-moment challenges; a third moment rejects them | `[P]` |
| the weights at `ζ^3`, `ζ^4`, `ζ^{n/2−1}`, `ζ^{−1}` multiply to `ζ^2`; that smaller-index triple is unique at `n = 16, 32, 64`, and one of six at `n = 256` | `[P]`, uniqueness `[T]` |
| the mirror line is strictly larger than the orbit binomial for every computed `q ≥ 4`; at `(32, 14)` it has `8827` supports and `7473` distinct points against `3432` orbit unions | `[T]` |
| no exterior point occurs for a smooth-fibre two-moment pencil | `[X]` sizes `1` and `2` are empty, and the mirror line is an explicit family of size-`3` points off `Γ` |
| `C(126, 63)` lies between `4` and `5` bits under the budget, and the degree-`1` bound `C(252, 125)` on the same line does not | `[T]` |
| that orbit binomial is the two-moment image | `[X]` collisions shrink the orbit image and defect subsets enlarge the line |
| at `M = 2^{14}` the window hits `8193` packets once and misses `8191`; at the Planck fold `M = 2^{13}` the unread dimensions are `126` and `127` | `[P]` |
| `128 − 2 = 256/2 − 2 = 126`: the Planck unread dimension and the number of free image-pairs one octave below | `[P]` |
| that shared integer identifies the unread kernel with the set of orbit-challenges | `[X]` one is a dimension and the other is a count of pairs |
| `r^{1/64}` is the square root of `r^{1/32}`; the brackets `(15, 16)` and `(249, 250)` satisfy `15² < 249` and `16² > 250` | `[P]` |
| a `126`-dimensional wavefunction carries at most `log₂ 126` bits, between `6` and `7`, while the budget lies between `126` and `127` bits | `[D]` |
| the Planck window is the constant term of every packet plus the first cumulant of the axis; the fold halves the counting deficit per octave | `[D]` |
| `T^n − 1` is separable when `n` is invertible, and the tangent space of `μ_n` is zero | `[P]` |
| functions on `μ_n` are the `M` Fourier coordinates on the quotient; a function is a pullback if and only if every positive frequency vanishes | `[P]` |
| the subgroups of `μ_{2^v}` are exactly `G_j = {x : x^{2^j} = 1}` | `[P]` |
| a geometric progression of length equal to the order of its ratio is a coset, and a shorter one satisfies no recurrence of lower order | `[P]` |
| the power sum of a coset `αH` equals `|H| α^k` when `|H|` divides `k`, and equals `0` otherwise | `[P]` |
| at fold `2^m` a coset with `|H|` dividing `2^m` is seen in every moment of a packet or in none; a larger coset is seen only on the axis, on moments multiple of `|H|/2^m` | `[P]` |
| the square Vandermonde on a support has full rank, so the coset law is the rank-one case | `[P]` |
| `2^{124} ≤ C(128, 64) < 2^{125}` and `C(128, 64) · 2^{128} < r`, while the two-star `C(256, 126) − C(254, 126)` lies strictly between `2^{251}` and `2^{252}` and over the budget | `[T]` |
| faithful transport identifies the challenges with the subsets of the `128`-point quotient | `[X]` the isomorphism is on functions, and the Hankel rank of a support equals its size |
| `x^s Λ = A_s + x^M B_s` with `B_s` monic of degree `s − 1`, and `L_β = A_s + β B_s` satisfies `x^s Λ − L_β = (x^M − β) B_s` | `[P]` |
| a root of `Λ` lies on `L_β` if and only if `B_s` vanishes there or the root's `M`-th power equals `β`; a transverse shift meets `Λ` on at most one fibre per value of `β` | `[P]` |
| a pure kernel reproduces as `L_β = α^s Λ` for every shift, and the shift is transverse if and only if `s` is odd | `[P]` |
| for a deficit-two support the cofactor root equals the mirror `−αγ/δ` if and only if `α^{s+1} − γ^{s+1} = δ^2 (α^{s−1} − γ^{s−1})` | `[P]` |
| an odd shift of an antipodal omission splits as the kept fibre plus `α^2/δ`; an even shift reproduces the locator and is not transverse | `[P]` |
| on `(8, 4)`, `(16, 4)` and `(16, 8)` every transverse shift has at most one split `β`, every split output meets the input, and the transverse splits are the odd kernels, the odd antipodal mirrors, and one even mirror family | `[T]` |
| the odd-shift mirror quadric on a non-antipodal pair is empty through conductor `64` and has `1024` and `5120` solutions on `μ_128` at `M = 32` and `M = 64`, each of which splits | `[T]` |
| in the scalar field every vanishing sum of `4` or of `8` elements of `μ_64` is a union of antipodal pairs; in `F_65537` the residue `2` has order `32` | `[T]` |
| a transverse odd shift has at most one split `β` at every conductor, so a line does not occur in that regime | `[C]` the cofactor of degree `≥ 1` on every fibre but the heavy one is not proved inert |
| for the shift by one place, `S(u) = −(u−1)(u^2−b) T(u)` with `T` the geometric sum whose odd lanes are struck by powers of `b`, and the cofactor is the scalar multiple `C(δu) = −δ^{M−1} T(u)` | `[P]` |
| the butterfly norm of the two halves is `T(u)T(−u) = E(y)^2 − y O(y)^2`, and `T` has no root on the fibre `u^M = 1` when `b^{M/2} ≠ 1` | `[P]` |
| for `M = 4`, the folded signatures of `u + u^{−1} + 1 − b` are the thirteen shapes listed in section 17 | `[P]` |
| the zero signature is the excluded fibre `b = ±1`; signatures of square-mass `2`, the monomials `±2` and `4`, and the coefficient-`3` shapes do not vanish in the scalar field | `[P]` |
| the signatures of square-mass `4` and `6` do not vanish on `μ_{256}`, since both masses lie under the sub-Planck gate | `[P]`, gate `[T]` |
| no element of `μ_{2^{24}}` satisfies `u + u^{−1} + 1 ∈ μ_{2^{32}}` except the two elements of order `4` and `u = −1` | `[T]` |
| those two signatures vanish nowhere in `μ_{2^{32}}`, and `T` has no root on `μ_N` for `M > 4` | `[C]` |
| `u^{−(m−1)} T(u, b) = P(u) − b^{M/4} Q(b u^{−2})`, with `P` and `Q` the reciprocal kernels of lengths `M − 1` and `M/2 − 1` | `[P]` |
| on a `2`-Sylow, in characteristic not dividing `M − 1`, a root of `T` is exactly `b^{M/4} = P(u)/Q(b u^{−2})` with `Q ≠ 0` | `[P]` |
| over `ℂ`, conjugation inverts both roots of unity and fixes both kernels, so `b^{M/2} = 1` | `[P]` |
| in `ℤ[ζ_{2^v}]` the only zeros at `M = 4, 8, 16` and conductors `16`, `64`, and at `M = 4, 8` and conductor `256`, lie on `b^{M/2} = 1`; the counts are `3`, `21` and `105` | `[T]` |
| `F_{65537}` has `65533` roots of the degree-four equation off `b^2 = 1`, and `(u, b) = (2, 57656)` is a root at `M = 8` with `b^4 ≠ 1`; the same exponents have square-mass `4` and `10` in `ℤ[ζ_{2^{16}}]` | `[T]` |
| the kernel ratio has no root on the scalar `2`-Sylow off the excluded fibre | `[C]` |
| for odd `s = 2p + 1`, the singleton cofactor is `δ^{M+s−2} W` with `W = H − b^p G + R` | `[P]` |
| `W = b^p W_1 − (b^{M/2} − 1) R`, so on `b^{M/2} = 1` every odd shift has the zeros of `T` | `[P]` |
| `(u^2 − b) b^{M/2} u^{m−1} (K − b^{2p} K^*) = b^{p+1} u (b^{M/2} − 1)(b^p u^{2q} − b^q u^{2p})` | `[P]` |
| over `ℂ`, every odd-shift zero on `μ_{2^∞} × μ_{2^∞}` lies on `b^{M/2} = 1`; the diagonal `b = u^2` is empty by the half basis | `[P]` |
| at the conductors of section 18, every odd shift has the same integral zeros as `T`, and the off-fibre count is `0` | `[T]` |
| `φ_v(Y) − 2 = (Y − 3)(Y + 1)(Y − 1)^2 ∏_{j=1}^{v−2} φ_j(Y)^2`, and its gcd in `ℚ[Y]` with `Y^{2^v} − 1` is `Y^2 − 1` | `[P]` |
| `φ_{23}, …, φ_{30}` have no root in the scalar `2`-Sylow | `[C]` |
| `(u^2 + u + 1)^2 − u^2 = (u^2 + 1)(u + 1)^2`, so in characteristic not `2` the ratio equals `±1` exactly at `u = −1` and at `u^2 = −1` | `[P]` |
| `db/du = (u^2 − 1)/u^2`, zero on the `2`-power torsion only at the excluded point `u = −1` and at the pole `u = 1` | `[P]` |
| `(u^2 + u + 1)(u^2 − u + 1) = u^4 + u^2 + 1`, hence `b(b − 2) = u^2 + u^{−2} + 1`; at `θ = π/4` the value is `1 + √2` and one fold lands on `1` | `[P]` |
| `sin θ = 2^n sin(θ/2^n) ∏_{k=1}^n cos(θ/2^k)`, and the quadratic coefficient of the binary product tends to `−1/6` | `[P]` |
| that coefficient is the one the Basel product evaluates as `π^2/6` | `[D]` |
| `Q_2(Y) = Y`, `Q_v(Y) = Q_{v−1}(Y^2 − 2)`, and `Norm(1 + 2 cos(2π/2^v)) = −1` for every `v ≥ 3`; the norms of the differences from `±1` are `±2` | `[P]` |
| in `F_r`, for `3 ≤ v ≤ 32`, the product of `u + u^{−1} + 1` over pairs of exact order `2^v` equals `−1`, and no factor is `0` or `±1` | `[P]` |
| the product of the archimedean sizes of `η_v` is `1`; `η_v` is not a root of unity for `v ≥ 3`; the principal size tends to `3` | `[P]` |
| an `r`-adic size of the unit `η_v` is `1`, so a temperature built from it is constant at every finite place | `[D]` |
| `r ≡ 1 + 2^{32} (mod 2^{33})`, so Frobenius has order `2` on the real subfield of conductor `2^{33}` and the next radical does not lie in `F_r` | `[P]` |
| both scalar images of `1 + √2` satisfy `x^{2^{32}} ≠ 1`, and the product of the kernel ratio over pairs equals `−1` through conductor `2^{16}` | `[T]` |
| a torsion value of `u + u^{−1} + 1` at orders `2^{25}` through `2^{32}` | `[C]` the fold produces a second torsion point only when the doubled ratio is already torsion |
| `syn(u)^N = δ(u^3)/δ(u)`, `δ(u) δ(-u) = δ(u^2)`, and `δ(u^{-1}) = δ(u)`, for `δ(u) = (1 - u)^N` | `[P]` |
| an even solution of the doubling equation on `ℤ/16ℤ \ {0}` has four free values | `[T]` |
| `Ψ_k(Z) = Z^{2M} + U_M(Z) + 1` equals `∏ (X - (1 + ζ + ζ^2))` over primitive `2^k`-th roots, and it is separable through conductor `2^6` | `[P]`, separable `[T]` |
| for `s ≥ 2` the gcd of `(Y^2 + Y + 1)^{2^s} - 1` and `Y^{2^s} - 1` in `ℚ[Y]` is `(Y + 1)(Y^2 + 1)`, and `Res(Q_s, (Y + 1)(Y^2 + 1)) = 5 · 2^{3s - 4}`; a prime `q ≡ 1 (mod 2^s)`, `q ≠ 5`, divides the cofactor resultant if and only if `μ_{2^s}` in `F_q` has an exotic solution | `[P]` |
| `R_2, …, R_5` factor as the prime powers in section 21, each ratio `R_s/R_{s-1}` has odd part greater than `1`, and `R_6` is negative of bit length `2295` | `[T]` |
| `∏_{g ≠ -1} (1 + g) = N` on the distinct `N`-th roots, and `2^{2^{37}} ≠ 1` in the scalar field | `[P]`, the power `[T]` |
| in `F_{65537}` the residue `3` gives `1 + 3 + 9 = 13`, with both factors in `μ_{2^{16}}` and `3^4 ≠ 1` | `[T]` |
| the forty primes `Φ_{12}(-2^a · odd)` below `2^{50}` in the stated range have no exotic solution and no solution of `1 + u ∈ μ_{2^v}`; the sum of `N^2/p` is about `1.10` | `[T]` |
| the scalar prime divides `R_s` for some `s` from `25` to `32` | `[C]` |
| the norm of `1+ζ+ζ^2−ζ^t` under `ζ ↦ −ζ` is `1+w+w^2−2w^s−2w^{s+1}+w^{2s}` or `1+w+w^2+2w^{s+1}−w^{2s+1}` | `[P]` |
| for `m ≥ 8` that norm has square-mass at most `26`, and at most `12` off `s = m−1, m, m+1, m+2` | `[P]` |
| the mass-`26` vectors are `4+3w+w^2` and `1+3w+4w^2`; their folds are `16−z+z^2` and `1−z+16z^2`, of discriminant `−63`, and `(−63/r) = −1` | `[P]` |
| the mass-`16` vectors are associate to `X^4+X^3+3X^2+2X+1` and `X^4+2X^3+3X^2+X+1`, and neither has a root in the scalar `2`-Sylow | `[T]` |
| square-mass `12` lies under `r^{2/128}` and over `r^{2/256}`; for a primitive `2^9`-th root, `1+ζ+ζ^2` is not a power of `ζ` | `[P]`, the quartics `[T]` |
| on groups of order `128`, `256` and `512` the second fold has maximum primitive square-mass `258`, two residues at `258` and four under `16`; the third fold has six residues under `249` and maximum `66498` | `[T]` |
| the mean-zero potential of `δ_0 − 1/n` is `(n^2−1)/(12n) − d(n−d)/(2n)`; at `n = 128` the self-energy `5461/512` lies under the sub-Planck gate | `[P]` |
| the fold puts `1+ζ+ζ^2` outside `μ_{2^{32}}` at orders `2^{10}` through `2^{32}` | `[C]` the generic square-mass stays `12` and the gate at degree `256` lies below `4` |

The prize is not proved.
