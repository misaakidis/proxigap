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

## 14. The pairing law, and the first convolution

`[P]` **Vanishing sums of 2-power roots of unity are antipodal
pairings.** Let `η` have order `M = 2^m`, `m ≥ 1`, and let
`∑_{i=1}^n η^{t_i} = 0`, repeats allowed. Reduce each term by
`η^{t+M/2} = -η^t` into the basis `1, η, ..., η^{M/2-1}`. The
coefficient of `η^r` is the number of terms congruent to `r` minus the
number congruent to `r + M/2`. The sum vanishes if and only if these
counts are equal for every `r`, if and only if the terms can be
partitioned into pairs `{η^t, η^{t+M/2}}`. In particular the number of
terms is even, and a sum of distinct roots of unity with no two
antipodal is nonzero: each basis coefficient that appears is `+1`.

`[P]` **Every set of size at most 3 has every coefficient nonzero.**
Size at most 2 is the antipodal check: the linear coefficient of
`(1 + α z)(1 + β z)` is `α + β`, zero only if `β = -α`. For a
3-element set the coefficient `e_k` is the sum of the `k`-fold subset
products. There are `C(3, k) ∈ {1, 3}` of them, an odd count, and they
are distinct: the elements are distinct, the unique triple product is
one root, and the three pairwise products are `σ - a` as `a` runs
through the set, for `σ` the sum of all three exponents. An odd number
of distinct 2-power roots does not vanish. Pair-free is not required
for this size.

`[P]` **A pair-free 3-set has `|e_1| ≠ 1`.** Translate so that one root
is `1`; translation multiplies `e_1` by a root of unity. Let the others
be `η^x, η^y`, with `x, y, y-x` all nonzero modulo `M` and none equal
to `M/2`, which is pair-free. Then

    |1 + η^x + η^y|^2
        = 3 + (η^x + η^{-x}) + (η^y + η^{-y}) + (η^{x-y} + η^{y-x}).

Equality with `1` rearranges to

    2 + (η^x + η^{-x}) + (η^y + η^{-y}) + (η^{x-y} + η^{y-x}) = 0.

In the basis, the coefficient of `1` on the left is `2`. None of the
six roots is `±1`: that would force `x`, `y` or `y - x` to be `0` or
`M/2`. The coefficient `2` is not zero, so the magnitude is not `1`.

`[P]` **The first two-term convolution does not vanish.** Let `A` and
`C` be 3-element subsets of `Z/M`, `M ≥ 4`, and let `σ` denote the sum
of the three exponents. The pairwise products are a sum of three
distinct roots,

    e_2(A) = η^{σ(A)} ∑_{a ∈ A} η^{-a},

and likewise for `C`. Suppose `e_2(A) + η e_2(C) = 0`. Then

    ∑_{a ∈ A} η^{-a} + ∑_{c ∈ C} η^{k - c} = 0

for `k = 1 + σ(C) - σ(A)`. The two inverted triples `U` and `V` are
pair-free. Their multiset union sums to zero, so it is a union of
antipodal pairs. Neither triple contains an antipodal pair, and a
repeated exponent cannot be repaired by the other triple: a point of
`U ∩ V` occurs twice, its antipode is absent from `U`, and `V` has
distinct elements so the antipode occurs at most once. The basis
coefficient is then nonzero. The only remaining possibility is
`V = U + M/2`. Thus `C` is a translate `A + b`, and

    e_2(A + b) = η^{2b} e_2(A).

The supposed relation becomes `e_2(A) (1 + η^{1+2b}) = 0`. The first
factor is nonzero. The second says `1 + 2b ≡ M/2` modulo `M`. The left
side is even and the right side is odd, since `M/2` is even for
`M ≥ 4`. This is impossible.

`[D]` These are the leaves of the remaining convolution. A pair-free set
whose two parity classes both have size 3 has, in each bidegree that
uses only `e_2`, a sum `e_2(A) + η e_2(C)`, which does not vanish. Its
linear coefficient is `e_1` of six roots with no antipodal pair, which
does not vanish either. The coefficients that still mix `e_1` with
`e_3` are the part not covered by the pairing. The exact check that
every product of two size-3 pair-free generating functions on `μ_16`
has every coefficient nonzero — 448 such sets, 200704 products, in the
basis of `Z[ζ_{32}]` — is consistent with those mixed coefficients
being nonzero as well. It is a finite verification at one conductor,
not the inductive step.

## 15. The excess is a sum of two squares

`[P]` Let `c_k(h)` be the number of `k`-subsets of `T` with sum `h` in
`Z/NZ`. The basis coefficient of `1` in `|e_k|^2` equals

    Δ(T, k) = ∑_h c_k(h)^2 - ∑_h c_k(h) c_k(h + N/2)
            = (1/2) ∑_h (c_k(h) - c_k(h + N/2))^2.

Thus `Δ ≥ 0`, and `Δ = 0` if and only if `c_k` is invariant under
translation by `N/2`, if and only if `e_k = 0`. The diagonal pairs
`(S, S)` contribute `C(|T|, k)` to the first sum.

`[P]` **The parity identity.** Write the elements of `T` as `2a` for
`a ∈ A` and `2c+1` for `c ∈ C`, and let `c^A_j`, `c^C_j` be the
subset-sum counting functions of `A` and `C` on `Z/MZ`, `M = N/2`. For
`0 ≤ i ≤ k` let `p_i` be the convolution `c^A_{k-i} ∗ c^C_i` on
`Z/MZ`, and let `d_i = p_i - τ p_i` with `τ` the translation by `M/2`.
Define

    F(h) = ∑_{α ≥ 0} d_{2α}(h - α),
    G(h) = ∑_{α ≥ 0} d_{2α+1}(h - α),

the sums running over those `α` for which the subset sizes are legal.
Then

    Δ(T, k) = (1/2) ∑_h F(h)^2 + (1/2) ∑_h G(h)^2.

In particular `e_k = 0` if and only if `F` and `G` are identically
zero. The two squares do not mix: `F` sees subsets with an even number
of odd elements, `G` an odd number.

Proof. A `k`-subset with `i` odd elements and half-sum `s ∈ Z/MZ` has
sum `2s + i` in `Z/NZ`. For two such subsets, `2s + i ≡ 2s' + i'`
modulo `N` if and only if `i ≡ i'` modulo `2` and `s' ≡ s + d` modulo
`M`, where `d = (i - i')/2`. The sums differ by `N/2` if and only if
the same holds with `s' ≡ s + d - M/2`. Therefore

    Δ = ∑_{i ≡ i' (2)} ∑_h p_i(h) (p_{i'}(h+d) - p_{i'}(h+d-M/2)).

The parenthesis is `d_{i'}(h+d)`. The even part of `p_i` is orthogonal
to every translate of `d_{i'}`, because `d_{i'}` changes sign under
`τ` and the even part does not. Only the odd part `d_i/2` remains, and
the sum is `(1/2) ∑_h d_i(h) d_{i'}(h+d)`. Reindex `h ↦ h + α` on the
even indices `i = 2α` and on the odd indices `i = 2α+1`. Each sector
becomes half the squared norm of `F` or of `G`.

`[T]` The identity holds for every pair-free `T` at `N = 8` and
`N = 16`, every `k`. Harness `experiments/smooth_channel_excess_identity.py`.

`[D]` This is the missing addition rule. The excess on `T` is not the
sum of the excesses of `A` and of `C`. It is the squared norm of one
linear form in the convolutions `c^A_{k-i} ∗ c^C_i`, shifted by the
number of odd elements. Vanishing upstairs is the simultaneous
vanishing of those two forms. A class that is empty leaves only one
convolution, the form reduces to the excess on the half-size group, and
induction applies. Two nonempty classes leave the shifts `α` in `F` and
`G`, which are the convolution written as a square rather than as a
cross term that might cancel.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 16. Odd multiplicity, and the (3,3) coefficient

The forms `F` and `G` of §15 are the antipodal imbalances of two
counting functions. Those counting functions are the convolutions
themselves. With `A` the even class and `C` the odd class, §12 writes

    U = ∑_{t ≥ 0} η^t e_{k-2t}(A) e_{2t}(C),
    V = ∑_{t ≥ 0} η^t e_{k-2t-1}(A) e_{2t+1}(C),

and `e_k = U + ζ V`. Each factor `e_j` is a sum of binomial-many roots
of unity, every coefficient `+1`, so `U` is a sum of

    μ_U = ∑_t C(|A|, k-2t) C(|C|, 2t)

roots and `V` a sum of

    μ_V = ∑_t C(|A|, k-2t-1) C(|C|, 2t+1)

roots. The shift by `η^t` does not change the count.

`[P]` **Odd multiplicity.** If `μ_U` is odd then `U ≠ 0`. If `μ_V` is
odd then `V ≠ 0`. Either one forces `e_k ≠ 0`.

The count is the total multiplicity, collisions included. Vanishing in
`Z[η]` requires the multiplicity of every residue to equal the
multiplicity of its antipode (§14), and `M/2` is a nonzero translation,
so the total is even. An odd total cannot vanish. The same cut applies
inside the even powers alone, and inside the odd powers alone: `M/2` is
even for `M ≥ 4`, so an antipode stays in its parity class.

`[P]` **The bidegrees this kills.** For type `(3,3)` the multiplicities
`(μ_U, μ_V)` are `(3,3), (6,9), (10,10), (9,6), (3,3), (0,1)` at
`k = 1, ..., 6`. Only `k = 3` has both even. For type `(4,3)` they are
`(4,3), (9,12), (16,19), (19,16), (12,9), (3,4), (0,1)`, an odd entry
at every `k`. For type `(5,3)` every `k` likewise has an odd entry
(`(5,3), (13,15), (25,31), (35,35), (31,25), (15,13), (3,5), (0,1)`).
Swapping the classes is translation by `1`, which multiplies `e_k` by
`ζ^k`.

`[P]` **`e_2` never vanishes, for every pair-free set of size at least
2.** If both classes are nonempty, `V` at `k = 2` is the single product
`e_1(A) e_1(C)`. Each factor is a sum of distinct roots with no
antipodal pair, hence nonzero (§14), and `Z[η]` is an integral domain.
If one class is empty the coefficient is the same coefficient on the
half domain. Dividing out the common factor of 2 keeps the size and
reaches a set with both parities represented.
Reciprocity `e_{n-k}(T) = e_n(T) e_k(T^{-1})` gives `e_{n-2}`, since
`e_n` is a root of unity and `T^{-1}` is pair-free.

`[P]` **The middle coefficient of a `(3,3)` set does not vanish.** Let
`|A| = |C| = 3` and `M ≥ 8`, so both classes exist. Degrees other than
3 have odd multiplicity. Degree 3 has

    V = e_2(A) e_1(C) + η e_3(C).

The identity `e_2(A) = e_3(A) ∑_{a ∈ A} η^{-a}` rewrites the first
factor, and `e_3(A)` is a unit, so `V = 0` if and only if

    e_1(B) e_1(C) = -η \, e_3(B) e_3(C),

where `B = -A`. Negation preserves pair-free sets and preserves the
parity of every exponent. Both triple products are single roots, and
`-1 = η^{M/2}`. The right side is the single root
`η^{1+M/2+σ(B)+σ(C)}`. For `M ≥ 4` the shift `M/2` is even, so this
root has exponent parity `1 + b_1 + c_1`, where `b_1` is the number of
odd elements of `B` and `c_1` the number for `C`.

The nine products that make up `e_1(B) e_1(C)` split by parity into
`b_0 c_0 + b_1 c_1` even exponents and `b_0 c_1 + b_1 c_0` odd
exponents, with `b_0 = 3 - b_1` and `c_0 = 3 - c_1`. The root on the
right meets only one of these two classes. The other class has odd
multiplicity:

- if `b_1 ≡ c_1 \pmod{2}`, the root is odd. Here `b_0 ≡ b_1 + 1` and
  `c_0 ≡ c_1 + 1`, so `b_0 ≡ c_0`. The even count is
  `b_0 c_0 + b_1 c_1`. One of `(b_0, c_0)` and `(b_1, c_1)` is a pair of
  odds and the other a pair of evens, so the sum is `1 \pmod{2}`;
- if `b_1 ≢ c_1 \pmod{2}`, the root is even. Then `b_1 ≡ c_0` and
  `b_0 ≡ c_1`, so the odd count is
  `b_0 c_1 + b_1 c_0 ≡ c_1 + c_0 ≡ 1 \pmod{2}`.

That class receives nothing from the right side. Its multiplicity is
odd, and antipodes preserve parity, so its sum is nonzero in `Z[η]`.
Therefore `V ≠ 0`, and `e_3 ≠ 0`.

Every coefficient of a `(3,3)` set is nonzero: the odd-multiplicity
degrees directly, and degree 3 by the count above. Degree `6-k` follows
by reciprocity, and degree 3 is its own complement.

`[P]` **Every pair-free set of size at most 7 has every coefficient
nonzero.** Induction on the conductor. At `N ≤ 8` the half domain has
order at most 4, so every class has size at most 2, and §12 applies
from the base `N = 2`. At `N ≥ 16`, a set of size at most 7 is one of
three kinds. A pure set is a set of size at most 7 on the half domain,
and the inductive hypothesis applies.
A set with a class of size 1 or 2 has its other class of size at
most 6, nonzero coefficientwise by the inductive hypothesis, and §12
supplies the one convolution term. A set with both classes of size at
least 3 has size 6 or 7, hence type `(3,3)` or `(4,3)`, both settled
above. The inductive call is only to size at most 7 on a strictly
smaller conductor.

`[P]` **Types `(6,2)` and `(7,1)` follow, and so does every set with a
class of size at most 2 whose other class has size at most 7.** The
large class is a pair-free set of size at most 7 on the half domain, so
its coefficients are nonzero, and §12 again supplies a single term.
Type `(5,3)` is the odd-multiplicity list above, at every conductor.

`[T]` **The first open bidegree is type `(4,4)`, degrees 3 and 4.**
For `(4,4)` both multiplicities are even at `k = 1, ..., 7`
(`(4,4), (12,16), (28,28), (38,32), (28,28), (12,16), (4,4)`), and the
top degree is the single root `(1,0)`. Degrees 1 and 7 are `e_1` of
`T` or of `T^{-1}`, degree 2 and 6 are `e_2`, and degree 5 is degree 3
of `T^{-1}`. What remains inside `(4,4)` is `k = 3` and `k = 4`.

At `k = 3`,

    V = e_2(A) e_1(C) + η e_3(C)

is nonzero modulo 2 for every pair of pair-free 4-sets on `Z/MZ`: all
256 pairs at `M = 8`, and all `1,254,400` pairs at `M = 16`. At `k = 4`,

    V = e_3(A) e_1(C) + η e_1(A) e_3(C)

is zero modulo 2 for all 256 pairs at `M = 8`, and for `402,432` of the
`1,254,400` pairs at `M = 16`. The mod-2 obstruction that is available
for degree 3 is not available for degree 4. Neither degree is the zero
element of `Z[ζ]` for any pair-free set at `N = 16`, by the census in
§12. Harness `experiments/smooth_channel_odd_mass.py`.

`[D]` Odd multiplicity is the pairing law applied to a whole
convolution rather than to one sum. The `(3,3)` count is the same law
one parity finer, used at the unique degree where both raw
multiplicities are even. Every pair-free set of size at most 7 is
settled, and so is every bidegree whose convolution has odd size. The
characteristic-zero statement that remains is a convolution of two
classes of size at least 4 in a degree where both multiplicities are
even. The smallest case is `(4,4)` at degrees 3 and 4. A
characteristic-zero nonvanishing still says nothing about the norm, so
the split-prime statement is untouched.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 17. The weight in the uniformizer

Let `λ = 1 - ζ`, so `ζ = 1 - λ` and `v_λ(2) = N/2` for `N = 2^m`,
`m ≥ 2`. Fix representatives of `T` in `{0, ..., N-1}`, and write `σ(S)`
for the integer sum of a subset. Every power `(1-λ)^{σ(S)}` is `ζ^{σ(S)}`,
and the binomial theorem gives

    e_k = ∑_{i ≥ 0} c_i (−λ)^i,
    c_i = ∑_{|S| = k} C(σ(S), i).

The `c_i` are nonnegative integers, `c_0 = C(|T|, k)`, and
`c_{σ_max} = 1` where `σ_max` is the unique maximum `k`-subset sum: the
sum of the `k` largest representatives. Thus some `c_i` is odd for every
set of distinct representatives, pair-free or not.

The term `c_i (−λ)^i` has valuation `i + (N/2) v_2(c_i)`. Let `I` be the
set of indices achieving the minimum weight `w*`, and write
`c_i = 2^{f_i} d_i` with `d_i` odd. Using `2 = u λ^{N/2}` for a unit `u`,

    c_i (−λ)^i = d_i (−1)^i u^{f_i} λ^{w*}.

Every unit and every odd integer is congruent to `1` modulo `λ`, and
`-1 ≡ 1` modulo `λ` because `λ` divides `2`. Each summand is therefore
congruent to `λ^{w*}`, and the leading coefficient is congruent to `|I|`
modulo `λ`.

`[P]` **Odd cardinality of the minimum.** If `|I|` is odd, the leading
coefficient is nonzero in the residue field, so `v_λ(e_k) = w*` and
`e_k ≠ 0`.

In particular, if the least index `i*` with `c_{i*}` odd satisfies
`i* < N/2`, then `i*` is the unique minimizer. Every other odd `c_j`
has larger index. Every even `c_j` has weight at least `N/2`. So
`|I| = 1` and `v_λ(e_k) = i*`.

`[P]` **An odd binomial coefficient is a unit.** If `C(|T|, k)` is odd
then `c_0` is odd, so `i* = 0 < N/2` and `v_λ(e_k) = 0`. The coefficient
is not divisible by `1 - ζ`. Pair-free is not used. This is the top
layer of §16, with the valuation named: every subset of `μ_{2^m}` of
size `2^a - 1` has every coefficient a `λ`-unit, and so does `e_2` of
every 6-element set.

`[P]` **The linear coefficient, with its valuation.** Let `T` be
pair-free and nonempty, and split it into `L = T ∩ {0, ..., N/2 - 1}`
and `H = {t - N/2 : t ∈ T, t ≥ N/2}`. Pair-free says `L` and `H` are
disjoint. For `i < N/2` the binomial theorem and
`(1+x)^{N/2} = 1 + x^{N/2} + 2Q(x)` give

    ∑_{t ∈ T} (1+x)^t
        ≡ ∑_{t' ∈ L ∪ H} (1+x)^{t'}    (mod 2),

in degrees below `N/2`. The right-hand side is a sum of distinct
polynomials of degree less than `N/2`, and the coefficient of
`x^{max(L ∪ H)}` is `1`. The correction from `2Q` is even, so the same
degree is odd on the left. The least odd index therefore satisfies
`i* < N/2`, so `|I| = 1` and `v_λ(e_1) = i*`.

`[T]` For every pair-free set at `N = 8` and at `N = 16`, and every
positive degree, `|I| = 1`. The least odd index is strictly below `N/2`
except for 256 coefficients at `N = 16`, all of type `n = 6`, `k = 3`,
where it equals `N/2` and `v_2(C(6, 3)) = 2`, so the weight of `c_0` is
`N` and does not tie. The expansion identity itself holds for every
pair-free coefficient at `N = 8`. Harness
`experiments/smooth_channel_lambda_weight.py`.

`[T]` The odd-cardinality step is not the whole statement. At `N = 32`
the pair-free set `{4, 6, 7, 16, 17, 18, 21, 24, 30, 31}` has, in degree
5, two indices of weight 18, namely `i = 2` (`v_2(c_2) = 1`) and
`i = 18` (`c_18` odd). The leading form cancels through order 4 and the
coefficient has `v_λ = 22`, still finite.

`[D]` The general step is this weight. Odd `|I|` is the pairing law one
uniformizer down: an odd number of identical leading residues cannot
cancel. It contains the odd-binomial layer, the linear coefficient, and
every coefficient at `N ≤ 16`. An even `|I|` is the same sum multiplied
by the fixed unit `u = 2 λ^{-N/2}`, taken to the order at which those
powers of `u` first differ. That difference was nonzero in the one
computed case. Identifying it with a coefficient on the quotient group
is the step that would let the induction pass `N = 16`.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 18. One light channel in the fold

The framework that matches the remaining step is the fold of a section.
A pair-free locator uses both sides of the butterfly, and `{1, ζ}` is a
basis of `Q(ζ)` over `Q(η)`, so the coefficient of degree `k` vanishes
only if both blocks do. The blocks are the channels of §12,

    U = ∑_t η^t e_{k-2t}(A) e_{2t}(C),
    V = ∑_t η^t e_{k-2t-1}(A) e_{2t+1}(C),

and `A`, `C` are pair-free locators on the half domain. A channel is one
summand. The monomial `η^t` is a unit.

`[P]` **The quadratic step is totally ramified of index 2.** For
`α ∈ Z[η]`, `v_λ(α) = 2 v_{1-η}(α)`. Indeed `1 - η = 1 - ζ^2 = λ(1+ζ)`
and `v_λ(1+ζ) = 1`, since `1+ζ = 2 - λ` and `v_λ(λ) = 1 < v_λ(2)`. The
prime above 2 does not split in the cyclotomic tower, so on the subfield
the big valuation is exactly twice the small one. In particular a unit of
`Z[η]` remains a unit of `Z[ζ]`.

`[T]` For every pair-free coefficient at `N = 8`, the valuation after
embedding `η = ζ^2` into `μ_16` is twice the valuation at `N = 8`.
216 coefficients, no exceptions. Harness
`experiments/smooth_channel_fold_channel.py`.

`[P]` **A unique lightest channel survives.** Suppose every child
coefficient that appears has odd `|I|`, so by §17 it equals a `λ`-unit
of the half ring times `(1-η)` to the least odd index. Embedded, that
child has big valuation exactly twice the half valuation, and its leading
coefficient is a unit of `Z[ζ]`. A product of two such children, times
`η^t`, has valuation the sum of the valuations and leading coefficient a
unit. In a sum of channels, a term whose valuation is strictly smaller
than every other term of the same block is not cancelled. That block is
nonzero, and therefore `e_k ≠ 0`.

The other block may meet the same valuation and cancel the leading piece
of the sum `U + ζ V`. It cannot cancel the block itself: a nonzero block
is a nonzero element of `Z[η]`, and `{1, ζ}` is a basis. Partial
cancellation raises the valuation of `e_k` and leaves it nonzero.

At conductor 32 the children live at conductor 16, where §17 gives
`|I| = 1` for every coefficient, so every channel has a unit leading
form. The step applies to every degree in which one block has a unique
lightest channel.

`[T]` Every pair-free set at `N = 32` of size at most 5 has, in every
positive degree, a unique lightest channel in at least one block, and
the coefficient is nonzero. There are `829792` such coefficients and no
exceptions. The same census finds tied channels inside a block from size
6 upward (161 of 2400 random degree-slots at size 6; none in a sample of
400 sets at sizes 7 and 9; present again at sizes 8 and 10–12). A tie
inside one block is a sum of units of equal valuation, the same
leading-form problem one butterfly deeper. Harness
`experiments/smooth_channel_fold_channel.py`.

`[D]` The odd-cardinality theorem of §17 is the syndrome of a section
modulo `λ`. The unique-channel step is that syndrome read on the folded
locators: one lightest product of half-domain coefficients is already a
nonzero block. Every pair-free coefficient at conductor 32 and size at
most 5 is reached by this reading. The first open reading is a tie
between two channels of one block, which begins at size 6.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 19. Three guesses for the tie, and where they break

The shape left by §18 is an even number of lightest channels in a block.
Three ways of naming their sum were tested against the sets at conductor
16 and the sections they form at conductor 32.

`[X]` **The two channels are equal, or one is a root-of-unity rotate of
the other.** On 113 tied pairs, 3 are equal and 15 are rotates. The other
95 are neither, and the quotient of their sum by the gcd of its
coordinates is not a rotate of either channel. A fibre correction that
only multiplies by `ζ^r` does not describe a general tie.

`[X]` **`e_k(A) + η^t e_k(C)` never vanishes.** It does. On `μ_16`, for
pair-free sets of size at most 4, there are 6064 solutions with `t ≠ 4`
(the excluded value `η^4 = -1` kills every vector against itself). The
fold exponent occurs among them: with

    A = {0, 4, 6, 11},  C = {1, 6, 11, 15},

`e_2(A) + η e_2(C) = 0` in `Z[ζ_16]`. These classes are the two sides of
the section

    T = {0, 3, 8, 12, 13, 22, 23, 31} ⊂ μ_32,

which is pair-free, and the even block of its degree-2 coefficient is
exactly that sum, hence zero. The odd block is the single channel
`e_1(A) e_1(C)`, nonzero by §14 and §16. The degree-2 coefficient of `T`
is nonzero. A block is allowed to vanish. The coefficient is then carried
by the other side of the butterfly.

`[X]` **One of the two blocks always has an odd count of lightest
channels.** The count is the parity that §17 reads in `F_2`, and an odd
count does force the block to be nonzero. Both counts can be even. In
samples of 300 sets at `N = 32`, both blocks have an even lightest count
for 129 of 1800 degree-slots at size 6, 106 of 2400 at size 8, 849 of
3000 at size 10, and 851 of 3600 at size 12. One instance is
`T = {2, 5, 14, 17, 26, 31}`, degree 3, two light channels in each block.
Both blocks are nonzero (`v_λ = 2` each) and the coefficient is nonzero
(`v_λ = 3`). The parity test is sufficient and not necessary.

`[D]` What survives is the division of labour inside one section. The
odd block at degree 2 is one channel, so it cannot be the block that
vanishes; every even vanishing found above is rescued by it. At a general
degree either block may be the one that vanishes, and the samples have
not produced a degree where both do. The norm identity

    P(z) σ(P)(z) = P_A(z)^2 ∏_{c ∈ C} (1 - η^c z^2),

with `σ(ζ) = -ζ`, has degree-`k` coefficient
`∑_{i+j=k} (U_i U_j - η V_i V_j)`. The two end terms are `2 U_k`. They
drop out when `U_k = 0`, and the cross terms remain, so a zero of both
blocks at one degree does not by itself put a zero in the norm
polynomial. The norm identity does not close the tie.

The statement that would close it is narrower than any of the three
guesses: for each degree of a section, at least one butterfly block is
nonzero. Odd lightest-count gives one proof of a block. A vanished block
is a relation `e_a(A) e_b(C) = -η^t e_c(A) e_d(C)` between half-domain
coefficients, and the other block is the same relation with the opposite
sheet. Pair-free is the assertion that the two sheets are not the same
point.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 20. The even class factors out of both resolvents

Work in the polynomial ring. Let `P_A(z) = ∏_{a ∈ A} (1 + η^a z)` and
write the odd class through `P_C(ζ z) = f(z^2) + ζ z g(z^2)`, where

    f(w) = ∑_{t ≥ 0} η^t e_{2t}(C) w^t,
    g(w) = ∑_{t ≥ 0} η^t e_{2t+1}(C) w^t.

The coefficients of `f` and of `g` lie in `Z[η]`. Then

    ∏_{t ∈ T} (1 + ζ^t z)
        = P_A(z) f(z^2) + ζ \, z \, P_A(z) g(z^2).

The basis `{1, ζ}` separates the summands, so

    U(z) = P_A(z) f(z^2),
    V(z) = z \, P_A(z) g(z^2).

Both resolvents vanish in degree `k` exactly when

    [z^k] \, P_A(z) f(z^2) = 0
    and
    [z^{k-1}] \, P_A(z) g(z^2) = 0.

The even class is one coefficient sequence, convolved against the even
samples of `f` and, shifted by one, against the odd samples of `g`.

`[P]` **An odd class of size at most 2 leaves a single surviving term.**
The coefficients of `P_A` are nonzero by induction on the conductor.
Outside `0 ≤ m ≤ |A|` they are zero.

If `C` is empty, then `f = 1`, `g = 0`, and `[z^k] U = e_k(A)`.

If `|C| = 1`, then `f = 1` and `g = η^c`. The two conditions are
`e_k(A) = 0` and `e_{k-1}(A) = 0`. The degree of the product is
`|A| + 1`. For `1 ≤ k ≤ |A| + 1` one has `0 ≤ k - 1 ≤ |A|`, so
`e_{k-1}(A) ≠ 0`. Degree 0 is `1`.

If `|C| = 2`, write `φ = η^c + η^d` and `ψ = η^{c+d+1}`. Pair-free
forces `φ ≠ 0`, and `ψ` is a unit. Then

    [z^k] U = e_k(A) + ψ e_{k-2}(A),
    [z^{k-1}] V = φ \, e_{k-1}(A).

The second vanishes only for `k - 1 ∉ [0, |A|]`. The degree is
`|A| + 2`. For `1 ≤ k ≤ |A| + 1` the second is nonzero. At `k = 0` the
first is `1`. At `k = |A| + 2` the first is `ψ e_{|A|}(A) ≠ 0`.

So an odd class of size at most 2 never kills both resolvents. This is
the Cauchy-product form of §12.

`[T]` **No degree through size 6 at `N = 32` has both resolvents zero.**
Counting pair-free sets of size `n ≤ 6`, each with `n` positive degrees,
gives 32, 960, 13440, 116480, 698880, 3075072, together `3904864`
coefficients. Size at most 5 is the unique-channel theorem of §18. Size
6 includes degrees with an even lightest-channel count in both blocks.
The blocks are still not both the zero element.

`[D]` The core is this pair of convolutions. For `|C| ≤ 2` one sample is
a single nonzero term, so one resolvent survives at every degree. The
two series are tied by the norm of the odd class,

    f(w)^2 - η w g(w)^2 = ∏_{c ∈ C} (1 - (ζ η^c)^2 w).

The first open product is `|C| = 3`, where each side has two terms:

    e_k(A) + η e_2(C) \, e_{k-2}(A),
    e_1(C) \, e_{k-1}(A) + η e_3(C) \, e_{k-3}(A).

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 21. The two ratios sit at different degrees

Write the two convolutions of §20, for an odd class of size 3, as

    S_k = e_k(A) + η e_2(C) \, e_{k-2}(A),
    T_k = e_1(C) \, e_{k-1}(A) + η e_3(C) \, e_{k-3}(A).

Both resolvents of degree `k` vanish exactly when `S_k` and `T_k` do.
The link `e_2(C) = e_3(C) e_1(C^{-1})` makes the two target ratios
`-η e_2(C)` and `-η e_3(C)/e_1(C)` dependent. The test is whether one
pair-free product `A` can attain both at the same degree.

`[P]` **The three multipliers are `λ`-units.** Pair-free keeps the three
pairwise products `η^{c_i+c_j}` in distinct classes modulo the unique
element of order 2, so `e_1(C)`, `e_2(C)` and `e_3(C)` are sums of one
or three distinct units. Every unit is congruent to `1` modulo `λ`, and
an odd count of them remains a `λ`-unit. Multiplying by `η` does not
change the valuation. A vanishing `S_k` therefore forces
`v_λ(e_k(A)) = v_λ(e_{k-2}(A))`, and a vanishing `T_k` forces the same
one step lower.

`[T]` **That weight does not separate the ratios.** On every pair-free
subset of `μ_16`, the gaps `v_λ(e_k) - v_λ(e_{k-2})` for `2 ≤ k ≤ |A|`
are

    -6: 384,  -4: 1440,  -2: 4672,  -1: 512,  0: 14416,
     1: 512,   2: 4672,   4: 1440,   6: 384.

The two valuations agree 14416 times. Both parities agree at the same
degree, `v_λ(e_k) = v_λ(e_{k-2})` and `v_λ(e_{k-1}) = v_λ(e_{k-3})`,
5568 times. An equal weight leaves a sum of two `λ`-units free to
cancel.

`[T]` **The two ratios never cancel at the same degree.** The half group
is `μ_16`, every pair-free `A` (6561 sets, including empty) against
every pair-free 3-set `C` (448 sets), every degree from 0 through
`|A| + 3`. No degree has `S_k = T_k = 0`.

Each ratio does cancel, and only in one place. `S_k = 0` occurs 128
times, all with `|A| = 8` and `k = 7`. `T_k = 0` occurs 128 times, all
with `|A| = 8` and `k = 4`. These are the same 64 complete sections —
one element from each antipodal pair — and on each section the same two
3-sets. The two 3-sets differ by `8`. Replacing `C` by `C + 8`
multiplies `e_j(C)` by `(-1)^j`, so `η e_2` is unchanged and both
factors of `T_k` change sign: the two sets are one kernel. For that
kernel `S_7 = 0` while `T_7 ≠ 0`, and `T_4 = 0` while `S_4 ≠ 0`.

`[P]` **A complete section satisfies `P(z) P(-z) = 1 - z^{16}`.** Its
exponents meet every residue class modulo 8 once, so the doubled
exponents are all the even classes and
`∏ (1 - η^{2s} z^2) = 1 - z^{16}`. In even and odd degree,
`E(w)^2 - w O(w)^2 = 1 - w^8`. This is the identity that makes a
one-sided cancellation possible; below size 8 neither ratio is attained.
Checked on all 256 sections.

`[P]` **Translation by one swaps the two classes.** For `T ⊂ μ_32`,
the polynomial of `T + 1` is `P(ζ z)`, so the coefficient of degree `k`
is multiplied by `ζ^k`. Pair-free is preserved and the parity classes
are exchanged. Vanishing on an odd class of size 3 is therefore the
same statement as vanishing on an even class of size 3.

`[T]` **The witness matches the subset-sum coefficient.** Take the
interval section `A = {0,…,7}` and `C = {2, 12, 7}`. The corresponding
set in `μ_32` is

    {0, 2, 4, 5, 6, 8, 10, 12, 14, 15, 25}.

In every degree from 0 through 11 the pair `(S_k, T_k)` is the even and
odd part of the subset-sum coefficient. Degree 4 has `S_4 ≠ 0` and
`T_4 = 0`. Degree 7 has `S_7 = 0` and `T_7 ≠ 0`. Shifting the set by
one multiplies that coefficient by `ζ^k`.

`[D]` The missing step is a degree offset, not an absent ratio. On the
half group of conductor 32 a 3-set kernel meets a coefficient sequence
only when that sequence comes from a complete section, and then it
meets the even block at degree `|A| - 1` and the odd block at degree
`|C| + 1`. Those degrees differ by `|A| - |C| - 2 = 3`, so one block
survives in each degree. The `λ`-weight cannot see this, because the
multipliers are units and equal weights are common. The same offset is
what a proof for a general conductor has to produce. Conductors above
32, and an odd class of size at least 4, are not reached.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

