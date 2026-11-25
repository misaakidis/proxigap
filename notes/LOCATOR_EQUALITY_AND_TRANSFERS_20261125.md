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

The prize is not proved.

## 8. Status

| claim | tag |
|---|---|
| equality: exactly `B(n, q, d)` zeros, `n ≥ q + d`, forces a product of `d` evaluations | `[P]` |
| a non-product vanishes on at most `B − 1` subsets; the value `B − 1` occurs at `(5, 2, 2)` | `[P]`, sharpness `[T]` |
| vanishing on every `q`-subset, `n ≥ q + d`, forces `f(1, X_1, …, X_q) = 0`; homogeneous `f` is then the zero polynomial | `[P]` |
| the evaluation map in degree `≤ 2` on pairs has a kernel at `n = 3` and none at `n ≥ 4` | `[T]` |
| degree `1` equality is Prony's condition on the coefficient sequence | `[P]` |
| a Hankel minor on the `2`-subsets of a `6`-set attains both the two-star and the full set | `[T]` |
| the aliased two-star is brought under the budget by the junta statement | `[X]` the junta is the two-star |

The prize is not proved.
