# The degree-d locator theorem

*2026-11-25. A count for the channel minors of working note §96(s). The same binomial is Lane G's Lemma G2.1, proved there by ordered tuples for clique locators. The argument below slices subsets, divides nothing, and holds in every characteristic. The prize is not proved.*

Let `F` be a field and `Y ⊂ F` a finite set, `|Y| = n`. For a `q`-subset `P ⊂ Y` write `e_k(P)` for the `k`-th elementary symmetric function of its elements, and `e_0(P) = 1`. A polynomial `f ∈ F[X_0,…,X_q]` of total degree at most `d` gives a function on the `q`-subsets by `P ↦ f(e_0(P),…,e_q(P))`. Binomial coefficients outside the range `0 ≤ k ≤ m` are zero, including when `m < 0`.

## 1. Statement

**Theorem `[P]`.** If the function is not identically zero, it vanishes on at most

`\binom{n}{q} − \binom{n−d}{q}`

of the `q`-subsets of `Y`.

The bound is attained whenever `n ≥ q + d`. For distinct `α_1,…,α_d ∈ Y` the product `\prod_{i≤d} \mathrm{ev}_{α_i}` has degree `d`, and it vanishes on exactly the `q`-subsets that meet `{α_1,…,α_d}`.

Two consequences are the ones the pencil needs. At `d = 1` the bound is `\binom{n−1}{q−1}`: a nonzero linear form vanishes on at most the subsets through one point. At `d = 2` the bound is `\binom{n}{q} − \binom{n−2}{q}`: a nonzero quadratic vanishes on at most the subsets that meet some two-point set.

## 2. Two identities

**Absorption.** For integers `m ≥ 0` and `q ≥ 1`,

`(m − q + 1) \binom{m}{q−1} = q \binom{m}{q}`.

If `1 ≤ q ≤ m` both sides equal `m!/((q−1)!(m−q)!)`. If `q = m + 1` the prefactor is zero and `\binom{m}{m+1} = 0`. If `q > m + 1` both binomials are zero.

**Slice identity.** For integers `n ≥ 0`, `q ≥ 1` and `d ≥ 0`,

`d \binom{n}{q−1} + (n − q + 1 − d)\left(\binom{n}{q−1} − \binom{n−d}{q−1}\right) = q\left(\binom{n}{q} − \binom{n−d}{q}\right)`.

The left-hand side is `(n−q+1)\binom{n}{q−1} − (n−d−q+1)\binom{n−d}{q−1}`. Each term is absorption, the second at `m = n − d`. When `n − d < 0` that term is zero on both sides.

## 3. Proof

If `\binom{n−d}{q} = 0`, the claimed upper bound equals `\binom{n}{q}` and holds for every function. Assume for the rest of the argument that `\binom{n−d}{q} > 0`. Then `n ≥ q + d`, so the coefficient `n − q + 1 − d` is at least `1`.

Induce on `q`.

For `q = 0` there is one subset, the empty set. A nonzero value of `f` is a nonzero constant, so there are no zeros, and the bound is `\binom{n}{0} − \binom{n−d}{0} = 0`.

For `q = 1` the evaluation is a univariate polynomial of degree at most `d` on `Y`. A nonzero univariate of degree at most `d` has at most `d` roots, and the bound is `\binom{n}{1} − \binom{n−d}{1} = d`.

Now take `q ≥ 2`. The recurrence `e_k(S ∪ {z}) = e_k(S) + z\, e_{k−1}(S)`, with `e_k = 0` for `k < 0` and for `k` larger than the set, writes the coefficient vector of `S ∪ {z}` as an affine function of `z`. Substituting into `f` produces

`p_S(T) = \sum_{j=0}^{d} A_j(S)\, T^j`.

Each coefficient `A_j` is the evaluation of a polynomial of total degree at most `d` on the elementary symmetric coordinates of the `(q−1)`-subset `S`. The powers of `z` are collected by multiplying affine linear forms, with no division, so the same polynomials `A_j` are defined in every characteristic.

Let `Z` be the set of `q`-subsets where `f` vanishes, and for each `(q−1)`-subset `S` let `r(S)` be the number of `z ∈ Y \ S` with `p_S(z) = 0`. Every member of `Z` has `q` subsets of size `q−1`, so

`q\,|Z| = \sum_S r(S)`.

Let `E` be the set of those `S` for which `p_S` is the zero polynomial. Then `r(S) = n − q + 1` for `S ∈ E`. If `S ∉ E`, the univariate `p_S` is nonzero of degree at most `d`, so `r(S) ≤ d`.

If every `A_j` is the zero function, every `p_S` is the zero polynomial, every `q`-subset lies in `Z`, and `f` is identically zero, which is excluded. Let `j` be the largest index for which `A_j` is not the zero function. Then `E` is contained in the zero set of `A_j`. For `S ∉ E` one has the sharper `r(S) ≤ j`: off the zero set of `A_j` the degree equals `j`, and on the rest of the complement of `E` the degree is strictly smaller.

The inductive hypothesis, applied to `A_j` on the `(q−1)`-subsets of the same ground set, gives

`|E| ≤ \binom{n}{q−1} − \binom{n−d}{q−1}`.

The inductive call sits in the same nontrivial range, because `n ≥ q + d = (q−1) + d + 1`. Write `U = \binom{n}{q−1}` and `V = \binom{n−d}{q−1}`. The coefficient `n − q + 1 − j` is at least `n − q + 1 − d ≥ 1`, so the right-hand side below increases with `|E|`, and

`q\,|Z| ≤ j\,(U − |E|) + (n − q + 1)\,|E| = j\, U + (n − q + 1 − j)\,|E|`

`≤ j\, U + (n − q + 1 − j)\,(U − V)`.

The slice identity with this `d` in place of `j` says that the same expression at `j = d` equals `q` times the target. The difference between them is

`(d − j)\, U − (d − j)\,(U − V) = (d − j)\, V ≥ 0`.

Hence `q\,|Z| ≤ q \left(\binom{n}{q} − \binom{n−d}{q}\right)`.

## 4. Sharpness

Let `α_1,…,α_d` be distinct elements of `Y`, and assume `n ≥ q + d`, so the complement `Y'` still contains a `q`-subset. The evaluation `\prod_{y ∈ P}(α − y)` is the linear form `\sum_{k=0}^{q} (−1)^k e_k(P)\, α^{q−k}` in the elementary symmetric coordinates, and it vanishes if and only if `α ∈ P`. The product of `d` such forms has degree `d`. It vanishes if and only if `P` meets `{α_1,…,α_d}`, a set of size `\binom{n}{q} − \binom{n−d}{q}`, and on any `q`-subset of `Y'` every factor is nonzero. The function is therefore not identically zero, and the bound of the theorem is attained.

The same examples specialise. One evaluation attains the linear bound, on the star of a point. A product of two evaluations attains the quadratic bound, on the union of two stars.

For `n < q + d` the complementary binomial vanishes, the bound is the set of all `q`-subsets, and the product above is the zero function: every `q`-subset meets a set of `d` points. The interesting range is exactly the range in which the proof runs.

## 5. One channel pencil

By §96(s), a quotient configuration `P` of a channel pencil is bad if and only if every `2 × 2` minor `G_{ij}(v(P))` vanishes. Each minor is a polynomial of total degree at most `2` in the coefficient vector of the locator of `P`.

**Corollary `[P]`.** On one pencil and one quotient ground set of size `n`, the bad `q`-subsets are either all `\binom{n}{q}` of them, or at most `\binom{n}{q} − \binom{n−2}{q}` of them.

If some minor is not the zero function, the bad set is contained in its zero set and the theorem applies at `d = 2`. If every minor is the zero function, every `q`-subset is bad.

The count does not need a radical lemma. The first branch is the statement that every minor vanishes as a function on `q`-subsets; it is not the statement that those minors are the zero element of the polynomial ring. That first branch is the law subspace of §96(q): a line of `W_α` meets every quotient hyperplane, and the count is the full binomial. The second branch is attained by a product of two evaluations, which is the two-point capture of §96(q), Claim 3. The theorem bounds every quadratic. It does not claim that a non-extremal minor is much smaller than the extremal one.

## 6. The estimate written in §96(s)

Section §96(s) invokes the ordered Schwartz–Zippel count `B = 2q\, n^{q−1}/q!` and reads it as `(2q/n)\binom{n}{q}`. The slicing keeps the falling factorials. Its ratio to the binomial is

`1 − \frac{(n−q)(n−q−1)}{n(n−1)}`.

While `q` is small beside `n`, this ratio and `2q/n` are close, and `B` lies below the binomial. At the binding quotient they separate. The harness `experiments/degree2_locator_theorem.py` records the following values.

| `(n, q)` | `2q/n` | zero fraction | `log₂(B / \binom{n}{q})` |
|---|---|---|---|
| `(16, 2)` | `0.250` | `0.2417` | `−1.907` |
| `(129, 18)` | `0.279` | `0.2605` | `−0.047` |
| `(129, 19)` | `0.2946` | `0.2739` | `+0.248` |
| `(129, 63)` | `0.9767` | `0.7402` | `+26.562` |

On a `129`-point set the ordered count `B` drops below the binomial only for `q ≤ 18`. At `q = 63` one has `log₂ B = 151.678` and `log₂ \binom{129}{63} = 125.116`, so `B` is larger than the number of configurations by `26.562` bits. No set of `q`-subsets has size greater than `B`, and the implication "more zeros than `B` forces every minor to vanish" does not fire on the binding family.

The slicing implication fires as soon as the zero count passes the two-star. That is a count. The measurements recorded in §96(s) have `q ≤ 3`, which lies inside the range where `B` is still smaller than the binomial, so those rows could not show the separation.

The fraction `2q/n` is the size of a two-point capture before the intersection of the two stars is removed. The intersection is `\binom{n−2}{q−2}`, and removing it is what replaces `2q/n` by the ratio above. At `(129, 63)` the two ratios are `0.9767` and `0.7402`.

## 7. The answer point

The budget is `r · 2^{−128}`, with `r` the BLS12-381 scalar prime

`r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`.

A nonnegative integer count `σ` lies under the budget when `σ · 2^{128} ≤ r`. One has `log₂ r − 128 = 126.857`.

At `a* = 8193` a rank-1 constant-row pencil has a single-row channel only for `a ≤ 2M − 1` (§96(l) `[P]`, for that class). Among dyadic scales this is `M = 8192` only. The quotient has `n = N/M = 128` points, and the projective reading of the census has `129`. The weight is `e = 2^{19} − 8193 = 516095 = 8192 · 63 − 1`, so a fibre decomposition occupies at most `63` fibres of length `8192`, with one hole in total.

For one pencil the corollary gives both branches below. Each comparison is the integer test against `r`, and the bits are `log₂ r − 128 − log₂ σ`.

Full branch, every minor the zero function:

| count | `log₂` | margin (bits) | copies that fit |
|---|---|---|---|
| `\binom{129}{63}` | `125.116` | `1.741` | `3` fit, `4` do not |
| `\binom{128}{63}` | `124.149` | `2.708` | `6` fit, `7` do not |

The margins on the last fitting copy are `0.156` bits for three copies of `\binom{129}{63}`, and `0.123` bits for six copies of `\binom{128}{63}`.

Proper-minor branch:

| count | `log₂` | margin (bits) |
|---|---|---|
| `\binom{129}{63} − \binom{127}{63}` | `124.682` | `2.175` |
| `\binom{128}{63} − \binom{126}{63}` | `123.723` | `3.134` |

One Planck pencil fits on either branch. Three full pencils of the `129`-point binomial fit, and a fourth does not. That is the room in the safety budget at the answer point.

## 8. What the count does not close

The theorem bounds one pencil on one quotient. Safety is a bound for every line, summed over residuals and over scales. Three steps remain, and none of them is a sharper degree.

**(i) The number of residuals on one line `[C]`.** At the `129`-point binomial the budget holds for three full pencils and fails for four. Section §96(m) measures nullspace `0` for two families of one scale with different residuals, at `N = 16`, `a = 3`. That is one small parameter. It is not a proof that every line carries at most three Planck pencils.

**(ii) Aliased scales `[C]`.** At `M = 4096` one has `a* = 2M + 1`, so every residue class is hit at least twice. The theorem still applies. Its proper-minor branch is the two-star `\binom{256}{126} − \binom{254}{126}`, with `log₂ = 251.200`, which exceeds the budget by `124.342` bits. The full branch is larger (`log₂ \binom{256}{126} = 251.628`). The cutoff of §96(l) removes the full branch for rank-1 constant-row pencils, and §96(n) measures that the `M = 4096` family vanishes at `a = 2M + 1`. Neither statement bounds the zero set of a nonzero Hankel minor at an aliased scale. The degree-`d` theorem does not see the shifts inside one channel, and its quadratic bound is attained by a product of evaluations, so the abstract bound is sharp for the class it quantifies.

**(iii) Supports that are not one quotient subset `[C]`.** Section §96(bb) writes a general support as occupied fibres minus holes. The theorem applies to the quotient locator of the occupied fibres. It does not bound the sum over hole patterns. The spread supports of §96(y), those with no full fibre, are this remainder.

The Deligne–Katz step of §96(bb), the Fermat delta of §96(ff), and the Basel sum of §96(ee) are not inputs. The Fermat identity remains a congruence. Every count below the budget is already smaller than `r`, so the residue class modulo `r` would determine the integer, but the identity has degree about `2(r−1)` and is not a small evaluation. The degree-`d` count is an evaluation of that kind, and it becomes one only after the support has been reduced to a single quotient subset.

The prize is not proved.

## 9. Status

| claim | tag |
|---|---|
| degree-`d` bound, every field; attained for `n ≥ q + d` by a product of `d` evaluations | `[P]` |
| one pencil is the full binomial, or at most the two-star | `[P]` |
| at `(129, 63)`, `log₂(B/\binom{129}{63}) = 26.562` and the zero fraction is `0.7402`; `B` lies under the binomial only for `q ≤ 18` | `[T]` `experiments/degree2_locator_theorem.py` |
| `3\binom{129}{63}` and `6\binom{128}{63}` lie under `r·2^{−128}`; `4\binom{129}{63}` and `7\binom{128}{63}` do not | `[T]` same harness |
| the two-star at `(256, 126)` lies above the budget | `[T]` same harness |
| a line carries at most three Planck pencils | `[C]`, with the `N = 16` measurement in §96(m) |
| a nonzero minor at an aliased scale has its zero set under the budget | `[C]` |
| the sum over hole patterns is under the budget | `[C]` |

The prize is not proved.
