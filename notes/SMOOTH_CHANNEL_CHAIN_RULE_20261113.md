# The smooth channel: one chain rule

Working note, 2026-11-13. It records a direction. The traditional device is
the fact that a nonzero polynomial over a field vanishes on a controlled
fraction of the field. The prize's three specialisations — a smooth
domain, a split prime, and an unfolded Reed–Solomon code — are the
conditions under which the bad challenges of mutual correlated agreement
are the zeros of one such polynomial, and under which that polynomial
folds along the domain. This note does not evaluate the polynomial. It is
not a banked result and not a change to the scoreboard.

**Status: nothing here proves the conjecture. The prize is not proved.**

Tags as in AGENTS.md. `[P]` is a derivation from LANDING, from
`notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md` (cited as BC), or from
`notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md` (cited as DQ). `[C]` is a
conjecture. `[D]` is a reading. The arithmetic walls already recorded in
BC 24 and BC 25 are used as stated there; they are not re-derived and
not ignored.

## 1. The channel

The prize, in the form fixed by LANDING §1 and §2.3, is about one code.
`RS[F, L, k]` is the space of functions `L → F` that are restrictions of
polynomials of degree less than `k`. The domain `L` is smooth: a
multiplicative coset of a subgroup of `F*` whose order `N = 2^m` is a
power of two. The rate `k/N` is one of `1/2, 1/4, 1/8, 1/16`. The field
in the deployed range satisfies `|F| < 2^256` and, at the structural
primes, `N` divides `|F| - 1`, so a primitive `N`-th root lies in `F`.
That is the split prime. The code is unfolded.

`[P]` Three facts come with those hypotheses and are easy to separate
from the open bound.

1. **Reed–Solomon.** Any `k` distinct points of `L` are an information
   set. The evaluation matrix on them is a Vandermonde matrix on distinct
   nodes, so its determinant is a product of differences of field
   elements and is nonzero. Equivalently, the code meets the Singleton
   bound. A window of `k` consecutive frequencies is the classical case
   of this fact, and it is Chebotarev's theorem when the domain is the
   multiplicative group of a prime field.

2. **Smooth.** Multiplication by the unique element of order `2` in `L`,
   and the squaring map, are endomorphisms of the domain. In the
   coordinate `X`, one stage of the squaring map is the butterfly
   `f(X) = A(X^2) + X B(X^2)`. BC 14: the change of coordinates has
   determinant `-2X`. BC 25: the Fourier matrix of the domain factors
   into these stages.

3. **Split.** At a prime with `N` dividing `p - 1`, the group algebra
   `F_p[C_N]` is split and semisimple: `X^N - 1` has `N` distinct roots.
   The norm of `1 - ζ` is `2`, so `1 - ζ` and `2` are units in `F_p`.
   The butterfly determinant `-2X` is a unit on `L`. Folding loses no
   rank by itself (BC 14). A minor that is a unit times a power of
   `1 - ζ` in characteristic zero is therefore nonzero at every such
   prime (BC 24, the 2-part principle).

`[D]` Read as a channel, the three facts are one sentence. A message is
a polynomial of degree less than `k`. The smooth domain is a cascade of
binary stages. Each stage is invertible over the split field. Any `k`
positions are a sufficient statistic for the message.

## 2. The traditional technique

`[P]` Over a field, a nonzero polynomial of degree `d` vanishes at at
most `d` points of a line, hence on at most a fraction `d/|F|` of `F`.
This is the Schwartz–Zippel lemma on a line, and it is the information
bound the prize's soundness formula can absorb: LANDING §6 writes the
knowledge error as `ε_mca` plus a list term plus a query term, and a
fraction `d/|F|` is an `ε` of that shape.

The lemma has two inputs and no others. The function whose zeros are
being counted must be a polynomial, and it must not be the zero
polynomial. Everything else is a degree.

`[D]` Chebotarev's proof, the Vandermonde product, and Gaussian
elimination are the same technique in the special case where the
polynomial is a determinant and the determinant factors. The product of
the pivots is nonzero because each pivot is a difference of distinct
nodes. Logarithmically the product is a chain rule: the log-volume of a
composed linear map is the sum of the log-volumes of the stages. That
additivity holds for a composition. It does not hold for a sum of
compositions.

## 3. Where the cascade is actually a sum

`[P, BC 25]` One butterfly, rows grouped by classes modulo `N/2`,
columns split by parity, expands by Cauchy–Binet:

    M_N(T, B) = sum over admissible assignments c of
                  (unit) 2^(#pairs) M_{N/2}(U_e(c), B_e/2)
                                    M_{N/2}(U_o(c), B_o/2).

A pair on the row side feeds both halves. A single is assigned to one
half or the other. Recursing gives a sum over routings. No live routing
implies the minor is zero. Exactly one live routing implies the minor is
a unit times a power of `1 - ζ`.

`[P, BC 24]` Two cheaper reductions do something weaker. Reducing
modulo `1 - ζ` sends every root of unity to `1` and returns Lucas's
digit; the set `T` disappears. Reducing modulo `2` keeps `T` as a set
and decides the first `2`-adic digits of the minor, which is the mod-2
record of BC 5–8, and stops there. Vandermonde minors, and minors the
fold identity reduces to Vandermonde minors, do have `2`-power norm.
From `N = 16` on, the pair-free one-hole minors of BC 1 do not: odd
primes appear in their norms. Those minors are sums of more than one
live routing.

`[D]` The expansion is the right census and the wrong proof. It replaces
the butterfly, which over the split field is one invertible linear map,
by a sum of maps. A sum of units can vanish, and a sum of `2`-power-norm
terms can have odd norm. The chain rule for volume applies to the map
before it is expanded.

## 4. The necessary condition

`[D]` The prize is what makes the unexpanded map a polynomial channel
of a single variable, the verifier's challenge `γ`.

Mutual correlated agreement, as in LANDING §2.4, quantifies over pairs
of functions `f1, f2` and over `γ ∈ F`. A challenge is bad when some
large `S ⊂ L` carries `f1 + γ f2` in the code while the interleaved pair
`(f1, f2)` is not in the interleaved code on that same `S`. The
quantifier over `S` is real. What the definition contributes is that the
witness `S` for the point is the set being tested for the pair, so the
predicate is one predicate in the pair `(γ, S)`. Eliminating `S` and the
unknown codeword from a Reed–Solomon agreement condition is a resultant
of Vandermonde systems, and a resultant of polynomials linear in `γ` is
one polynomial in `γ`. Smoothness makes that determinant a Fourier minor
of the kind expanded in BC 25, so the butterfly is an endomorphism of
its rows and of its columns. At the split prime the polynomial over `F`
is the reduction of the characteristic-zero minor, and the butterfly
determinant is a unit, so the reduction does not send a nonzero stage
to the zero map.

`[C]` **Chain rule for the challenge polynomial.** For an unfolded
Reed–Solomon code on a smooth domain over a split prime, the bad
challenges `γ` are the zeros of one polynomial `Φ`, not the zero
polynomial outside the explicit periodic families already counted by the
attack side, and

    deg Φ_N  ≤  deg Φ_{N/2}  +  1

at each butterfly, the `+1` being the degree of one stage in `γ`. The
resulting degree, divided by `|F|`, is the bound the soundness formula
asks for.

`[D]` The three hypotheses are necessary for this statement in the
following precise sense.

- Without Reed–Solomon the consistency condition is not a Vandermonde
  determinant, so it need not be a polynomial in `γ`, and Schwartz–Zippel
  has nothing to count.
- Without smoothness the butterfly is not an endomorphism of the domain,
  so the determinant does not satisfy a relation that replaces `N` by
  `N/2`. The degree would be the degree of a sum of routings, which is
  the union bound the cascade exists to avoid.
- Without the split the stage determinant `-2X` need not be a unit, and
  a nonzero characteristic-zero polynomial can reduce to the zero
  polynomial. That reduction is exactly an odd prime of the norm dividing
  the field characteristic (BC 24). The `2`-part never causes it.

None of the three is a convenience of implementation. Each removes one
way the traditional lemma can fail to apply.

## 5. The lemma that would make the rule a proof

`[C]` **Unexpanded stage.** Let the rows be pair-free and the columns an
interval of frequencies with at most one hole. Form the Fourier matrix
of the smooth domain and reorder it by one butterfly, without expanding
the determinant. Its Schur complement is a unit of the split field times
one Fourier minor of the same shape on the folded domain, of size one
less in the hole or of size half in the interval.

`[D]` If this is true, the chain rule is immediate and has no branches.
A gapless interval folds to a gapless interval, whose minor is the
Vandermonde product, nonzero by Reed–Solomon. A one-hole interval folds
to a one-hole interval. Pair-free rows fold to pair-free rows, because a
difference `N/4` downstairs would be a difference `N/2` upstairs (BC 26).
Every stage contributes a unit. The characteristic-zero minor is a unit
times a power of `1 - ζ`, up to the Vandermonde product of the leaves,
hence nonzero. Its reduction at every split prime is nonzero. The
challenge polynomial, being that minor with the message entries linear
in `γ`, has degree equal to the number of stages that actually see `γ`,
and is not the zero polynomial.

`[D]` The same identity is what Cauchy–Binet expands. Unique routing is
the case where the expansion happens to have one term, already proved in
BC 25 to give `2`-power norm. The lemma is the statement that the sum,
while really a sum, equals the unexpanded complement, which is one term.
Vandermonde's Leibniz formula is the model: many permutations, one
product. Reed–Solomon is the hypothesis under which the permutation sum
of a window still collapses, because one side of the matrix is a
geometric progression. Pair-free is the hypothesis under which no factor
of that product is a difference `x - (-x)`.

`[P]` The gapless case of the lemma is the ordinary Vandermonde
factorisation, and it is true. The one-hole case is the identity

    det( x_i^{b} )_{b ∈ {0,...,n}\{n-j}}
        = (unit)  (∏_{i < k} (x_k - x_i))  e_j(x),

so the lemma, for a single stage that has not yet been folded, is
exactly the nonvanishing of `e_j` on a pair-free set. Folding has to be
used before this identity, not after it. After it, one has returned to
BC 1.

## 6. The archimedean volume is the same chain rule

`[D]` DQ studies one coefficient, the middle one, as the constant term
of one trigonometric polynomial `G`. Akhiezer's description of
quadrature on a polynomial preimage is the archimedean form of the
unexpanded stage. The positive set of `G` is the preimage of a
half-line under one map, and the functional equation

    G(φ) G(φ+π) = 2^{-n} G_{T^2}(2φ)

is one stage of the cascade. Pair-free is the statement that `G` and
`G(·+π)` are coprime, so the stage does not divide by a common zero and
the log-volume is the sum of the log-volumes. DQ 10.2 records the
resulting sufficient condition: a half-degree measure on the free set
lifts to a certificate. That is the chain rule at the symmetric stage.
It is a proof of nonvanishing whenever the free set carries the measure.
It is not yet the lemma of section 5, and DQ 10.4 records why expanding
the stage and pushing a finished certificate down does not evaluate the
folded minor.

`[P]` Galois acts by odd dilation on the coefficient, and a field
embedding is injective. Nonvanishing of `e_j(T)` at one embedding is
nonvanishing of the algebraic integer, hence at every embedding. An
archimedean certificate at one favourable dilation proves the
characteristic-zero half for the whole Galois orbit. It does not by
itself control the odd part of the norm, which is the split-prime half.

## 7. What the bound would be, if the lemma holds

`[D]` Each stage that the challenge enters has degree `1` in `γ`. A
tower of height `m = log_2 N` therefore contributes degree at most `m`
from the folds themselves, times the degree of one resultant that has
already eliminated the agreement set. The resultant is one polynomial
because the predicate of section 4 is one predicate in `(γ, S)`. The
degree that remains is the degree of one determinant of size the
window, linear in the message coefficients. That is polynomial in `N`
of degree equal to the window, not exponential in `N`. Divided by `|F|`
in the prize range, a polynomial of degree `N^{O(1)}` is far below
`2^{-128}` once `|F|` is larger than that polynomial. This paragraph is
conditional on section 5. It is not a degree calculation, because the
Schur complement has not been shown to be a single minor of half the
size.

`[D]` The periodic families, where the polynomial is identically zero,
are the attack side. They are the codewords that really do agree, and
the cascade is lossless for them in the other sense: every stage is
exactly dependent, because a coset of a subgroup meets the kernel of a
stage in a whole fibre. Pair-free is the exclusion of that fibre. The
chain rule is a statement about sections; the attack is the statement
about fibres. They are the two directions of one stage.

## 8. What this direction does not claim

The lemma in section 5 is not proved. In particular this note does not
assert that a pair-free one-hole minor has `2`-power norm. BC 24 records
that from `N = 16` those minors meet odd primes, so any proof that
stops at "unique routing" does not cover them. The lemma has to identify
the sum of routings with one complement whose value is nonzero for a
reason a sum of units need not be.

Nothing here bounds `ε_mca` for a general pair of messages, a general
pencil, or a prime that divides the odd part of a minor. BC 15's zero
at `F_97` is a reminder that a split prime can divide an odd norm; the
chain rule removes that possibility only for minors that really are
products of butterfly units and a Vandermonde. Schwartz–Zippel is not
applied to a polynomial that might be identically zero. The quadrature
conjecture of DQ is not proved by being renamed a volume.

WUP-0, WUP-p, and the prize remain open.

## 9. The same channel, as a code

The prize fixes a code, not only a matrix. This section rewrites the
cascade in that language. The decomposition of an arbitrary domain set
into full fibres and a remainder section is unique, so it is one
statement about every agreement set.

`[P]` **A coset is the subgroup, up to a monomial.** Let `L = gH` with
`H` the subgroup of `N`-th roots. Evaluation of `f` on `L` is evaluation
of `f(gX)` on `H`. The coefficient of `X^i` is multiplied by `g^i`. That
diagonal is invertible, and the coordinate map `h ↦ gh` is a bijection.
Distance, dimension, and folding are unchanged by passing to `H`.

`[P]` **At a split prime the dual of Reed–Solomon on `H` is
Reed–Solomon.** The derivative of `X^N - 1` at `h ∈ H` is `N h^{N-1}`.
Since `p` is odd, `N` is invertible, and since `h^N = 1` one has
`1/(N h^{N-1}) = h/N`. The dual of the evaluation code of polynomials of
degree less than `k` is the set of functions `h ↦ (h/N) p(h)` with
`deg p < N - k`. Multiplication of all coordinates by a fixed character
shifts the frequency window, so this code is monomial-equivalent to
`RS[F, H, N-k]`. On a generic domain the dual multipliers are an
arbitrary GRS weight vector and need not fold. Smoothness puts them on
the group; the split makes `N` a unit so that the weight is a character
rather than zero.

`[P]` **The prize rates are the rates the fold preserves.** Let `k` be
even and write `f(X) = A(X^2) + X B(X^2)`. The top power `X^{k-1}` is
odd, so it lands in `B` at degree `k/2 - 1`, and the top even power
`X^{k-2}` lands in `A` at the same degree. Thus `A` and `B` are
Reed–Solomon codes of dimension `k/2` on a domain of size `N/2`. The
rate of each is `k/N`. Every rate in `{1/2, 1/4, 1/8, 1/16}` is fixed
by every stage of the tower. An odd dimension would split into
`⌈k/2⌉` and `⌊k/2⌋` and leave the menu; the prize never asks for one.

`[P]` **A pair-free locator has coprime folds, and a pure fold is an
antipodal codeword.** Let `f = ∏_{t ∈ T} (X - α_t)` with the `α_t`
distinct and no two negatives, and write `f(X) = A(X^2) + X B(X^2)`.
Then

    A(Y)^2 - Y B(Y)^2 = c ∏_{t ∈ T} (Y - α_t^2),

the right-hand side square-free. A common root of `A` and `B` would be
a double root of the left-hand side. Hence `gcd(A, B) = 1` in `F[Y]`.
If instead `B = 0`, then `f(X) = A(X^2)` and `f(α) = 0` implies
`f(-α) = 0`. If `A = 0`, then `f(X) = X B(X^2)` and again `f(α) = 0`
implies `f(-α) = 0`. A codeword that uses only one side of the butterfly
vanishes on full fibres. Sections are exactly the locators that use both
sides and keep them coprime.

`[P]` **One-hole minors are minimum-weight codewords in a coordinate
hyperplane.** The code `RS[F, L, n+1]` has distance `N - n`. A codeword
of that weight vanishes at exactly `n` points and is a scalar times
their locator, whose monomial coefficients are the elementary symmetric
functions of those points. It lies in the hyperplane where the
coefficient of `X^{n-j}` vanishes if and only if `e_j` of its zero set
vanishes. Pair-free minimum-weight codewords are the codewords the
conjecture forbids from every coordinate hyperplane.

## 10. Agreement sets are fibres plus a section

`[P]` Every subset `S ⊂ L` decomposes uniquely into full fibres of the
squaring map and a remainder that meets each fibre in at most one point.
On a full fibre `{α, -α}` the map

    (A, B) ↦ (A(α^2) + α B(α^2), A(α^2) - α B(α^2))

has determinant `-2α`, a unit in the split field for `α ∈ L`. One full
fibre is exactly one symbol of the folded pair `(A, B)`. On a remainder
point the same map yields one linear form in `(A, B)`, with the sheet
`α` known because the remainder is a section.

`[D]` This is the coding form of the unexpanded stage. Fibres are
symbols of the folded Reed–Solomon code of the same rate, so an
agreement set made entirely of fibres is an ordinary agreement set one
stage down. The pair `(A, B)` is an interleaving of two codes of that
same rate. LANDING's Theorem 4.7 says interleaving does not change
`ε_mca` for an additive code, and both components are Reed–Solomon, so
the interleaved folded pair has the same `ε_mca` as one component. That
identifies the fibre part of the problem with the original problem at
half the length. It does not by itself identify the two numerical
values. The remainder section contributes one mixed check per point.
Those checks are a twisted Fourier minor of the section against the
frequency window of `(A, B)`. The minor is the matrix of section 5.

`[C]` **Coding form of the chain rule.** For a dyadic-rate Reed–Solomon
code on a smooth domain over a split prime, a bad challenge is either a
bad challenge of the folded code on the fibres of its agreement set, or
a vanishing of the twisted Fourier minor of the remainder section. The
first alternative inducts. The second is a polynomial condition in `γ`
of degree one per stage, nonzero unless the remainder meets a fibre.

`[D]` The two alternatives are not a split of the theorem into cases.
They are the two outputs of the unique decomposition of `S`. The attack
side is the situation in which every fibre that meets `S` meets it
fully and the folded instance is one of the periodic families. The
safety side is a section whose minor is a unit. Coprimeness of `A` and
`B` is what keeps a section from masquerading as a fibre: a common root
would be a squared node, and pair-free forbids it.

## 11. What the code language makes visible

`[D]` Generic codes of the same distance have no fold, no dual that
stays in the family, and no rate that is an integer power of one half.
Johnson's bound is the best that distance alone can say, and it is the
bound the prize is asking to pass. The extra input is all in section 9:
the dual is the same code, the fold is a code homomorphism that
preserves the rate, and a pair-free zero set cannot lie in one
homomorphic component. A proof that uses only the Hamming distance will
stop at Johnson. A proof that uses the homomorphism has the chain rule
of section 10 available, and the degree it produces is the number of
stages a section actually crosses.

`[D]` The coordinate-hyperplane formulation shows why a `2`-power norm
is the wrong target for the whole minor. A minimum-weight codeword is
an arbitrary section, and BC 24 already finds odd primes in the norms
of those locators' coefficients from `N = 16`. The coding claim is not
that the coefficient is a unit. It is that the codeword is not
orthogonal to the corresponding dual codeword. The dual codeword is
itself a Reed–Solomon codeword, by section 9, so the inner product is
another evaluation minor of the same family, one stage smaller when the
fibre decomposition is applied to it. That is the same lemma as section
5, read in the dual code.

Nothing in this section computes `ε_mca`. The decomposition is proved.
The identification of bad challenges with folded challenges plus one
minor is not.

## 12. What these properties prove

Two statements are proved here. Both use that the domain is a cyclic
group of 2-power order, so it has a unique element of order 2 and a
unique subgroup of each order. The first is the geometric-progression
case, where the traditional q-binomial theorem applies verbatim because
the order is longer than the progression. The second is the inductive
step across that unique subgroup, which closes whenever one side of the
subgroup is small. The remaining case is named at the end.

`[P]` **An arithmetic progression shorter than the order has every
coefficient nonzero.** Let `ζ` be a primitive `N`-th root of unity,
`N = 2^m ≥ 2`, in `C` or in a field whose characteristic does not divide
the denominators below. For `0 ≤ k ≤ n < N`,

    [n choose k]_ζ = ∏_{0 ≤ i < k} (ζ^n - ζ^i)/(ζ^k - ζ^i).

Each factor is nonzero: `0 < k - i < N` and `0 < n - i < N`, so neither
`ζ^{k-i}` nor `ζ^{n-i}` equals 1. The q-binomial theorem gives

    ∏_{0 ≤ i < n} (1 + z ζ^{a+i})
        = ∑_{0 ≤ k ≤ n} z^k ζ^{a k + k(k-1)/2} [n choose k]_ζ.

Every coefficient is a power of `ζ` times a nonzero Gaussian binomial.
If `n ≤ N/2`, the exponents `a, a+1, ..., a+n-1` span a diameter
`n - 1 < N/2`, so the set contains no pair differing by `N/2`. Thus
every pair-free arithmetic progression of this form — in particular
every interval of length at most half the domain — has `e_k ≠ 0` for
every `k`. The full group, `n = N`, is the case the same product kills:
`ζ^N - ζ^i = 1 - ζ^i` vanishes in the numerator as soon as a hole is
asked for, and that set contains antipodes. The length restriction is
sharp.

`[P]` **Parity splits as a product, along the unique index-2
subgroup.** Let `N ≥ 4`, `η = ζ^2`, and let `T` be pair-free. Write
`A = {t/2 : t ∈ T, t even}` and `C = {(t-1)/2 : t ∈ T, t odd}`. Both are
pair-free subsets of the unique subgroup of index 2, read on `μ_{N/2}`:
a difference `N/4` there would be a difference `N/2` in `T`. In the
polynomial ring,

    ∏_{t ∈ T} (1 + ζ^t z) = P_A(z) · P_C(ζ z),

where `P_A` and `P_C` are the same generating functions for `A` and `C`
at the root `η`. This is the chain. There is no sum and no choice of
routing: each exponent has one parity.

`[P]` **In characteristic zero the two sides of the product cannot
cancel each other.** Let `e_j(A)` and `e_j(C)` be the coefficients of
`P_A` and `P_C`, lying in `Z[η]`. The coefficient of `z^n` in the
product is

    ∑_{i+j = n} e_i(A) e_j(C) ζ^j.

Group even and odd `j`. Since `ζ^2 = η` and `{1, ζ}` is a basis of
`Q(ζ)` over `Q(η)`,

    e_n(T) = U_n + ζ V_n,    U_n, V_n ∈ Q(η),

and `e_n(T) = 0` if and only if `U_n = V_n = 0`. A single nonzero side
is enough.

`[P]` **If either parity class has size at most 2, every coefficient is
nonzero, by induction on the conductor.** The base `N = 2` is the
polynomial `1` or `1 ± z`. If one class is empty, `T` is a pair-free set
on the half domain and the inductive hypothesis applies. If the odd
class has size 1 or 2, the odd part of the convolution that produces
`V_n` has exactly one term: it is a coefficient of `P_A`, nonzero by
induction, times `e_1(C)` or a root of unity. For size 1, `e_1(C)` is a
root of unity. For size 2 it is a sum of two roots of unity of order
`N/2`, which vanishes only if those two are antipodal, and `C` is
pair-free. Thus `V_n ≠ 0` for every `n` that meets this term, and the
basis split gives `e_n(T) ≠ 0`. The top coefficient is a product of
roots of unity. The even class is the same argument after translating
`T` by 1, which multiplies `e_n` by `ζ^n`.

This is the step that uses characteristic zero in an essential way.
Over a split prime, `ζ` and `η` lie in the same copy of `F_p` and
`{1, ζ}` is not a basis of anything. The identity `e_n = U_n + ζ V_n`
remains true as an equality of field elements, but vanishing of the sum
no longer forces the two sides to vanish separately. A characteristic-zero
nonzero value still reduces to a nonzero value at `p` whenever `p` does
not divide its norm. BC 24 records that from `N = 16` those norms meet
odd primes, so the reduction step does not make the split-prime
statement automatic.

`[T]` Every pair-free subset of `μ_8` and of `μ_16` has every coefficient
nonzero. The check is exact, in the basis `1, ζ, ..., ζ^{N/2-1}` of
`Z[ζ]`, by multiplying `∏ (1 + ζ^t z)` and recording that no coefficient
vector is the zero vector. Counts: all `3^{N/2}` sets, 81 at `N = 8` and 6561 at `N = 16`,
including the empty product. Harness
`experiments/smooth_channel_coeff_audit.py`.

`[C]` **The remaining inductive step.** Assume the theorem known on
`μ_{N/2}`, and let both parity classes of `T` have size at least 3.
Then `P_A` and `P_C` have every coefficient nonzero, and `e_n(T)`
vanishes only if the two convolutions `U_n` and `V_n` both vanish.
Those convolutions are no longer single terms. Proving they do not
vanish is the whole of the remaining characteristic-zero statement.
The arithmetic-progression theorem is not contained in this step: an
interval of length `N/2` has both parity classes of size `N/4`, and for
`N ≥ 16` that is already at least 3, but its coefficients are the
Gaussian binomials above and do not need the induction.

`[D]` The two proved families are the two ways the smooth tower is
rigid. An arithmetic progression is a geometric section of the cyclic
group, and the q-binomial theorem is the Vandermonde product in that
coordinate. A set with a small parity class is a section that is a leaf
of the unique subgroup chain, and linear independence over the quadratic
extension is the basis split of section 6. Every pair-free set is a
product, along that chain, of these leaves. The product of two leaves of
size at least 3 is the step the basis split does not evaluate.

## 13. The same statements at a split prime

The basis split uses `{1, ζ}` as a basis of `Q(ζ)` over `Q(ζ^2)`. At a
split prime that basis does not exist: both roots lie in `F_p`. The
q-binomial product does not use the basis. It uses only `ζ^a ≠ 1` for
`0 < a < N`, which remains true in `F_p` because the order of `ζ` is
still `N`. So the two proved families need not behave the same way after
reduction. They do not.

`[T]` Arithmetic progressions survive. For every length `n ≤ N/2`, every
Gaussian binomial `[n choose k]_ζ` is nonzero in `F_17` at `N = 8` and
at `N = 16`, and in `F_97` at `N = 16`. The product formula has no zero
factor in these fields.

`[T]` The size-at-most-2 step does not survive. In `F_17`, with `ζ` of
order 16, 1456 of the 6560 nonempty pair-free sets have a zero
coefficient. Of those, 64 have parity type `(1, 2)`. Characteristic zero
proves every coefficient of a type-`(1, 2)` set is nonzero; the
reduction is not. One example is `T = {4, 6, 15}`, whose coefficient of
`z` is `0` in `F_17` and nonzero in `C`. In `F_97` the same census finds
256 sets, none of type with a class of size 1, starting at size 4. In
`F_17`, `F_41` and `F_73`, at order 8, none of the 80 nonempty pair-free
sets has a zero coefficient.

`[T]` Odd composite order, where there is no element of order 2, already
has zero coefficients, and every such set in the samples contains a
3-term arithmetic progression. All 33 subsets of `μ_9` with a zero
coefficient contain one, and all 66 such subsets found in a scan of
`μ_15` contain one. Six of the `μ_9` examples are the progression
itself, with `e_1 = e_2 = 0`. The rest properly contain one, and the
vanishing coefficient is not always `e_1`. Prime order has neither
phenomenon: no subset of `μ_7` has a zero coefficient, which is
Chebotarev's theorem for a one-hole window.

`[D]` The traditional nonvanishing theorem is Chebotarev's, and it is a
statement about prime order. The smooth domain replaces the prime by a
power of 2, whose only prime-order subgroup is `{1, -1}`. Excising the
cosets of that subgroup is the exact analogue of excising the 3-term
progressions at order 9, and in characteristic zero the tests agree:
pair-free sets up to order 16 have no zero coefficient, while every
zero at orders 9 and 15 meets a 3-term progression. The split prime adds
zeros that contain no such progression. Those are reductions of nonzero
algebraic integers, and they appear already in the family the basis
split proves. A proof at the split prime cannot be the characteristic-zero
induction read modulo `p`. The product formula for progressions can,
because it never divides by the different of `Q(ζ)/Q(ζ^2)`.

The remaining characteristic-zero step is unchanged: the convolution of
two pair-free sets of size at least 3 on the half domain. The
split-prime statement, even for a parity class of size 1, is a separate
question about which primes divide the norm.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**
