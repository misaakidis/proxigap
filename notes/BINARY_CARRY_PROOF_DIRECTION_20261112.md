# Binary carries toward a parametric nonvanishing proof

Working research note, 2026-11-12. This records the present conversation's
derivations and failed routes, and continues them with an explicit hole
certificate. It is not a banked numbered result or a change to the scoreboard.

**Status: the general nonvanishing conjecture and the prize remain open.**
`[P]` below means a mathematical derivation supplied here, not a Lean proof.
`[T]` checks use `experiments/binary_carry_proof_audit.py` (stdlib only).

## 1. Scope and relation to the existing campaign

Let N=2d be a power of two, zeta a primitive N-th root, and
R=Z[zeta]. Normalize v(1-zeta)=1, so v(2)=d and v(0)=infinity.
An exponent set T is pair-free if it contains no pair differing by d.
Write E_T(z)=product over t in T of (1+zeta^t z), and e_j(T)=[z^j]E_T.

The immediate target is `[C]` e_j(T) != 0 for every pair-free T and
0 <= j <= |T|. This is O026 section 99's existing non-lacunarity conjecture.
It is not the full uniform pencil census, and it does not establish safety
at a specified split prime or soundness of an entire SNARK protocol.

Prior art within the repository matters: NS1003 section 32 already gives the
antipodal-energy reformulation; its section 52 already identifies the first
carry obstruction; the complete-section valuation law is recorded in
`experiments/o026yh_complete_sections.py`. NS1003's
complement/displacement calculations and the current defect calculus already
use complete homogeneous functions of holes. The certificate below is a
self-contained specialization of that machinery, not a claim of novelty.

## 2. Cancellation and the failed energy shortcuts

`[P]` Let c_r count j-subsets of T whose exponent sum is r modulo N. Then

    e_j(T) = sum_{0 <= r < d} (c_r-c_{r+d}) zeta^r.

The powers form a rational basis, so zero means exact antipodal balance of
the subset-sum multiset. Its Galois mean squared magnitude is

    energy(e_j(T)) = sum_{r<d} (c_r-c_{r+d})^2.

This is an equivalent formulation, not an independent lower bound.

`[X]` Proposed energy >= number of j-subsets: false. `[T]` At N=16,
T={5,8,9,10,12,15}, j=3, the imbalance is
(1,0,0,-1,0,-1,-1,0). Energy is 4, although there are 20 triples.

`[X]` Proposed compression to consecutive exponents decreases energy: false.
`[T]` At N=16, T={8,9,10,11,12,13,15}, j=2 has energy 29;
seven consecutive exponents have energy 37.

## 3. Deletion identities do not add a constraint

`[P]` Here x denotes a root, not an exponent. Put m=|T|, E=e_j(T), and
B_x=e_{j-1}(T minus {x}). Then

    e_j(T minus {x}) = E-x B_x,
    sum_x x B_x = jE,
    sum_x (|e_j(T minus {x})|^2-|B_x|^2) = (m-2j)|E|^2.

The last identity holds pointwise at every complex embedding. Thus positivity
of its left side, for m>2j, is exactly nonvanishing again. At m=2j each
individual difference is zero by complement duality on the odd-sized deletion.

`[P]` For two deleted roots x,y, put A=e_j(T minus {x,y}),
B=e_{j-1}(T minus {x,y}), C=e_{j-2}(T minus {x,y}). Both deletion
equations under an assumed zero expand to

    A+(x+y)B+xyC=0.

`[X]` Subtracting these equations supplies useful divisibility by x-y:
false as a proof step; their difference is identically zero. A proof using
phases needs an independent arithmetic restriction.

## 4. The successful base mechanism: complete sections

`[P, existing]` If S contains one root from every antipodal pair, then

    v(e_j(S)) = d - 2^v_2(j),    0<j<d.

Proof. For S_0={0,...,d-1}, the Gaussian binomial formula is

    e_j(S_0)=zeta^(j(j-1)/2) product_{i=0}^{j-1}
             (1-zeta^(d-i))/(1-zeta^(i+1)).

Using v(1-zeta^a)=2^v_2(a) for 0<a<N, and
v_2(d-i)=v_2(i) for 0<i<d, the valuation sum telescopes to
d-2^v_2(j). Every other section differs by sign changes, hence its
coefficients agree with S_0 modulo 2. Their difference has valuation >=d,
strictly above the computed valuation. The endpoints are units.

`[T]` All complete sections at N=4,8,16 satisfy this law in exact arithmetic.

`[X]` Extending section-independent valuations to arbitrary partial bases:
false. `[T]` At N=32, the base and sign choice

    V=[0,2,3,4,5,6,8,9,10,11,12,14]
    T=[16,18,19,20,21,6,8,25,26,11,28,30]

give v(e_2(V))=16 and v(e_2(T))=18. This reaches precisely the carry
threshold d=16. It refutes rigidity, not nonvanishing.

## 5. A parametric certificate using the missing points

Complete any pair-free T to a complete section S, and put H=S minus T.
Let h_k(H) be the complete homogeneous symmetric function of its roots,
defined by product_{x in H}(1-xz)^(-1)=sum_k h_k(H)z^k.

`[P]` Since E_T=E_S/E_H, coefficient extraction gives

    e_j(T)=sum_{r=0}^j (-1)^(j-r) e_r(S) h_{j-r}(H).

For 1<=j<d, define L(j)=2^floor(log_2 j) and b(d,j)=d-L(j).
All terms with r>=1 have valuation at least b(d,j):
the complete-section law gives v(e_r(S))=d-2^v_2(r), and every h_k
is integral. Therefore

    e_j(T) = (-1)^j h_j(H) modulo pi^b(d,j).

In particular, the following is an unconditional sufficient certificate:

    v(h_j(H)) < b(d,j)
      implies v(e_j(T))=v(h_j(H))<infinity.

This proof does not assume e_j(T) is nonzero. It is parametric in conductor,
subset size, coefficient index, and hole positions. For indices beyond the
middle, use complement duality first if that gives a larger threshold.
Failure of the strict inequality gives no conclusion.

### One missing point

`[P]` If |H|=1, h_j(H) is a unit, so every coefficient of T is a unit.
The same conclusion follows from Lucas since |T|=d-1. This is a base case,
not a new conjecture or a new result for the campaign.

### Two missing points: an explicit binary criterion

`[P]` Suppose H={zeta^a,zeta^b}, let u=v_2(a-b), and let
q=N/2^u be the order of zeta^(a-b). Distinct antipodal classes guarantee
q>=4. Then

    h_j(H)=(zeta^(a(j+1))-zeta^(b(j+1)))/(zeta^a-zeta^b).

If q divides j+1 this is zero. Otherwise its valuation is exactly

    v(h_j(H))=2^u (2^v_2(j+1)-1).

Thus the strict inequality

    2^u (2^v_2(j+1)-1) < d-2^floor(log_2 j)

certifies nonvanishing whenever q does not divide j+1. For example,
when j is even the left side is zero. If a-b is odd and j=3, it is 3,
so the certificate works for every power-of-two d>=8.

This is the useful feature: the obstruction is localized by the binary
digits of j+1 and the separation of the holes. It is not an unspecified
phase argument.

## 6. Backtracking from a possible closing proof

`[D]` The hole certificate closes an explicit region; it does not cover all
partial sets. In the remaining region h_j(H) is deep or zero, so it can
cancel against the r>=1 terms. More sign choices for the missing points do
not fix this first-digit issue: h_j(H) changes by a multiple of 2, and the
threshold b(d,j) is below d. Its shallow certificate is sign-independent.

`[C, programme]` Build a carry-depth bound by retaining the exact remainder

    C_j = sum_{r=1}^j (-1)^(j-r) e_r(S) h_{j-r}(H),

and proving that cancellation between (-1)^j h_j(H) and C_j cannot persist
indefinitely. A successful recurrence needs a strictly decreasing parameter
on the exceptional cases. Hole count is a candidate parameter, but neither
this formula nor the binary split proves it decreases. In particular,
passing from e_j to h_j is not itself a reduction: h_j allows repeated roots.

Required next theorem: a bound on the cancellation depth of this sum,
derived without presupposing its nonzero value. A norm upper bound conditional
on nonzero would be circular. No such bound is established here.

## 7. Verification and fences

Run `python3 experiments/binary_carry_proof_audit.py`. It checks the
complete-section valuations, the exact hole congruence over all complete
sections and all one-/two-hole deletions at N=4,8,16, strict certificate
conclusions, deletion-energy identities, and the listed counterexamples.

`[T]` Passing run: 1,844 complete-section coefficients; 57,736 hole
congruences, of which 53,640 satisfy the strict certificate; 28,572 deletion
energy identities. These are incidences and include different completions of
the same partial set, not counts of distinct certified sets. The two-hole
valuation formula, including its zero cases, is checked in the same run.

All arithmetic uses integer coefficient vectors in Z[t]/(t^d+1).
Valuations use exact division by 1-t; there are no numerical tolerances.
The closed forms above have algebraic proofs; finite checks are regression
evidence, not proofs at untested conductors.

Place fence: ramified/characteristic zero. No result here supplies the
named-prime unramified certificate or the all-line counting bound.

**The prize is not proved.**

## 8. Continuation: compare every hole term, then locate the barrier

`[P]` The coarse bound in section 5 can be sharpened without choosing the
occupied signs. Fix H with one root in each missing antipodal class, and put

    w_0 = v(h_j(H)),
    w_r = d-2^v_2(r)+v(h_{j-r}(H)),    1<=r<=j<d.

These are the exact valuations of the summands in the completion identity,
not estimates. If their minimum w is attained once, then

    v(e_j(T))=w

for EVERY section T of the remaining classes. Indeed S=T union H is always
a complete section, whose coefficient valuations are independent of its
sign choices. Multiplication adds valuations and a unique minimum survives
addition in the discrete valuation ring. This gives an explicit sufficient
certificate for exponentially many sections from the hole data alone.
It is an elementary ultrametric certificate, not a new nonvanishing theorem
for all sets.

`[T]` At N=16 take H={15,10,3,4} and j=2. The three term depths are

    (w_0,w_1,w_2)=(7,9,6).

The coarse threshold is 6, so section 5 does not certify this case. The
r=2 correction is uniquely shallow, proving valuation 6 for all 16 sign
choices on the remaining classes {0,1,5,6}. This illustrates a correction
term supplying the certificate; safety(2) itself was already proved.

`[P, limitation]` This sharper test STILL cannot enter the actual carry
regime. Since h_0=1, its last term always has

    w_j=d-2^v_2(j)<d.

Consequently its minimum is below d. Every unique-minimum certificate is a
shallow, mod-2 certificate. If a record has valuation >=d, at least two of
these shallow terms must tie and cancel. Comparing individual valuations
alone cannot resolve that tie. The unique-minimum test is also weaker than
computing the full coefficient modulo 2, which can resolve some ties.

`[D]` This is the revised stopping point: completion does provide concise
parametric certificates, but the general proof must evaluate the leading
residues of tied terms and their subsequent carries. Repeatedly sharpening
valuation bounds on individual summands cannot supply that missing step.
The earlier statement that a carry-depth bound is required remains unchanged.

`[T]` The harness checks every canonical hole set at N=16 with at least two
occupied classes, every coefficient through the middle, and every occupied
sign choice whenever the unique-minimum test applies. It also checks the
displayed noncanonical-hole example exactly.

Passing counts: 440 certified (canonical-hole-set, index) pairs, including
16 not certified by section 5's coarse threshold, and 14,576 exact checks
over their occupied sign choices. These counts are regression evidence at
N=16; the uniform-in-conductor assertion follows from the proof above.

**The general conjecture and the prize remain unproved.**

## 9. Symbolic resummation: cancellation is a divided difference

`[P, existing mechanism restated]` Fix a complete section S and define

    U_j(x) = sum_{k=0}^j (-x)^k e_{j-k}(S).

For x in S, U_j(x)=e_j(S minus {x}); these values are units for
0<=j<=d-1, by the one-hole result. Let H={x_1,...,x_q} with distinct
roots, q>=1. Partial fractions over Q(zeta) give

    1/product_i(1+x_i z)
      = sum_i [x_i^(q-1)/product_{l!=i}(x_i-x_l)]/(1+x_i z).

Multiplying by E_S and extracting coefficients resums the entire hole
expansion:

    e_j(S minus H)
      = sum_i x_i^(q-1) U_j(x_i)/product_{l!=i}(x_i-x_l)
      = [x_1,...,x_q](x^(q-1) U_j(x)).

The last expression is the ordinary divided difference of order q-1.
For two holes x,y this is the exact identity

    (x-y)e_j(S minus {x,y})=x U_j(x)-y U_j(y).

This is the general completion form of NS1003 sections 91 and 96's
wall resummation. It does not by itself settle the cancellations.

`[P]` The denominator geometry is explicit: for exponent representatives
a_i, the Vandermonde has valuation

    v(product_{i<l}(x_i-x_l)) = sum_{i<l} 2^v_2(a_i-a_l).

Thus the problem can be phrased as controlling the numerator determinant
of a divided-difference table beyond its known denominator valuation.
Unlike an individual-term minimum, this expression retains tied residues.

`[P, fence]` Unit-valuedness and low degree alone do not prevent cancellation.
Already with two distinct unit roots x,y, the polynomial U(t)=x+y-t has
U(x)=y and U(y)=x, both units, but xU(x)-yU(y)=0. A successful proof MUST
use that all coefficients of U_j come from the SAME complete section.
Replacing that coefficient constraint by arbitrary units loses the problem.

`[T]` The harness checks the two-hole resummation and both unit assertions
for every complete section and every pair of holes at N=4,8,16.

## 10. Geometric certificate: an open half-plane excludes every lacuna

`[P]` Suppose some odd dilation a puts all roots zeta^(at), t in T, in an
open semicircle. Then EVERY coefficient of E_T is nonzero.

Proof. Rotate that semicircle so all roots of F(z)=product_t(z-zeta^(at))
have positive real part. For Re(z)<=0,

    F'(z)/F(z)=sum_t 1/(z-zeta^(at))

has strictly negative real part: each denominator has negative real part.
Thus F' has no root in the closed left half-plane. Repeat for every
derivative, whose roots again have positive real part. In particular no
derivative of F vanishes at zero. Every coefficient, being a derivative
at zero divided by a factorial, is nonzero. Rotating roots scales each
coefficient by a nonzero factor; Galois dilation preserves whether it is
zero. This proves the assertion for the original T.

This is the half-plane specialization of the derivative convex-hull
principle, with its proof included. It is parametric, analytic, and proves
all indices at once. It supplies no quantitative named-prime guarantee.

`[T]` Exact geometric coverage, testing all odd dilations and integer gaps:

| N | nonempty pair-free sets | open-semicircle certificate |
|---|---:|---:|
| 4 | 8 | 8 |
| 8 | 80 | 80 |
| 16 | 6,560 | 5,216 |

The criterion is that the largest circular gap of some dilated set exceeds
N/2 strictly. This can be checked without floating-point trigonometry.
At N=16 all sets of size <=4 are covered. A five-point obstruction is
T={6,8,9,10,15}: no odd dilation puts it in an open semicircle. This is a
counterexample to universal geometric coverage, NOT to nonvanishing.

`[D]` Hence a hypothetical zero must be geometrically balanced in every
Galois embedding: zero lies in the convex hull of every dilated root set.
Those simultaneous convex-hull conditions are real constraints, but the
five-point example shows they are consistent with pair-freeness.

## 11. Updated proof target after the symbolic/geometric audit

`[D]` Two independently checkable obstructions to a zero are now explicit:
an open semicircle in some Galois embedding, or a surviving shallow digit
from the hole expansion. Their failures do not imply a zero.

`[C, research target]` Control the divided differences of the SPECIFIC
polynomial x^(q-1)U_j(x), uniformly over completions S, using the coupled
coefficient identities of E_S. This retains the cancellations that termwise
valuation discarded. A proof needs an independent restriction on these
divided differences, not merely their unit evaluations, denominator
valuations, or the folded norm identity. No such restriction closing all
cases has been proved in this note.

The folded identity remains useful bookkeeping:

    E_T(z)E_T(-z)=product_{t in T}(1-zeta^(2t)z^2).

It removes occupied signs but is satisfied by every section, so it cannot
be treated as a new inequality or a contradiction on its own.

**The general conjecture, uniform census, and prize remain open.**

## 12. Concrete block elimination: an affine layer and a quadratic obstruction

This continuation makes the proposed elimination architecture explicit.
The sign expansion and affine/quadratic carry layers already occur in
NS1003 sections 63--65 and 83. The purpose here is to extract a compact,
independently checkable dual certificate, not claim the expansion is new.

Let V be a set of distinct representatives in {0,...,d-1}. For a bit vector
s, let T_s contain v+d*s_v at each occupied class. Define

    E=e_j(V),
    D_v=zeta^v e_{j-1}(V minus {v}),
    D_vw=zeta^(v+w) e_{j-2}(V minus {v,w}).

`[P]` The exact sign expansion implies

    e_j(T_s) = E - 2 sum_v s_v D_v
                   +4 sum_{v<w} s_v s_w D_vw  (mod 8R).

If E is not in 2R there are no sections in 4R. Otherwise membership in
4R is exactly the affine system

    sum_v s_v (D_v mod 2R) = E/2 mod 2R.

Here R/2R is a d-dimensional binary VECTOR SPACE, not a field. Expand in
the power basis to obtain ordinary Gaussian elimination over F_2.

`[P, rank-loss fence]` Rank deficiency alone cannot force an antipodal pair.
Indeed sum_v D_v=jE, so whenever E is in 2R, the all-ones vector is in
the kernel of the linear map above. This is the unavoidable global-sign
symmetry, not forbidden root geometry.

Suppose the affine solution set is a+K t, with addition interpreted as XOR
and t in F_2^k. Define the next carry on that space by

    Q(t)= e_j(T_{a+Kt})/4 mod 2R.

`[P]` Q is a vector-valued Boolean polynomial of degree at most TWO. To see
this without assuming anything about its values, write XOR as its integer
multilinear polynomial. Terms of degree r have coefficients divisible by
2^(r-1). Inserting them in the sign expansion shows terms of degree >=3
vanish modulo 8. All remaining coefficients are divisible by 4 because the
function is in 4R on every Boolean input (coefficient extraction by finite
differences preserves that divisibility). Divide by 4 and reduce modulo 2.

Thus Q is exactly determined by its values at 0, the k basis vectors, and
their pairwise sums: only 1+k+binom(k,2) record evaluations are needed.

`[P]` A dual certificate is a binary linear functional ell:R/2R -> F_2
such that

    ell(Q(0))=1,
    ell(each nonconstant coefficient of Q)=0.

Then ell(Q(t))=1 for every t, so no affine solution lifts to 8R. Together
with the affine elimination, this proves e_j(T_s) not in 8R for every
original sign choice. In normalized valuation language it gives v<3d.
The search for ell is another LINEAR system, not enumeration of 2^k inputs.
Failure to find ell does not imply Q has a zero.

### First extracted certificate

`[T]` Harness: `experiments/binary_carry_separator.py`.
Take N=64, d=32,

    V={0,...,31} minus {0,16},     j=15.

There are 30 sign variables. The affine system has rank 6 and dimension 24.
The quadratic carry has a dual separator with bit mask 0x5554, namely

    ell(sum_{r=0}^{31} c_r zeta^r)=c_2+c_4+...+c_14 (mod 2).

It is 1 on the constant term and 0 on all linear and quadratic terms.
This certifies all 2^30 sections, including the 2^24 affine survivors,
without enumerating them. At N=16 and N=32 for the corresponding family,
the affine system is already inconsistent, so no second-carry separator
is needed. These are finite exact certificates, not a parametric theorem.

`[T]` The corresponding N=128 family has 62 sign variables, affine rank 10,
and 52 free variables. Its separator mask is 0x44555444, with the same
power-basis convention. Only 1+52+binom(52,2)=1,379 evaluations determine
the quadratic carry, versus 2^52 affine solutions. This was obtained by
the same exact elimination procedure; reproduce with
`python3 experiments/binary_carry_separator.py 128` (takes longer than the
default small-conductor run). At N=64 the number of evaluations is 301.
The masks depend on the chosen coordinate convention; the asserted
functional identities, not the hexadecimal appearance, are the certificates.

`[C, sharper next target]` Derive a uniform separator from the binary
positions of the holes, or prove a bounded-degree dual certificate when
a linear separator fails. The successful N=64 mask suggests testing a sum
of selected even power-basis coordinates, but one conductor does not justify
a formula. The second conductor gives a different selected mask and still
does not establish a uniform rule. A parametric proof must derive the annihilation of EVERY
nonconstant carry coefficient from the root geometry.

This is a concrete instance of block elimination, with its remaining lemma
exposed. It does not establish the conjectured bound for arbitrary holes,
arbitrary coefficients, arbitrary pencils, or the named split prime.

**The prize remains unproved.**

## 13. Retraction of the uniform third-carry guess

`[X]` The extrapolation that the two-hole middle family is never divisible
by 8 is FALSE. The finite N=64 and N=128 certificates remain valid.

`[T]` At N=256, d=128, V={0,...,127} minus {0,64}, j=63, enumerate V in
increasing order and choose signs by the binary mask

    0x2eabc08cd4ed868e498db097911d2088.

Bit i selects v_i+128 instead of v_i. The exact resulting record satisfies

    e_63(T) != 0,     v_pi(e_63(T))=384=3d.

Thus it belongs to 8R but not to the next pi-adic ideal. The harness verifies
this fixed witness directly, independent of the search that produced it.
It does not refute nonvanishing or any statement at the deployed split prime.

Search audit: the original affine system has rank 18 and 108 free variables;
no linear separator exists for its quadratic carry. Extracting linear
consequences of the quadratic equations and substituting them reduces the
variable counts 108 -> 84 -> 76 -> 73. The remaining quadratic equation space
has rank 3. A deterministic seeded search in that reduced space found the
displayed witness, which was then checked by direct exact records. This
search history is not needed to verify the witness.

`[D]` Any general carry-depth theorem must permit this depth. A fixed
third-digit separator cannot be the uniform closing theorem. Rank deficiency
and failure of a linear separator alone had not proved existence of a lift;
the explicit witness now proves existence at this conductor.

## 14. The smooth-domain structure that survives at a split prime

`[P]` Let p be odd with N=2^m dividing p-1 and fix zeta in F_p of order N.
The subgroup tower mu_1 < mu_2 < ... < mu_N is defined over F_p. At each
level, writing f(X)=A(X^2)+X B(X^2), we have

    A(x^2)=(f(x)+f(-x))/2,
    B(x^2)=(f(x)-f(-x))/(2x).

The local change of coordinates has determinant -2x, a unit. Thus the binary
decomposition itself loses no information at the split prime. The group
algebra F_p[C_N] is split and semisimple: X^N-1 has N distinct roots there.
Neither fact prevents a selected submatrix or a sum of contributions from
losing rank. Invertible full transforms do not imply nonzero minors.

`[D]` This is the appropriate binary structure for the actual finite-field
prize: subgroup cosets, Fourier projections, and exact recursive rank
identities. It is not the ramified carry ring R/2^kR. At a prime above p,
2 and 1-zeta are units, and Frobenius fixes the N-th roots because p=1 mod N.
There is no nontrivial Frobenius descent on those roots to exploit.

`[C, general target]` A rank-loss classification for the recursively
decomposed incidence matrices: every large pierced family either concentrates
on explicitly counted subgroup/dihedral configurations or requires a residual
minor relation controlled at the named prime. The states must retain the
coupled subspaces and algebraic degrees; folding a pencil generally produces
a conic, not another pencil. A proof must bound that degree/rank complexity
and count distinct challenges, respecting the campaign's collision fences.

This separates the structural theorem from the arithmetic exception bound.
A characteristic-zero nonzero minor can still vanish modulo p; its survival
must be proved or its contribution bounded for this particular p, not for an
average prime. Nothing in sections 12--13 supplies that missing certificate.

**The full structural classification and named-prime bound are open.**

## 15. At the actual counting bottleneck: an exact boundary-rank identity

Scope correction: the conditional theorem note's section 4 was explicitly
retracted on 2026-10-25 as an every-line statement. Its line-free moment
hypothesis controls a model line, not all pencils. We therefore work with
the polynomial-window map directly. O026 sections 221--223 already identify
complete versus truncated Sylvester rows as the distinction to preserve.

Let F be any field, S a set of s distinct points in F, and
f_S(X)=product_{x in S}(X-x). Let P_D be the polynomials of degree <=D,
D>=0. For a coefficient window W={l,...,l+a-1} contained in
{0,...,D+s}, define

    L_W: P_D -> F^a,       g -> coefficients of f_S*g on W.

Let B={0,...,D+s} minus W, and let V_B(S) be the evaluation matrix
with rows x in S and columns b in B, entry x^b.

`[P]` The exact rank formula is

    rank(L_W) = a-s+rank(V_B(S)).

Proof. Multiplication by f_S identifies ker(L_W) with polynomials supported
on B which vanish on S. The latter are ker(V_B(S)); their dimension is
|B|-rank(V_B(S)). Hence

    rank(L_W)=D+1-(D+s+1-a-rank(V_B(S))).

No genericity, characteristic-zero argument, or ramified valuation is used.
Pair-freeness is not needed for this identity; distinctness of S is enough.
It remains exact at the deployed split prime.

`[P]` If S consists of nonzero points and either boundary interval has at
least s exponents, V_B contains an invertible consecutive Vandermonde block.
Then rank(V_B)=s and rank(L_W)=a. Thus loss of full row rank is confined to
windows for which BOTH boundary intervals have fewer than s exponents.
In the overdetermined regime a>D+1, full row rank is impossible anyway;
the exact formula, rather than this corollary, is the appropriate statement.

This formula is an elementary interpolation reformulation of the truncation
obstruction, not a claimed proof of the uniform incidence bound.

### Explicit split-prime obstruction

`[T]` In F_97 let zeta=8, of order 16, and take exponent set

    S_exp={8,9,10,12,5,6,15}.

The seven classes modulo 8 are distinct, so S is pair-free. Nevertheless
e_6(S)=0 in F_97. Thus f_S has zero X^1 coefficient. For D=0 and W={1},

    rank(L_W)=0,
    rank(V_{0,2,3,4,5,6,7}(S))=6 instead of 7.

This is a genuine finite-field dependence despite pair-freeness and a split
domain. It does not contradict characteristic-zero nonvanishing or establish
an attack at the prize parameters. It demonstrates why a field-independent
claim that all relevant boundary minors are nonzero would be false.

Harness `experiments/split_boundary_rank_audit.py` checks this witness and
1,200 exact window/boundary identities across N=8,16,32 and split primes
17,41,97,193. Its configurations are sampled deterministically; each reported
rank and equality is computed exactly. The parametric assertion follows
from the dimension proof, not from this sampling.

## 16. Binary transfer has a simple quotient; truncation retains the difficulty

`[P]` Assume char(F)!=2 and S is pair-free, with all its points nonzero.
Write f_S(X)=A(Y)+XB(Y), Y=X^2. Multiplication by f_S on parity components
is the polynomial matrix

    M_S(Y) = [[A(Y), Y B(Y)], [B(Y), A(Y)]].

Its determinant is

    A(Y)^2-YB(Y)^2 = f_S(X)f_S(-X)
                  = (-1)^s product_{x in S}(Y-x^2).

Pair-freeness implies gcd(A,B)=1: a common root Y would produce roots
X and -X of f_S (Y=0 would contradict f_S(0)!=0). The invariant factors
over the PID F[Y] are therefore 1 and det(M_S), up to units. Its cokernel
is a direct sum of s one-dimensional evaluation quotients at the DISTINCT
nodes x^2. More explicitly the quotient map on an output parity pair (U,V)
is

    (U,V) -> (U(x^2)+x V(x^2))_{x in S}.

Its kernel is exactly the image of M_S: those evaluations vanish precisely
when U(X^2)+XV(X^2) is divisible by f_S(X).

This normal form is valid over the split field itself. It gives a clean
binary description of the full multiplier, but the unimodular coordinate
changes need not preserve a coefficient window. Section 15 identifies the
window obstruction explicitly rather than silently discarding it.

## 17. The precise remaining all-line counting problem

For a fixed singles set S and paired quotient locator g(Y), an arbitrary
syndrome pencil gives the two-dimensional candidate input space

    U_g = g(X^2) span{Q_u(X),Q_w(X)} subset P_D

(when the two generators are independent). The actual window condition is
the restriction L_W|_{U_g}. The full-space rank formula in section 15 does
NOT control the position of U_g relative to ker(L_W).

`[P]` A finite bad challenge with nonzero second column occurs when the two
window vectors are proportional and the Q_w vector is nonzero. This is
rank one of the restricted map, with the zero-second-column and rank-zero
cases excluded. It is not equivalent to rank loss of L_W on all of P_D.

`[C, central target]` Bound, for every fixed pencil, the number of DISTINCT
challenges realized as g ranges over split divisors on the quotient domain
and S ranges over compatible singles. The binary quotient describes the
constraints, but an inverse theorem must control how often the restricted
spaces U_g align with the boundary kernel. Subgroup, reflection, and
barycentric-charge families must be retained; a field-specific remainder
must be bounded at the named prime. Counting only generic matrices or only
the model line cannot establish this.

The gain here is a precise localization: the open issue is repeated
alignment of restricted pencil spaces with boundary evaluation kernels,
not singularity of the binary Fourier transform itself.

**No uniform alignment bound or prize proof is claimed.**

## 18. Prior-art fence, and a rigidity dichotomy that bounds the conductor

### What is NOT new

`[audit]` An attempt to restart from power sums rediscovered existing results.
The L^2 argument for e_2 is NS1003 section 32 (safety(2)). The Newton-Hoelder
mass bound |T| <= C(j) at every conductor is O026 sections 77, 80(g), 82 and
NS1003 sections 39-40, with better constants than a crude rederivation gives.
The short-arc statement is O026 section 88. Safety(3) is proved (O026 section
79). The campaign's own verdict (THE_GENERAL_CHAIN, "why there is no fifth
link") already says the 2-adic tower is the address and the closing move is
archimedean and Galois-theoretic. Sections 5-13 above are consistent with it:
they are certificates at one place, and section 13 shows their depth is not
bounded. The standing wall is O026 section 80(e'), (g): at rung j >= 4 the
surviving masses n <= C(j) have no endgame, and the conductor is unbounded.

### The dichotomy

Let T={t_1,...,t_n} be any subset of Z/N, 1<=j<n, and suppose e_j(T)=0.
Zero means antipodal balance (section 2), so there is a bijection phi of the
j-subsets with sum(phi(J)) = sum(J)+d modulo N. Let M be the integer matrix
with rows m_J = 1_{phi(J)} - 1_J. Every row has sum zero and m_J.t = d mod N.

`[P]` **Split.** Suppose the rational kernel of M contains a nonconstant
integer vector w. Then some PROPER subset G of T and some 1<=j'<|G| have
e_{j'}(T_G)=0.

Proof. w(phi(J))=w(J), so phi permutes each level set of J -> w(J), and on
it x_{phi(J)}=-x_J; hence the sum of x_J over each level set vanishes. Take
the top level. With theta the j-th largest entry of w, U={w_i>theta} and
G={w_i=theta}, the maximizers are U union I with I a j'-subset of G,
j'=j-|U|>=1. Their sum is x_U e_{j'}(T_G). It is a single monomial if j'=|G|,
so j'<|G|; and G is proper because w is not constant.

`[P]` **Rigid.** Otherwise rank M = n-1. Delete the last column and choose
n-1 independent rows; call the determinant Delta (nonzero). Rotating so that
t_n=0, Cramer gives Delta t_i = 0 mod d for every i. Hence, with
kappa=v_2(Delta),

    T - t_n  is contained in the roots of unity of order 2^(kappa+1),

and Hadamard bounds |Delta| <= (2 min(j,n-j))^((n-1)/2), since a row has at
most 2 min(j,n-j) nonzero entries, all +-1.

`[P]` **Corollary (the conductor is not a free parameter).** A subset of a
pair-free set is pair-free. So a pair-free zero of minimal mass n is rigid,
and after rotation it lives at conductor

    N <= 2 (2 min(j,n-j))^((n-1)/2).

Rotation multiplies e_j by a root of unity and preserves pair-freeness.
Therefore the conjecture for all sets of mass <= n at EVERY conductor follows
from its verification at conductors up to this bound. With the mass bound
|T| <= C(j), safety(j) for a fixed j is a finite statement in the strict
sense: finitely many masses, each at finitely many conductors.

`[D]` Reading: in the language of STATE (2026-10-25), a pair-free zero of
minimal mass is an isolated torsion point of the hypersurface e_j=0 in the
n-torus. Positive-dimensional torsion cosets through a pair-free zero do not
need Laurent's theorem here; the top level set of the coset direction hands
back a smaller pair-free zero. I did not find this conductor bound in the
round notes (searched for torsion-coset, Hadamard, Smith-form and
conductor-bound statements); treat novelty as unverified.

### Fences

The bound is exponential in the mass. At j=4, n=8 it gives N <= 2048, which
is finite and not enumerable naively; at n=57 it gives N <= 2^85. This does
not close safety(4). It does not touch the middle coefficients, where
n <= C(j) is vacuous, except to say that a minimal middle zero is also rigid.
The matching phi is not unique; the dichotomy holds for each choice, and a
proof may choose phi to enlarge the kernel. Nothing here is a statement at
the split prime: Lam-Leung balance, the first step, is characteristic zero.

`[T]` Harness `experiments/binary_carry_rigidity_audit.py` (one second).
Zeros exist only with antipodal pairs in the tested range, which makes the
mechanism testable. Every subset of Z/8: 60 split zeros, 9 rigid. Every
subset of Z/16 of size <= 6: 708 split, 8 rigid. In each split case the
predicted smaller zero is verified exactly; in each rigid case the Cramer
containment and the Hadamard bound are asserted (worst ratio 0.707). No
pair-free set in range (72 and 5,264 sets) has an interior zero.

`[C, next target]` Sharpen rigidity into a contradiction. A rigid zero has
n-1 independent antipodal relations P-Q=d with |P|=|Q|>=2 (size 1 is a
pair), all holding inside a group of order at most 2|Delta|, while
pair-freeness forces n <= |Delta|. Two routes: (i) choose phi adapted to the
even/odd split of O026 section 80 so that the kernel is forced to be large
at the surviving masses; (ii) show that pair-freeness and n-1 independent relations force
|Delta| < n, contradicting n <= |Delta|. Neither is done.

**The general conjecture and the prize remain unproved.**

## 19. One fold step on the smooth domain at a split prime

Charge: no families, no rung-by-rung cases; use only that the domain is
smooth and the prime split. F is a field of odd characteristic containing
the N-th roots of unity, D that group, D' its squares, d=N/2. Everything
marked `[P]` here holds over F itself, so it is valid at the named prime.
Harness `experiments/binary_carry_fold_step_audit.py` (under a second).

### What the two hypotheses give, exactly

`[P]` **Syndromes interleave.** With s_i(f)=sum_{x in D} f(x)x^i and
f(x)=f_e(x^2)+x f_o(x^2),

    s_{2i}(f)=2 s'_i(f_e),      s_{2i-1}(f)=2 s'_i(f_o).

`[P]` **The fold of a locator is one quadratic map.** For monic Q of degree
s put Q(X)Q(-X)=(-1)^s G(Q)(X^2). If Q=A(X^2)+XB(X^2), the multiplier matrix
of section 16 satisfies adj(M_Q)=M_{Q(-X)} and det(M_Q)=A^2-YB^2=+-G(Q).
So Q a locator of f gives G(Q) a common locator of f_e and f_o. The
locators of degree s on D are exactly the points Q with G^m(Q)=(Y-1)^s.

`[P]` **Pair-free is unramified.** In coefficient coordinates

    det dG_Q = +- 2^s e_s(Q) prod_{i<k}(x_i+x_k),

since dG_Q(delta)=delta(X)Q(-X)+Q(X)delta(-X) has a kernel exactly when
Q(X) and Q(-X) share a factor. G is a local isomorphism at Q if and only
if the root set of Q is pair-free.

`[P]` **Kill challenge.** Fold f to the pencil f_e+z f_o. An error pair
(e(x),e(-x)) on the fibre over y=x^2 leaves the pencil at exactly one
challenge. For a single at x that challenge is z=-x, a point of D. This
uses the split prime: challenge and domain lie on one line.

`[P]` **Layer expansion.** Every subset E of D is uniquely a tower of
pair-free layers: singles S_0 in D, then the pair fibres form a subset of
D', whose singles are S_1, and so on. Then

    Lambda_E(X) = prod_i f_{S_i}(X^(2^i)),    |E| = sum_i 2^i |S_i|.

Pair-free sets are the digits of an error set. A pair-closed layer keeps
its relative weight under the fold; a single doubles it. Hence a bad
challenge at relative distance delta on D is bad at some distance in
[delta, 2 delta] on D', with equality on the left only without singles.
(The peel-pairs form of this is already in STATE, 2026-10-25.)

### Retraction

`[X]` "Bad challenges are created only at pairs and singles transport them
one-to-one down the tower" (stated in conversation before this section):
false, and backwards. Pair-closed error sets are the inherited part: their
locators are g(X^2), the fixed locus of X -> -X, and they are the level-d
problem verbatim. Singles are what is NEW at each level.

`[X]` "The fibre count of the fold on the scroll can jump only on the
ramification divisor": false. Let X be the union over z of the locator
spaces V_z=ker(H_u+zH_w), and X~ its preimage in root coordinates. Two
locators in X have the same fold exactly when one is a sign twist of the
other, so the jump locus is the union of X~ meet eps.X~ over sign vectors
eps. The ramification divisor is only the part fixed by a twist. Two
pair-free sections of the same classes can both lie on the scroll, at two
different challenges, with the fold unramified at both.

### The obstruction, stated once

`[P]` **Blindness.** G^m is constant on the set of all locators of degree
s: every one of them folds to (Y-1)^s. Any quantity built from the fold
tower alone therefore cannot tell which locators lie on a given scroll.

`[D]` So the smooth structure and the split prime identify the objects
cleanly and elementarily, and stop there:

    locators       = one orbit of the group (roots of unity)^s, mod order;
    bad challenges = translates of the scroll by that group which pass
                     through the identity point;
    structure      = translates fixed by a subgroup (cosets, reflections);
    remainder      = translates meeting the identity with no stabilizer.

The count of the remainder is the alignment problem of section 17. Nothing
in this section bounds it. The elementary mechanism is real; it is a
dictionary, not an inequality. An inequality has to come from how the
Hankel scroll of a pencil meets its own sign twists, i.e. from the pencil,
not from the domain.

`[T]` 10,800 exact identities over F_97 (order 16) and F_193 (order 32):
syndrome interleave, fold of locators, the Jacobian formula and its
vanishing exactly at pairs, the kill challenge, blindness, and the layer
expansion on random subsets.

**No counting bound is proved. The prize is not proved.**

## 20. The move: one weight per line (pair-freeness disappears)

Return to characteristic zero and the conjecture of section 1. The move is
to stop treating T as a set. Let d=N/2 and consider the d lines
Q.zeta^v, 0<=v<d. Put one weight w_v on each line and define

    Phi_j(w) = e_j(w_0, w_1 zeta, ..., w_{d-1} zeta^(d-1)).

Weights in {-1,0,1} are exactly the pair-free sets (the sign is the choice
of section, 0 is a hole). An antipodal pair is two points on ONE line, so
it cannot be written in this form: pair-freeness is no longer a hypothesis,
it is the shape of the object.

`[C]` **Weighted nonvanishing (WN).** For rational weights with at least j
nonzero, Phi_j(w) != 0. Section 1's conjecture is the case of weights
{-1,0,1}.

### What the weighted form buys

`[P]` **Symmetry.** Phi_j is multilinear, so the full torus of rescalings
w_v -> c_v w_v acts on the problem, together with rotation (a negacyclic
shift of the weights), the Galois group, and inversion: e_{n-j}(y) =
e_n(y) e_j(1/y), and 1/y_v lies on the line of zeta^(-v). The set
formulation only sees the finite part of this group.

`[P]` **Insertion becomes linear algebra.** For S supported off the line v,

    Phi_j(S + w_v on line v) = Phi_j(S) + w_v zeta^v Phi_{j-1}(S).

So a weighted zero is exactly PROPORTIONALITY over Q of the two coordinate
vectors Phi_j(S) and zeta^v Phi_{j-1}(S). By induction on the support, WN
is equivalent to: these two vectors are never proportional. Equivalently,
with the Euclidean form of section 2, the Cauchy-Schwarz inequality

    <Phi_j(S), zeta^v Phi_{j-1}(S)>^2 < |Phi_j(S)|^2 |Phi_{j-1}(S)|^2

is always strict. After rotating v to 0 this reads: for S avoiding the
real line, e_j(S)/e_{j-1}(S) is irrational, i.e. it is not fixed by the
Galois group. The original conjecture only asked that it differ from +-1.

`[P]` **The low and high rungs hold for REAL weights.** For j=1 the lines
are a basis. For j=2, with a = sum w_v zeta^v and D = sum w_v^2 zeta^(2v),
a zero is a^2 = D; the mean of |a|^2 over the embeddings is sum w_v^2,
while |D| < sum w_v^2 at every embedding once two weights are nonzero
(the points zeta^(2v), v<d, are distinct). This is the safety(2) argument
of NS1003 section 32, and it never used that the weights were +-1. By
inversion the same holds for j = n-1 and j = n-2 on a support of size n.
For d=4 every rung holds over any integral domain (each coordinate of
Phi_2 and Phi_3 is a monomial or a two-term form; direct check).

`[D]` **Why it should be true: the count.** Over the reals Phi_j is a
homogeneous map from R^d to K tensor R = R^d. Projectively that is d
equations in d-1 unknowns: overdetermined by exactly one, at every d and
every j. The forced solutions (fewer than j nonzero weights) are the
coordinate subspaces. Nothing else is expected. This is the first
formulation in this note in which the margin of the conjecture is visible
as a dimension count rather than as a heuristic about random subsets.

### Evidence

`[T]` Harness `experiments/binary_carry_weighted_lines_audit.py` (seven
seconds; run from `experiments/`). No zero for integer weights with
|w|<=6 at d=4 (28,561 weight vectors) and |w|<=2 at d=8 (390,625 weight
vectors), every j. Non-proportionality holds in all 81,648 cases at N=16
(every pair-free S, every unused line, every j) and in 199,467 cases from
4,000 seeded random pair-free sets at N=32.

`[M]` Real weights, scratch runs (numpy/scipy, not in the harness). Put
r_j(w) = |Phi_j(w)|^2 / e_j(w^2). At d=8 the infimum over real weights is
0.326 at j=2,6 and exactly 0.200 at j=3,4,5, attained at +-1 weights; the
value 1/5 is the energy 4 against 20 triples of section 2. So at d=8 the
corrected form of the failed energy shortcut holds with constant 1/5, for
real weights. At d=16 the search finds local minima of order 1e-5 to 1e-6
at j=3,4,5 with fifteen nonzero weights and a reflection symmetry; a
Levenberg-Marquardt solve from the best of them stalls at a positive
residual, and 40 random starts find no exact real zero. These are small
searches: they do not establish WN over the reals at d=16.

### Fences

`[D]` There is no uniform constant: the infimum falls from 1/5 to about
1e-5 between d=8 and d=16, so "energy >= c e_j(w^2)" is not the theorem.
Over the reals K tensor R is not a field, so the induction of the previous
paragraph must be run over Q (or stated as non-proportionality), not
embedding by embedding; at a single embedding the statement is false
already for j=1 (three lines in a plane are dependent).

`[D]` The near-zeros at d=16 are symmetric under a reflection composed
with a Galois involution. On such configurations Phi_j lies in a subspace
of half the dimension, so the count there is d/2 equations in about d/2
unknowns: not overdetermined. That is the locus a proof must treat
separately, and it is where the arithmetic (rational, not real, weights)
has to enter.

`[C, target]` Prove non-proportionality of Phi_j(S) and Phi_{j-1}(S) for S
off the real line, by induction on the support, using the torus action to
normalise. The statement is scale-free, has no pair hypothesis and no
valuation in it. It is not proved here for any j between 3 and n-3.

**The general conjecture and the prize remain unproved.**

## 21. Classical devices, adapted

Charge: take the oldest tricks and extend them to this problem. Three adapt
to exact, general statements. Harness
`experiments/binary_carry_classical_audit.py` (one second; run from
`experiments/`). None of them closes the conjecture.

### Euclid's algorithm on the even and odd parts

Write E_T(z)=a(z^2)+z b(z^2). Euclid's algorithm on the pair (a, zb) is the
Routh scheme, and its pivots are ratios of the Hurwitz determinants
Delta_k = det(e_{2c-r})_{1<=r,c<=k}, with e_0=1.

`[P, classical]` By the dual Jacobi-Trudi formula Delta_k is the Schur
function of the staircase (k, k-1, ..., 1), and the top one is Orlando's
formula:

    Delta_{n-1}(e_0,...,e_n) = +- prod_{i<k} (x_i + x_k).

So pair-freeness is itself the nonvanishing of one polynomial in the
records. (Section 19's Jacobian of the fold is the same quantity.)

`[P]` **Exact depth, unconditionally.** For pair-free T,
v(x_i+x_k) = 2^v_2(t_i-t_k), because 1+zeta^a = 1-zeta^(a+d) and
v_2(a+d)=v_2(a) when a is not a multiple of d. Therefore

    v(Delta_{n-1}(e)) = D(T) := sum_{i<k} 2^v_2(t_i - t_k),

the same number as the Vandermonde depth of section 9. This holds without
assuming any record is nonzero.

`[P]` **A carry bound that does not presuppose nonvanishing** (the item
section 6 asked for). Expand the determinant: at least one permutation term
prod_r e_{2 pi(r) - r} has valuation <= D(T). The records cannot all be
deep at once; their depths are tied to the 2-adic spread of T. At the
complete section of N=8 the terms have depths 8, 6, 6 against D=8, so the
bound is attained and the two shallower terms cancel to leading order.
`[D]` For a single record this is weak: section 13's depth 3d is far
below D there. It is a joint constraint on a product of n-1 records.

`[D]` **The conjecture as one implication between Schur functions.**
Records are column Schur functions, e_j = s_(1^j). So section 1 reads:

    on n-tuples of 2-power roots of unity,
    s_staircase(x) != 0   implies   s_(1^j)(x) != 0   for every j.

Because the functions on mu_N^n form a reduced finite ring, this is
equivalent to an ideal membership over Q:

    prod_{i<k}(x_i+x_k) = e_j(x) Q_j(x) + sum_i (x_i^N - 1) R_i(x).

A general parametric proof in this language is a closed form for Q_j. For
n=2, j=1 it is Q=1 with no torsion term. For n=3 the identity
prod(x_i+x_k) = e_1 e_2 - e_3 shows the torsion term is essential: the
equilateral triangle has e_1=0 and no antipodal pair.

### Parity descent (the argument for the square root of two)

`[P]` **The lowest 2-adic layer decides.** Take integer weights w_v on the
lines of section 20. Let alpha be the j-th smallest 2-adic valuation among
them, U the lines strictly below it, G the lines at it, j'=j-|U|, and
c = sum_U v_2(w_v) + j' alpha. Every term of Phi_j(w) has 2-adic valuation
>= c, with equality exactly on U together with a j'-subset of G, so

    Phi_j(w) / 2^c = zeta^(sum U) e_{j'}(G) modulo 2,

where e_{j'}(G) is the record of G as a SET. If binom(|G|, j') is odd
then v(Phi_j(w)) = c d exactly. In particular weights with pairwise
distinct 2-adic valuations never vanish.

`[D]` So equal-valuation weights, and among them the +-1 weights of the
original conjecture, are the 2-adically hardest case of weighted
nonvanishing: every other valuation profile reduces to a smaller set
problem by one step of descent. This is Lucas's digit in weighted form.

### False position and the lever

`[P, restated]` Phi_j is affine in each weight, so one line is solved by
false position: the unique weight that kills it is
-Phi_j(S)/(zeta^v Phi_{j-1}(S)), which must be rational. A Galois
automorphism that fixes every line and moves the weight of exactly one
line gives two zeros on an affine line, hence a zero of smaller support.
The only such automorphism is zeta -> -zeta, which flips the odd lines;
this recovers O026 section 80's floor on the odd half and nothing more.
Archimedes' lever is the deletion identity of section 3: e_j(T) is the
balance point of e_j(T minus x) and x e_{j-1}(T minus x) with arms n-j
and j. Neither device adds a constraint beyond sections 3 and 20.

`[T]` Orlando's identity on 600 random root sets over F_97 and F_193; the
depth identity and the term bound on all 3,472 pair-free sets of size <= 5
at N=16, in exact arithmetic; the parity layer on 7,397 weighted records at
d=8 with the predicted valuation.

**The general conjecture and the prize remain unproved.**

## 22. Following Euclid: the cofactor does not exist in closed form; what does

Harness `experiments/binary_carry_routh_audit.py` (five seconds; run from
`experiments/`).

### The cofactor route closes negatively

`[P]` Section 21 asked for Q_j with staircase = e_j Q_j modulo torsion.
No integral Q_j exists, at any conductor where a record has an odd prime
factor. The staircase prod(x_i+x_k) is a unit times a power of 1-zeta,
because each 1+zeta^a is. A record is not: section 15's witness is a
pair-free set at N=16 with a prime above 97 dividing e_6. So
Q_j = staircase/e_j has odd primes in its denominator, and those primes
change with T. `[D]` An identity with a uniform closed-form cofactor is
therefore not to be expected. The implication "staircase nonzero implies
columns nonzero" is true or false for arithmetic reasons that an identity
over Q[x] cannot carry. This route is closed.

### What Euclid's algorithm does show

`[T]`, `[C]` **Routh regularity.** For every pair-free T at N=16 with
|T| <= 5, every Hurwitz leading minor Delta_k, 1 <= k < |T|, is nonzero
(11,536 minors, exact). A scratch run of the same code gives the same at
|T| = 6 (20,496 minors in all). So in range Euclid's algorithm on the even
and odd parts of E_T runs its full length with no zero pivot, i.e. every
staircase Schur function of T is nonzero, not only the top one. Conjecture:
this holds for every pair-free T. Like section 1 it is a nonvanishing
statement; unlike section 1 its last member is a theorem (Orlando).

### A tempting generalisation, refuted

Columns and staircases are both partitions with consecutive parts differing
by at most 1 (the 2-restricted partitions). In the Fourier matrix this is:
rows T, columns B with all gaps in {1,2}.

`[X]` "Every Fourier minor with pair-free rows and column gaps <= 2 is
nonzero": false. `[T]` It holds for |T| <= 5 at N=16 (39,648 minors), and
at |T| = 6 the column set (0,1,3,5,7,8) gives exactly 64 zeros. That
column set contains the antipodal pair {0,8}.

`[D]` The Fourier matrix is symmetric, so rows and columns must be treated
alike: pair-freeness is needed on BOTH sides. Section 1's columns
[0,n] minus one point are pair-free on the column side except at the
complete section, where the answer is known. The symmetric reading of the
conjecture is: e_j(T) is, up to Vandermonde factors, the Schur function
of the partition of T evaluated on an arc with one hole. The transposed
statement is the same statement; it gives no new constraint.

### The separation of signs from support

`[P, classical]` log(E_T(z)/E_T(-z)) = 2 sum_{k odd} p_k z^k / k, and for
odd k the power sum p_k is the Galois conjugate sigma_k(e_1(T)). With
alpha = e_1(T), whose coordinates in the power basis are exactly the signs,
and W_V(w) = prod_{v in V} (1 - zeta^(2v) w) depending only on the
occupied classes,

    E_T(z) = sqrt(W_V(z^2)) . F_alpha(z),
    F_alpha(z) = exp( sum_{k odd} sigma_k(alpha) z^k / k ).

F is a homomorphism: F_{alpha+beta} = F_alpha F_beta, F_alpha(z)F_alpha(-z)=1,
and F_alpha(zeta^r z) = F_{zeta^r alpha}(z). The signs enter the records
only through e_1(T) and its conjugates. E_T(z)/E_T(-z) = F_alpha^2 is the
generating function of Schur's Q-functions, the ring of symmetric functions
in which an antipodal pair cancels: f(t,-t,x_3,...) = f(x_3,...). That
cancellation law is the layer expansion of section 19 in symmetric-function
language, and the Hall-Littlewood parameter t=-1 is where the factors
x_i+x_k of Orlando's formula come from.

`[D]` So the hypothesis (pair-free), the invariant (the staircase), and
the sign data (e_1 and its conjugates) all live in the Q-function ring;
the records do not, because sqrt(W_V) involves the even power sums. A
proof in this language must cross from the Q-function ring to the full
ring of symmetric functions through the single factor sqrt(W_V). That is
the precise form of the remaining step. It is not done.

**The general conjecture and the prize remain unproved.**

## 23. The lattice form: multiplicities, powers, and one homomorphism

Harness `experiments/binary_carry_multiset_audit.py` (fifteen seconds; run
from `experiments/`).

`[audit]` Correction of emphasis for section 22: the separation
E_T = sqrt(W_V) F_alpha is Newton's series log E = sum (-1)^(r-1) p_r z^r/r
grouped by the 2-adic valuation of r; the factor F_alpha is the group
v_2(r)=0. It is exact and classical, not a new identity. What it suggests
is the following enlargement, which is new to this note.

### Statement

For a nonzero alpha = sum_v m_v zeta^v in Z[zeta], with integer m_v of
either sign, put

    E_alpha(z) = prod_v (1 + sgn(m_v) zeta^v z)^|m_v|.

The roots form a MULTISET of N-th roots of unity with no antipodal pair,
of size |alpha|_1 = sum |m_v|. Pair-free sets are the lattice points with
all m_v in {-1,0,1}, where alpha = e_1(T).

`[P]` alpha -> B_alpha := E_alpha(z)/E_alpha(-z) is an injective group
homomorphism from (Z[zeta],+) to rational functions:

    B_{alpha+beta} = B_alpha B_beta,    B_{m alpha} = B_alpha^m,
    B_{zeta alpha}(z) = B_alpha(zeta z),  B_{sigma alpha} = sigma(B_alpha),

and E_alpha is the numerator of B_alpha in lowest terms. An antipodal pair
is exactly a cancellation alpha + (-alpha) = 0. In the language of section
21, B_alpha is the Einstein sum of the velocities sgn(m_v) zeta^v z under
y (+) y' = (y+y')/(1+yy').

`[C]` **Lattice nonvanishing (LN).** For every nonzero alpha in Z[zeta],
E_alpha has no zero coefficient. Section 1 is the case of coordinates in
{-1,0,1}. In particular LN asserts that every power E_T^m of a pair-free
record polynomial has full support.

### What is proved

`[P]` LN holds whenever some odd dilation of the support lies in an open
half-plane: the argument of section 10 uses only the convex hull of the
roots, so multiplicities are free. All 80 nonempty pair-free supports at
N=8 satisfy this, so **LN is a theorem for N <= 8**, and at N=16 for the
5,216 supports of section 10's table with arbitrary multiplicities.

`[P]` LN holds at index 2 for every alpha and every conductor: a zero is
alpha^2 = sum |m_v| zeta^(2v); the mean of |alpha|^2 is sum m_v^2, the right
side has modulus at most sum |m_v| <= sum m_v^2, and equality throughout
forces a single root. (The safety(2) argument again.)

`[P]` **Powers are a polynomial in the exponent.** For fixed T and j,
p_j(m) := [z^j] E_T(z)^m is a polynomial in m of degree j with leading
coefficient e_1(T)^j/j!, of binomial type: sum_j p_j(m) z^j = exp(m log E_T).
It vanishes at the integers 0 <= m < j/|T| because E_T^m has degree
m|T| < j. LN for powers says p_j has no other non-negative integer root.

### Evidence

`[T]` No zero coefficient at any of the 14,641 lattice points with
|m_v| <= 5 at d=4 (covered by the theorem above), nor at any of the
390,625 lattice points with |m_v| <= 2 at d=8. No zero coefficient in
E_T^m for every pair-free T at N=16 with |T| <= 4 and m <= 6 (10,176
polynomials), nor for the five-point set {6,8,9,10,15} of section 10,
which lies in no open half-plane, up to m=12.

### Why this is the right enlargement, and its fence

`[D]` Sections 20 and 23 enlarge the conjecture in two independent
directions: real weights on the lines (a torus), and integer
multiplicities on the lines (a lattice). In both, pair-freeness stops
being a hypothesis and becomes the shape of the index set, and in both
the low rung is proved by the same mean-square argument. The lattice form
has what the set form lacked: an addition law. A proof by descent can now
move in Z[zeta] itself (subtract a root of unity, halve, apply Galois)
instead of among subsets.

`[D]` Fence. The addition law is for B_alpha, not for E_alpha: numerators
multiply only when no cancellation occurs, and "has full support" is not
preserved by products in general. Nothing here shows that LN at alpha and
beta implies LN at alpha+beta. That implication, in any usable form, is
the missing lemma. LN is strictly stronger than section 1 and could be
false at conductors or multiplicities beyond the tests.

**The general conjecture and the prize remain unproved.**

## 24. Continuing Chebotarev's theorem to 2-power order: what the smooth domain and the split prime each contribute

Charge: the smooth domain and the split prime should let a traditional
theorem be continued so that it gives the structural part. The theorem is
Chebotarev's: at prime order every minor of the Fourier matrix is nonzero.
Harness `experiments/binary_carry_chebotarev_audit.py` (two seconds; run
from `experiments/`).

`[audit]` Prior art. This lineage is where the campaign already stands:
the compatibility-matrix note, section 18, states the missing lemma as a
window uncertainty principle, with a characteristic-0 structural half
(WUP-0, "a Chebotarev theorem for 2-power order with an explicit
exception set") and an arithmetic half (WUP-p), and names Meshulam's
inequality as the benchmark. Section 1 of the present note is the simplest
instance of WUP-0: rows pair-free, columns an interval with one hole.
Nothing below proves WUP-0. The items are what the two hypotheses supply
exactly.

Write M(T,B) = det(zeta^(t b)) for rows T and columns B in Z/N, N=2^m.

### What Chebotarev's proof becomes

`[P]` The classical proof reduces modulo 1-zeta, where every root of unity
becomes 1, and counts the multiplicity of the root 1 of a polynomial with
|B| terms. At 2-power order this reduction forgets T entirely and returns
Lucas's digit. The smooth domain offers a second reduction: modulo 2, where
R/2R = F_2[C_d] and a pair-free T remains a SET (section 22's remark that
pair-free means distinct modulo 2). There the argument becomes: M(T,B)=0
implies a nonzero element of F_2[C_d][X] supported on B, with a unit
coefficient, divisible by prod_{t in T}(X - g^t). In coordinates this is a
subset of B x Z/d meeting every line r + t b = s, t in T, in an even number
of points: a discrete X-ray statement modulo 2. For an interval B no such
set exists, because the divisor is monic of degree |B|. For an interval
with one hole it exists exactly when the record is even. So the continued
proof is the mod-2 certificate of sections 5-8 and stops at the same
wall: it decides the first d digits, and section 13 needs more.

### What the smooth domain contributes exactly

`[P]` **Two-by-two law.** M({t,t'},{b,b'}) = 0 if and only if
v_2(t-t') + v_2(b-b') >= m.

`[P, Poisson; cf. compatibility note 17-18.3]` **Fold identity.** If the
columns are pair-closed, B = B' + {0, N/2}, then M(T,B) = 0 unless T has
as many even as odd elements, and otherwise

    M_N(T,B) = (unit) 2^(n/2) M_{N/2}(T_even/2, B') M_{N/2}((T_odd-1)/2, B').

The same holds with rows and columns exchanged, since the matrix is
symmetric.

`[T]` **The hypothesis has to be two-sided.** With rows and columns
normalised to contain 0: at N=8 there are 5, 45, 149 vanishing minors of
sizes 2, 3, 4, and none has both sides pair-free. At N=16 size 2 there are
17, of which 4 have both sides pair-free, all given by the two-by-two law
(for example rows {0,4}, columns {0,4}). At N=16 size 3 there are 945,
none with both sides pair-free; a scratch run at size 4 gives 18,977 of
207,025, again none. `[D]` So pair-freeness of the rows alone is the wrong
hypothesis for a 2-power Chebotarev theorem (section 22 found the same
from the column side), and pair-freeness of both sides is not sufficient
either once a block with v_2(t-t') + v_2(b-b') >= m fits inside. The
exception set is a joint 2-adic condition on rows and columns.

### What the split prime contributes exactly

`[P]` **The 2-part principle.** A minor that is a unit times a power of
1-zeta is nonzero in every field of odd characteristic containing zeta,
in particular at every split prime; and its vanishing or not is then
decided by the tower alone. A minor with an odd prime of degree one in its
norm vanishes at some split prime. So "the structural part at the split
prime" has an exact meaning: it is the set of minors whose norm is a power
of 2, together with those that vanish identically.

`[P]` Vandermonde minors (either side an arithmetic progression) are of
this kind, and the fold identity preserves the property. So every minor
that the fold identity reduces to Vandermonde minors is decided over the
split field by 2-adic combinatorics, with no arithmetic input. This is the
Reed-Solomon/BCH bound continued down the subgroup tower.

`[T]` The class is large. Nonzero minors whose norm is a power of 2:
all 44 of size 2, 360 of 396 of size 3 and all 1,076 of size 4 at N=8;
all 208 of size 2 and 6,768 of 10,080 of size 3 at N=16. The fold identity
is checked on all 12,740 minors of size 4 at N=16 with pair-closed columns.

`[D]` Reading. The structural part is not empty and not small: at these
conductors most minors are decided by the tower. What is left, the 36
minors at N=8 and 3,312 at N=16 of size 3 with an odd prime in the norm,
is the arithmetic part: where that odd prime has degree one the minor
vanishes at a split prime, and no argument over the tower can prevent it
(section 15's F_97 zero is one). The records
of section 1 lie in the arithmetic part from N=16 on.

`[C, target]` Characterise the minors whose norm is a power of 2 by the
2-adic trees of T and B. The fold identity and Vandermonde give a
sufficient recursive class; size 3 shows it is not all of them, since an
odd-sized minor cannot be pair-closed. A complete characterisation would
be the structural half of a 2-power Chebotarev theorem at the split prime,
stated without reference to characteristic 0.

**WUP-0, the general conjecture and the prize remain unproved.**

## 25. Directions that would give the structural half

Target (section 24): decide, from the 2-adic trees of T and B alone, when
the Fourier minor M(T,B) is (a) zero in characteristic 0, (b) a unit times
a power of 1-zeta, hence nonzero at every split prime. (a) is WUP-0; (b)
is its split-prime form. Each direction below states what it would give,
the first step, the test, and what would kill it. Harness for the facts
quoted: `experiments/binary_carry_routing_audit.py` (under a second; run
from `experiments/`).

### The tool all directions share: route the minor through the butterfly

`[P]` The smooth domain is the domain on which the Fourier matrix factors
into butterfly stages. One stage, on the row side: group T by class modulo
d=N/2 into pairs and singles, split B by parity into B_e, B_o. A pair feeds
both halves; a single chooses one. By Cauchy-Binet,

    M_N(T,B) = sum over choices c of
               (unit) 2^(#pairs) M_d(U_e(c), B_e/2) M_d(U_o(c), (B_o-1)/2),

where U_e(c), U_o(c) are the pair classes together with the singles sent to
the even, respectively odd, half, and the choices are those with
|U_e| = |B_e|. The fold identity of section 24 is the case of no singles;
O026 section 80's split is the case of no pairs. Recursing gives a sum over
ROUTINGS of T through the tower. Every term is a unit times a power of
1-zeta. A routing is live if all its factors are recursively nonzero by the
same rule. The same expansion exists on the column side, and at either end
of the tower.

`[P]` No live routing implies M=0. Exactly one live routing implies M is a
unit times a power of 1-zeta (induction on N; the base is N=1).

`[P]` **Rank-one blocks.** For every r, zeta^(tb) = X[t, b mod 2^r] .
Y[t mod 2^(m-r), b], so the block of rows in one class modulo 2^(m-r) and
columns in one class modulo 2^r has rank one (the two-by-two law is the
smallest case). Hence a necessary condition for M != 0: every class of T
modulo 2^(m-r) has at most #(B mod 2^r) elements, and every class of B
modulo 2^r has at most #(T mod 2^(m-r)) elements, for every r.

`[T]` Reach so far. Zeros: at N=8 sizes 2, 3 and N=16 sizes 2, 3, every
zero has no live routing (5, 45, 17, 945), and "no live routing" coincides
there with failure of the class-size condition. At N=8 size 4, 117 of 149
zeros have no live routing; the other 32 have four live routings that
cancel. Monomial minors: a unique live routing accounts for 12 of 44, 108
of 360, 532 of 1,076 at N=8 and 864 of 6,768 at N=16 size 3; every one of
them has 2-power norm, as proved.

### Direction 1: a Hall theorem for the two trees (gives (a) up to cancellation)

Claim to prove: "no live routing" is equivalent to an explicit deficiency
condition on the pair (tree of T, tree of B), of which the class-size
condition is the first level. This is a max-flow statement: each level r
is a network with row classes, column classes and unit-capacity rank-one
blocks between them; liveness is feasibility at every level
simultaneously. First step: prove the equivalence of "no live routing"
with the class-size condition at sizes <= 3 (it holds in range), then find
the second-level condition at size 4. Test: the census at N=16 size 4
(18,977 zeros) and N=32 sizes <= 4. Kill: a pair (T,B) with every level
feasible, no live routing, and no finer flow obstruction.

### Direction 2: cancellation is a symmetry (gives the rest of (a))

Claim: in characteristic 0, live routings cancel only in orbits of an
explicit involution on routings, generated by exchanging the two members
of a pair on one side against a pair on the other. Evidence: the only
cancelling zeros in range are the 32 at N=8 size 4, each with exactly four
live routings, and each has a pair in T and a pair in B. First step:
write the four terms of T=(0,1,2,5), B=(0,1,3,4) and exhibit the pairing.
Test: every zero with live routings at N=16 size 4 and N=32 has both a row
pair and a column pair at some level, and its routings split into
cancelling orbits. Kill: a zero whose live routings do not pair off; that
would be a genuinely arithmetic zero in characteristic 0 and WUP-0 would
need a different exception set.

`[D]` Section 1 is the corner of this claim with no pairs on the row side
and none on the column side below the complete section: there the claim
reads "live routings never cancel", which is the conjecture itself. So
Direction 2 does not prove section 1; it reduces WUP-0 to section 1's
kind of statement plus an explicit symmetric part.

### Direction 3: when a sum of routings is still a monomial (gives (b))

Unique routing is sufficient for (b) and far from necessary (864 of 6,768
at N=16). Two mechanisms extend it.
(i) Order of expansion. Rows or columns may be expanded at each level, from
either end of the tower. Claim: M has 2-power norm if SOME order gives a
unique live routing. First step: implement the four one-stage expansions
and take the minimum routing count over orders; measure against 6,768.
(ii) Binomial closure. If two routing terms have ratio a root of unity w
other than -1, their sum is again a unit times a power of 1-zeta, because
1+w is; if the ratio is -1 they cancel. Claim: the routing sums with 2-power norm are
exactly those that collapse, by this rule applied recursively, to one
term. Test for both: explain all 360 and 1,076 at N=8, then the 6,768.
Kill: a minor with 2-power norm whose routing sum does not collapse; then
(b) is not a tree statement and needs the unit group.

### Direction 4: the Galois form of (b) (an independent check on Direction 3)

M has 2-power norm exactly when the ideal (M) is fixed by the Galois group
and M is divisible by no odd rational prime. Since sigma_u M(T,B) =
M(uT,B) = M(T,uB), the first condition says M(uT,B)/M(T,B) is a unit for
every odd u. Claim: for the minors of (b) this unit is cyclotomic and is
produced by row and column operations over Z[zeta] that carry the pair
(uT,B) to (T,B). First step: verify on the census that every minor with
2-power norm is a root of unity times a product of factors 1-zeta^a, by
exact division. Kill: a minor with 2-power norm whose unit part is not
cyclotomic; at these conductors the unit group is cyclotomic up to small
index, so a failure would first appear at N >= 64.

### Direction 5: the census that decides between them

All four claims are decidable by exact arithmetic one conductor higher.
Compute, at N=32 for sizes <= 5 and N=64 for sizes <= 3: the minor, its
norm, the live routing count under each expansion order, and the
class-size profile. The norm is bounded by n^(nd/2) (Hadamard at each
embedding), so "2-power norm" can also be decided by reduction at the
split primes below that bound, which is the form in which the statement
is used at the named prime. This is hours, not minutes; it belongs in the
background with a log, with the committed harness asserting its totals.

### What these directions do not give

`[D]` They give the structural half only: which minors are decided by the
tower. The records of section 1 have many live routings and odd primes in
their norms from N=16 on. Their nonvanishing in characteristic 0 is the
"no cancellation without symmetry" corner of Direction 2, and their
behaviour at the named prime is WUP-p. Neither is reached by a tree
argument; sections 18, 20 and 23 are the available handles on the first.

**WUP-0, the general conjecture and the prize remain unproved.**

## 26. Harmonic analysis, interpolation, and a quadratic Galois descent

Continuation, 2026-11-13. This is an exploratory appendix, not a banked
numbered campaign result. The identities below are mathematical derivations,
not Lean proofs. Harness: `experiments/binary_carry_galois_tower_audit.py`
(stdlib only; about one second from the repository root).

### Harmonic and representation-theoretic targets

`[P, reformulation]` Let c_j(r) count j-subsets of T with sum r modulo
N=2d. In the integral group ring,

    C_j(X) = [u^j] product_{t in T}(1+u X^t),    X^N=1.

Since Phi_N(X)=X^d+1, the following are equivalent:

    e_j(T)=0;
    c_j(r)=c_j(r+d) for every 0<=r<d;
    (1-X^d) C_j(X)=0 in Z[X]/(X^N-1).

Thus the object to preserve through the tower is the antisymmetric
subset-sum distribution, not merely its support or the number of routings.
Writing b_r=c_j(r)-c_j(r+d), character orthogonality gives

    (1/d) sum_{a odd mod N} |e_j(zeta^(aT))|^2 = sum_{r<d} b_r^2.

Indeed the average of zeta^(a(r-s)) over odd a is zero for distinct
r,s in [0,d), and one for r=s. This is section 2's energy identity again;
it supplies no positivity beyond the sought nonzero vector b.

`[P, reformulation]` Let chi_t be the complex character of C_N taking a
chosen generator to zeta^t, and V_T be the direct sum of chi_t over T.
The multiplicity of chi_r in the exterior power wedge^j V_T is c_j(r).
Consequently

    e_j(T)=0 iff wedge^j V_T is isomorphic to chi_d tensor wedge^j V_T.

Pair-freeness says that V_T has no two constituents exchanged by chi_d.
The missing representation-theoretic theorem is that its exterior powers
cannot acquire this twist symmetry. This formulation uses both the cyclic
2-power group and the exterior-power constraint; arbitrary representations
can certainly have that symmetry.

### Lagrange interpolation identifies the same missing theorem

`[P]` Put n=|T| and P(X)=product_{t in T}(X-zeta^t). For 0<=j<=n,
the coefficient of X^(n-j) in P is (-1)^j e_j(T). A singular Fourier
minor with columns B={0,...,n} minus {n-j} is equivalent to a nonzero
polynomial supported on B vanishing on all n distinct roots. Its degree
is at most n, so it must be a nonzero scalar multiple of P. Equivalently,
the alternant is a nonzero Vandermonde factor times e_j(T), up to the
ordering sign. Interpolation therefore makes the target exact but does
not forbid its missing coefficient. The divided differences in section 9
are another form of the same constraint.

### The useful descent: two independent channels at each field step

`[P]` Assume N>=4, put eta=zeta^2, K=Q(zeta), L=Q(eta), and split the
exponents by parity:

    A={t/2 : t in T even},
    C={(t-1)/2 : t in T odd}.

Both A and C are pair-free sets modulo N/2: a difference N/4 downstairs
would give a difference N/2 upstairs. Write a=|A|, c=|C|, and

    a_l=e_l(eta^A),    c_k=e_k(eta^C),

with out-of-range coefficients zero. The extension K/L is quadratic,
with involution tau(zeta)=-zeta. Direct coefficient extraction yields

    e_j(T)=U_j + zeta V_j,
    U_j=sum_{k even} eta^(k/2) a_{j-k} c_k,
    V_j=sum_{k odd}  eta^((k-1)/2) a_{j-k} c_k.

Therefore

    e_j(T)=0 iff U_j=0 AND V_j=0.

Proof: 1,zeta are linearly independent over L; equivalently apply tau
and add/subtract. This is stronger bookkeeping than one sum of routing
terms: cancellation must occur separately in both field channels.
It still does not prove that either channel survives.

`[P]` This decomposition also splits energy without a cross term. Express
U_j and V_j in the power basis 1,eta,...,eta^(d/2-1). Their integer
coordinates are respectively the even and odd coordinates of e_j(T) in
the zeta basis. Consequently

    energy_K(e_j(T)) = energy_L(U_j) + energy_L(V_j),

where energy is the mean squared magnitude over embeddings, equivalently
the squared Euclidean norm of these integer coordinate vectors. Neither
summand has a known uniform positive lower bound in the general case.

### A rigorous reduction: a minimal counterexample needs both parity classes large

`[P]` Suppose the conjecture is true at all smaller conductors. If either
parity class of T has size at most two, every coefficient of T is nonzero.

Proof. Translation of T by 1 exchanges the parity classes and multiplies
e_j by zeta^j, preserving nonvanishing. Thus assume c<=2.
If c=0, the assertion is the lower-conductor assertion for A.
If c=1 or 2, the odd channel has exactly one possible term:

    V_j=a_{j-1} c_1,    1<=j<=a+1.

The first factor is nonzero by the lower-conductor hypothesis. The second
is nonzero: for c=1 it is a root of unity; for c=2, a sum of two roots
vanishes only when they are antipodal, excluded by pair-freeness of C.
For c=1 this covers every nonconstant coefficient. For c=2 it covers
all except the top coefficient j=a+2, which is a product of roots and
hence nonzero. The constant coefficient is one.

`[D]` Thus a hypothetical counterexample at the smallest conductor must
have at least three even and three odd exponents. This is a necessary
condition, not a classification or a proof that such a counterexample
exists. The argument is a structural reduction rather than a claim of
novelty relative to the campaign's existing low-size certificates.

`[P, low-index check]` The same descent proves nonvanishing at j=2 without
assuming the general conjecture. If both parity classes are nonempty,

    V_2=a_1 c_1 != 0.

For any nonempty pair-free set at a dyadic conductor, e_1 is nonzero:
its power-basis coefficients are 0,+1,-1 with at least one nonzero entry.
If one class is empty, translate if necessary and descend in conductor.
The conductor decreases strictly until a mixed split is reached; a
pair-free set of size at least two cannot persist down to conductor 2.
This recovers the already known safety(2), not a new open-item closure.

### The first unresolved simultaneous equations

`[P]` With c=3 and j=3 the two channels are

    U_3=a_3 + eta a_1 c_2,
    V_3=a_2 c_1 + eta c_3.

Even assuming every lower-conductor coefficient is nonzero, that does
not preclude either two-term cancellation, or their simultaneous
occurrence. The lower coefficients are coupled because each family
comes from one pair-free set. A closing argument must use that coupling.
For general c,j there are more terms in both channels.

`[C, precise remaining target]` Prove that U_j and V_j cannot vanish
simultaneously for pair-free A,C and 0<=j<=a+c. A useful inductive lemma
must derive this from strictly smaller-conductor information stronger
than nonvanishing alone (for example a proved restriction on the ratios
occurring in the displayed equations). Merely naming the equations a
Galois obstruction, or asserting positivity of their energies, is circular.

### What this says about Direction 2

`[P, limitation]` A fully expanded butterfly routing has weight a signed
power of 2 times a root of unity. Splitting the integer weight into copies
and absorbing signs into exponents produces a sum of N-th roots. If that
sum is zero, its contributions pair antipodally by Phi_N=X^d+1. Such a
pairing exists for every zero, regardless of its origin. It need not pair
whole routings of equal weight or arise from local exchanges of input
row/column pairs. Thus an abstract cancelling involution is insufficient;
Direction 2 needs a geometric restriction on which pairings are possible.

`[D, clarification to section 25]` Absence of pairs at the original level
does not mean absence at every descendant level. For example {0,2} is
pair-free modulo 8 but antipodal after reduction modulo 4. The parity
split above, which halves exponents after separating parity classes,
DOES preserve pair-freeness within each child; it is different from this
plain reduction. Any routing-symmetry proof must specify which operation
and which level its forbidden pair belongs to.

`[T]` The harness checks all pair-free sets at N=4,8,16 (including the
empty set), every coefficient: 41,871 exact channel and energy splits,
including 9,682 single-term odd-channel certificates. Arithmetic is in
Z[zeta] using integer vectors, with no numerical tolerances. These are
finite regression checks of the formulas, not evidence of an induction
step beyond the sparse-parity case proved above.

Place fence: characteristic zero / the ramified 2-power tower. No claim
here controls reduction at a named split prime or the full all-line census.

**The general non-lacunarity conjecture, WUP-0, WUP-p, and the prize remain
unproved. The concrete progress is a two-channel descent and its exclusion
of parity classes of size at most two in a minimal-conductor counterexample.**

## 27. Eliminating a cubic branch: the correlation defect and a ternary quotient

Continuation, 2026-11-13. The objective is to constrain simultaneous
cancellation in section 26, rather than rename it. The following reduction
is proved algebraically; novelty relative to the full campaign is unverified.
It does not close the conjecture. Harness:
`experiments/binary_carry_cubic_branch_audit.py` (stdlib, a few seconds).

### Eliminate the three roots before estimating anything

Use section 26's notation, with lower conductor M=N/2>=4 and |C|=3.
Write a_l=e_l(eta^A), c_k=e_k(eta^C), with zero outside their degrees.
For unit-modulus roots, c_2=c_3 conjugate(c_1), and c_3 conjugate(c_3)=1.
The two channels at every index are

    U_j=a_j + eta c_2 a_{j-2},
    V_j=c_1 a_{j-1} + eta c_3 a_{j-3}.

`[P]` Define the correlation defect of A alone by

    D_j(A)=a_j conjugate(a_{j-1}) - a_{j-2} conjugate(a_{j-3}).

There is an exact elimination identity

    D_j(A)=U_j conjugate(a_{j-1})
           - eta c_3 a_{j-2} conjugate(V_j).

Proof: expand the right side, cancel the terms using
c_2=c_3 conjugate(c_1), and use |c_3|^2=1. Thus a zero upstairs forces
D_j(A)=0, independently of the choice of the three roots in C. This is
an obstruction on the large branch alone, rather than a test over all C.

### The central obstruction survives this elimination identically

`[P]` If a=|A|=2j-3, then D_j(A)=0 for EVERY unit-circle root set A.
Indeed complement duality gives

    a_j=a_a conjugate(a_{j-3}),
    a_{j-1}=a_a conjugate(a_{j-2}),    |a_a|=1.

Substitution makes the two products in D_j equal. This is precisely the
middle coefficient upstairs, since |T|=a+3=2j. Consequently no proof
based solely on nonvanishing of this defect can settle the middle case.

`[C]` A possible noncentral lemma is D_j(A)!=0 for pair-free A whenever
3<=j<=a and a!=2j-3. It is stronger than the needed exclusion for a cubic
branch and is NOT proved here. Even a proof would leave the central case
and all branches with more than three roots.

`[T]` Exact exhaustive checks: at M=8 all 32 noncentral (A,j) instances
have nonzero defect; at M=16 all 18,624 do. Central defects vanish as
proved. `[M]` Seeded samples at M=32 and 64 also give no noncentral zero
(the harness reports the sample counts). Sampling uses exact integer
arithmetic; `[M]` refers to coverage, not numerical approximation.

### The exact arithmetic condition left in the middle

`[P]` Assume a_{j-1}!=0 and put q=a_{j-3}/a_{j-1} in Q(eta).
Define the finite set

    H_3(M) = {eta^r + eta^s + eta^t :
              r,s,t distinct and pair-free modulo M,
              r+s+t odd}.

Then there exists a pair-free three-root branch C with U_j=V_j=0
if and only if

    D_j(A)=0  AND  q belongs to H_3(M).

Here the two parity branches are independent: even roots 2A and odd roots
2C+1 are pair-free together exactly when each child is pair-free.

Proof of necessity. V_j=0 gives q=-eta^(-1)c_1/c_3. If the roots of C
have exponents t_1,t_2,t_3 and S=t_1+t_2+t_3, the three summands of q have
exponents

    y_i = M/2 - 1 + t_i - S modulo M.

Their differences are t_i-t_k, so they remain distinct and pair-free.
Their sum is 3(M/2-1)-2S, which is odd since M>=4 is a power of two.
The defect vanishes by the elimination identity.

Proof of sufficiency. Given q=sum_i eta^(y_i) in H_3(M), solve

    2s = M/2 - 3 - sum_i y_i modulo M.

The right side is even, so there are exactly two solutions modulo M,
differing by M/2. Set c_3=eta^s and x_i=-eta c_3 eta^(y_i).
The x_i are distinct, pair-free, and their product is c_3 by this equation.
They define C, with c_1=-eta c_3 q and eta c_2=-conjugate(q).
Thus V_j=0. Also D_j=0 and a_{j-1}!=0 imply

    a_j=a_{j-2} conjugate(q),

so U_j=0. The two solutions give C and its global antipodal translate.
This proves the equivalence, including reconstruction, not merely a
necessary norm or trace condition.

`[D]` In a minimal-conductor counterexample the lower coefficient
 a_{j-1} is nonzero whenever its index is in range, by minimality. At the
middle, 3<=j<=a and a=2j-3, the entire cubic-branch question is therefore
whether this coefficient quotient lies in H_3(M). No unknown branch C
remains to choose. In power-basis coordinates, membership requires exactly
three nonzero entries, each +1 or -1, with the corresponding root exponents
having odd sum. This is an exact sparsity AND integrality target.

`[C, concrete missing lemma]` For a pair-free A of odd size a>=3,
j=(a+3)/2, with a_{j-1}!=0, prove

    a_{j-3}/a_{j-1} not in H_3(M).

Such a lemma would exclude the middle cubic branch. It is not proved and
is equivalent to this subfamily of the original problem; the benefit is
that it is a statement about ONE lower-conductor set and an explicitly
reconstructible ternary quotient. It is not an assertion that a general
quotient of adjacent coefficients cannot be sparse.

### Why a quick energy argument is not the missing proof

`[X, tested candidate]` The Galois energies of e_j(A) increase toward the
middle: false. At M=16, A={3,4,5,7,14} is pair-free and its coefficient
energies are (1,5,4,4,5,1). Thus monotonicity cannot justify a comparison
of the quotient's numerator and denominator.

`[P, necessary checks only]` Membership q in H_3(M) implies q is integral,
has Galois mean squared magnitude 3, and all conjugate magnitudes are at
most 3. These conditions are weaker than membership. In particular a
bound on the average numerator energy divided by average denominator
energy does not bound the average squared quotient: division occurs
separately in each embedding. No such replacement is used here.

`[T]` The harness checks all 480 pair-free triples at M=8,16: the derived
quotient triples have odd exponent sum and reconstruct exactly C and -C.
It checks the elimination identity on 600 seeded pairs of branches at
M=8,16,32 and the energy counterexample exactly, alongside the defect
censuses above. These tests validate the algebra and finite evidence;
they do not establish either missing lemma.

Place fence: characteristic zero. This narrows the first unsolved branch
of section 26 but gives no bound for the named-prime alignment problem.
**The middle ternary-quotient exclusion, larger branches, WUP-0, WUP-p,
and the prize remain open.**

## 28. Other directions: a Galois certificate, and a split-prime correction

Continuation, 2026-11-13. Harness:
`experiments/binary_carry_galois_ideal_audit.py` (stdlib, seconds).
This audits Directions 1, 3, 4 and 5 rather than assuming their proposed
characterisations. The characteristic-zero nonvanishing problem stays open.

### Direction 4: the ideal criterion is correct, with a nonzero hypothesis

`[P]` Let K=Q(zeta_N), R=Z[zeta_N], N=2^m>=8, and alpha!=0 in R.
Let content(alpha) be the gcd of its integer power-basis coefficients.
Then the following are equivalent:

    (i) |Norm(alpha)| is a power of 2;
    (ii) sigma_-1(alpha)/alpha and sigma_5(alpha)/alpha belong to R,
         and content(alpha) has no odd prime divisor.

Proof. The two automorphisms generate Gal(K/Q): -1 supplies the sign and
5 generates the subgroup congruent to 1 modulo 4. The latter has order
2^(m-2), as follows by induction from v_2(5^(2^k)-1)=k+2.
If sigma(alpha)=q alpha with q integral and sigma of finite order h,
iteration gives product_{i=0}^{h-1} sigma^i(q)=1. Thus q is a unit.
Checking these two integral quotients therefore makes (alpha) Galois
invariant.

For any odd rational prime p, the primes above p are unramified and
permuted transitively by the Galois group. In an invariant ideal their
exponents are equal. A positive exponent would imply (alpha) is contained
in (p), hence p divides every power-basis coefficient. The content
condition excludes this. The only remaining prime ideal is the unique
prime (1-zeta_N) above 2, whose residue field has size 2; the norm is
therefore a power of 2. Conversely a 2-power norm forces the ideal to be
a power of that unique prime, so it is invariant and has no odd content.

`[P, certificate form]` It suffices to supply two integral vectors Q_-,Q_5
and verify

    sigma_-1(alpha)=Q_- alpha,
    sigma_5(alpha)=Q_5 alpha,

together with alpha!=0 and the content condition. Multiplication and
Galois action are exact integer-vector operations. No assertion about the
cyclotomic unit subgroup is needed for this certificate. A proof that the
Q's arise uniformly from the row/column trees would add real structure;
the criterion itself does not construct them from combinatorics.

`[D, boundary]` These identities cannot prove alpha!=0: when alpha=0 they
hold vacuously for arbitrary Q's. Consequently Direction 4 is a test for
the 2-power-norm part AFTER nonvanishing, not a proof of Direction 2.
Also ideal invariance alone is insufficient: alpha=3 has all Galois
quotients equal to 1 but odd norm. The content clause is essential.

### A correction: split-prime safety is weaker than 2-power norm

`[X]` Section 25 Direction 5's assertion that testing only split primes
below the norm bound decides whether the norm is a power of 2 is false.
An odd norm factor need not be a split prime. A norm bound does not change
its residue degree.

`[T]` At N=8 take T=B=(0,1,3). The minor is

    alpha=-2 zeta + 2 zeta^2 + 2 zeta^3,
    Norm(alpha)=144=2^4*3^2.

The prime 3 is not split at conductor 8 (its order modulo 8 is 2).
No split prime divides this norm, so the minor is nonzero at every split
prime although its norm is NOT a power of 2. Its conjugation quotient is

    sigma_-1(alpha)/alpha=(1+2 zeta+2 zeta^3)/3,

which is not integral. Thus the Galois ideal test correctly rejects it
from the 2-power-norm class, while split-prime testing cannot reject it.
At N=16 a second example is T=(0,1,3), B=(0,1,7), with norm
784=2^4*7^2; again 7 has residue degree 2, not 1.

`[X, correction of scope]` Section 24's wording that the 2-power-norm
class gives the exact structural meaning of nonvanishing at all split
primes is too strong if read as an equivalence. It is a sufficient class,
not the whole class of such minors. For a nonzero alpha, the exact
criterion for nonvanishing at every split prime and every corresponding
reduction is that no rational prime p congruent to 1 modulo N divides
Norm(alpha). Odd factors of larger residue degree are invisible there.
The earlier implication from 2-power norm to split-prime safety remains
correct. No correction here supplies a uniform pencil count.

### Direction 1: the next census still supports the first-level condition

`[T]` At N=16 size 4, rows and columns each normalised to contain 0:

    total minors                      207,025
    no live routing                    17,825
    live routings but zero minor        1,152
    nonzero minors                    188,048

At every one of these inputs, a live routing exists if and only if the
class-size inequalities in section 25 hold. Thus there is no new
higher-level flow obstruction in this range; the additional zeros are
cancellation, not failed feasibility. The total zero count is 18,977,
consistent with section 24. This is finite evidence, not a Hall theorem
at arbitrary conductor or size, and does not classify the 1,152 cancellations.

### Direction 3: distinguish sufficiency, necessity, and unit factors

`[P]` A unique live routing in any valid recursive expansion certifies
2-power norm, by the same induction as section 25. Changing expansion
order can enlarge this sufficient class. A completeness claim would
require the CONVERSE: every 2-power-norm minor admits such an order.
That converse is not proved by the stated one-way implication.

`[P]` The binomial merge rule is also sound: two nonzero 2-power-norm
terms with root-of-unity ratio w merge to a 2-power-norm term if w!=-1,
and cancel if w=-1. In this field w has 2-power order. For w=1 the new
factor is 2; otherwise 1+w=1-(-w) has norm a power of 2. This proves the
rule, not completeness of recursive merging.

`[D]` For Direction 4's cyclotomic factor search, distinguish products
with nonnegative exponents from products with integer exponents. Ratios
(1-zeta^a)/(1-zeta) for odd a are units; allowing only division that leaves
an integral remainder does not by itself exhaust all possible expressions
with such unit ratios. The two-generator ideal certificate above avoids
any assumption about completeness of a cyclotomic-unit search. No claim
that a particular conductor is the first possible failure is used here.

### What would advance the structural proof

`[D]` The remaining jobs are distinct. A Hall theorem would settle routing
existence. A restriction on cancellation would settle characteristic-zero
nonvanishing. A construction of the two integral Galois quotients, plus
odd-content control, would certify the 2-power-norm class. Classification
of split-prime-safe minors is broader, as the explicit examples show.
An exhaustive census can test each proposal but cannot replace these
uniform implications.

`[T]` In addition to the size-four census, the harness checks the exact
Galois criterion on all 1,516 nonzero normalised N=8 minors of sizes 2,3,4,
the two nonsplit-prime examples, and alpha=3 as a check on the content
clause. No floating-point arithmetic or numerical factor recognition is used.

**Direction 4 now has an explicit two-generator certificate. Direction 5's
split-prime norm test is retracted. The general structural proof and the
prize remain open.**

## 29. A Lagrange resolvent for a fixed pencil: count values, not locators

Continuation, 2026-11-13. This makes the resolvent proposal precise over the
split field. It is an algebraic certificate framework, NOT a uniform degree
bound or a prize proof. Harness: `experiments/binary_carry_resolvent_audit.py`
(stdlib, seconds). The historical inspiration is Lagrange's treatment of
coincident values of root-functions and the residual equation needed to
separate them: https://fr.wikisource.org/wiki/Page:Joseph_Louis_de_Lagrange_-_%C5%92uvres,_Tome_3.djvu/383.
The following constructions and proofs are supplied here in modern notation.

### The finite locator algebra

Let F=F_p with N=2^m dividing p-1, and D=mu_N in F. Fix a locator degree
s, a coefficient window W, and a pencil Q_u+c Q_w. For a locator
Q_E(X)=product_{x in E}(X-x), |E|=s, define vectors

    a(E)=coeff_W(Q_E Q_u),    b(E)=coeff_W(Q_E Q_w).

More generally the same construction applies to section 17's admissible
(S,g) configurations and their window vectors. Let Omega be precisely the
finite set of configurations under consideration, with any compatibility
restrictions already imposed. Define A=F^Omega, the algebra of functions
on configurations, with coordinatewise operations.

`[P]` For all s-subsets of D there is an explicit presentation

    A = F[z_x : x in D] / (z_x^2-z_x for all x, sum_x z_x-s).

The Boolean relations split the algebra into one copy of F for each
0/1 assignment. Since N<p, the last equation selects exactly s ones,
not other cardinalities congruent to s modulo p. Thus dim_F A=binom(N,s).
Locator coefficients are functions in this algebra, obtained by expanding
product_{x in D}(1-z_x+z_x(X-x)). This presentation retains the selected
roots and the coefficient window; it does not collapse all locators to
one fully folded polynomial.

### Select exactly the rank-one incidences

We count the section 17 convention: b(E)!=0 and a(E)+c b(E)=0. Cases
with a=b=0 are excluded; if another application counts them, they must
be treated separately since they satisfy every challenge.

Index the window coordinates by h=0,...,w-1. In A put

    delta(t)=t^(p-1),
    e_h=delta(b_h) product_{l<h}(1-delta(b_l))
         product_i (1-delta(a_i b_h-a_h b_i)),
    e=sum_h e_h,
    C=sum_h e_h (-a_h b_h^(p-2)).

`[P]` Each e_h is a 0/1-valued idempotent. They are mutually orthogonal:
the nonzero one, if it exists, chooses the FIRST nonzero coordinate of b.
The last product enforces proportionality of a and b. Hence e is exactly
the indicator of the admissible incidences, and on those configurations
C is their unique challenge. Off that set C=0. Fermat's identity justifies
the inverse formula on the selected patch; no inverse of a zero is taken.
The formulas are exact but their high polynomial degrees in p are not
claimed to be an efficient representation.

### The resolvent is a minimal polynomial

`[P]` Work in the selected algebra eA, whose identity element is e.
Let B_P be the set of DISTINCT challenge values attained on e=1. Then

    R_P(Z)=product_{c in B_P}(Z-c)

is the minimal polynomial of multiplication by C on eA. In particular

    deg R_P = |B_P|,
    R_P divides Z^p-Z,
    dim_F span{e,C,C^2,...} = |B_P|.

For an empty selected set use R_P=1 and dimension zero. Proof: evaluation
at each configuration diagonalises multiplication by C. A polynomial
annihilates it precisely when it vanishes at each attained challenge.
Distinct linear factors are coprime, so their product is the minimal
annihilator. The powers span the functions of the challenge value; a
Vandermonde matrix on its distinct values has full rank.

The characteristic polynomial instead is

    product_{c in B_P}(Z-c)^(number of configurations producing c).

Its degree counts configurations, not challenges. The minimal polynomial
removes multiplicities exactly, even when they are divisible by p.

`[P, sufficient certificate]` To prove |B_P|<=B it suffices to construct
r_0,...,r_B in F, not all zero, with the identity

    r_0 e + r_1 C + ... + r_B C^B = 0 in A.

The coefficients may depend on the fixed pencil; the degree bound must
hold uniformly over the intended pencil family. This identity can in
principle be proved in the presented quotient algebra without listing all
configurations. Merely defining R_P, or computing it by enumerating Omega,
is NOT a proof of a useful uniform bound. What is missing is a uniform
construction of a short nonzero recurrence modulo the locator relations.

### How the smooth tower acts on the resolvent

`[P]` Partition D into even and odd exponent cosets D_0,D_1. The locator
algebra decomposes as

    A_{N,s} = product_i (A_{D_0,i} tensor_F A_{D_1,s-i}),

over feasible i. Each factor records the two child locators, and their
product is the original Q_E. Transport a,b,e,C to each factor, retaining
the same fixed pencil and window. If R_i is the selected challenge minimal
polynomial on that factor, then

    R_P = lcm_i R_i.

Proof: configurations split disjointly by i, but their challenge images
can overlap. A polynomial annihilates C globally if and only if it
annihilates C in every factor. The annihilator ideals therefore intersect,
and intersection in F[Z] is generated by the least common multiple.

This is an exact recursion for DISTINCT challenges. Multiplying the R_i
would count duplicates. Repeated subdivision gives the analogous rule
for any finite partition by locator data. Nothing here bounds the degrees
of the R_i or guarantees enough overlap between their root sets; those
are the missing estimates. The transported state need not remain a pencil
of the original simple form after other fold operations.

### Two shortcuts that this formulation rules out

`[X, tested candidate]` Trace moments alone recover the challenge set over
F_p: false. On A=F_p^p let C=0 and e=1. Every trace Tr(C^k), INCLUDING
Tr(e) at k=0, is zero in F_p. Yet the challenge set is {0}, and its minimal
polynomial is Z, not 1. A fibre of size divisible by p disappears from all
trace moments. Likewise the single operation f/gcd(f,f') is not a general
squarefree-part algorithm in characteristic p when f has p-th-power
factors. Use the minimal polynomial or a correct radical computation.

`[P, obstruction to a generic small bound]` Even a one-coordinate window
can yield N distinct challenges. Take s=1, Q_E=X-x, Q_u=X, Q_w=1, W={1}.
Then a=-x, b=1, and the challenge is c=x. Therefore

    R_P(Z)=Z^N-1,    deg R_P=N.

This example is not asserted to be in the prize's constrained pencil
family. It proves that smoothness, splitting, and a short window alone
cannot supply a bound smaller than N in this general framework. A useful
prize bound must use its particular degree/rate/distance restrictions.

### Galois descent and finite-field resolvents are different operations

`[P]` Over the split field, for q|N and omega of order q,

    Pi_r f(X)=(1/q) sum_{l=0}^{q-1} omega^(-rl) f(omega^l X)
             = sum_{k congruent r mod q} f_k X^k.

This follows by a finite geometric sum and extracts coefficient classes
exactly. It does NOT imply that an evaluated sum U+omega V=0 has U=V=0.
For example at p=17 the primitive eighth root omega=2 gives -2+omega=0.
The characteristic-zero quadratic-subfield independence in section 26
is unavailable in one split component.

To retain the Galois action one must instead keep the full algebra

    Z[zeta_N] tensor F_p = product_{a odd mod N} F_p,

with Galois permuting components. A named-prime zero is a zero in one
component, not automatically in all components. The locator-algebra
resolvent above is deliberately defined directly over the chosen field
and component; it makes no illicit conjugation inference there.

`[T]` The harness exhausts all degree-three locators within 60 seeded
small pencils at (p,N)=(17,8),(41,8),(97,16), checks the selectors against
an independent search over all challenges, checks locator splitting,
constructs the distinct-value resolvent, and verifies its power-span rank.
It also verifies the degree-N example and the trace-blindness example.
The split into child challenge sets is checked as a union, equivalent to
the least-common-multiple rule for their squarefree products.

**The new explicit proof target is a uniformly short recurrence for C in
the selected locator algebra, using the prize's actual pencil constraints.
No such degree bound has been proved. WUP-0, WUP-p, and the prize remain open.**

## 30. Hidden variables, symmetric locators, and the binomial base cases

Continuation, 2026-11-13. This records the intervening discussion and
supplies proofs for the locator algebra used below. Harness:
`experiments/binary_carry_symmetric_locator_audit.py` (stdlib, under a second).
These are exact presentations, not a new uniform counting bound.

### A quadratic hidden-variable system

`[P]` Fix 1<=s<N and monic unknown polynomials Q,H of degrees s,N-s.
The coefficient equations

    Q(X)H(X)=X^N-1

are quadratic and describe exactly the s-subsets of mu_N when N|p-1.
Indeed X^N-1 is split and squarefree, so Q chooses s distinct roots and
H is its unique complement. The scheme is reduced: its tangent equation
H deltaQ+Q deltaH=0, with deg(deltaQ)<s, deg(deltaH)<N-s, implies Q divides
deltaQ because gcd(Q,H)=1; hence both variations are zero. The finite
solution scheme therefore consists of binom(N,s) reduced F_p points.

For a fixed pencil, the window functions a_i(Q),b_i(Q) are affine-linear
in the coefficients of Q. On the patch where b_h is the first nonzero
coordinate, introduce an inverse variable t and impose

    a_i(Q)+c b_i(Q)=0 for all i,
    t b_h(Q)=1,    b_l(Q)=0 for l<h.

These equations remain quadratic, independently of p. They replace the
Fermat-power selectors of section 29 without changing the incidences.
Every selected Q determines c,t uniquely, so the patch algebra is again
finite, reduced and split. If J_h is this ideal, then

    J_h intersect F_p[c] = (R_h(c)),

where R_h is the product over distinct challenges on the patch; the full
resolvent is lcm_h R_h. An identity expressing a nonzero low-degree
polynomial in c as a combination of the equations would certify a bound.
Low degree of the INPUT equations does not bound elimination degree sharply.

`[D, literature]` Hiding c and eliminating the other variables is the
hidden-variable resultant strategy; compare Bhayani, Kukelova and Heikkila,
https://arxiv.org/abs/2007.10100. Here the required certificate is an exact
finite-field ideal identity, not a numerical eigenvalue estimate. A raw
resultant may retain multiplicities or extraneous factors; the elimination
ideal or minimal polynomial is the precise object.

### Eliminate H using symmetric functions

Write Q=X^s-e_1 X^(s-1)+...+(-1)^s e_s and define h_k by

    sum_{k>=0} h_k z^k = 1/(1-e_1 z+e_2 z^2-...+(-1)^s e_s z^s).

`[P]` The locator algebra has the presentation

    A_{N,s}=F_p[e_1,...,e_s]/(h_{N-s+1},...,h_{N-1},h_N-1).

Proof. Reverse the factorisation QH=X^N-1. Its left first factor is
1-e_1 z+...+(-1)^s e_s z^s, so the reversed H is
(1-z^N) sum h_k z^k. Requiring degree at most N-s forces the stated s
relations. Conversely define reversed H=sum_{k=0}^{N-s}h_k z^k.
The relations and the recurrence defining the h_k make its product with
the reversed Q exactly 1-z^N. Thus this is elimination of H as a scheme,
not just a necessary condition on point values. It reduces variables at
the cost of increasing equation degrees.

`[D, established connection]` This is the standard Grassmannian quantum
cohomology presentation with quantum parameter q specialised to
(-1)^(s+1), then base-changed to F_p. The usual final relation is
h_N+(-1)^s q. Schur multiplication may therefore be calculated with the
quantum Pieri/Giambelli rules. References: Buch,
https://arxiv.org/abs/math/0106268, and Rietsch's root-of-unity viewpoint,
https://arxiv.org/abs/math/0112022. This is an identification with existing
mathematics, not a newly discovered ring or a claimed positivity theorem
for arbitrary root configurations modulo p.

### An elementary proof of the Schur basis at the split prime

`[P]` A basis of A_{N,s} is given by s_lambda for partitions lambda inside
an s by (N-s) rectangle. This can be proved here without quantum geometry.
Let F=(x^b) have rows x in mu_N and columns 0<=b<N; it is invertible.
The matrix of all s by s minors is the matrix of wedge^s F, also invertible.
Its columns are indexed by exponent subsets B={b_1<...<b_s}, equivalently
by lambda_i=b_{s+1-i}-(s-i). Divide each row by its nonzero Vandermonde
minor with columns {0,...,s-1}. The entries become the Schur evaluations
s_lambda(x_E), by the alternant formula. Row rescaling preserves rank,
so these binom(N,s) functions form a basis of the locator algebra.
This proof works directly in every field containing N distinct roots.

`[D]` This gives a concrete basis for the multiplication and window
operators. Its size is still binom(N,s). To improve the resolvent bound
one must control the challenge-generated subspace AFTER restricting to
the actual pencil incidence; the full Schur basis alone supplies no gain.

### What the two binomial theorems prove

`[P, existing mechanism]` In characteristic zero, reduction modulo
1-zeta sends E_T(z) to (1+z)^|T|, so an odd binomial coefficient
binom(|T|,j) certifies e_j(T)!=0. When the binomial coefficient is even,
this reduction says nothing about subsequent carries. It is the first
digit of sections 4-8, not a closing argument.

`[P]` If the roots form a geometric progression a,a q,...,a q^(n-1),
where q has order L and n<L, the Gaussian binomial formula gives

    e_j=a^j q^(j(j-1)/2)
        product_{r=1}^j (1-q^(n-j+r))/(1-q^r).

All exponents in these factors lie between 1 and n<L, so every factor
is nonzero, including at a split prime preserving the order L. This
certifies each progression block. For unions of blocks the convolution
of their elementary coefficients can still cancel; no assertion that
blockwise nonvanishing survives convolution is made.

`[T]` The harness checks all 788 locators of sizes 1,2,3 at (p,N)=(17,8),
(97,16), including QH, the homogeneous relations and reconstruction of H.
It checks 170 Gaussian coefficient formulas on proper initial arcs and
full rank 56 of the Schur evaluation matrix at N=8,s=3,p=17.

**The algebraic presentations and progression certificates are proved;
the uniform elimination-degree bound and the prize remain open.**

## 31. The butterfly as a path network: every minor is a signed sum over dyadic transversals

Continuation, 2026-11-13. Charge: no subfamilies; one device that treats
every minor of the Fourier matrix at once and uses exactly the two
hypotheses, the smooth domain and the split prime. Harness:
`experiments/binary_carry_kernel_symmetry_audit.py` (stdlib, about two
minutes from the repository root). Scratch census:
`experiments/binary_carry_kernel_symmetry_census.c`. Novelty relative to the
literature is unverified; I found no statement of 31.1 or 31.3 in the
repository (searched for Gale-Ryser, monomial automorphism, stabiliser and
path-system statements).

Notation as in section 24: N=2^m, M(T,B)=det(zeta^(tb)) for s-subsets T, B
of Z/N. Everything marked `[P]` in 31.1-31.3 is an identity in Z[X]/(X^N-1)
or uses only that 1-w is nonzero for a root of unity w != 1 of 2-power order.
It therefore holds verbatim in F_p with zeta replaced by an element of order
N, at every split prime.

### 31.1 The transversal expansion

Call a bijection pi: T -> B **transversal** if

    (t - t') (pi(t) - pi(t')) != 0 modulo N    for all t != t' in T,

equivalently v_2(t-t') + v_2(pi(t)-pi(t')) < m. Write Pi(T,B) for the set
of transversal bijections.

`[P]` **Theorem.**

    M(T,B) = sum over pi in Pi(T,B) of sgn(pi) zeta^(sum_t t pi(t)).

Proof. Leibniz's formula is the same sum over all bijections, so it suffices
to cancel the others. For 0 <= r <= m call the pair
(t mod 2^(m-r), b mod 2^r) the level-r cell of the point (t,b). A bijection
is not transversal exactly when two points of its graph share a cell at some
level. Given such pi, take the smallest such level r, the smallest cell at
that level holding at least two points, and the two smallest rows t < t' in
it; let pi' exchange the images of t and t'. For levels r' <= r the new
point (t, pi(t')) has the cell of the old (t, pi(t)), because pi(t) and
pi(t') agree modulo 2^r. For r' >= r it has the cell of the old
(t', pi(t')), because t and t' agree modulo 2^(m-r). So the occupied cells,
with multiplicity, are the same at every level, the same (r, cell, t, t') is
selected for pi', and pi -> pi' is an involution. It reverses the sign, and
it changes the exponent by (t-t')(pi(t)-pi(t')), a multiple of N. The
non-transversal terms cancel in pairs.

`[D]` What this is. The cells at level r are the states of the butterfly
after r stages (section 25: zeta^(tb) = X[t, b mod 2^r] Y[t mod 2^(m-r), b]),
so the butterfly is a layered network with exactly one path from each row to
each column, of weight zeta^(tb), and the theorem is the
Lindstrom-Gessel-Viennot lemma on it: a minor is the signed sum over
vertex-disjoint path systems. A cell is a box of N points in the N x N grid
of (row, column) pairs; the m+1 levels are the m+1 dyadic tilings of the grid
by such boxes. A transversal bijection is a set of s points in T x B, one in
each row and column, with at most one point in every box: a partial dyadic
net. On T=B=Z/N these are the (0,m,2)-nets in base 2. In time-frequency
language no two points may share an uncertainty cell of any shape.

`[P]` **Consequences**, each for every T, B, N at once.

(a) *The support is a tree statement.* Pi(T,B) depends only on the 2-adic
distances inside T and inside B. It is unchanged by independent affine maps
t -> ut+a, b -> vb+c (u, v odd), in particular by one-sided dilation (the
Galois action in characteristic 0), and more generally by any pair of
bijections preserving v_2 of differences. Only the phases
sgn(pi) zeta^(sum t pi(t)) see more than the two trees.

(b) *Tree zeros.* If Pi(T,B) is empty then M(T,B)=0 in every ring. A live
routing in the sense of section 25 exists if and only if Pi(T,B) is nonempty:
a routing is the sequence of occupied cells of a path system, and one stage
between two cell sets is block diagonal with invertible 2x2 blocks having no
zero entry, so it is nonzero exactly when a matching exists.

(c) *One level is Gale-Ryser.* Fix r. A transversal bijection occupies
distinct level-r cells, with row margins the class sizes of T modulo
2^(m-r) and column margins the class sizes of B modulo 2^r. So a 0/1 matrix
with those margins must exist; by Gale-Ryser this is the system of
inequalities c_1+...+c_k <= sum_j min(r_j, k). Its first member is the
class-size condition of section 25.

(d) *Parity.* For s >= 2 the number of transversal bijections is even:
modulo 1-zeta every term is 1 and the matrix has rank one.

(e) *Zeros in characteristic 0.* M(T,B)=0 if and only if the signed
exponents of Pi(T,B) are antipodally balanced (section 2's criterion on a
smaller set). Every zero is therefore of exactly one of two kinds:
a **tree zero** (Pi empty) or a **cancellation zero** (Pi nonempty,
balanced). The first kind is decided by the two trees; only the second
involves the phases.

`[T]` (c) is not sufficient, and it is not the class-size condition.
At N=16, T=B=(0,1,2,4,5,8,9) passes the class-size condition at every level
and fails Gale-Ryser at level 2 (margins (3,3,1) against (3,3,1)). At N=16,
T=(0,1,2,4,9), B=(0,1,2,8,10) passes Gale-Ryser at every level and has no
transversal bijection. This answers Direction 1 of section 25: the Hall
condition for the two trees is the emptiness of Pi, a matching problem
across all levels jointly, and level-by-level feasibility is strictly
weaker from size 5.

### 31.2 The symmetry of the kernel

`[P]` The maps (t,b) -> (ut+a, u^(-1)b+c), u odd, form a group Gamma of
order N^3/2 (a 2-group), and

    zeta^((ut+a)(u^(-1)b+c)) = zeta^(tb) . zeta^(uct) . zeta^(a u^(-1) b) . zeta^(ac).

So Gamma, with transposition, acts on pairs (T,B) and changes M(T,B) by a
sign times a power of zeta. The factors are N-th roots of unity and signs:
all of them lie in F_p at a split prime, and none is lost on reduction.

`[P]` **Rule (S).** Suppose uT+a=T and u^(-1)B+c=B, with permutation signs
eps_T, eps_B. Then

    (eps_T eps_B - zeta^(s a c + u c sum(T) + a u^(-1) sum(B))) M(T,B) = 0,

so M(T,B)=0 unless the sign equals the phase. Proof: compute
det(zeta^(g(t) h(b))) once by permuting rows and columns and once by pulling
out the phases.

`[P]` **Rule (R).** After translating 0 into T and B, let 2^alpha, 2^beta
be the largest powers of 2 dividing every element of T, of B. Then
M_N(T,B) = M_(N')(T/2^alpha, B/2^beta) at N' = N/2^(alpha+beta), and the
minor is zero if two rows or two columns collide modulo N'.

`[T]` Worked case, the first cancellation zero of section 25: N=8,
T=(0,1,2,5), B=(0,1,3,4). Here 3T+2=T by an even permutation, 3B=B by one
transposition, and the phase is 1, so M = -M. The minor has 16 transversal
bijections and four live routings; this one symmetry is why they cancel.
Section 25's first step for Direction 2 ("write the four terms and exhibit
the pairing") is answered by rule (S).

`[D]` Rule (S) is not a Galois statement. In characteristic 0 it can be read
as sigma_u M = M(uT,B) = M(T,uB), but the proof uses only the identity
zeta^((ut)b) = zeta^(t(ub)) of the kernel, which is why it survives at a
split prime, where a single component has no Galois action (section 29).

### 31.3 A sound calculus, and how far it reaches

Write (H) for the tree rule "Pi(T,B) is empty". Besides (H), (R) and (S), two rules follow from one butterfly
stage (section 25), taken on the row side or on the column side:

- `[P]` **(E)** every term has a factor already certified to be zero;
- `[P]` **(O)** the remaining terms, grouped by the Gamma-classes (with (R)
  and transposition) of their two factors, cancel inside every group. Terms
  in one group are a sign and a power of zeta times a common product, so
  this is a statement about roots of unity only.

Every rule holds in every field of odd characteristic containing zeta. A
certified zero is a zero at every split prime.

`[T]` Exact census, all pairs (T,B) with 0 in both. The zero test is the
determinant modulo four split primes of about 31 bits, which is exact
because their product exceeds the norm bound s^(sN/4); the harness repeats
sizes <= 4 at N=8, 16 in Z[zeta] and asserts those rows.

| N | size | pairs | zeros | tree zeros | cancellation zeros |
|---|---:|---:|---:|---:|---:|
| 8 | 2, 3, 4 | 49; 441; 1,225 | 5; 45; 149 | 5; 45; 117 | 0; 0; 32 |
| 16 | 2, 3 | 225; 11,025 | 17; 945 | 17; 945 | 0; 0 |
| 16 | 4 | 207,025 | 18,977 | 17,825 | 1,152 |
| 16 | 5 | 1,863,225 | 172,025 | 159,225 | 12,800 |
| 16 | 6 | 9,018,009 | 844,857 | 778,905 | 65,952 |
| 16 | 7 | 25,050,025 | 2,390,073 | 2,280,313 | 109,760 |
| 32 | 2, 3 | 961; 216,225 | 49; 12,321 | 49; 12,321 | 0; 0 |
| 32 | 4 | 20,205,025 | 1,137,569 | 1,114,529 | 23,040 |

Tree zeros that pass Gale-Ryser at every level: none through size 4;
3,200, 36,864 and 131,712 at N=16 sizes 5, 6, 7. The class-size condition
and Gale-Ryser first differ at size 7 (2,098,425 against 2,148,601 zeros).
No rule fires on a nonzero minor anywhere in the census.

How the cancellation zeros are certified:

| N, size | (S) | (E) | (O) | not certified |
|---|---:|---:|---:|---:|
| 8, 4 | 32 | 0 | 0 | 0 |
| 16, 4 | 1,152 | 0 | 0 | 0 |
| 32, 4 | 23,040 | 0 | 0 | 0 |
| 16, 5 | 0 | 12,800 | 0 | 0 |
| 16, 6 | 11,808 | 40,320 | 4,608 | 9,216 |
| 16, 7 | 0 | 40,768 | 18,816 | 50,176 |

Every cancellation zero of size 4 has exactly 16 transversal bijections and
is a symmetry zero. Every one of size 5 has 32 and is certified by one
butterfly stage whose terms all contain a zero factor at conductor 8 (for
example T=(0,1,2,4,10), B=(0,1,3,4,8) at N=16: the column pair {0,8} leaves
one term, whose factor is the worked case above).
So through size 5 at N=16 and size 4 at N=32,

    M(T,B) = 0  if and only if  Pi(T,B) is empty or a symmetry forces it,

possibly after butterfly stages. `[C]` This is the candidate exact form of
WUP-0 in that range.

`[X]` It is not the exact form beyond. The 9,216 uncertified zeros at N=16
size 6 are not symmetry zeros at any stage. In each of them one of the two
expansions has live terms that cancel inside classes of associates (equal up
to a sign and a power of zeta), without a symmetry relating the factors. The
smallest instance: T=(0,1,2,3,4,9), B=(0,1,3,5,8,9); on the column side the
two live terms are

    M_8((0,1,3),(0,1,2)) M_8((0,1,5),(0,1,4))  and
    M_8((0,1,5),(0,1,2)) M_8((0,1,3),(0,1,4)),

and they cancel through (1-i)^2 = -2i: a multiplicative relation between
numbers of 2-power norm, not a symmetry. At size 7, of the 50,176
uncertified zeros, 37,632 are of this kind and 12,544 have live terms that
cancel only across classes of associates, on both sides. So "cancellation is a symmetry" (Direction 2) is a theorem-shaped
statement through size 5 and false as stated from size 6; the exception set
of WUP-0 must also contain unit relations of the kind displayed.

### 31.4 What the whole view gives, and what it does not

`[D]` Gains.

1. One formula for every minor, valid at the split prime, in which the
   hypothesis "smooth domain" appears as the network and nothing else. The
   2-adic trees of T and B decide which terms exist; the arithmetic is
   confined to their phases. This is the separation sections 24 and 25 asked
   for, and it is exact, not a census regularity.
2. Direction 1 is settled in form: "no live routing" is "no partial dyadic
   net in T x B". It is a combinatorial matching problem, decidable without
   arithmetic, and it is strictly stronger than any single-level count.
3. Direction 2 has an exact answer in range and a located failure: symmetry
   accounts for every cancellation zero through size 5, and the first zeros
   it does not explain are written down.
4. The link to the line problem is direct. For an agreement set A of size a
   and u = sum_b u^_b x^b, the coefficient of X^c in the interpolant of u on
   A is

       u^_c + sum_(b >= a) u^_b . (+-) M(A, ([0,a) minus {c}) + {b}) / M(A, [0,a)),

   by Cramer's rule (this is the hook Schur function already in the campaign's
   vocabulary, not a new identity). So the window vectors of section 17 are
   linear in the spectrum of the line with coefficients that are signed sums
   over transversal bijections of A with an interval carrying one hole and
   one outlier.

`[D]` Fences.

- Nothing here proves a minor nonzero. The converse of the calculus,
  "not certified implies nonzero in characteristic 0", contains section 1's
  conjecture and is open; the census supports it only through size 5.
- Nothing here bounds the arithmetic zeros at a named prime (section 15's
  F_97 witness has a nonempty, unbalanced Pi whose phase sum is divisible by
  a prime above 97). The expansion says where such a zero must come from: a
  relation, modulo the prime, among the at most #Pi phases. It does not
  count them.
- No bound on distinct bad challenges for a pencil follows. Item 4 states
  the problem in the new coordinates; it is not an estimate.
- The transversal expansion has between 0 and s! terms and is not small in
  general; at the sizes of the prize it is a structural statement, not an
  algorithm.

`[C, next targets]`
(i) A Hall theorem for partial dyadic nets: decide emptiness of Pi(T,B)
from the two trees by an explicit deficiency condition (Gale-Ryser at every
level is the first layer; the size-5 example shows a joint condition is
needed).
(ii) The exact exception set for cancellation zeros: symmetry, butterfly
stages, and the unit relations of 31.3; test at N=32 size 5 and N=64 size 4.
(iii) Use (a): since Pi is invariant under independent tree isometries of
rows and columns while the phases are not, average or compare the phase sum
over that group. A zero that persists under a one-sided dilation is a
characteristic-0 zero; one that does not is arithmetic. This is the form in
which the split prime can be separated from the structure for a whole
family of minors at once.

**The transversal expansion, the tree-zero criterion and rules (R), (S),
(E), (O) are proved. The classification of cancellation zeros is exact only
in the stated range. WUP-0, WUP-p, the general conjecture and the prize
remain open.**

## 32. Symmetric functions, the binomial theorem and a coincidence theorem, adapted

Continuation, 2026-11-13. Charge: take symmetric polynomials, the binomial
theorem and the classical inequalities, and adjust them to the problem; look
for the series identity or necessary condition that the smooth domain and the
split prime supply. Harness: `experiments/binary_carry_coincidence_audit.py`
(numpy; about four minutes from the repository root). Place fence for 32.2:
archimedean, characteristic 0. Nothing here is a statement at a named prime.

### 32.1 The geometric series: one identity, three readings

The two hypotheses give exactly one product formula: the domain is all the
roots of a binomial,

    prod over x in mu_N of (1 - x z) = 1 - z^N,

so 1/(1 - z^N) = 1 + z^N + z^(2N) + ... turns every product over a subset
into a product over its complement.

`[P]` (a) For any subset T of mu_N, h_k(T) = (-1)^k e_k(complement of T) for
k < N, and k -> h_k(T) is N-periodic up to that sign pattern. (This is the
relation set of section 30 read as a series.)

`[P]` (b) For pair-free T, let H2 be the set of zeta^(2v) over the classes v
modulo d that T does not meet. Then for 0 <= j < N

    e_j(T) = sum over b of h_(j-2b)(T) h_b(H2).

Proof: E_T(z) prod_T (1 - x z) prod_(H2) (1 - y z^2) =
prod_T (1 - x^2 z^2) prod_(H2) (1 - y z^2) = 1 - z^N, because the squares of
T and H2 together are mu_d. For a complete section S there are no holes and
h_j(S) = e_j(S): E_S(z) E_S(-z) = 1 - z^N, each of the 2^d sections is a
square root of the binomial in this sense.

`[P]` (c) Moment form. For independent standard exponential variables,
h_k(x) = E[(sum x_i xi_i)^k]/k! (the multinomial theorem and
E[xi^a] = a!). With (b),

    e_j(T) = E[Z^j] / j!,    Z = sum over t in T of xi_t zeta^t
                                 + sum over holes v of lambda_v zeta^v,

where lambda_v is a difference of two exponentials (a Laplace variable).
Every line of section 20 carries a random real weight: one-signed where T
has a point, symmetric where it has a hole.

`[D]` The classical inequality here is Hunter's: h_(2k) > 0 on nonzero real
vectors, which is (c) with Z real. It does not extend as it stands. Z^j is a
harmonic polynomial of the weights, so its mean over any measure symmetric
on every line vanishes; that is e_j of the empty set, 0 for 0 < j < N. All
positivity must come from the one-signed lines. (c) is weighted nonvanishing
(section 20) with a canonical measure, and it shows what an inequality has to
do: bound a harmonic moment on an orthant away from zero. No such bound is
proved here.

`[T]` (b) is checked in Z[zeta] for every pair-free T and every j < N at
N = 8, 16 (648 and 104,976 instances).

### 32.2 A coincidence theorem for blocks

e_j is symmetric and affine in each variable. For such polynomials there is
a classical theorem that replaces a cluster of points by one point.

`[P, classical: Grace-Walsh-Szego]` If Phi(y_1,...,y_n) is symmetric and
multiaffine and y_1,...,y_n lie in a closed disc or closed half-plane C,
then Phi(y_1,...,y_n) = Phi(xi,...,xi) for some xi in C.

`[P]` **Two-block theorem.** Let T = T_1 + T_2 (disjoint, sizes n_1, n_2)
and let D_1, D_2 be closed discs or half-planes containing the roots of
T_1, T_2. Put

    J(rho) = sum over a of C(n_1,a) C(n_2,j-a) rho^a = [z^j] (1+rho z)^(n_1) (1+z)^(n_2).

If e_j(T) = 0 then one of the following holds:
D_1 meets rho D_2 for some root rho of J; or 0 is in D_2 and j > n_1; or 0 is
in both.

Proof. Apply the coincidence theorem to the variables of T_1, with T_2
fixed, then to those of T_2:

    e_j(T) = [z^j] (1 + xi_1 z)^(n_1) (1 + xi_2 z)^(n_2)
           = sum over a of C(n_1,a) C(n_2,j-a) xi_1^a xi_2^(j-a),

with xi_i in D_i. This is the binomial theorem applied to each block. If
xi_2 != 0 it is xi_2^j J(xi_1/xi_2); if xi_2 = 0 it is C(n_1,j) xi_1^j.

`[T]` The roots of J are real and non-positive for n_1 + n_2 <= 12 (J is a
Jacobi polynomial; the general statement is classical and not reproved
here). So a zero forces two blocks to face each other across the origin at
one of at most min(j, n_1) prescribed ratios of distance.

`[P]` **Corollary (an arc and one point).** Let T minus {x} lie in an arc of
angle alpha < pi. Then e_j(T) != 0 whenever

    j/(n-j) < cos(alpha/2)    or    (n-j)/j < cos(alpha/2).

Proof: n_2 = 1 gives J(rho) = rho^(j-1) (C(n-1,j) rho + C(n-1,j-1)), with
roots 0 and -j/(n-j). Take D_1 the closed half-plane cut off by the chord
of the arc; its points have modulus at least cos(alpha/2), and D_2 = {x}.
The second inequality is the first for the index n-j, by complement duality.
The point x is arbitrary, so this is outside the half-plane certificate of
section 10. Only indices with cos(alpha/2) <= j/(n-j) <= 1/cos(alpha/2)
remain.

`[T]` Reach of the two-block theorem (floating point with margin 1e-9; all
odd dilations, all splits into two cyclic blocks each inside an arc shorter
than a half circle, nine discs per block, complement duality). At N = 16
there are 1,344 pair-free sets that lie in no open half circle under any
dilation, the sets section 10 does not reach; they give 7,616 instances
(T, j). The theorem certifies 3,584 of them. It certifies every index for
all 64 such sets of size 5, including the five-point obstruction
{6,8,9,10,15} of section 10, and for no set of size 6, 7 or 8, where it
reaches only the indices near the ends. Soundness: over every subset of Z/16
of size at most 6 it certifies none of the 716 actual zeros.

`[D]` What it is and where it stops. The theorem turns any pair-free set
into a two-point multiset with real multiplicities, the lattice object of
section 23, and reads off its zeros from a real-rooted polynomial. That is
the binomial theorem doing work the q-binomial theorem did only for arcs.
It stops at the middle indices because J has about j roots there, spread
along the negative axis, and discs around two blocks cannot avoid all of
them. More blocks give a multiset on more points whose zero set is no
longer a list of ratios. The single-block form with a one-point block is
exact but empty: it restates e_j(T) != 0.

### 32.3 Assessment

`[D]` The three devices give three kinds of necessary condition for a zero,
one per place, and they do not combine yet.

- Geometric series (unramified in form, valid at the split prime): the
  identity (b). It is exact and loses nothing, so it cannot by itself
  exclude anything; it moves the signs of T into h(T) and the support into
  h(H2).
- Binomial theorem at the ramified place: Lucas and the carries of sections
  4-13, unbounded in depth (section 13).
- Binomial theorem at the archimedean place: the two-block theorem, strong
  at the ends of the index range and for small or clustered sets, empty in
  the middle.

A zero of a middle coefficient of a large spread-out pair-free set passes
all three tests as they stand. The missing step is an inequality for the
harmonic moment in (c) on an orthant, or equivalently a root-location
statement for the multi-block polynomial that uses that the blocks are
2-power roots of unity and not arbitrary points of the circle. The second
form is where the smooth domain can enter an archimedean argument: the
block centres are then cyclotomic numbers and the forbidden ratios are
roots of integer polynomials, so a coincidence is an algebraic identity
that can be tested 2-adically.

**The identities of 32.1 and the two-block theorem are proved. They do not
prove the general conjecture. WUP-0, WUP-p and the prize remain open.**

## 33. The middle coefficient is real: a positive quadrature criterion

Continuation, 2026-11-13, on the step left open in 32.3. Harness:
`experiments/binary_carry_quadrature_audit.py` (numpy and scipy; about one
minute from the repository root). Place fence: archimedean, characteristic 0.
The criterion below is proved; that it always applies is a conjecture.

### 33.1 Why the two-block theorem stops in the middle

For T with angles theta_t = 2 pi a_t / N and n = |T| put

    G(phi) = prod over t of sin((phi - theta_t)/2).

`[P]` G is real and changes sign exactly at the points of T. Writing
1 + x_t e^(i phi) = 2 cos((phi + theta_t)/2) e^(i(phi + theta_t)/2) in
E_T(e^(i phi)) and shifting phi by pi,

    e_j(T) = (unit) 2^n (1/2pi) integral of G(phi) e^(-i f phi) d phi,    f = j - n/2.

So e_j(T) = 0 says that the real function G is orthogonal to cos(f phi) and
to sin(f phi): two real equations. For n = 2j the frequency is 0 and there
is one equation,

    e_(n/2)(T) = 0   if and only if   the mean of G over the circle is 0,

equivalently the sum of cos(pi (eps . a)/N) over sign vectors eps with
sum(eps) = 0 vanishes. The middle coefficient is a real number up to a
known unit (complement duality), its zero set has codimension one, and the
ratio test of 32.2 has nothing to grip: for S in an open half circle and n
odd, |e_j(S)| = |e_(j-1)(S)| at j = (n+1)/2 identically. This is the central
obstruction of section 27 in one line.

### 33.2 The criterion

`[P]` **Positive quadrature.** Let K = max(j, n-j) and V(phi) =
G(phi) cos(f phi + psi) for some phase psi. Suppose a measure mu >= 0 on the
circle integrates every trigonometric polynomial of degree at most K as
Lebesgue measure does, is carried by {V >= 0} (or by {V <= 0}), and charges
a point where V != 0. Then e_j(T) != 0.

Proof. V is a trigonometric polynomial of degree n/2 + |f| = K, so its mean
equals its integral against mu, which is not zero; and the mean of V is the
real part of e^(i psi) times the Fourier coefficient of G at f.

`[P]` Equal weights on M > K equally spaced nodes are such a measure, for
every offset. For the middle coefficient the criterion then reads: the
circle can be cut into M > n/2 equal arcs each containing an even number of
points of T. On the smooth domain the nodes may be taken as a coset of a
subgroup, and the hypothesis is a statement about how T sits in the cosets.

`[P, classical moment duality]` For a closed set S, a measure of the
required kind carried by S exists if and only if no real trigonometric
polynomial q of degree at most K has q >= 0 on S and negative mean. In the
middle case S is the union of the n/2 arcs where G >= 0 and the polynomials
q with the extremal sign pattern are the products G_(T') for T' obtained
from T by shrinking the arcs where G < 0. So the criterion asks that the
middle coefficient keep its sign under every such shrinking.

`[P]` **Flip identity.** For every frequency f,

    d/d theta_t of the coefficient of T  =  -1/2 (the coefficient of T with x_t replaced by -x_t),

because the derivative of sin((phi - theta)/2) in theta is
-1/2 sin((phi - (theta - pi))/2). Moving a point of a pair-free set
infinitesimally is the same as flipping it to its antipode, which is the
other choice of section on that line. The sign expansion of section 12 is
the finite form of this identity.

### 33.3 Evidence

`[M]` (floating point; nodes and weights searched on finite grids; a
certificate, once found, is rigorous up to the stated margins).

At N = 16, over the 1,344 pair-free sets in no open half circle and every
j <= n/2 (4,160 instances; the other indices follow by complement duality):

| rule | certified |
|---|---:|
| two-block theorem (section 32) | 1,792 |
| equal weights, M <= 40 | 3,968 |
| weights by linear programming on the remaining 192 | 192 |

So every pair-free set at N = 16 has a positive quadrature certificate at
every index, including the middle coefficient of each of the 192 complete
sections that lie in no half circle, where the two-block theorem certifies
none.

At N = 32, 12 seeded pair-free sets of each size 6, 8, ..., 16 in no open
half circle, every j <= n/2 (396 instances): linear programming on 1,024
grid points and 12 phases certifies 386, namely all 252 with j >= 3,
including the middle coefficient of every sampled complete section, and all
but 10 with j = 1, 2 at sizes 14 and 16. Equal weights alone fall off from
size 12, as they must: the number of equal arcs with even occupancy that a
generic section admits decays exponentially.

Soundness: equal weights certify none of the 716 zeros among subsets of
Z/16 of size <= 6; linear programming certifies none of the 212 of size
<= 5.

`[D]` The ten misses are at the indices where K = n - j is largest and the
phase and grid resolution matter most; j = 1, 2 are theorems by other means
(sections 20, 26). I have not determined whether a finer search certifies
them, so they are recorded as misses.

### 33.4 The target this gives

`[C]` **Positive quadrature conjecture.** For every pair-free subset T of
the 2-power roots of unity and every index j there are an odd dilation, a
phase and a measure as in 33.2. By 33.2 this implies the conjecture of
section 1.

`[D]` What changes.

1. The object to construct is positive. Sections 2-30 tried to exclude a
   cancellation; this asks to exhibit a measure. A certificate with slack
   survives small perturbations of T, so the certified configurations form
   an open set and the task is to show that 2-power pair-free
   configurations lie in it.
2. The dual form is a statement about one-parameter motion: the middle
   coefficient does not change sign while the negative arcs of G shrink.
   By the flip identity the velocity of that motion is the coefficient of a
   flipped set. So the conjecture is a monotonicity statement along paths
   whose derivatives are again records of pair-free sets, which is the
   shape an induction on the signs of a section needs.
3. This is where the smooth domain can enter an archimedean argument:
   through the nodes (cosets of mu_M give exact rules for M > K) and
   through the dilations, not through the block centres as 32.3 guessed.

`[M]` The dilation is essential. For six of the sampled complete sections
at N = 32 (scratch run, grid 2,048, middle coefficient), a certificate
exists at only 2 to 10 of the 16 odd dilations, always on the side whose
sign is that of the mean, never on both, and with 17 = 2K+1 support points.
So the conjecture asks for one good Galois conjugate, not for all, and the
fraction of good conjugates may shrink with the conductor; that is the
first thing to measure at N = 64.

`[D]` Fences. The conjecture is at least as strong as section 1's and is
not proved for any new family. The evidence is two conductors, and at
N = 32 it is a sample. The criterion is archimedean and says nothing at a
named prime. Linear programming finds certificates; it does not explain
them, and no closed-form family of weights is known beyond equal weights.

**The criterion, its dual form and the flip identity are proved. The
positive quadrature conjecture, WUP-0, WUP-p and the prize remain open.**
