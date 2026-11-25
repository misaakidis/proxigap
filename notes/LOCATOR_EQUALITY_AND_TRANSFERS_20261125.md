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

## 16. Status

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

The prize is not proved.
