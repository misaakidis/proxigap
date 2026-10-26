# Replica symmetry breaking, Parisi's formula and simple glasses for STARK safety

**2026-10-26. [C] research programme using RSB as a trial framework; [D]
elementary finite identities and literature readings. No new prize bound.**

This develops the [configuration/protocol programme](GLASS_CONFIGURATION_PROTOCOL_20261026.md)
using replica symmetry breaking (RSB), Parisi's variational formula and the
theory of simple structural glasses. The objective remains a finite upper
bound covering every admissible adversarial line or strategy without listing
individual lines. The primary observable is occupied challenge fibers.

## 1. The structural-glass transfer: internal entropy versus number of states

**[D] Literature.** Monasson's
[replicated-state construction](https://arxiv.org/abs/cond-mat/9503166) and
[Mézard–Parisi's cloned-liquid formulation](https://arxiv.org/abs/cond-mat/9807420)
separate the multiplicity within a glass state from the number of states.
The [contents of *Theory of Simple Glasses*](https://www.cambridge.org/core/books/abs/theory-of-simple-glasses/contents/7DB227B576700B4B638C6813CF8ED701)
by Parisi, Urbani and Zamponi explicitly connect hierarchical free-energy
landscapes, Gardner stability, complexity, sphere packing and jamming.
These supply the organising questions here. Their infinite-dimensional
liquid results are not theorems about finite-field certificate systems.

**[D] Exact finite construction.** Fix a line L and a finite certificate
family with a well-defined map `T -> gamma_T` whose image is the relevant
bad-challenge set. Restrict to the open remainder if desired, using only that
restricted family's image throughout. Define

```text
W_gamma = {T : gamma_T = gamma},     n_gamma = |W_gamma|,
B_L = #{gamma : n_gamma > 0},        N_L = sum_gamma n_gamma,
Xi_L(m) = sum over occupied gamma of n_gamma^m,
phi_L(m) = log Xi_L(m),              0 <= m <= 1.
```

All logs in this note are natural. For nonempty families:

```text
Xi_L(0) = B_L,                 Xi_L(1) = N_L,
B_L <= Xi_L(m) <= N_L,         0 <= m <= 1.
```

If the family is empty its image count is zero and needs no logarithm.
The value at m=0 is explicitly a sum over occupied fibers; there is no 0^0
convention. Real m is defined directly by the finite sum, without replica
analytic continuation. At positive integer m, Xi counts ordered m-tuples of
certificates sharing the same challenge.

**[C] Physical interpretation to investigate.** A challenge fiber plays the
role of a state with internal entropy `log n_gamma`, and `log B_L` is its
state-count complexity. This is an exact partition into algebraic classes;
it is not yet a decomposition into metastable glass basins. In particular,
one fiber may contain several overlap clusters, and nearby certificates may
belong to different challenge fibers. Both distinctions must be retained.

## 2. A finite complexity curve we can actually define

**[D] Elementary identities.** With
`p_m(gamma) = n_gamma^m / Xi_L(m)` and `ell_gamma = log n_gamma`,

```text
phi'_L(m)  = E_m ell_gamma,
phi''_L(m) = Var_m(ell_gamma) >= 0,
S_L(m)    = phi_L(m) - m phi'_L(m)
          = -sum_gamma p_m(gamma) log p_m(gamma),
S'_L(m)   = -m Var_m(ell_gamma) <= 0.
```

Consequently `S_L(0) = log B_L`. This is a finite entropy identity, not a
claim that the thermodynamic Monasson complexity formula applies unchanged.
Integrating the derivative gives another useful bookkeeping identity:

```text
log B_L = log N_L - E_1 log n_gamma
          + integral from 0 to 1 of m Var_m(log n_gamma) dm.
```

It displays the missing information explicitly: the total witness count
alone cannot determine the number of occupied fibers. Large internal
multiplicity and heterogeneity of multiplicities have different effects.
The tilted measure p_1 is certificate-weighted; p_0 is uniform on occupied
challenges. Sampling certificates uniformly samples p_1, not p_0.

**[C] Sufficient safety target.** For a desired challenge-count budget B,
seek a proved, finite, line-uniform upper bound `U_C(m)` with

```text
Xi_L(m) <= U_C(m) <= B     for every admissible L,
```

at some `0 < m <= 1`, or directly at m=0. A bound at positive m is sufficient
because each occupied fiber contributes at least one. It can be loose if
fibers are large. A fitted free energy or a stability diagnostic is not this
upper bound.

## 3. Use RSB to propose the comparison structure

**[C] One-step trial.** Use a two-level overlap description: correlations
within a candidate certificate cluster and correlations between clusters.
Couple replicas to the same challenge when evaluating Xi; then resolve
possible subclusters within that fiber. The first block structure is a
1RSB-inspired trial, not evidence that a physical 1RSB phase exists.

Retain folded locator coefficients, sheet choices and even/odd components
in the feature map. A concrete preliminary vector is
`Q_j(T,T') = 1[s_j(T) = s_j(T')]`, where `s_j` records the first j symbols
of a specified, faithful encoding of that data. Each Q_j is a positive
semidefinite equality kernel. A common-prefix hierarchy is ultrametric by
construction, but that fact says nothing about the law of algebraic fibers.
Its value must be demonstrated by an inequality for Xi.

**[C] Further breaking.** Allow several nested blocks, and ultimately a
functional overlap parameter, if the one-step description loses necessary
correlations. In the structural-glass literature the Gardner transition
motivates testing stability of 1RSB against further breaking; the
[full-RSB hard-sphere work](https://arxiv.org/abs/1310.2549) supplies that
model. A STARK replicon or stability eigenvalue cannot be asserted until a
specific variational functional and its admissible perturbations are defined.
Finite replica laws remain exchangeable; choosing a block ansatz does not
by itself establish spontaneous symmetry breaking.

**[D] A recursion warning.** If a fold divides a fiber into branches,
`n_gamma = sum_b n_gamma,b`. For `0 < m < 1`,

```text
(sum_b n_gamma,b)^m <= sum_b n_gamma,b^m.
```

Thus a branchwise estimate is an upper bound, but can overcount the same
challenge repeatedly. Scalar branch counts discard this correlation.
An effective RSB recursion must retain cross-branch challenge compatibility
or bound the resulting loss explicitly. This is one concrete place where
the hierarchy must do mathematical work.

## 4. Parisi's formula: use the actual variational architecture

**[D] Source theorem, with conventions.** In the zero-field SK model let the
Gaussian Hamiltonian have covariance `E H_n(sigma) H_n(tau) = n xi(q)`,
where `q` is the spin overlap and `xi(q) = beta^2 q^2/2`. For a probability
measure zeta on [0,1], write `alpha(q) = zeta([0,q])`. Define Phi by

```text
partial_q Phi = -xi''(q)/2 * (partial_xx Phi + alpha(q)(partial_x Phi)^2),
Phi(1,x) = log cosh x,
P(zeta) = log 2 + Phi(0,0) - (1/2) integral_0^1 q xi''(q) alpha(q) dq.
```

The Parisi formula identifies the limiting quenched pressure
`lim_n (1/n) E log sum_sigma exp(H_n(sigma))` with `inf_zeta P(zeta)`.
See [Talagrand's proof](https://annals.math.princeton.edu/2006/163-1/p04).
The sign here is for pressure, rather than physical free energy.

**[C] Proposed use in the certificate problem.** Seek an analogue of

```text
log Xi_L(m) <= F_C,m[zeta] + E_C,m[zeta]     for every admissible L,
```

where F is a tractable hierarchical functional and E is an explicit finite
comparison error. If established, taking the infimum over the trial measures
would give a configuration bound. The overlap parameter should encode the
faithful locator data above, possibly as a vector or matrix order parameter;
there is no reason yet to force it into the scalar SK form.

The SK PDE is a reference construction, not the missing STARK functional.
Here no Gaussian covariance xi, interpolation remainder or error estimate
has been established. Matching an empirical covariance is insufficient:
higher dependencies can alter the zero level and the occupied-fiber count.
The [existing Guerra audit](../Proxigap/Domain/ROUTES.md) also prohibits
replacing the worst-case line by an average-over-lines endpoint.

## 5. Structural glasses and packing: a specific bridge to try

**[C]** Express compatibility of several replicas through the overlap data,
then search for positive semidefinite constraints on those data. These are
valid finite constraints whether or not ultrametricity holds. A packing dual
certificate could then certify the proposed variational upper bound; RSB
would organise which correlations enter that certificate. A proposed
hierarchy must admit every real certificate family, or its bound could
exclude the very adversary being bounded.

The analogy with cages is a family of algebraically compatible witnesses
around a reference certificate. A constrained overlap count, in the spirit
of [Franz–Parisi](https://arxiv.org/abs/cond-mat/9503167), can test whether
that neighborhood is large or isolated. Its normalization, reference measure
and challenge conditioning must be specified. A cavity in overlap space,
a clustering transition, or jamming-like rigidity does not alone bound B_L.
Pair-distance-only constraints have already been too weak in the repo's
Delsarte audits; arithmetic compatibility must enter the proposed functional.

## 6. What would constitute progress

**[C]** The next useful object is a finite comparison inequality for Xi_L(m),
with a 1RSB trial functional as the initial candidate. Its inputs must name
the exact field, certificate map, overlap features and admissible lines.
It must state the remainder and prove its sign or absolute bound. Stability
under further breaking is a subsequent test of the trial description, not
a substitute for that inequality.

Once a line-uniform estimate exists, use conditional versions at reachable
protocol histories and the adversarial recursion in the companion note.
An odd-sector-only calculation still needs the general-line bridge, and a
proximity estimate still needs the remaining soundness components.

**Status:** [C] RSB/Parisi/simple-glass programme; [D] finite bookkeeping and
source-theorem exposition. No new arithmetic bound or physical RSB phase is
claimed. The prize is not proved.

## 7. Finite entropy variational principle: the first actual functional

**[D] Elementary derivation; no new arithmetic estimate.** Suppose the
certificate family is nonempty. Let mu be any probability distribution on
its certificates, and let p be its challenge marginal. Shannon's chain rule
and the finite Gibbs variational identity give

```text
phi_L(m) = sup_mu { H_mu(gamma) + m H_mu(T | gamma) }
         = sup_mu { m H_mu(T) + (1-m) H_mu(gamma) },   0 <= m <= 1.
```

For fixed p, conditional entropy is maximized by the uniform distribution
on each fiber, giving `H(p) + m sum_gamma p(gamma) log n_gamma`. Maximizing
this over p gives `log sum_gamma n_gamma^m`. Thus the optimizer is

```text
mu_m(T) = p_m(gamma_T) / n_gamma_T,
p_m(gamma) = n_gamma^m / Xi_L(m).
```

At m=0 the conditional distribution is immaterial to optimality; the stated
uniform choice is still an optimizer. In particular, this variational
principle does not require an overlap law, a thermodynamic limit or an
analytic continuation from integer replicas.

**[D] Trial upper functional.** Let r be a normalized trial distribution on
an ambient challenge set containing every occupied challenge. For each
gamma let q_gamma be a normalized trial distribution on an ambient
certificate space containing W_gamma. Require positive r and q on all valid
certificate/challenge pairs. Define

```text
C_r,q(T) = -log r(gamma_T) - m log q_gamma_T(T),
F_L,m[r,q] = max over valid T of C_r,q(T).
```

Relative entropy is nonnegative, so for every mu supported on valid T,

```text
H_mu(gamma) + m H_mu(T | gamma)
 = E_mu C_r,q(T) - D(p || r)
   - m sum_gamma p(gamma) D(mu(. | gamma) || q_gamma)
 <= F_L,m[r,q].
```

Consequently `phi_L(m) <= F_L,m[r,q]`. In fact,

```text
phi_L(m) = inf over normalized trials (r,q) of F_L,m[r,q].
```

To see equality, take `r=p_m` and `q_gamma=Uniform(W_gamma)`: then C is
identically phi on the valid family. Zeros off the valid support can be
allowed, or approached by strictly positive normalized distributions when
the ambient spaces are finite. This is an exact finite entropy duality,
not an application or proof of the SK Parisi formula. The optimal trials
use the unknown fibers, so the identity alone is not an algorithm or bound.

## 8. An explicit remainder, including the worst-case gap

**[D] Exact bookkeeping identity.** Evaluate the preceding entropy identity
at mu_m, and write u_gamma for Uniform(W_gamma). Then

```text
F_L,m[r,q] - phi_L(m)
 = (max_T C_r,q(T) - E_mu_m C_r,q(T))
   + D(p_m || r)
   + m sum_gamma p_m(gamma) D(u_gamma || q_gamma).
```

All three terms are nonnegative. They respectively measure the worst-case
tail of the trial cost, the mismatch in challenge weights, and the mismatch
within challenge fibers. The formula remains meaningful at m=0 with the
uniform conditional optimizer fixed as above.

**[D] Consequence for an RSB trial.** Improving its average fit need not
control its maximum cost. Even an excellent approximation on high-probability
fibers can leave one badly covered certificate with an enormous F. Thus
neither a small typical free-energy error nor a plausible overlap histogram
controls this remainder. The formula keeps the repository's max-versus-mean
obstruction visible instead of averaging it away.

**[C] Sufficient comparison certificate.** For configuration C, choose
normalized trials r_L, q_L by a uniform algebraic prescription and prove

```text
r_L(gamma_T) q_L,gamma_T(T)^m >= exp(-U_C(m))
for every admissible L and every valid certificate T.
```

It follows that `B_L <= Xi_L(m) <= exp(U_C(m))`. The prescription may depend
on line invariants, but its validity must be uniform; it need not enumerate
lines. Establishing the displayed pointwise inequality is the arithmetic
task. This replaces §4's unspecified comparison with a concrete, always
valid trial functional, while leaving its useful evaluation open.

## 9. A one-step cluster trial and its hierarchical extension

**[C] Restricted trial class; [D] validity of the resulting inequality.**
Encode every certificate injectively as a finite string `x_1,...,x_d`. Use
the faithful locator/sheet encoding of §3 once its exact alphabet and length
are fixed. Any auxiliary strings may be included in the ambient space.
Consider the normalized mixture

```text
q_L,gamma(T) = sum_b w_L,gamma(b) q_L,gamma,b(T),
q_L,gamma,b(T) = product_j q_L,gamma,b,j(x_j | x_<j),
sum_b w_L,gamma(b) = 1.
```

Every conditional distribution must be normalized over its full alphabet;
the resulting string distribution is normalized, even if some strings are
invalid certificates. The trial label b represents a proposed basin. The
mixture is a finite one-step, cluster-based trial inspired by 1RSB; a latent
mixture alone does not establish physical replica symmetry breaking.

For each valid T and any branch b of positive weight,

```text
C_r,q(T) <= -log r_L(gamma_T) - m log w_L,gamma_T(b)
            - m sum_j log q_L,gamma_T,b,j(x_j | x_<j).
```

Therefore a sufficient certificate is: for every admissible L and valid T,
there exists a branch b for which the right-hand side is at most U_C(m).
The branch may be selected by a proved algebraic rule on T; no list of bad
lines is necessary. Branch weights still charge for the number of basins.
Assigning each certificate its own tiny-weight branch does not erase its
counting cost.

Further levels replace b by a path in a normalized probability tree. The
branch cost becomes the sum of negative log conditional branch weights.
This defines a concrete finite hierarchical trial family. Allowing more
levels cannot worsen its optimized upper bound if it includes all previous
trials. It can improve the bound only if it captures compatibility lost at
the coarser level. Keeping the full replica-block structure and proving a
controlled hierarchy limit would be additional work before calling this a
STARK full-RSB formula.

**[D] Simplest-trial diagnostic.** If r is uniform on q challenges and
q_gamma is uniform on the same M ambient strings for every gamma, then
`F = log q + m log M`. Since `B_L <= q` already, this trial supplies no
improvement in the challenge count. Likewise, at m=0 the internal mixture
drops out completely. A useful small-m trial therefore needs nontrivial
challenge support information, or must obtain sufficient savings at a
positive m. Hierarchical relabelling alone does neither.

## 10. Load-bearing arithmetic task after the variational reduction

**[C]** Fix a uniform representation of certificate incidence for general
lines. Identify a branch invariant that forces either a small challenge
support or a strong lower bound on the trial probability of every valid
certificate/challenge pair. Prove normalization independently of incidence,
then prove the pointwise inequality of §8 using that incidence relation.
This is the first place an actual arithmetic gain can enter the functional.
The trial class must accommodate the known structured families and all
unclassified families, with explicit cost for both.

The finite variational identity now exists. A nontrivial arithmetic trial,
a prize-scale evaluation, and a comparison with the known structured count
do not. The empty odd-sector problem remains a useful subsidiary landscape,
but cannot silently replace the general-line incidence problem here.

**Continued status:** [D] exact entropy duality, nonnegative remainder and
normalized hierarchical upper-bound construction; [C] useful arithmetic
trial and protocol application. No numerical or physical phase claim is
made by these sections. The prize is not proved.

## 11. Johnson, delta-star and Elias in this landscape

**[D] Definitions and interpretation.** Here delta is the tolerated
relative Hamming distance from a codeword, and rho=k/n. Increasing delta
enlarges the permitted agreement-error sets: it relaxes the proximity
requirement. Its direction is therefore opposite to adding constraints or
compressing a sphere packing. A physical compression picture would move
toward smaller delta, with all other parameters fixed.

For a fixed code/configuration and target error epsilon_star, the MCA answer
is the supremum of the proximity parameters for which the required
worst-case MCA error is at most epsilon_star. Whenever the certificate image
in this note is precisely the exceptional challenge set being bounded,
the corresponding sufficient count condition is

```text
sup over admissible L of B_L(delta) <= epsilon_star * q,
equivalently sup_L phi_L,delta(0) <= log(epsilon_star * q),
```

with q the challenge-field size and uniform challenges. Empty fibers/lines
are handled directly, without taking log 0. In a finite code the radii are
discrete, so a boundary can be a jump rather than a continuous crossing.
Other challenge distributions require their probability weights, not this
unweighted count. The MCA and list challenges have separate observables;
their thresholds must not be identified without a reduction.

**[D] Johnson.** The classical radius is `delta_J=1-sqrt(rho)` in the
usual rate convention (up to finite-length convention adjustments).
Strictly below it, pairwise distance/overlap geometry gives a general list
bound; proximity-gap theorems also operate in that range with explicit
errors. It is where a general geometric guarantee reaches its boundary,
not a theorem that an RS instance undergoes RSB, becomes algorithmically
hard, or becomes unsafe. Further arithmetic information can support results
beyond it. See [the proximity-gap paper](https://www.math.toronto.edu/swastik/rs-proximity-gaps-2025.pdf).

**[D] Delta-star.** At the actual safety frontier, the error budget ceases
to cover the worst-case exceptional challenge mass. Bad challenges and
structured families can already exist on its safe side. Thus delta-star is
not defined by zero complexity, disappearance of solutions or onset of
metastability. Changing the required security bits lambda changes its count
budget `q*2^(-lambda)` without changing the code's certificate landscape.
This is why a physical transition cannot simply be assigned the value
delta-star. The proposed numerical frontiers elsewhere in the repo remain
conditional; the same note's general-line fence applies.

**[D] Elias, in this repository's volume-counting convention.** For the
ordinary list around a uniformly random received word y, exact double
counting gives

```text
E_y |List(y,delta)| = q^k Vol_q(n,floor(delta*n)) / q^n.
```

At entropy scale its logarithm per coordinate, in base q, is
`rho + H_q(delta) - 1`, with H_q the q-ary entropy. The conventional radius
delta_E solves `H_q(delta_E)=1-rho`. Above it by a fixed positive margin,
the average, hence the maximum, list size grows exponentially with n.
This is an annealed counting obstruction to small lists. It does not show
that every word is covered, that balls were disjoint below it, or that a
particular smooth code's exceptional challenge fibers follow the average.
It is distinct from the Elias–Bassalygo bound on code rate versus distance.
For a finite permitted list size K, use the exact comparison of the mean
with K; the mean-one threshold is not itself the security-budget threshold.

**[C] Schematic for the intended regime.** The programme seeks a frontier
beyond Johnson and before bulk volume obstruction, potentially limited by
structured adversarial families well before that obstruction. This is a
research picture for the named configuration, not a universal ordering
theorem equating MCA and ordinary list thresholds.

**[D] Where the physical transfer stops.** The
[full-RSB hard-sphere theory](https://arxiv.org/abs/1310.2549) connects basin
instability and jamming in its mean-field setting. No STARK counterpart of
those physical transition locations, contact laws or critical exponents has
been established. The transferable objects are overlap hierarchies,
state-count generating functions and variational comparison methods. The
remaining demand is a finite, named-instance, adversarial upper bound.
An extensive free-energy or complexity density can miss the subextensive
exception count that determines a 128-bit security verdict.

**Status of this dictionary:** [D] definitions, elementary counting and
scope distinctions; [C] the prospective landscape interpretation. The
prize frontier and the proposed RSB comparison remain unproved.

## 12. Reassessment after the October 19–25 commit history

**2026-10-26. [D] audit and priority change; [C] proposed work.** The local
history contains 539 commits dated October 19–25. Reviewing their research
messages and the safety corrections changes the operational priority of
this note. Sections 7–9 give generic finite entropy identities, not a new
arithmetic estimate. An RSB ansatz is worth pursuing only if it supplies a
provable improvement over existing bounds on the actual safety observable.
It is not the shortest demonstrated route to a useful STARK theorem today.

### 12.1 What the week actually establishes and withdraws

| Commit | Consequence for the safety programme [D] |
|---|---|
| `a7de5d1d`, `b3c12a50` (Oct 24) | The claimed heights proof for general lines was withdrawn. Set-count control is established for the model line; an arbitrary-line reduction is still missing. Increasing the field until those counts are proved does not by itself close that gap. |
| `2b0f6619`, then `8233804b` (Oct 24) | Correcting the domain-size factor and the range of periodic witnesses consumed previously claimed security slack. The last version supersedes the earlier query/commit-bit examples. |
| `9a9566bc` (Oct 25) | The mixed reflection/antipodal family challenges the proposed uniform shape envelope and the sharp answer point. Its extrapolated distinct-challenge count is conditional; nevertheless the old envelope cannot be treated as proved or complete. |
| `f43f37ef` (Oct 24) | Domain-field bits and challenge-field bits do different jobs. Small-field configurations have little room for polynomial losses in n. |
| `e77f85d7`, `f7a909d4` and later corrections (Oct 24) | Exact emptiness certification is costly. The lattice attack estimates are model-based attack-cost estimates, not lower bounds against every algorithm. They do not establish cryptographic protection without a separate hardness assumption and reduction. |
| `c2a7118a` (Oct 25) | The general-line rank-one Fourier calculation gives an exact criterion, but its required aggregate cancellation remains open. The adjacent packing estimate does not close it. |

The last item is documented in
[the general-line working note](GENERAL_LINE_RIGIDITY_WORKING_20261025.md).
The mixed-family caveats and tooling region are in
[Ethereum note §12.10](ETHEREUM_STARK_PROVED_DELTA_20261024.md).
The history is evidence about the current proof state, not a substitute for
checking each theorem before using it in a protocol.

### 12.2 The deliverable can be weaker than the prize and still valuable

**[C] Target.** Fix one fully specified RS/FRI configuration and prove a
concrete false-acceptance bound with all constants, rounds and assumptions
listed. It need not identify the largest possible delta, classify every
extremizer, prove an attack on the next rung, or exclude every accident.
One usable radius with a sufficient upper bound would already be progress.

**[D] Sufficient round target.** If the protocol's soundness theorem permits
charging a bad folding event at round i, it is enough to prove, for every
relevant history before the fresh challenge and every permitted prover move,

```text
Pr[charged bad folding event at round i | that history/move] <= e_i.
```

The probability that any such event occurs is at most `sum_i e_i`, without
independence of these events. The connection between these events and false
acceptance, and the separate query-test term, must come from the particular
FRI theorem. Constraint reduction, batching, commitments and Fiat–Shamir
require their own applicable reductions and error budgets. A selector for
query counts alone is not this complete certificate: the current
`rust/crystalline/src/security.rs` explicitly leaves the commit term of its
proved regimes unmodelled (`commit_bits` returns None for them).

### 12.3 First priority: instantiate existing quantitative MCA theorems

**[D] Verified source scope, not a parameter certificate.**
[Dao–Kominers–Thaler 2026/2056](https://eprint.iacr.org/2026/2056) reports
explicit bounds beyond Johnson on arbitrary prescribed domains in
sufficiently large characteristic, with first-derivative MCA error
`O_rho(n^2/(q eta^4))` and an ArkLib formalization. Its abstract also reports
concrete proof-size reductions in implementations. This makes extracting
its exact characteristic hypotheses and constants a more immediate route
than inventing a new statistical-mechanical comparison. The PDF fetch in
this review returned HTTP 403; those detailed hypotheses remain unchecked.

[Jeronimo TR26-169](https://eccc.weizmann.ac.il/report/2026/169/) gives
prime-line-field bounds `n^{O_gamma(1)}/q` approaching capacity.
An unspecified exponent or minimum block length is not enough for concrete
security. [Jo 2026/1432](https://eprint.iacr.org/2026/1432) gives polynomial
bounds a fixed number of integer steps beyond Johnson; that is a smaller
radius improvement but still a valid candidate when constants apply.
These establish that beating Johnson does not require solving the sharp
smooth-domain prize. They do not automatically cover the small-prime,
extension-challenge configurations used by the tooling.

**[D] Budget diagnostic.** Suppose an applicable theorem gave the explicit
round count `B_i <= K n_i^c`, with common uniform challenge field q and
`n_i=n/2^i`. Then

```text
sum_i B_i/q <= K n^c / (q (1-2^(-c))),      c > 0.
```

For an illustrative round-error allocation `2^(-130)`, n=`2^20`, the maximum
permitted `log2 K` under this sufficient bound is:

| challenge-field bits log2 q | c=1 | c=2 |
|---:|---:|---:|
| 155 | 4.000 | -15.415 |
| 186 | 35.000 | 15.585 |
| 255 | 104.000 | 84.585 |

These are arithmetic budgets, not security claims for any configuration.
K must include every constant and slack factor, such as eta^(-4), and the
actual field size must replace the rounded bit count. Three other error
terms of size at most `2^(-130)` would exhaust the remaining allowance in a
four-term union bound for `2^(-128)`. A larger extension enlarges q but
does not increase the base characteristic or satisfy a prime-field theorem.

### 12.4 Second priority: a modest general-line theorem in the tooling region

**[C] Repository-specific research target.** The configurations discussed
in Ethereum note §12.10 have the periodic-witness horizon `N* <= 16`,
where the known mixed families do not exceed the proposed envelope. Seek
a sufficient upper bound for all relevant lines in this restricted
parameter region, with explicit polynomial exponent and constants. Use the
general-line locator incidence equations, including arbitrary cofactors;
do not substitute monomial power-sum vanishing.

This region is narrower than the prize horizon and may allow a larger
upper bound than the sharp extremal value. It has a concrete payoff if its
constants satisfy §12.3's budget. However, `N* <= 16` is not a theorem that
all line behavior reduces to a 16-point exhaustive census. Any reduction
must carry the full syndrome/cofactor state and show that folds close on
that state. A proof for sparse lines, small fibers or known symmetry
families must not be promoted to one for every prover-selected line.

**[D] Computational scope.** Exact small-horizon enumeration can falsify a
candidate bound, test extremal families and suggest invariants. It cannot
certify a large-domain protocol unless paired with a proved uniform
reduction. Likewise, cheaper known lattice attacks at a level, or absence
of attacks found by a search, does not prove a bound on its bad challenges.

### 12.5 Other routes and the role of the glass framework

**[C] Protocol changes if acceptable.** If existing smooth domains remain
the obstacle, evaluate changing the code or proximity protocol using an
established soundness theorem. For example,
[Alrabiah–Goyal–Guruswami TR26-262](https://eccc.weizmann.ac.il/report/2026/262/)
constructs explicit evaluation sets with near-capacity list and line
guarantees. It is a different-domain option: its applicability, evaluation
cost and compatibility with FFT-based folding must be checked. Choosing
different points is not a drop-in improvement to current FRI. Randomizing
the prime alone does not evade a prover who sees the prime before choosing
its line: a bound for every fixed line averaged over primes does not bound
the average of the worst line.

**[C] Retain glass methods for a named inequality.** RSB, complexity and
jamming remain useful ways to propose compatibility invariants and locate
correlated families. Their next contribution must be one of: an explicit
line-uniform count, a finite upper bound on §7's trial cost, or a conditional
round potential that improves an existing bound. Another equivalent
partition function, a plausible cluster picture, or a limiting density
does not yet advance that deliverable.

**Working priority:** explicit theorem-to-configuration certification;
then a restricted, quantitatively sufficient general-line bound. Keep the
sharp prize frontier as a separate long-term objective. This changes the
research priority; none of the finite identities in §§7–9 is retracted.

**Status:** [D] scope audit and budget arithmetic; [C] proposed theorem
instantiation and restricted-regime proof. No new protocol guarantee is
claimed. The prizes remain unproved.

## 13. Protocol-level glass formulation: the adversarial entropy budget

**2026-10-26. [D] finite reformulation; [C] proposed proof direction.**
The protocol itself can be treated as a constraint landscape. A proof of
its total accepting mass need not first bound every line's exceptional
challenge count. This is the principal protocol-level direction proposed
here; §12's preference for importing a per-line theorem is one available
route, not a necessary architecture for a soundness proof.

### 13.1 Count surviving random tapes under a causal policy

**[D] Exact target.** Fix a false statement, a finite interactive protocol
and its public configuration C, including proximity parameter delta. Let
R be the verifier's full random tape with prescribed law P. A deterministic
prover policy A chooses each move from the history available at that move,
including its previous choices but not unrevealed verifier randomness.
Define

```text
S_A = {R : the protocol with policy A falsely accepts},
epsilon_protocol(C,delta) = sup over causal A of P(S_A),
I_protocol(C,delta) = -log epsilon_protocol(C,delta).
```

Randomized provers are mixtures of deterministic policies and cannot exceed
this supremum in the finite information-theoretic setting. This definition
contains no efficiency restriction. Cryptographic commitments or an oracle
model need their appropriate restrictions/reductions before it can describe
an implemented STARK's full soundness; it applies directly to the specified
interactive component under its stated commitment/oracle idealization.

If the tape is uniform on M possibilities, define the optimized cheating
entropy `S_cheat = log max_A |S_A|`. Then, exactly,

```text
I_protocol = log M - S_cheat.
```

The security target is `I_protocol >= lambda log 2`. Surviving cheating
configurations may exist, provided their probability mass is small enough.
This is an entropy deficit measured in absolute bits, not an assertion of
an empty ground-state sector. Distinct auxiliary witnesses of the same
accepting tape are not additional accepting tapes.

Define the protocol frontier

```text
delta_protocol_star = sup {delta : I_protocol(C,delta) >= lambda log 2},
```

with the other configuration data fixed. This is a direct safety target.
It is not identified with the prize's code-level delta-star without a
reduction in both relevant directions. A protocol proof can be useful even
when the sharp per-line code frontier remains unknown.

### 13.2 The finite recursion has both energetic and adversarial operations

**[D] Exact dynamic programming.** At history s let V(s) be the greatest
remaining false-acceptance probability under legal future moves. Terminal
values are 1 for false acceptance and 0 for rejection. For a finite
perfect-information public-coin tree,

```text
prover node:    V(s) = max_a V(s,a),
verifier node: V(s) = sum_r P(r | s) V(s,r).
```

Writing `h(s)=-log V(s)`, with `-log 0=+infinity`, gives

```text
prover node:    h(s) = min_a h(s,a),
verifier node: h(s) = -log sum_r P(r | s) exp(-h(s,r)).
```

This is a finite adversarial entropy recursion. Its nested exponential
averages resemble the operations used in hierarchical free-energy
constructions, but do not constitute the SK Parisi formula. The alternating
minima encode adaptive prover choices explicitly.

A trial entropy potential h_lower certifies safety if it is a lower bound
on terminal h and obeys

```text
prover node:    h_lower(s) <= h_lower(s,a) for every legal a,
verifier node: h_lower(s) <= -log sum_r P(r | s) exp(-h_lower(s,r)).
```

Backward induction proves `I_protocol >= h_lower(initial)`. The target is
therefore a potential of at least `lambda log 2` at the root. The potential
can use correlations across several folds instead of charging a separate
worst-case count at each fold. A compact, useful such potential has not yet
been constructed for the proposed STARK configurations.

### 13.3 A second exact form: every successful tilt must pay relative entropy

**[D] Entropy-budget identity.** For any policy with P(S_A)>0,

```text
-log P(S_A) = inf over nu supported on S_A of D(nu || P).
```

Indeed `D(nu || P)=D(nu || P(. | S_A))-log P(S_A)`; the conditioned
distribution attains the infimum. A zero-probability accepting set has
infinite cost. Consequently

```text
I_protocol = inf over causal A, nu supported on S_A of D(nu || P).
```

Thus a direct safety proof can show that every successful cheating policy
and every verifier-tape distribution supported on its successful outcomes
must pay at least lambda bits of relative entropy. For independently drawn
verifier blocks R_1,...,R_l under P, the exact chain rule is

```text
D(nu || P) = sum_i E_nu D(nu(R_i | R_<i) || P_i).
```

If the prescribed challenge law depends on the public history, replace P_i
by that law at the corresponding history. This is a total cost statement:
an individual fold may pay little, while compatibility with later folds
forces the remaining entropy deficit. The conditioning of nu on success
may correlate all verifier blocks; independence under nu is not assumed.

**[C] Arithmetic task.** Use the locator/constraint equations and commitment
order to prove a lower bound on this total KL cost. A successful inequality
could use an overlap hierarchy or a multi-fold variational comparison
without determining the maximum bad-challenge count of each intermediate
line. The KL identity alone supplies no numerical lower bound.

### 13.4 Where replica/glass tools enter, and what equivalence must preserve

**[C] Proposed application.** Replicas are independent runs of the same
causal policy, or samples of the success-conditioned tape measure. Their
overlaps should record shared committed data, fold constraints and witness
structure. Hierarchical trials can organize correlated successful families;
packing/positivity inequalities or interpolation can attempt to bound their
total mass. Jamming-inspired rigidity would concern simultaneous
compatibility of all protocol constraints. Its useful conclusion may be a
small successful mass rather than literal nonexistence of cheating states.

The literature connects replica variational bounds with random constraint
systems ([Franz–Leone](https://arxiv.org/abs/cond-mat/0208280)) and full RSB
with mean-field structural-glass jamming
([Charbonneau et al.](https://arxiv.org/abs/1310.2549)). These justify
investigating the full constraint landscape. They do not make every formula
valid for every finite constraint system. To claim an applicable equivalence,
the mapping must preserve the probability measure, accepting-state weight,
causal adversary and the source theorem's hypotheses. A generic encoding as
a frustrated Hamiltonian establishes neither Gaussian covariance nor the
random-ensemble or infinite-dimensional hypotheses of a particular formula.

**[D] Causality check.** A prover guessing two independent fair bits, each
guess committed before its corresponding bit is revealed, succeeds on
both with probability 1/4. An existential choice of both guesses after
seeing the tape succeeds on every tape. Counting all compatible assignments
with future-dependent guesses therefore changes the protocol value from
1/4 to 1. A replicated construction must retain one causal policy across
the sampled tapes; replicas cannot independently change that policy after
seeing their own future randomness.

**[C] Next target.** Construct a multi-fold trial entropy potential or a KL
lower bound for the specified FRI verifier, with all moves in their actual
order. Show a positive improvement over the baseline bound while retaining
absolute finite-size errors. This is a protocol-wide glass proof target;
it does not require resolving the sharp per-line prize first.

**Status:** [D] exact finite protocol entropy and variational formulations;
[C] an RSB/glass comparison yielding a useful bound. Neither a STARK/glass
model equivalence satisfying a particular source theorem nor a numerical
protocol frontier has been proved here. The prizes remain unproved.

## 14. Reading Castellani–Cavagna: complexity weighted by successful mass

**2026-10-26. [D] source reading and finite constructions; [C] arithmetic
evaluation.** Source: Castellani and Cavagna,
[*Spin-Glass Theory for Pedestrians*](https://arxiv.org/html/cond-mat/0505032v1).
Section 5.6 combines state multiplicity and individual state weight in the
partition function. Sections 4.5 and 5.7 distinguish dynamical and static
transitions. Sections 2.3 and 3.2 expose the disorder average and limit
interchanges used in their calculation. Section 5.2 distinguishes unsigned
counts from signed stationary-point sums. These are useful guides for the
following independent finite protocol construction, not a transfer of the
spherical p-spin model's numerical formulas.

### 14.1 Successful families have both complexity and probability cost

**[D] Exact decomposition.** Fix one causal policy A as in §13. Partition
its successful verifier tapes into nonempty disjoint classes C_A,alpha.
For example, classes might record common committed prefixes and a chosen
fold-overlap profile. Define the probability mass and its cost in bits by

```text
w_A,alpha = P(C_A,alpha),
e_A,alpha = -log2 w_A,alpha,
P(S_A) = sum_alpha w_A,alpha = sum_alpha 2^(-e_A,alpha).
```

Only positive-probability classes are retained. There is no claim here that
these exact classes are physical pure states or TAP minima. They are a
disjoint decomposition of the safety observable. Auxiliary algebraic
witnesses must not cause a tape to be counted more than once; if needed,
choose a canonical witness using a fixed order independent of the tape
distribution. A covering with overlaps gives only an upper bound and must
charge its overcount.

Define the unnormalized replicated class-mass sum

```text
Z_A(m) = sum_alpha w_A,alpha^m.
```

Its value at m=0 counts classes; its value at m=1 is the actual success
probability. This differs from §§1–2's certificate-fiber sum, whose value
at m=0 is the bad-challenge count. The two constructions address different
observables. In particular, renormalizing w by P(S_A) would discard the
unknown success mass and cannot be done silently in a safety proof.

For m>0, `p_A,m(alpha)=w_A,alpha^m/Z_A(m)` is normalized. Writing
`psi_A(m)=log Z_A(m)` gives the exact identities

```text
psi'_A(m) = E_A,m log w_A,alpha,
psi''_A(m) = Var_A,m(log w_A,alpha) >= 0,
psi_A(m)-m psi'_A(m) = H(p_A,m).
```

The proposed replica calculation must upper-bound `sup_A Z_A(1)`, keeping
the same causal policy across replicas. Changing the partition changes
Z_A(m) away from m=1, while Z_A(1) is invariant. A useful partition exposes
constraints on the mass; a mere relabelling cannot change the answer.

### 14.2 Finite complexity-versus-cost bound, with its correction

**[D] Elementary shell bound.** Put each cost e into a unit-width bin
`j <= e < j+1`. Let N_A(j) be the number of classes in bin j. Then

```text
(1/2) sum_j N_A(j) 2^(-j) < P(S_A) <= sum_j N_A(j) 2^(-j)
```

for a nonempty successful set. Define `sigma_A(j)=log2 N_A(j)` on occupied
bins. If at most K bins are occupied, it follows that

```text
log2 P(S_A) <= max_j {sigma_A(j)-j} + log2 K.
```

This is a finite upper bound retaining the correction to a dominant-bin
approximation. For uniform tapes with M possibilities, each nonempty
class has mass at least 1/M, so K can be bounded by
`floor(log2 M)+1`. No thermodynamic limit is needed.

**[C] Concrete comparison target.** Prove an arithmetic envelope sigma_C(j)
that bounds sigma_A(j) for every causal policy, and a uniform occupied-bin
bound K_C. The sufficient inequality is

```text
max_j {sigma_C(j)-j} + log2 K_C <= -lambda.
```

Equivalently, retain the sharper finite sum
`sum_j 2^(sigma_C(j)-j) <= 2^(-lambda)`. Large numbers of successful
families are compatible with safety when their probability costs outweigh
their multiplicity. No individual-line extremal theorem is a prerequisite
for this construction. Proving the uniform envelope is still open.

### 14.3 A normalized finite-temperature protocol partition function

**[D] Exact alternative, before choosing classes.** Let E_A(R) be a
nonnegative integer counting failed verifier conditions, chosen so that
`E_A(R)=0` exactly on S_A for the fixed false statement. The actual verifier
predicate must be included, rather than an incomplete necessary condition.
Define, for tau>0,

```text
Q_A(tau) = E_R exp(-tau E_A(R)).
```

The reference measure is the verifier's prescribed tape distribution.
Every failed tape has energy at least one, so

```text
P(S_A) <= Q_A(tau) <= P(S_A) + (1-P(S_A)) exp(-tau),
epsilon_protocol <= sup_A Q_A(tau)
                 <= epsilon_protocol + exp(-tau).
```

Hence `lim_(tau -> infinity) sup_A Q_A(tau)=epsilon_protocol`, with an
explicit uniform finite-tau error. The exponentially weighted constraint
landscape now has exactly the required observable as its hard-constraint
limit. This does not establish the covariance or averaging identities of
the spherical p-spin model; it fixes what a successful comparison must
bound. The physical temperature in the source model, tau here, the real
replica weight m, and the proximity radius delta are distinct parameters.

**[C] Next calculation.** Choose a disjoint, fold-compatible successful
family decomposition and derive an upper bound on its weighted complexity,
or directly upper-bound `sup_A Q_A(tau)` at a specified finite tau. Carry
the causal optimization through the calculation and retain an absolute
finite-size error. A static success-mass bound is the safety objective;
dynamical trapping of a particular search algorithm is a separate claim.

**Status:** [D] exact protocol mass decomposition, entropy identities and
finite inequalities; [C] a useful arithmetic/replica comparison. No new
numerical safety bound or identification of physical transition points is
claimed. The prizes remain unproved.

## 15. The actual FRI observable: surviving query paths in a causal tower

**2026-10-26. [D] finite verifier calculation and elementary fold algebra;
[C] low-energy-tail bound.** This section specializes the programme to the
pair-fold verifier in `rust/crystalline/src/fri.rs`, rather than another
generic configuration count. It uses the interactive idealization with
binding oracle commitments, independent uniform folding challenges and
fresh independent uniform query positions after the whole tower is fixed.
The reference implementation instead derives challenges and positions by
Fiat–Shamir. No claim about its SHA-256 transcript follows without the
appropriate cryptographic reduction. The initial word is fixed before the
folding challenges and must be outside the claimed low-degree code; honest
initial words are not included in the soundness supremum.

### 15.1 A tower determines one rejection set, shared by all queries

**[D] Exact query calculation.** Write the committed words as
`f_0,...,f_R`, with lengths `n_i=n/2^i`, and the folding challenges as
`gamma_0,...,gamma_(R-1)`. Let Fold_gamma be the even/odd fold implemented
by `fold_pair`. At each level define the inconsistency set

```text
E_i = {y < n_(i+1) : f_(i+1)(y) != Fold_gamma_i(f_i)(y)}.
```

Lift it to initial query indices by

```text
E_i_up = {z < n : z mod n_(i+1) belongs to E_i},
D = union_i E_i_up,        X = |D|/n.
```

The verifier's indexing uses exactly these residues. Under binding
openings, a starting position passes every fold test iff it lies outside
D. Let F be the indicator that the terminal word passes its constant-code
test. Conditional on the full pre-query transcript, the probability all t
independent queries pass is exactly

```text
F (1-X)^t.
```

For a fixed causal prover A, the tower depends on the random folding
challenges Gamma. Its ideal interactive acceptance probability is therefore

```text
epsilon_A(t) = E_Gamma [ F_A(Gamma) (1-X_A(Gamma))^t ].
```

All openings are assumed available from the fixed oracles; malformed
openings only reduce acceptance. Distinct starting positions can share
folded coordinates. Nevertheless query acceptance events are independent
conditional on the tower when the starting positions are independently
sampled with replacement. There is no independence assumption across
levels or in the random tower itself.

### 15.2 Query replicas probe the same tower

**[D] Exact replica interpretation.** Each query path is a replica probe
of the same random tower generated by the same causal policy. The t-th
moment of its surviving fraction is the actual t-query acceptance
observable. Thus integer replicas here have an operational meaning before
any continuation in a replica parameter. Averaging each query against an
independently resampled tower would incorrectly replace
`E[F(1-X)^t]` by an expression involving `(E[1-X])^t`.

The overlap mechanism is visible already in D. For n=16, an E_0 of size 2
and an E_1 of size 1 each lift to four starting positions. If
`E_0={0,4}`, `E_1={0}`, their lifts coincide and X=1/4. If instead
`E_0={1,5}`, `E_1={0}`, they are disjoint and X=1/2. The same per-level
defect counts give query survival `(3/4)^t` or `(1/2)^t`. This is a
rejection-set geometry example; it is not a far-word attack construction.
Simply adding per-level defect counts would miss the correlations.

**[C] RSB order parameter to test.** Use the joint overlap structure of
the lifted inconsistency sets, together with the algebraic data of the
committed words. A hierarchy must constrain both the union size and the
probability of generating that union under fresh folding challenges.
An arbitrary set-family packing bound omits the latter arithmetic cost.

### 15.3 The low-energy cumulative distribution is the missing bound

**[D] Definition.** For each causal policy and fixed non-code initial word,
put

```text
G_A(x) = Pr_Gamma[ F_A=1 and X_A <= x ],     0 <= x <= 1.
```

For any eta in [0,1],

```text
epsilon_A(t) <= G_A(eta) + (1-eta)^t.
```

The first term prices the terminal-accepting towers with few detectable
defects. The second prices missing a larger defect set. More precisely,
for every integer t>=1, integration of the elementary identity
`(1-X)^t = t integral_X^1 (1-x)^(t-1) dx` gives

```text
epsilon_A(t) = t integral_0^1 G_A(x) (1-x)^(t-1) dx.
```

This includes an atom at X=0. It also shows why a typical value of X is
insufficient: rare towers with exceptionally small X can dominate the
moment when t is large.

**[C] Direct safety target.** Construct a uniform envelope
`G_C(x) >= sup_A G_A(x)` for every admitted non-code initial word, or every
initial word at the specified distance from the code, as required by the
proximity theorem. Then

```text
epsilon_interactive(t) <= t integral_0^1 G_C(x) (1-x)^(t-1) dx.
```

A sufficient two-term allocation for a 128-bit proximity-component target
is `G_C(eta)<=2^(-129)` and `(1-eta)^t<=2^(-129)`. Other protocol errors
need an additional allocation. A multi-threshold envelope may improve on
this split. The envelope is a collective constraint on complete causal
towers and need not identify individual bad lines.

### 15.4 The exactly consistent endpoint has an elementary bound

**[D] Fold-algebra lemma in the stated idealization.** Suppose the initial
word interpolates to `f_0(X)=sum_(d<n) c_d X^d`. Let the number of folds be
R and the initial degree bound be k=`2^R`, so the honest terminal code is
constant, as in the reference verifier. After R exact folds the coefficient
of `Y^j` is

```text
P_j(Gamma) = sum_(b=0)^(2^R-1) c_(2^R*j+b)
            product_(i=0)^(R-1) gamma_i^(bit_i(b)).
```

This follows by collecting even and odd coefficients at each fold. If
f_0 is not in RS_<k, some coefficient with d>=k is nonzero. Consequently
some P_j with j>=1 is a nonzero polynomial in the independent challenges:
the different b give distinct squarefree monomials. Its total degree is at
most R. The elementary polynomial root bound therefore gives

```text
Pr_Gamma[all exact folds end in a constant] <= min(1,R/q).
```

If X=0 in an arbitrary committed tower, every fold is exact everywhere,
so its layers must equal these exact folds. Adaptive deviations on other
challenge tapes do not change that implication. Thus for every causal A
with a non-code initial word,

```text
G_A(0) <= min(1,R/q).
```

This is a standard elementary fold calculation, not a new beyond-Johnson
proximity theorem. It does not depend on a proposed glass ensemble.

### 15.5 The precise next step is from zero defects to few defects

**[D] A scope check from one corrupted position.** Let f_0 be zero except
for value 1 at one canonical pair representative x. A prover commits the
zero word at every subsequent level. The first fold at that pair equals
`(1+gamma_0/x)/2`, so it vanishes for exactly one of the q challenges.
Otherwise precisely two initial query positions detect the inconsistency.
The terminal word is always constant, and this strategy succeeds with

```text
1/q + (1-1/q) (1-2/n)^t.
```

The initial word has distance 1/n from the target code: it is not a
codeword (a nonzero degree-<k polynomial cannot vanish at n-1 points when
k<n), and the zero codeword is one position away. This is a near-codeword
example, not a counterexample to far-word FRI soundness. It explains why
non-membership alone cannot give a substantial query entropy deficit.

**[C]** The arithmetic task is now to bound G_A(x) for positive x on the
range that matters to the t-query moment. A prover may introduce a small,
highly overlapping collection of defects to force a constant terminal
layer. The entropy cost of those towers is the part absent from the exact
fold lemma. Establishing only G_A(0) leaves this escape route open.

Seek a hierarchy-sensitive estimate coupling (i) the union of detectable
defects, (ii) the initial distance from RS, and (iii) the measure of
challenge tapes on which the adaptive tower can realize them. A replicated
or complexity-based bound on this joint object would directly improve
interactive FRI safety. A statement about low-degree membership alone is
insufficient for proximity soundness: words only one coordinate from the
code must also be excluded by the distance premise when a substantial
rejection rate is claimed.

**Status:** [D] exact verifier observable, moment/tail identities and exact
fold endpoint bound; [C] a useful low-defect envelope uniform over causal
provers and the required initial-distance class. No improved numerical
STARK safety guarantee or Fiat–Shamir security claim is made. The prizes
remain unproved.

## 16. Literature search: existing comparison theorems and causal bounds

**2026-10-26. [D] primary-source review; [C] STARK application.** This search
looked for a theorem that could upper-bound the complete protocol's
successful mass, including the low-defect tail of §15. No direct published
FRI/STARK reduction to a Parisi or glass comparison theorem was located.
That is a search finding, not a nonexistence theorem. Several existing
frameworks have materially closer scope than the basic SK formula.

### 16.1 The candidates, with the missing step named

| Source | Established scope [D] | Proposed application and remaining gap [C] |
|---|---|---|
| [Lee–Marinescu–Ihler–Dechter, weighted mini-bucket bounds for influence diagrams, 2020](https://proceedings.mlr.press/v115/lee20c/lee20c.pdf), Theorem 1 | Finite upper bounds on maximum expected utility in sequential decision problems, using a constrained elimination order and conditional messages. | Encode cheating choices as decisions, verifier coins as chance variables, and acceptance as utility. This is the closest match to causal protocol optimization. A compact encoding and a sufficiently tight bound remain unconstructed. |
| [Wainwright–Jaakkola–Willsky, upper bounds on log partition functions, 2005](https://people.csail.mit.edu/tommi/papers/WaiJaaWil05_Upper.pdf) | Upper bounds for a fixed graphical model through convex mixtures of tractable models; tree/hypertree variational constructions. No random-instance typicality premise is needed for the bound itself. | Apply to a fixed-policy protocol partition function. To prove soundness, the bound must cover all policies or be incorporated into a causal decision framework. Tractability and tightness are not automatic. |
| [Liu–Ihler, variational algorithms for marginal MAP, 2013](https://jmlr.org/papers/volume14/liu13b/liu13b.pdf), §§3–4 | Variational treatment of mixed maximization and summation, with upper-bound constructions. | Useful for strategy variables plus random tapes, but sequential adaptation requires policy tables or a decision-diagram formulation. Maximizing ordinary move variables after summing in an arbitrary order does not preserve causality. |
| [Jain–Koehler–Risteski, mean-field approximation and convex hierarchies, 2018](https://arxiv.org/html/1808.07226v2) | Non-asymptotic approximation bounds for arbitrary interaction matrices, including an Ising free-energy error of order `(n ||J||_F)^(2/3)`, and higher-order extensions. | A finite-instance comparison exists in this family. The protocol encoding, interaction norms and absolute error must be evaluated; a small error per variable can still lose the security margin. Product-mean-field alone bounds log partition from below, the wrong direction here. |
| [Jones–Marwaha–Sandhu–Shi, random Max-CSPs and spin glasses, ITCS 2023](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2023.77) | Guerra–Toninelli comparison transfers optimal-value and overlap information from high-density random Boolean CSPs to associated mixed spin glasses, whose ground-state value has a Parisi characterization. | A genuine CSP-to-spin-glass transfer theorem. The fixed arithmetic and adaptive constraints of FRI have not been shown to satisfy its random-model assumptions; ground-state density also differs from our finite success probability. |
| [Jagannath–Tobasco, dynamic programming for the Parisi functional, 2016](https://arxiv.org/abs/1502.04398), and [Chen, Parisi/Guerra–Talagrand control representations](https://arxiv.org/abs/1501.06635) | Stochastic-control and PDE formulations of Parisi-related functionals in their spin-glass models. | A precise methodological connection to §13's entropy recursion. Using their value functions as protocol bounds needs a comparison of state dynamics, noise law, terminal objective and admissible controls. A similar Bellman form is insufficient. |
| [Placke et al., code expansion and spin-glass order, 2025](https://arxiv.org/abs/2507.13342) | Under expansion and additional hypotheses, LDPC-related models admit a rigorous decomposition into low-temperature components. | A candidate mechanism for family-weight bounds if an appropriate expansion property can be proved for the relevant protocol constraints. The code-to-glass direction in that paper is not already an RS/FRI soundness theorem. |

### 16.2 An existing theorem does cover the finite causal problem class

**[D] Mapping at the finite-model level.** In an ideal finite public-coin
protocol, take one decision variable for each prover move, its information
set equal to the permitted public history, and one chance variable for
each verifier draw with its prescribed conditional law. Set the single
utility to the verifier's false-acceptance indicator, for a fixed false
statement and the admitted initial-distance class. This is a finite
single-agent decision problem with perfect recall. Its maximum expected
utility equals the interactive cheating probability.

This puts the problem within the influence-diagram framework above without
requiring a random-CSP or Gaussian universality claim. Lee et al.'s
Theorem 1 supplies a generic upper-bound construction with a constrained
order. It does not supply an efficient small-width encoding or a numerical
STARK guarantee. Treating whole oracle vectors as single variables is
valid but enormous; decomposing them into coordinates introduces coupling
and information-set constraints which cannot be dropped silently.

**[C] Consequence.** A credible next experiment is an exact small FRI
decision diagram and a bounded-width relaxation of it. The test is whether
the upper bound remains nontrivial as its regions are refined to include
whole folds, shared query paths and the initial-distance constraint. A
solver's candidate bound should be independently certified. This is a
concrete theorem-backed route to try, not a prediction that it scales.

### 16.3 An existing fixed-instance partition-function upper bound

**[D] Basic comparison mechanism.** For a finite common configuration
space, let `Phi(theta)=log sum_x exp(theta(x))`. If the entire log weight
has a decomposition `theta=sum_b rho_b theta_b`, with `rho_b>=0` and
`sum_b rho_b=1`, convexity gives

```text
Phi(theta) <= sum_b rho_b Phi(theta_b).
```

This is the elementary mechanism behind the tractable-model mixture
approach. The full probability normalization belongs in theta. Finite soft
penalties as in §14.3 keep the log weights finite; hard constraints require
a justified limit or a direct treatment of zero weights. If the component
models have bounded-width factor graphs, their partition functions can be
computed exactly at cost exponential in that width.

**[C] Needed for FRI.** Seek a decomposition that retains the algebraic
coupling responsible for a low-defect tower's rarity. A decomposition
containing only independently satisfiable local folds may give the trivial
bound 1. A low-width graph obtained by forgetting prior commitments can
likewise give the clairvoyant bound instead of the desired causal value.
Use the constrained decision framework for the prover optimization rather
than assuming that a fixed-policy upper bound is uniform over policies.

### 16.4 What the search changes

**[D] Conclusion.** There are known rigorous finite upper-bound frameworks
for fixed frustrated models and for sequential max/expectation problems.
The gap is more specific than the absence of any applicable methodology:
we lack a compact, sufficiently tight instantiation on FRI's arithmetic
constraints and causal strategy space. The random-CSP comparison is the
closest genuine Parisi-transfer result located; the influence-diagram
bound is the closest finite causal bound located. Neither has yet been
evaluated to a STARK security certificate here.

**Status:** [D] source scope and finite modelling reduction; [C] effective
bound, efficient representation and protocol parameter certification.
No new safety guarantee or prize solution is claimed.

## 17. Solving the two-fold causal core exactly

**2026-10-26. [P] elementary finite-model theorem and proof; [T] exact
finite verification as specified below. This is not a large-domain STARK
theorem or a prize claim.** The following works on the actual adaptive
fold/query objective, rather than proposing another order parameter.

### 17.1 Protocol and exact worst-case value

Let F_q be an odd-characteristic field containing mu_8. The initial word
f is an arbitrary function on mu_8, committed before independent uniform
challenges alpha and beta. The target code is RS_<4 on mu_8. The prover
sees alpha, commits an arbitrary four-entry word w on mu_4, sees beta,
and sends a constant terminal word (c,c) on mu_2. There are t independent
uniform initial-position queries, each checking both folds as in §15.
Commitments are ideal binding oracles, and openings cannot equivocate.

**Theorem [P].** For every integer t>=5, the supremum of acceptance over
all initial words with relative distance greater than 1/4 from RS_<4,
and all causal prover policies, is exactly

```text
epsilon_2(q,t) = 1 - (1-1/q)^2 + (1-1/q)^2 2^(-t).
```

Equivalently the initial distance is at least 3/8, since the length is
eight. The statement covers every word in that class, not only monomials
or a sampled family. It supplies no implication for larger initial
domains without another theorem.

### 17.2 Optimize the final decision, before optimizing the intermediate word

Fix alpha and write v=Fold_alpha(f), a four-entry word. Let C=RS_<2(mu_4),
and let L(v) be its maximum number of agreements with a member of C.
For an intermediate commitment w, first-fold consistency survives at the
indices j where w(j)=v(j). Write

```text
s_0 = 1[w(0)=v(0)] + 1[w(2)=v(2)],
s_1 = 1[w(1)=v(1)] + 1[w(3)=v(3)].
```

The last fold has values e_0+beta o_0 and e_1+beta o_1, with the actual
even/odd pair split of w. Let Delta_e=e_0-e_1 and Delta_o=o_0-o_1. The
number z(w) of beta values making those two outputs equal is

```text
z(w)=q if Delta_e=Delta_o=0,
z(w)=1 if Delta_o!=0,
z(w)=0 otherwise.
```

When the outputs coincide, the optimal c retains s_0+s_1 of the four
initial pairs. Otherwise it retains max(s_0,s_1). Thus the exact expected
success conditional on committing w is

```text
J_v(w) = (z(w)/q) ((s_0+s_1)/4)^t
         + (1-z(w)/q) (max(s_0,s_1)/4)^t.
```

All t queries probe this same tower. The expression is not a product of
independently averaged one-query probabilities.

**Lemma [P].** Put r=1/q, B=2^(-t), and C_t=(3/4)^t. Optimizing over
every w gives

```text
v in C:                       M(v)=1,
v not in C, Delta_o(v)!=0:     M(v)=max{(L(v)/4)^t, r+(1-r)B},
v not in C, Delta_o(v)=0:      M(v)=r C_t+(1-r)B.
```

**Proof.** A w in C has z(w)=q and retains at most L(v) pairs, with the
maximum attained by a closest codeword. A non-code w unequal to v has
at most three matching pairs and max(s_0,s_1)<=2. Its value is at most
`r C_t+(1-r)B`. If Delta_o(v)!=0, committing w=v instead attains
`r+(1-r)B`, which dominates every such unequal non-code w.

If v is non-code but Delta_o(v)=0, its odd part is constant and its even
part takes two unequal values on mu_2. A linear polynomial matching v at
three mu_4 points would match an antipodal pair, forcing its odd coefficient
to be v's odd coefficient; the remaining point would then force the two
even values to coincide, a contradiction. Hence L(v)=2. Committing w=v
gives B. Changing just one entry of v makes Delta_o(w) nonzero, leaves
three matching pairs with weights 2 and 1, and attains `r C_t+(1-r)B`.
This is optimal by the preceding upper bound. The code case is immediate.
∎

### 17.3 Average the initial fold using quotient geometry

Let pi:F_q^4 -> F_q^4/C be the quotient map. The quotient has dimension
two. Let U_j be the line spanned by pi(e_j), where e_j is a coordinate
unit vector. These four lines are nonzero and pairwise distinct: otherwise
C would contain a nonzero word of weight at most two, contradicting its
minimum distance three. Therefore

```text
L(v)>=3 iff pi(v) belongs to union_(j=0)^3 U_j,
L(v)=4 iff pi(v)=0.
```

Write the initial pair split as f(x)=a(x^2)+x b(x^2), so
`pi(v_alpha)=pi(a)+alpha pi(b)` is an affine line, possibly a point, in
this quotient plane.

**Distance implication [P].** This affine line is not contained in any
U_j. Indeed containment would give constants A,B with
`a-A e_j in C` and `b-B e_j in C`. Lifting these two linear polynomials
back gives a degree-<4 word differing from f on at most the two points
above coordinate j. That would put f within distance 1/4, excluded by
the premise. In particular the affine line cannot be identically zero.

There are now only three cases. Put `p=r+(1-r)B`.

1. A nonconstant affine line passing through zero reaches C at exactly
   one alpha. At every other alpha it lies outside all four U_j, so
   L(v_alpha)=2. Its average optimized success is at most
   `r+(1-r)p`.
2. A nonconstant affine line avoiding zero intersects each U_j at most
   once. At most four alpha values have L=3; the rest have L=2. Its
   average optimized success is at most
   `p+4r max(0,C_t-p)`.
3. A constant point is outside all U_j and has L=2, so its value is at
   most p.

For t>=5, `4 C_t<=1`. Consequently
`4 max(0,C_t-p)<=1-p`, so case 2 is also bounded by
`p+r(1-p)=r+(1-r)p`. This proves the theorem's upper bound:

```text
r+(1-r)p = 2r-r^2+(1-r)^2 B.
```

There is no maximum-versus-average interchange here. The final c is
optimized after beta, w is optimized after alpha, and f was fixed before
both challenges. Randomized policies cannot improve the supremum.

### 17.4 A matching causal strategy and its distance premise

Take f(x)=x^7. It has distance greater than 1/4 from RS_<4. To see this,
suppose a degree-<4 polynomial agreed at six or more of the eight points.
At least two antipodal pairs would agree at both points. Since f is odd,
the approximating polynomial's even part, of degree at most one in x^2,
would have two roots and vanish identically. Both words would then be
odd, so their errors come in antipodal pairs. At most two errors would
give at least three agreements between y^3 and a linear polynomial on
mu_4. The resulting monic cubic has zero quadratic coefficient; three
roots from mu_4 would sum to zero. Since all four mu_4 roots sum to zero,
the missing fourth root would have to be zero, impossible.

Now commit the exact first fold `w(y)=alpha y^3`. Its exact second fold
has values alpha beta z on mu_2. Send the constant c=alpha beta,
matching the z=1 value. If alpha beta=0, every query passes. Otherwise,
exactly half the initial positions pass. Thus acceptance is

```text
Pr[alpha beta=0] + Pr[alpha beta!=0] 2^(-t)
= 1-(1-1/q)^2+(1-1/q)^2 2^(-t),
```

attaining the upper bound. ∎

### 17.5 Exact check and its scope

**[T]** The reproducible finite checker is
[twofold_core.py](o026_scripts/protocol_entropy_20261026/twofold_core.py).
Over F_17 it checks all 83,521 four-entry commitments for each tested
incoming state, all terminal affine root counts, and every two-dimensional
last-stage syndrome. It then maximizes the causal value over all 83,521
initial RS_<4 syndromes, excluding the 7,297 syndromes with distance at
most two positions, leaving 76,224 far syndromes. At t=5,8,16 the exact
maxima are respectively 41/289, 2/17 and 497/4352, as the theorem predicts.
Adding an initial codeword and its exact folds to every committed layer
preserves every consistency check and shifts the terminal constant by its
exact final value. This is a causal bijection on strategies, so the value
depends only on the initial syndrome; the syndrome census covers all
initial words, not merely those with zero low-degree coefficients.
The arbitrary-q statement rests on the proof above, not extrapolation
from F_17. This check is a finite-model research artifact, not a banked
resolution of a prize item.

**[T] The t>=5 restriction matters.** The same checker includes a causal
counterexample to extending the monomial formula to t=4. Over F_97 choose
an order-eight root omega=33, so the order-four root is 22, and take
`f(x)=x^4+x^7`. An exact support-two syndrome check proves its distance is
greater than 1/4. The first fold is `v_alpha(y)=y^2+alpha y^3`; exactly four
alpha values have L(v_alpha)=3. At those challenges choose a closest
linear intermediate word. At alpha=0 change one entry as in §17.2; at
the remaining challenges commit the exact fold. Optimizing the final
constant gives acceptance

```text
197909/2408704 > 769/9409,
```

where the right-hand side is the x^7 strategy's four-query value. The
difference is exactly `1045/2408704`. Thus an adaptive switch between
the rare-algebraic-collapse branch and the nearby-codeword branch can beat
the simple extremizer at smaller query counts. This is a checked finite
example, not a cryptographic-size attack. It prevents treating the
two-fold extremizer as query-count independent.

### 17.6 What remains for a closing proof on larger towers

The two-fold proof closes because the last syndrome space is a plane and
the relevant close-word locus consists of four lines. At larger scales
the close-word locus is a union of higher-dimensional error-support
subspaces; the elementary union bound can charge exponentially many of
them. The current proof does not control their collective intersections.

**[D] Exact general state recursion.** There is nevertheless a concrete
compressed state for the ideal verifier. At level i retain its full word
v and an integer weight mu_i(j), the number of initial query positions
still passing all earlier checks and projecting to position j. Initially
mu_0(j)=1. Given a challenge gamma and a next committed word u, update

```text
mu_(i+1)(y) = (mu_i(y)+mu_i(y+n_i/2))
              * 1[u(y)=Fold_gamma(v)(y)].
```

The exact backward value recursion is

```text
V_R(v,mu) = 1[v is constant] (sum_j mu(j)/n)^t,
V_i(v,mu) = (1/q) sum_gamma max_u V_(i+1)(u,update(v,mu,gamma,u)).
```

Future challenges are independent, and these state variables determine
the remaining query acceptance. Thus no other past information affects
the optimal continuation value in this idealization. The recursion is
finite but still expensive: the word state cannot be discarded without a
proved sufficient statistic or a sound relaxation.

**[C] Core next step.** Construct an upper potential for this actual
recursion from weighted code distance and overlap/occupancy information,
retaining the initial-distance premise at the root. In the two-fold model
the function M(v) and four-line geometry are precisely such a potential.
An extension must bound the larger close-word locus or exploit the
surviving weights without summing independently over all supports. This
is the missing inequality for a large-domain protocol proof. The finite
theorem supplies a base calculation and an exact extremizer, not that
extension. The prizes remain unproved.

## 18. Relation of the finite theorem to delta-star: distinguish the parameters

**2026-10-26. [D] scope clarification; [P] finite-model corollary.** The
prize's delta-star is the largest decoding/proximity-gap radius satisfying
its exceptional-challenge or list budget. Section 17 instead bounds a
fixed verifier's acceptance on inputs promised to be farther than a
specified distance from its code. These have different monotonicities.

For the fixed two-fold verifier, define

```text
epsilon_FRI(d,t) = sup over dist(f,RS_<4)>d and causal policies A
                   Pr[accept].
```

Increasing d removes adversarial inputs, so epsilon_FRI is nonincreasing
in d. The theorem gives its exact value at d=1/4. By contrast, increasing
the code's decoding radius admits more nearby codewords and makes the
prize's bound more demanding. A proof of the former is not a determination
of the latter.

**[X] Unqualified frontier reading of §13.** If its delta only changes the
far-input promise while the verifier stays fixed, taking the supremum of
safe delta values does not express a useful largest decoding radius: the
adversarial input class eventually becomes empty. Section 13's protocol
frontier needs an explicitly parameterized verifier/configuration family
and its application to the original false-statement problem. Its entropy
identities stand. It must not be read as already defining the same
delta-star as the prizes.

### 18.1 A genuine entropy-budget crossing for this fixed verifier

**Corollary [P].** Suppose q>=2^130 and contains mu_8, and t=129. Then
the two-fold verifier has acceptance at most 2^(-128) on every input with
distance greater than 1/4. Indeed,

```text
epsilon_2(q,129) <= 2/q + 2^(-129) <= 2^(-128).
```

The strict distance promise cannot be relaxed to admit every word at
distance exactly 1/4 at these parameters. Take the word supported on the
antipodal pair {1,-1}, with value 1 at both points and zero elsewhere.
It has distance exactly 2/8 from RS_<4: zero is two errors away, while a
closer codeword would give a nonzero codeword of weight at most three,
contradicting minimum distance five. Its exact first fold is supported
only at y=1 and is independent of alpha. Committing zero at all later
levels makes precisely two initial query positions reject, so acceptance
is exactly `(3/4)^129 > 2^(-128)`.

Thus the smallest safe far-input promise for this particular verifier and
security target is d=1/4. This is a finite protocol threshold with a
matching obstruction below it, not the prize's delta-star.

**[C] Needed connection to the original programme.** Specify how the
original protocol's false-statement event produces a word at distance
greater than d; prove a useful acceptance bound for its full tower; and
optimize the actual verifier parameters subject to the total error budget.
That can certify a STARK configuration without solving the sharp code-level
prize. The eight-point theorem currently supplies only the finite base
calculation and a test of the proposed entropy mechanism.

## 19. Delta-star as a constrained free-energy crossing

**2026-10-26. [D] exact dictionary for the named safety observable; [C]
evaluation by a glass variational comparison.** This connects the prize's
actual delta-star to the glass framing, rather than replacing it by the
fixed-verifier far-input threshold of §18.

For a line L and radius delta, let B_L(delta) be the cardinality of its
exceptional challenge set in the precise MCA predicate. Jointly explained
agreements must be excluded according to that predicate. With uniform
challenges from F_q, write b=log2 q and

```text
S_bad(delta) = log2 sup_L B_L(delta),
I_gap(delta) = b - S_bad(delta)
             = -log2 epsilon_mca(C,delta).
```

Zero exceptional mass has infinite I_gap and is handled by the usual
extended-real convention. Thus the prize frontier is exactly

```text
delta_star = sup {delta : I_gap(delta) >= lambda}.
```

This is a security-budget crossing, not a zero-complexity criterion.
For a roughly 255-bit challenge field and lambda=128, the permissible
dangerous-state entropy is roughly 127 bits. Bad challenges can be numerous
while the code still meets that budget. The worst-case line is the one
with the largest dangerous entropy, equivalently the smallest I_gap;
averaging over lines changes this target.

**[D] State decomposition.** Partition the distinct exceptional challenges
of one line into disjoint families of sizes n_alpha. Group equal family
sizes by their internal entropy s=log2 n_alpha, and let N_L(s) count those
families. Then

```text
B_L = sum_alpha n_alpha = sum_s N_L(s) 2^s.
```

Writing Sigma_L(s)=log2 N_L(s), the total dangerous entropy is
`log2 sum_s 2^(Sigma_L(s)+s)`. A dominant-family estimate uses the largest
Sigma+s and must retain its finite correction. This is the counterpart of
the complexity/internal-weight competition discussed in the supplied
[glass tutorial, §5.6](https://arxiv.org/html/cond-mat/0505032v1#S5.SS6).
The families here partition challenges, not their certificate witnesses.
Certificate multiplicities describe an internal representation and must
not inflate B_L.

**[C] Role of RSB/Parisi.** Use the overlap hierarchy to bound this collective
entropy uniformly over L, or to bound the corresponding weighted success
mass directly at protocol level. Increasing delta changes which agreements
and exceptional configurations are admissible. A structured family can
exhaust the budget before a bulk random-count estimate predicts trouble.
The desired comparison need only establish `S_bad(delta)<=b-lambda` at a
useful radius; it need not solve the full landscape or locate every state.
No equality of this arithmetic functional with the SK Parisi functional
has been established.

**[D] Connection of the two-fold calculation.** Its two contributions are
an algebraic-collapse probability p=1-(1-1/q)^2 and a query-survival
probability (1-p)2^(-t). Its exact entropy deficit is

```text
I_2(q,t) = -log2 [p + (1-p)2^(-t)].
```

This is the finite competition of two successful mechanisms, with all
adaptive commitments included. It demonstrates how a collective mass can
be bounded exactly. It does not give S_bad(delta) for the prize code, nor
the delta-dependent protocol mass for a large STARK. That missing
delta-dependent comparison is what would connect the finite base
calculation to a certified prize or protocol frontier.

**Status:** [D] exact observable/entropy relation and finite-model
interpretation; [C] a useful uniform RSB comparison. Delta-star is not
numerically determined by this section.

## 20. A concrete proof component: bound the last fold by cluster moments

**2026-10-26. [P] elementary conditional inequalities; [C] their backward
propagation.** This makes the proposed complexity bound operational at
one fold of the actual verifier.

### 20.1 Cluster the affine profiles of surviving query paths

Condition on the complete history just before the last fresh folding
challenge gamma. The preceding word v has length 2m, and the terminal
domain has m points. For each terminal coordinate y write

```text
Fold_gamma(v)(y) = a_y + gamma b_y.
```

Let w_y count the initial query positions that survived all previous
checks and project to that pair. Thus `sum_y w_y<=n`; these weights and
the affine profiles are fixed before gamma. Group coordinates with the
same profile z=(a_y,b_y), and define their unnormalized path masses

```text
c_z = (1/n) sum_(y: (a_y,b_y)=z) w_y,
M = sum_z c_z <= 1,
c_max = max_z c_z,
T_t = sum_z c_z^t.
```

Omit zero-mass groups, and call their number K<=m. A terminal constant
c passes precisely those surviving paths whose profile satisfies
`a+gamma b=c`. The optimal conditional t-query success is exactly

```text
Psi_t = (1/q) sum_gamma max_c
          (sum_(z=(a,b): a+gamma b=c) c_z)^t.
```

All optimization of c is after gamma; none of c_z depends on this fresh
challenge. This is a weighted finite incidence problem, not an assumption
that the profiles are independently random.

### 20.2 Two rigorous finite upper bounds

**Lemma [P].** For integer t>=1,

```text
Psi_t <= (1-1/q) T_t + M^t/q.
```

**Proof.** Replace the maximum over c by the sum over c and expand the
t-th power into ordered tuples of profiles. Tuples consisting of one
repeated profile contribute T_t for every challenge. A tuple containing
two distinct profiles can give equal affine values for at most one gamma:
subtracting their equations gives a nonzero affine equation. Its averaged
contribution is therefore at most 1/q of its full tuple mass. The full
mass of all tuples is M^t. Combining gives the claim. No random-profile
assumption or analytic replica continuation is used. End proof.

**Lemma [P].** Let D be the number of challenge values at which two
distinct positive-mass profiles coincide. Then

```text
D <= min(q,K(K-1)/2),
Psi_t <= (1-D/q)c_max^t + (D/q)M^t.
```

Outside those D challenge values the projection of the distinct profiles
is injective, so the largest fiber mass is c_max. At the remaining values
it is at most M. This proves the second bound. If K=1 the formula is
exact with D=0. The two upper bounds may be minimized together.

### 20.3 The remaining entropy inequality, with the direction fixed

Average over the preceding causal history of any prover A. For this
fixed-final-domain ideal protocol, the first bound implies

```text
Pr_A[accept] <= (1-1/q) E_A T_t + 1/q.
```

Therefore a sufficient 2^(-lambda) proximity-component bound is

```text
sup over admitted far initial words and causal A of E_A T_t
    <= (2^(-lambda)-1/q)/(1-1/q),
```

when the numerator is positive. This is now a specific weighted replica
moment to bound. It measures the probability that t surviving query paths
belong to the same affine-profile cluster before the last challenge.
Cluster multiplicity and cluster mass both enter T_t. Bounding only the
number of clusters or only a typical cluster size would not suffice.

**[C] Closing task.** Use §17.6's exact weight update to construct an
upper potential for E T_t across the earlier folds, uniform over the
initial distance class and causal commitments. The initial-distance
premise must prevent the prover from creating a large coherent cluster
at too little loss of surviving path mass. An RSB hierarchy or convex
region bound is useful precisely if it proves this inequality, with its
finite correction, rather than merely fitting the observed clusters.

For a delta-parameterized STARK family, this bound must be combined with
the reduction from false statements to far initial words and the other
soundness terms. A certified radius obtained that way is a protocol
guarantee. To prove the prize's delta-star itself still requires the
appropriate code-level upper bound and a matching obstruction above it.
The lemma closes the last conditional fold; it does not yet close the
earlier-fold cluster moment or establish that reduction.

## 21. A backward potential that closes, with an explicit support-entropy cost

**2026-10-26. [P] elementary theorem in the ideal interactive model;
[T] finite checks and rational parameter certificate.** The last-fold
cluster moment is a sufficient observable, but need not itself be the
closed scalar potential. A weighted code-agreement potential admits an
exact backward comparison at the price of a finite interpolation-support
count. This gives a complete, though generally loose, full-tower bound.

### 21.1 Weighted agreement and its deterministic domination

At round i let the current domain have n_i points and degree bound k_i,
with k_i even. Put m=n_i/2, h=k_i/2, and let v be the committed word.
Use the surviving-path weights mu of §17.6 and the fixed initial length n.
Define

```text
A_i(v,mu) = (1/n) max_(deg p<k_i) sum_j mu(j) 1[v(j)=p(x_j)].
```

All reachable states have `sum_j mu(j)<=n`, so A_i lies in [0,1]. Write
the pair split v(x)=e(x^2)+x o(x^2), and let
`w(y)=mu(x)+mu(-x)`. The exact folded word is e+gamma o. For an arbitrary
next commitment u, the updated weights are

```text
mu'(y) = w(y) 1[u(y)=e(y)+gamma o(y)].
```

For every degree-<h polynomial p,

```text
sum_y mu'(y) 1[u(y)=p(y)]
<= sum_y w(y) 1[e(y)+gamma o(y)=p(y)].
```

Thus the prover's post-challenge change of word cannot increase the next
weighted code-agreement score above that of the exact fold with weights
w. No independence of the weights or of earlier decisions is required.

### 21.2 The exceptional challenge set, defined before the challenge

For each (h+1)-subset T of the folded domain, let lambda_T be its nonzero
interpolation check annihilating evaluations of all degree-<h polynomials.
For example its coefficients are
`lambda_T(y)=1/product_(z in T, z!=y)(y-z)`. Define

```text
E_T = sum_(y in T) lambda_T(y) e(y),
O_T = sum_(y in T) lambda_T(y) o(y).
```

If (E_T,O_T)!=(0,0), the equation `E_T+gamma O_T=0` has at most one
solution in the challenge field. Let Bad(v) be the union of those solutions
over all T. This set is completely determined by v before gamma, and

```text
|Bad(v)| <= binom(m,h+1) =: K_i.
```

**Lemma [P].** For every gamma outside Bad(v), every next commitment u,
and the corresponding updated weights,

```text
A_(i+1)(u,mu') <= A_i(v,mu).
```

**Proof.** Take any degree-<h polynomial p, and let S be the coordinates
where `e+gamma o=p`. If |S|<=h, interpolate e and o separately on S by
degree-<h polynomials p_0,p_1. If |S|>h, every (h+1)-subset T of S obeys
`E_T+gamma O_T=0`. Because gamma is outside Bad(v), both E_T and O_T
must be zero for each such T. Fix h points in S and interpolate e there;
the checks with one extra point show that this same polynomial interpolates
e on all S. The same holds for o. In both cases there are degree-<h
p_0,p_1 matching e,o on S.

The lifted polynomial `P(x)=p_0(x^2)+x p_1(x^2)` has degree <k_i and
agrees with v at both points above every y in S. Its weighted agreement
there is `sum_(y in S) w(y)`. Therefore that mass is at most n A_i.
Apply this to a maximizing p on the next domain and use §21.1's
domination. This proves the claim. End proof.

### 21.3 Complete adaptive-tower soundness bound

Let n and k be powers of two with 2<=k<=n/2, and take R=log2 k folds,
so n_i=n/2^i, k_i=k/2^i, and the terminal code is constant. Assume an
odd-characteristic challenge field F_q containing the evaluation domain,
fresh independent uniform challenges, binding oracle commitments, and
t>=1 independent uniform initial-position queries after all commitments.
Set

```text
zeta_i = min(1, binom(n_i/2,k_i/2+1)/q),
P_good = product_(i=0)^(R-1) (1-zeta_i).
```

**Theorem [P].** For every fixed initial word of relative distance d
from RS_<k and every causal cheating policy,

```text
Pr[accept] <= 1-P_good + P_good (1-d)^t
          <= sum_i binom(n_i/2,k_i/2+1)/q + (1-d)^t.
```

**Proof by backward potential.** Put
`P_i=product_(j=i)^(R-1)(1-zeta_j)` and

```text
U_i(v,mu) = 1-P_i + P_i A_i(v,mu)^t.
```

At the terminal level P_R=1. If v is constant, A_R is exactly the total
surviving query-path mass, so U_R equals the conditional acceptance
probability. If v is not constant the verifier rejects, while U_R>=0.
At any earlier state, for at least a 1-zeta_i fraction of challenges,
§21.2 gives A_(i+1)<=A_i for every next commitment. On the remaining
challenges A_(i+1)<=1. Hence

```text
(1/q) sum_gamma max_u U_(i+1)(u,mu')
<= 1-P_(i+1) + P_(i+1)[(1-zeta_i) A_i^t + zeta_i]
= U_i(v,mu).
```

Backward induction in the actual move order bounds acceptance by U_0.
Initially mu(j)=1 and A_0=1-d. The union-bound version follows from
`1-P_good<=sum_i zeta_i`. End proof.

This closes the causal comparison for a specified, coarse potential.
It does not use a model-line reduction or a random-code assumption. The
binomial exception term can be very large; the theorem makes no claim
that this potential is tight or novel relative to classical coarse
interpolation analyses of FRI.

### 21.4 A concrete 128-bit ideal interactive certificate

**[T]** Use the BLS12-381 scalar field from `linter/stark_lint.py`,

```text
q = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001,
n=256, k=128, R=7, t=133.
```

The field contains mu_256. If the initial distance is strictly greater
than 31/64=124/256, discreteness gives d>=125/256, so A_0<=131/256.
The exact rational bound is

```text
1-product_i(1-K_i/q) + product_i(1-K_i/q) (131/256)^133
<= 2^(-128),
K_i = binom(128/2^i,64/2^i+1),  i=0,...,6.
```

Its value is approximately 2^(-128.262194). The exception count is
dominated by K_0=binom(128,65), with about 124.149066 bits of entropy;
the total exception contribution is below 2^(-130.708023), to the shown
precision. The same certificate with 132 queries exceeds 2^(-128).
That is a failure of this upper bound, not a demonstrated 132-query
attack. This is a certificate for the stated 256-point ideal interactive
proximity component, not for a deployed STARK, its Fiat–Shamir transform,
commitment binding, batching or a false-statement-to-distance reduction.

The checker
[backward_potential.py](o026_scripts/protocol_entropy_20261026/backward_potential.py)
validates the weighted lemma over F_17, including arbitrary post-challenge
commitments, and verifies this parameter inequality with exact fractions.
The general-field theorem rests on the interpolation proof, not those
finite tests. This is a standalone finite-model certificate, not a banked
prize resolution or a Lean-checked theorem.

### 21.5 The entropy cost and the remaining large-domain step

The proof separates the ordinary-path contribution `(1-d)^t` from the
entropy cost of exceptional interpolation supports. For large enough q,
the latter is controlled when

```text
log2 sum_i K_i <= log2 q - the allocated security bits.
```

This is an actual sufficient budget inequality. However, K_0 grows
exponentially with the domain length at fixed rate. At n=512, rate 1/2,
the present bound already fails the 128-bit target for this field; at
deployed n=2^20 it becomes trivial. These failures are checked by the
harness and cannot be repaired by invoking self-averaging.

**[C] Sharpening task.** Replace the charge of one challenge per
interpolation support by a bound on distinct challenges or a collective
weighted contribution. Many supports can describe one compatible family,
and a union bound charges all of them. An RSB/complexity hierarchy is
useful if it compresses this support entropy with a proved comparison
while preserving the weighted-agreement inequality and causal order.
The coarse backward induction itself now closes; the improvement of its
exception cost to a useful large-domain bound is the remaining core.
No value of the prize's delta-star is proved. The prizes remain unproved.

## 22. Parametric tail propagation: divide by the multiplicity of a large jump

**2026-10-26. [P] weighted interpolation-tail theorem and backward
recurrence; [T] certified finite computations.** The support-union charge
in §21 ignores how much agreement a challenge creates. A large jump
forces many interpolation supports to name that same challenge. Dividing
by this multiplicity gives a parametric improvement without a random
instance or self-averaging assumption.

### 22.1 General conditional state

Keep any state of §21, with folded length m=n_i/2 and folded degree
bound h=k_i/2. Normalize the pair weights by the original domain size:

```text
omega_y = (mu(x)+mu(-x))/n,
M = sum_y omega_y <= 1,
a = A_i(v,mu),
Z_gamma = max_(deg p<h) sum_y omega_y 1[e(y)+gamma o(y)=p(y)].
```

Each current coordinate has at most 2^i surviving initial query paths.
Therefore `0<=omega_y<=1/m`. Every subsequent commitment satisfies
`A_(i+1)<=Z_gamma`. This conditional state is fixed before the fresh
uniform gamma. For a weight list x, let e_j(x) denote its j-th elementary
symmetric polynomial; this notation concerns nonnegative real weights,
not the field-valued locator records.

### 22.2 Weighted support-multiplicity lemma

**Lemma [P].** Fix gamma with Z_gamma=b>a, and let S be the agreement
support of a maximizing p. With E_T,O_T as in §21.2, put

```text
B_gamma(S) = sum_(T subset S, |T|=h+1, O_T!=0) product_(y in T) omega_y.
```

Then

```text
B_gamma(S) >= (b-a) e_h(omega restricted to S)/(h+1).
```

**Proof.** For each h-subset B of S, interpolate o on B by o_B of
degree <h. Put e_B=p-gamma o_B, also of degree <h. On S, the coordinates
where o_B=o are exactly the coordinates where both interpolants match.
Their paired mass is at most a: lifting e_B,o_B gives a degree-<k_i
polynomial agreeing with v on both points of every such pair. Thus at
least b-a of S's weight lies outside that fit.

Multiply this extension weight by `product_(y in B)omega_y`, and sum
over B. A nonzero interpolation check on an (h+1)-set T is counted h+1
times, once for each deleted coordinate. A zero check is counted zero
times. This gives `(h+1)B_gamma(S)>=(b-a)e_h(omega|S)`. End proof.

Each T with O_T!=0 can occur for at most one gamma, namely -E_T/O_T.
Consequently, even if a different maximizing support S_gamma is selected
after seeing each challenge,

```text
sum_gamma B_gamma(S_gamma) <= e_(h+1)(omega).
```

This is the collective counting step missing from the support union:
multiple supports naming one challenge cannot be charged independently
after the lower bound on their total weight is used.

### 22.3 An explicit universal tail bound

For s in [0,1] write l=floor(ms), theta=ms-l and define

```text
D_h(ms) = binom(l,h) + theta binom(l,h-1),
L_h(s) = m^(-h) D_h(ms).
```

Binomial coefficients outside their natural range are zero. Among m
nonnegative weights at most 1/m with total at least s, their h-th
elementary symmetric polynomial is at least L_h(s). To prove this, first
reduce the total to s. Moving mass between two partially filled entries
toward the more unequal configuration does not increase e_h: with their
sum fixed, its only varying term is their product times a nonnegative
e_(h-2) of the remaining entries. Continue until l entries equal 1/m,
one equals theta/m, and the others are zero. This gives the formula.
For h=1 the assertion is simply that the total is at least s.

Also `e_(h+1)(omega)<=binom(m,h+1)m^(-(h+1))`, term by term. Thus,
for every s>a with D_h(ms)>0, the number of challenges with Z_gamma>=s
is at most

```text
B_(m,h)(a,s) = (h+1) binom(m,h+1)
              / [m (s-a) D_h(ms)].
```

**Tail theorem [P].** Define K=binom(m,h+1). Then

```text
Pr_gamma[Z_gamma>=s]
 <= min(q, K, floor(B_(m,h)(a,s))) / q,     s>a.
```

When D_h(ms)=0, omit B and retain min(q,K)/q. The K term is §21's
coarse exception count. The new term follows by applying §22.2 to each
challenge in the event and summing its minimum support weight. Flooring
is valid because this is a bound on an integer challenge count.

The state-dependent version can retain e_(h+1)(omega) instead of its
uniform upper bound, or a stronger lower bound on e_h(omega|S). No such
refinement is assumed in the certificates below.

### 22.4 A finite backward recurrence for every binary-tower parameter set

Assume the same ideal interactive model as §21, with arbitrary admissible
n,k,q, integer query count t>=1 and an initial agreement budget a_0/n.
All A_i values are integers divided by n. For each round i and integers
0<=a<j<=n, let p_i(a,j) be the preceding tail bound at
`a/n, s=j/n`, with m_i=n/2^(i+1), h_i=k/2^(i+1).

Define the following functions on the common finite grid:

```text
H_R(a) = (a/n)^t,
H_i(a) = H_(i+1)(a)
         + sum_(j=a+1)^n [H_(i+1)(j)-H_(i+1)(j-1)] p_i(a,j).
```

**Theorem [P].** Every causal prover with initial weighted agreement at
most a_0/n has acceptance at most H_0(a_0).

**Proof.** The tail bound is nonincreasing in j and nondecreasing in a.
Extend it by 1 at j<=a. It therefore defines a dominating survival
function on the grid; H_i is nondecreasing whenever H_(i+1) is. For any
nondecreasing grid function H and any actual next score Z,

```text
E H(Z) <= H(a) + sum_(j>a) [H(j)-H(j-1)] Pr[Z>=j].
```

This identity with an inequality discards the nonpositive contribution
from Z<a. Apply the conditional tail bound to the exact folded score;
every post-challenge commitment has no larger weighted agreement. Thus
H_i dominates the true Bellman update for every such commitment. At the
terminal level H_R dominates the query acceptance exactly as in §21.
Backward induction proves the result. End proof.

This theorem treats all rounds and fields parametrically. It is a
sufficient bound, not a sharp expression for the protocol value. Its
state relaxation retains the agreement score and the reachable weight
cap; it does not claim those statistics determine the exact continuation.

For a strict far-input promise `dist(f,RS)>delta`, the initial agreement
budget is `a_0=n-floor(delta*n)-1`. Thus the explicit certified parameter
region is

```text
H_0(n-floor(delta*n)-1) <= 2^(-lambda).
```

This expresses the bound simultaneously in n, k (or rho=k/n), the
challenge-field size q, t, delta and lambda. To discuss nonempty far-input
classes, keep delta below the code's covering-radius ceiling. As in §18,
this condition is a far-input protocol guarantee, not an identification
of the prize's largest safe decoding radius.

### 22.5 Certified arithmetic and finite parameter examples

The checker
[parametric_tail.py](o026_scripts/protocol_entropy_20261026/parametric_tail.py)
computes a rigorous upper approximation using 256-bit dyadic units. It
rounds each transition probability upward, rounds the terminal values
upward, and rounds each positive expectation sum upward. All pass/fail
comparisons with 2^(-128) use integers. The printed bit values alone use
floating point for readability. No numerical quadrature is used.

With the BLS12-381 scalar field, rate 1/2 and an initial distance strictly
greater than 31/64, the computed upper bounds are:

| n | queries t | initial agreement at most | certified bits, approximately |
|---:|---:|---:|---:|
| 256 | 133 | 131/256 | 128.554741 |
| 512 | 134 | 263/512 | 128.784853 |
| 1024 | 207 | 527/1024 | 128.544131 |

The same recurrence, at n=1024 with the same field but other rates,
also certifies:

| rate rho | strict initial-distance promise | queries t | certified bits, approximately |
|---:|---:|---:|---:|
| 1/4 | >47/64 | 87 | 128.037563 |
| 1/8 | >55/64 | 46 | 130.614832 |

The checker verifies that one fewer query in each row fails this
particular bound. Those failures do not prove insecurity. Unlike §21,
this multiplicity-aware bound can certify the 512- and 1024-point rows.
It also tests the tail theorem over F_17 with erasures and later-round
weight caps, and checks the symmetric-polynomial inequality on finite
weighted examples. The general theorem rests on the proof above.

These are certificates for the specified ideal interactive proximity
component only. They do not establish a deployed-domain bound, a
Fiat–Shamir reduction or the prize's code-level delta-star.

### 22.6 What the general formula says at large domain size

For h/m=rho fixed and s>rho fixed, the leading binary logarithm of the
new challenge-count bound is

```text
log2 B_(m,h)(a,s)
 = m [H_2(rho)-s H_2(rho/s)] + O(log m),
```

with a<s bounded away from s and the endpoints. This is a derived
asymptotic reading of the explicit binomial formula, not a substitute for
the finite certificate. The field contributes log2 q bits against this
support entropy. The exponent vanishes as s tends to 1: nearly complete
agreement has much higher witness multiplicity than a small increase.
At fixed field size and very large m, however, the formula still allows
too many moderate increases. Thus it improves the general comparison
without yet solving the deployed-size regime.

**[C] Next sharpening.** Bound the total weighted interpolation bases
using the actual overlap/arithmetic structure, or retain more of that
structure in the backward state. Section 22.2 is already a proved
entropy compression through witness multiplicity; the remaining issue is
improving its universal worst-case bound enough at large m. The prizes
remain unproved.

## 23. Further transfers: root-fiber moments, cavity conditioning, and dual certificates

**2026-10-26. [P] finite identities and tail reduction below; [D] connections
to glass and packing methods; [C] quantitative sharpening.** This section
continues the standalone research note. It does not bank a prize result.

### 23.1 The next replica observable is an arithmetic fiber

Use the conditional state and interpolation records of §22. Let
`w_T=product_(y in T) omega_y`, and include only (h+1)-sets with O_T!=0.
Define

```text
r(T) = -E_T/O_T in F_q,
W_gamma = sum_(T: r(T)=gamma) w_T,
C = sum_gamma W_gamma <= e_(h+1)(omega),
F(theta) = sum_gamma W_gamma^theta,       theta>0.
```

Zero-weight terms may be omitted. These fibers contain interpolation
witnesses for the same challenge, not equilibrium states of a physical
Hamiltonian. For a threshold s>a with L_h(s)>0, put

```text
tau(s) = (s-a)L_h(s)/(h+1).
```

**Reduction [P].** Every challenge with Z_gamma>=s has
W_gamma>=tau(s), by §22.2 and §22.3. Therefore, for every theta>0,

```text
#{gamma: Z_gamma>=s} <= F(theta)/tau(s)^theta.
```

**Proof.** The sum defining W_gamma includes every term in
B_gamma(S_gamma). Each counted challenge thus contributes at least
tau(s)^theta to F(theta). End proof. Take the minimum with q and the
previous bound before using this in the backward recurrence.

The old bound uses theta=1 and replaces C by its universal upper bound.
For integer r>=1 there is the exact finite replica identity

```text
F(r) = sum_(T_1,...,T_r)
         w_(T_1)...w_(T_r)
         1[r(T_1)=...=r(T_r)].
```

These are ordered tuples with repetitions. Already at r=2 the coupling
condition is the field equation

```text
E_T O_U - E_U O_T = 0,       O_T O_U != 0.
```

Thus set overlap |T intersect U| alone is insufficient: the residual
ratios carry the arithmetic interaction. An overlap census must retain
enough interpolation data to enforce this equation.

For C>0 set p_gamma=W_gamma/C. For theta!=1, with natural logarithms,

```text
H_theta(p) = log(sum_gamma p_gamma^theta)/(1-theta),
F(theta) = C^theta exp((1-theta)H_theta(p)).
```

This is an exact Renyi entropy identity, with no replica continuation.
As theta decreases to zero, F(theta) tends to the number of positive
root fibers. For 0<theta<1 it distinguishes concentrated witness mass
from mass spread across many roots. Integer moments expose coupled
witness equations. None is automatically sharper than the first moment:
a uniform arithmetic bound on the new observable is still required.

**[D] Transfer.** Monasson's state-counting construction motivates
separating the number of clusters from their internal weights; here
that separation is the exact, finite W_gamma distribution. The
[original glass calculation](https://arxiv.org/abs/cond-mat/9503166)
does not supply its value for a worst-case polynomial word.

### 23.2 Constrained overlaps and cavity conditioning

**[D] Constrained overlaps.** The
[Franz--Parisi construction](https://arxiv.org/abs/cond-mat/9503167)
studies free energy at fixed overlap with a reference configuration.
The usable analogue here is to restrict the tuple sum for F(r) by
intersection patterns AND compatible interpolation residuals. This
targets the rare high-agreement sector that enters safety. A typical
free energy, or a claim that most words have few witnesses, cannot
replace a uniform upper bound on this constrained sum.

**[P] Cavity identity.** For any conditional set S and h>=1,

```text
(h+1) B_gamma(S)
 = sum_(B subset S, |B|=h) w_B
     sum_(y in S minus B)
       omega_y 1[O_(B union {y}) != 0].
```

Each contributing (h+1)-set has exactly h+1 possible deleted points.
This is the exact extension identity used in §22.2, before replacing
each inner extension mass by b-a. Revealing an h-point interpolant and
retaining its extension profile is a finite cavity-style organization.
For the coupled moments, one can condition on shared anchors of several
bases and then count compatible extensions.

**[C] Next calculation.** Bound those conditional extension profiles
jointly with the same-root equation. Any improvement must beat the
universal binomial charge uniformly over the current committed word.
Do not assume independent extensions, a random code, or a random prime.
All conditioning occurs within a fixed pre-challenge state; it does not
allow the prover to choose that state after seeing the fresh challenge.

### 23.3 Packing and variational upper certificates

**[D] Packing transfer.** The useful lesson from
[Cohn--Elkies](https://annals.math.princeton.edu/2003/157-2/p09) is that
a global dual inequality can bound every admissible configuration
without classifying optimizers. For the root-fiber problem, a proposed
linear or semidefinite relaxation would encode the actual residual
compatibility constraints; a dual certificate would then upper-bound
the constrained tuple sums. Positive semidefiniteness must come from
an explicit Gram representation. Hamming-distance constraints alone
discard the same-root arithmetic and may reproduce the existing barrier.
No such sharper dual certificate has yet been constructed here.

**[D] Finite variational transfer.**
[Tree and hypertree reweighted bounds](https://people.csail.mit.edu/tommi/papers/WaiJaaWil05_Upper.pdf)
give rigorous upper bounds for finite log partition functions. Their
role would be to upper-bound a nonnegative constrained witness sum
using tractable blocks of the fold/interpolation graph. An arbitrary
Bethe stationary point is not an upper certificate. Protocol optimization
also retains the ordered expectation and causal maximum of §17; a
static partition calculation alone does not justify exchanging them.

### 23.4 Stability, pinning, and the delta-star connection

**[D] Stability diagnostic.** In the
[full-RSB hard-sphere theory](https://arxiv.org/abs/1310.2549), instability
of the one-step description motivates a finer hierarchy. Here the
concrete diagnostic is to find two conditional words with the same
scalar agreement a but different root-fiber tails. That would show
what information an exact scalar closure loses. Our present scalar
upper bound remains valid; this diagnostic alone does not improve it
or prove that the words are ultrametric.

**[D] Pinning.** Fixing an interpolation anchor can reduce the remaining
configuration count. A uniform certificate must cover every anchor
stratum, or use its proved weight. An average over a typical reference
word is not a bound against an adversarially committed word.

**[P] Budget distinction.** For the code-level prize, a valid uniform
bound N(delta) on the number of bad challenges on each eligible line
gives epsilon_mca(delta)<=N(delta)/q. Hence it suffices to prove

```text
log2 N(delta) <= log2 q - lambda
```

to certify that radius in the definition of delta-star. Sections
23.1--23.3 instead concern conditional FRI fold states. Improving their
tails improves the ideal interactive protocol bound through §22.4.
It reaches the prize's delta-star only after an appropriate code-level
reduction is proved. There is no identification of the two thresholds
from the glass analogy alone.

**Status.** Exact finite root-fiber and cavity identities are proved
above. Quantitatively useful constrained-overlap, fractional-moment,
or packing-dual bounds for large adversarial instances remain open.
The prizes remain unproved.

## 24. A finite packing certificate: pin supports before applying the overlap bound

**2026-10-26. [P] weighted packing, interpolation-anchor, and pinned-support
bounds.** The shared-root constraint yields a useful overlap inequality
without evaluating the full replica moment. This gives an explicit
positive Gram certificate and an Elias-style conditioning step.

### 24.1 Different challenges have bounded joint agreement

Use the state of §22. For each challenge gamma select a maximizing
polynomial p_gamma of degree <h, with full agreement support

```text
S_gamma = {y: e(y)+gamma o(y)=p_gamma(y)},
b_gamma = sum_(y in S_gamma) omega_y = Z_gamma.
```

**Lemma [P].** For gamma!=beta,

```text
sum_(y in S_gamma intersect S_beta) omega_y <= a.
```

**Proof.** On the intersection, the two equations determine

```text
o = (p_gamma-p_beta)/(gamma-beta),
e = (gamma p_beta-beta p_gamma)/(gamma-beta).
```

The right sides have degree <h. Lifting them as e(x^2)+x o(x^2)
gives a degree-<k_i polynomial agreeing with the old word at both
points of each intersecting pair. Their paired mass is at most the
old weighted agreement a. End proof. This holds for every choice
among maximizing polynomials, uniformly over the current state.

### 24.2 A weighted Gram bound, independent of interpolation-basis count

**Proposition [P].** Suppose L supports each have mass b_gamma>=s>a
under nonnegative weights of total mass M, and every two have
intersection mass at most a. If s^2>aM, then

```text
L <= M(s-a)/(s^2-aM).
```

**Proof.** In the weighted Euclidean space set
f_gamma(y)=1[y in S_gamma]/b_gamma. Each has integral 1,
norm squared 1/b_gamma<=1/s, and pairwise inner product at most
a/s^2. Cauchy--Schwarz against the constant function gives

```text
L^2/M <= ||sum_gamma f_gamma||^2
        <= L/s + L(L-1)a/s^2.
```

Rearrange. The case L=0 is immediate; otherwise M>=s>0. End proof.
The Gram matrix is explicitly positive semidefinite: it is the
matrix of these real weighted indicator vectors.

For M<=1 this implies the simpler uniform bound

```text
#{gamma: Z_gamma>=s} <= floor((s-a)/(s^2-a)),   s^2>a.
```

The right side before flooring increases with M. This replaces the
large binomial charge by a constant above this conditional Johnson
threshold. The variables a and s are agreement masses, not the prize's
decoding radius. Below s^2=a this particular Gram inequality has no
positive denominator; no insecurity follows from that failure.

### 24.3 Pinning an interpolation anchor improves the basis charge

Fix an h-subset B, and interpolate e,o on B by e_B,o_B. Let J_B be the
set on which both interpolants agree, with mass u_B<=a. If a selected
support S_gamma contains B, uniqueness forces
p_gamma=e_B+gamma o_B. Every point outside J_B can agree with this
polynomial for at most one gamma: its residual equation is

```text
(e-e_B)(y)+gamma(o-o_B)(y)=0,
```

with at least one nonzero coefficient. Thus, among the selected
challenges, the matching masses outside J_B are disjoint. If their
supports have mass at least s>a, their number is at most

```text
floor((M-u_B)/(s-u_B)) <= floor((M-a)/(s-a)).
```

The fraction increases with u_B. Double-count the h-subsets in the
selected supports with weight product_(y in B)omega_y. By §22.3,
every support contributes at least L_h(s). Therefore

```text
#{gamma: Z_gamma>=s}
 <= floor((M-a)/(s-a)) e_h(omega)/L_h(s).
```

**[P] Uniform version.** One may replace M by 1 and e_h(omega) by
binom(m,h)m^(-h). Take the floor of the resulting total and the minimum
with the preceding bounds. This inequality is useful independently of
the condition s^2>a. It retains the integer number of possible residual
classes per anchor instead of replacing every extension by a union
charge.

### 24.4 An Elias-style step: the pinned set need not interpolate

For the initial state, all original path weights are one. Pair weights
are exactly 2/n=1/m, so each S_gamma is an ordinary subset of an m-point
set. At a threshold s, put

```text
b = ceil(ms),          c = floor(ma).
```

Then |S_gamma|>=b and pairwise intersections have size <=c<b.
The following statement is purely finite combinatorics.

**Pinned-support bound [P].** For any integer 0<=ell<=b, define

```text
D_ell = (b-ell)^2-(c-ell)(m-ell)
      = b^2-cm+ell(m+c-2b).
```

If ell<=c and D_ell>0, put

```text
J_ell = floor((m-ell)(b-c)/D_ell).
```

If ell>c, put J_ell=1. For every such usable ell,

```text
L <= floor(J_ell binom(m,ell)/binom(b,ell)).
```

**Proof.** Fix an ell-subset B and restrict to supports containing B.
After removing B, their sizes are at least b-ell and intersections at
most c-ell in an (m-ell)-point universe. Apply §24.2 with counting
measure, giving J_ell when its denominator is positive. For ell>c,
two supports cannot both contain B, so there is at most one. Sum the
number of incidences (B,S_gamma): every support contains at least
binom(b,ell) pinned sets, and there are binom(m,ell) possible pinned
sets, each in at most J_ell supports. End proof.

The choice ell=0 recovers the unpinned overlap bound. When b^2<=cm,
choosing a positive ell can make D_ell positive. This is a quantitative
use of pinning below the unpinned Johnson threshold. It counts the
whole support family without identifying its members. No equilibrium
measure, random word, or ultrametric hypothesis enters the proof.

In the notation of the grid recurrence (original length n), its first
step uses b=ceil(j/2), c=floor(a_grid/2). This stronger uniform-weight
bound is used only at the first step. Later adaptive commitments erase
paths and produce nonuniform pair weights; applying this same cardinal
formula to them would be unjustified. The weighted bounds of
§§24.2--24.3 remain valid there.

**[P] Pinned bounds remain available after erasures on a larger universe.**
For a later state, replicate folded coordinate y by its integer number
w_y of surviving initial query paths. Label the copies by those initial
paths; add dummy positions for erased paths to obtain an n-point
universe. Lift S_gamma to the union of its path copies. Its cardinality
is n Z_gamma and pairwise intersections have cardinality at most
n a. Thus the pinned-support formula applies at every round with
universe size n, b=j, c=a_grid. This may be weaker than the m-point
first-round version and more expensive to optimize. The numerical
recurrence below uses the m-point pinning bound only at the initial
state; the checker also verifies the n-point version after erasures.

### 24.5 What entropy the pinning step removes

For b/m tending to s and c/m tending to a, with a<s<=sqrt(a)<1,
the critical pinned fraction is

```text
z_crit = (a-s^2)/(1+a-2s).
```

Any fixed z=ell/m with z_crit<z<=a makes the denominator positive in
the large-m limit. The local packing factor is then bounded, and

```text
log2 L <= m[H_2(z)-s H_2(z/s)] + O(log m).
```

This is derived from the finite binomial bound, away from endpoints
and with fixed positive denominator margin. If z can be chosen below
h/m, it can reduce the exponential interpolation-basis charge in §22.
It does not generally remove that exponential charge. At the exact
denominator-zero boundary use the finite integer formula, not this
asymptotic reading.

### 24.6 Exact checks and improved protocol certificates

**[T] Harness:**
`notes/o026_scripts/protocol_entropy_20261026/anchor_packing.py`.
It checks every word in F_5^4 and every binary erasure mask at n=4,k=2:
10,000 conditional states and 22,800 thresholds. It checks another
96 deterministic sampled states over F_17 at n=8,k=4, including
nonuniform weights, later-round caps, and uniform states. Sampling
selects these larger states; all their challenge and codeword
optimizations and inequality comparisons are exact. These checks
support the implementation; the general proofs are §§24.1--24.4.

For a concrete threshold at n=1024,k=512, take old agreement budget
527/1024 and next agreement threshold 666/1024. Section 22's integer
upper count and the pinned-support upper count are, respectively,

```text
20976306960996538443544317182112309429821140499595379236506612843243870661135,
11227529534508604129639450703608776423788514338486941971874587.
```

Their binary logarithms are approximately 253.535296 and 202.804654.
These are two upper bounds, not actual measured counts. The improvement
comes from conditioning the support family, without listing the
dangerous challenges. This example is below the unpinned threshold:
333^2 < 263*512.

The harness takes the minimum of the old support-multiplicity bound,
the weighted packing bound, the interpolation-anchor bound, and, at
the first fold, selected pinned-support bounds. It then uses §22.4's
backward recurrence with upward dyadic rounding at precision 256.
Selected pin sizes are sufficient certificates; their optimization is
not claimed to be exact.

For the BLS scalar field q of §21.4, rate 1/2, and strict initial
distance promise >31/64, the initial agreement budget is
33n/64-1 points. The resulting sufficient certificates are:

| n | initial agreement budget | queries | certified bits, approximately |
|---:|---:|---:|---:|
| 256 | 131/256 | 133 | 128.554741 |
| 512 | 263/512 | 134 | 128.784853 |
| 1024 | 527/1024 | 190 | 128.469373 |
| 2048 | 1055/2048 | 231 | 128.181802 |

One fewer query fails this particular bound in each row. For n=1024,
§22 needed 207 queries: pinning reduces this sufficient query count to
190. The n=2048 row extends the computed range; it is not a claim of
an efficient bound at deployed domain sizes. All rows concern the
specified ideal interactive proximity component, with fresh uniform
fold challenges and independent uniform query paths. They do not
include Fiat--Shamir, commitment binding, AIR, or batching.

### 24.7 The remaining obstacle is coherent-cluster removal

**[D] Scope of the gain.** A conditional FRI jump has a pre-existing
agreement budget a and a target s>a. That strict inequality makes
the packing and anchor denominators useful. The general MCA predicate
does not supply the same strict global bound for every line: a large
jointly explained region can coexist with other agreement supports
which are not jointly explained. MCA excludes the latter witness by
its own pair-agreement predicate, rather than excluding the entire
line as soon as one large coherent region exists. See the structural
cap in `Proxigap/Domain/MCA.lean`.

Consequently, replacing MCA by a count of all high-agreement challenges
would count coherent good configurations as errors. Applying §24.2
with a<s to every prize line would assume an unproved hypothesis.
The next cluster-level task is to condition on a joint interpolating
pencil, charge its noncoherent residual extensions, and control how
these residual families overlap across anchors. That is the concrete
place where an overlap hierarchy could improve the entropy budget.
The pinned-support gain above is rigorous without solving that task.

**Status.** The three finite inequalities and their applicability to
conditional fold supports are proved above. A useful large-domain
protocol bound and the prize's code-level delta-star remain separate
quantitative tasks. No prize is claimed.

## 25. Distance is a parameter: the complete guarantee and its assumptions

**2026-10-26. [P] distance-parametric theorem and explicit near-code
attack; [T] exact curve checks; [D] assumption audit.** This section
replaces the presentation of a fixed far-word promise by a guarantee at
every distance. Earlier numerical certificates retain their stated
meaning; their distance value is one input to this function, not a
property proved of every malicious STARK transcript.

### 25.1 Define the whole distance-security function

For the verifier and code of §§21--24 let

```text
D(f) = min_(p:deg p<k) #{x: f(x)!=p(x)},
d(f) = D(f)/n,
epsilon(n,k,q,t;D)
 = sup_(f:D(f)>=D) sup_(causal prover A) Pr[accept starting from f].
```

The initial word may be chosen adversarially, with arbitrary structure.
The supremum is over words at every distance at least the argument D;
this is not an assumption that the adversary chooses a particular D.
Distance is the mathematical value of the chosen word, not a declaration
that the verifier trusts. The function decreases as D increases.

Let H_0(a_grid) be the backward upper bound of §§22--24, indexed by
the integer initial agreement budget a_grid in {0,...,n}. Then

```text
epsilon(n,k,q,t;D) <= U(n,k,q,t;D) := H_0(n-D).
certified_bits(n,k,q,t;D) = -log2 U(n,k,q,t;D).
```

**Theorem [P].** This holds simultaneously for every D in {0,...,n}.
For each word f, take D=D(f). The proof follows from the existing
weighted-agreement induction because its initial score is exactly
1-D(f)/n, and H_0 is nondecreasing. Thus it also holds uniformly
over the larger class D(f)>=D. A randomized initial commitment is
covered by conditioning on its committed word before the fresh coins.

No distance threshold such as 31/64 is fixed in this theorem. For an
arbitrary real lower-distance argument d, use D=ceil(nd). For a strict
argument d(f)>d, use D=floor(nd)+1. This rounding distinction explains
the earlier agreement budget 527/1024 for d(f)>31/64.

At D=0, valid codewords are included and epsilon=1: exact honest folds
accept with probability one. If the only restriction is f outside the
code, take D=1. Any larger distance-based guarantee must be supported
by the surrounding protocol or stated as an argument of the curve.
For RS_<k on n distinct points, D(f)<=n-k by interpolation on any
k positions; larger distance classes are empty.

One can also define a sufficient query count without fixing D:

```text
t_cert(n,k,q,D,lambda)
 = min {t>=1: U(n,k,q,t;D)<=2^(-lambda)},
```

with value infinity if this upper bound never certifies the target.
Failure of the upper bound is not an attack. The prize's code-level
delta-star remains the different function defined in §19.

### 25.2 An explicit attack shows why the dependence cannot disappear

**Attack [P].** Fix a nonzero field value at one initial coordinate x_0
and zero everywhere else. This word has D(f)=1: zero is a codeword,
and the one-position spike is not a degree-<k codeword. Commit the
zero word at every later layer, regardless of the challenges.

There is exactly one first-fold challenge for which the error cancels.
For example, if the nonzero entry is at x_0, the erroneous pair folds
to a nonzero multiple of 1+gamma/x_0, which vanishes at gamma=-x_0.
This happens with probability 1/q and the verifier then accepts every
query. Otherwise precisely two initial positions reveal the first-fold
mismatch. Every later zero-to-zero fold is consistent, and the terminal
word is constant. Therefore the attack's acceptance probability is

```text
p_one_error(n,q,t)
 = 1/q + (1-1/q)(1-2/n)^t.
```

In particular,

```text
epsilon(n,k,q,t;1) >= p_one_error(n,q,t).
```

This is an exact attack, not a heuristic search cost. It does not
require the prover to change a commitment or predict a challenge.

For a target 2^(-lambda) and n>=4, finite-query safety against even
this attack requires q>2^lambda and

```text
t >= ceil( log((1-1/q)/(2^(-lambda)-1/q)) / [-log(1-2/n)] ).
```

When q is much larger than 2^lambda and n is large, this is
approximately (lambda ln 2)n/2. Thus a uniform guarantee for every
non-codeword has a linear-in-n query lower bound in this verifier.
The lower bound alone does not show that so many queries suffice.

### 25.3 The numerical certificate is now a curve

**[T]** For n=1024,k=512,t=190 and the same BLS scalar field,
the exact upward-rounded upper curve gives:

| minimum differing entries D | relative-distance argument D/1024 | certified bits |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 1/1024 | 0.267818 |
| 128 | 1/8 | 36.602565 |
| 256 | 1/4 | 78.857125 |
| 384 | 3/8 | 117.288574 |
| 496 | 31/64 | 127.719830 |
| 497 | 497/1024 | 128.469373 |
| 512 | 1/2 | 133.736385 |

The explicit one-error attack at t=190 succeeds with probability
approximately 0.689728926447, so security against all non-codewords
cannot exceed about 0.535899 bits for these parameters. The upper
certificate at D=1 proves at least 0.267818 bits, leaving a gap between
the upper and lower bounds on the worst-case success probability.
Exact rational comparison gives a necessary t>=45382 for 128-bit
safety against this one-error attack, with this n and field. That
number is a lower bound on a sufficient query count, not a certificate.

**Implementation [T].** `anchor_packing.py` now exposes `bound_curve`,
which returns the complete initial-agreement array in one backward pass,
and `distance_bound`, which accepts any exact rational distance. The
original `bound(...,agreement)` interface remains available. The checker
`notes/o026_scripts/protocol_entropy_20261026/distance_profile.py`
exhausts all 625 initial words at n=4,k=2 over F_5 for t=1,2,5,17.
It computes the exact one-fold adaptive optimum independently and
compares every distance class with the upper curve. It also verifies
the one-error attack and the exact necessary query thresholds. Run
with `--regression` to check the 1024-point curve and t>=45382 result.

A parametric CSV can be produced, for example, by:

```bash
python3 notes/o026_scripts/protocol_entropy_20261026/distance_profile.py --n 8 --k 4 --q 17 --queries 8
```

The numerical routine is not a finite-field or primality certificate;
its caller must supply a field and domain satisfying the theorem.

### 25.4 Complete audit of the conditions used

**[D] Algebra and verifier shape.** The present theorem uses:

1. An odd-characteristic finite field F_q, with words, polynomial
   coefficients, and challenges in that field.
2. A fixed multiplicative subgroup mu_n of distinct nonzero evaluation
   points, so n divides q-1; domains are squared at each fold.
3. Powers of two n,k with 2<=k<=n/2, binary even/odd folding, and
   R=log2(k) rounds ending at a constant code. These are scope
   restrictions of the current proof, not claims about every FRI variant.
4. Exact field arithmetic, the stated pair-fold consistency checks on
   each query path, and a complete terminal constant-code test.

**[D] Randomness, commitments, and timing.** The probability calculation
uses:

5. Fresh independent uniform field challenges, including zero, drawn
   after the current layer is fixed.
6. t>=1 fresh independent uniform initial-position queries sampled
   with replacement after the entire committed tower is fixed. Paths
   share that tower; no independence across folding layers is assumed.
7. Fixed, binding oracle contents. The adversary cannot answer different
   values for one committed coordinate or change a layer retroactively.
   This is an ideal-oracle condition; no computational binding error
   has been included in U.
8. A causal adversary: the initial word precedes the first challenge;
   later commitments may depend on all previous challenges and choices,
   but not on future challenges or query positions. The adversary may
   otherwise be computationally unbounded and randomized.
9. A single execution. Multiple attempts or Fiat--Shamir grinding need
   their own probability accounting and cryptographic reduction.

**[D] Quantities left as parameters.** n,k,q,t,D and the target lambda
are variable. The earlier BLS field, rate 1/2, 190 queries, 128-bit
target, and distance >31/64 were numerical choices. No claim that an
adversarial word has that distance is part of this theorem.

**[D] No physical ensemble hypotheses.** The proofs do not assume a
random word, random code, random prime, Gaussian disorder, independent
overlaps, replica symmetry, ultrametricity, self-averaging, or equality
with Parisi's functional. They use the finite counting and Gram
inequalities proved in the note. Sampling in the larger checker is
an implementation check, not a hypothesis about adversaries.

**[D] Full-STARK obligations still outside this theorem.** No reduction
from a false computation to these distance classes has been proved here.
For a full STARK, the close-to-code case must also be handled, for
example by extraction and the algebraic checks on the extracted object.
Fiat--Shamir, commitment security, AIR constraints, batching, sampling
bias in concrete implementations, and field/domain validation have not
been supplied by the glass argument. A proximity acceptance bound at
D=497 does not by itself bound false-statement acceptance.

**Status.** Distance is now an explicit argument of the whole guarantee;
all initial words are covered by their corresponding curve values. The
written finite-model proof and exact numerical checks are not yet a Lean
formalization. No full-STARK security theorem or prize resolution is
claimed.

## 26. The prize threshold and the closest glass-literature problem

**2026-10-26. [D] primary-source comparison; [P] finite witness identity;
[C] a rigorous arithmetic rare-feasibility comparison.** Sources checked
against the official prize site and the local July revision of ABF26.

### 26.1 Three distances and thresholds must remain separate

The [official grand MCA challenge](https://proximityprize.org/) fixes a
code C and an error budget, for example 2^(-128), and asks for the
largest radius with epsilon_mca(C,delta)<=2^(-128). The companion list
challenge bounds the worst-case interleaved decoding-list size at the
same budget times |F|. ABF26's boxed statement is on page 5; Definition
4.3 gives the precise MCA exceptional event.

```text
d(f,C)                 distance of one committed word to the code;
delta                  allowed radius in a code-level agreement predicate;
delta_star(C,lambda)   boundary of radii meeting the code-level error budget.
```

The parameter d in §25 is not delta-star. Increasing the minimum d
shrinks the class of words in the proximity-test supremum and improves
its safety bound. Increasing delta admits more exceptional agreement
witnesses and increases MCA error. The value 497/1024 in §25 is one
distance argument, not a computed prize answer. The boundary notation
uses the appropriate finite-grid/endpoint convention; a supremum need
not itself be an admissible endpoint.

### 26.2 The prize is a rare-feasibility problem with coherent witnesses removed

Fix an arbitrary line parameterization L=(f_1,f_2). Let Z_(L,delta)(gamma)
be the number of supports S satisfying all three conditions:

1. |S|>=(1-delta)n;
2. f_1+gamma f_2 agrees on S with some codeword;
3. the pair (f_1,f_2) is not jointly explained on S by a pair of codewords.

Count each support once, regardless of how many codewords explain it.
Then, exactly,

```text
epsilon_mca(C,delta)
 = sup_L E_(uniform gamma) 1[Z_(L,delta)(gamma)>0].
```

**Finite identity [P].** For any fixed line and theta>0,

```text
Pr_gamma[Z>0] <= E_gamma Z^theta,
Pr_gamma[Z>0] = lim_(theta down to 0) E_gamma Z^theta.
```

For an integer count, Z>=1 whenever it is positive. The first inequality
is pointwise; the limit follows term by term in the finite challenge
space. No saddle approximation or analytic continuation is needed.
At theta=1 this charges witness multiplicity, while the zero limit
counts occupied challenge fibers. This is the prize-level version of
the distinction in §§8 and 23.

Define the finite rare-feasibility cost with natural logarithms:

```text
I_gap(delta) = inf_L [-log Pr_gamma(Z_(L,delta)>0)].
```

The safety boundary is the contour I_gap(delta)>=lambda ln 2.
It need not be a point where all witnesses disappear, a typical
ground-state transition, or a vanishing-complexity threshold.

### 26.3 Closest physics programme: rare SAT beyond a glassy feasibility threshold

**[D] Winer--Herderschee (2025),
[A Jammed Parisi Ansatz](https://arxiv.org/html/2503.11761v2), published as
[Using a Parisi ansatz in the unsatisfiable phase of constraint satisfaction problems](https://journals.aps.org/pre/abstract/10.1103/zcmh-126y).**
The target is P(SAT), including rare satisfiable instances above a typical
threshold. Section 5 says that the nonconvex RSB answer is conjectural
and only the one-step jammed ansatz was explicitly evaluated. It also
proposes structured constraints as a future direction. This is the
closest rare-feasibility programme found in this search. Its Gaussian
perceptron calculation does not establish a finite uniform bound for
adversarial Reed--Solomon lines. This is a statement of the cited
version's scope, not a claim to have excluded every later development.

The finite witness identity in §26.2 gives a direct starting point for
adapting the observable. The unproved step is a valid upper comparison
for its moments or occupied fibers under arithmetic challenges, with
the pair-explained witnesses already removed.

### 26.4 The coding bridge is error exponents, with separate ensemble levels

**[D] Mora--Rivoire (2006),
[Statistical mechanics of error exponents for error-correcting codes](https://arxiv.org/abs/cond-mat/0606696).**
They use large-deviation cavity methods for rare decoding failures of
LDPC ensembles, separating average-code and typical-code error
exponents. This is a direct coding/glass bridge. For safety, the desired
quantity is the finite worst-case error over lines of a specified code;
a typical-code or random-channel exponent does not supply it.

**[D] Lacroix-A-Chez-Toine--Fyodorov--Le Doussal,
[Replica-symmetry breaking transitions in the large deviations of the ground-state of a spherical spin-glass](https://arxiv.org/abs/2306.11927).**
Their replica calculation finds that the RSB structure controlling
rare tails can differ from that controlling the typical ground state.
Consequently, using the equilibrium order parameter for the safety tail
would itself require justification.

### 26.5 Protocol safety adds a causal quantifier

At protocol level the target is

```text
sup_(causal A) E_(fresh verifier coins) 1[accept_A],
```

or its distance-parametric version in §25. The chance of satisfying a
static CSP is a useful analogue but does not encode the timing of
commitments. Choosing a strategy after the entire random tape is known
changes the problem. The backward recurrence preserves that timing.

**[C] Precise transferred research task.** Prove a finite upper bound
on rare noncoherent feasibility, uniform over committed arithmetic
instances, and propagate it under causal adaptive choices. Locate the
radius where its worst-case probability crosses 2^(-lambda). For a
sharp prize answer, also prove attacks beyond that boundary. This
specifies what a successful glass comparison must deliver; no equivalence
with a solved Gaussian model has been established.

**Status.** The distance distinction and finite rare-feasibility
representation are exact. The source comparison identifies relevant
physics problems and their limitations. The arithmetic comparison,
full-STARK reduction, and prize threshold remain unproved.

## 27. Parametric safety through extraction, finite glass bounds, and the prize frontier

**2026-10-26. [D] established constrained-code soundness bridge; [P]
symbolic consequences and finite counting/comparison lemmas; [C]
useful arithmetic glass comparison.** No experiments accompany this
section. All new bounds below are derived symbolically.

### 27.1 Delta can be an extraction parameter without assuming a far input

Fix C=RS[F_q,D,k], n=|D|, and let

```text
e_M(delta) = epsilon_mca(C,delta),
L_2(delta) = max_y |Lambda(C^(interleaved 2),delta,y)|,
A(delta) = e_M(delta)+L_2(delta)/q.
```

For the constrained-code protocol of
[ABF26, Construction 6.2 and Lemmas 6.6--6.8](https://eprint.iacr.org/2026/680),
at every 0<delta<delta_min(C), the knowledge error is bounded by

```text
epsilon_KS(delta,t) <= A(delta)+(1-delta)^t.                 (27.1)
```

This bounds acceptance accompanied by failure to extract a valid
delta-close witness. Far answers are detected by the queries. Close
answers are handled by MCA, erasure decoding, and the linear-constraint
test; the list size pays for the possible extracted candidates. Thus
delta is chosen in the analysis and no initial-distance promise is
imposed. The protocol uses ideal oracles and fresh uniform randomness.

**[D] Scope clarification of §25.** The one-error attack concerns exact
code-membership rejection. A one-error word can have a valid nearby
extracted witness, so its acceptance need not be a knowledge-soundness
failure. The 45382-query lower bound in §25 is not a lower bound on
STARK knowledge soundness. The full application must prove that the
extracted object satisfies the claimed computation constraints.

Equation (27.1) is an established theorem for that protocol. It is not
automatically a theorem for every FRI implementation: a concrete STARK
must supply its state/extractor correspondence and composition proof.

### 27.2 Query count and security budget are explicit functions

Let U_M(delta)>=e_M(delta) and U_L(delta)>=L_2(delta) be certified
upper bounds, and write

```text
A_bar(delta) = U_M(delta)+U_L(delta)/q,
epsilon_target = 2^(-lambda).
```

Whenever A_bar(delta)<epsilon_target, a sufficient query count for
this block is

```text
t >= ceil( log2(1/(epsilon_target-A_bar(delta)))
           / [-log2(1-delta)] ).                          (27.2)
```

The actual certificate is the minimum of (27.2) over admissible delta.
If the algebraic bound exhausts the target budget, this bound cannot
certify any finite t at that radius. A better query count does not
improve the code's e_M; it reduces only the query contribution.

For R reductions whose extraction proof composes these conditional
errors, a generic union bound is

```text
epsilon_IOP <= epsilon_outer
               + sum_(i=1)^R [e_(M,i)(delta_i)
                              +L_i(delta_i)/q_i
                              +(1-delta_i)^(t_i)].         (27.3)
```

Here epsilon_outer is an established error bound for the other algebraic
reductions, not an assumed zero. The query term is valid when each
block has the required conditional query experiment. For shared query
paths, that step must be justified by their joint verifier semantics;
no independence between rounds is inferred from (27.3).

If epsilon_outer=0 and a common query count is used, the transparent
allocation of 2^(-lambda)/(3R) to each displayed summand is obtained by
setting lambda_eff=lambda+log2(3R) and requiring

```text
e_(M,i)(delta_i) <= 2^(-lambda_eff),
L_i(delta_i)/q_i <= 2^(-lambda_eff),
t >= max_i ceil(lambda_eff/[-log2(1-delta_i)]).             (27.4)
```

A nonzero outer budget changes the allocation accordingly. To reach a
noninteractive committed STARK, apply the actual proven compilation
bound, schematically epsilon_argument<=Reduction(epsilon_IOP,Q_H,...).
One must not assume this reduction is the identity or an additive
constant: Fiat--Shamir/grinding and commitment losses are separate
cryptographic obligations.

### 27.3 Exactly how the two prize thresholds control the protocol

For fixed C and fixed interleaving 2, define the boundary functions
(with the finite-grid endpoint convention):

```text
delta_M^*(lambda) = sup{delta: e_M(delta)<=2^(-lambda)},
delta_L^*(lambda) = sup{delta: L_2(delta)/q<=2^(-lambda)},
delta_alg^*(lambda) = sup{delta: A(delta)<=2^(-lambda)}.
```

The first two are the relevant prize frontiers. Assume their admissible
sets are nonempty; for a proper linear code, a target smaller than 1/q
is already impossible for MCA. By nonnegativity and splitting the
budget in half,

```text
min(delta_M^*(lambda+1),delta_L^*(lambda+1))
 <= delta_alg^*(lambda)
 <= min(delta_M^*(lambda),delta_L^*(lambda)).              (27.5)
```

Interpret (27.5) as a boundary statement; use admissible radii rather
than assuming a supremum is attained. For a protocol, a radius below
both frontiers at lambda_eff in (27.4), and below delta_min(C), is
usable. The code's delta_M^*(128) alone can spend the whole 128-bit
budget on MCA, leaving no room for list errors, queries, or other rounds.

Thus increasing a certified prize frontier can reduce query count,
but the two quantities are not identical. A direct protocol comparison
can also outperform the sum A by accounting for overlaps of its bad
events; a sufficient code-level threshold need not be the exact
protocol failure threshold.

### 27.4 The finite entropy quantities a glass comparison must bound

Write b_F=log2(q), and let

```text
N_M(delta) = q e_M(delta)
          = max_L #{gamma: Z_(L,delta)(gamma)>0},
S_M(delta) = log2 N_M(delta),
S_L(delta) = log2 L_2(delta),
Theta(delta) = log2(2^(S_M(delta))+2^(S_L(delta))).
```

Then A(delta)=2^(Theta(delta)-b_F). The combined algebraic budget
is exactly a constraint on Theta, not on a count of certificate
representations. For example A(delta)<=2^(-lambda-1) is equivalent to

```text
Theta(delta) <= b_F-lambda-1.                            (27.6)
```

For any theta>0 define the finite replica functional

```text
Phi_theta(delta)
 = max_L log2 sum_gamma Z_(L,delta)(gamma)^theta.
```

Section 26 proves S_M<=Phi_theta. A useful glass comparison would prove
Phi_theta<=B_theta uniformly over lines, with an explicit finite error.
It would yield e_M<=2^(B_theta-b_F). It need not solve the optimizing
landscape exactly or identify the worst line.

The analogous list observable is a constrained count. With H_y(c)
the integer number of differing coordinates, for beta>=0,

```text
L_2(delta) <= exp(beta n delta)
             max_y sum_(c in C^(interleaved 2)) exp(-beta H_y(c)).
```

Any certified upper bound on this constrained/tilted partition sum
therefore bounds S_L. This canonical relaxation can be loose; retaining
overlap or energy sectors may be essential. A lower variational bound
on a partition sum would have the wrong direction for safety.

### 27.5 One finite spin-system comparison transfers without Gaussian disorder

The following is an elementary finite form of the convex/Hölder
mechanism behind rigorous partition-function upper bounds, such as
[tree/hypertree reweighting](https://people.csail.mit.edu/tommi/papers/WaiJaaWil05_Upper.pdf).

**Lemma [P].** On a finite witness universe W, let E(gamma,w) be a
nonnegative integer energy whose zero set is exactly the valid
noncoherent witnesses. Write E=sum_r alpha_r E_r, where alpha_r>0
and sum_r alpha_r=1. For beta>0, theta>0 put

```text
Z_beta(gamma) = sum_w exp(-beta E(gamma,w)),
Xi_theta(E) = sum_gamma Z_beta(gamma)^theta.
```

Then

```text
Xi_theta(E) <= product_r Xi_theta(E_r)^(alpha_r).          (27.7)
```

**Proof.** Apply Hölder to the witness sum:
Z_beta(gamma)<=product_r Z_(beta,r)(gamma)^(alpha_r).
Raise to theta and apply Hölder again to the challenge sum. End proof.
Since the zero-energy witness count is at most Z_beta,

```text
e_M(delta) <= (1/q) sup_L Xi_theta(E_L)
            <= (1/q) product_r [sup_L Xi_theta(E_(L,r))]^(alpha_r).
```

This is a valid upper certificate for any chosen decomposition.
Hierarchical blocks can retain shared anchors and residual ratios.
Their tractability and quantitative strength must be established;
the inequality does not make a difficult block sum easy. In particular,
the zero set must exclude pair-explained supports. Omitting that
condition changes the target.

**Finite temperature error [P].** Let W=|W| and Z_0 be the exact count
of zero-energy witnesses. For 0<theta<=1,

```text
0 <= (1/q)Xi_theta(E)-(1/q)sum_gamma Z_0(gamma)^theta
   <= W^theta exp(-beta theta).                          (27.8)
```

Indeed Z_0<=Z_beta<=Z_0+W exp(-beta), and
(x+y)^theta<=x^theta+y^theta. To make this relaxation loss at most
2^(-lambda_pen), it suffices that

```text
beta theta >= theta log W + lambda_pen log 2.
```

Sending theta to zero at fixed beta instead gives q occupied soft
fibers and loses the rare-event information. The finite inequality
states the needed joint scaling explicitly.

**Finite replica-order error [P].** Because 1<=Z_0<=W on every occupied
fiber, the exact hard-count functional also satisfies

```text
S_M <= Phi_theta <= S_M+theta log2 W.
```

Thus analytic continuation to zero replica order is unnecessary to
approximate the target to a prescribed bit tolerance. Choose a
multiplicative tolerance eta_bits>0 and an additive tolerance
2^(-lambda_pen), and choose parameters satisfying

```text
0<theta<=1,
theta log2 W <= eta_bits,
beta >= log W + lambda_pen log 2/theta.
```

Combining the two finite inequalities gives

```text
e_M <= (1/q) sup_L Xi_theta(E_L)
    <= 2^(eta_bits) e_M+2^(-lambda_pen).                 (27.8a)
```

For the support-only witness encoding, W<=2^n. For n>=eta_bits,
one valid explicit choice is theta=eta_bits/n and
beta=n log 2 (1+lambda_pen/eta_bits). This is an exact finite
approximation to rare feasibility with controlled error. It still
requires an effective upper comparison to evaluate the partition
functional. Also, theta and beta now depend on n: a fixed-temperature
thermodynamic limit cannot be substituted without uniform error
control in this scaling regime.

**[D] What Guerra/Parisi does not automatically supply.**
[Guerra's bound](https://arxiv.org/abs/cond-mat/0205123) controls a quenched
average in its Gaussian mean-field model. Our target is a rare-feasibility
moment, uniform over arithmetic lines. A transfer through interpolation
requires an appropriate model comparison and a controlled remainder
for that target. Uniformity in physical system size is not uniformity
over adversarial disorder. No such Gaussian comparison is assumed in
(27.7), and none has been proved for this code in this note.

### 27.6 A direct symbolic baseline after removing coherent clusters

Here is a fully finite uniform comparison to improve upon. It reaches
the prize quantities directly and requires no far-input promise.
Let h be the code dimension (h=k here), and set

```text
b_0 = ceil((1-delta)n),
b = max(b_0,h+1).
```

Take 0<=delta<delta_min(C)=1-(h-1)/n, so b_0>=h, and h<n.

**List bound [P].** For any fixed interleaving m,

```text
L_m(delta) <= floor(binom(n,h)/binom(b_0,h)).              (27.9)
```

Each list member matches the center on at least b_0 coordinates,
giving at least binom(b_0,h) interpolation anchors. A fixed h-anchor
determines at most one interleaved polynomial tuple. Counting anchors
proves the bound, including its independence of interleaving m.

**MCA bound [P].**

```text
N_M(delta) <= min(q, binom(n,b),
                 floor((n-h)binom(n,h)/binom(b,h))).      (27.10)
```

**Proof.** For each exceptional gamma choose a non-pair-explained
agreement support S_gamma of size exactly b. This is possible: a
non-pair-explained support has an (h+1)-point non-pair-explained core,
obtained by interpolating both words on h points and adding a failing
point. Extend that core to b points within the original support.

For an h-subset B of S_gamma, interpolate f_1,f_2 on B by p_(1,B),
p_(2,B). Let J_B be the joint agreement set; |J_B|>=h. The polynomial
matching f_1+gamma f_2 on S_gamma must be p_(1,B)+gamma p_(2,B).
Since S_gamma is not pair-explained, it includes a point outside J_B.
Each such point supplies a nonzero residual equation with at most
one root gamma. Thus a fixed B is contained in selected exceptional
supports for at most n-|J_B|<=n-h distinct challenges.

Count (gamma,B) incidences to obtain the third bound in (27.10).
Two different challenges cannot use the same S_gamma, because their
two matching codewords would jointly explain the pair there. This
gives binom(n,b). The field supplies the bound q. End proof.

For b_0>=h+1, combining (27.9)--(27.10) gives the simple sufficient
algebraic estimate

```text
A(delta) <= ((n-h+1)/q) binom(n,h)/binom(b_0,h),           (27.11)
```

with the separate bounds and probability caps used when stronger.
These are elementary baseline bounds, not claims of novelty. They
already condition on a joint interpolating pencil and charge only
its noncoherent extensions. The remaining loss is the number of
different anchors representing these extensions.

At fixed rho=h/n and a=b_0/n>rho, their leading count entropy is

```text
log2[binom(n,h)/binom(b_0,h)]
 = n[H_2(rho)-a H_2(rho/a)]+O(log n).                    (27.12)
```

This exponential baseline is generally too weak at deployed lengths
and fixed field size. An effective overlap hierarchy must improve
the anchor charge, not merely rewrite (27.12) as a free energy.

### 27.7 Where useful bounds should sit, parametrically

**[P] Finite Johnson list benchmark.** Put rho_0=(k-1)/n and a=1-delta.
For a^2>rho_0 the Gram argument of §24, now applied to list-member
agreement supports, gives for every interleaving m

```text
L_m(delta) <= floor((a-rho_0)/(a^2-rho_0)).              (27.13)
```

Different list members share at most k-1 agreeing coordinates:
at least one component of their difference is a nonzero polynomial
of degree <k. This proves the required intersection hypothesis.
The radius benchmark is J=1-sqrt(rho_0), approximately 1-sqrt(rho).

**[D] Quantitative coding benchmarks.** The abstract of
[Dao--Kominers--Thaler, 2026/2056](https://eprint.iacr.org/2026/2056)
reports MCA O_rho(n/(q eta^3)) at agreement sqrt(rho)+eta, in every
characteristic, and O_rho(n^2/(q eta^4)) at agreement a_1(rho)+eta
for an explicit a_1(rho)<sqrt(rho), in sufficiently large
characteristic. These are useful comparison scales. Hidden constants
and the exact characteristic conditions must be supplied before
claiming a concrete certificate. For interleaving 2, the elementary
bound L_2<=L_1^2 can be used when only scalar list bounds are available.

More generally, suppose a certified comparison yields

```text
A(delta) <= C(rho) n^u /(q eta^v),
delta = delta_0(rho)-eta.                               (27.14)
```

Allocating algebraic budget 2^(-lambda_alg) requires

```text
log2 q >= lambda_alg+log2 C(rho)
                         +u log2 n+v log2(1/eta),
eta >= [C(rho)n^u 2^(lambda_alg)/q]^(1/v).              (27.15)
```

This shows why an asymptotic result at every fixed gap from capacity
may still be quantitatively insufficient for a specified field.
The polynomial degree, margin dependence, and finite constants consume
the same entropy budget as the target security bits.

**[C] Expected useful region.** In the large-block, cryptographic-field
regime, the practical goal is a certified radius beyond Johnson and
toward 1-rho, while retaining manageable exponents in (27.14).
There is no justified universal numerical value of delta_M^* depending
only on rho. It depends on field arithmetic, n, and the security budget.
At delta=1-rho the scalar list already has a center x^k with at least
binom(n,k) codewords: x^k-product_(x in T)(X-x), one per k-subset T.
When this exceeds q 2^(-lambda), the list frontier cannot include that
radius. This is not by itself an MCA attack on the same code.

Indeed, there cannot be a universal MCA ceiling at 1-rho for every
finite parameter choice. The (h+1)-support argument in (27.10) also
gives N_M(delta)<=binom(n,k+1) for all delta, using the same minimal
noncoherent core proof when delta>=delta_min(C). If
q>=2^lambda binom(n,k+1), every radius is MCA-admissible and its
frontier is 1. The cryptographic large-block regime is what makes
such a counting bound insufficient; the threshold is not fixed by
the code rate alone.

The query-only benchmark, ignoring margin and budget overheads, is

```text
t near Johnson       ~ 2 lambda_eff/log2(1/rho),
t near capacity      ~   lambda_eff/log2(1/rho).         (27.16)
```

These are limiting cost comparisons obtained from (27.4), not claims
that the endpoint radii are certified. They explain why moving the
usable radius toward capacity can approximately halve the query count.

### 27.8 The relevant entropy scale is log q, not automatically n

Since N_M<=q, if q is subexponential in n then log(N_M)/n tends to
zero even for N_M=q, which would mean complete failure. For a proper
linear code the worst-case MCA error is at least 1/q even at delta=0,
so its large-deviation exponent at speed n also vanishes when
log q=o(n). A thermodynamic zero-complexity statement cannot distinguish
safe from unsafe in this regime.

The useful finite normalization is instead

```text
kappa_M(delta) = log2 N_M(delta)/log2 q,
MCA security bits = (1-kappa_M(delta)) log2 q.            (27.17)
```

The prize budget asks kappa_M<=1-lambda/log2 q. If q=n^beta and a
comparison gives N_M<=C n^u eta^(-v), it becomes precisely (27.15).
A proposed RSB complexity bound log N_M<=n Sigma_trial+r_n must retain
the remainder r_n sufficiently accurately to compare the entire
quantity with log q-lambda log 2. An unspecified o(n) remainder is
too large for this purpose.

### 27.9 What attacks would establish, and the remaining proof obligation

For the batching reduction of ABF26 Construction 6.9, Lemmas 6.12--6.14
give a list-based attack of size at least L_2/(q+2L_2) when L_2<q,
and a lower bound epsilon_CA(C,delta). The paper does not establish a
matching MCA-based protocol attack whenever MCA exceeds CA. Thus a
large MCA upper-bound term does not by itself prove protocol insecurity.

**[C] Closing proof needed.** Construct a tractable overlap/block
comparison for (27.6)--(27.8) with explicit finite constants, uniform
over committed words and with coherent witnesses removed. Combine it
with the actual extractor and causal composition, then apply the
cryptographic compilation theorem. To solve a sharp prize frontier,
also give matching exceptional-challenge or list constructions beyond
the proposed boundary. This is stronger than obtaining a safety
certificate at one radius.

**Status.** Equations (27.1) and the cited attack bounds come from the
established constrained-code analysis. The budget relations, Hölder
comparison, finite-temperature error, and anchor-counting baselines
are proved symbolically above. A quantitatively sufficient arithmetic
RSB comparison and a complete deployed-STARK security theorem remain
open here. No experiments were run for this section.

## 28. Proof scaffold: certificates, dependencies, and the next arithmetic lemma

**2026-10-26. [P] finite certificate and conditional budget implications;
[C] production-strength certificate and semantic instantiations.** This
is a scaffold for the safety proof, not a claim that its open hypotheses
have been discharged. No experiments are part of this section.

### 28.1 The target statement and its dependency graph

Fix the actual code parameters, field/domain, protocol transcript order,
query distribution, public relation R, and compilation model. For every
false public statement x and every adversary in the class covered by the
compilation theorem, the desired conclusion is

```text
Pr[V_argument(x) accepts] <= 2^(-lambda).
```

The interactive proof can allow an unbounded causal prover. The compiled
argument uses exactly the resource and oracle assumptions of its
cryptographic reduction. An initial-distance promise is not among the
target hypotheses; delta_i are extraction radii chosen in the proof.

```mermaid
flowchart TD
  E[Exact noncoherent witness predicate] --> M[Uniform finite MCA mass certificate]
  O[Anchor overlaps and arithmetic residuals] --> M
  L[Uniform list mass certificate] --> B[Code certificate]
  M --> B
  X[Concrete extractor and query semantics] --> K[One-block knowledge error]
  B --> K
  K --> C[Causal composition and outer relation]
  C --> I[Interactive error budget]
  I --> F[Proved commitment and Fiat-Shamir reduction]
  F --> S[False-statement acceptance bound]
```

There are two independent endgames: safety at one chosen parameter tuple,
and a sharp prize boundary. The latter additionally needs attacks above
the proposed delta-star. It is not a prerequisite for the former.

### 28.2 Certificate interfaces with no hidden existence claims

The formal interfaces are in `Proxigap/GlassSafety.lean`.

**Finite mass certificate.** Given a finite event P on a space Omega,
provide a rational weight w with

```text
w(x)>=0,
P(x) implies w(x)>=1,
sum_x w(x)<=B.
```

Then #{x:P(x)}<=B. The mass is over actual challenges or list candidates,
not over duplicated witness representations. The pointwise lower bound
on every occupied challenge is essential.

**Uniform MCA interface.** For every pair f_1,f_2, provide such a
certificate on F_q for the repository's precise MCA exceptional event,
with one common budget B_M. This yields MCAErrorLE(C,delta,B_M/q).
The quantifiers are `for every line, there exists a certificate`; no
random line, typical received word, or average-instance bound suffices.

**Uniform list interface.** For every interleaved received word y,
provide a certificate on candidate codewords with common budget B_L.
The covered event is membership in C^(interleaved 2) AND distance at
most delta from y. This yields the repository's actual listSize bound.

An analytic spin/packing comparison can produce real-valued weights;
the formal rational interface requires upper rounding with its cost
included in B. The analytic comparison itself is not assumed to be
machine checked by this interface.

### 28.3 A concrete anchor cover for the MCA certificate

This supplies the first constructive layer beneath the abstract mass
interface and sharpens the coarse anchor charge of §27.6.
Take C=RS_<k on n distinct points, k<n, and

restrict the radius parameter to 0<=delta<=1 (so k+1<=b<=n).
This is the domain of the parameter, not a promise about the adversary's
received word. Set

```text
b = max(k+1, ceil((1-delta)n)).
```

For a fixed line (f_1,f_2) and each k-subset B, interpolate f_1,f_2
on B by p_(1,B),p_(2,B). Define

```text
J_B = {x: f_1(x)=p_(1,B)(x) and f_2(x)=p_(2,B)(x)},
j_B = |J_B|,
r_B(gamma)
 = #{x outside J_B:
       (f_1-p_(1,B))(x)+gamma(f_2-p_(2,B))(x)=0},
tau_B = max(1,b-j_B),
I(B,gamma) = [r_B(gamma)>=tau_B],
T_B = #{gamma:I(B,gamma)}.
```

In the definition of tau_B, b-j_B is an integer difference, followed
by the maximum with 1. A point outside J_B contributes to at most one
root fiber, so sum_gamma r_B(gamma)<=n-j_B.

**Anchor-fiber bound [P].**

```text
T_B <= floor((n-j_B)/max(1,b-j_B)) <= n-b+1.             (28.1)
```

For j_B>=b the first bound is at most n-b. For j_B<b, put d=b-j_B>=1;
then (n-j_B)/d=1+(n-b)/d<=n-b+1. This proves the second inequality.

**Exact incidence meaning [P].** I(B,gamma) holds exactly when there
is a non-pair-explained b-point support containing B on which the folded
word agrees with a codeword. In one direction, that codeword must be
p_(1,B)+gamma p_(2,B), and the support needs both enough matching points
and at least one point outside J_B. Conversely, J_B together with the
matching residual points contains such a support; choose B, one
residual point, and enough further matching points to reach b.

Consequently every exceptional gamma has at least binom(b,k) incident
anchors. The symmetric weight

```text
w_L(gamma) = (1/binom(b,k)) sum_B I(B,gamma)
```

is a valid pointwise majorant of the exceptional-event indicator. Its
total is exactly (sum_B T_B)/binom(b,k), giving

```text
N_M(delta)
 <= (1/binom(b,k)) sum_B floor((n-j_B)/max(1,b-j_B))
 <= (n-b+1) binom(n,k)/binom(b,k).                       (28.2)
```

Take integer floors and the other upper bounds of §27.6 when stronger.
This replaces the factor n-k there by n-b+1; it also gives the correct
one-challenge upper bound at delta=0. The exponential binomial cost
remains, so this improvement is not a large-domain prize solution.

### 28.4 The next proof obligation is a weighted cover, not a slogan about RSB

More generally, choose nonnegative rational charges u_B so that every
non-pair-explained b-support S obeys

```text
sum_(B subset S, |B|=k) u_B >= 1.                        (28.3)
```

Then w_L(gamma)=sum_B u_B I(B,gamma) covers every exceptional challenge,
and its total mass is sum_B u_B T_B. Thus a sufficient arithmetic
certificate for a prescribed B_M is

```text
for every line L, there exist charges u_B>=0 satisfying (28.3),
with sum_B u_B T_B <= B_M.                              (28.4)
```

The uniform choice u_B=1/binom(b,k) proves (28.2). A useful hierarchical
trial must improve the charge by retaining which anchors share joint
interpolants and which residual equations name the same gamma. Bounds
on j_B alone may lose these dependencies. An LP/SDP, cavity, or
tree-reweighted construction is acceptable only after proving its
coverage and mass inequalities.

The generic fractional-cover-to-mass implication is formalized as
`MassCertificate.ofCover`. The RS interpolation/incidence construction
and the sharpened bound (28.1)--(28.2) are proved on paper here and
remain to be connected to that formal interface. A quantitative
improvement sufficient for the intended field budget is still open.

### 28.5 The conditional theorem to close

For every block i, supply a code certificate at radius delta_i, giving
budgets B_(M,i), B_(L,i), and a concrete extraction bridge. Then

```text
epsilon_i <= (B_(M,i)+B_(L,i))/q_i + (1-delta_i)^(t_i).
```

Supply the causal composition and the outer relation proof to obtain

```text
epsilon_interactive <= epsilon_outer
  + sum_i [(B_(M,i)+B_(L,i))/q_i + (1-delta_i)^(t_i)]
  <= epsilon_IOP.
```

Finally supply a monotone compilation bound R_comp with

```text
epsilon_argument <= R_comp(epsilon_interactive),
R_comp(epsilon_IOP) <= 2^(-lambda).
```

This is the complete conditional implication. A false public statement
has no valid extracted witness, so acceptance necessarily falls into
the extractor-failure event controlled by these bounds.

The Lean structures `ExtractionBridge` and `CausalComposition` require
proofs of these semantic bounds as fields. Their existence is not
asserted. In particular, naming an arbitrary rational function
`knowledgeError` does not establish that it measures a real protocol.

### 28.6 Proof ledger and completion gates

| obligation | available result | remaining work |
|---|---|---|
| finite cover implies occupied-count bound | `MassCertificate.ofCover`, `MassCertificate.card_le` | instantiate coverage and total mass for arithmetic anchors |
| connect MCA certificate to code definition | `mcaErrorLE_of_certificates` | construct a useful uniform `MCACertificates` value |
| connect list certificate to code definition | `listSize_le_of_certificates` | construct `ListCertificates` at the selected radius |
| one-block extraction | ABF26 on paper; formal `ExtractionBridge` interface | instantiate with actual acceptance/extraction semantics and its radius conditions |
| add the query and algebraic budgets | `block_safe_of_certificates` | supply the inequalities for variable n,k,q,delta,t |
| causal composition | `composed_safe` conditional implication | prove `CausalComposition` for the actual transcript, including shared-query semantics |
| commitment / Fiat--Shamir compilation | `compiled_safe` conditional implication | provide the real reduction and its resource assumptions |
| sharp delta-star | admissibility from the MCA/list interfaces | matching attacks beyond a proposed frontier and endpoint handling |

**[P] Formal scope.** The Lean module checks only the finite counting
and conditional implications just listed, using existing code predicates.
It introduces no new axiom or proof placeholder. It does not produce a
useful near-capacity certificate, an extractor, a composition theorem,
or a cryptographic reduction by declaration.

**[C] Immediate next lemma.** Prove a uniform improvement of (28.4)
from the residual-ratio compatibility equations, retaining enough joint
anchor data to lower the total charge. Keep the symmetric bound (28.2)
as the proved fallback. Only after that certificate meets the field
entropy budget does it certify a new radius or reduce the required
query count through §27.

**Status.** The scaffold makes the theorem dependencies and open inputs
explicit. Formal implication checks are proof checks, not experiments.
No full-STARK safety theorem or prize resolution is claimed.

## 29. Closing equations: exact elimination, rigidity, and the entropy cost of a cover

**2026-10-26. [P] the algebraic identities and conditional bounds proved
below; [D] the explicitly identified literature input; [C] an effective
uniform certificate in the general parameter regime.** Symbolic work
only. These are paper proofs, not additional Lean-checked theorems.

### 29.1 Eliminate the witnesses before estimating their entropy

Fix a field F_q, distinct evaluation points a_1,...,a_n, 1<=k<n,
0<=delta<=1, and a line L=(f_1,f_2). Put

```text
b = max(k+1, ceil((1-delta)n)),
E_L = {z: the MCA exceptional event holds},
M_L = |E_L|.
```

Every exceptional support contains an exceptional b-subset. To see this,
choose k of its points, interpolate both coefficient words there, and
retain a point where that pair of interpolants fails; add points until
there are b. This also explains why supports of size at most k cannot
witness MCA failure.

For each b-subset S let V_S be its b-by-k Vandermonde evaluation matrix.
Choose a full-row-rank parity-check matrix H_S with kernel im(V_S), and set

```text
A_S = H_S f_1|S,       B_S = H_S f_2|S.
```

**Exact support elimination [P].** S witnesses an exceptional z precisely if

```text
A_S + z B_S = 0,       (A_S,B_S) != (0,0).              (29.1)
```

The first condition is agreement with a degree-below-k polynomial; the
excluded zero pair is exactly joint explanation of S. Consequently a
fixed S contributes either no challenge or exactly one. A contributing
S has B_S!=0 and A_S a scalar multiple of B_S. This is a rank-one
condition, not an assumption of independent support events.

Define the monic polynomial g_S(Z) as follows: use 1 when A_S=B_S=0;
otherwise take the monic gcd of the coordinates of A_S+Z B_S.
It is either 1 or Z-z_S. Therefore

```text
G_L(Z) = lcm_(|S|=b) g_S(Z),
G_L divides Z^q-Z,
M_L = deg G_L.                                          (29.2)
```

All roots are in F_q and the lcm removes repeated witnesses for the
same root. Formula (29.2) is an exact finite-field expression for the
occupied-state count. Replacing lcm by product throws away precisely
the overlap information we need. The uniform arithmetic closing target is

```text
sup_L deg G_L <= B_M(n,k,q,delta).                       (29.3)
```

This target by itself is equivalent to the original counting question,
not its solution. Its value is that it identifies the algebra that a
replica, packing, or elimination argument must preserve.

### 29.2 The exact dual of the proposed anchor method

Use I(B,z) and T_B from §28.3. Incidence occurs only at exceptional z.
The least expensive challenge-cover certificate restricted to these
anchor weights is the finite linear program

```text
P_L = min_(u_B>=0) sum_B T_B u_B
      subject to sum_B I(B,z)u_B >= 1 for every z in E_L.

    = max_(v_z>=0) sum_(z in E_L) v_z
      subject to sum_(z in E_L) I(B,z)v_z <= T_B for every B.
                                                               (29.4)
```

**[P]** The equality is finite LP duality: the primal is feasible by the
symmetric weights of §28, has nonnegative objective, and all sets are
finite. If E_L is empty both optima are zero. The dual choice v_z=1 is
feasible, since T_B is exactly the number of incident challenges. Thus

```text
M_L <= P_L <= P_L^(support),                             (29.5)
```

where the last quantity minimizes under the stronger support-by-support
conditions (28.3). A small primal certificate is sufficient. A large
dual value only obstructs this restricted certificate family; it is
not automatically an attack or a lower bound on M_L of the same size.

The distinction matters: in an abstract incidence system with vertices
{a,b,c} and anchor sets {a,b},{b,c}, the true occupied count is 3 but
the minimum cost is 4. The endpoint constraints force both weights to
be at least 1. This is an illustration of relaxation loss, not a claim
that this particular system comes from RS interpolation.

Thus closing (29.3) need not require closing the specific LP (28.4).
One should retain the option of richer certificates rather than treating
failure of anchor weights as failure of the entropy-budget approach.

### 29.3 A complete rigidity calculation in the high-agreement regime

Select one b-support S_z and witnessing polynomial p_z for each z in E_L.
For three distinct challenges x,y,z define

```text
Q_xyz(X) = (y-z)p_x(X) + (z-x)p_y(X) + (x-y)p_z(X).
```

The coefficients of f_1 and f_2 cancel on S_x intersect S_y intersect S_z.
Since deg Q_xyz<k, we have the deterministic implication

```text
|S_x intersect S_y intersect S_z| >= k  ==>  Q_xyz=0.    (29.6)
```

If 3b-2n>=k, every triple satisfies this condition. When M_L>=2, fix
two selected challenges; (29.6) forces all selected polynomials onto
one affine polynomial pencil

```text
p_z = P_1 + z P_2,       deg P_1,deg P_2<k.
```

For M_L=2 this representation follows directly by interpolation in z.
Let J be the joint agreement set of (P_1,P_2) with (f_1,f_2), j=|J|.
Outside J, each coordinate agrees with this pencil at at most one z.
Every selected S_z has at least max(1,b-j) points outside J: the b-j
bound is its size, and the 1 is its noncoherence. Hence

```text
M_L max(1,b-j) <= n-j,
M_L <= floor((n-j)/max(1,b-j)) <= n-b+1.                 (29.7)
```

The cases M_L<=1 satisfy the last bound directly. We have therefore
proved, for every field and every evaluation set,

```text
3b-2n>=k  ==>  epsilon_MCA(C,delta) <= (n-b+1)/q.        (29.8)
```

This is a proof of a restricted regime, not the desired near-capacity
theorem or a novelty claim. It recovers an elementary one-third-distance
rigidity mechanism; stronger proximity-gap results are known. Compare
the discussion of this regime in
[Improved Proximity Gaps for Reed–Solomon Codes, §1.4](https://www.math.toronto.edu/swastik/rs-proximity-gaps-2025.pdf).

The calculation pinpoints the failure beyond that regime: a large
number of individually consistent supports need not have a k-point
triple intersection. One cannot extend (29.8) by assuming those overlaps.

### 29.4 The coupled rank equations beyond triple-overlap rigidity

The loss of a large triple intersection does not remove all constraints.
Write p_z(X)=sum_(j=0)^(k-1) c_(z,j) X^j. At coordinate a_i let

```text
U_i = {z: i in S_z},       d_i=|U_i|.
```

If d_i>=2, select two challenges x_i,y_i in U_i. For every other z in U_i,
the coefficients obey

```text
sum_j a_i^j [ (y_i-z)c_(x_i,j)
             +(z-x_i)c_(y_i,j)
             +(x_i-y_i)c_(z,j) ] = 0.                  (29.9)
```

Let R(S,z,a) be the matrix of these equations, with kM_L columns. It
always annihilates the 2k-dimensional pencil subspace

```text
c_(z,j) = u_j + z v_j,       M_L>=2.
```

**Rank criterion [P].** If rank R=k(M_L-2), then its kernel is exactly
that subspace, so (29.7) follows without a triple-overlap hypothesis.
This is rank-nullity plus the already proved residual-fiber argument.

There are sum_i (d_i-2)_+ rows. Since sum_i d_i=M_L b,

```text
number of rows >= M_L b-2n,
M_L(b-k)>=2(n-k) ==> M_L b-2n>=k(M_L-2).                (29.10)
```

For b=k+eta*n the latter condition is M_L>=2(1-k/n)/eta.
This is only a count of available constraints, NOT a lower bound on
their rank. Rows may have algebraic dependencies, the challenges and
evaluation points are prescribed, and several polynomial pencils can
coexist. No generic-rank or random-matrix substitution is valid here.

The remaining rank question is therefore structural: describe the
low-rank configurations, or cover their actual polynomial witnesses
by families of controlled complexity. A universal full-rank assertion
would be stronger than needed and is not asserted. This is the precise
place where a hierarchy of correlated states could help: it must
control the exceptional rank-deficient families, not just count rows.

### 29.5 A geometric certificate can replace the anchor LP

Here is a direct linear-algebra fact specific to lines. In affine space
with coordinates (Z,c_0,...,c_(k-1)) define the n hyperplanes

```text
h_i(Z,c) = sum_j c_j a_i^j - f_1(i) - Z f_2(i) = 0.
```

**Isolation identity [P].** For an exceptional support S and its
challenge z, the intersection of its hyperplanes over the algebraic
closure is the single point (z,coeff(p_z)). Indeed, any k equations
give c=u+Zv by Vandermonde inversion. The remaining equations are
the affine equations (29.1). At least one is nonzero, and their common
root is z. For a coherent support, in contrast, their intersection is
an entire pencil. This distinction is exact, including at finite field
size and without a distance promise on the received word.

Suppose the witness points outside an exceptional challenge set of size
E lie in varieties of dimension at most s and total cumulative degree D.
Successively cutting by support hyperplanes reduces dimension until an
isolated point is reached. There are at most n^j ordered choices of j
cuts; proper hyperplane sections do not increase cumulative degree.
This gives the conditional certificate

```text
N_s(n) := sum_(j=0)^s n^j,
M_L <= E + D N_s(n).                                    (29.11)
```

The uniform cover is the substantive input. Without one, the ambient
space merely gives s=k+1 and an exponentially expensive bound.

**[D] Literature input, not a new proof here.**
[Jeronimo, TR26-169](https://eccc.weizmann.ac.il/report/2026/169/download)
claims a prime-field fixed-slack capacity theorem (Theorems 1.1–1.2).
Its Theorem 5.5 supplies a bounded-dimensional cover from a primitive
differential interpolant, under degree and characteristic restrictions;
§§6–7 use support cuts. This is a directly relevant claimed closing
result, not a spin-glass theorem. Its constants and geometric proof
have not been fully audited or formalized here. It cannot be silently
applied to all extension-field parameters. The derivation below keeps
the cover bounds explicit.

### 29.6 Close the entropy budget with finite cover parameters

Assume uniform MCA covers with parameters (E_M,D_M,s_M), and uniform
scalar-list covers with parameters (D_L,s_L). For a fixed received word,
k agreement equations isolate its candidate polynomial. The same
support-cut count gives a scalar list bound D_L N_(s_L)(n). Every
two-interleaved candidate supplies one candidate in each scalar list,
so the product bound yields the sufficient certificates

```text
B_M = min(q, E_M + D_M N_(s_M)(n)),
B_L = [D_L N_(s_L)(n)]^2,
A_bar(delta) = (B_M+B_L)/q.                             (29.12)
```

These bounds are uniform over words/lines; s,D,E may depend on the
actual n,k,q,delta and characteristic. The square may be wasteful but
does not assume independent list components. All such dependencies
must be supplied by the cover theorem, not fitted from experiments.

The scalar-list isolation step requires ceil((1-delta)n)>=k. Impose
this radius condition here; it holds in the extraction regime
delta<1-(k-1)/n. Unlike the MCA event, an arbitrary scalar list cannot
be reduced to supports of size max(k+1,ceil((1-delta)n)).

For a chosen per-block target epsilon and 0<delta<1, the closing
inequality and its exact sufficient query allocation are

```text
A_bar(delta) + (1-delta)^t <= epsilon,

t >= ceil( ln(1/(epsilon-A_bar(delta))) / [-ln(1-delta)] ),
                       provided A_bar(delta)<epsilon.   (29.13)
```

At delta=0 the query term is 1, so it does not certify a target below 1;
endpoint handling is separate. The extraction bridge also requires its
own radius conditions, as in §27. For many blocks use §28.5, retaining
the outer error and the actual compilation reduction.

In bits, the algebraic certificate is exactly

```text
Theta_bar(delta) = log2(B_M+B_L),
lambda_alg_cert(delta) = log2(q)-Theta_bar(delta).       (29.14)
```

When n>=2, N_s(n)<2n^s. Thus bounded s and polynomial D turn the
entropy cost into O(log n), with its constants retained. Bounded
dimension alone is insufficient if degree or exceptional-fiber count
is exponential. This is a mathematical version of separating the
number/complexity of families from their internal configurations.

To display the capacity-slack dependence without assuming its value,
write delta=1-k/n-eta and suppose a proved cover gives

```text
E_M + D_M N_(s_M)(n) <= C_M(eta) n^(a_M(eta)),
D_L N_(s_L)(n)       <= C_L(eta) n^(a_L(eta)).
```

Then the finite closing condition is

```text
log2 q >= lambda_alg
 + log2[ C_M(eta)n^(a_M(eta))
         + C_L(eta)^2 n^(2a_L(eta)) ].                  (29.15)
```

No claim that eta may tend to zero uniformly follows from a fixed-slack
theorem. Unknown effective constants are still missing inputs for a
concrete security-bit claim.

### 29.7 What this proves about delta-star, and what remains

With the repository's MCA event, and using the supremal frontier
convention of §27 on 0<=delta<=1 when the admissible set is nonempty,

```text
delta_M^*(C,lambda)
 = sup {delta: sup_L deg G_L(delta) <= q*2^(-lambda)}.   (29.16)
```

Any uniform (29.11) meeting that budget certifies an admissible radius
and hence a lower bound on this frontier. The protocol's combined
algebraic frontier must also pay B_L, using (29.12)--(29.15). Neither
frontier is the distance of a particular adversarial word. Matching
attacks are needed to identify an exact boundary rather than a lower
bound. The degree expression is a staircase at finite n; do not assume
a smooth thermodynamic transition or claim endpoint attainment from
a supremum alone.

This supremal convention is not by itself the repository's stronger
`GrandMCAChallengeAnswerFor` predicate: that predicate additionally
requires the proposed endpoint itself to be admissible. If the
admissible set is empty, report that fact rather than assigning a
certified radius by convention.

**The closing tasks are now equations rather than analogies:** establish
a uniform cover/rigidity bound with explicit characteristic and slack
dependence; insert its E,D,s in (29.12); verify (29.13) and the protocol
reductions. A spin-glass comparison would be useful if it proves this
finite uniform complexity bound or bounds (29.2) directly. Parisi's
Gaussian free-energy formula does not supply those arithmetic
inequalities without an additional comparison theorem.

**Status.** Exact elimination, the LP dual, high-agreement rigidity,
and the conditional closing equations have paper proofs here. The
general uniform cover, effective near-capacity constants, and concrete
STARK semantic reductions are not proved by this section. No
experiments, new Lean claims, prize banking, or deployment are involved.

## 30. A global proof target without decomposing witnesses into families

**2026-10-26. [P] exact finite variational identities and equivalent
certificate targets; [C] the quantitative uniform inequality.** This
replaces family decomposition as the preferred proof architecture, not
the valid conditional results of §29. No experiments are used.

### 30.1 Count occupied challenges globally

Keep the parameters and syndrome predicate of §29.1. Let

```text
Omega_L = {(z,S): |S|=b, A_S+zB_S=0, (A_S,B_S)!=(0,0)},
Z_L(z) = #{S:(z,S) in Omega_L},
W = binom(n,b),
M_L = #{z:Z_L(z)>0}.
```

The support S is a certificate of agreement, not a physical state or a
family label. For theta>0 define the global partition functional

```text
F_L(theta) = sum_z Z_L(z)^theta,       0^theta=0.
```

**[P]** Since every nonzero Z_L(z) is an integer between 1 and W,

```text
M_L <= F_L(theta) <= W^theta M_L,
lim_(theta down to 0) F_L(theta) = M_L.                 (30.1)
```

There is no replica continuation assumption in this finite identity.
For any allowed overcount eta_bits>0, choose theta>0 with
theta*log2(W)<=eta_bits. Then F_L approximates the true occupied count
within a factor 2^eta_bits, simultaneously for every line. If W=1,
the equality F_L(theta)=M_L already holds for all positive theta.
No family discovery or classification enters this formulation.

### 30.2 The exact entropy variational principle

Use natural logarithms. For a nonempty Omega_L, let pi range over all
probability distributions supported on Omega_L. Its challenge marginal
is pi_Z and its conditional support entropy is H_pi(S|Z). Then

```text
log F_L(theta)
 = max_pi [ H_pi(Z) + theta H_pi(S|Z) ]                 (30.2)
 = max_pi [ H_pi(Z,S) - (1-theta)H_pi(S|Z) ].
```

**Proof [P].** Fix the challenge marginal p. Conditional entropy is
maximized by the uniform distribution on the Z_L(z) valid supports,
giving sum_z p(z)log Z_L(z). Maximizing
H(p)+theta sum_z p(z)log Z_L(z) gives log F_L(theta): explicitly, put
r(z)=Z_L(z)^theta/F_L(theta), and the objective is
log F_L(theta)-KL(p||r). Nonnegativity of relative entropy proves the
claim and identifies the maximizing marginal. The second equality is
the entropy chain rule. Empty Omega_L contributes M_L=F_L=0 and is
handled separately, without taking log 0 as a finite number.

At theta=0 the exact target is simply

```text
log M_L = max_(pi supported on Omega_L) H_pi(Z).         (30.3)
```

This is the distinction the proof must retain: counting witness
entropy H(Z,S) alone pays for duplicate witnesses; subtracting
H(S|Z) leaves the entropy of distinct challenges. Nothing requires
assigning those witnesses to clusters or basins.

### 30.3 The global closing inequality

For a proposed positive budget B_M, the sufficient analytic theorem is

```text
for every line L and every pi supported on Omega_L,
H_pi(Z) + theta H_pi(S|Z) <= log B_M.                   (30.4)
```

Equations (30.1)--(30.2) then give M_L<=B_M uniformly. At theta=0,
(30.4) is exactly equivalent to the desired MCA counting bound.
At positive theta it is a stronger, regularized target whose excess
over log M_L is at most theta log W. This is a precise finite error
budget, not a claim that optimizing the functional is easy.

A valid global relaxation may replace the feasible distributions by
a larger set, provided it retains enough of the syndrome compatibility
constraints to prove (30.4). All replicas must share the SAME line L.
Allowing each replica its own line destroys the relevant coupling;
averaging over L does not control the required maximum over L.

The arithmetic interactions are explicit. For integer r>=1,

```text
F_L(r) = sum_(S_1,...,S_r)
          #{z: A_(S_j)+z B_(S_j)=0,
               (A_(S_j),B_(S_j))!=(0,0) for all j}.     (30.5)
```

In a contributing tuple every B_(S_j) is nonzero. If u_j indexes a
nonzero coordinate of B_(S_j), all root ratios coincide:

```text
A_(S_i,u_i) B_(S_j,u_j)
 - A_(S_j,u_j) B_(S_i,u_i) = 0.                         (30.6)
```

These equations, together with each support's internal compatibility,
are the global overlap constraints. Using them in a variational bound
does not require a partition into families or an ultrametric ansatz.
Integer-replica identities alone do not determine or bound the
small-positive-theta functional with the needed accuracy.

The elementary concavity bound, for 0<theta<1,

```text
F_L(theta) <= q^(1-theta) F_L(1)^theta,                 (30.7)
```

illustrates the obstruction: its right side approaches q as theta
approaches zero whenever F_L(1)>0. A first-moment witness bound alone
therefore does not recover a small occupied-challenge count. The
closing proof must use compatibility, not just total witness mass.

### 30.4 An equivalent global algebraic certificate

There is also a non-entropic route that avoids family decomposition.
For every noncoherent b-support S, let

```text
I_S = (coordinates of A_S+Z B_S) in F_q[Z].
```

Inconsistent supports give the unit ideal. Coherent supports must be
omitted: their zero ideal would impose an unrelated condition. Since
F_q[Z] is a principal ideal domain, §29.1 gives

```text
intersection_(S noncoherent) I_S = (G_L).               (30.8)
```

The empty intersection is the whole ring and G_L=1. Thus an exact
alternative closing certificate is a NONZERO polynomial P_L with

```text
P_L in intersection_S I_S,       deg P_L<=B_M.          (30.9)
```

Such a polynomial vanishes at every exceptional challenge, proving
M_L<=deg P_L<=B_M. Conversely G_L itself has the least possible degree
of a nonzero polynomial in that ideal. This is an equivalent target,
not a construction of a small-degree P_L. A useful proof would construct
or bound it globally without multiplying all support factors.

### 30.5 Consequence for safety and the prize

The proposed research target is now (30.4), or alternatively (30.9),
uniformly in adversarial lines and parametrically in n,k,q,delta.
The list budget B_L remains a separate obligation. Once both budgets
are proved, the existing extraction bridge requires

```text
(B_M+B_L)/q + (1-delta)^t <= epsilon_block,             (30.10)
```

followed by causal composition and the actual cryptographic reduction.
For the MCA prize, B_M<=q*2^(-lambda) certifies the chosen radius;
sharpness still requires a matching obstruction above the boundary.

The glass-inspired question can therefore be asked directly: how much
challenge entropy can ANY distribution satisfying these frustrated
arithmetic constraints carry? A hierarchy may be a tool for bounding
that global functional; it is not an assumption that the configurations
have already been decomposed into families. The unresolved work is an
effective upper bound on this worst-case functional, with no typical-
instance substitution or assumed independence.

## 31. What an ultrametric assumption would and would not close

**2026-10-26. [P] finite-tree entropy identities and conditional bounds;
[C] applicability of an arithmetic ultrametric hierarchy and its
quantitative bounds.** Ultrametricity is not assumed for the actual
STARK witness space in the results of §§29–30.

### 31.1 Ultrametricity alone has no entropy budget

For any number m of challenge labels, the metric d(x,y)=1 for x!=y
and d(x,x)=0 is ultrametric. Give each label one witness. Then

```text
M=m,       F(theta)=m,       max_pi H_pi(challenge)=log m.
```

The tree has one root and m leaves. Ultrametricity does not bound m;
even m=q is compatible with this metric property. This is a counterexample
to deriving a small count from ultrametricity alone, not a construction
of an RS attack. If the proposed ultrametric is a specific function of
arithmetic overlaps, that relation must be stated and used. An arbitrary
ultrametric relabeling carries no new arithmetic information.

### 31.2 If the hierarchy respects challenges, the variational problem recurses exactly

Suppose a finite rooted tree has one leaf for each occupied challenge z.
Put the terminal weight a_z=Z_L(z)^theta, and recursively define

```text
A_z=a_z,
A_v=sum_(u child of v) A_u,
V_v=log A_v.
```

Then A_root=F_L(theta). Equivalently,

```text
V_v = log sum_(u child of v) exp(V_u)
    = max_(p on children) [ H(p)+sum_u p(u)V_u ],
V_z = theta log Z_L(z).                                (31.1)
```

The equality follows from the same relative-entropy identity as (30.2).
It is valid for any finite tree; ultrametricity supplies a possible
nested representation, not a numerical estimate for V_root.

For a distribution p on the challenge leaves, let p(v) be its mass
below node v, and p(.|v) its child probabilities. The chain rule gives

```text
H_p(Z) = sum_(v internal) p(v) H(p(.|v)),

log F_L(theta)
 = max_p [ sum_(v internal) p(v)H(p(.|v))
           + theta sum_z p(z)log Z_L(z) ].              (31.2)
```

Zero-mass nodes contribute zero. This displays exactly the branching
entropy and the witness-multiplicity cost left to control.

If the hypothesized ultrametric instead lives on individual witnesses,
one challenge may occur in several branches. Then ordinary leaf entropy
counts witnesses, and (31.1) cannot be applied to those leaves unchanged.
One must retain the challenge labels and the conditional-entropy
subtraction in (30.2), or prove that the hierarchy respects challenge
fibers. That compatibility is an additional condition.

### 31.3 Quantitative assumptions that would suffice

For a depth-h challenge tree, suppose every node at level j has at most
K_j children, and Z_L(z)<=W for every leaf. Padding shorter paths with
single-child nodes does not change entropy. Then (31.2) proves

```text
log F_L(theta) <= sum_(j=0)^(h-1) log K_j + theta log W,
M_L <= F_L(theta) <= W^theta product_j K_j.             (31.3)
```

Consequently a sufficient MCA budget condition is

```text
sum_j log2 K_j + theta log2 W <= log2 q - lambda.        (31.4)
```

The K_j bounds and their uniformity over adversarial lines are the
substantive extra hypotheses. A single level may have K_j=q, in which
case ultrametricity yields no positive security exponent.

A more flexible version uses node potentials U_v satisfying

```text
U_z >= theta log Z_L(z),
sum_(u child of v) exp(U_u-U_v) <= 1.                   (31.5)
```

Induction in (31.1) proves V_v<=U_v. Therefore

```text
U_root <= log q - lambda log 2
   ==> epsilon_MCA <= 2^(-lambda).                     (31.6)
```

This admits unequal branches and conditional arithmetic constraints.
But setting U_v=V_v merely rewrites the unknown partition function.
A closing proof must construct computable upper potentials from the
RS compatibility equations, uniformly over all lines.

### 31.4 Conditional conclusion

Ultrametricity plus proved branching/potential bounds can imply the
global entropy inequality. Ultrametricity alone cannot. Even exact
ultrametricity would not determine overlap probabilities, multiplicities,
or their relation to n,k,q,delta. A purported Parisi-type evaluation
would need those quantitative data and a justified comparison with
the arithmetic model.

For STARK safety, the resulting MCA budget must still be combined with
the list, query, composition, and compilation bounds. For the prize,
it certifies an admissible radius only when the assumptions hold for
every adversarial line of the specified code; matching attacks remain
necessary for sharpness. This section introduces no ultrametric
assumption into an unconditional safety claim.

## 32. A usable physics mechanism: deterministic cavity interpolation with positive multi-overlaps

**2026-10-26. [D] the physics method and its scope; [P] the finite
identities, bounds, and truncation obstruction derived below; [C] the
uniform arithmetic estimate needed to close the security budget.**
This develops a global proof route without classifying witness families
or assuming ultrametricity. It does not import a random-instance theorem
as a worst-case theorem.

### 32.1 The relevant physics literature

[Franz–Leone, Replica bounds for optimization problems and diluted
spin systems](https://arxiv.org/abs/cond-mat/0208280) extends Guerra's
interpolation approach to diluted models and random constraint problems.
The useful idea is to compare partition functions while adding or
replacing constraints, with the sign of the remainder controlled.

[De Sanctis, Random Multi-Overlap Structures and Cavity Fields in
Diluted Spin Glasses](https://arxiv.org/abs/cond-mat/0403506) uses
multi-overlap observables in a variational framework. These are a better
match to our simultaneous residual constraints than a scalar overlap
alone.

[Aizenman–Sims–Starr](https://arxiv.org/abs/cond-mat/0306386) formulates
a broader variational class containing ultrametric trial structures
as a subset; choosing a trial structure is not the same as proving
that the original configurations are ultrametric.

[Lelarge–Oulamara, Replica Bounds by Combinatorial Interpolation](https://arxiv.org/html/1708.02457v2)
gives a combinatorial interpolation proof for diluted random models.
Its §2 assumes a random graph and independent interactions satisfying
a factorization and sign conditions. Our prescribed RS constraints
have not been shown to meet those hypotheses. We therefore transfer
the finite cavity calculation below, which we can prove directly for
every line, rather than quote that model's free-energy theorem.

### 32.2 An exact Hamiltonian for the MCA event

Use b,W,A_S,B_S from §§29–30. For each b-support S, choose its b-k
syndrome coordinates consistently, and introduce binary defects

```text
v_0(z,S) = 1[(A_S,B_S)=(0,0)],
v_r(z,S) = 1[A_(S,r)+z B_(S,r) != 0],  1<=r<=b-k.
```

There are m=b-k+1 defects. Their simultaneous zero set is EXACTLY
Omega_L: the first defect excludes coherent supports; the others
enforce polynomial agreement. No independent-constraint assumption
has been made. Other exact decompositions may be used if advantageous.

Reveal the defects in any order. Let beta_j>0 be their finite penalty
strengths, u_j=1-exp(-beta_j), and, after j reveals, put

```text
Z_j(z) = sum_(|S|=b) exp[-sum_(a<=j) beta_a v_a(z,S)],
F_j = sum_z Z_j(z)^theta,                  0<theta<1,
F_0 = q W^theta.                                       (32.1)
```

The reveal index a here names the chosen order, including v_0.
For finite penalties all Z_j are positive. Every valid witness retains
weight 1, so M_L<=F_m. This is already the correct upper-bound direction.

### 32.3 The cavity step produces a positive replica expansion

Before adding defect j, let mu_(j-1,z) be the conditional distribution
on supports with weights proportional to those in Z_(j-1)(z). Define

```text
p_j(z) = E_(mu_(j-1,z)) v_j(z,S),
nu_(j-1)(z) = Z_(j-1)(z)^theta / F_(j-1).
```

Because exp(-beta_j v_j)=1-u_j v_j, exactly

```text
Z_j(z)/Z_(j-1)(z) = 1-u_j p_j(z),
F_j/F_(j-1) = E_(nu_(j-1)) (1-u_j p_j(z))^theta.        (32.2)
```

For 0<theta<1 the binomial expansion has positive coefficients in

```text
1-(1-x)^theta = sum_(r>=1) a_r(theta) x^r,
a_r(theta) = theta(1-theta)...(r-1-theta)/r! > 0,        (32.3)
```

where a_1=theta. Define the genuine r-replica observable

```text
R_(j,r) = E_nu p_j(z)^r
        = E_(z~nu) E_(S_1,...,S_r iid from mu_(j-1,z))
                    product_(a=1)^r v_j(z,S_a).
```

The replicas share the same challenge AND the same adversarial line.
They are independent only conditional on that challenge and the
current Gibbs distribution, by definition. Hence the exact identity is

```text
F_j/F_(j-1) = 1-D_j,
D_j = sum_(r>=1) a_r(theta) u_j^r R_(j,r),
log F_m = log q + theta log W + sum_j log(1-D_j).        (32.4)
```

**[P]** These equations follow directly from the finite weighted sums
and the convergent binomial series (u_j<1). They require no Gaussian
disorder, thermodynamic limit, ultrametricity, or continuation of an
integer replica number. The positive series is the useful transferred
mechanism: LOWER bounds on defect multi-overlaps give UPPER bounds on
the partition function.

### 32.4 A finite certificate with a controlled remainder

Suppose proved lower bounds ell_(j,r)<=R_(j,r), with ell_(j,r)>=0,
are available for 1<=r<=R. Set

```text
d_j = sum_(r=1)^R a_r(theta) u_j^r ell_(j,r),
kappa_j = -log(1-d_j).                                 (32.5)
```

Then 0<=d_j<=D_j<1 and

```text
epsilon_MCA(L,delta) = M_L/q
 <= W^theta exp[-sum_j kappa_j].                       (32.6)
```

Here epsilon_MCA(L,delta) denotes the exceptional fraction for this
fixed line, before the supremum over lines. In particular,

```text
sum_j kappa_j >= theta log W + lambda log 2             (32.7)
```

is sufficient for lambda bits of MCA protection on that line. Prove
it uniformly to obtain the code-level bound. The missing arithmetic
theorem is now a lower bound on cumulative cavity loss, not an assumed
state classification.

For an explicit truncation estimate, write

```text
T_R(theta) = sum_(r>R) a_r(theta)
           = product_(h=1)^R (1-theta/h).
```

The equality follows by telescoping the binomial coefficients at x=1.
Since 0<=R_(j,r)<=1,

```text
0 <= D_j - sum_(r=1)^R a_r u_j^r R_(j,r)
   <= u_j^(R+1) T_R(theta).                            (32.8)
```

Dropping the tail is safe for an upper certificate; the displayed
bound measures lost precision. If beta_min is the smallest penalty,
every invalid witness has weight at most exp(-beta_min), giving also

```text
0 <= F_m/q - F_L(theta)/q
   <= W^theta exp(-theta beta_min).                    (32.9)
```

This is an optional approximation estimate. It is not an extra error
term to add again when using the direct bound (32.6).

### 32.5 Two-replica fluctuations have a favorable sign

Let mu_j=E_nu p_j=R_(j,1), and
sigma_j^2=Var_nu(p_j)=R_(j,2)-R_(j,1)^2. The function
f(p)=(1-u_j p)^theta obeys

```text
f''(p) = -theta(1-theta)u_j^2(1-u_j p)^(theta-2)
       <= -theta(1-theta)u_j^2.
```

Strong concavity and (32.2) therefore give the proved inequality

```text
F_j/F_(j-1)
 <= (1-u_j mu_j)^theta
    - [theta(1-theta)u_j^2/2] sigma_j^2.                (32.10)
```

For example, a lower bound on mu_j and a certified positive lower
bound on sigma_j^2 improve the one-replica estimate in the correct
direction. A lower bound on R_(j,2) alone is not automatically a lower
bound on variance; the first moment must be controlled too.

This is an actual benefit from retaining replica correlations, rather
than asserting that more RSB levels must help. The relevant variance
is the variation of conditional defect probabilities across challenges,
under the explicitly defined tilted measure. It is not an assumed
physical order parameter or a sampled statistic.

### 32.6 Auxiliary randomness without randomizing the adversary

Fix a penalty for each defect and randomize only their reveal order pi.
The final F_m is independent of pi, although the intermediate Gibbs
measures and D_j vary. Taking expectation of (32.4) gives exactly

```text
log F_m = log q + theta log W
          - E_pi sum_j [-log(1-D_j(pi))].              (32.11)
```

Consequently it suffices to prove

```text
inf_L E_pi sum_j kappa_j(L,pi)
   >= theta log W + lambda log 2.                     (32.12)
```

The expectation is over a proof device for EACH fixed line; it is not
an average over received words, domains, or adversaries. No concentration
estimate is needed for this implication, because the endpoint is order
independent. This permits permutation symmetry and reveal-process
arguments while preserving a worst-case security statement.

### 32.7 Why a low-order truncation may still fail

The positive series does not make a near-zero-replica calculation
automatically easy. Since R_(j,r)<=1 and u_j<=1,

```text
d_j <= sum_(r=1)^R a_r(theta)
     = 1-T_R(theta)
     <= theta H_R,       H_R=sum_(h=1)^R 1/h.           (32.13)
```

The last inequality follows from the elementary product bound
product_h(1-theta/h)>=1-theta sum_h 1/h. If theta H_R<1,
any certificate using only this R-term truncation has

```text
sum_j kappa_j <= m[-log(1-theta H_R)].                 (32.14)
```

If that ceiling is below the right side of (32.7), the truncated
method cannot close the requested budget, even with exact moments.
One must retain or resum more of the distribution, improve the initial
reference model, or change the exact constraint decomposition. This
obstruction concerns the proof method, not a STARK attack.

At small theta, suppressing some witnesses inside a challenge fiber
has little effect; eliminating the entire fiber has a large effect.
This explains why a few average overlap moments can miss the desired
challenge-entropy reduction. Finite beta must also be chosen with
(32.9) in mind before taking a small-theta limit.

### 32.8 The next concrete proof task and the delta-star connection

The candidate closing lemma is (32.12), with every v_j derived from
the actual syndrome equations. Possible certificates can retain joint
residual ratios, rank constraints from §29.4, or pointwise polynomial
inequalities in the defect probabilities. Such an inequality must be
proved for the reachable Gibbs measures, not for an independent-spin
surrogate. Neither a uniform positive loss at every step nor independence
between steps is asserted; the cumulative bound is what is needed.

Write C_theta(delta) for a proved uniform lower bound on the expected
sum of kappa_j. Then

```text
epsilon_MCA(C,delta)
 <= exp[theta log binom(n,b)-C_theta(delta)],

lambda_MCA_cert(delta)
 = [C_theta(delta)-theta log binom(n,b)]/log 2.          (32.15)
```

Every radius with lambda_MCA_cert(delta)>=lambda is admissible for
the MCA frontier. For a protocol, combine this term with B_L/q and
(1-delta)^t and apply the previously stated semantic reductions.
The field size still enters the syndrome/root constraints and hence
C_theta; its cancellation from the initial normalized partition
function does not make the resulting bound field-independent.

**Status.** This supplies an exact, finite, worst-case-compatible cavity
interpolation and a hierarchy of sufficient upper certificates, including
a favorable two-replica correction and a truncation obstruction. It does
not yet prove the required uniform cavity-loss estimate. No numerical
security improvement, full STARK theorem, or prize resolution is claimed.

**Status.** The global reformulation is exact. The finite-theta loss is
explicit. It does not itself prove the quantitative MCA bound, and no
new safety certificate or sharp prize boundary is claimed.
