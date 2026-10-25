# General-line rigidity: a Plücker-flat reduction

Working note for the unresolved horizon bound `(A_C)`. The reduction below is
proved; the uniform estimate at the end is the remaining conjectural step. It
does not prove `(A_C)`.

## Setup

Let `N = 2^ν`, `D = N-k`, `t = D-a`, and let `V = C^D` be the syndrome
space. For each `t`-set `T ⊂ μ_N`, use the check map
`K_T : V → C^a` from conditional-theorem note §9.45. A syndrome line is a
2-plane `P ⊂ V`, represented by its decomposable Plücker vector
`π ∈ Λ²V`.

Define the subspace of dual Plücker forms

`W_T := im(Λ²K_T^* : Λ²(C^a)^* → Λ²V^*)`.

Then

`T ∈ I(π)  ⇔  (Λ²K_T)(π)=0  ⇔  W_T ⊂ Ann(π)`,

where `I(π)` is the family of error sets whose two check images have rank at
most one. This includes sets with zero second check image; those can be
discarded when counting actual bad challenges.

## Reduction for separated challenges `[P]`

For each `γ ∈ Γ_sep(P)`, choose one witnessing error set `T_γ`. Its check
images are proportional, so `T_γ ∈ I(π)`. The §192 pair lemma says that
distinct separated challenges satisfy
`|T_γ ∩ T_γ′| ≤ t-a`. Thus the chosen witnesses are distinct and form a
constant-weight code inside `I(π)` with Johnson distance at least `a`.

Write `α_a(I)` for the maximum size of a subfamily of `I` with pairwise
intersections at most `t-a`. The witness map is injective (one fixed error set
cannot witness two distinct challenges: its proportionality equation
determines at most one challenge). Therefore

`|Γ_sep(P)| ≤ α_a(I(π))`.

This proves the exact reduction from the analytic separated-challenge count to
a weighted-flat problem for the finite arrangement `{W_T}` on the Grassmannian.
It also makes clear why counting all incident error sets is insufficient:
they need not be mutually separated, and some may have zero second check image.

## Locator-space form of the incidence condition `[P]`

There is a second exact form that exposes the values being counted. Extend the
check map linearly from locator coefficients: for a polynomial
`λ(X)=Σ_{j=0}^t λ_j X^j`, let `R_s(λ)` be the `a` checks of syndrome `s`
against `λ`. Its entries are linear in `λ`, and for `λ=σ_T` this is `K_Ts`.
For a basis `(u,w)` of `P`, put

`M_λ := [ R_u(λ)  R_w(λ) ] ∈ Mat_{a×2}(C)`.

An error set `T` witnesses challenge `γ` precisely when `M_{σ_T}` has rank
one, its kernel is the projective direction `[1:γ]` (with the chosen affine
convention), and the second column is nonzero. Rank zero contributes no
challenge.

For an image line `L ⊂ C^a`, define

`U_L := { λ ∈ C[X]_{≤t} : R_u(λ), R_w(λ) ∈ L }`.

This is a linear subspace of codimension at most `2(a−1)`: each of the two
linear maps to `C^a/L` supplies at most `a−1` equations. Every rank-one
witness with image `L` has its locator in `U_L`; its challenge is the kernel
direction of the resulting rank-one matrix. Thus, for fixed `L`, counting
challenges is a ratio-value problem on the squarefree degree-`t` divisors
`σ_T | X^N−1` that lie in `U_L`.

This does not yet bound `Γ_sep`: image lines vary with `T`, and bounding the
ratio values separately for each fixed `L` gives no uniform bound on the
number of image lines that occur. The needed statement is a joint incidence
bound for the divisor set, the family `{U_L}`, and the Johnson separation
condition. This is the locator-space version of the inverse theorem in the
previous section (compare round note §201); it is not an additional proved
step toward the uniform estimate.

The existing Conjecture L `[C]` is a useful but insufficient intermediate
target: it proposes to bound `|Div_t(X^N−1) ∩ U|` for one fixed linear
subspace `U` by a polynomial factor times the largest subgroup-invariant
divisor family in `U`. Even if proved and applied to each `U_L`, it would
bound only each fixed-image fiber separately.
It does not bound their union as `L` varies: the number of active image lines
can itself be large, and a sum of the fixed-`L` bounds loses the desired
exponent. Thus the closing lemma must couple the divisor condition
`σ_T∈U_L` to the kernel direction of `M_{σ_T}` while `L` varies. This is the
specific joint statement not supplied by Conjecture L or the Flanders
dichotomies (round note §202; direction note, “unified target”).

## A proved dichotomy on a linear coefficient stratum `[P]`

This gives one exact reduction for a family where the locator vectors have a
linear span that the family is Zariski dense in. Let `E ⊂ C[X]_{≤t}` be a
linear subspace, and let `S ⊂ E` be Zariski dense. Assume every `λ ∈ S`
gives `rank(M_λ) ≤ 1`. The 2-by-2 minors of `M_λ` are quadratic polynomials
in `λ`; since they vanish on `S`, they vanish on all of `E`. Thus

`M(E) := { M_λ : λ ∈ E } ⊂ Hom(P,C^a)`

is a linear space consisting entirely of maps of rank at most one. The
Flanders–Atkinson rank-one-space theorem gives exactly two alternatives:

1. **Common kernel.** There is a fixed line `K ⊂ P` killed by every `M_λ`.
   Every member of `S` with rank one and a valid nonzero second column then
   witnesses the same challenge direction `K`. This stratum contributes at
   most one distinct bad challenge.
2. **Common image.** There is a fixed line `L ⊂ C^a` containing every
   `im(M_λ)`. The family lies in the locator subspace `U_L`, and its
   challenges are the distinct kernel directions of `M_λ`, equivalently
   values of a ratio of two linear forms on `E` wherever the denominator is
   nonzero.

The proof only uses Zariski density and the rank-one-space theorem; it makes
no torsion or finite-field assumption. Its scope is limited to strata whose
locator image is dense in a linear space. It does not classify which such
strata occur for a general line, and the common-image alternative still
requires a uniform bound on ratio values. For mixed product strata one needs
the bilinear rank-one dichotomy recorded in `DIRECTION_FIVE_STATEMENTS_20261020.md`;
that dichotomy also leaves a separable alternative whose challenge count must
be controlled.

In that separable alternative the kernel has a one-factor dependence. If
`M_{p,q}=ℓ(q)⊗ω(p)` and `ℓ(q)≠0`, then
`ker(M_{p,q})=ker(ω(p))`, independent of `q`. Hence a product family indexed
by parameter sets `A×B` contributes at most the number of distinct kernel
lines `ker(ω(p))` attained by `p∈A`; the `B`-factor cannot multiply the
number of challenges. This is an exact saving, but it closes the count only
when the remaining one-factor kernel map is itself controlled by the
structured-family bound.

## Affine-factor torsion cosets: exact projection bound `[P]`

The same argument works for any number of affine factors and pinpoints the
remaining count. Suppose a locator family has `λ(p)=p₁⋯p_d`, with parameters
in affine spaces `A₁×⋯×A_d` (including any class constraint as a factor).
Assume there is a Zariski-dense subset
`Z ⊂ A₁×⋯×A_d` on which the rank-one condition holds. Let
`T_N ⊂ A₁×⋯×A_d` be the finite set of conductor-`N` torsion parameters in
the family being counted. The minors are homogeneous in each factor, so
vanishing on the affine pieces implies vanishing on their cones; the closures
of those cones are the linear spans. Thus the condition holds on the product
of the factor spans. Apply the `d`-factor Flanders lemma (§201) to the
multilinear map `p ↦ M_{λ(p)}`. It gives a partition `[d]=I⊔K` and
multilinear maps such that

`M_{λ(p)} = ℓ(p_I) ⊗ ω(p_K)`.

For every rank-one member, its challenge direction is `ker ω(p_K)`. Define
`P_{K,N} := {p_K : (p_I,p_K) ∈ T_N for some p_I and
M_{λ(p_I,p_K)} ≠ 0}`. This is a finite set of projected torsion parameters.
Then

`# challenges carried by T_N ≤ # { ker ω(p_K) : p_K ∈ P_{K,N} }`.

If `K=∅`, this is at most one. If both blocks are nonempty, the `I`-factors
cannot multiply the challenge count. If `I=∅`, the image is fixed and the
count is again the number of kernel directions on the full parameter block.
This proves the projection bound without assuming that its right-hand side
is small.

**Closed branch.** When `K=∅`, one fixed line in the syndrome plane is
killed by every map in the coset. All rank-one members with nonzero second
check image therefore have the same challenge, so this entire stratum adds
at most one to `|Γ_sep|`. This is already within the target scale whenever
the structured-family maximum is nonzero. No divisor-count estimate is
needed for this branch.

The other two branches are not closed by this lemma. For `I=∅` (common
image), and for `I,K≠∅` (separable), the challenge count is the number of
distinct kernels attained on the active `K`-projection. The projection
inequality is the full conclusion available here; its structured-scale bound
is a separate open input.

For a fixed conductor, the torsion parameter set is finite and is not itself
Zariski dense in a positive-dimensional coset. Application therefore needs a
separate slice/density lemma proving that the rank-one minors vanish on a
dense subset of the algebraic factor product; it cannot infer this from
finitely many torsion points alone. The last qualification also matters:
§201's earlier claim that the separable
alternative is harmless was retracted. Distinct `K`-parts can still give
exponentially many challenges. Closing this case requires an upper bound for
the displayed kernel-direction image by the structured-family scale; the
Flanders factorization alone supplies no such bound.

## Remaining rigidity statement `[C]`

The torsion-coset bookkeeping can be stated as an exact budget. Let
`Z_Π(N)` be the degree-`t` squarefree divisors of `X^N−1` whose locator maps
have rank at most one on `P`. Choose a finite cover of its positive-dimensional
torsion-coset pieces `C`, and let `R` be the remaining divisors not in that
cover. For each `C`, let `κ(C)` be the number of distinct kernel directions
of its rank-one locator maps at conductor `N`. Then the representative-set
map from separated challenges gives

`|Γ_sep(P)| ≤ Σ_C κ(C) + |R|`.

This is a union bound, so overlaps between cosets only make the right-hand
side larger. It isolates three quantities that must be controlled uniformly:
the number and type of cosets, their projected kernel-direction counts, and
the residual divisor count. The affine-factor lemma above handles the
common-kernel cosets (`κ(C)≤1`); it does not bound the other two types.

To close the separated part of `(A_C)`, prove uniformly over decomposable `π`
at the horizon cells that

`α_a(I(π)) ≤ 2^{o(N)} · max_{structured orbit families 𝓕} |𝓕|`.

The required new input is an inverse theorem for large Johnson-separated
subfamilies of a Plücker flat: if `I(π)` contains such a large subfamily, that
subfamily must be accounted for by the structured orbit families at the target
exponent. The existing field-free Johnson packing estimate does not provide
this inverse conclusion. The owned/list contribution in §192.4 must still be
combined with this estimate to obtain the full `(A_C)` statement.

Two tempting shortcuts are ruled out by the existing record. First, the
stronger claim that isolated torsion zeros are only `2^{o(N)}` is not a valid
input: the measured sporadic layer is about `2^{0.36N}` at `N=32,64` (round
note §§198, 2305). The required comparison is against the structured-family
exponent, not subexponentiality. Second, positive-dimensional cosets cannot
be classified only as pair or coset types: the `N=32`, `e_7` example has an
affinely inseparable weight-four barycentric charge (round note §198). Any
inverse theorem used here must include charged strata and their mixed
products.

The `p=17` and `p=41` all-line scans are not evidence for or against this
characteristic-zero statement: their maximizing examples have nonzero exact
cyclotomic incidence determinants under the tested integer lifts, hence are
reduction accidents.

**Status:** the Plücker-flat reduction, witness injectivity, locator-space
equivalence, linear-stratum rank-one dichotomy, and affine-factor projection
bound, and torsion-coset budget are `[P]`. The structured-scale bound for the
projected kernel directions, the number/type of contributing cosets, and the
residual divisor count remain `[C]`; therefore `(A_C)` is not proved. The
prize is not proved.

## Finite-field rank-one Fourier audit `[P]` / remaining spectral input `[C]`

This subsection records the exact Fourier calculation for a finite-field
version of the locator-matrix incidence problem. It is an identity, not a
proof of Conjecture LD: the required nontrivial bound on its frequency sums
remains open.

Let `q` be a prime power, `G = Mat_(a×2)(F_q)`, and write `M = [A B]`.
Define

`f(M) = 1[rank(M)=1 and B != 0]`.

Use the entrywise trace pairing and a nontrivial additive character \(\psi\),
with \(\widehat f(Y)=\sum_{M\in G}f(M)\psi(-\langle Y,M\rangle)\). Then

| Dual matrix `Y` | `f̂(Y)` |
|---|---:|
| `Y = 0` | `q(q^a − 1)` |
| `rank(Y)=1`, first column nonzero | `q^a − q` |
| `rank(Y)=1`, first column zero | `−q` |
| `rank(Y)=2` | `−q` |

**Proof.** First count all rank-one matrices, including zero. Every such
matrix has a representation `xyᵀ` with `x ∈ F_q^a`, `y ∈ F_q^2`, and
quotient by the `q−1` simultaneous rescalings. For a fixed nonzero `y`,
summing over nonzero `x` gives `q^a−1` if `Yy=0` and `−1` otherwise.
Excluding `x=0` and `y=0`, the transform of the rank-one indicator at a
dual matrix of rank `r` is

`((q^(2−r) − 1)(q^a − 1) − (q^2 − q^(2−r))) / (q−1)`,

which equals `(q^a−1)(q+1)`, `q^a−q−1`, and `−(q+1)` for `r=0,1,2`,
respectively. Now subtract the nonzero matrices `[A 0]`. Their transform is
`q^a−1` when the first column of `Y` is zero and `−1` otherwise.
Subtraction gives the displayed table. In particular,
excluding `B=0` is essential: without it, the transform counts rank-one
matrices that do not correspond to finite challenges. ∎

For a nonnegative integer multiplicity `ν:G→Z_≥0`, put
`D = Σ_M ν(M)`, and define

`S_fin = Σ_{rank(Y)=1, first column(Y) != 0} ν̂(Y)`,
`S_inf = Σ_{rank(Y)=1, first column(Y) = 0} ν̂(Y)`, and
`S_2 = Σ_{rank(Y)=2} ν̂(Y)`,

where `ν̂(Y)=Σ_M ν(M)ψ(−⟨Y,M⟩)`. Fourier
inversion, and invariance of these frequency strata under \(Y\mapsto -Y\),
give the exact identity

`Σ_M ν(M) f(M) = q^(−2a) [ q(q^a−1)D + (q^a−q)S_fin − q S_inf − q S_2 ]`.

Thus for any proposed allowance `R`, the corresponding incidence bound is
equivalent to the same bracket being at most `q^(2a)R`. This is a useful
exact criterion, but not yet an estimate. In particular, parameterizing
finite rank-one frequencies as `Y=[x, γx]` shows that `S_fin` itself contains
the finite-direction incidences being counted (with a zero-matrix correction);
bounding `S_fin` alone would be circular. Parseval/Cauchy estimates do not
give the needed cancellation at the LD scale, and no repository result
controls the combined signed sums for arbitrary locator pencils.

**Witness multiplicities.** For a challenge count, choose one witnessing
error set for each distinct off-family challenge and let \(\nu\) put unit
mass on its locator matrix. Different challenges have different kernel
directions, so these selected matrices are distinct; then the left side is
exactly the number of selected finite bad challenges. Counting all witnessing
sets instead would introduce multiplicities and would not prove the
distinct-challenge bound without an additional fiber estimate.

**Adjacent uncertainty fact, with its limit.** If distinct nonzero field
elements `x_1,…,x_m` and nonzero coefficients `c_i` satisfy
`Σ_i c_i x_i^j=0` for `h` consecutive exponents, then `m>h`: if `m≤h`,
the first `m` equations form an invertible Vandermonde system.
This is the BCH/sparse-support uncertainty lemma already recorded in round
note §130. It does not bridge to arbitrary bad challenges: the locator
condition is a consecutive convolution of the syndrome with the locator
coefficients, and proportionality of two syndrome windows does not turn it
into consecutive vanishing power sums. The small example
`t=1, a=2`, `T={x}`, `σ_T=X−x`, `u=(1,x,x²)`, `w=(0,0,1)` has a bad challenge
`γ=0` while `p₁(T)=x≠0`.

**Other unconditional bound.** The separated witnesses form a constant-weight
packing. If `0≤a−1≤t`, set `r=t−a+1`. No `r`-subset can belong to two
witnesses, since their intersection is at most `t−a<r`. Hence

`|Γ_sep| · binom(t,a−1) ≤ binom(N,t−a+1)`.

This field-independent Johnson bound is too large at fixed small `a` to
establish the square-root-scale residual in Conjecture LD. For `a>t+1`,
the pair-intersection condition itself permits at most one separated witness.

**Status:** the transform identity, packing bound, and the stated uncertainty
lemma are `[P]`. The aggregate Fourier cancellation for the distinct
off-family challenge measure, or an inverse theorem that supplies the same
bound, remains `[C]`. Conjecture LD and the prize are not proved.
