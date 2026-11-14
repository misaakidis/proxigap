# Quadrature rigidity on a dyadic domain: a framing, and the gluing step

Working note, 2026-11-13. It restates the problem of
`notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md` (cited below as BC, with
section numbers) in one framework, records where each proved piece sits in
it, and isolates the one step that is missing. It is a framing document, not
a banked numbered result and not a change to the scoreboard.

**Status: nothing here proves the conjecture. The prize is not proved.**
Tags as in AGENTS.md. `[P]` marks a derivation given here or in BC; `[T]`
and `[M]` quote BC's harnesses and add no new computation; `[C]` is a
conjecture; `[D]` is a reading. References to the literature are listed in
section 8 and are from memory: check each before it is cited in a paper.

## 1. The statement, in the form to target

Let N = 2^m, D the group of N-th roots of unity, T a subset of D with n
points and no antipodal pair (pair-free), and 0 <= j <= n.

`[P, BC 26]` The following are equivalent.

1. e_j(T) = 0, where e_j is the coefficient of z^j in prod_{x in T}(1 + xz).
2. The Fourier minor with rows T and columns {0,...,n} minus {n-j} is zero.
3. There are weights w_x, x in T, not all zero, with

       sum over x in T of w_x x^k = 0    for every k in [-(n-j), j], k != 0.

   Then the total weight is not zero, and after scaling the weights form a
   **quadrature rule on the nodes T that is exact on the n+1 consecutive
   frequencies -(n-j),...,j**.

Proof of the last clause: if the total weight vanished, w would be a nonzero
vector on n points whose transform vanishes on n+1 consecutive frequencies,
which the Vandermonde determinant forbids (the BCH bound).

`[C]` **Quadrature rigidity (BCH plus one).** On a dyadic domain, n nodes
carry a rule exact on n+1 consecutive frequencies only if two of the nodes
are antipodal.

`[D]` Why this form. The BCH bound says n points cannot annihilate n
consecutive frequencies. The conjecture is the first statement past it: n
points annihilating n of n+1 consecutive frequencies. It is false on a
general domain and on D without the hypothesis (a coset of a subgroup of
order M >= 2 is exact on every frequency not divisible by M), and every
known exception is built from cosets. So the conjecture is a rigidity
statement: one step beyond equality, the only extremal configurations are
the subgroup ones. The equality case of the uncertainty principle on a
finite abelian group has the same shape (Donoho-Stark; Meshulam for the
interpolation between subgroup orders), and Chebotarev's theorem is the
statement that at prime order there are no exceptions at all (Stevenhagen-
Lenstra; Tao).

## 2. The category: locators, the fold, and atoms

`[P, BC 19]` Every subset E of D is uniquely a tower of pair-free layers
S_0, S_1, ..., with S_i a pair-free subset of the 2^i-th powers, and

    Lambda_E(X) = prod over i of f_{S_i}(X^(2^i)).

`[D]` The fold X -> X^2 is the only map the smooth domain has. Under the
transform the tower becomes a binary digit expansion: the spectrum of
Lambda_E is the sumset of the spectra of the layers, scaled by 2^i. So
pair-free sets are the atoms of the locator monoid, zeros of composite sets
are carries between digits, and the conjecture is the atomic statement: an
atom has full spectral support. The same decomposition in other languages:

- root squaring (Dandelin, Lobachevsky, Graeffe): E_T(z) E_T(-z) = W(z^2);
- filter banks: T is pair-free exactly when E_T(z) and E_T(-z) are coprime,
  which is the Bezout condition for perfect reconstruction in a two-channel
  filter bank (Cohen-Daubechies-Feauveau; Daubechies);
- representation theory: e_j(T) is the trace of a generator of the cyclic
  group on the j-th exterior power of the sum of the characters in T, and
  pair-free means no two constituents differ by the sign character (BC 26).

## 3. The combinatorial half: which terms exist

`[P, BC 31.1]` A Fourier minor of 2-power order is the signed sum of
zeta^(sum t pi(t)) over the bijections pi: T -> B with
(t - t')(pi(t) - pi(t')) != 0 modulo N for all pairs, that is, over the sets
of n points in the grid T x B, one per row and column, with at most one
point in each dyadic box of N points.

`[D]` This is the Lindstrom-Gessel-Viennot lemma on the butterfly network
(Karlin-McGregor in the probabilistic form). In physical language the
butterfly is a free-fermion transfer matrix with m time steps, a minor is
an n-particle amplitude, and the lemma is Wick's theorem: only
configurations in which no two particles share a state at any time survive.
The states at time r are the cells of the r-th dyadic tiling of the
time-frequency plane, so the exclusion principle and the uncertainty
principle are the same statement here. Which configurations exist depends
only on the two 2-adic trees. The arithmetic is confined to the phases.

## 4. The analytic half: a zero and a certificate are two measures

For T with angles theta_t put G(phi) = prod_t sin((phi - theta_t)/2).

`[P, BC 33]` G is real, vanishes exactly on T, and e_j(T) is a unit times
2^n times its Fourier coefficient at f = j - n/2. Let K = max(j, n-j) and
V = G cos(f phi + psi). Then:

- a zero of e_j is a signed measure on T that integrates every
  trigonometric polynomial of degree <= K as Lebesgue measure does
  (section 1, item 3);
- if a positive measure with the same property is carried by one sign of V
  and charges a point where V != 0, then e_j(T) != 0.

`[D]` Both are representing measures of one truncated moment functional
(the trigonometric moment problem of Caratheodory and Toeplitz; Krein-
Nudelman for the general theory; Jones-Njastad-Thron for quadrature on the
circle). They exclude each other because V integrates to 0 against the
first and to something positive against the second. This is the mechanism
of Delsarte's linear-programming bound, of the Beurling-Selberg one-sided
approximations (Vaaler), and of dual certificates in super-resolution
(Candes-Fernandez-Granda): to show that no object of one kind exists,
exhibit a positive object of the dual kind.

`[M, BC 33.3]` Every pair-free set at N = 16 has such a certificate at every
index. A seeded sample at N = 32 has one at every index j >= 3, including
the middle coefficient of complete sections. For sampled complete sections
at N = 32 a certificate exists at only 2 to 10 of the 16 Galois conjugates.

`[C, BC 33.4]` Positive quadrature conjecture: a certificate exists at some
conjugate, for every pair-free T and every j. It implies section 1.

## 5. The bridge between the two halves

`[P, BC 33.2]` **Flip identity.** The derivative of the Fourier coefficient
of G in theta_t is -1/2 times the coefficient for the set in which x_t is
replaced by -x_t.

`[P]` **Graeffe identity in trigonometric form.** With
G*(phi) = G(phi + pi) = prod_t cos((phi - theta_t)/2),

    G(phi) G*(phi) = 2^(-n) prod over t of sin(phi - theta_t) = 2^(-n) G_{T^2}(2 phi),

where T^2 is the set of squares, a subset of the domain one level down,
with n distinct points because T is pair-free.

`[D]` The first identity says that the continuous deformation of a set and
the discrete choice of a section (which of x, -x) are the same operation.
The second says that the pair (G, G*) upstairs determines one function
downstairs. Together they are the two halves of a double cover: G and G*
are the two sheets, their product descends, and their ratio does not.

## 6. The gluing step

The induction that the tower suggests is on the level: a certificate for a
set one level down should produce one for T. This section isolates exactly
what has to be carried through, and what is missing.

Let p: phi -> 2 phi be the doubling map of the circle. A measure mu on the
circle is a measure nu = p_* mu downstairs together with, at each point y
downstairs, a division of the mass nu(y) between the two preimages. Fix a
branch phi(y) of the half angle and write the division as
(1 + s(y))/2 and (1 - s(y))/2 with -1 <= s(y) <= 1.

`[P]` **Lifting lemma.** mu is exact to degree K if and only if

(even) nu is exact to degree floor(K/2), and
(odd)  the signed measure s nu satisfies
       integral of e^(i k phi(y)) s(y) d nu(y) = 0 for every odd k, |k| <= K.

Proof. For k = 2l the function e^(i k phi) is the pull-back of e^(i l psi),
so its integral against mu is that of e^(i l psi) against nu, whatever s
is. For k odd the two preimages of y contribute with opposite signs, which
leaves s(y) times the value on the chosen branch.

`[P]` Two special cases.

- s = 0 (equal division): the odd conditions hold identically, so the
  symmetric lift of a measure exact to degree K' is exact to degree
  2K' + 1. This is why cosets of subgroups are over-exact, and it is the
  only mechanism by which the smooth domain produces exactness for free.
- s = +-1 everywhere (all the mass on one sheet): mu is carried by a
  section of the cover, and the odd conditions are n' genuine equations.

`[P]` **What the sign constraint does to the lift.** A certificate must be
carried by {G >= 0} (take V = G; the general case is the same with V). By
the Graeffe identity the points y downstairs are of three kinds:

- G G* > 0 with both positive: both sheets allowed, s(y) free in [-1, 1];
- G G* < 0: exactly one sheet allowed, s(y) forced to +1 or -1;
- both negative: nu(y) = 0.

The set where G G* < 0 is {G_{T^2} < 0} pulled back: it is determined one
level down. On it the sheet is forced, and the forced sheet is the one
where G is positive.

`[D]` **The insight.** A certificate upstairs is therefore a certificate
downstairs for the squared set, in half the degree, **together with a
section of the double cover over the negative set of G_{T^2}**, and the
only new conditions are the odd moments of that section. The object that
the induction has to carry is not a positive measure but a positive measure
with values in the rank-two local system (trivial plus sign) of the cover:
the pair (nu, s nu). The even part is the problem one level down. The odd
part is what is new at each level, and it is the same alternative that
defines the set itself: T is a section of D -> D^2 over its classes, and
the certificate is a section of the same cover over the negative arcs.

`[D]` This matches every earlier appearance of the obstruction in BC:

- the two channels U_j, V_j of BC 26 are the even and odd conditions;
- "singles are what is new at each level" (BC 19) is the forced section;
- the central obstruction of BC 27 (the defect vanishes identically at the
  middle) is the statement that the even part alone carries no information
  about the middle coefficient.

`[C]` **Gluing conjecture.** Let T be pair-free. Among the measures nu
downstairs that certify the relevant coefficient of T^2 with slack, one can
be chosen whose forced section over {G_{T^2} < 0} has vanishing odd moments
up to K after a suitable choice of the free values s(y) on the positive
set.

`[D]` Why this might be provable where the direct statement was not. The
free set is large: wherever G and G* are both positive the division of
mass is unconstrained, so the odd conditions are K linear equations on a
function s constrained only by |s| <= 1 on the free set and by its values
on the forced set. That is a moment problem of Markov type (prescribed
moments of a function bounded between -1 and 1), for which the classical
criterion is again a positivity statement and the extremal solutions are
bang-bang (Krein-Nudelman). The condition for solvability is that the
forced part is not too heavy against the free part in the odd moments, a
balance between the negative arcs of G_{T^2} and the positive arcs of both
G and G*. I have not proved this balance, and I have not tested the gluing
conjecture numerically. It is the next computation: take the certificates
found by linear programming at N = 32, push them down, and check whether
the pushed-down measures certify T^2 with the stated structure.

`[D]` Fences on the gluing step. T^2 need not be pair-free, so the
induction must be on the layer tower of section 2 and not on pair-free sets
alone; the composite case downstairs has genuine zeros (carries), and the
inductive hypothesis has to be the right statement for composite sets, not
nonvanishing. The degree halves but the number of points does not, so the
problem downstairs is not smaller in every sense. Neither difficulty is
resolved here.

## 7. Analogies for the gluing step

Each line names a place where the same two-part structure (a symmetric
part that descends, and an antisymmetric part that is a section of a double
cover) is the engine of a classical argument.

- **Multiresolution analysis.** The refinement equation splits a filter
  into m(phi) and m(phi + pi); orthogonality is |m|^2 + |m*|^2 = 1 and
  biorthogonality is a Bezout identity between the two. Cohen's criterion
  for a filter to generate a basis is a condition on zeros along the orbit
  of the doubling map, with antipodal zero pairs as the obstruction
  (Mallat; Daubechies; Cohen-Daubechies-Feauveau).
- **Even and odd parts of a polynomial.** Hermite-Biehler and
  Routh-Hurwitz decide stability from the interlacing of the even and odd
  parts; the Hurwitz determinants are the Schur functions of BC 21
  (Gantmacher).
- **Induction and restriction for an index-two subgroup.** A representation
  restricted to the subgroup splits by the sign character; Mackey's theorem
  and Clifford theory describe exactly when an irreducible splits or fuses
  (Serre). Pair-free is "no constituent is fixed by the sign twist".
- **Double covers of curves.** Functions on the cover split into the part
  pulled back from the base and the anti-invariant part; the Jacobian
  splits into the Jacobian of the base and the Prym variety (Mumford). The
  odd conditions of the lifting lemma are the Prym part.
- **Spin structures and Z/2 gauge fields.** A section of a double cover
  over a region, with the cover non-trivial around the excluded points, is
  a choice of sign that cannot be made globally; the sign of G flips at
  each point of T in the same way a spinor flips around a puncture. The
  free-fermion picture of section 3 and this one are the two sides of the
  Jordan-Wigner correspondence.
- **Block-spin renormalisation.** One step replaces a system by a coarser
  one plus the fluctuations inside each block (Kadanoff; Wilson). The fold
  is one such step, the even part is the renormalised system, and the odd
  part is the fluctuation. A proof by induction on the tower is a
  statement that positivity is preserved by one renormalisation step.
- **Lee-Yang and stability preservers.** Nonvanishing of a multi-affine
  polynomial on a product of regions, proved by showing that each
  elementary operation preserves the nonvanishing region (Lee-Yang; Asano;
  Borcea-Branden). The two-block theorem of BC 32 is the one-step version
  through Grace-Walsh-Szego.
- **Gauss quadrature and the moment problem.** Positivity of the weights of
  an over-exact rule, and the description of all representing measures of a
  truncated moment sequence, are the classical forms of section 4
  (Jones-Njastad-Thron; Krein-Nudelman).

## 8. References (from memory; verify before citing)

- E. Candes, C. Fernandez-Granda, Towards a mathematical theory of
  super-resolution, Comm. Pure Appl. Math. 67 (2014).
- A. Cohen, I. Daubechies, J.-C. Feauveau, Biorthogonal bases of compactly
  supported wavelets, Comm. Pure Appl. Math. 45 (1992).
- I. Daubechies, Ten Lectures on Wavelets, SIAM (1992).
- P. Delsarte, An algebraic approach to the association schemes of coding
  theory, Philips Res. Rep. Suppl. 10 (1973).
- D. Donoho, P. Stark, Uncertainty principles and signal recovery, SIAM J.
  Appl. Math. 49 (1989).
- F. R. Gantmacher, The Theory of Matrices, vol. 2, Chelsea (1959).
- I. Gessel, G. Viennot, Binomial determinants, paths, and hook length
  formulae, Adv. Math. 58 (1985); B. Lindstrom, On the vector
  representations of induced matroids, Bull. London Math. Soc. 5 (1973).
- A. S. Householder, Dandelin, Lobacevskii, or Graeffe?, Amer. Math.
  Monthly 66 (1959).
- D. B. Hunter, The positive-definiteness of the complete symmetric
  functions of even order, Math. Proc. Cambridge Philos. Soc. 82 (1977).
- W. B. Jones, O. Njastad, W. J. Thron, Moment theory, orthogonal
  polynomials, quadrature, and continued fractions associated with the unit
  circle, Bull. London Math. Soc. 21 (1989).
- L. P. Kadanoff, Scaling laws for Ising models near T_c, Physics 2 (1966).
- S. Karlin, J. McGregor, Coincidence probabilities, Pacific J. Math. 9
  (1959).
- M. G. Krein, A. A. Nudelman, The Markov Moment Problem and Extremal
  Problems, Amer. Math. Soc. (1977).
- T. Y. Lam, K. H. Leung, On vanishing sums of roots of unity, J. Algebra
  224 (2000).
- T. D. Lee, C. N. Yang, Statistical theory of equations of state and phase
  transitions II, Phys. Rev. 87 (1952); J. Borcea, P. Branden, The Lee-Yang
  and Polya-Schur programs II, Comm. Pure Appl. Math. 62 (2009).
- S. Mallat, Multiresolution approximations and wavelet orthonormal bases
  of L^2(R), Trans. Amer. Math. Soc. 315 (1989).
- R. Meshulam, An uncertainty inequality for finite abelian groups,
  European J. Combin. 27 (2006).
- D. Mumford, Prym varieties I, in Contributions to Analysis, Academic
  Press (1974).
- Q. I. Rahman, G. Schmeisser, Analytic Theory of Polynomials, Oxford
  (2002), for the Grace-Walsh-Szego theorem.
- J.-P. Serre, Linear Representations of Finite Groups, Springer (1977).
- P. Stevenhagen, H. W. Lenstra, Chebotarev and his density theorem, Math.
  Intelligencer 18 (1996).
- T. Tao, An uncertainty principle for cyclic groups of prime order, Math.
  Res. Lett. 12 (2005).
- J. D. Vaaler, Some extremal functions in Fourier analysis, Bull. Amer.
  Math. Soc. 12 (1985).

## 9. What is proved, what is not

Proved (here or in BC): the equivalences of section 1; the layer tower; the
transversal expansion; the positive quadrature criterion and its dual form;
the flip identity; the Graeffe identity in trigonometric form; the lifting
lemma and the trichotomy of section 6.

Not proved: quadrature rigidity; the positive quadrature conjecture; the
gluing conjecture, which is also untested. Nothing in this note is a
statement at a named split prime, where the question is a count of
accidental zeros and not a nonvanishing theorem (BC 14, 15, 31.4).

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 10. The gluing step, tested

Continuation, 2026-11-13. Place fence: archimedean, characteristic 0.
Middle coefficient only, so n is even, f = 0 and V = ±G. The arithmetic
below is floating point (a uniform grid, moments matched by a linear
program, HiGHS). A feasible grid point is a
certificate up to the recorded residual. An infeasible grid is not a
counterexample: nodes that miss the grid are invisible, and BC 33.3
already supplies an equal-weight certificate for every complete section
at N = 16 outside an open half circle. No harness is added; the seeds
below rerun in seconds.

### 10.1 The two regions, and the sign

`[P]` For even n the points of T ∪ (T+π) are 2n distinct N-th roots.
Crossing any one of them flips exactly one of G and G*, so the arcs
alternate between opposite signs (the forced region F = {G G* < 0}) and
equal signs. Equal signs split into both positive and both negative.
Checked on every pair-free set at N = 16: the alternation holds for
every even n, and the circular sequence of labels fails to alternate
for every odd n.

`[D]` For odd n, G(φ+2π) = −G(φ), so the sign of G is not a function on
the circle. The product G G* is still single-valued, and the Graeffe
identity still names F, but the labels "both positive" and "both
negative" swap when the angle crosses a branch cut. Every run in this
section has even n, where that ambiguity is absent.

`[P]` The choice σ = ±1 of which sign carries the measure swaps the two
equal-sign regions and flips the allowed sheet on F. The free set P_σ
is the downstairs image of the pairs of preimages that both lie in
{σ G > 0}. The forbidden set for σ is P_{−σ}.

`[P]` For a complete section, T ∪ (T+π) is every N-th root and T² is
the subgroup of order M = N/2. The sine product gives

    G_{T²}(ψ) = 2^{1−M} sin(M ψ / 2),

and section 5's Graeffe identity matches the constant against the full
product 2^{1−N} sin(N φ / 2): both sides equal 2^{1−2M} sin(M φ) for
M even (N ≥ 8). The forced region therefore has measure half the
circle. The polynomial of the full subgroup is 1 − z^M, so e_j(T²) = 0
for 0 < j < M.

### 10.2 Symmetric gluing

`[P]` If a positive measure ν on P_σ is exact to degree K' = ⌊K/2⌋,
the symmetric lift (equal mass on the two preimages, s = 0) is a
positive measure on {σ G > 0}, exact to degree 2K'+1. That degree
equals K when K is odd and equals K+1 when K is even. For the middle
coefficient the integral of G against the lift has sign σ, and is
nonzero if ν charges a point where G ≠ 0. The lift is then a
certificate, and e_{n/2}(T) ≠ 0.

Proof. The s = 0 case of the lifting lemma (section 6) gives exactness
2K'+1 and kills the odd conditions. The support is the definition of
P_σ. The integral of G equals its mean because the lift is exact
through degree K = n/2, and G has degree n/2.

`[D]` This is the gluing step on the sets whose free region is thick
enough. The downstairs measure is one-signed for G_{T²}, since P_σ sits
inside {G_{T²} > 0}, and its degree is ⌊K/2⌋ rather than the degree
n/2 that a coefficient of an n-point set would require. The number of
atoms in a basic solution is 1 + 2⌊K/2⌋.

`[M]` The grid program finds this lift, with no forced mass, for:

- N = 16, T = {2, 3, 6, 8, 13, 15}, n = 6, K = 3, σ = +1, grid 256.
  Three free atoms, moment residual 1.4×10^{-16}.
- N = 32, three complete sections outside every open half circle, middle
  index K = 8, σ = +1, grid 384. Nine free atoms, residual below
  10^{-15}. The sections, drawn as below, are
  {7, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29},
  {1, 2, 5, 6, 10, 11, 13, 14, 15, 16, 19, 20, 23, 24, 25, 28},
  {1, 2, 5, 6, 7, 10, 13, 14, 15, 16, 19, 20, 24, 25, 27, 28}.

The draw is: seed 7, sixteen independent fair coins, one element of each
antipodal pair {c, c+16}, identity embedding only. These three are
iterations 9, 14 and 22, three of the six iterations at which that
embedding had a feasible point at t = 1 on this grid. Iterations 1
through 8 are also outside every open half circle and had no such grid
point; odd dilations were not searched. BC 33.3 uses them. Nothing is
claimed about those eight sections.

### 10.3 The forced correction

`[M]` On all six complete sections at N = 32 retained by that filter
(iterations 9, 10, 11, 14, 22, 24 of the same draw, σ = +1, grid 384),
a certificate exists with |s| ≤ 3/4. The three sections of section 10.2
are the ones with a symmetric lift. Of the other three, iteration 10,

    {6, 9, 10, 12, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 27, 29},

first succeeds at t = 1/2, and iterations 11 and 24,

    {0, 1, 5, 6, 7, 10, 11, 12, 13, 14, 15, 18, 19, 20, 24, 25},
    {2, 4, 10, 11, 14, 16, 17, 19, 21, 22, 23, 24, 25, 28, 29, 31},

first succeed at t = 3/4. At that threshold the forced mass is 0.31,
0.39 and 0.51 respectively, and the pushforward charges both signs of
G_{T²}. Residuals are below 10^{-14}.

`[M]` At N = 16 the section T = {1, 4, 6, 7, 8, 10, 11, 13} (n = 8,
K = 4, σ = +1) has no solution on grids 512 and 640 at t = 0 or
t = 1/2, and has one at t = 3/4. On grid 512 the free mass is 0.35, the
forced mass is 0.65, there are four free atoms and five forced atoms,
|s| on the free set meets 3/4, and the moment residual is 3×10^{-16}.
The opposite sign has no solution on grid 640 at t = 1.

`[D]` The balance left open in section 6 is this correction. Changing s
on the free set does not change the even moments, so the odd moments of
the forced section are a Markov problem on the free set alone. The
basic linear-programming certificates are the endpoint t = 1: |s| = 1
on the free atoms that carry mass, mass on both regions, residual about
10^{-15} on these grids. Their pushforwards meet both signs of G_{T²}.

### 10.4 The pushed certificate does not certify a coefficient of T²

`[P]` A middle certificate is exact to degree n/2, so the lifting lemma
makes its pushforward exact to degree ⌊n/4⌋, and to no higher degree
unless the measure has slack. Every index of an n-point set requires
exactness at least ⌈n/2⌉. For n > 0 that is strictly more than ⌊n/4⌋.
A pushforward with only that exactness is not a positive-quadrature
certificate for any coefficient of T².

`[M]` Slack is not automatic. For T = {0, 3, 6, 9} at N = 16, which
lies in an open half circle, a basic certificate of the middle
coefficient (K = 2, five atoms) pushes to a measure whose first
downstairs moment vanishes to 10^{-9} and whose second has size 0.19.
This is the exactness ⌊K/2⌋ = 1 and nothing past it. The set is not one
of the hard instances; the degree count is.

`[D]` The computation named at the end of section 6 was run on these
seeds. The basic certificates push down onto the union of the free set
and the forced arcs, with the sheet on the forced arcs equal to the
allowed one, and they do not certify a coefficient of T². For a
complete section there is a second reason: section 10.1, the
intermediate coefficients of T² vanish, so no positive measure
certifies them. The measure that the symmetric lift consumes is a
different one, carried by the free set alone.

`[X]` Two sentences are withdrawn. In section 6, "I have not tested the
gluing conjecture numerically": the test is this section. In section 9,
"the gluing conjecture, which is also untested": same reason. The
balance itself is not withdrawn; it is not proved.

### 10.5 Where the direction stands

`[D]` Quadrature rigidity and the positive quadrature conjecture remain
open. The symmetric lift proves the middle coefficient nonzero on any
pair-free set whose free region carries a positive measure of degree
⌊K/2⌋. The grid finds that measure for some of the sampled sections and
does not find it for others; a miss does not prove the region is too
thin. Where the grid uses the forced arcs, the odd-moment balance holds
with |s| ≤ 3/4 on the six complete sections at N = 32 and on the one
section recorded at N = 16. That balance is a sample.

The gluing conjecture in section 6, read as a one-sign certificate of a
coefficient of the same-size set T² plus a Markov correction, asks the
downstairs measure for a degree the middle coefficient does not provide.
The object that lifts is the half-degree measure on the free set, or
the pair (ν, sν) with |s| ≤ 1 when the forced arcs are used.

Nothing in this section is a statement at a named split prime.

**The general conjecture, WUP-0, WUP-p and the prize remain open.**

## 11. The gluing step over every Galois conjugate: the obstruction is the coupling

Continuation, 2026-11-13. Section 10 worked at the identity embedding.
This section runs the same question over all 16 odd dilations of six
complete sections at N = 32, the setting of BC 33.4, and tests whether the
two halves of the lifting lemma can be solved one after the other. Harness:
`experiments/dyadic_gluing_dilations_audit.py` (numpy, scipy; under a
minute). Place fence: archimedean, characteristic 0. Floating point; grid
2,048 upstairs and 1,024 downstairs; the caveat of section 10 applies: a
feasible point is a certificate up to solver tolerance, an infeasible grid
proves nothing.

Setting: middle coefficient, K = 8, sigma the sign of the mean of G, six
sections drawn with seed 7 outside every open half circle, 96 pairs
(section, dilation).

`[M]` Results.

| question | pairs, of 96 |
|---|---:|
| a certificate exists (all moments 1..8) | 32 |
| feasible with only the even moments imposed | 96 |
| feasible with only the odd moments imposed | 96 |
| symmetric lift exists (section 10.2: free set, degree 4) | 6 |
| a decoupled downstairs measure admits a division of mass | 0 |

Per section the number of certified dilations is 10, 4, 4, 2, 8, 4.

"Decoupled" means: choose nu downstairs on the allowed set, exact to degree
4, without looking at the odd moments, and then ask for a division s of its
mass between the two sheets (|s| <= 1 where both sheets are allowed, forced
elsewhere) that kills the odd moments up to 8. Two choices of nu were
tried, the measure of smallest maximal weight and an average of 30 random
vertices. Neither admits a division at any pair, including the 32 pairs at
which a certificate exists.

`[M]` The mass a measure puts on the forced region: between 0.17 and 0.62
(mean 0.39) for the certificates, and at least 0.46 (mean 0.73) for the
decoupled measures.

`[D]` Reading.

1. Neither half of the lifting lemma is the obstruction. The even
   conditions (the problem one level down) can always be met on these
   samples, and so can the odd ones. Where no certificate is found, what
   fails is meeting both with one measure. The obstruction is the coupling
   between the base and the section, not a property of either.
2. The induction cannot be run in two stages. A measure that is good
   downstairs and chosen without reference to the cover does not lift,
   even when a lift of some other measure exists. The downstairs measure
   has to be chosen for the section it will carry: certificates keep the
   forced mass low, generic measures do not. So the inductive object is
   the pair (nu, s nu) of section 6, taken jointly. This confirms the form
   in which section 10.5 left the question and rules out the weaker
   reading in which nu comes first.
3. The symmetric lift, the one mechanism that is a theorem (section 10.2),
   applies at 6 of 96 pairs. It is not the generic way a certificate
   arises.
4. Two thirds of the conjugates have no certificate on this grid. A proof
   through positive quadrature must therefore select a conjugate, and the
   selection rule is unknown. Every section in the sample has at least
   two.

`[X]` Section 6's gluing conjecture, in the reading "among the measures
downstairs that work, choose one and then correct it on the free set", is
refuted as a procedure by item 2: the correction is infeasible for measures
chosen downstairs first. The conjecture that some pair (nu, s nu) exists is
the positive quadrature conjecture itself and is untouched.

`[C, next]` Two measurable questions. (i) What selects the good
conjugates: compare the 32 with the 64 on the forced-region geometry (arc
lengths of {G G* < 0} against those of the free set). (ii) Whether the
number of good conjugates per section stays positive at N = 64; if it
reaches zero for some section, the positive quadrature conjecture is false
on that grid and must be retested with finer nodes before it is abandoned.

**Nothing here is proved beyond sections 1-10. The positive quadrature
conjecture, quadrature rigidity, WUP-0, WUP-p and the prize remain open.**

## 12. Which conjugates certify, the conjecture at N = 64, and the two-place dichotomy

Continuation, 2026-11-13. Harness for every `[P]`/`[T]` claim below:
`experiments/dyadic_quadrature_refutation_audit.py` (numpy, scipy; about ten
seconds). Place fence: archimedean, characteristic 0, and the first
ramified digit. Floating point for the linear programs; a dual polynomial
is verified on every arc of the carrying set by sampling plus the
Bernstein bound |q'| <= K sum |coefficients|, so a refutation below does
not depend on the grid.

### 12.1 What separates good conjugates

`[M]` Six complete sections drawn with seed 7, middle coefficient, grid
2,048, every odd dilation.

| | N = 32 | N = 64 |
|---|---|---|
| certified conjugates per section | 10, 4, 4, 2, 8, 4 of 16 | 2, 12, 6, 8, 12, 0 of 32 |
| largest wrong-sign arc, good conjugates | 2 or 3 steps of 2pi/N | 3 steps |
| largest wrong-sign arc, bad conjugates | 3 to 6 steps | 3 to 11 steps |
| median of mean(G)/mean(abs G), good / bad | 0.82 / 0.27 | 0.88 / 0.41 |

The wrong-sign set of G is every second gap of the dilated set, since G
changes sign at each point. In both samples every good conjugate has all
its wrong-sign gaps of length at most 3 steps, below the Szego spacing
2 pi/(K+1) (about 3.6 steps at N = 32 and 3.8 at N = 64), and every
conjugate with a wrong-sign gap of 4 steps or more is bad. A gap of 3 steps
occurs on both sides, so the gap is necessary in the sample, not
sufficient. The ratio mean(G)/mean(abs G), a measure of how one-signed G
is, separates with accuracy 0.81 at the best threshold at both conductors.

`[D]` So a good conjugate is one that interleaves the points of T finely
enough that every arc where G has the wrong sign is shorter than a node
spacing of the quadrature. That is a Sturm-type separation condition on
the dilated set, and odd dilations scramble the gaps, which is why only a
minority of conjugates satisfy it.

### 12.2 The positive quadrature conjecture is false at N = 64

`[P]` (verified dual certificates) The sixth section of the N = 64 sample,

    T = {0,1,5,6,7,10,11,12,13,14,15,17,23,24,26,27,28,34,35,36,40,41,
         48,50,51,52,53,54,57,61,62,63},

has no positive quadrature certificate for e_16 at any of its 32
conjugates. For each conjugate the harness exhibits a real trigonometric
polynomial q of degree 16 with mean -1 and q >= 6.36 on the carrying set
{sigma G >= 0}; integrating q against a positive measure exact to degree
16 on that set would give -1. The grid search found no certificate at
2,048, 4,096 or 8,192 points either.

`[P]` Yet e_16(T) != 0: T is a complete section, so v(e_16) = d - 2^4 = 16
by the complete-section law (BC 4), and the harness confirms it exactly.

`[X]` The positive quadrature conjecture (BC 33.4, section 4 above) is
false. The margin is large (no conjugate is close), so this is not a
resolution effect. The archimedean certificate fails exactly on a family
the first 2-adic digit settles for every sign choice.

### 12.3 The two-place dichotomy is also false

`[P]` Modulo 2, a pair-free T reduces to its set of classes V modulo d and
the signs disappear: e_j(T) mod 2 = e_j(x^V) in F_2[x]/(x^d+1), with
x^d+1 = (x+1)^d. If this is nonzero, v(e_j(T)) < d for all 2^|V| sign
choices at once. Call (V, j) the carry regime when it is zero.

`[T]` The carry regime is small: at d = 16, 488 of the 180,241 pairs
(V, j) with |V| >= 4 and 2 <= j <= |V|/2.

`[M]` Over 200 seeded carry-regime instances at N = 32 outside every open
half circle, positive quadrature certified 196.

`[P]` (verified duals and exact arithmetic) Three of the four others are
definite. For

    {0,1,2,3,4,6,10,21,24,25,27,28,29,30},
    {1,2,3,4,7,9,10,12,14,15,16,22,24,27},
    {1,3,11,12,15,16,18,20,22,23,24,25,26,30}

and j = 7: e_7 != 0, its valuation is 22, 24, 24 (at least d = 16, so the
first digit vanishes), and all 16 conjugates have a verified dual of degree
7. The fourth, {0,3,7,8,9,10,12,13,15,17,20,21,22,27} (valuation 20), has
verified duals at 14 conjugates; two are undecided.

`[X]` "Every coefficient is certified either by the first 2-adic digit or
by positive quadrature at some conjugate" is false at N = 32, n = 14.
These coefficients are decided by the second 2-adic digit (valuation
d + 4 to d + 8), which is sign-dependent (the affine layer of BC 12).

### 12.4 Reading: three places, three partial certificates

`[D]` The certificates found so far each live at one place and each fails
on a family that another settles:

| place | certificate | sees signs? | fails on |
|---|---|---|---|
| combinatorial (the two 2-adic trees) | no transversal bijection (BC 31) | no | every cancellation zero |
| ramified, first digit | e_j(V) != 0 mod 2 | no | the carry regime (488 of 180,241 at d = 16) |
| ramified, deeper digits | affine and quadratic layers (BC 12) | yes | unbounded depth (BC 13) |
| archimedean | positive quadrature (BC 33) | yes | complete sections at N = 64 (12.2); some carry-regime sets at N = 32 (12.3) |

Per instance one place suffices, since a nonzero algebraic integer is
nonzero everywhere. A uniform proof needs either one certificate that sees
all places, or a partition of the instances by the place that certifies
them. The examples above say the partition is not by first digit versus
archimedean sign structure. The carry-regime sets of 12.3 are the
smallest instances where the second digit is needed and the archimedean
place does not help: they are the right test bed for any proposed
combination.

### 12.5 What the four hypotheses supply jointly, and a traditional technique to extend

`[D]` The prize's hypotheses (a smooth domain, a split prime, a
Reed-Solomon code, an FRI/AIR protocol) combine into one property. The
domain mu_N is a group; RS[mu_N, k] is the sum of its characters
x^0,...,x^(k-1), so the code is cyclic and its dual is again an interval of
characters; one FRI fold is the quotient by the 2-torsion {+-1}, and maps
RS[mu_N, k] onto two copies of RS[mu_(N/2), k/2]; AIR transition
constraints are invariant under the shift x -> omega x; and at a split
prime every character is F_p-rational, 2 and 1 - zeta are units, and the
kill challenge of a single error lies in the domain (BC 19). In short:
**the code, the protocol and the domain are all equivariant for one
2-group, and at the split prime that group acts by F_p-points.** See also
`notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md`, which reads the same
hypotheses as one polynomial that folds.

The traditional techniques that use exactly "a multiplicative subgroup of
F_p together with an auxiliary polynomial vanishing with multiplicity" are
Stepanov's method (Heath-Brown and Konyagin for subgroups; Kelley and Owen
for sparse polynomials on cosets) and its coding form, the
Guruswami-Sudan interpolation that BCIKS use to prove proximity gaps up to
the Johnson bound. The capacity-achieving extensions (Guruswami-Rudra
folded RS; Guruswami-Wang linear-algebraic list decoding) replace one
evaluation by a block f(x), f(gamma x), ..., f(gamma^(s-1) x) and need the
shift x -> gamma x to have order at least k, so that the shift has distinct
eigenvalues on the message space and the solution space of the
interpolation identity is small.

`[D]` FRI's fold is the degenerate case of that construction: gamma = -1,
order 2, so the shift has two eigenspaces and Guruswami-Wang gives no
bound. On the smooth domain, however, every shift x -> zeta^c x preserves
the domain, so the received word supplies u(zeta^c x) for every c. The
price is agreement: a shifted block agrees with the codeword only where
the whole orbit x, zeta^c x, ... lies in the agreement set A. That loss is
controlled by one invariant, the stabiliser of A in mu_N:

- if A is a union of cosets of mu_M, the shifts by mu_M lose nothing,
  and those are exactly the structured families that attain the known
  attacks (subgroup, reflection and clique families of the campaign);
- if A has trivial stabiliser, every shift costs agreement, and the
  question is whether the gain from distinct eigenvalues exceeds the loss.

`[C, untested]` **Equivariant interpolation dichotomy.** For the fold
pencil of RS[mu_N, k] at a split prime, a Guruswami-Wang-type
interpolation using the shifts by the stabiliser of the agreement set
bounds the number of bad challenges by the structured count plus a term
that decays with the size of the orbit of A. This would be the prize's
"structure plus arithmetic remainder" (WUP) in a form where the remainder
is controlled by an interpolation identity instead of a nonvanishing
statement for each minor. Neither half is proved; the first step is to
write the Guruswami-Wang identity for the 2-interleaved code
(f_e, f_o) on mu_(N/2) with the extra shifts and compute the dimension of
its solution space at N = 16, 32.

`[D]` Fences. The references in this subsection are from memory and must
be checked before citation. The Guruswami-Wang mechanism is a list-size
argument for one received word; MCA asks for a count of challenges along a
line, and the transfer between the two is the step BCIKS perform with
Hensel lifting in the challenge variable. The novelty of the dichotomy
relative to the STIR/WHIR line and to recent capacity results for
random or folded RS codes is unverified.

**The positive quadrature conjecture and the two-place dichotomy are
refuted with verified certificates. Quadrature rigidity, WUP-0, WUP-p and
the prize remain open.**

## 13. The equivariant interpolation step: the shifts help exactly on the stabiliser

Continuation, 2026-11-13, on the conjecture of 12.5. Harness:
`experiments/dyadic_equivariant_interpolation_audit.py` (stdlib, a few
seconds; exact arithmetic over F_97 at N = 16 and F_193 at N = 32). Place
fence: the identities hold over any field containing mu_N, in particular at
the split prime.

Setting: RS[mu_N, k], rate rho = k/N, a received word u on mu_N, gamma in
mu_N of order M, s <= M shifts. For an agreement set A put
A_s = {x : gamma^i x in A for 0 <= i < s}.

### 13.1 Three lemmas

`[P]` **Interpolation.** With D = floor((N - k - s)/(s+1)) + 1 there are
polynomials A_0, ..., A_s, not all zero, deg A_0 <= D + k - 1 and
deg A_i <= D, with A_0(x) + sum_i A_i(x) u(gamma^(i-1) x) = 0 for every x in
mu_N (more unknowns than equations). If f has degree < k and agrees with
u on A, then R_f = A_0 + sum A_i(X) f(gamma^(i-1) X) has degree <= D+k-1 and
vanishes on A_s, so R_f = 0 identically when |A_s| >= D + k. (A_1..A_s are
not all zero: otherwise A_0 vanishes on mu_N with degree < N.)

`[P]` **Eigenvalue lemma.** The h of degree < k with
sum_i A_i(X) h(gamma^(i-1) X) = 0 form a space of dimension at most
(s - 1) ceil(k/M). Proof: divide by the largest power of X dividing every
A_i and let a_i be the constant terms, not all zero. The coefficient of
X^j gives B(gamma^j) h_j = (a combination of h_l, l < j), with
B(y) = sum_i a_i y^(i-1) nonzero of degree <= s - 1. So h_j is free only
when gamma^j is one of the at most s - 1 roots of B, and each root is
gamma^j for at most ceil(k/M) values j < k. The bound is attained (harness,
45 settings). This is the Guruswami-Wang argument; the only change is the
order M of gamma, which on the smooth domain divides N.

`[P]` **Shift cost.** |A_s| >= s|A| - (s - 1)N, with equality possible, and
|A_s| = |A| if A is a union of cosets of <gamma>.

### 13.2 What follows

`[P]` **Aperiodic agreement sets lose.** For a worst-case A the condition
|A_s| >= D + k needs s a - (s-1) N >= (N + s k)/(s+1), that is

    a/N >= (s + rho)/(s + 1).

At s = 1 this is unique decoding, (1 + rho)/2, and it increases with s. So
for agreement sets without a stabiliser, every shift moves the radius away
from capacity.

`[P]` **Periodic agreement sets gain, but the quotient already gives
more.** If A is a union of cosets of <gamma>, the condition is a >= D + k,
that is a/N >= (1 + s rho)/(s + 1) up to O(s/N), which tends
to capacity as s -> M grows, with list dimension at most
(M-1) ceil(k/M), close to k. Lemma 3 of the harness gives a sharper
statement with no interpolation at all: writing f(X) = sum_{r<M} X^r
f_r(X^M), the values of f on a coset of mu_M are an invertible M-point
transform of (f_r(x^M))_r (this uses that M is invertible and mu_M is in
the field: the split prime). So agreement on c cosets of mu_M is agreement
of M interleaved words of degree < k/M at c points of mu_(N/M), and the
codeword is unique as soon as c >= k/M, i.e. a >= k: capacity, exactly.

`[D]` So the equivariant interpolation step closes, negatively. The shifts
of the smooth domain buy agreement only through the stabiliser of the
agreement set. On the stabiliser part the quotient by mu_M does strictly
better, and that part is the campaign's periodic side, already closed with
exact counts (O026 section 116; the M-folded code is the interleaved code
on the quotient). On the aperiodic part the shifts cost agreement. The
conjecture of 12.5 is therefore `[X]`: interpolation over the 2-group
cannot reach the aperiodic remainder, which is the sporadic/arithmetic
layer.

`[P]` **What survives: a defect-tolerant periodic decoder.** If
A ⊇ P minus E with P a union of cosets of <gamma>, then |A_s| >= |P| - s|E|,
and the interpolation radius holds whenever |P| - s|E| >= D + k. This is a
decoding statement of the shape of the campaign's gap conjecture (O2Z,
"periodic up to a census-free defect"): agreement sets that are periodic
up to a small defect are decoded by the shifts; it says nothing about sets
far from periodic.

### 13.3 Answers recorded with this section

`[D]` *Are the obstructions of section 12 related to the prime?* No. The
refutations of 12.2 and 12.3 are statements in characteristic 0 (elements
of Z[zeta] and real trigonometric polynomials). The campaign separates
three layers: structure (coset and dihedral families, characteristic 0),
sporadics (characteristic 0; O026 sections 214-224: "small-prime
coincidences", i.e. associate relations between numbers of small, mostly
2-power, norm, Conjecture U), and the prime (accidents modulo p, WUP-p).
The uncertified zeros of BC 31.3 cancel through (1-i)^2 = -2i, an associate
relation between 2-power-norm numbers: they are the sporadic layer, seen
from the minor side.

`[D]` *Are the sporadics explained at the horizon?* Partly, per the
campaign's records: at (N, size) = (32, 14) the e_7 zero set is 93.05%
structured or lifted from N = 16 (O026 sections 214, 217, 220), 5.50%
cosets, and 1.45% (10,496) sporadic, and the sporadic count grows like
2^(0.36 N) (section 198). The sporadics are associate coincidences, not
lifts. Every isolated two-column zero found contains an antipodal pair:
there are no pair-free sporadics in range (conditional note 9.37). The
minor-side census at N = 32, size 5, which tests whether new
non-symmetry cancellation zeros first appear at N = 32, is reported in 13.4.

`[D]` *Can the structural part be proved, leaving the prime aside?* Not in
the form of a classification: the characteristic-0 zero set contains a
sporadic layer of exponential size, and the pair-free nonvanishing
conjecture is the corner of WUP-0 with no symmetry (BC 25, Direction 2).
What is proved structurally: the transversal expansion and tree zeros
(BC 31), the periodic side (O026 116), complete sections and the
first-digit criterion (BC 4, 12.3 above), zeros of fixed-degree windows
nearly coset-closed (O026 206, 211), and the stabiliser decomposition of
this section. The provable target is an inequality: the aperiodic layer of
any pencil is bounded, the form O026 202 already adopted for Conjecture A.

`[D]` *What else the smooth domain, split prime and order 2 offer,
unused so far.*

1. Square roots inside the field. At BLS12-381 r, 2^32 divides r - 1, so
   mu_N sits in a 2-tower of length 32 in F_r: every domain point and every
   kill challenge has square roots in F_r. Folding has an inverse
   (unfolding) inside the field. Pull-back monotonicity (O026 176) uses the
   tower downward only.
2. Inversion x -> 1/x preserves mu_N and reverses coefficients
   (e_j <-> e_(n-j) e_n): the reflection symmetry. With x -> -x it
   generates a Klein four-group acting on every pencil; the dihedral
   families are its fixed points. A count by orbits under this group is
   available at the split prime, where both maps are F_p-rational.
3. The Graeffe identity G G* = 2^(-n) G_(T^2)(2 phi) and its finite-field
   form E_T(z) E_T(-z) = E_(T^2)(-z^2) are exact at the split prime: the
   norm from level N to level N/2 is computed inside F_p, which gives one
   multiplicative equation per level on any bad challenge.
4. The kill challenge of a single error is a domain point (BC 19), so the
   bad challenges of the fold pencil generated by singles are
   F_p-points of mu_N itself, a set of size N, before any counting.

None of these is developed here.

### 13.4 Horizon census for minors

`[T]` Exhaustive census of BC 31 at N = 32, size 5, every pair (T, B)
with 0 in both (990,046,225 pairs; `experiments/binary_carry_kernel_symmetry_census.c`
split over eight processes, then the rules of
`experiments/binary_carry_kernel_symmetry_audit.py` on the dumped zeros;
scratch run of 2026-11-13, several hours):

| | count |
|---|---:|
| zeros | 51,697,425 |
| fail Gale-Ryser at some level | 49,521,425 |
| pass Gale-Ryser, no transversal bijection (tree) | 640,000 |
| cancellation zeros (transversals exist) | 1,536,000 |
| of which certified by one butterfly stage (E) | 1,536,000 |
| not certified | 0 |

Of the cancellation zeros, 1,126,400 are primitive at conductor 32 (rule R
does not reduce them) and 409,600 reduce. All are certified by (E): one
butterfly stage, on the row or column side, leaves only terms with a factor
that is a zero at conductor 16.

`[D]` Answer at this size: no new kind of zero first appears at N = 32.
Every size-5 zero at N = 32 is a tree zero or descends in one stage to a
zero at the horizon N = 16, as at N = 16 itself (BC 31.3, size 5: 12,800
cancellation zeros, all by (E)). The non-symmetry (associate) cancellations
of BC 31.3 begin at size 6 at N = 16; whether size 6 at N = 32 contains
zeros not descending to N = 16 is the next census (about 1.1 x 10^10
pairs; not run).

**The equivariant interpolation conjecture of 12.5 is retracted with a
proof of why it cannot reach the aperiodic layer. Quadrature rigidity,
WUP-0, WUP-p and the prize remain open.**

## 14. The four levers of 13.3: what the repository already has, and the fold kill map

Continuation, 2026-11-13. Each lever of 13.3 item list was checked against
the repository before any work. Harness for the new material (14.2):
`experiments/dyadic_fold_kill_audit.py` (stdlib, a few seconds; exact
arithmetic over F_97 at N = 16 and F_193 at N = 32).

### 14.1 Levers 1-3 were already developed

`[audit]` *Square roots and the tower upward.* `notes/CONJECTURES_A_B_STRATEGY_20261020.md`
("the structural features of r", "the octaves as a symmetry", "transfers
to easier domains") records 2^32 | r - 1, reads the tower as the
cyclotomic Z_2-extension, and concludes that a larger domain does not
help: pull-back transports every horizon attack upward, so safety on
mu_(2^32) is at least as hard as on mu_256. Its polyphase-apolar lemma
already uses the square roots (half fibres P_H(z) = prod (z - s_y sqrt y),
the Pell equation A_H^2 - y B_H^2 = sigma_H). The one item it marks untried
is the transfer operator of the doubling map (Ruelle), for correlations
between levels. Nothing is added here.

`[audit]` *The Klein four-group.* Round note sections 178-184 (the Klein
family on the level-2 line is one product torsion coset per even size; its
exact distinct-challenge count at (64, 32, 3) is 2^30.65; the challenge
factors over orbits as cyclotomic numbers over a dipole sum), Ethereum note
12.10 (the mixed stratum of reflections and antipodes), and the alphabet
law of `notes/FOLD_UNFOLD_TOWER_20261021.md` section 0 item 5, where the
Klein-even orbit polynomial 1 + Y + Y^2 gives the attack constant
c*(1/2) = (5/2) log_2 3. The Klein group is the isotropy of the extremal
structured family; it is used on the attack side, and orbit counting under
it is how those counts were obtained. Nothing is added here.

`[audit]` *Graeffe per level.* The fold law (fold/unfold note 0.4), the
identity E_T(z) E_T(-z) = E_(T^2)(-z^2) (conditional note 9.37), the norm
form prod over omega in mu_M of P_H(omega z) = sigma_H(z^M) (polyphase-apolar
lemma), and the Graeffe descent for fixed-degree windows (round note 206).
Nothing is added here.

### 14.2 Lever 4: the kernel of the fold and its kill values

Only BC 19 mentioned the kill challenge. Fold at challenge z:
fold_z(e)(x^2) = (e(x) + e(-x))/2 + z (e(x) - e(-x))/(2x), on mu_N at a split
prime.

`[P]` **Kernel.** fold_z(e) = 0 if and only if e(x) = lam(x^2)(x - z) for a
function lam on mu_(N/2). Proof: write e = E_e(X^2) + X E_o(X^2) on each
fibre; fold_z(e) = E_e + z E_o vanishes iff E_e = -z E_o, i.e.
e = E_o(X^2)(X - z).

`[P]` **Kill value.** On a fibre {x, -x} carrying a nonzero error (c_1, c_2),
the folded error vanishes at exactly one challenge in F_p ∪ {inf}:

    kappa = x (c_2 + c_1)/(c_2 - c_1)        (inf if c_1 = c_2).

With rho = c_2/c_1 this is kappa = x C(rho), C(rho) = (rho+1)/(rho-1) the
Cayley transform, an involution of the projective line. A single error
(rho = 0 or inf) has kappa = -x or x: a point of the domain.

`[P]` **Drop count.** Fix a codeword H and the residual r = u - H. The
number of erroneous fibres of fold_z(r) equals that of r minus the number
of fibres with kappa = z. Consequently:

(a) if no fibre has both points wrong, the count drops by at most one, and
    only at challenges z in mu_N;
(b) the challenges at which the count drops by at least m number at most
    F/m, F the number of erroneous fibres.

(b) is the FRI distortion count of Ben-Sasson, Bentov, Horesh and Riabzev
(from memory; verify), with the kill values named. The new reading is (a)
at the split prime.

`[D]` **What (a) says at the prize.** Relative to any one codeword, the
single errors of the residual make bad challenges only inside mu_N: at most
N values of p, a probability of at most N/p, about 2^(-220) at BLS12-381 r
with N up to 2^32. So the fold's bad challenges outside the domain have
exactly two sources:

1. fibres where both points are wrong (the paired layer), each contributing
   one kill value x C(rho), arbitrary in F_p; a drop of m at z needs m
   paired fibres with c_2/c_1 = (z + x)/(z - x), one projective condition
   per fibre;
2. codeword switching: fold_z(u) may be closer to a codeword that is not
   fold_z(H) for the codeword H nearest to u.

`[T]` Switching happens below the prize's scale: at N = 16, k = 4 over
F_97, a word u at distance 6 from its unique nearest codeword H (RS[16,4]
has distance 13) folds at z = 74, outside mu_16, to a word at distance 5
from RS[8, 2] but 6 from fold_z(H).

`[D]` Relation to the layer tower. BC 19 found that singles are what is
new at each level of the locator tower. At the fold challenge the roles
reverse: singles are harmless (they kill only domain challenges) and the
paired layer carries all the freedom of the kill map. So the prize's
content at one fold, beyond the classical unique-decoding count, is
codeword switching, which is the list-decoding statement (mutual
correlated agreement) itself, plus coincidences of the Cayley images of
paired fibres. This is a precise localisation, not a bound.

### 14.3 Verdict on the four levers

`[D]` Levers 1-3 were developed by earlier sessions with explicit verdicts
(1: no help, larger domains are harder; 2: the extremal structured family;
3: the fold and norm laws everywhere). Lever 4 gives an exact statement at
the split prime (singles kill only domain challenges) and reduces one fold
to codeword switching plus paired-fibre coincidences. None of the four
supplies an inequality for the aperiodic layer. The untried item recorded
by the earlier session, the transfer operator of the doubling map, remains
untried.

**No new bound. WUP-0, WUP-p and the prize remain open.**

## 15. The transfer operator of the doubling map

Continuation, 2026-11-13: the item that `notes/CONJECTURES_A_B_STRATEGY_20261020.md`
("the octaves as a symmetry") recorded as untried, the transfer operator
of the doubling map, used for correlations between levels. Prior mentions
in the repository: `notes/ORCH_the_lp_ladder.md` and
`notes/ORCH_the_fifth_moment_architecture.md` set transfer operators aside
because they compute averages and the prize is a maximum;
`notes/WHAT_IS_HARD_20260813.md` proposes a tree transfer operator on a band
of scales; `notes/hmax_is_probably_3_and_the_techniques_that_could_work.md`
lists it beside reflection positivity. None computes with it. Harness:
`experiments/dyadic_transfer_operator_audit.py` (stdlib, about ten
seconds). Census: `experiments/dyadic_level_correlation_census.c` (exhaustive
over all 2^32 subsets of mu_32, about ten minutes per prime; numbers below
are from scratch runs at p = 97, 193, 257, 353 and at 998244353 as a
characteristic-0 stand-in).

### 15.1 Three exact identities

`[P]` **The FRI fold is a weighted transfer operator.** On mu_N at a split
prime,

    fold_z(e)(y) = sum over x^2 = y of g_z(x) e(x),     g_z(x) = (x + z)/(2x).

This is the Ruelle-Perron-Frobenius operator of x -> x^2 with potential
g_z. The kill value of a single (section 14) is the zero of the potential.

`[P]` **Geometric challenges telescope to evaluation.** With challenges
z, z^2, z^4, ..., the product of potentials along a backward orbit is

    prod_i g_(z^(2^i))(x^(2^i)) = (1 - z^N) x / (N (x - z)),

because prod (x^(2^i) + z^(2^i)) = (x^N - z^N)/(x - z) and x^N = 1. So the
full fold is the barycentric formula: for e the values of a polynomial f of
degree < N it returns f(z). General challenges replace the Cauchy kernel by
a product of potentials.

`[P]` **The unweighted operator is nilpotent on mean-zero functions.** For
z = 0 the operator averages over fibres; it sends x^k to y^(k/2) for k even
and kills odd k, so it kills x^k after v_2(k) + 1 steps. Under the uniform
measure, correlations between levels vanish exactly except at resonant
frequencies. The spectral gap is infinite and contains no information: the
content cannot be in the Haar average, consistent with the repository's
earlier verdict.

### 15.2 Where the content is: the counting recursion

The repository's central count is the number Z_N(h, t) of t-subsets A of
mu_N with p_1(A) = ... = p_h(A) = 0 in F_p (equivalently e_1 = ... = e_h = 0
for h < p; the fold/unfold note, section 0 item 1, for the model line).

`[P]` **Split by the doubling map.** Let B be the image multiset of A under
squaring: pairs {x, -x} in A give points of multiplicity 2, singles give
points of multiplicity 1. Then p_(2j)(A) = p_j(B), and for odd j,
p_j(A) = sum over singles y of s_y w_y^j, w_y a fixed square root of y and
s_y = +-1 the sign of the chosen root. Hence, with E_h(B) the even
conditions and G_h(B) the number of sign vectors meeting the odd ones,

    Z_N(h, t) = sum over images B with E_h(B) of G_h(B),

and the Fourier identity (checked exactly in the harness)

    G_h(B) = 2^|S| p^(-h') sum over xi in F_p^h' of prod over y in S of cos(2 pi xi.v_y / p),

h' the number of odd j <= h, v_y = (w_y^j)_(j odd), S the singles of B. This
is the transfer operator of the count: one level is the even recursion on
the image, times the step operator of a signed random walk on F_p^h'.
(The split itself is round note 209's "odd power sums see only the
singles"; the Fourier form of the odd factor is the step that is new.)

`[P]` **Characteristic 0.** There the odd factor is the indicator of "no
singles" (a vanishing sum of 2-power roots of unity is a union of
antipodal pairs, Lam-Leung), so Z_N(h) = Z_(N/2)(floor(h/2)) on pair-closed
sets: the recursion is exact and every zero is structural.

### 15.3 Measurement: the levels decorrelate for accidents

`[T]` Exhaustive over all subsets of mu_32, sizes 6 to 26. The
characteristic-0 counts (structural zeros, present at every prime) are
238 sets meeting both the odd and the even conditions for h <= 3, and 14
for h >= 4. Removing them, the joint accidental count is compared with the
prediction that the odd and even conditions are independent apart from
structure, sum over t of (O_t E_t - O0_t E0_t)/C(32, t):

| p | h = 2 | h = 3 | h = 4 |
|---|---|---|---|
| 97 | 455,488 / 456,589 (1.00) | 6,336 / 6,290 (1.01) | 160 / 72 (2.2) |
| 193 | 116,256 / 115,560 (1.01) | 768 / 824 (0.93) | 0 / 5.8 |
| 257 | 65,344 / 64,954 (1.01) | 128 / 389 (0.33) | 0 / 3.2 |
| 353 | 31,936 / 35,392 (0.90) | 160 / 182 (0.88) | 0 / 0.9 |

(observed / predicted (ratio)). Counts come in rotation orbits of up to 32
sets, so a prediction of 72 is about two orbits; the h = 4 column is within
orbit-level noise. The one significant deviation is p = 257, h = 3: four
orbits against about twelve. 257 = 2^8 + 1 is a Fermat prime, 2 has order
16 in F_257, so mu_32 contains small integers and short relations are
favoured or suppressed; this is the "digital prime" resonance that
`CONJECTURES_A_B_STRATEGY` found at 65537 for collisions.

`[D]` Reading. Correlation between levels is structure, and only
structure, in this range: the characteristic-0 zeros satisfy the
conditions at every level at once, and the accidents at one level are
independent of the inherited conditions, except at a digital prime. This
is the decorrelation that the untried item asked for, measured at one
conductor.

### 15.4 What a proof along this line needs

`[D]` By 15.2, decorrelation is a statement about G_h(B) uniformly over
images B: the cosine-product sum over xi != 0 must be small compared with
its xi = 0 term for all but a controlled set of images, the controlled set
being the structured ones. This is a Halasz-type (inverse Littlewood-
Offord) estimate in F_p for signed sums of points on the odd moment curve
w -> (w^j)_(j odd), with the w_y running over subsets of mu_(2N).

Two facts available now:

- `[P]` No exact resonance once |S| > h. For xi != 0 the odd polynomial
  sum_j xi_j w^j has at most h roots, so xi.v_y = 0 for at most h of the
  singles. A Halasz bound needs more: few y with xi.v_y close to 0 modulo p
  in the sense of ||xi.v_y / p||.
- `[D]` For complete subgroups the needed equidistribution is the
  Bourgain-Glibichuk-Konyagin bound for exponential sums over
  multiplicative subgroups of size p^epsilon (from memory; verify), which is
  the sum-product input the fold/unfold note (section 0 item 8) already
  named for Conjecture B. For the subsets S that arise, the estimate must
  fail exactly on structured S (cosets, reflections) and on digital primes.

`[C]` **Level decorrelation.** For every image B outside an explicit
structured family, G_h(B) = 2^|S| p^(-h') (1 + O(p^(-c))) with c > 0
depending only on h/|S|, at every prime p with N | p - 1 that is not
digital at conductor N. With the exact recursion of 15.2 this would give
Z_N(h, t) = (structural count) + C(N, t) p^(-h) (1 + o(1)) level by level,
which is Conjecture B for the model line. It is not proved.

`[D]` Fences. The identities of 15.1 and 15.2 are exact. The decorrelation
is measured at N = 32 with p <= 353, where C(32, t)/p^h runs from about 1
to 10^5; the prize is at C(N, t) close to p with N up to 2^32 and
p about 2^255. The model line is not every line (round note
retraction of 2026-10-25). Digital primes must be excluded explicitly, and
BLS12-381 r is not digital at conductor 256 (fold-clock note section 60,
as cited in `CONJECTURES_A_B_STRATEGY`).

**Exact identities and a measured decorrelation; no bound. WUP-p, the
prize and Conjecture B remain open.**

## 16. Level decorrelation: the per-image form is false, the averaged form is a theorem, and where it stops

Continuation, 2026-11-14, on the conjecture of 15.4. Harness:
`experiments/dyadic_newton_jensen_audit.py` (stdlib, about half a minute).
Place fence: everything is over F_p with N | p - 1; nothing is
characteristic 0 except where stated.

Notation. D = mu_N in F_p, h < N, xi in F_p^h, f_xi(x) = sum_{j<=h} xi_j x^j,
e_p(a) = exp(2 pi i a/p),

    W_xi = sum over x in D of e_p(f_xi(x))        (window Weyl sum),
    Z_t  = #{A in D : |A| = t, p_1(A) = ... = p_h(A) = 0},
    omega = max over xi != 0 of |W_xi| / N.

Z_t is the count of 15.2 (for h < p the power-sum and elementary-symmetric
conditions agree, by Newton's identities).

### 16.1 Retraction of the per-image form

`[X]` 15.4's conjecture asserted G_h(B) = 2^|S| p^(-h') (1 + O(p^(-c))) for
every non-structured image B. It is false as stated. G_h(B) is a
non-negative integer, and at the horizon C(N, t) ~ p^h the main term
2^|S| p^(-h') is below 1 (|S| <= t and 2^t < p^(h/2) there), so for most
images G_h(B) = 0 against a positive main term, and for the others G_h(B)
>= 1 is far above it. Equidistribution per image can only hold when
2^|S| is much larger than p^h', and even then it fails for images whose
singles are chosen to make one odd polynomial f_xi small on them. What can
be true is a statement about the sum over images, which is Z_t itself.

### 16.2 The Newton-Jensen formula

`[P]` By orthogonality, Z_t = p^(-h) sum over xi of S_t(xi), with
S_t(xi) = [u^t] P_xi(u) and P_xi(u) = prod over x in D of (1 + u e_p(f_xi(x))),
since sum_j xi_j p_j(A) = sum over x in A of f_xi(x). Taking logarithms
(Newton's identity for the power sums of the unit vectors e_p(f_xi(x))),
for |u| < 1

    log P_xi(u) = sum over k >= 1 of (-1)^(k+1) u^k W_(k xi) / k,

because sum over x of e_p(f_xi(x))^k = W_(k xi). So the generating function
of every coefficient is the exponential of a series in Weyl sums of the
multiples of xi. For xi = 0 it is (1+u)^N; Jensen's formula says the
geometric mean of |P_xi| over a circle |u| = r < 1 is exactly 1 for every
xi, so the coefficients of P_xi are small exactly when the Weyl sums are.

The level structure of 15.2 is visible inside W. Splitting
f_xi = f_odd + f_even with f_even(x) = g(x^2),

    W_xi = sum over y in mu_(N/2) of e_p(g(y)) . 2 cos(2 pi f_odd(w_y)/p),

the Weyl sum of the inherited part one level down, weighted by the odd
part. Level decorrelation in the averaged sense is the smallness of these
weighted sums.

### 16.3 Theorem (averaged level decorrelation)

`[P]` Let omega* = max(omega, 1/p) and suppose omega* <= 1/2. Then for every
0 <= t <= N,

    |Z_t - C(N, t)/p^h| <= exp(1 + omega* N log(e/omega*)).

Proof. By complement (p_j(D) = 0 for 1 <= j <= h < N, so Z_t = Z_(N-t)) take
t <= N/2. For xi != 0 and r = 1 - omega*, Cauchy's estimate and 16.2 give

    |S_t(xi)| <= r^(-t) max over |u| = r of |P_xi(u)|
              <= r^(-t) exp(sum over k of r^k |W_(k xi)| / k).

If p does not divide k then k xi != 0 and |W_(k xi)| <= omega N; if p divides
k then W_(k xi) = N. Hence the exponent is at most
omega* N log(1/(1-r)) + (N/p) log(1/(1-r^p)). With r = 1 - omega*:
r^(-t) <= exp(2 omega* t) <= exp(omega* N) (as -log(1-w) <= 2w for w <= 1/2 and
t <= N/2); log(1/(1-r)) = log(1/omega*); and r^p <= exp(-p omega*) <= 1/e, so
the last term is at most (N/p) log(e/(e-1)) < 1. Finally
|Z_t - C(N,t)/p^h| <= p^(-h) sum over xi != 0 of |S_t(xi)| <= max over
xi != 0 of |S_t(xi)|.

`[P]` An averaged version that does not need a uniform omega: for every
0 < r < 1 and t <= N/2,

    |Z_t - C(N,t)/p^h| <= e r^(-t) . p^(-h) sum over xi != 0 of exp(log(1/(1-r)) |W_xi|).

Proof: as above, then apply convexity of exp to the weights
(r^k/k)/log(1/(1-r)) over k with p not dividing k, and use that xi -> k xi
permutes the nonzero xi. So the count is controlled by one exponential
moment of the window Weyl sums.

### 16.4 What the Weyl sums are, and the barrier

`[P]` **Gaussian up to order h.** For 1 <= m <= h with m < p,

    p^(-h) sum over all xi of |W_xi|^(2m) = #{(x, y) in D^m x D^m : y is a rearrangement of x} <= m! N^m,

because equal power sums of order 1..m determine a multiset of size m
(Newton's identities, m < p). This is exactly the moment sequence of a
complex Gaussian of variance N, up to order h.

`[P]` **Barrier.** If p >= N^2 and 1 <= m <= min(h, N - 1), then

    omega >= (m! N!/(N-m)! / 2)^(1/(2m)) / N   >=   sqrt(m (N - m)/(e N^2)) . 2^(-1/(2m)).

Proof: the sum over xi != 0 of |W_xi|^(2m) is p^h R_m - N^(2m), with
R_m >= m! N!/(N-m)! the rearrangement count; and N^(2m) <= p^m <= p^h, so
the maximum of |W_xi|^(2m) over xi != 0 is at least R_m - 1 >= R_m/2.

`[D]` Consequence for the prize. Take m = min(h, N/2). Then
omega >= sqrt(min(h, N/2)/(2eN)) up to the factor 2^(-1/(2m)), and the error
in 16.3 is at least exp(c sqrt(hN)) for an absolute c > 0. At the prize,
h log p is close to log C(N, t) (the horizon), so h is about N H(delta)/log p, a
fixed fraction of N, and the error exp(Theta(N)) exceeds the main term
C(N,t)/p^h, which is 2^(margin) with margin a few bits. So 16.3 proves the
count equals its random model only for

    h log p <= log C(N, t) - omega* N log(e/omega*),

a deficit of order sqrt(hN) nats below the horizon. This is a barrier for
every argument that bounds |S_t(xi)| one frequency at a time (the triangle
inequality over xi): with about p^h frequencies, extreme values of W_xi
are a constant fraction of N. The averaged form of 16.3 does not escape it
either, since its weight exp(log(1/(1-r)) |W_xi|) is dominated by the same
extreme values. The harness checks the barrier at (N, p, h) = (8, 97, 2),
(8, 97, 3), (16, 257, 2): the true omega is 0.95, 0.96, 0.76.

`[D]` What this establishes. Level decorrelation holds, as a theorem, in
the averaged form and away from the horizon: the count of sets with h
vanishing power sums is C(N,t) p^(-h) up to an additive
exp(omega N log(e/omega)), for every N, p, h, t, with omega the maximal
normalised window Weyl sum over mu_N. With square-root cancellation
(omega about N^(-1/2)) it would give the count up to exp(O(sqrt(N) log N)),
an asymptotic threshold delta* = 1 - rho - o(1) for the model line; the
moment barrier shows that over p^h frequencies square-root cancellation is
not available uniformly. At the horizon, where the prize is decided to a
few bits, any proof must use cancellation between frequencies, not bounds
for each. That is the conclusion `CONJECTURES_A_B_STRATEGY` reached by
another road ("a single-field proof needs an exact identity, the analogue
of the theta transformation ... not averaging"); 16.3-16.4 make it a
theorem about this method.

**Theorem 16.3 and the barrier 16.4 are proved. The per-image conjecture
of 15.4 is retracted. Level decorrelation at the horizon, Conjecture B and
the prize remain open.**

## 17. A proposed closing mechanism (theta on the ideal lattice), tested and falsified; the counts are Poisson in orbits

Continuation, 2026-11-14. Harness: `experiments/dyadic_theta_orbit_audit.py`
(numpy, a few seconds). Place fence: F_p with N | p - 1; the lattice is in
the coefficient embedding of Z[zeta_N].

### 17.1 The proposal

`[P]` Write the signed-singles vector of A as c in {-1,0,1}^d, d = N/2,
c_v = 1_A(v) - 1_A(v + d). For odd j, p_j(A) = sum_v c_v g^(jv), so the odd
conditions say exactly that c lies in the lattice

    a = {C in Z^d : C(g^j) = 0 mod p for odd j <= h} = prod over j of (p, zeta - g^j),

of index p^h'. This is O3's ternary-vectors-in-a-prime-ideal (TIV)
formulation. The frequencies xi of section 16 are the dual lattice a*
modulo Z^d, w(xi) = (f_xi(g^v)/p mod 1)_v, and the ternary count of weight s
is exactly

    T_s = p^(-h') sum over w in a*/Z^d of e_s(2 cos 2 pi w_v).

`[C, proposed]` Section 16 showed that a proof must use cancellation
between frequencies. The classical source of such cancellation is the theta
transformation on a lattice. The proposal: the deviation of T_s from the
random model C(d, s) 2^s p^(-h') is carried by the few shortest vectors of
a* (the structured frequencies), and the remaining terms cancel to
square-root size, so a proof needs only the successive minima of a and a*.

### 17.2 The test

`[T]` N = 32, J = (1, 3), every prime p = 1 mod 32 below 1500 (scratch run),
and in the harness p = 97, 193, 257, 353:

- there are no short dual vectors: the shortest nonzero w has torus length
  0.53 to 0.69 at every prime (the largest possible is 2);
- the 128 shortest dual vectors do not carry the deviation: at s = 8 the
  deviation is -62.2, -56.5, -17.9, -26.4 at p = 97, 193, 257, 353 and the
  128 shortest dual vectors give +7.2, -14.8, -12.6, -13.2;
- the sum of absolute values of the terms is about 800 at s = 8, against
  deviations of order 10.

`[X]` The theta mechanism is false here. The deviation is not concentrated
on short dual vectors, because there are none, and no truncation of the
dual sum captures it.

### 17.3 What the counts are instead

`[T]` Every T_s with s >= 1 is a multiple of 32: rotation c -> zeta c (a
negacyclic shift of the coefficients) preserves a and acts freely on the
nonzero ternary vectors in it. So T_s = 32 k_s with k_s the number of
orbits.

`[M]` The orbit counts are Poisson at the random-model mean
lambda = C(d, s) 2^s / (32 p^2): over all entries with lambda >= 0.3 at the 14
primes, sum of (k - lambda)^2/lambda is 15.8 over 13 entries; at the four primes
of the harness, 13.7 over 11. Examples: p = 97, s = 8, 9 orbits against
10.9; p = 193, s = 8, 1 against 2.8; p = 449, s = 8, 1 against 0.5.

`[D]` Reading. At the horizon the accidental count is a Poisson variable in
the orbits of the smooth domain's own symmetry, with the random-model mean.
Its deviation from the mean is counting noise at the scale of one orbit,
which no identity in the frequencies can remove: an exact formula (Fourier
or theta) reproduces the noise but cannot make it small. Together with
16.4 this rules out the analytic route to a bits-exact horizon statement,
for this count.

### 17.4 Revised intuition for the closing mechanism

`[D]` What the measurements now support, in order:

1. Count orbits, not sets (Burnside). The symmetry group of the smooth
   domain (rotations, and the dihedral and Klein isotropy of the fold/unfold
   note's alphabet law) acts on bad configurations. Configurations with a
   nontrivial stabiliser H are counted exactly on a quotient alphabet; this
   is the structured layer and the alphabet law already computes its
   constant c*(rho).
2. Free orbits behave like the random model, as Poisson variables (17.3;
   level decorrelation for accidents, 15.3). Their expected number at the
   prize is far below one per line at the safety rung.
3. A per-line deterministic upper bound for free orbits cannot come from
   counting (point 2 is noise of size one orbit). It has to come from
   algebra: the bad challenges of a fixed pencil are the roots of the
   resolvent R_P of BC 29, a polynomial over F_p whose degree is the number
   of distinct bad challenges. The task is then to bound deg R_P by the
   structured count plus a constant, uniformly over pencils. This is a
   degree statement (Bezout along the fold tower, the "kernel descent with
   halving windows followed by Bezout at the base" of O026 section 111),
   not an equidistribution statement.

`[C]` So my current intuition: the elegant closing proof is a degree bound
for the challenge resolvent, computed through the fold tower with the
isotropy strata removed exactly, and it uses the split prime only to make
the resolvent a polynomial over F_p with all roots in the field. This is
the campaign's (S1) / Bezout route; the measurements of sections 15-17
say why the analytic routes (Fourier, transfer operator, theta) cannot
replace it at the horizon. It is not tested here; the first test is the
degree of R_P along one fold step, at N = 16 and 32, against the number
of free orbits of bad configurations.

**The theta mechanism is falsified; orbit counts are Poisson at the
random-model mean. The prize is not proved.**

## 18. Testing the core of 17.4 on lines: three layers, and the residual is the dimension count

Continuation, 2026-11-14. The claim of 17.4, per line: the distinct bad
challenges are the structured ones plus a small number of free ones, and a
degree-type count, not a frequency count, bounds the free ones. Tested
directly on lines of RS[mu_16, 8] with a = 3 recurrence checks and t = 5
errors, the horizon cell (C(16,5)/p^2 = 0.46 at p = 97, 0.12 at p = 193).
Harness: `experiments/dyadic_line_structure_audit.py` (stdlib, under a
second). Search script: `experiments/dyadic_line_residual_search.py`
(numpy; about 25 minutes per prime; runs reported below).

Definitions. A line is a pair of syndrome vectors (u, v) in F_p^8. An error
set T (|T| = 5) is bad at z if K_T(u + z v) = 0 and K_T v != 0, K_T the
recurrence checks of prod_{x in T}(X - x). T is free if no map
x -> zeta^c x^(+-1) (the dihedral group) fixes it. Generic lines: the
Grassmannian Gr(2, 8) has dimension 12 and each incidence has codimension
a - 1 = 2, so a generic line meets at most 6 error sets; lines through 5
prescribed incidences (T_i, z_i) are found by linear algebra.

### 18.1 First test: falsified as stated

`[M]` Hill-climbing over lines through 5 prescribed free incidences, to
maximise the number of distinct bad challenges coming from free sets: the
maximum is 14 at both p = 97 and p = 193, against at most 3 on 300 random
lines and a dimension count of 5-6. Equal maxima at two primes point to
characteristic-0 structure, not accidents.

`[T]` The 14-line found at p = 193 has bad sets: all six 5-subsets of
S_A = {2,4,7,8,a,f}, all six 5-subsets of S_B = {5,6,7,8,b,d}, and two
others. Every one has trivial dihedral stabiliser.

### 18.2 The missing layer: hidden codewords (sunflowers)

`[P]` If u and v are syndromes of errors supported on one set S with
|S| = t + 1, then u + z v is the syndrome of an error on S, and that error
loses one point exactly at the kill value z_x = -e_u(x)/e_v(x) of section
14. So every t-subset of S is bad, at the |S| kill values: t + 1 bad
challenges from free sets. If c is a codeword supported on S_A u S_B
(here 10 points; it is a degree-7 polynomial vanishing on the other six),
splitting c = e_A - e_B with e_A on S_A and e_B on S_B gives errors with
equal syndromes. Doing it twice gives a line with both sunflowers, 2(t+1) =
12 bad challenges. The harness builds such lines at p = 97 and 193 and
checks all 12 five-subsets bad, every one free. (A single sunflower gives
exactly its kill values: 6 at p = 193, 5 at p = 97 where two coincide.)

`[D]` This is the hidden-codeword mechanism of O026 section 118 seen per
line: a line whose generators lie within t + 1 of L codewords carries
about L(t+1) bad challenges. It is a list-decoding phenomenon with
polynomial size, harmless at the prize, where only counts near
eps* |F| = 2^127 matter. The stabiliser classification of 17.4 missed it,
because these sets are free.

### 18.3 Second test: the residual

`[M]` Removing bad challenges explained by stabilisers or by sunflowers
(three or more bad 5-subsets of one 6-set), the search maximises the
residual:

| p | lambda = C(16,5)/p^2 | residual maximum | final values over restarts |
|---|---:|---:|---|
| 97 | 0.46 | 10 | 7: 30, 8: 25, 9: 3, 10: 1 (60 restarts) |
| 193 | 0.12 | 7 | 6: 26, 7: 13 (40 restarts) |

`[D]` Against the model "5 prescribed incidences plus Poisson(lambda)
accidents", with about 9,000 lines visited at p = 97 and 6,000 at p = 193,
the expected maxima are about 5 + 4 to 5 and 5 + 2. The observed values fit.
A residual line at p = 97 with value 8 has its 5 prescribed sets plus 3
extras with no common 6-set and distinct challenges.

### 18.4 What the test supports

`[D]` Per line at the horizon cell, the bad challenges split into three
layers, each with its own counting law:

1. stabiliser structure (dihedral and Klein isotropy): exponential
   families, counted on quotients by the alphabet law;
2. hidden codewords (sunflowers): about L(t+1) per line, L the list size of
   the line's generators at radius t + 1; polynomial;
3. the residual: the dimension count 2(D-2)/(a-1) of the Grassmannian,
   plus Poisson(lambda) accidents.

Layer 3 is what a degree bound has to control. The measured maximum is
the dimension count plus a Poisson tail, with nothing systematic beyond it
at two primes. The dimension count is a degree statement (how many
codimension-(a-1) incidences a 2-plane can meet). This supports 17.4's
claim that the per-line bound is algebraic.

`[D]` Fences. One cell (N = 16, rate 1/2, a = 3), two primes, a local search
that visits a vanishing fraction of the p^12 lines. A larger residual
could exist off the search's paths. The sunflower filter (three bad
subsets of one 6-set) is a heuristic classification, not a proof that the
removed challenges come from hidden codewords. Nothing here is at the
prize's scale.

`[C, next]` The degree claim in its first testable form: for every line,
residual free bad challenges <= floor(2(D-2)/(a-1)) + (accidents), with the
accidents bounded by a Bezout count at the split prime. Test exhaustively
at N = 8 (every line is enumerable), then at N = 16 on the lines through
6 prescribed incidences, which reach the dimension count exactly.

**The core of 17.4 survives in refined form: stabiliser structure plus
hidden codewords plus a residual at the dimension count. The prize is not
proved.**

## 19. The per-line structure, derived: secant planes, excess intersection, and the private-point theorem

Continuation, 2026-11-14. Analytic, no new computation. It derives the
three layers of 18.4 and replaces the heuristic sunflower filter by a
theorem. Place fence: everything holds over any field containing mu_N
(at the split prime in particular) and uses only that RS[mu_N, k] is MDS.

Notation. C = RS[mu_N, k], D = N - k, t errors, a = D - t >= 2 checks.
s(x) = (x, x^2, ..., x^D) is the syndrome of a unit error at x; for an error
set T, V_T = span{s(x) : x in T} (dimension |T| for |T| <= D, by
Vandermonde). A line is given by received words u', v' with syndromes u, v;
z is a bad challenge with error set T when u + z v lies in V_T and v does
not, i.e. u' + z v' = c + e with c in C and supp e = T, while (u', v') has
no correlated agreement on T.

### 19.1 Bad challenges are secant incidences

`[P]` The points s(x) lie on the rational normal curve of degree D - 1 in
P^(D-1); V_T projectivises to the (t-1)-plane Pi_T spanned by t of them.
The bad challenges of the line are the points of the projective line
P(span(u, v)), parametrised by z, that lie on some Pi_T, excluding lines
contained in a Pi_T. (Round note 227 states MCA in this language.)

`[P]` Dimension count. Lines meeting a fixed (t-1)-plane form a Schubert
cycle of codimension (D-1) - (t-1) - 1 = a - 1 in Gr(2, D), which has
dimension 2(D-2). So a line in general position with respect to r of the
planes exists only for r(a-1) <= 2(D-2), and a generic line meets at most
floor(2(D-2)/(a-1)) of them. At N = 16, k = 8, a = 3 this is 6, the value
used in section 18.

### 19.2 Sunflowers are an excess intersection

`[P]` Let |S| = t + 1. By Vandermonde the t + 1 points s(x), x in S, are
independent, so Pi_S is a t-plane and the Pi_T, T a t-subset of S, are its
t + 1 coordinate hyperplanes in the basis s(x). A line L inside Pi_S has
coordinates c_x(z) = e_u(x) + z e_v(x) and meets the hyperplane Pi_(S - x)
exactly where c_x vanishes, at the kill value z_x = -e_u(x)/e_v(x) of
section 14. So L carries the t + 1 kill values (fewer when two coincide),
which is the computation of 18.2.

`[P]` This is excess intersection, not an accident. The lines in Pi_S form
Gr(2, t+1), of dimension 2(t-1), and every one of them meets all t + 1 planes
Pi_(S - x). The expected dimension of lines meeting t + 1 planes in general
position is 2(D-2) - (t+1)(a-1), which is 0 at (D, t, a) = (8, 5, 3) against
the actual 8. The excess comes from one linear relation: the t + 1 planes
all lie in the t-plane Pi_S, so they are not in general position. Every
excess of this kind is a statement that some planes Pi_T share a span
smaller than general position allows, which happens exactly when the union
of their sets is small (at most D points), by Vandermonde.

### 19.3 The private-point theorem

`[P]` **Theorem.** Let z_1, ..., z_m be distinct finite bad challenges of
one line, with u' + z_i v' = c_i + e_i, c_i in C, T_i = supp e_i, and
U = T_1 ∪ ... ∪ T_m. If every T_i has a private point (a point in no other
T_j), then

    m <= max(0, |U| - D) + 2 <= k + 2.

Proof. Let Lambda = {lambda in F^m : sum lambda_i = 0, sum lambda_i z_i = 0}, of
dimension m - 2 since the z_i are distinct. For lambda in Lambda,
sum lambda_i (u' + z_i v') = 0, so sum lambda_i e_i = -sum lambda_i c_i is a
codeword supported in U. The map lambda -> sum lambda_i e_i is injective:
evaluating at the private point x_i of T_i leaves lambda_i e_i(x_i), and
e_i(x_i) != 0. Its image lies in the codewords vanishing off U, a space of
dimension max(0, k - (N - |U|)) = max(0, |U| - D) because C is MDS (any k
positions are an information set). Hence m - 2 <= max(0, |U| - D).

Nothing in the proof uses the error weight t, the subgroup, or the prime:
only that C is MDS and that the challenges are distinct.

`[P]` **Corollary (covering dichotomy).** For every line, every subfamily
of its bad challenges with more than k + 2 members contains a member whose
error support is covered by the union of the others' supports. Applied
hereditarily: the bad family of any line has private-point number at most
k + 2.

`[P]` **The relations that remain are 2-covered.** In general,
m - 2 = dim K_0 + rank, where rank <= max(0, |U| - D) as above and
K_0 = {lambda in Lambda : sum lambda_i e_i = 0}. If lambda is in K_0, then at
every point x the sum over i with x in T_i of lambda_i e_i(x) vanishes, so
every point of the union of the supports with lambda_i != 0 is covered at
least twice by them. The three-term relations of K_0 are exactly
e_3 = (affine combination of e_1, e_2 in the z-parameter): three errors on
one z-affine pencil alpha + z beta, which is the hidden-codeword (sunflower)
layer; larger relations are higher-order coverings.

### 19.4 Reading

`[D]` Per line, the bad challenges split exactly as follows.

1. A private part: any family whose supports each have a private point has
   at most |U| - D + 2 <= k + 2 members. This is the analytic form of layer 3
   of 18.4, with the constant identified. At N = 16, k = 8 the bound is 10,
   which is the residual maximum found at p = 97 in 18.3; the theorem says
   no line can exceed it with private supports.
2. A covered part: relations sum lambda_i e_i = 0 supported on families
   that cover every point of their union at least twice. The sunflowers
   (each point of S lies in t of the t + 1 sets) are the smallest case;
   the coset, reflection and Klein families of the campaign are covered
   families of exponential size.

`[D]` Consequence for the prize. k + 2 is polynomial (about N/2), far below
eps* |F| = 2^127. So every count that matters for safety at the prize comes
from covered families: families of t-subsets of mu_N in which every
subfamily of size k + 3 has a member covered by the others. Random-looking
families of the size that matters cannot occur on any line: a family of
2^127 sets with independent-looking supports would contain k + 3 sets with
private points. The open problem is therefore exactly: bound the size of
covered families of bad supports on one line. This is a structural
statement (supports that overlap hereditarily, linked by the relations of
K_0), not a statement about accidents.

`[D]` What it does not give. Coverings can be exponentially large
combinatorially (all t-subsets of a set of N - a + 1 points have
private-point number at most k + 2), so the dichotomy does not bound the
count alone. It moves the problem from "accidents modulo p" to "covered
families", where the campaign's structured families live and where the
relations K_0 are linear identities among error vectors that can be studied
fold by fold. Novelty: the injectivity argument is elementary and close to
standard MDS rank arguments; I found no statement of the private-point
bound in the repository (searched for private point, cover-free, union-free
and covering).

**The secant picture, the sunflower excess and the private-point theorem
are proved. Bounding covered families is open. The prize is not proved.**

## 20. Euclidean norms and the rest of the standard toolkit, mapped onto section 19

Continuation, 2026-11-14, prompted by the table of contents of Evan Chen's
"An Infinitely Large Napkin" (https://venhance.github.io/napkin/toc.txt).
Analytic; no computation. Each topic was checked against the repository
(grep over `notes/`, STATE, PRIZE_GRAPH) before it was assessed.

### 20.1 The Euclidean norm: a quantitative private-point theorem

Section 19.3 proved: if every error support has a private point, a family
of m bad challenges on one line has m <= |U| - D + 2. Private points are an
exact, combinatorial certificate of linear independence. An inner product
gives a robust one.

`[P]` **Rank inequality.** For a Hermitian positive semidefinite matrix G,
rank G >= (tr G)^2 / tr(G^2) (Cauchy-Schwarz on the nonzero eigenvalues).

`[P]` **Theorem (characteristic 0).** Work over K = Q(zeta_N) with a fixed
complex embedding, so RS[mu_N, k] over C is MDS. Let z_1, ..., z_m be
distinct bad challenges of a line, with errors e_i in C^N, union of supports
U. Then

    (sum_i ||e_i||^2)^2 / sum_{i,j} |<e_i, e_j>|^2  <=  max(0, |U| - D) + 2  <=  k + 2.

Proof. As in 19.3, lambda -> sum lambda_i e_i maps the (m-2)-dimensional space
Lambda into the codewords vanishing off U, of dimension max(0, |U| - D).
Restricting the matrix E = [e_1 ... e_m] to a subspace of codimension 2
lowers its rank by at most 2, so rank E <= max(0, |U| - D) + 2. Apply the
rank inequality to G = E*E, with rank G = rank E.

`[P]` **Corollary.** Normalise ||e_i|| = 1 and let mu^2 be the mean of
|<e_i, e_j>|^2 over ordered pairs i != j. Then

    m <= (k + 2)(1 + (m - 1) mu^2),   so   mu^2 >= (m/(k+2) - 1)/(m - 1).

A family of m >> k + 2 bad challenges on one line must have mean squared
coherence at least about 1/(k + 2).

`[D]` What it adds to 19.3. Private points are an exact property of the
supports. The Euclidean bound sees phases: <e_i, e_j> is a sum over the
overlap T_i ∩ T_j of e_i(x) conj(e_j(x)). Errors on heavily overlapping
supports with unrelated phases have |<e_i, e_j>|^2 of order 1/|overlap| in
the normalised scale, about 1/N in the prize regime (t and k both near
N/2). Against the threshold 1/(k + 2), about 2/N, such a family is capped at
a constant multiple of N members. So families of the size that matters
(2^127) cannot be random-phase even when their supports overlap; their
errors must be phase-correlated across the family. The covered families of
19.4 are therefore covered in phase as well as in support.

`[D]` Fence. This lives in characteristic 0, where an inner product
exists. At the split prime there is no positivity. The statement transfers
to F_p only for lines that lift (the lifting lemma of STATE, 2026-10-25:
every line over F_p is a characteristic-0 line or an elimination accident);
for accidents the exact versions (19.3 and 20.2) are what is available.

### 20.2 A sharper exact version, valid in every field

`[P]` **Theorem (shelling).** If the bad supports can be ordered
T_1, ..., T_m so that each T_i is not contained in T_(i+1) ∪ ... ∪ T_m, then
m <= max(0, |U| - D) + 2.

Proof. The same map, now shown injective by back-substitution. If
sum lambda_j e_j = 0, take x_1 in T_1 outside the later supports: the sum at
x_1 is lambda_1 e_1(x_1), so lambda_1 = 0; repeat with x_2 in T_2 outside
T_3 ∪ ... ∪ T_m; and so on.

`[D]` Comparison. The unions W_i = T_i ∪ ... ∪ T_m of a shelling increase
strictly, so combinatorics alone gives m <= |U| - t + 1. The algebra
improves this by D - t - 1 = a - 1: the longest shelling of the bad
supports of any line is shorter than the combinatorial maximum by the
window size minus one. Private-point families are shellings in every
order, so 19.3 is the special case.

### 20.3 Euclidean domains and class groups

`[D, from memory; verify before citing]` Z[zeta_(2^m)] is a principal
ideal domain for 2^m <= 32 and not for 2^m = 64 (class number 17), and its
class groups grow quickly with m. Q(zeta_16) is norm-Euclidean. Relevance
here is limited to one reading: in the ideal-lattice form of 17.1, a
degree-one prime above p at conductor 256 is, generically, a non-principal
ideal in a large class group, so its lattice behaves like a generic ideal
lattice rather than a principal one with a small generator. Section 17's
measurement at conductor 32, where every ideal is principal, already found
no short dual vectors. No argument here uses the Euclidean algorithm beyond
BC 21-22 (Routh-Hurwitz), where it is already recorded.

### 20.4 The other topics, against the repository

| Napkin topic | in the repository | verdict for the open step (covered families) |
|---|---|---|
| groups, actions, Burnside | alphabet law, Klein families (round note 178-184), 17.3 orbits | the structured layer; already the counting tool |
| rings, ideals, PIDs, structure theorem | BC 16 (cokernel over F[Y]), BC 28 | used; the module of annihilators (O026 121) is the PID route |
| linear algebra, determinants, inner products | throughout; 20.1-20.2 new | 20.1 (Gram rank) and 20.2 (shelling) are the new uses |
| Fourier analysis, Pontryagin duality | sections 15-17, BC 26 | barrier at the horizon (16.4); no further gain expected |
| representation theory, characters | BC 26 (exterior powers), BC 30 | reformulation only so far |
| quantum algorithms (Shor) | `notes/can_we_do_shor.md` (the NTT is the classical twin of the QFT) | structured families are hidden subgroups of mu_N; reading, not a bound |
| p-adic numbers, power series | BC 4-13, the 2-adic tower | decides first digits; unbounded depth (BC 13) |
| complex analysis, root location | BC 10, 32 (Grace-Walsh-Szego, half-plane) | archimedean certificates; refuted as universal (section 12) |
| measure theory, probability, martingales | 17 notes; Poisson orbits (17.3) | averages; the prize is a maximum per line |
| differential geometry, Riemann surfaces, Riemann-Roch | 11 notes mention Riemann-Roch or Riemann-Hurwitz | curves would enter if the challenge resolvent of BC 29 defines a curve; untried in that form |
| algebraic number theory: norms, Minkowski, discriminants, Pell | Minkowski in 116 notes (O3 floor), Pell in the polyphase-apolar lemma | the floor certifies small weights only (PRIZE_GRAPH O3) |
| Galois theory, finite fields, Frobenius, Artin reciprocity | 17 notes; BC 14 (no Frobenius descent at a split prime) | split prime: Frobenius is trivial on mu_N, so no leverage |
| algebraic topology: covering spaces, homology | monodromy in many notes; homology rare | the fold is a covering of degree 2; no homological invariant used yet |
| category theory | none relevant | no content for a finite counting problem |
| algebraic geometry: varieties, Bezout, sheaves, schemes | Bezout in 69 notes (O026 111: kernel descent then Bezout) | the route 17.4 and 19 point to: covered families as an intersection problem |
| set theory, forcing | none | irrelevant to a finite problem |

`[D]` Reading. Two items are genuinely new here: the Euclidean (Gram-rank)
form of the private-point theorem, which shows that large bad families must
be phase-correlated, not just support-overlapping, in characteristic 0;
and the shelling form, valid in every field. The table points the same way
as 17.4 and 19: the remaining step is algebraic-geometric (Bezout on the
intersection of secant planes and a line, with the covered families as
excess components), and the classical source for counting excess
components is intersection theory, Fulton's excess intersection formula,
which `notes/hmax_is_probably_3_and_the_techniques_that_could_work.md`
already lists as computing the diagonal term but saying nothing about
the exceptional set.

**The Gram-rank and shelling theorems are proved. Covered families, WUP-p
and the prize remain open.**

## 21. Fulton's excess intersection applied to covered families

Continuation, 2026-11-14. Analytic, no computation. Setting and notation
of section 19: C = RS[mu_N, k], D = N - k, t errors, a = D - t >= 2, s(x) the
unit syndrome, V_T = span{s(x) : x in T}, Pi_T its projectivisation (a
(t-1)-plane through t points of the rational normal curve), a line L given
by syndromes u, v. G = Gr(2, D), of dimension 2(D-2). References to Fulton,
"Intersection Theory" (chapters 6, 9, 12), are from memory and must be
checked before citation.

### 21.1 The ambient intersection problem

`[P]` Sigma_T = {L : L meets Pi_T} is a Schubert variety of codimension
a - 1 in G, cut out on G by linear equations in Plucker coordinates (the
wedge of L with a t-vector of V_T vanishes); STATE (2026-10-25, lifting
lemma) records the same linear Plucker forms. For a family T_1, ..., T_r the
lines meeting all of them form W = Sigma_T1 ∩ ... ∩ Sigma_Tr, of expected
dimension 2(D-2) - r(a-1). A covered family (section 19) is one for which W
has a component Z of larger dimension: an excess component.

`[D, Fulton]` On a homogeneous space such as G, whose tangent bundle is
globally generated, Fulton's excess intersection formula writes the
Schubert number sigma_(a-1)^r (when r(a-1) = 2(D-2)) as the sum of the
contributions of the distinguished varieties of W, and these contributions
are nonnegative (Fulton, chapter 12). So excess components can only reduce
the number of isolated lines through a family below the Schubert number.
Over F_p, Lang-Weil turns the dimension of a component into its point
count p^(dim), so the factorial moments of the per-line bad count,
sum over L of C(#Bad(L), r) = sum over families of #W(F_p), are dominated by
the excess components. These statements are about moments over all lines,
not about the maximum over lines, which the prize needs. The exact content
for a single line is the next two subsections.

### 21.2 Linear excess: hidden codewords, exactly

Define the joint support s(L) = min{|U| : u, v in V_U}. Any D points of the
curve span F^D, so s(L) <= D. If s(L) <= t the line has correlated agreement
and no bad challenges. Assume t < s = |U| <= D. Since the s(x), x in U, are
independent (Vandermonde), u and v have unique coordinates e_u, e_v on U,
and by minimality no x in U has e_u(x) = e_v(x) = 0. Put
rho(x) = -e_u(x)/e_v(x), the kill value of x (section 14).

`[P]` **Theorem (per line).** Every bad challenge z of L is of one of two
kinds:

(a) a value of rho taken on at least s - t points of U; there are at most
    floor(s/(s - t)) such values, and each is bad;
(b) a challenge whose bad set T has |T \ U| >= D - s + 1.

Proof. Let u + z v lie in V_T. If |T ∪ U| <= D, the points of T ∪ U are
independent, so V_T ∩ V_U = V_(T∩U): the vector e_u + z e_v vanishes on
U \ T, a set of at least s - t points, so rho = z there. Conversely a value
taken on a set B of at least s - t points makes u + z v a combination of
s(x), x in U \ B, at most t points. Otherwise |T ∪ U| > D, which is (b).

`[P]` Corollaries.
- Sunflower lines (s = t + 1): kind (a) gives the t + 1 kill values (fewer
  if two coincide), exactly as built in section 18.
- In the unique-decoding range 2t + 1 <= D every bad set of a line with
  s <= D - t would need more than t points outside U, so every bad
  challenge is of kind (a): at most floor(s/(s - t)) of them.
- In general, the bad challenges carried by a hidden codeword of radius s
  number at most floor(s/(s - t)) <= t + 1. Hidden-codeword structure is
  polynomial and exactly described.

`[P]` **Excess dimension.** Let T_1, ..., T_r be t-subsets of U, |U| = s <= D,
and let B_1, ..., B_c be the connected components of the hypergraph of their
complements U \ T_i. A line inside Pi_U is a 2 x s matrix of coordinates
(e_u; e_v) modulo GL_2 (dimension 2s - 4), and it meets Pi_(T_i) when rho is
constant on U \ T_i, hence on each component. So the lines inside Pi_U
meeting all r planes, with these as their ratio classes, form a family of
dimension 2s - 4 - sum_j (|B_j| - 1). Against the expected dimension
2(D-2) - r(a-1), the excess is

    excess = r(a-1) - 2(D - s) - sum_j (|B_j| - 1)
           = (D - s)(r - 2) + [sum_i |U \ T_i| - |∪_i (U \ T_i)|] - (r - c),

where the bracket minus (r - c) is nonnegative (each merge of components
needs a shared point). For the sunflower (s = t + 1, r = t + 1, singleton
complements) it is (a - 1)(t - 1), which at (D, t, a) = (8, 5, 3) is the 8
found in 19.2. The challenge count on this component is c, the number of
ratio classes, not r: overlapping complements are bad at the same z.

### 21.3 Equivariant excess: the fixed lines are the monomial lines

`[P]` Rotating the received word by zeta multiplies the j-th syndrome by
zeta^j. The characters j -> zeta^j, 1 <= j <= D < N, are distinct, so mu_N acts
on P^(D-1) with one-dimensional eigenspaces, the coordinate points.
Rotation sends s(x) to s(zeta x), hence Pi_T to Pi_(zeta T). Consequently:

- the mu_N-invariant lines are exactly the coordinate lines
  span(e_j, e_j'), the monomial (x^k) lines of O026 sections 116-118 and the
  free-row pencils of section 123;
- for H = mu_M, the eigenspaces are E_c = span{e_j : j = c mod M}, of
  dimension about D/M; the H-invariant lines lie in one E_c or are spanned
  by w_1 in E_c and w_2 in E_c'; on the latter, if T is bad at z then hT is
  bad at z times (chi_c'/chi_c)(h), so bad challenges come in orbits of
  the order of chi_c'/chi_c.

`[D]` If the incidences of whole H-orbits met the fixed locus G^H
transversally, a line in P(E_c) x P(E_c') (dimension d_c + d_c' - 2) would
carry at most (d_c + d_c' - 2)/(a - 1) orbits, hence at most about
2(D - M)/(a - 1) bad challenges: no more than the generic dimension count.
But the monomial lines, which are isolated fixed points (dimension 0), carry
census C(N, r) in the campaign's computations (O026 section 123). So on
them the incidence conditions are not transversal at all. They collapse:
for a coordinate line the a - 1 rank conditions on T reduce to a few
equations in the elementary symmetric functions of T, with the challenge
determined by one of them (section 123: gamma = -1/e_1(J) for the twisted
RS line).

### 21.4 What Fulton gives, and where the remaining excess lives

`[D]` Three conclusions.

1. Linear excess (joint support at most D) is exactly the hidden-codeword
   layer, and it is polynomial: at most floor(s/(s-t)) <= t + 1 challenges
   per hidden codeword (21.2). Fulton's formula is not needed for this;
   Vandermonde suffices.
2. Excess in the space of lines, analysed equivariantly, does not produce
   more than the dimension count either, as long as orbits meet the fixed
   locus transversally (21.3).
3. The exponential families sit on the maximally symmetric lines (fixed
   points of mu_N and of its subgroups), and their size comes from a
   collapse of the incidence conditions in the space of error sets, not
   from excess in the space of lines. For a fixed line L the bad sets are
   the split locators on R_L, the scroll of kernels of the Hankel pencil
   (dimension t - a + 1 in the space P^t of degree-t locators). On a
   monomial line R_L is cut out by few symmetric-function equations, and the
   count is the number of split locators (subsets of mu_N) on that
   subvariety: the count Z_t of sections 15-17 (sets with vanishing
   elementary symmetric functions).

So applying excess intersection in the Grassmannian identifies the covered
families but does not bound them; it relocates the problem to the locator
space, and there it reproduces the campaign's central count.

`[C]` **Excess implies isotropy.** If a line carries more than
floor(2(D-2)/(a-1)) + (t + 1)L_hidden + (k + 2) bad challenges (dimension
count, hidden codewords, private part), then its incidence conditions
collapse on an exponential family, and the line lies within bounded
distance (in G) of an H-invariant line for a nontrivial subgroup H of the
dihedral group, its bad family being H-invariant up to bounded defect. This
is O026 section 117's gap conjecture (periodic up to a census-free defect)
stated as a statement about excess intersection. It is not proved.

**The per-line theorem 21.2, the excess-dimension formula and the
fixed-line description 21.3 are proved. Excess implies isotropy, WUP-p and
the prize remain open.**

## 22. Excess implies isotropy is Conjecture L; a coding form and its private-point theorems

Continuation, 2026-11-14. Analytic.

### 22.1 Identification

`[audit]` The conjecture at the end of 21.4 is not new. It is Conjecture A
in equivariant form and its unified target, Conjecture L, stated in
`notes/DIRECTION_FIVE_STATEMENTS_20261020.md` ("the unified target",
2026-10-21): for N = 2^m, a linear subspace W of the polynomials of degree
<= t contains at most N^O(1) max_H |Div_t ∩ W^H| squarefree degree-t
divisors of X^N - 1, H ranging over subgroups of the dihedral group D_N.
Section 21's derivation reaches it from excess intersection: the
exponential families are split locators on the linear sections
ker H(u + z v) of the scroll R_L. `notes/GENERAL_LINE_RIGIDITY_WORKING_20261025.md`
adds that Conjecture L applied to each image direction separately does not
suffice: the closing lemma must couple the directions. 21.4's conjecture is
withdrawn as a new statement and kept as a reading of Conjecture A.

### 22.2 Conjecture L as a statement about minimum-weight codewords

`[P]` Evaluation on mu_N is injective on polynomials of degree <= t < N and
maps them onto RS[N, t+1], whose minimum distance is N - t. A polynomial of
degree <= t vanishes on exactly t points of mu_N if and only if it is a
nonzero multiple of a split locator Lambda_T, |T| = t. So the minimum-weight
codewords of RS[N, t+1] are exactly the multiples of the Lambda_T, with
support the complement of T, and

    |Div_t ∩ W| = #(projective minimum-weight codewords of RS[N, t+1] lying in the subcode ev(W)).

`[D]` Conjecture L is therefore: a subcode of codimension c of RS[N, t+1]
over a field containing mu_N inherits at most N^O(1) times the largest
H-invariant number of minimum-weight codewords. In the subcode, of
dimension t + 1 - c, these codewords have weight N - t, which is c below the
subcode's Singleton bound: they are codewords of Singleton defect c, and
generic subcodes have none.

### 22.3 Private-point theorems in locator space

`[P]` **Theorem (dual private points).** Let Lambda_(T_1), ..., Lambda_(T_m)
lie in W, and suppose every complement C_i = mu_N \ T_i has a point y_i lying
in no other complement (equivalently y_i is a root of every Lambda_(T_j),
j != i, and not of Lambda_(T_i)). Then the Lambda_(T_i) are linearly
independent, so m <= dim W = t + 1 - c.

Proof. Evaluate a relation sum mu_j Lambda_(T_j) = 0 at y_i: every term but
the i-th vanishes, and Lambda_(T_i)(y_i) != 0.

`[P]` **Theorem (dual shelling).** If the complements can be ordered so
that each C_i is not contained in C_(i+1) ∪ ... ∪ C_m, the same conclusion
holds (back-substitution as in 20.2). The combinatorial bound for such an
ordering is t + 1 (the unions grow from N - t to at most N points); the
algebra improves it by the codimension c.

`[D]` Consequence. A linear subspace rich in split divisors (more than
dim W of them) must have complements that are hereditarily covered: no
dim W + 1 of them can be shelled. The H-invariant families of Conjecture L
are of this kind (an H-orbit of complements covers each of its points
|H|-fold); so are the sunflowers of the dual (all complements inside one
set of size N - t + 1). Conjecture L asserts that, up to a polynomial
factor, these are the only covered configurations of this size. As in
section 19, the private-point part is polynomial and the problem sits in
the covered part.

### 22.4 The coupling across image directions

`[D]` The objection in `GENERAL_LINE_RIGIDITY_WORKING` is that bounding
Div_t ∩ W(l) for each image direction l separately loses the union over l.
Theorem 19.3 is a coupled statement of exactly the requested kind, for
the private part: its bound |U| - D + 2 counts distinct challenges of one
line across all image directions at once, using only that the received
words u' + z_i v' lie in a plane. Its locator-space twin 22.3 is the
uncoupled one. So the joint statement needed for the closing lemma is
proved for private families, and is open, exactly as in Conjecture L, for
covered families.

**Identification with Conjecture A/L recorded; the coding form and the
dual private-point and shelling theorems are proved. Conjecture L, WUP-p
and the prize remain open.**

## 23. A Kneser-type fold descent, derived: what the fold carries, what it cannot

Continuation, 2026-11-14. Analytic. The proposal under test: covered
relations at level N push down under the fold to relations at level N/2,
and a Kneser-type theorem (Dyson e-transform compressing toward a
stabiliser) closes the count. Notation of section 19: one line u', v'; bad
challenges z_1, ..., z_r with u' + z_i v' = c_i + e_i, c_i in C = RS[mu_N, k]
(k even), T_i = supp e_i, U their union; Lambda = {lambda : sum lambda_i = 0,
sum lambda_i z_i = 0}; Phi(lambda) = sum lambda_i e_i = -sum lambda_i c_i, a
codeword supported in U; K_0 = ker Phi (covered relations); rho = rank Phi;
r - 2 = dim K_0 + rho.

### 23.1 The fold splits a line into two lines, and the bookkeeping is exact

`[P]` For f on mu_N put f_e(y) = (f(x) + f(-x))/2 and f_o(y) = (f(x) - f(-x))/(2x),
y = x^2. The map f -> (f_e, f_o) is a fibrewise isomorphism, and it maps
RS[mu_N, k] onto RS[mu_(N/2), k/2] x RS[mu_(N/2), k/2]. Applied to the line:
(u'_e, v'_e) and (u'_o, v'_o) are lines at level N/2, the same z_i are
challenges of both, with errors (e_i)_e and (e_i)_o supported in pi(T_i)
and codewords (c_i)_e, (c_i)_o. Then exactly

    K_0 = K_0^e ∩ K_0^o,      Phi = (Phi_e, Phi_o),

the covered relations at level N being the relations common to the two
channels (the two-channel descent of BC 26, seen per line). Iterating to
level 1 gives the full butterfly, i.e. the Fourier transform on the
2-adic tower, and the statement becomes sum lambda_i e_i = 0 again.

`[D]` So the linear fold is a change of coordinates. Pushed down, a
relation stays the same relation; nothing is compressed, and no stabiliser
can appear from the bookkeeping alone. The rank side gives nothing new
either: rho <= rank Phi_e + rank Phi_o <= 2|pi(U)| - D, which is never better
than the level-N bound |U| - D, since |U| <= 2|pi(U)|. This refutes the
"pushdown" mechanism of the previous intuition in its linear form.

### 23.2 The codeword side has no stabiliser correction

`[D, classical]` Kneser's theorem refines Cauchy-Davenport by the stabiliser
of the sumset. In Fourier language Meshulam's uncertainty inequality on a
cyclic group plays the same role: supports and spectra may both be small
only along subgroups.

`[P]` For the codewords Phi(lambda), whose spectrum is an interval of k
consecutive frequencies, the subgroup correction is absent: RS on mu_N is
MDS, so every codeword supported in U has |supp| >= D + 1 and the space of
such codewords has dimension exactly |U| - D, for every U. That is a
Cauchy-Davenport statement with no exceptions (the interval beats any
subgroup). The stabilisers therefore cannot live on the codeword side of
the relations; they live on the error side (the supports T_i), which is
where Conjecture L places them.

### 23.3 A bound that does come out: codeword curves

`[P]` **Theorem (codeword curves).** Suppose the decoded codewords of a
family of bad challenges lie on a curve c(z) = C_0 + z C_1 + ... + z^delta C_delta
(the C_j codewords), meaning u' + z v' - c(z) has at most t nonzero
coordinates at each bad z. Let X_0 be the set of coordinates where
u' + z v' - c(z) vanishes identically in z and s = N - |X_0|. If s > t, the
number of bad challenges on this curve is at most

    max(delta, 1) . s / (s - t).

Proof. Each coordinate x outside X_0 is a nonzero polynomial in z of degree
at most max(delta, 1), so it vanishes for at most that many z. A bad z needs
at least N - t zero coordinates, hence at least s - t zeros outside X_0.
Counting incidences, (number of bad z)(s - t) <= s max(delta, 1).

`[P]` Checks. delta = 1 with s = t + 1 is the sunflower: t + 1 kill values
(18.2). delta = 1 in general is the hidden-codeword bound floor(s/(s-t)) of
21.2(a). So 21.2 is the degree-one case.

`[P]` **Corollary.** If a line has r bad challenges and every codeword curve
through their decoded codewords has degree at least delta_min, then
r <= delta_min s/(s - t), i.e. delta_min >= r (s - t)/s. Exponential families
(r near 2^127 at the prize) have no low-degree codeword curve: their
decoded codewords are spread in z, not organised by a polynomial
parametrisation. (Any r codewords lie on a curve of degree r - 1 by
Lagrange interpolation in z, so the corollary is consistent.)

### 23.4 Where a Dyson transform would have to act

`[D]` Combining 23.1-23.3: the linear fold cannot compress, the codeword
side is MDS, and polynomial structure in z is ruled out for exponential
families. The structure of the exponential families (O026 section 123:
z = -1/e_1(J) for the twisted RS line) is arithmetic in the configuration:
z is a symmetric-function value of the error set, and the family is the
set of error sets on which a few symmetric functions satisfy linear
equations. So the stabiliser has to be produced in locator space, on the
split divisors of a linear subspace (Conjecture L, 22.2).

`[D]` In locator space the natural fold is not linear. The locator of an
error set folds by the Graeffe map Q(X)Q(-X) = +-G(Q)(X^2) (BC 19), a
quadratic map that does not preserve linear subspaces; its linear part
Q -> (Q_e, Q_o) is again a change of coordinates. A Kneser-type proof would
need an e-transform on families of split divisors in a linear subspace W
that (i) keeps the divisors in a linear subspace of the same codimension,
(ii) does not decrease their number, and (iii) has the H-invariant
families as its fixed points. Graeffe's map satisfies (iii) (pair-closed
sets are its fixed locus, BC 19) and fails (i). The polynomial Pell
identity A_H^2 - y B_H^2 = sigma_H of the polyphase-apolar lemma
(`notes/CONJECTURES_A_B_STRATEGY_20261020.md`) is the exact relation such a
transform would have to respect.

`[C]` **Missing construction.** A compression operator on families of
split divisors of X^N - 1 lying in a linear subspace of codimension c,
mapping them to a family in a subspace of codimension at most c at level
N or N/2, with no loss in count up to a factor N^O(1), whose fixed points are
the H-invariant families. With it, Conjecture L would follow by iteration,
as Kneser's theorem follows from Dyson's transform. Without it, the fold
descent is bookkeeping.

**Proved: the exact two-channel bookkeeping (and that it compresses
nothing), the absence of a stabiliser correction on the codeword side,
and the codeword-curve bound max(delta,1) s/(s-t), which contains 21.2.
The Kneser-type compression is identified but not constructed.
Conjecture L, WUP-p and the prize remain open.**

## 24. The Gram matrix of split divisors is the middle-coefficient matrix: an energy form of Conjecture L

Continuation, 2026-11-14. Analytic. Place fence: characteristic 0, with a
fixed complex embedding of Q(zeta_N) (roots of unity have modulus 1, so
complex conjugation inverts them). This is where Conjecture L lives (22.1);
the statement modulo p is Conjecture B.

Notation. For a t-subset T of mu_N let Lambda_T(X) = prod_{y in T}(X - y),
with coefficient vector E_T = (Lambda_(T,0), ..., Lambda_(T,t)), so
Lambda_(T,i) = (-1)^(t-i) e_(t-i)(T). For a multiset M, e_j(M) is the j-th
elementary symmetric function with multiplicity; T ⊎ T' is the multiset
union (2t points).

### 24.1 The inner products are middle coefficients

`[P]` For t-subsets T, T' of mu_N,

    <E_T, E_T'> = e_t(T ⊎ T') / e_t(T'),        ||E_T||^2 = e_t(T ⊎ T) / e_t(T),

and |e_t(T')| = 1. Proof. Conjugation inverts roots of unity, so
conj(e_j(T')) = e_j(T'^(-1)) = e_(t-j)(T')/e_t(T'). Hence
sum_i Lambda_(T,i) conj(Lambda_(T',i)) = sum_i e_(t-i)(T) e_i(T') / e_t(T'), and
the sum is e_t(T ⊎ T') by the Vandermonde convolution
e_t(A ⊎ B) = sum_i e_(t-i)(A) e_i(B).

`[D]` So the Gram matrix of the coefficient vectors of a family of split
divisors is, up to unimodular factors, the matrix of middle elementary
symmetric functions of pairwise unions. Its diagonal is the coefficient
energy sum_i |e_i(T)|^2 (Parseval: (1/N) sum over mu_N of |Lambda_T|^2). The
middle coefficient of a multiset of 2t roots of unity is the object of
BC sections 1, 20, 23 (non-lacunarity, weighted and lattice forms) and of
BC 33 (the mean of a sine product).

### 24.2 The energy inequality

`[P]` **Theorem.** Let D be a family of t-subsets of mu_N whose locators
all lie in a linear subspace W of the polynomials of degree <= t. Then

    ( sum_{T in D} ||E_T||^2 )^2  <=  dim W . sum_{T, T' in D} |e_t(T ⊎ T')|^2.

Proof. The E_T lie in W, so their Gram matrix G is Hermitian positive
semidefinite of rank at most dim W, and rank G >= (tr G)^2 / tr(G^2). By 24.1,
|G_(T,T')| = |e_t(T ⊎ T')|.

`[P]` **Corollary (coherence threshold).** Write
kappa(T, T') = |e_t(T ⊎ T')| / (||E_T|| ||E_T'||) <= 1 (equality only for T = T').
If kappa <= kappa_0 for all distinct pairs in D and dim W . kappa_0^2 < 1, then

    |D| <= dim W (1 - kappa_0^2) / (1 - dim W . kappa_0^2).

More generally |D| <= dim W (1 + (|D| - 1) mu^2), mu^2 the mean of kappa^2 over
distinct pairs: a family with more than 2 dim W members has mean squared
normalised union-middle coefficient at least 1/(2 dim W).

`[D]` Scale. The coefficient vectors live in dimension t + 1; vectors with
unrelated phases have kappa^2 of order 1/(t+1). Against the threshold
1/dim W = 1/(t + 1 - c), such families are capped at about (t+1)^2/c: a
polynomial. Exponentially large divisor families in a subspace of
codimension c must have union-middle coefficients well above the random
level on average. The H-invariant families of Conjecture L do: rotation by
an element of H fixes each member, and within an H-orbit of a set, kappa is
the Fourier transform of the coefficient-energy distribution
i -> |e_(t-i)(T)|^2 at the rotation, which equals 1 on H.

### 24.3 The analogy, made exact

`[D]` In additive combinatorics, Cauchy-Schwarz gives
|A|^4 <= |A + A| . E(A), with E(A) the additive energy, and the
Balog-Szemeredi-Gowers theorem is the inverse: large energy forces a large
structured piece. 24.2 has the same shape: |D| (weighted by coefficient
energy) is controlled by dim W, playing |A + A|, times the union-middle
energy

    E(D) = sum_{T, T' in D} |e_t(T ⊎ T')|^2.

So the Kneser-type compression asked for in 23.4 has an analytic
replacement: an inverse theorem for the union-middle energy.

`[C]` **Inverse union-middle theorem.** If a family D of t-subsets of mu_N
(N = 2^m) has E(D) >= |D|^2 (sum ||E_T||^2 / |D|)^2 / K, then a subfamily of
size at least |D| / K^O(1) is contained, up to N^O(1) defect, in the
H-invariant sets of one subgroup H of the dihedral group with
|H| >= K^(-O(1)) . (something explicit). With 24.2 this would give Conjecture L
with a loss polynomial in N and K.

`[D]` Why this form is more promising than the earlier ones. (i) It is an
inequality, not a nonvanishing statement, so it tolerates the sporadic
layer: isolated coincidences contribute to E(D) but cannot make it large
without structure. (ii) Its input, |e_t(T ⊎ T')|, is the middle coefficient
of a multiset of roots of unity, for which the campaign has the geometric
description (BC 33: the mean of the sine product; large when the multiset
leaves a long arc of one sign) and the 2-adic description (BC 4-8:
complete sections give exact valuations). Large |e_t(T ⊎ T')| for many pairs
is a statement that T and T' are spectrally close on the circle, which is
what symmetry produces and what random sets do not.

`[D]` Fences. 24.2 is characteristic 0; at the split prime there is no
positivity, and the transfer is through the lifting lemma for lines that
lift. The inverse theorem is a conjecture; its constants are not yet
even formulated precisely. Novelty of 24.1 (the Gram matrix as a matrix
of union-middle coefficients) relative to the literature is unverified;
it is a Parseval-Vandermonde computation.

**24.1-24.2 are proved. The inverse union-middle theorem, Conjecture L,
WUP-p and the prize remain open.**

## 25. Where the smooth domain and the split prime act: rotation orbits in a rich subspace are Fourier minors

Continuation, 2026-11-14, on the user's point that the smooth domain and
the split prime supply the mechanism. Analytic. Place fence: over F_p with
N | p - 1 (the prize setting) and equally in characteristic 0; no
positivity is used, unlike section 24.

Notation of 24: E_T is the coefficient vector of Lambda_T, indices
i = 0..t, and Lambda_(T,i) = (-1)^(t-i) e_(t-i)(T). Let I(T) = {i : Lambda_(T,i) != 0}
be its support (the non-lacunary coefficients).

### 25.1 Rotation is diagonal with distinct eigenvalues in F_p

`[P]` Lambda_(zeta T)(X) = zeta^t Lambda_T(X/zeta), so

    E_(zeta^c T) = Delta^c E_T,     Delta = diag(zeta^(t-i))_(i=0..t).

The eigenvalues zeta^(t-i), 0 <= i <= t, are pairwise distinct because t < N,
and they lie in F_p because N divides p - 1. This is the split prime at
work: the rotation group of the smooth domain acts on locator space by a
diagonal matrix defined over the field itself, with no extension and no
repeated eigenvalue.

### 25.2 The rotations of one divisor inside W

`[P]` **Theorem.** Let T be a t-subset of mu_N, W a linear subspace of the
polynomials of degree <= t, and S a set of exponents c with
Lambda_(zeta^c T) in W. Then

    rank F[S, t - I(T)] <= dim(W ∩ F^(I(T))) <= min(|I(T)|, dim W),

where F[S, J] = (zeta^(c j))_(c in S, j in J) is the submatrix of the Fourier
matrix of mu_N with rows S and columns J = {t - i : i in I(T)}, and F^(I) is
the coordinate subspace on I.

Proof. The vectors Delta^c E_T, c in S, all lie in W and in F^(I(T)). Their
coordinates are (zeta^(c(t-i)) Lambda_(T,i))_(i in I(T)), which is
F[S, t - I(T)] times the invertible diagonal matrix diag(Lambda_(T,i)). So
their span has dimension rank F[S, t - I(T)].

`[P]` **Corollaries.**

1. If the Fourier minors with rows S and columns t - I(T) are nonsingular,
   then |S| <= dim W whenever |S| <= |I(T)|: a codimension-c subspace holds at
   most t + 1 - c rotations of a non-lacunary divisor.
2. A proper subspace (c >= 1) cannot contain the full rotation orbit of T
   unless T is lacunary in the sense |I(T)| <= t + 1 - c: the full orbit spans
   F^(I(T)), since the full Fourier matrix is invertible. In characteristic
   0, BC section 1's conjecture (no coefficient of a pair-free set
   vanishes) says pair-free T are never lacunary; at the split prime,
   lacunarity is a vanishing of some e_j(T) modulo p.
3. More rotations of T than dim W in W force a singular Fourier minor
   F[S, J] with |S| > dim W >= |J|-deficiency, i.e. a vanishing minor of the
   Fourier matrix of mu_N with |S| rows chosen among the rotations.

### 25.3 What this identifies

`[D]` The two hypotheses act at two separate places, and nowhere else in
this orbit analysis:

- The split prime makes the rotation group act diagonally over F_p with
  distinct eigenvalues (25.1), so the span of any set of rotations of a
  divisor is exactly a Fourier minor of mu_N over F_p (25.2). No
  conjugation, positivity or lifting is needed: the bound holds at the
  prize field.
- The smooth domain (N = 2^m) decides when those minors vanish. At prime
  order every Fourier minor is nonzero (Chebotarev), so 25.2 would cap
  rotations of a divisor in W by dim W outright. At 2-power order minors
  vanish structurally: no transversal bijection (the 2-adic trees of S
  and J, BC 31.1) or a kernel symmetry (stabiliser, BC 31.2), plus the
  cancellation zeros of BC 31.3 from size 6. Modulo the split prime they
  can also vanish accidentally, which is WUP-p.

So Conjecture L restricted to rotation orbits is the window uncertainty
principle in exactly its campaign form, WUP-0 plus WUP-p
(`notes/COMPATIBILITY_MATRIX_DYADIC_DESCENT_20261031.md` 18.7), with rows S
the rotations present and columns the non-lacunary coefficients. The
structured families are those whose rotation sets S and coefficient
supports I(T) have 2-adic trees that defeat transversality, and the
H-invariant families of Conjecture L are the case where S contains a
subgroup and I(T) lies in one residue class modulo its order (stabiliser).

`[D]` What remains beyond orbits. A general family is a union of partial
rotation orbits of different classes [T]. 25.2 controls each class
separately; the classes interact only through the shared subspace W, and
the total rank is at most dim W but need not split as a sum. Coupling the
classes is the same coupling problem as in 22.4, now in locator space.

**25.2 is proved, over F_p at the split prime and in characteristic 0. It
reduces Conjecture L on rotation orbits to the vanishing of Fourier minors
of mu_N, the WUP of the compatibility note. Coupling across classes,
WUP-0, WUP-p and the prize remain open.**

## 26. Further properties of (smooth domain, split prime), and a coupled rank constraint at the prize prime

Continuation, 2026-11-14, on the user's point that the two hypotheses have
more useful properties. Analytic. Each property was checked against the
repository first. Setting: F = F_p, N = 2^m divides p - 1, mu_N in F,
t < N, t < p.

### 26.1 Rotation-invariant subspaces are coordinate subspaces

`[P]` Rotation acts on coefficient space by Delta = diag(zeta^(t-i)) with
distinct eigenvalues in F_p (25.1). A subspace invariant under a diagonal
operator with distinct eigenvalues is spanned by coordinate vectors, so
the rotation-invariant subspaces of locator space are exactly the
coordinate subspaces F^I. For a subgroup H = mu_M, Delta^(N/M) has
eigenvalue zeta^((t-i)N/M), which depends only on i mod M, so the
H-invariant subspaces are the sums of the blocks {i : i = r mod M}
intersected with any subspace of each block.

`[P]` Consequences.
- A rotation-closed family of divisors lies in a codimension-c subspace iff
  every member has the same c coefficients equal to zero: e_(t-i)(T) = 0
  for i not in I. Rotation-closed rich families are exactly lacunary
  families, the "single-e_j windows" of O026 sections 191-211.
- The H-invariant divisors (unions of cosets of mu_M) have
  Lambda_T in F[X^M] X^(t mod M), i.e. support in one residue class mod M:
  they are binomial products, the sparsest divisors.
- Consistency: this is the isotypic decomposition behind O026 section
  194 (a_eff bounded by Schur's lemma over every subgroup of D_N), here in
  locator coordinates.

### 26.2 Inversion is a conjugation defined over F_p

`[P]` The map x -> x^(-1) preserves mu_N, and for a t-set T,
e_j(T^(-1)) = e_(t-j)(T)/e_t(T) in F_p. Define, over F_p, the sesquilinear
pairing <E, E'> = sum_i E_i Ebar'_i with Ebar the coefficient vector of the
reversed (inverted-root) locator, normalised as in 24.1. The computation of
24.1 is purely algebraic (Vandermonde convolution), so it holds over F_p:

    <E_T, E_T'> = e_t(T ⊎ T') / e_t(T')   in F_p.

The DFT on mu_N is "unitary" for this pairing (F Fbar^T = N I with Fbar the
DFT at inverted points), and N is invertible in F_p. What is lost relative
to characteristic 0 is only positivity.

`[P]` **Coupled rank constraint at the split prime.** For any family D of
t-subsets of mu_N whose locators lie in a subspace W,

    rank over F_p of the matrix [ e_t(T ⊎ T') ]_(T, T' in D)  <=  dim W.

Proof: the matrix is E Ebar^T times an invertible diagonal matrix, with E
the |D| x (t+1) matrix of coefficient vectors, whose rows lie in W.

`[D]` Why this matters. 25.2 controls one rotation class at a time; the
open step was coupling the classes through the shared W (25.3, 22.4). The
matrix above couples every member of the family with every other one, in
one object, at the prize prime, with no lifting. Its entries are middle
coefficients of unions of two error sets, the campaign's central
nonvanishing objects. Concretely:

- an "orthogonal" family, in which e_t(T ⊎ T') = 0 mod p for all T != T' and
  e_t(T ⊎ T) != 0, has at most dim W members;
- a family with more than dim W members has every (dim W + 1)-minor of its
  union-middle matrix equal to zero modulo p, a system of polynomial
  identities in the elementary symmetric functions of its members;
- in characteristic 0 the same matrix, now Hermitian positive
  semidefinite, gives the energy inequality of 24.2.

### 26.3 Catalogue

| property of (mu_N, split p) | exact statement | in the repository | use for the open step |
|---|---|---|---|
| X^N - 1 splits into distinct linear factors | F_p[C_N] split semisimple; locator algebra reduced (BC 30) | yes | presentations; no bound by itself |
| squaring tower, fold | f -> (f_e, f_o) isomorphism; RS folds to RS x RS | yes (FRI, BC 19, 23.1) | bookkeeping; compresses nothing (23.1) |
| rotation diagonal, distinct eigenvalues | 25.1, 26.1 | partly (O026 194, isotypic form) | orbits = Fourier minors (25.2); invariant subspaces = coordinate (26.1) |
| inversion = conjugation over F_p | 26.2 | new here | coupled rank constraint (26.2) |
| power sums of mu_N vanish | p_j(mu_N) = 0 for 0 < j < N; complement duality | yes | symmetries t <-> N - t |
| dilations x -> x^u (u odd) | permute power-sum coordinates j -> uj; counts depend on the Aff(Z/N)-orbit of the window | yes ("dilation by odd q is the void lever", `notes/WHAT_IS_HARD_20260813.md`) | relates different windows, not one window to itself |
| coset locators are binomials | H-invariant divisors are polynomials in X^M (26.1) | yes (coset families throughout) | the structured layer is the sparse layer |
| Teichmuller lift | mu_N in Z_p canonically; accidents are p-adic valuations of characteristic-0 quantities | yes (`notes/baker_fixed_embedding.md`) | separates accidents from structure |
| Galois permutes the N/2 primes above p | accident counts equal at each prime above p | yes (`notes/CONJECTURES_A_B_STRATEGY_20261020.md`, "the only averaging at a fixed prime") | about 12/128 of the trivial bound; insufficient |
| subgroups of F_p^* for every m dividing p - 1 | bad challenges of H-eigen lines are unions of cosets of mu_m in F_p^* (21.3) | yes (Klein families, lattice distinctness) | distinct-challenge counting as a lattice problem |
| 2^32 divides r - 1 at BLS12-381, r - 1 smooth | discrete logarithms easy; square roots of domain points exist | yes (`CONJECTURES_A_B_STRATEGY`) | unfolding upward; larger domains are harder |
| N tiny against p | short relations among roots of unity modulo p lift to characteristic 0 by the norm bound | yes (O3 floor, Minkowski) | certifies low weight only |

`[D]` Reading. Most properties are already in use. The two that are new
here act exactly on the open coupling step: 26.1 identifies the invariant
subspaces (so the structured side of Conjecture L is explicit: lacunary,
sparse, binomial), and 26.2 gives one coupled constraint on all members
of a family at the prize prime, the union-middle matrix having rank at most
dim W. The missing statement is now concrete: show that the union-middle
matrix of a family of t-subsets of mu_N has rank at least a function of
its size growing faster than polynomially unless the family concentrates
on H-invariant sets. In characteristic 0 positivity gives the energy form
(24.2); modulo p it must come from nonvanishing minors, the campaign's
middle-coefficient statements (BC 1, P', WUP).

**26.1 and 26.2 are proved. A rank lower bound for union-middle matrices,
Conjecture L, WUP-p and the prize remain open.**

## 27. The coupled object at every place: characteristic 0, the 2-adic place, the split prime

Continuation, 2026-11-14. Analytic. Object: for a family D = {T_1, ..., T_k}
of t-subsets of mu_N, the coefficient matrix E (rows E_(T_a), columns
i = 0..t) and its union-middle Gram matrix M = [e_t(T_a ⊎ T_b)/e_t(T_b)]
(26.2), with entries in R = Z[zeta_N]. pi = 1 - zeta, v the pi-adic
valuation (v(2) = N/2), Pfrak a degree-one prime above the split prime p.

### 27.1 Characteristic 0: a totally positive determinant

`[P]` By Cauchy-Binet, det M = sum over k-subsets J of columns of
det E_J . conj(det E_J), where conj is the inversion conjugation. Every
complex embedding sends it to sum_J |sigma(det E_J)|^2 >= 0, so det M is a
totally positive element of the real subfield, nonzero exactly when
rank E = k. Hadamard's inequality for a positive semidefinite Gram matrix
gives sigma(det M) <= prod_a sigma(||E_(T_a)||^2), the product of the members'
coefficient energies.

### 27.2 Galois acts by dilating the family

`[P]` sigma_u (u odd) sends zeta to zeta^u, hence e_j(T) to e_j(T^u), so
sigma_u(det M(D)) = det M(D^u), D^u = {T^u : T in D}. Consequently D is
dependent modulo the prime sigma_u^(-1)(Pfrak) iff D^u is dependent modulo
Pfrak. This is the repository's averaging principle
(`notes/CONJECTURES_A_B_STRATEGY_20261020.md`) seen on the coupled object.

### 27.3 The 2-adic place: the rows agree to high order

`[P]` First digit (Lucas). Every root of unity is 1 modulo pi, so
e_j(T) = C(t, j) modulo pi for every t-set T: all rows of E agree modulo pi,
equal to the binomial row b.

`[P]` Second digit. Write each element of T as zeta^a. Since
zeta^a = (1 - pi)^a = 1 - a pi modulo pi^2 and 2 = 0 modulo pi^2 (N >= 4),

    e_j(T) = C(t, j) - pi C(t-1, j-1) S(T)   modulo pi^2,

with S(T) the sum of the exponents of T, read modulo 2. So modulo pi^2 the
rows lie in the span of b and b' = (C(t-1, j-1))_j, and the second digit of
a row records only the parity of its exponent sum.

`[P]` Consequence for minors. Over a discrete valuation ring, if the rows
of a matrix span a space of rank at most rho_j modulo pi^j, its k x k minors
have valuation at least sum_j max(0, k - rho_j). With rho_1 = 1 and
rho_2 = 2, every k x k minor of E has valuation at least
(k - 1) + (k - 2) for k >= 2, and det M has valuation at least twice that.

`[D]` Higher digits follow the same pattern: zeta^a = sum_r C(a, r)(-pi)^r, so
the digit of e_j(T) at pi^s, for s below N/2, is a polynomial over F_2 in
the counts of exponents with given binary patterns (Lucas on C(a, r)).
This is the record automaton and carry calculus of the conditional note
(sections 9.46-9.49) organised as a rank filtration on families: deep
coupling between many members is forced to live deep in the 2-adic
expansion.

### 27.4 The split prime: a product-formula budget with a 2-adic deduction

`[P]` For alpha = det M nonzero in R, the product formula gives

    #{primes Pfrak' above p with alpha in Pfrak'}  <=  (log |Norm(alpha)| - v(alpha) log 2) / log p,

and log |Norm(alpha)| <= sum_a log Norm(||E_(T_a)||^2) by 27.1. The 2-adic depth of
27.3 is subtracted from the budget available for accidents at p.

`[D]` At the prize this budget is weak: coefficient energies are about 2^t
per embedding, so the right side is of order k N t / log p, far above the N/2
primes above p. As recorded in `CONJECTURES_A_B_STRATEGY`, product-formula
averaging alone cannot close the count.

### 27.5 Combining the places on rotation orbits: a field-free certificate

`[P]` **Theorem.** Let T be a t-subset of mu_N, S a set of rotation exponents
with Lambda_(zeta^c T) in W for c in S (W a subspace over F_p, p a split
prime), and J a set of |S| exponents of the form t - i with i in I(T).
Suppose

(a) the Fourier minor det F[S, J] (characteristic 0, in R) has norm a power
    of 2, and
(b) e_(t-i)(T) is nonzero modulo Pfrak for every t - i in J.

Then |S| <= dim W.

Proof. By 25.2 the |S| x |S| minor of the rotation-orbit matrix on columns
J is det F[S, J] times the product of the Lambda_(T,i), i with t - i in J. By
(a) the first factor is a unit times a power of pi, so it is nonzero modulo
every prime of odd residue characteristic, in particular modulo Pfrak (BC
24, 28). By (b) the second factor is nonzero modulo Pfrak. So the |S|
rotated locators are independent over F_p and lie in W.

`[P]` Certificates for (a). A unique live routing of (S, J) through the
butterfly (BC 25), more generally any expansion in which the routing terms
collapse by the binomial merge rule (BC 28), certifies 2-power norm. Both
are decided by the 2-adic trees of S and J, i.e. by the binary calculus,
with no reference to p.

`[D]` Reading. Each ingredient sits at one place:

- the DFT and the smooth domain: the orbit matrix is a Fourier minor
  (25.2);
- the binary/carry calculus (characteristic 2 in the sense of the residue
  field of pi): decides whether that minor is a unit times a power of pi,
  through routings on the 2-adic trees;
- characteristic 0: the minor is an algebraic integer, and a 2-power norm
  is a statement about it;
- the split prime: odd residue characteristic, so 2 and pi are units and a
  2-power-norm element cannot vanish; the only place p can act is
  condition (b), the vanishing of single coefficients e_j(T) modulo p,
  which is the single-coefficient form of WUP-p (Conjecture B for one
  window).

So on rotation orbits, the structural part of Conjecture L at the split
prime is field-free and decided by binary routing, and the arithmetic
part is reduced to nonvanishing of individual elementary symmetric
functions modulo p.

`[C, next]` Extend 27.5 beyond single orbits. For a family with several
rotation classes, the coupled minor of 26.2 is a sum over column sets of
products of Fourier minors and coefficient products (Cauchy-Binet across
classes). A certificate needs one column set on which the block structure
is triangular across classes (a shelling, 20.2 and 22.3, between classes)
and 2-power-norm within each class. That would give the coupling of 25.3
for families whose classes admit such a shelling.

**27.1-27.5 are proved, except the higher-digit description in 27.3
(stated as a reading). Coupling across classes beyond shellings, WUP-p
for single coefficients, and the prize remain open.**

## 28. Coupling across rotation classes: a Kruskal-rank theorem

Continuation, 2026-11-14. Analytic. Division of labour (agreed with a peer
session, 2026-11-14): this note takes Conjecture L for general subspaces W,
i.e. coupling across rotation classes (27.5 [C, next]); the peer takes the
coordinate hyperplanes {e_j = 0} and the pair-free core.

Setting: any field F containing mu_N (characteristic 0, or F_p with
N | p - 1). For a t-subset T and an exponent c, the coefficient vector of
the rotated locator Lambda_(zeta^c T), reindexed by j = t - i and with the
fixed column signs (-1)^j dropped, is (e_j(T) zeta^(cj))_(j=0..t) (25.1).

### 28.1 The family matrix is a Khatri-Rao product

`[P]` Let T_1, ..., T_q be t-subsets in distinct rotation classes and S a set
of exponents such that the sets zeta^c T_l (l <= q, c in S) are distinct and
their locators all lie in W. Let J_0 be the set of j in [0, t] with
e_j(T_l) != 0 for some l. Put

    A = [e_j(T_l)]_(l <= q, j in J_0),     Fh = [zeta^(cj)]_(c in S, j in J_0).

The q|S| coefficient vectors form the matrix U whose column j is the
Kronecker product a_j ⊗ f_j of the j-th columns of A and Fh: U is the
column-wise Khatri-Rao product A ⊙ Fh.

### 28.2 The Kruskal-rank lemma

For a matrix X let k(X) be its Kruskal rank: the largest k such that every
k columns are linearly independent (0 if some column is zero).

`[P]` **Lemma (Sidiropoulos-Bro; proof included).** k(A ⊙ Fh) >= min(k(A) + k(Fh) - 1, |J_0|).

Proof. Suppose a combination sum_(j in J') mu_j a_j ⊗ f_j vanishes, with all
mu_j != 0, |J'| = s <= k(A) + k(Fh) - 1. As a q x |S| matrix this says
A_J' diag(mu) Fh_J'^T = 0. Sylvester's inequality gives
0 >= rank(A_J') + rank(Fh_J') - s >= min(k(A), s) + min(k(Fh), s) - s, which is
at least 1 in each case (s at most both Kruskal ranks; between them; or
above both, where it is k(A) + k(Fh) - s >= 1). Contradiction. The argument
is linear algebra over any field.

### 28.3 Theorem (coupling across classes)

`[P]` In the setting of 28.1, let c_0 = |J_0| - dim(W ∩ F^(J_0)), the
codimension of W on the common coefficient support. If c_0 >= 1, then

    k(A) + k(Fh) <= |J_0| + 1 - c_0.

Proof. The rows of U are supported on J_0 and lie in W, so
rank U <= |J_0| - c_0 < |J_0|. By 28.2, rank U >= k(U) >= min(k(A) + k(Fh) - 1, |J_0|),
and the minimum cannot be |J_0|.

`[P]` **Corollary (polynomial unless degenerate).** If the classes are in
general position (k(A) = min(q, |J_0|)) and the rotation set is
Fourier-nondegenerate on J_0 (k(Fh) = min(|S|, |J_0|)), then
q + |S| <= |J_0| + 1 - c_0, so the family has at most
((|J_0| + 1 - c_0)/2)^2 <= (t + 1)^2/4 members.

### 28.4 What the two degeneracies are

`[D]` An exponential family in W must therefore make k(A) or k(Fh) small.

- k(Fh) small: some k columns of the Fourier submatrix with rows S are
  dependent, i.e. a Fourier minor of mu_N with rows S vanishes. On the
  smooth domain this happens structurally exactly as in BC 31: no
  transversal bijection (2-adic trees) or a kernel symmetry. The extreme
  case is S a coset of the exponent subgroup of order M: frequencies
  j, j' with j = j' mod M give proportional columns, so k(Fh) = 1 as soon
  as J_0 contains two frequencies in one residue class mod M. This is the
  H-invariant family of Conjecture L. Modulo a split prime the minors can
  also vanish accidentally (WUP-p); 2-power-norm minors cannot (27.5).
- k(A) small: some k frequencies carry linearly dependent coefficient
  columns across the classes, e.g. the classes share a lacunary pattern
  (a frequency where e_j vanishes on all but few classes) or have
  proportional coefficient columns. In characteristic 0 for pair-free
  sets, single zero columns are excluded by the peer's pair-free target;
  dependent columns across classes are the new, coupled condition.

`[D]` Scope. 28.3 needs a common rotation set S across the q classes. A
general family is a union of such blocks (group the classes by their
rotation sets, or pass to common sub-sets of rotations), and the blocks
interact only through W; combining blocks is the remaining coupling step.
For single members (|S| = 1) the theorem reduces to the trivial rank
bound; its content grows with the rotation multiplicity.

**28.2-28.3 are proved over every field containing mu_N. Combining blocks
with different rotation sets, the characterisation of small k(A), WUP-p and
the prize remain open.**

## 29. A tropical certificate for k(A), fed by exact 2-adic valuations

Continuation, 2026-11-14. Analytic. Place fence: characteristic 0 (the
2-adic valuation v = v_pi of Z[zeta_N], pi = 1 - zeta). Input from the peer
session (proxigap-20, scratch, not yet banked, reported 2026-11-14):
(P4) e_j(T) is not 0 modulo 4 for every pair-free T and every j, exhaustive
at N = 16 and N = 32, so v(e_j(T)) < N there; and a tie-set formula giving
v(sum_s zeta^s W_s) exactly from the 2-adic data of polyphase coordinates
(the case k = m - 1 gives v(e_j(T)) from the integer antipodal imbalances).

### 29.1 The lemma

`[P]` **Tropical determinant.** Let M be a k x k matrix over Z[zeta_N] and
V = (v(M_(a,b))). If the min-plus assignment problem
min over permutations sigma of sum_a V_(a, sigma(a)) has a unique minimiser, then
det M != 0 and v(det M) equals that minimum. Proof: in the Leibniz expansion
exactly one term has the minimal valuation, and v is non-archimedean.

`[P]` **Corollary (tropical Kruskal rank).** Let A = [e_j(T_l)] as in 28.1 and
V(A) its valuation matrix. Define kappa_trop(V) as the largest k such that for
every set of k columns there are k rows on which the assignment problem has
a unique optimum. Then k(A) >= kappa_trop(V(A)) in characteristic 0, and by
28.3,

    kappa_trop(V(A)) + k(Fh) <= |J_0| + 1 - c_0

for every family of q classes with a common rotation set inside W of
effective codimension c_0 >= 1.

### 29.2 How the peer's valuations enter

`[D]` Every entry of V(A) is v(e_j(T_l)), finite for pair-free T_l by the
peer's target and below N where P4 holds, and computable exactly by the
tie-set formula from the antipodal imbalances of T_l. Two classes give a
nonzero 2 x 2 minor on columns j, j' as soon as
v(e_j(T_1)) + v(e_j'(T_2)) != v(e_j'(T_1)) + v(e_j(T_2)). So k(A) is small only if the
valuation profiles j -> v(e_j(T_l)) of the classes are "tropically
collinear" on every small set of columns, a strong combinatorial
restriction on their 2-adic depths. When the assignment problem has ties,
the tie-set formula applied to the whole minor (expanded in the polyphase
basis zeta^s) decides it exactly.

`[D]` Fences. This certifies nonvanishing in characteristic 0 only. A
unique-minimum certificate does not make a minor a unit times a power of
pi, so it says nothing at the split prime; there 27.5's 2-power-norm
certificates (unique live routing) are the available field-free tool, and
the rest is WUP-p.

**29.1 is proved. Lower bounds for kappa_trop on actual families, block
combination (28.4), WUP-p and the prize remain open.**

### 29.3 Addendum: no uniform depth bound, and complete sections are tropically collinear

`[X, peer scratch]` The peer's P4 (e_j(T) not 0 modulo 4 for pair-free T,
true exhaustively at N = 16, 32) fails from N = 64 (two-hole all-plus family
V = [0, d) minus {0, d/2}, j = d/2 - 1, depth 2d at N = 64). Its proposed
replacement P8 (depth < 5d/2) also fails: BC 13's witness is a signed
section of V at N = 256 with v(e_63) = 384 = 3d, checked again here by
`experiments/binary_carry_separator.py` (check_depth_counterexample). The
all-plus V has depth 314 = 5d/2 - 6 there; the sign freedom reaches 3d. The
bound 5d/2 - 5 of the conditional note (9.46) is a theorem for complete
sections only. So no statement "depth < c d" with c <= 3 holds uniformly
for pair-free sets, as BC 13 already concluded.

`[P, from BC 4]` All complete sections share the valuation profile
v(e_j) = d - 2^(v_2(j)), 0 < j < d. Hence for a family of complete sections
every 2 x 2 tropical minor ties, kappa_trop = 1, and 29.1 gives nothing: the
bound of 28.3 for such families must come from k(Fh), i.e. from the
rotation sets. Sections with holes have profiles j -> v(h_j(H)) below the
threshold d - 2^(floor(log_2 j)) (BC 5), which differ between hole sets; the
peer is building the atlas of which hole sets are tropically collinear on
2-4 columns.

**Recorded: P4 and P8 refuted; complete-section families are bounded
only through their rotation sets.**

## 30. Two scales for k(A): supports by tropical profiles, signs by F_2 flip determinants

Continuation, 2026-11-14. Characteristic 0, pi-adic valuation v,
v(2) = d = N/2, Z[zeta]/(2) = F_2[y]/(y^d) with y = 1 + x (x = zeta mod 2).

### 30.1 Peer input (proxigap-20, scratch, 2026-11-14)

`[P]+[T], peer` **Profile law below the hole threshold.** For pair-free T
with missing classes H and b(d, j) = d - 2^(floor log_2 j), BC 5 gives
e_j(T) = (-1)^j h_j(H) modulo pi^b(d,j); so v(e_j(T)) = v(h_j(H)) whenever the
latter is below b(d, j), independently of the signs of T. One hole: 0. Two
holes at distance 2^u (q = N/2^u): h_j = 0 if q | j + 1, otherwise
v = 2^u (2^(v_2(j+1)) - 1). Checked by the peer on every two-hole support at
N = 32, 64 (2912 and 27392 cases).

`[P], peer` **2 x 2 collinearity.** Two two-hole sections with hole
distances u_1, u_2 are tropically collinear on columns (j, j') below the
threshold iff u_1 = u_2 or v_2(j+1) = v_2(j'+1), since the tropical minor
degenerates iff (2^(u_1) - 2^(u_2))(2^(v_2(j+1)) - 2^(v_2(j'+1))) = 0. Sections over
the same support are always collinear below the threshold: kappa_trop
sees supports, never signs.

`[P]+[T], peer` **Mod-4 certificate, 2 x 2.** For two rows over one support,
minor(j, j') = 2(a_j Delta_j' - a_j' Delta_j) modulo 4, a the common row mod 2,
Delta = (row_2 - row_1)/2 mod 2 = sum of flip derivatives
delta_r = x^r ebar_(j-1)(R - r) over the symmetric difference of the flip sets;
its valuation is d + (y-depth of that F_2 expression) when the latter is
below d. Checked by the peer on 400 random minors of complete-section
families at N = 32.

### 30.2 The k x k version

`[P]` **Lemma.** Let T_1, ..., T_k be sections over one support (same occupied
classes), with coefficient rows E_1, ..., E_k restricted to a column set J of
size k. Then E_i = E_1 modulo 2 for all i, Delta_i = (E_i - E_1)/2 has entries
in Z[zeta], and

    det[E_1; E_2; ...; E_k] = 2^(k-1) det[E_1; Delta_2; ...; Delta_k].

Hence v(minor) >= (k - 1) d, and if the F_2[y]/(y^d) determinant
D = det[a; Delta_2 mod 2; ...; Delta_k mod 2] has y-depth delta < d, then
v(minor) = (k - 1) d + delta exactly. Proof: subtract the first row from the
others (determinant unchanged), factor 2 out of each of the k - 1 new rows,
and read the remaining determinant modulo 2, where v(2) = d.

`[D]` Combined picture for the class matrix A of 28.1. Order its rows by
support. Across supports, valuations below the threshold are given by the
hole profiles (30.1) and certified tropically. Within a support, minors
start at depth (k - 1)d and are certified by determinants over F_2[y]/(y^d) of
the flip derivatives delta_r = x^r ebar_(j-1)(R - r). A minor mixing supports
is certified when its leading part is block-triangular for this two-scale
order: a unique tropical optimum across supports, times nonzero F_2 flip
determinants within each support. So k(A) is bounded below by a
combination of (i) the number of tropically independent hole types among
the supports and (ii) the F_2[y]/(y^d)-rank of the flip derivatives within
each support.

`[D]` The flip derivatives within a support are records of the support
minus one point, reduced mod 2: the same objects as BC 12's affine layer.
Their F_2-span is what decides (ii); the peer measured spans of dimension
3 to 9 out of 16 at N = 32 for single columns. The relevant quantity here
is the rank of the matrix [delta_r(j)]_(r, j in J) over F_2[y]/(y^d), across
columns.

**30.2 is proved. The two-scale certificate, lower bounds for k(A) on
actual families, and block combination remain open. The prize is not
proved.**

### 30.3 Peer result: the flip module has q-factorial elementary divisors

`[T], peer (proxigap-20, 2026-11-14; to be banked as round note 234)` For the
complete support R = [0, d), the matrix with rows a (the common row mod 2)
and delta_r (r in R), columns j = 1..t, over F_2[y]/(y^d), has invariant-factor
depths exactly 0, 0, s_1, ..., s_K with s_k = sum_(i<=k) 2^(v_2(i)) (1, 3, 4, 8, 9,
11, 12, 20, ...), the pi-adic valuation of the q-factorial prod_(i<=k)(1 - zeta^i),
and K = max{k : s_k < d}. Ranks 9, 16, 25 at N = 32, 64, 128. Every two-hole
support has the same profile except holes at distance d/2 (rank one less).
Since s_k is about (k/2) log_2 k, the rank is about 2d / log_2 d.

`[D]` Scope of this cap. It bounds what the second-order certificate of
30.2 can certify: a k x k minor of a same-support family with k above this
rank has zero leading F_2 determinant, so it lies deeper than (k - 1)d and
30.2 is silent. It does not bound the true characteristic-0 rank of the
family: the rows are exactly a + 2 Delta_T over Z[zeta], and deeper digits
(the quadratic carry layer of BC 12 and beyond) can still separate them.
So at large N, same-support families must be controlled in 28.3 either
through their rotation sets (k(Fh)) or through certificates at depth
beyond 2d, where BC 13 shows the depth itself is not uniformly bounded.

`[D]` The q-factorial divisors match the complete-section valuation law
v(e_j(S)) = d - 2^(v_2(j)) (BC 4), which comes from the Gaussian binomial
formula; a proof of 30.3 by the q-binomial form of complete sections is the
natural route (peer's suggestion).

## 31. A complete theorem for progression rotation sets: excess implies isotropy (Krylov form), and the limit of rotation coupling

Continuation, 2026-11-14. Analytic, any field F containing mu_N (in
particular F_p with N | p - 1). Peer's banked round note section 234
(commit 18ce5a5e) supplies the class-rank inputs.

### 31.1 The theorem

Setting of 28.1, reindexed j = 0..t: classes T_1, ..., T_q with coefficient
rows (e_j(T_l))_j spanning a subspace V of F^(t+1), r_A = dim V; rotation by
zeta^c acts by D^c, D = diag(zeta^j). For a step g let M = ord(zeta^g) and,
for a residue rho modulo M, let pi_rho be the coordinate projection onto
{j : j = rho mod M}. Define the H-hull of V, H = <zeta^g>, as

    hull_g(V) = direct sum over rho of pi_rho(V).

`[P]` **Theorem.** If W contains every rotated locator zeta^c T_l with
c in {c_0, c_0 + g, ..., c_0 + (s-1)g} and l <= q, then

    dim W >= min(dim hull_g(V), r_A + s - 1).

Equivalently: either r_A + s <= dim W + 1, or W contains D^(c_0) hull_g(V), a
subspace invariant under H, and isotropy holds.

Proof. The rotated rows span D^(c_0)(V + D_g V + ... + D_g^(s-1) V), with
D_g = D^g = diag(zeta^(gj)). Let K_i = V + D_g V + ... + D_g^i V. If K_(i+1) = K_i then
K_i is D_g-invariant. D_g is diagonal with eigenvalue zeta^(gj), which depends
exactly on j mod M, so its invariant subspaces are direct sums over residues
of subspaces of the coordinate blocks, and the smallest one containing V
is hull_g(V). So dim K_i grows by at least one per step until it reaches
hull_g(V), and dim K_(s-1) >= min(dim hull_g(V), r_A + s - 1). Multiplying by the
invertible D^(c_0) preserves dimensions, and all of it lies in W.

`[P]` **Corollaries.**
1. If M > t (the step has order larger than the window, e.g. g odd with
   t < N), every residue block is a single coordinate and hull_g(V) is the
   coordinate subspace on the union support of the classes. For classes
   whose union support is all of [0, t] (for instance any family containing
   a complete section: BC 4 shows e_j(S) != 0 for all j), hull_g(V) is the
   whole space, so W proper forces r_A + s <= dim W + 1 <= t + 1 - c + 1.
2. If M <= t, the alternative "W contains hull_g(V)" is the statement that W
   contains the H-saturation of the classes' coefficient space: the
   H-invariant mechanism of Conjecture L, now forced rather than assumed.
3. The inputs are only r_A (an ordinary rank, not a Kruskal rank) and the
   progression. r_A is bounded below by the peer's certificates: tropical
   profiles across supports and F_2 flip determinants within a support
   (round note 234; 30.2 here).

### 31.2 The limit of rotation coupling

`[D]` 28.3, 31.1 and every argument through rotations bound the rotation
multiplicity s of a family, at most N. The exponential families of
Conjecture L are exponentially many classes (the H-invariant sets are
unions of cosets chosen in C(N/M, ...) ways), each with small rotation
multiplicity. For many classes with s = 1, 31.1 reduces to r_A <= dim W,
which says nothing about q: q classes can have dependent coefficient rows
far beyond dim W. Bounding the number of classes is a point count of split
divisors inside a linear space, and linear algebra on rotations cannot do
it. The tools that bound class counts are the private-point and shelling
theorems (19.3, 22.3: combinatorial certificates of independence) and, in
characteristic 0, the union-middle energy inequality (24.2), whose inverse
theorem (24.3 [C]) is the missing step. So the structural closing proof of
Conjecture L needs the inverse energy theorem (or an equivalent count of
classes), not more rotation coupling.

**31.1 is proved over every field containing mu_N. Conjecture L, its
inverse energy step, WUP-p and the prize remain open.**

### 31.3 The energy inequality averaged over Galois: a statement about integers

`[P]` For a multiset M of roots of unity and an index j let
imb_j(M) = (c_r - c_(r+d))_(r<d), where c_r counts the j-submultisets with
exponent sum r modulo N. By BC 2 the mean of |sigma(e_j(M))|^2 over the N/2
complex embeddings sigma is ||imb_j(M)||^2. Apply 24.2 to each conjugate family
(sigma maps the family to its dilate inside sigma(W), of the same dimension)
and average; by Cauchy-Schwarz the mean of the squared left sides is at least
the square of their mean. So, for a family D of t-subsets whose locators lie
in W,

    ( sum_(T in D) Ebar_T )^2  <=  dim W . sum_(T, T' in D) ||imb_t(T ⊎ T')||^2,
    Ebar_T = sum_(j=0..t) ||imb_j(T)||^2.

`[D]` Every quantity is a nonnegative integer computed from subset-sum
distributions, so the inverse theorem of 24.3 can be posed purely
combinatorially: a family whose pairwise middle-index imbalance energies of
unions are, on average, a 1/dim W fraction of its self-energies must
concentrate on H-invariant sets. Peer's round note 235 (commit 4444a4db)
proves the ruler law (q-factorial elementary divisors of the flip module)
for complete supports; that is a 2-adic statement and enters only through
r_A in 31.1, not through this energy.

### 31.4 The inverse energy conjecture fails as stated in codimension one

`[T], peer (proxigap-20, 2026-11-14, scratch)` kappa^2 = Galois-averaged squared
cosine ||imb_t(T ⊎ T')||^2 / (Ebar_T Ebar_T') (the normalisation of 24.2; the square
root in a message of this session was a slip), exact in Z[zeta], 150 members
per class, 4000 sampled pairs, random baseline 1/(t+1):

| window | class | mean kappa^2 / baseline | median kappa^2 |
|---|---|---:|---:|
| e_3 on 6-subsets, N = 16 | antipodal | 1.78 | 0.125 |
| | reflection | 1.28 | 0.125 |
| | mu_4-coset plus 2 | 1.27 | 0.188 |
| | random pair-free | 1.50 | 0.049 |
| e_7 on 14-subsets, N = 32 | antipodally closed | 2.57 | 0.052 |
| | structured, classes a, b | 1.38 | 0.032 |
| | class c, non-sporadic | 1.47 | 0.026 |
| | sporadic (O026 198) | 1.35 | 0.040 |
| | random pair-free | 1.90 | 0.0033 |

`[X]` The inverse theorem of 24.3 in the form "high union-middle energy
forces symmetry" is false in codimension one: sporadic zeros of e_7 are as
coherent as structured ones (by mean and by median), and only the
antipodally closed class is clearly elevated. Membership in a hyperplane
raises the median about tenfold over random pair-free sets, but symmetry
adds nothing further. Means are dominated by tails (random pair-free sets
have the largest mean and a median twenty times below baseline), so
medians or trimmed means are the right statistic.

`[D]` Two readings. (i) In codimension one the energy inequality is
weak by construction: it forces only dim W >= about 1/mean kappa^2, here about 11
of 15, so it cannot distinguish families. (ii) The natural baseline for
vectors inside W is 1/dim W, not 1/(t+1); against 1/dim W = 1/14 at N = 32 the
zero classes sit near 1.3 times baseline, about what vectors confined to W
give. The inverse theorem, if true, must be stated as excess energy over
the 1/dim W baseline, and tested where dim W is well below t + 1. The peer
is computing the joint zero set of (e_6, e_7) on 14-subsets of mu_32
(codimension two), where Conjecture A predicts that almost all zeros are
structured.

### 31.5 Codimension two: the count follows Conjecture A, the energy does not; the energy route is retired

`[T], peer (proxigap-20, 2026-11-14, to be banked in the round note)` On all
723,280 zeros of e_7 on 14-subsets of mu_32 (O026 220), with every e_j computed
exactly:

| window | zeros | antipodal | structured a/b | class c other | sporadic |
|---|---:|---:|---:|---:|---:|
| e_7 | 723,280 | 1.58% | 91.46% | 5.50% | 1.45% |
| e_7, e_1 | 11,440 | 100% | 0 | 0 | 0 |
| e_7, e_3 | 28,048 | 40.79% | 59.21% | 0 | 0 |
| e_7, e_5 | 11,440 | 100% | 0 | 0 | 0 |
| e_7 with e_2, e_4 or e_6 | 0 | | | | |

By reciprocity e_j and e_(14-j) vanish together, so the window (e_7, e_j) is
the coordinate subspace {e_7 = e_j = e_(14-j) = 0}, codimension three for
j != 7. The (e_7, e_1) row is a theorem: e_1 = p_1 = 0 forces pair-closure
(Lam-Leung). Against the measured span dimension of each family, kappa^2
shows no excess for the surviving structured families (median 0.38-0.60 of
1/dim span).

`[D]` Conclusions. (i) The count behaves as Conjecture A predicts: every
sporadic zero and every class-(c) mechanism of the codimension-one window
disappears once a second coefficient must vanish, leaving antipodal
closure or the structured classes a/b. (ii) The union-middle energy does
not see symmetry at any codimension tested, so the inverse energy theorem
(24.3) is retired as a route; 24.2 and 31.3 remain true inequalities. (iii)
The closing structural statement to target is a rigidity theorem: the
joint zeros of two window coefficients (with their reciprocal partners)
are antipodally closed or lie over a structured configuration one level
down. It holds exhaustively for the e_7 windows at N = 32 (peer).

**The energy route is retired. Codimension-two rigidity is the target;
it is not proved.**

## 32. Odd-window descent: codimension rigidity at level N is Conjecture L at level N/2

Continuation, 2026-11-14. Harness: `experiments/dyadic_odd_window_descent_audit.py`
(stdlib, about one second). Exact identities in any field containing mu_N.

### 32.1 The descent identity

`[P]` Write a subset T of mu_N as antipodal pairs {+-y_i} (i <= n_P) and
singles S, pair-free and in classes disjoint from the pairs. Then
E_T(z) = prod_i (1 - y_i^2 z^2) . E_S(z), so with

    Q(w) = prod_i (1 - y_i^2 w),     R_S(w) = sum_m e_(2m+1)(S) w^m,     R_S^even(w) = sum_m e_(2m)(S) w^m,

    e_(2m+1)(T) = [w^m](Q . R_S),     e_(2m)(T) = [w^m](Q . R_S^even).

The squares y_i^2 are distinct points of mu_(N/2), so Q is a split divisor
of w^(N/2) - 1 of degree n_P. (The harness checks the identity on 300 random
sets at N = 16, 32.)

`[P]` **Reduction.** For a set J' of indices, the T with e_(2m+1)(T) = 0 for
all m in J' and singles S are exactly the T whose pair locator Q lies in the
linear subspace

    W(S) = {Q : [w^m](Q R_S) = 0 for m in J'}

of polynomials of degree n_P. So the number of odd-window zeros with a
given singles set S is |Div_(n_P)(w^(N/2) - 1) ∩ W(S)|, restricted to roots
outside the squares of S's classes: Conjecture L at level N/2, for a
subspace determined by S. Odd-window rigidity at level N is a family of
Conjecture-L instances one level down, indexed by the singles.

`[P]` **The two ends.** If S is empty, every odd coefficient of T vanishes
(T is pair-closed): the antipodal family. If S is nonempty and pair-free,
R_S != 0 in characteristic 0: otherwise e_1(S) = 0, which forces S to be
pair-closed (Lam-Leung). If T is pair-free (no pairs), Q = 1 and the
conditions are the vanishing of odd coefficients of a pair-free set: the
peer's pair-free target.

### 32.2 The (e_5, e_7, e_9) window at N = 32, two singles

`[P]+[T]` For |T| = 14 and |S| = 2, R_S is the nonzero constant e_1(S), so the
conditions m = 2, 3, 4 say e_2(U) = e_3(U) = e_4(U) = 0 for the 6-subset
U = {y_i^2} of mu_16. No 6-subset of mu_16 has e_2 = e_3 = 0 (exhaustive over
8008 subsets: 7616 have no vanishing e_1..e_5, 336 have only e_3 = 0, and
the 56 pair-closed ones have e_1 = e_3 = e_5 = 0). So two singles never give
a zero of this window. This is one case of the peer's exhaustive
observation that every (e_7, e_5) zero at N = 32 is antipodal, now explained
by descent.

### 32.3 What this gives the joint programme

`[D]` The descent turns the codimension rigidity of round note 236 into
the general-W problem of this note (Conjecture L at level N/2 with
W = W(S)), so the two halves of the agreed split meet here. For few singles,
R_S has low degree and W(S) is close to the window condition on Q itself,
so the recursion is self-similar: a window at level N with s singles
becomes a window of about the same codimension at level N/2 on the
pair locator. A proof of rigidity by induction on N would need, at each
level, either an empty Div ∩ W(S) for nonempty S (as in 32.2) or a
structured description of it; the base cases are finite and exhaustive.

**32.1 is proved; 32.2 is proved with an exhaustive check at N = 16. The
induction, Conjecture L at level N/2 for general W(S), WUP-p and the prize
remain open.**

### 32.4 The induction, stated precisely

Peer's round note 236 (commit 9b14f637, harness `experiments/o026yt_codim_rigidity.py`)
banks the codimension census; the (e_7, e_5) row at N = 32 is exhaustive
there. 32.1-32.2 supply its conceptual proof route.

`[P]` For a window J of coefficient indices and a subset T of mu_N with
pairs U = {y_i^2} (a subset of mu_(N/2)) and singles S, 32.1 gives:

- **No singles (T pair-closed).** All odd e_j(T) vanish and
  e_(2m)(T) = (-1)^m e_m(U). So T is a zero of J iff U is a zero of the halved
  even window J/2 = {m : 2m in J} at level N/2. Pair-closed zeros at level N
  are exactly lifts of zeros one level down.
- **Nonempty singles.** T is a zero of J iff Q = prod (1 - u w), u in U, lies in

      W_J(S) = {Q : [w^m](Q R_S) = 0 for 2m + 1 in J, [w^m](Q R_S^even) = 0 for 2m in J},

  with R_S != 0 for nonempty pair-free S (Lam-Leung).

`[C]` **Rigidity induction.** Call a window zero at level N structured if it
is a lift of a structured zero at level N/2 (no singles) or lies in a listed
symmetric family. Then rigidity R(N, J) follows from

(a) R(N/2, J/2) (the pair-closed part, by the first bullet);
(b) for every nonempty pair-free S: the split divisors of w^(N/2) - 1 inside
    W_J(S) are structured or absent (Conjecture L at level N/2 for W_J(S));
(c) for T with no pairs: the pair-free statement for the window J (the
    peer's lane).

32.2 is one instance of (b): J = {5, 7, 9}, N = 32, |S| = 2, where W_J(S) forces
e_2 = e_3 = e_4 = 0 on a 6-subset of mu_16, and there is none.

**The induction is stated; (b) for general S and (c) are the open inputs.
The prize is not proved.**

### 32.5 The singles become virtual points: descent lands on augmented multisets

`[P]` For nonempty pair-free S, R_S(0) = e_1(S) != 0 (Lam-Leung), so over an
algebraic closure R_S(w) = e_1(S) prod_k (1 - rho_k w) with
deg R_S = floor((|S| - 1)/2), and likewise R_S^even(w) = prod_k (1 - sigma_k w)
(constant term 1). Hence, with Q = prod_(u in U)(1 - u w),

    e_(2m+1)(T) = (-1)^m e_1(S) e_m(U ⊎ V_S),     e_(2m)(T) = (-1)^m e_m(U ⊎ V'_S),

where V_S = {rho_k} and V'_S = {sigma_k} are the virtual points of the singles
(algebraic numbers, roots of unity only in special cases). So T is a zero of
an odd (even) window J at level N iff the augmented multiset U ⊎ V_S
(U ⊎ V'_S) is a zero of the halved window at level N/2. For |S| = 2 there is
no odd virtual point (V_S empty), which is 32.2; for |S| = 4 there is one,
-e_3(S)/e_1(S) up to inversion.

`[D]` This is the shape of the gap theorem for augmented multisets of O026
section 117(d) (PRIZE_GRAPH, O2), reached from the opposite direction:
there the augmented multiset came from a line's structure, here from the
singles of one error set under the fold. One difference: 117(d) takes the
augmenting multiset D inside Z/2^m (roots of unity), while the virtual
points V_S are general algebraic numbers. Part (b) needs 117(d) extended to
algebraic augmenting points of this specific form (roots of the odd part of
a pair-free locator), and reduces to 117(d) itself only when they are roots
of unity. Part (b) of 32.4 is therefore: at level N/2,
the window zeros of U ⊎ V_S, U a set of roots of unity and V_S the virtual
points of a pair-free S, are structured or absent. Structured cases are
those where the virtual points are themselves roots of unity completing a
symmetric configuration with U.

**32.5 is proved. Part (b) in this form is O026 117(d)'s conjecture at level
N/2. The prize is not proved.**

### 32.6 Galois doubling of the descent conditions (characteristic 0)

`[P]` Let tau be the automorphism zeta_N -> -zeta_N of Q(zeta_N); it fixes
Q(zeta_(N/2)). The pair locator Q(w) = prod (1 - u w), u in mu_(N/2), has
coefficients in Q(zeta_(N/2)), so tau(Q) = Q. Applying tau to the odd-window
conditions [w^m](Q R_S) = 0 (m in J') gives [w^m](Q tau(R_S)) = 0. Hence

    Q in W(R_S) ∩ W(tau R_S) = W(span{R_S, tau R_S}).

Writing R_S = R^A + zeta_N R^B with R^A, R^B over Q(zeta_(N/2)), this says Q must
satisfy the window conditions for both channels R^A and R^B (the two-channel
descent of BC 26, applied to the singles). If R_S and tau(R_S) are not
proportional, each odd condition becomes two independent conditions on Q.
The same holds for the even conditions with R_S^even.

`[P]` The exceptional singles are those with tau(R_S) proportional to R_S. They
include every one-parity S (S inside one coset of mu_(N/2): then R_S lies in
zeta^epsilon Q(zeta_(N/2))[w]). For |S| = 4, where R_S = e_1(S) + e_3(S) w,
proportionality is exactly rho(S) = -e_3(S)/e_1(S) in Q(zeta_(N/2)).

`[T], peer (proxigap-20, scratch)` Over all 575,360 pair-free 4-subsets of
mu_64: rho(S) lies in Q(zeta_32) for 65,408 (11.37%): the 58,240 one-parity
sets, and 7,168 mixed-parity sets (most common pairwise 2-adic distance
patterns (1,1,1,2,2,3), (1,1,1,1,2,2), (1,1,1,1,2,3)).

`[D]` Reading. For generic singles the descent doubles the codimension of
the condition on the pair locator, so zeros with such singles must come
from a double gap of Q at level N/2, which is Conjecture A one level down.
Zeros with a single gap need tau-symmetric singles. This is the mechanism
behind O026 section 214's finding (symmetric singles necessary for the
dominant sporadic shape), now a characteristic-0 statement for every
window with an odd condition. Characteristic-0 only: at a split prime there
is no tau (BC 29).

**32.6 is proved. Classifying the tau-symmetric singles and the remaining
matching problem are open. The prize is not proved.**

### 32.7 Peer census at N = 64, four singles: every zero goes through pairs one level down

`[T], peer (proxigap-20, 2026-11-14, banking as round note 237)` Exhaustive
over all 347,373,600 13-subsets U of mu_32 and all 575,360 pair-free 4-sets S
of mu_64, for the windows (e_15, e_(2m+1), e_(29-2m)), computed modulo a 61-bit
prime p = 1 mod 64, with 120 sampled zeros verified exactly in Z[zeta_64]:

- No pair-free U has D_m(U) = q_7 q_(m-1) - q_m q_6 = 0 for any m in 1..6, and
  none has a double gap q_6 = q_7 = 0. A nonzero residue modulo p is a
  nonzero algebraic integer, so this nonvanishing is exact in
  characteristic 0 (theorem by exhaustion).
- The even-m windows (e_5, e_9, e_13) have no U with D_m = 0 at all.
- The odd-m windows are populated only by U containing antipodal pairs at
  level 32 (for example m = 3, U = {0,1,2,3,4,5,6,8,9,16,17,20,24},
  S = {7,11,31,51}, e_15 = e_7 = e_23 = 0 exactly).
- The zero counts agree exactly at a second prime
  p' = 2305843009213692097 = 1 mod 64, so they are exact unless the same
  accident occurs at both primes. Banked as round note 237 (commit
  49961a8b, harness `experiments/o026yu_*`, C census
  `experiments/o026yu_window64_census.c`).

`[D]` In the language of 32.4: part (c) never fires in this stratum, and
every zero passes through pairs at level 32, the next descent step of 32.1,
where U splits again into level-32 pairs and singles with their own
virtual points. The recursion of 32.4 is the mechanism the data follow at
N = 64 for four singles.

### 32.8 Galois amplification along the layer tower (characteristic 0)

`[P]` By the layer expansion (BC 19), E_T(z) = prod_i E_(S_i)(eps_i z^(2^i)) with
pair-free layers S_i in mu_(N/2^i) and signs eps_i. For 0 <= r <= m split

    E_T(z) = A_r(z) . B_r(z^(2^r)),   A_r = prod_(i<r) E_(S_i)(eps_i z^(2^i)),   B_r(w) = prod_(i>=r) E_(S_i)(eps_i w^(2^(i-r))),

so B_r has coefficients in Q(zeta_(N/2^r)). Let G_r = Gal(Q(zeta_N)/Q(zeta_(N/2^r))),
of order 2^r; it fixes B_r. If [z^j](A_r(z) B_r(z^(2^r))) = 0 for j in J, then for
every sigma in G_r also [z^j](sigma(A_r)(z) B_r(z^(2^r))) = 0. Hence the deep part
B_r satisfies the window conditions against every element of

    calA_r = span over Q(zeta_(N/2^r)) of {sigma(A_r) : sigma in G_r},

and the number of independent conditions on B_r is multiplied by
dim calA_r <= 2^r (up to dependences inside the window).

`[P]` r = 1 is 32.6 (A_1 = E_(S_0), B_1 = Q). dim calA_r < 2^r exactly when the
shallow layers are Galois-degenerate: their product has fewer independent
conjugates over Q(zeta_(N/2^r)), as for one-parity layers or the descending
4-sets of 32.6.

`[D]` Reading for rigidity. A window zero must either have Galois-degenerate
shallow layers, or have deep layers B_r satisfying dim calA_r times as many
conditions as the window imposes, at every r. Generic shallow layers
therefore push the problem to ever more constrained deep layers, which is
the mechanism the N = 64 census of 32.7 shows (no pair-free U; every zero
through pairs one level down). The base layer statement (r = 0, one layer)
is the pair-free conjecture; the full statement is a multi-scale
non-lacunarity for products of pair-free layer polynomials at scales
1, 2, 4, ..., with exceptions only from Galois-degenerate layers.
Characteristic 0 only (no Galois action at a split prime, BC 29).

**32.8 is proved. Classifying Galois-degenerate layers, the multi-scale
statement, WUP-p and the prize remain open.**

### 32.9 Two singles at N = 64 (peer), and the six-singles case split

`[P]+[T], peer (proxigap-20, 2026-11-14; banked as round note 238, commit
b0a64c4a, harness `experiments/o026yv_two_singles64.py`)` For |S| = 2, R_S = e_1(S) is
constant, so the odd window (e_15, e_(2m+1)) holds iff e_7(U) = e_m(U) = 0 at
level 32. The zeros are exactly (round note 236's level-32 window zeros)
times 612 = C(18, 2).4, the pair-free S avoiding U's classes: 11,440 . 612,
28,048 . 612 and 11,440 . 612 for m = 1, 3, 5, none for m = 2, 4, 6 (18 random
cases verified exactly). The even windows have e_(2m)(T) = q_m + s_1 s_2 q_(m-1)
with s_1 s_2 in mu_64; since the q lie in Q(zeta_32), a zero needs s_1 s_2 in mu_32
or q_m = q_(m-1) = 0, and exhaustively over all 723,280 e_7-zeros U neither
happens: no even-window zeros with two singles. So R(64, J) holds for two
singles: odd windows structured through level 32, even windows empty.
Both outcomes were predicted by 32.8.

`[P]` **Six singles, odd windows with two odd conditions.** Put
r = (e_1, e_3, e_5)(S) and v_k = (q_k, q_(k-1), q_(k-2)) over Q(zeta_32), fixed by tau.
The conditions are r . v_7 = r . v_m = 0, and by tau also tau(r) . v_7 = tau(r) . v_m = 0.

- If S does not descend (r and tau(r) independent), both lie in the
  orthogonal complement of span(v_7, v_m), so rank[v_7; v_m] <= 1: two
  equations on U alone, after which S needs only r . v_7 = 0.
- If rank[v_7; v_m] = 2, then r is proportional to v_7 x v_m, a point of
  P^2(Q(zeta_32)), so S must descend (tau r proportional to r).

So the six-singles census splits into a scan of U alone (rank-one
condition) and a join restricted to descending S, never the full
U x S product.

**32.9's case split is proved; the six-singles census is the peer's next
run.**
