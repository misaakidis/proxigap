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

## 33. General comparison principle: arbitrary Hamiltonians, auxiliary Gaussian fields, and adaptive paths

**2026-10-26. [P] finite convexity and interpolation identities proved
below; [D] inspiration from rigorous spin-glass comparison; [C] a
quantitatively useful trial model and arithmetic remainder bound.**
The point is to generalize §32 beyond adding individual constraints,
while keeping the adversarial line fixed throughout the proof.

### 33.1 Compare entire Hamiltonians

On the fixed finite space x=(z,S), with z in F_q and |S|=b, let H(x)
be ANY real Hamiltonian. Write, for 0<theta<=1,

```text
Z_H(z) = sum_S exp(-H(z,S)),
P_theta(H) = log sum_z Z_H(z)^theta.
```

The target H_A is the exact finite-penalty arithmetic Hamiltonian of
§32.2. Hence M_L<=exp(P_theta(H_A)). The reference H_T may retain
large groups of constraints, include auxiliary potentials, or be a
different model with a certified partition-function bound. It need
not be the unconstrained starting model used in §32.

For any differentiable deterministic path H_t, define mu_(t,z) by the
conditional Gibbs weights and nu_t(z)=Z_(H_t)(z)^theta/exp(P_theta(H_t)).
The joint Gibbs measure is nu_t(z)mu_(t,z)(S). Direct differentiation gives

```text
d/dt P_theta(H_t) = -theta <dH_t/dt>_t.                 (33.1)
```

For the linear path H_t=H_T+tD, D=H_A-H_T,

```text
d^2/dt^2 P_theta(H_t)
 = theta E_(nu_t) Var_(mu_(t,z))(D)
   + theta^2 Var_(nu_t)(E_(mu_(t,z))D) >= 0.            (33.2)
```

Thus P_theta is convex in the Hamiltonian. Its two curvature terms
separate witness fluctuations within a challenge from fluctuations
between challenges. This derivation is elementary finite calculus,
with no probabilistic assumption on the arithmetic instance.

In particular, the naive trial-Gibbs tangent at H_T gives a LOWER
bound by convexity. For an upper certificate we need an upper
comparison sum rule with a proved remainder sign; optimizing a
trial expectation alone is insufficient.

### 33.2 Auxiliary Gaussian smoothing is valid for each fixed instance

Let G(x) be a centered Gaussian field on the finite witness space,
with covariance K and max_x K(x,x)<=v. These are auxiliary proof
variables; H and L remain deterministic. Convexity implies

```text
P_theta(H) <= E_G P_theta(H-G).                         (33.3)
```

There is also an explicit upper cost:

```text
0 <= E_G P_theta(H-G)-P_theta(H) <= theta v/2.           (33.4)
```

**Proof [P].** Interpolate H-sqrt(t)G. Gaussian integration by parts
contracts K with the Hessian in (33.2). For notation, let <K>_same
mean: draw a challenge from nu, then two independent supports from
its conditional mu. Let <K>_ind mean two independent draws from the
joint measure nu*mu. The derivative of the averaged pressure is

```text
(theta/2) E<K(x,x)>
 - [theta(1-theta)/2] E<K(x_1,x_2)>_same
 - [theta^2/2] E<K(x_1,x_2)>_ind.                        (33.5)
```

Both off-diagonal averages are nonnegative for a covariance kernel:
conditionally on the Gibbs measure, each is a quadratic form of the
positive-semidefinite matrix K, or an average of such forms. Thus the
derivative is at most theta v/2. It is nonnegative because the Hessian
is positive semidefinite, as is K. Integrate over 0<=t<=1. This also
proves the comparison direction independently of a physical model.

Gaussian smoothing is therefore a rigorous way to introduce overlap
kernels into a deterministic arithmetic problem. It is not a claim
that finite-field syndromes have a Gaussian disorder distribution.
It may loosen the certificate; its explicit cost must be controlled.

### 33.3 A finite Guerra-type sum rule for the nested challenge functional

Choose independent centered Gaussian fields G_A,G_T with deterministic
covariance kernels K_A,K_T. Assume the SAME diagonal variance for both
kernels at each x, so that DeltaK(x,x)=0, where DeltaK=K_A-K_T. Define

```text
H_t = (1-t)H_T + t H_A - sqrt(t)G_A - sqrt(1-t)G_T,
Phi(t) = E_(G_A,G_T) P_theta(H_t),
D = H_A-H_T.
```

Combining (33.1) with Gaussian integration by parts yields exactly

```text
Phi'(t) = -theta R_t,

R_t = E<D>_t
    + (1-theta)/2 E<DeltaK(x_1,x_2)>_(t,same)
    + theta/2 E<DeltaK(x_1,x_2)>_(t,ind).                (33.6)
```

The expectations over auxiliary fields are included in every term.
This is a finite identity, including the relative coefficients of
the two replica-pair laws. For unequal diagonals one must additionally
subtract E<DeltaK(x,x)>_t/2 in R_t; it cannot be silently discarded.

Suppose a certified trial bound Phi(0)<=A_T is available, and a proved
lower bound R_t>=c(t) holds along the interpolation. Equations
(33.3) and (33.6) then give the conditional upper certificate

```text
log M_L <= P_theta(H_A) <= Phi(1)
         <= A_T - theta integral_0^1 c(t) dt,

M_L/q <= exp[A_T - theta integral_0^1 c(t)dt - log q].  (33.7)
```

The logarithmic version is used when M_L>0; the exponential inequality
also covers M_L=0. Uniformity in L is needed for the code-level result.
No concentration in a random arithmetic ensemble is used.

The physics inspiration is
[Guerra's broken-replica-symmetry comparison](https://arxiv.org/abs/cond-mat/0205123):
construct a reference expression and prove a favorable sum-rule
remainder. Its SK theorem is not asserted for our functional. Equations
(33.1)--(33.7) are instead proved directly for this finite nested sum.

### 33.4 A concrete arithmetic overlap kernel

The actual defects give an explicit positive-semidefinite kernel.
For x=(z,S) put s_r(x)=1-2v_r(x), choose w_r>=0, and set

```text
K_A(x,y) = sum_r w_r s_r(x)s_r(y),
K_A(x,x) = sum_r w_r = v.                              (33.8)
```

It is a Gram kernel, realized by
G_A(x)=sum_r sqrt(w_r)g_r s_r(x) with independent standard Gaussians
g_r. More elaborate features may retain joint residual ratios or
rank data, provided the proposed covariance is proved positive
semidefinite and its diagonal is tracked.

A trial K_T can now approximate or bound correlations of these actual
defect features. For equal diagonals, a pointwise bound DeltaK>=0
together with H_A>=H_T would give R_t>=0. Neither inequality is assumed
to hold for a useful trial. A bound in Gibbs expectation, derived from
the syndrome equations, can suffice even when pointwise covariance
ordering fails.

This isolates a different quantitative target from the original
per-constraint method: choose a tractable (H_T,K_T) so that its trial
cost A_T is small and the covariance/energy remainder has a certified
lower bound. A hierarchical trial covariance is allowed, but would
describe the comparison model; it does not assert that the arithmetic
witnesses themselves decompose into ultrametric families. Tractability
of the trial partition function must be proved separately.

### 33.5 Adaptive paths and counterterms

One can replace the linear deterministic part of H_t by a path
containing overlap observables O_a:

```text
H_t^det = (1-t)H_T+tH_A+sum_a q_a(t)O_a,
q_a(0)=q_a(1)=0.
```

Then E<D> in (33.6) is replaced by

```text
E<D + sum_a q_a'(t)O_a>_t.                             (33.9)
```

The functions q_a may be chosen using Gibbs expectations for each
fixed L, provided the resulting path is differentiable, its endpoints
are verified, and all bounds remain uniform. If the path coefficients
are themselves functions of the sampled Gaussian fields, additional
derivative terms arise in integration by parts; (33.6) cannot be used
unchanged. Choosing deterministic coefficients from averaged Gibbs
expectations avoids that specific extra randomness.

The inspiration is [Barbier–Macris's adaptive interpolation](https://arxiv.org/abs/1901.06516).
Their Bayesian-inference setting supplies identities that are not
assumed here. We transfer only the idea of choosing a comparison path
to make the remainder controllable; any such control must be proved
for the RS model. No Nishimori identity, self-averaging, or replica
symmetry is introduced as an unstated premise.

### 33.6 What the generalized strategy must actually deliver

The finite certificate target is now

```text
sup_L [ A_(T,L) - theta integral_0^1 c_L(t)dt ]
   <= log q - lambda log 2.                            (33.10)
```

This yields lambda bits of MCA protection. The simpler cavity route
is recovered without Gaussian fields by choosing an unconstrained
reference and revealing penalties; the generalized route permits
block comparisons, correlated references, and adjustable potentials.

For a production proof one must exhibit the trial bound and certify
the remainder quantitatively in n,k,q,delta and the characteristic.
The bound remains a sufficient MCA certificate; lists, extractor
semantics, causal composition, and cryptographic compilation retain
their separate obligations. For the prize it gives admissible radii,
with sharpness requiring the opposite attack direction.

**Status.** The generalization introduces valid auxiliary Gaussian
comparison without randomizing the adversary or assuming ultrametricity.
The exact remainder and smoothing cost are explicit. No useful trial
model or uniform quantitative remainder has yet been established, so
this section proves no new numerical safety bound or prize boundary.

## 34. Reading Panchenko's ultrametricity proof: the identities to transfer

**2026-10-26. [D] sourced theorem and proof mechanism; [P] finite
diagnostics and response identities derived here; [C] a quantitative
transfer to the arithmetic model.** This replaces an ultrametric
assumption by an explicit search for its sufficient stability identities.

### 34.1 What the theorem proves

**[D]** [Panchenko, The Parisi ultrametricity conjecture,
Annals of Mathematics 177 (2013), 383–393](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p08-p.pdf),
Theorem 1: a random probability measure on a Hilbert unit ball satisfying
the Ghirlanda–Guerra identities has almost-sure ultrametric overlaps.
For iid replicas, R_ab is their inner product, and the identities are

```text
E<f psi(R_(1,m+1))>
 = (1/m)E<f>E<psi(R_12)>
   + (1/m)sum_(l=2)^m E<f psi(R_(1,l))>,                (34.1)
```

for all m>=2 and bounded measurable f,psi. The conclusion is
R_12>=min(R_13,R_23) almost surely. Theorems 2–3 establish reweighting
invariance; Theorem 4 permits duplication of replica overlap patterns.
Duplicating a non-ultrametric triangle into large groups contradicts
positive semidefiniteness through their barycenters. The proof derives
the hierarchy from identities, rather than assuming it.

### 34.2 First arithmetic check: choose an informative overlap

The defect Gram kernel (33.8) is suitable for the soft comparison
identity, but has a limitation for hard-witness geometry. On every
valid pair x=(z,S), all v_r(x)=0. Consequently all s_r(x)=1, so

```text
K_defect(x,y)=sum_r w_r=v for ALL valid x,y.             (34.2)
```

**[P]** Its restriction to zero-energy witnesses is a single collapsed
feature vector. It is trivially ultrametric even if many bad challenges
exist. This does not invalidate §33's comparison, but it prevents us
from interpreting defect-kernel ultrametricity as a count of challenges.
The overlap used for structural theorems must retain additional data.

One concrete alternative, for 0<alpha<1, is the normalized Gram kernel

```text
R((z,S),(z',S'))
 = alpha |S intersect S'|/b + (1-alpha)1[z=z'].          (34.3)
```

Its feature vector is the concatenation of sqrt(alpha/b) times the
support indicator and sqrt(1-alpha) times the challenge one-hot vector.
It is positive semidefinite, nonnegative, and has diagonal 1. Distinct
pairs have overlap strictly below 1. These are proved algebraic facts;
ultrametricity or the identities (34.1) are not asserted for this kernel.

### 34.3 Finite measures show why exact identities are a strong hypothesis

There is an elementary finite test. Let G be a deterministic distribution
on distinct unit feature vectors, with weights p_i, so R_12=1 exactly
when the two sampled vectors coincide. Put

```text
r_2=sum_i p_i^2,       r_3=sum_i p_i^3.
```

Taking m=2 and f=1[R_12=1], psi(t)=1[t=1], the difference between the
right and left sides of (34.1) is

```text
(r_2+r_2^2)/2-r_3
 = (1/2)[sum_i p_i^2(1-p_i)^2
          + sum_(i!=j) p_i^2p_j^2].                   (34.4)
```

**[P]** This is strictly positive for every non-point-mass deterministic
G. Thus a finite nontrivial deterministic Gibbs distribution with an
injective unit feature map cannot simply be declared to satisfy exact
GG identities. For a uniform measure on N>1 points the discrepancy is
(N-1)/(2N^2). This does not rule out asymptotic or randomly weighted
versions of the identities; it identifies a hypothesis requiring proof.

The [finite-overlap proof of Panchenko (2011)](https://www.numdam.org/item/10.1016/j.crma.2011.06.021.pdf)
is also relevant: Lemma 2.1 derives consistency after conditioning on
distinct replica atoms. Finite overlap values simplify the structural
argument but do not remove its identity hypothesis.

### 34.4 Our fractional weighting changes the response identities

There is a further issue beyond finite size. In §33, write x=(z,S),

```text
pi(x)=nu(z)mu_z(S),
nu(z)=Z(z)^theta/F,       mu_z(S)=exp(-H(z,S))/Z(z).
```

For a field h(y) entering the Boltzmann weight as exp(-H(y)+h(y)),
direct differentiation yields

```text
partial_(h(y)) log pi(x)
 = 1[x=y] -(1-theta)1[z_x=z_y]mu_(z_x)(S_y)
             -theta pi(y).                            (34.5)
```

**[P]** Differentiate log pi(x)=-H(x)+h(x)
+(theta-1)log Z(z_x)-log F. Equation (34.5) follows immediately.
At theta=1 it is the ordinary Gibbs response. At 0<theta<1 an extra
same-challenge conditional term remains. Hence the ordinary GG theorem
does not apply merely because auxiliary Gaussian fields were introduced.

More explicitly, perturb the field by a g(x), where a>0 and g has
covariance R(x,y)^p for a positive integer p. This is a valid covariance
because tensor powers of Gram feature vectors realize it. For m iid
replicas x_1,...,x_m from pi and a bounded observable f of their fixed
configuration/overlap values, define

```text
C_(1|l) = E_(y~mu_(z_l)) R(x_1,y)^p,
R_(1,l)=R(x_1,x_l).
```

Gaussian integration by parts, using (34.5) once per replica, gives

```text
(1/a) E<f g(x_1)>
 = E<f [sum_(l=1)^m R_(1,l)^p
          -(1-theta)sum_(l=1)^m C_(1|l)
          -m theta R_(1,m+1)^p]>.                      (34.6)
```

The extra replica m+1 in the last term is sampled independently from
pi conditional on g. The conditional samples defining C_(1|l) instead
retain the challenge z_l. All replicas and fields concern the same
fixed line L.

Let

```text
e_f=(1/a)[ E<f g(x_1)>-E<f>E<g(x_1)> ].
```

Since R_11=1, subtracting the m=1 identity from (34.6) gives exactly

```text
m theta E<f R_(1,m+1)^p>
 = theta E<f>E<R_12^p> + sum_(l=2)^m E<f R_(1,l)^p>
   -(1-theta)[sum_(l=1)^m E<f C_(1|l)>
                    -E<f>E<C_(1|1)>] - e_f.           (34.7)
```

At theta=1 and with e_f small, this is the familiar power-test GG
relation. At theta<1, controlling e_f alone does not remove the
conditional terms. Proving concentration of g(x_1) therefore does not
by itself prove (34.1) for the fractional joint distribution.

This is the specific identity-transfer problem, rather than a generic
objection to using a spin-glass theorem. A successful route must either
control these terms, prove a suitable two-level structural theorem,
or use an ordinary Gibbs comparison whose pressure bounds our target
without losing the small-theta entropy advantage.

### 34.5 Perturbations need a finite pressure budget

The possible proof architecture is:

```text
informative Gram overlap + a controlled generic perturbation
  -> quantitative stability/response identities
  -> an applicable structural or comparison theorem
  -> a trial pressure bound with its finite error
  -> the MCA/list/query security inequalities.
```

[Jagannath, Approximate Ultrametricity for Random Measures](https://arxiv.org/abs/1412.7076)
studies a sequence-level approximate version of this geometry. Its
existence does not give an unstated explicit error rate for our codes.
Finite error control remains necessary.

For an auxiliary Gaussian perturbation with maximum variance v,
§33.2 supplies the rigorous pressure cost theta*v/2. If eta_bits is
the allowed pressure overhead in bits, a sufficient cost condition is

```text
theta*v/2 <= eta_bits*log 2.                            (34.8)
```

The same choice of perturbation must make the required identity errors
small enough. An o(n) free-energy error would not automatically fit
this finite budget. A theorem that gives limiting ultrametricity must
therefore be accompanied by the pressure and quantitative-comparison
estimates actually used in the security calculation.

### 34.6 What changes in the proof strategy

The useful next target is a quantitative version of (34.7), uniformly
over L, together with an informative overlap such as (34.3). This
keeps the conditional challenge structure that our observable requires.
If it yields a favorable remainder in (33.6), we can close a safety
certificate without separately constructing a family decomposition.
If a structural theorem is used instead, its weights/pressure must
still be bounded: normalized overlap geometry alone does not fix the
number of occupied challenges.

**Status.** Panchenko supplies a rigorous identities-to-geometry route.
The new diagnostics identify the missing identity estimates, the
degeneracy of the defect-only overlap on valid witnesses, and the
finite perturbation budget. No GG identity, ultrametricity, quantitative
security improvement, or prize boundary is claimed for the RS witness
measure by this section.

## 35. Absorb the fractional response into an exact Poisson–Dirichlet Gibbs lift

**2026-10-26. [P] the finite marking identity, replica-mixture formula,
and their consequences derived below; [D] the cascade method in the
literature; [C] stability and trial-pressure bounds for the lifted
arithmetic model.** This resolves a representation obstacle in §34;
it does not prove the missing security estimate.

### 35.1 The physics construction is directly relevant

[Talagrand, On Guerra's broken replica-symmetry bound (2003), §2](https://www.numdam.org/item/10.1016/j.crma.2003.09.001.pdf)
discusses the difficulty of proving GG identities for generalized
interpolation averages, and uses auxiliary cascade weights to work
with ordinary Gibbs averages on an enlarged space. The one-level
Poisson construction below gives an exact version for our challenge
functional. We prove its identities directly, without asserting the
Gaussian-model free-energy theorem for the arithmetic Hamiltonian.

### 35.2 Exact representation of the challenge functional

Fix the adversarial line L and 0<theta<1. Let Z(z)>=0 be any finite
challenge weights, not all zero. In particular they may be the exact
hard witness counts Z_L(z), or the soft partition functions of §32.
Introduce a Poisson process (u_i) on (0,infinity) with intensity

```text
theta u^(-1-theta) du,
```

and independently mark each atom by a uniform challenge z_i in F_q.
Let

```text
T=sum_i u_i,       p_i=u_i/T,
T_Z=sum_i u_i Z(z_i),
Q_Z=T_Z/T=sum_i p_i Z(z_i),
A_Z=(1/q)sum_z Z(z)^theta.
```

For theta<1 the small jumps have finite total mass almost surely;
there are finitely many jumps above 1, so 0<T<infinity almost surely.
Since A_Z>0, the same holds for T_Z. The normalized jumps are the
one-level Poisson–Dirichlet weights with parameters (theta,0).

**Marking identity [P].**

```text
E_P log Q_Z = (1/theta) log A_Z,

log sum_z Z(z)^theta
 = log q + theta E_P log Q_Z.                          (35.1)
```

Here E_P averages only the auxiliary Poisson process and marks, for
the same fixed line. There is no averaging over lines or fields.

**Proof.** The Laplace functional of a Poisson process gives

```text
E exp(-t T)   = exp[-Gamma(1-theta)t^theta],
E exp(-t T_Z) = exp[-Gamma(1-theta)A_Z t^theta].
```

Indeed integrate 1-exp(-t u Z(z)) against the intensity and sum over
the uniform marks. Hence T_Z has the same marginal law as
A_Z^(1/theta)T. The logarithms of these positive stable variables
are integrable: positive moments of order less than theta and negative
moments of a small positive order suffice. Taking expected logarithms
and subtracting E log T proves (35.1). Equality in law is marginal;
independence of T and T_Z is neither asserted nor needed. End proof.

When every Z(z)=0, the bad set is empty and is handled separately.

### 35.3 The lifted model is an ordinary Gibbs model

For Z(z)=sum_S exp(-H(z,S)), define the ordinary random Gibbs measure
on pairs (i,S) by

```text
G_H(i,S)=p_i exp(-H(z_i,S))/Q_H,
Q_H=sum_(i,S) p_i exp(-H(z_i,S)).
```

Conditional on the Poisson process, this is an ordinary Gibbs measure
with fixed random prior p_i on the auxiliary index. There is no
fractional normalization. Formula (35.1) is exactly

```text
P_theta(H)=log q + theta E_P log Q_H.                   (35.2)
```

For hard constraints use exp(-H)=the valid-witness indicator; if
M_L>0 then Q_H>0 almost surely. Derivative interpolations can be made
at finite penalties and then compared to this hard endpoint with the
explicit error of §32.4.

This explains how the fractional target can be studied using ordinary
Gibbs identities on a larger random space. It does not make (34.1)
true without the required stability estimates. Projecting the replicas
back to (z,S) will reintroduce the conditional terms already derived.

### 35.4 The same-challenge correction is Poisson-atom coalescence

After reweighting, put t_i=u_i Z(z_i), omitting zero-weight atoms.
The intensity of (t_i,z_i) is

```text
A_Z theta t^(-1-theta)dt * nu_Z(z),
nu_Z(z)=Z(z)^theta / sum_y Z(y)^theta.                  (35.3)
```

**[P]** This follows by substituting u=t/Z(z) in each marked
intensity. Thus the reweighted normalized atom weights again have
the Poisson–Dirichlet law, and their marks are iid nu_Z, independently
of those weights. Within a chosen atom with mark z, the support is
sampled from mu_z(S)=exp(-H(z,S))/Z(z).

For the normalized reweighted weights w_i=t_i/sum_j t_j,

```text
E_P sum_i w_i^2 = 1-theta.                             (35.4)
```

One direct proof uses T_t=sum_i t_i and
T_t^(-2)=integral_0^infinity s exp(-s T_t)ds. The Poisson
Laplace functional and the formula for summing one distinguished atom
reduce the expectation to

```text
A_Z theta Gamma(2-theta)
 * integral_0^infinity s^(theta-1)
       exp[-A_Z Gamma(1-theta)s^theta] ds
 = Gamma(2-theta)/Gamma(1-theta)=1-theta.
```

Consequently, for any bounded function Psi of two projected replicas,

```text
E_P <Psi((z_(i_1),S_1),(z_(i_2),S_2))>_(G_H^2)
 = (1-theta) <Psi>_same + theta <Psi>_ind,              (35.5)
```

where the two right-hand laws are exactly those of §33: same means
one challenge from nu_Z and two independent supports from mu_z;
ind means two independent draws from nu_Z*mu. Distinct atoms can
still carry the same challenge mark, so the coefficient 1-theta
is the probability of equal auxiliary atoms, NOT the full probability
of equal challenges.

This absorbs the apparently extra conditional response into ordinary
replica sampling with possible atom coincidence. The tilted one-replica
law after averaging over Poisson variables is exactly nu_Z*mu, but its
multi-replica law is not the product of that averaged one-replica law.
That distinction is why applying ordinary GG identities directly to
the projected law in §34 would be invalid.

### 35.5 Recover the comparison remainder using ordinary replicas

Condition on any Gaussian fields acting on physical pairs (z,S),
shared by all copies with that physical label. Identities (35.1)--(35.5)
still hold with the corresponding Z(z). Therefore ordinary Gaussian
interpolation on the lifted Gibbs model gives

```text
Phi'(t) = -theta E<D>_lift
          +(theta/2)E<DeltaK(x,x)>_lift
          -(theta/2)E<DeltaK(x_1,x_2)>_lift.            (35.6)
```

The covariance kernels here depend on the projected physical pair,
and the expectations include the auxiliary Poisson variables.
Substituting (35.5) yields exactly the two terms and coefficients in
(33.6). This independently explains the nested comparison identity
through an ordinary Gibbs construction.

If a perturbation instead distinguishes different Poisson copies of
the same physical pair, (35.2) does not remain unchanged automatically.
Its effect on the target pressure must be computed or bounded. This
matters when selecting generic perturbations for a structural theorem.

### 35.6 A direct lifted pressure certificate for safety

For the hard MCA witness counts let

```text
B_Lift(L,theta)=E_P log Q_(Z_L).
```

Combining the occupied-count inequality M_L<=sum_z Z_L(z)^theta
with (35.1) proves

```text
M_L/q <= exp[theta B_Lift(L,theta)].                   (35.7)
```

Thus the uniform trial-pressure target can be written

```text
sup_L E_P log Q_(Z_L) <= -(lambda/theta)log 2.          (35.8)
```

There is no missing factor of q: it is already included through the
uniform challenge marking. For soft counts the same inequality is
still a sufficient bound on M_L/q. The list and query terms remain
to be paid separately for protocol safety.

### 35.7 What this resolves and what to prove next

The fractional weighting is now represented exactly by an ordinary
Gibbs system with auxiliary Poisson–Dirichlet prior. This opens a
standard comparison route without demanding a new ultrametricity
theorem directly for the projected fractional measure. The arithmetic
remainder and the pressure, however, are still substantive inputs.

The next proof tasks are to find a tractable lifted trial system and
control its energy/covariance remainder, or to prove quantitative
stability identities for a perturbation of the lifted Gibbs measure
whose pressure cost is explicit. Ultrametricity of an auxiliary
cascade does not establish ultrametricity of physical support/challenge
overlaps, and neither property alone proves (35.8). All estimates must
remain uniform in the fixed adversarial line.

**Status.** The Poisson lift and the replica-mixture coefficients are
exact paper results. They explain and absorb the same-challenge response
term, while preserving the target pressure. No GG identity or useful
trial-pressure bound has yet been established for the lifted RS model;
no numerical security or sharp prize conclusion is asserted.

## 36. Arithmetic core: constrained error spins, circuit frustration, and a smaller entropy cost

**2026-10-26. [P] the general linear-code reductions and finite identities
proved below; [D] the qualified EA connection; [C] the uniform transverse-
circuit pressure bound.** This section works on the arithmetic content
of a closing proof. It removes an artificial witness multiplicity but
does not establish the final worst-case pressure estimate. No experiments
are used and no prize result is banked.

### 36.1 What the Edwards–Anderson reading contributes

The [user-supplied EA overview](https://www.emergentmind.com/topics/edwards-anderson-spin-glass-model)
motivates retaining frustration and interface/constraint observables,
rather than assuming that a mean-field overlap formula already applies.
The model-specific theorems need care: [Chatterjee's primary paper](https://arxiv.org/html/2301.04112v6)
proves finite-volume zero-temperature signatures of glassy behavior and
explicitly leaves infinite-volume ground-state questions unsettled.

An important correction to the overview is in
[Itoi's attached erratum, final page](https://arxiv.org/pdf/2012.11801):
the uniqueness theorem is restricted to finite lattices; the claimed
infinite-volume conclusion and absence of RSB are not established there.
We therefore import neither uniqueness nor absence of RSB as an arithmetic
bound. The useful transfer below is a finite constraint/frustration
description which we prove directly.

### 36.2 Exact syndrome-space formulation for any linear code

Let C=ker H be any linear [n,k,d] code over F_q, where H has row rank
m=n-k and columns h_1,...,h_n. Fix words f_1,f_2 and write

```text
a=H f_1,       b=H f_2,       s(z)=a+z b,
r=floor(delta*n),       0<=delta<=1.
```

For a coordinate set T, let U_T=span{h_i:i in T}. For an error vector
e with exact support T, the word f_1+z f_2-e is in C precisely when
He=s(z). Agreement of both coefficient words with codewords outside
T is equivalent to a,b in U_T: each syndrome must have a representative
error supported inside T. Thus define

```text
Y_L(z) = #{e in F_q^n:
             wt(e)<=r, He=a+z b,
             NOT (a in U_(supp e) AND b in U_(supp e))}.
                                                               (36.1)
```

**Occupied-event equivalence [P].**

```text
z is MCA-exceptional  <=>  Y_L(z)>0.                   (36.2)
```

**Proof.** Given a witnessing codeword, extend its agreement set to
its full exact agreement set, the complement of the error support.
If that full set were jointly explained, its subset would be too.
Conversely a non-jointly-explained full agreement set with at most r
errors is an MCA witness. For a fixed folded word, subtracting a
codeword and taking its error vector are inverse operations. End proof.

This removes the duplicate representation of one nearby codeword by
many b-point agreement subsets. The fundamental spin variables can
be taken to be the q-ary errors e_i, with hard syndrome constraints
and the Hamming energy wt(e). The matrices and line syndromes are fixed
adversarial data. They need not form a short-range EA lattice or have
random couplings.

### 36.3 Resolve every rank-one syndrome line

**Degenerate-plane bound [P].** If dim span{a,b}<=1, then M_L<=1.

If b=0, any successful agreement support permits an error representing
a and the zero error representing b. It is jointly explained, so no
challenge is exceptional. If b!=0 and a=t b, then for z!=-t,
s(z) in U_T implies b in U_T and a in U_T, so again there is no MCA
failure. Only z=-t can be exceptional. This proves the bound for
every linear code, field, and radius.

The general difficulty is therefore already present for a genuine
two-dimensional syndrome plane. This is a proved reduction, not a
restriction placed on the adversary.

### 36.4 Nonzero bad challenges are ratios of minimal dependence circuits

Assume a,b are independent and r<d. Every set of at most r columns
of H is independent, by the minimum-distance characterization.
Extend the column configuration to

```text
H_ext=[h_1 ... h_n | a | b].
```

A circuit is a minimally dependent set of these columns. Consider
circuits consisting of an error support T, |T|<=r, together with BOTH
extra columns a,b. Their relation is unique up to a nonzero scalar;
write it as

```text
sum_(i in T) c_i h_i + c_a a + c_b b = 0,
z_C=c_b/c_a != 0.                                     (36.3)
```

All coefficients in a circuit relation are nonzero. Normalizing c_a=1
gives an error with e_i=-c_i and syndrome a+z_C b.

**Circuit correspondence [P].** For z!=0, the errors counted by
Y_L(z) correspond bijectively to these circuits with z_C=z.

**Proof.** For a counted error with exact support T, the H-columns
on T are independent. Since a+zb is in U_T while a,b are not both
in U_T, neither a nor b is individually in U_T when z!=0. Adding
a,b therefore increases the column rank by exactly one. The kernel
on these |T|+2 columns has dimension one, and its relation
(-e,1,z) has no zero coefficient. Every proper subset is independent,
which is the circuit condition. Conversely a circuit containing both
extra columns forbids either one from lying in U_T separately. Its
normalized relation yields exactly one noncoherent error. End proof.

Consequently

```text
Y_L(z) = #{C: |C|-2<=r, C contains a,b, z_C=z}, z!=0,
M_L <= 1 + #{distinct ratios z_C}.                     (36.4)
```

The possible z=0 contribution is counted separately; circuits involving
a alone can occur there. No family decomposition is needed. This is
a general finite arithmetic analogue of frustration carried by loops:
the dependencies and their coefficient ratios, not merely their support
sizes, determine which constraints can hold together. It is an analogy
of invariant constraints, not an identification with the EA Hamiltonian.

A change of row basis of H leaves these relations and ratios unchanged.
Adding codewords to f_1 or f_2 also leaves a,b unchanged. Thus the
formulation has already removed those gauge freedoms.

### 36.5 A smaller global replica functional

Let K_1(C,delta) be the maximum scalar list size at radius delta.
Every Y_L(z) counts a subset of nearby codewords, so

```text
0<=Y_L(z)<=K_1(C,delta),
F_phys(L,theta)=sum_z Y_L(z)^theta,
M_L <= F_phys(L,theta) <= K_1(C,delta)^theta M_L.        (36.5)
```

This is exact for every theta>0, with the empty event handled by zero.
The entropy variational identity now reads

```text
log F_phys(L,theta)
 = max_pi [H_pi(Z)+theta H_pi(E|Z)],                    (36.6)
```

where pi is supported on the actual noncoherent low-weight errors in
(36.1). Its regularization overhead is at most theta log K_1, rather
than theta log binom(n,b_agree) for support certificates, where
b_agree is the agreement-subset size used in §§29–30 (not the syndrome
vector b of this section).

For the two-interleaved maximum list size K_2, we have the elementary
bounds

```text
K_1 <= K_2 <= K_1^2.                                  (36.7)
```

The first follows by embedding a scalar center y as (y,0) and each
candidate c as (c,0), using linearity. The second follows by projecting
each two-interleaved candidate to its two scalar components, each
within radius delta of the corresponding scalar center. Thus any
independently proved protocol list certificate K_2<=B_L also gives

```text
F_phys(L,theta) <= B_L^theta M_L.                      (36.8)
```

For an allowed overcount eta_bits, it suffices to choose

```text
theta log2 B_L <= eta_bits,       0<theta<1.            (36.9)
```

For example, CONDITIONALLY on B_L<=2^128, theta=1/128 costs at most
one bit, independently of n. This is an algebraic illustration, not
a certified list bound at any unverified parameter tuple. It shows
why counting true error states may avoid the extremely small theta
forced by the old support multiplicity.

The representation change does not make a new reference partition
function free: the unconstrained universe is now the codeword/error
space, and a useful trial must respect its linear constraints. The
old cavity initialization W=binom(n,b) and defect count cannot be
reused unchanged. Nor does a bound on K_1 alone bound how many
different challenges admit one candidate each.

### 36.6 An exact global Fourier reference for constrained error spins

For 0<t<=1 and s in F_q^m define the unfiltered syndrome partition
function

```text
Z_s(t)=sum_(e:He=s) t^(wt(e)).
```

For a nontrivial additive character chi of F_q, character orthogonality
gives the exact dual expression

```text
Z_s(t)=q^(-m) sum_(u in F_q^m) chi(-u dot s)
       [1+(q-1)t]^(n-wt(H^T u)) [1-t]^(wt(H^T u)).     (36.10)
```

**Proof [P].** Insert q^(-m)sum_u chi(u dot (He-s)) as the
indicator He=s. The coordinate sum equals 1+(q-1)t if
(H^T u)_i=0, and 1-t otherwise. Multiply over coordinates.
For extension fields, any fixed nontrivial additive character works;
no prime-field or high-characteristic assumption is required.

Summing along the syndrome line removes Fourier modes exactly:

```text
sum_z Z_(a+zb)(t)
 = q^(1-m) sum_(u:u dot b=0) chi(-u dot a)
       [1+(q-1)t]^(n-wt(H^T u)) [1-t]^(wt(H^T u)).     (36.11)
```

Also #{e:He=s,wt(e)<=r}<=t^(-r)Z_s(t). These identities provide
global dual-code observables for a trial comparison. They do not
solve MCA: Z_s includes coherent witnesses, and replacing all phases
by absolute values can destroy the cancellations needed for a useful
bound. In particular, a coherently explained line may have nearby
codewords at every challenge without any MCA failure. The exclusion
in (36.1) must remain in the final certificate.

### 36.7 The precise remaining core

For nondegenerate syndrome planes, the general pressure target is

```text
sup_(a,b independent) log sum_z Y_(a,b)(z)^theta
   <= log B_M.                                       (36.12)
```

For r<d, this is a pressure bound on the coefficient ratios of small
circuits in the extended parity-check configuration. RS structure
enters through its specific Vandermonde columns; a general-code proof
may require stronger information than distance alone. The Poisson
lift of §35 applies exactly with Z(z)=Y_L(z), and a Guerra comparison
can now use the true-error overlap and the smaller multiplicity budget.

The finite closing condition, after a proved pressure bound, is still

```text
B_M/q + B_L/q + (1-delta)^t <= epsilon_block,           (36.13)
```

with the established extraction and causal/cryptographic conditions.
For the MCA prize, B_M<=q*2^(-lambda) certifies the chosen radius;
matching attacks remain necessary for the sharp frontier.

### 36.8 An intrinsic configuration identity, with no received-word labels

The syndrome quotient permits a further exact reduction. For a
two-dimensional subspace U of F_q^m define a set of projective
directions inside U:

```text
D_r(U) = {one-dimensional subspaces ell of U:
            exists T subset [n], |T|<=r,
            U intersect U_T = ell},
d_r(U)=|D_r(U)|,
B_r(H)=max_(dim U=2) d_r(U),             m>=2.          (36.14)
```

Each U_T is still the span of the actual H-columns on T. The
intersection must be exactly one-dimensional: a support containing
the whole U gives joint explanation, not an exceptional direction.
No independence or generic-position condition is imposed.

**Projective counting identity [P].** For a,b independent, U=span(a,b),

```text
M_(a,b) = d_r(U) - 1[span(b) in D_r(U)].               (36.15)
```

**Proof.** The nonzero vectors a+zb, as z runs through F_q,
represent exactly the q projective directions of U other than span(b).
If an error e yields a bad challenge, its support T satisfies
a+zb in U_T and U not contained in U_T. Thus U intersect U_T is
the represented direction. Conversely, a direction in D_r(U) has a
representative a+zb (unless it is span(b)). Write that vector as He
with support inside T. Its exact support T' may be smaller, but
U_(T') is contained in U_T, so it still cannot contain all of U.
The resulting error witnesses MCA failure. End proof.

For fixed U, the omitted direction span(b) can be chosen arbitrarily
by choosing a basis (a,b). If d_r(U)<q+1 choose an omitted direction
outside D_r(U), obtaining M=d_r(U); if every direction is exceptional,
every affine chart has M=q. Combining with §36.3 gives the exact
per-code formula, for a proper code with m>=2,

```text
epsilon_MCA(C,delta)
 = (1/q) max{1, min(q,B_r(H))},       r=floor(delta*n). (36.16)
```

The 1 is achieved by taking a=0,b!=0: z=0 is a codeword while the
original pair is not jointly explained on all n coordinates. The
rank-one bound shows that this is the largest contribution from
degenerate syndrome lines. For m=1 every line is degenerate, so the
answer is exactly 1/q at every 0<=delta<=1. For m=0 the code is the
whole ambient space and MCA error is zero.

Formula (36.16) holds for any linear code and does NOT require r<d.
That condition was used only for the minimal-circuit correspondence
of §36.4. B_r(H) is invariant under a change of parity-check row
basis. Its definition uses the represented column spans; replacing
that data by dimensions or matroid ranks would require a separate
justification.

The scalar list counterpart on the same configuration is

```text
K_1(C,delta)
 = max_(s in F_q^m) #{e:wt(e)<=r, He=s}.               (36.17)
```

Thus a configuration proof must control two objects: low-weight
error fibers over syndrome POINTS for lists, and transverse error-span
directions in syndrome PLANES for MCA. No representative received
words are needed. The worst-case quantifier has become a uniform
geometric statement about this fixed code; it has not been replaced
by an average over planes.

For 0<epsilon<1 and m>=2, the MCA prize condition is equivalently

```text
1<=q*epsilon  AND  B_r(H)<=q*epsilon.                  (36.18)
```

In particular a proved uniform bound on these projective intersection
counts gives the admissible radius directly; a plane with too many
directions supplies the opposite attack. This is a sharper statement
of the remaining core than merely naming an unknown free energy.
Physics-inspired interpolation must bound (36.14), or the equivalent
true-error pressure, using the represented RS geometry. The exact
identity itself is not a quantitative bound on B_r(H).

### 36.9 Two exact MDS regimes, including a matching algebraic attack

The configuration identity closes some general parameter regimes
symbolically. Suppose C is MDS, with m=n-k and d=m+1, so every m
columns of H are independent.

**One-error regime [P].** If m>=3 and r=1, a two-dimensional U
contains at most two distinct column directions, since three H-columns
are independent. Two directions are achieved by choosing U spanned
by two columns. Therefore B_1(H)=2 and

```text
epsilon_MCA(C,delta)=2/q,       floor(delta*n)=1, m>=3.
                                                               (36.19)
```

If m=2 instead, U is the whole syndrome space and all n column
directions are distinct, giving epsilon_MCA=min(q,n)/q at r=1.
At r=0 the proper-code answer is 1/q, by (36.16).

**Last nontrivial agreement rung [P].** Let m>=2 and

```text
r=m-1,       N=binom(n,m-1)=binom(n,k+1).
```

Each (m-1)-subset T spans a hyperplane U_T. These N hyperplanes are
distinct: if two coincided their union would contain m distinct
columns in a space of dimension m-1, contradicting MDS independence.
Choose a nonzero defining form ell_T with U_T=ker ell_T.

Every noncoherent support of size at most m-1 can be extended to one
of these hyperplanes still avoiding some vector of U. Indeed extend
its independent H-columns to a basis of the syndrome space. The
intersection of the basis hyperplanes containing the original support
span is exactly that span; if U is not contained in that span, at
least one of those hyperplanes does not contain U. Consequently

```text
B_(m-1)(H)<=N,       epsilon_MCA<=min(q,N)/q.            (36.20)
```

This upper bound has a matching construction whenever q>N^2. Consider
the polynomial in the 2m coordinates of a,b

```text
P(a,b)=product_T ell_T(b)
       * product_(T<T') [ell_T(a)ell_(T')(b)
                         -ell_(T')(a)ell_T(b)].        (36.21)
```

Every factor is a nonzero polynomial: distinct hyperplanes have
nonproportional defining forms. Their product is nonzero and has
total degree N+2*binom(N,2)=N^2. The elementary finite-field polynomial
zero bound therefore gives a,b with P(a,b)!=0 when q>N^2.

For that choice all N roots

```text
z_T=-ell_T(a)/ell_T(b)
```

are finite and distinct. At each root a+z_T b lies in U_T, while
b does not. Thus every root is MCA-exceptional. The pair a,b is
independent, because proportional vectors would give equal roots
for all T and N>=2. Surjectivity of H supplies coefficient words
with these syndromes. We have proved the exact worst-case identity

```text
q>N^2  ==>  epsilon_MCA(C,delta)=N/q,
                  floor(delta*n)=m-1.                 (36.22)
```

There is no sampling or generic-position assumption: the polynomial
zero bound proves existence in the stated finite-field regime.

For an MDS code every set of at most k coordinates can be jointly
explained by codewords. Any noncoherent agreement set therefore has
size at least k+1, and it contains a noncoherent (k+1)-subset: choose
k interpolation coordinates and retain one coordinate violating the
joint interpolants. Thus the MCA event saturates once r>=m-1.
Consequently (36.20), and the matching identity (36.22) when q>N^2,
extend to ALL radii with floor(delta*n)>=m-1.

This identifies both what can close and what cannot be guessed:
near the capacity endpoint a code can have N distinct exceptional
directions, despite all its MDS rank constraints. Fixed-slack
polynomial bounds do not automatically remain polynomial with a
uniform exponent when the slack is only 1/n. The field-size condition
q>N^2 also fences this matching construction; it is not asserted to
hold at an arbitrary prize configuration.

**Status.** This gives an exact all-linear-code reduction, resolves the
rank-one syndrome case, identifies nonzero exceptional challenges
with small-circuit coefficient ratios when r<d, and replaces support
certificate entropy by actual list multiplicity. It does not prove
the uniform transverse-circuit pressure estimate (36.12). That is
the substantive arithmetic step still missing from the closing proof.

## 37. A uniform arithmetic bound from spanning-set entropy

**2026-10-26. [P] the finite combinatorial lemma, all-test-size MCA
bound, and parametric budget derived below; [D] connection to existing
paving/shortening work; [C] any stronger bound removing the remaining
exponential entropy cost.** These are paper proofs, not new Lean
theorems. No experiment or prize-result banking is performed.

### 37.1 The dependence inside each exceptional support is not arbitrary

Let C be a linear [n,k] MDS code over F_q, 1<=k<n, and let G be a
k-by-n generator matrix. Fix an integer error budget

```text
0<=r<=n-k-1,       b=n-r>=k+1.
```

For any exceptional z, choose a noncoherent b-point agreement set S
and a codeword p agreeing there with f_1+z f_2. Such a subset exists
by the interpolation argument of §29.1. At least one coefficient word
h has restriction outside the punctured code C|S. If z!=0 use h=f_1;
if z=0 use h=f_2. Form the matrix

```text
A_S = [G|S ; h|S].
```

It has rank k+1, while every k columns are independent because the
G-part already has that property. For any U subset S with |U|>=k+1,

```text
U is noncoherent  <=>  rank(A_S|U)=k+1.                (37.1)
```

Indeed p already explains the folded word throughout S. Explaining h
on U therefore explains both coefficient words there, and conversely.
This is a concrete paving-matroid condition, obtained from the actual
arithmetic witness rather than posited as a statistical model.

### 37.2 A spanning-set lower bound, with an elementary proof

**Lemma [P].** Suppose a rank-R matroid on N elements has every
(R-1)-subset independent. For R<=s<=N, the number of spanning
s-subsets is at least

```text
binom(N-1,s-1).                                       (37.2)
```

**Proof.** Induct on rank and ground-set size, with rank 1 as follows:
choose any nonloop; all s-subsets containing it span, giving the stated
count. If there is a coloop e at rank R>=2, every (R-1)-subset of the
other elements is independent and spans the rank-(R-1) deletion.
Thus exactly the s-subsets containing e span, and their number is
binom(N-1,s-1).

Otherwise delete any element e. Deletion still has rank R and every
(R-1)-subset independent; contraction has rank R-1 and every
(R-2)-subset independent, because adjoining e gives an independent
(R-1)-subset in the original matroid. Spanning s-subsets avoiding e
and containing e therefore number at least

```text
binom(N-2,s-1)+binom(N-2,s-2)=binom(N-1,s-1).
```

For s=N the first count is zero and the contraction argument supplies
the whole-set case; the base N=R is a basis and is immediate. This
completes the induction. The coloop case attains the bound. End proof.

Apply this to A_S, with N=b and R=k+1. Each exceptional challenge has
at least binom(b-1,s-1) noncoherent s-point subcertificates for EVERY
k+1<=s<=b. At s=k+1, this is the lower bound binom(b-1,k) on the
number of bases; it need not equal the full binom(b,k+1).

### 37.3 Count distinct challenges, using all allowed test sizes

Fix any s-subset U of [n] with s>=k+1. The restrictions f_1|U and
f_2|U have syndromes relative to C|U. A noncoherent folded agreement
is one nonzero affine syndrome equation in z, so U can witness at
most one exceptional z. Counting (z,U) incidences gives

```text
M_L binom(b-1,s-1) <= binom(n,s),

M_L <= min_(k+1<=s<=b) binom(n,s)/binom(b-1,s-1).       (37.3)
```

The count is uniform in f_1,f_2 and requires no genericity of the
domain, characteristic, syndrome plane, or disorder. Integer floors
and the bound M_L<=q can be applied to the final right-hand side.

For optimization let A_s=binom(n,s)/binom(b-1,s-1). Then

```text
A_(s+1)/A_s = s(n-s)/[(s+1)(b-s)],
A_(s+1)<=A_s  <=>  s(n-b+1)<=b.                        (37.4)
```

Consequently one minimizing integer is

```text
s_opt = min(b, max(k+1, ceil(b/(r+1)))).                (37.5)
```

An equality in (37.4) may give an adjacent second minimizer. This
provides the whole test-size envelope in closed form, without a census.

In particular the smallest allowed test gives the simple bound

```text
B_pave = binom(n,k+1)/binom(b-1,k),
epsilon_MCA(C,delta) <= B_pave/q,
                       r=floor(delta*n)<=n-k-1.        (37.6)
```

Its optimum is at s=k+1 whenever (k+1)(r+1)>=b. At r=0, (37.5)
instead gives s=n and the one-challenge bound. The exact one-error
result of §36.9 can still beat this envelope, so keep the minimum of
all proved bounds rather than assuming one method dominates everywhere.

The topic overlaps the all-test-size MDS circuit-incidence approach
described in [Chojecki, Shortening Bounds for Reed–Solomon MCA,
ePrint 2026/1463](https://eprint.iacr.org/2026/1463). Its abstract was
consulted; the PDF was unavailable through the web tool. The full
proof of the particular bound (37.3) is supplied here, and no novelty
or equivalence to every bound in that preprint is claimed.

### 37.4 Improvement over the earlier anchor charge

Write

```text
R_bin = binom(n,k)/binom(b,k),       h=b-k.
```

An exact factorial cancellation in (37.6) gives

```text
B_pave = [(n-k)b / ((k+1)(b-k))] R_bin.                 (37.7)
```

The previous §28 bound was (r+1)R_bin. The ratio of the new bound
to that bound is exactly

```text
(n-k)b / [(k+1)(b-k)(r+1)].                            (37.8)
```

For fixed rate rho=k/n and agreement alpha=b/n with rho<alpha<1,
the new prefactor tends to

```text
(1-rho)alpha/[rho(alpha-rho)],
```

whereas the old prefactor grows as (1-alpha)n. Thus this removes a
factor of order n at fixed positive slack. The remaining binomial
ratio still carries the same leading exponential entropy; removing
that is a separate, harder issue.

### 37.5 A finite parametric algebraic certificate

There is an independent MDS bound for any fixed interleaving degree:

```text
K_interleaved(C,delta) <= R_bin.                        (37.9)
```

**Proof [P].** Each candidate tuple agrees with its center on at least
b coordinates. Its binom(b,k) k-point interpolation anchors identify
that tuple uniquely. Distinct tuples cannot share an anchor. There
are only binom(n,k) anchors. End proof. For two-interleaving this is
the B_L required by the extraction bound.

Combining (37.7) with (37.9) gives the proved code-level estimate

```text
epsilon_MCA(C,delta) + K_2(C,delta)/q
 <= [1 + (n-k)b/((k+1)(b-k))] R_bin/q.                 (37.10)
```

It follows that the finite parameter condition

```text
log2 q >= lambda_alg + log2 R_bin
            + log2[1+(n-k)b/((k+1)(b-k))]              (37.11)
```

certifies an algebraic error at most 2^(-lambda_alg). These are
conditions on the chosen configuration, not a distance promise on
the adversary. One may replace B_pave by the optimized (37.3) or
other stronger established bounds before allocating the budget.

Given a proved extraction bridge with its required radius conditions,
a one-block sufficient condition is now explicitly

```text
[1+(n-k)b/((k+1)(b-k))] R_bin/q
    +(1-delta)^t <= epsilon_block.                    (37.12)
```

Causal composition and cryptographic reduction still require their
actual semantic proofs. The counting argument alone does not supply
those protocol hypotheses.

### 37.6 The exponential obstruction is now visible, not hidden

For fixed 0<rho<alpha<1, Stirling's formula gives

```text
log2 R_bin
 = n[H_2(rho)-alpha H_2(rho/alpha)] + O(log n).         (37.13)
```

The coefficient is positive when alpha<1. Hence this envelope cannot
certify a fixed positive relative radius as n grows with log q=o(n).
It can certify configurations with a sufficiently large finite entropy
budget log2 q, and it improves the explicit finite bound, but it does
not establish a general polynomial-n bad-challenge count near capacity.

The physics interpretation is precise: (37.2) is a microcanonical
constraint on the number of witnesses per occupied challenge. It
improves the first-moment normalization. The missing comparison must
also reduce the numerator, using compatibility between different
test supports and their shared circuit ratios. Treating all binom(n,s)
tests as independent possibilities is the residual overcount.

**Status.** This proves a uniform all-MDS MCA envelope and combines it
with a uniform interleaved-list bound to give an explicit finite
algebraic safety condition. It improves the earlier anchor prefactor
but leaves its leading exponential cost. No constant-slack polynomial
bound, full protocol instantiation, or sharp prize answer is claimed.

## 38. A finite closing certificate by shortening, and its exact limitation

**2026-10-26. [P] the shortening transfer, list bound, and finite budget
implications proved below; [D] the stated Johnson-regime MCA theorem;
[C] any stronger estimate needed beyond this certificate's range.**
This supplies a quantitative certificate with no unspecified cavity
loss. It is not a resolution of the sharp prize boundary or of missing
protocol semantics. No experiments are used.

### 38.1 A shortening transfer that preserves the adversarial quantifier

Let C=RS_<k(D), |D|=n, m=n-k, and fix the integer error budget
0<r<=m-1. Let H be a full-rank parity check. For m<=s<=n and each
s-subset J of coordinates define

```text
C_J = {e|J: e in C and e is zero outside J}
    = ker H_J.
```

This is an [s,s-m,m+1] MDS code. For s>m it is monomially equivalent
to ordinary RS_<a on J, where a=s-m: write the polynomials vanishing
outside J as g_(D\J)(X)h(X), deg h<a, and scale each coordinate by
the nonzero value g_(D\J)(x). This scaling preserves agreement,
MCA, and interleaved Hamming distance.

Suppose uniform bounds for these shortened codes are known:

```text
MCA numerator at error budget r <= B_M^loc(s),
maximum two-interleaved list size <= B_L^loc(s).
```

Then the original code satisfies

```text
B_M^glob <= A_s B_M^loc(s),
B_L^glob <= A_s B_L^loc(s),
A_s = binom(n,r)/binom(s,r).                           (38.1)
```

**Proof of the MCA transfer [P].** Fix global syndromes a_0,b_0. Every
H_J has rank m, so choose words g_(1,J),g_(2,J) on J with syndromes
a_0,b_0. For each global exceptional challenge select one error e
from (36.1), with support T of size t<=r. Every J containing T
retains this exceptional challenge for the local line g_(1,J)+z g_(2,J):
the same error works and the same span U_T fails to contain both
syndromes. There are binom(n-t,s-t)>=binom(n-r,s-r) such J. Counting
(challenge,J) incidences gives

```text
M_L binom(n-r,s-r) <= binom(n,s) B_M^loc(s).
```

The ratio of the two binomial coefficients is A_s. The local bound
is uniform, so choosing different syndrome representatives on different
tests does not introduce an adversarial timing assumption.

**Proof of the list transfer [P].** Fix a center and each candidate's
error tuple. Its joint coordinate support has size at most r. Each J
containing that support maps the candidate injectively into the local
list, using a syndrome representative for each component of the center.
The same incidence count applies. This proof works for any fixed
interleaving degree. End proofs.

### 38.2 A local interleaved-list bound with explicit constants

Let s>=m+1, a=s-m, and define

```text
D_s = (s-r)^2-s(a-1) = r^2+s(m+1-2r).
```

If D_s>0, then

```text
B_L^loc(s) <= L_s := s(m-r+1)/D_s.                     (38.2)
```

**Proof [P].** From every candidate tuple select exactly s-r agreement
coordinates. The selected sets for two distinct tuples intersect in
at most a-1 coordinates, by the MDS property of any differing component.
For L candidates let c_i count selected sets through coordinate i.
Then sum_i c_i=L(s-r) and

```text
sum_i c_i(c_i-1)<=L(L-1)(a-1),
sum_i c_i^2 >= L^2(s-r)^2/s.
```

Combining and dividing by L>0 gives L D_s<=s(m-r+1).
The empty-list case is immediate. End proof. The same proof holds
for all fixed interleaving degrees and all characteristics.

### 38.3 The external MCA theorem, with the degree convention repaired

For s>=m+2 set

```text
rho_s=(a-1)/s=(s-m-1)/s,
gamma_s=r/s,
eta_s=1-sqrt(rho_s)-gamma_s,
j_s=max(ceil(sqrt(rho_s)/eta_s),3).
```

Assume eta_s>0, equivalently D_s>0. The local MCA bound is

```text
C_s = s [2(j_s+1/2)^5+3(j_s+1/2)gamma_s rho_s]
                 /[3 rho_s^(3/2)]
         +(j_s+1/2)/sqrt(rho_s).                       (38.3)
```

**[D]** This is [Ben-Sasson–Carmon–Haböck–Kopparty–Saraf,
On Proximity Gaps for Reed–Solomon Codes, Theorem 4.6](https://www.math.toronto.edu/swastik/rs-proximity-gaps-2025.pdf),
specialized to lines (curve degree 1), so B_M^loc(s)<=C_s. The primary
statement on pp. 28–29 was checked. Their code dimension is degree+1;
therefore rho_s uses a-1, not a. The event in that theorem explicitly
excludes joint explanation on the same agreement support. This is
the MCA input, rather than an ordinary proximity-gap substitution.

Small local dimensions can use the elementary bounds from §§36–37;
they are excluded from (38.3) to avoid dividing by rho_s=0.

### 38.4 The finite certificate has no unknown pressure constant

Combining (38.1)--(38.3), for each eligible s,

```text
epsilon_MCA(C,delta)+K_2(C,delta)/q
 <= A_s(C_s+L_s)/q,
    r=floor(delta*n), m+2<=s<=n, D_s>0.                (38.4)
```

Take the minimum over eligible s and the earlier independently proved
certificates. This yields a finite sufficient algebraic condition

```text
log2 q >= lambda_alg
          + log2 A_s + log2(C_s+L_s).                  (38.5)
```

No generic position, random domain, ultrametricity, or unproved trial
pressure appears in (38.5). Its substantive external input is the
identified MCA theorem. All remaining quantities are functions of the
actual integer parameters. The real square roots can be conservatively
bounded if a rational certificate is required.

With the extraction bridge and its radius conditions established for
the actual block, the sufficient target is

```text
E_alg := A_s(C_s+L_s)/q < epsilon_block,

t >= ceil[ ln(1/(epsilon_block-E_alg))
                     /(-ln(1-delta)) ].               (38.6)
```

Here 0<delta<1; endpoint cases are separate. A causal composition
theorem and the commitment/Fiat–Shamir reduction must still be applied
to their actual protocol. Equation (38.6) closes the numerical part
of that implication WHEN its parameter inequality holds; it does not
prove it holds at every proposed prize radius.

### 38.5 The largest admissible shortening and the entropy exponent

The local Johnson condition has a simple integer form:

```text
D_s = r^2-s(2r-m-1)>0.                                (38.7)
```

When 2r<=m+1 it holds for every positive s. When 2r>m+1 it requires
s<r^2/(2r-m-1), a strict inequality. Thus the admissible test sizes
are explicit; one should optimize the finite expression, since C_s
grows as this local boundary is approached.

For fixed rate rho=k/n and relative error delta=r/n, write s=sigma*n.
Ignoring only lower-order integer terms, the local condition is

```text
delta^2+sigma(1-rho-2delta)>0.
```

Above the unique-decoding radius and below capacity, the limiting
largest shortening fraction is

```text
sigma_J(rho,delta)=delta^2/[2delta-(1-rho)].             (38.8)
```

Above the original Johnson radius J(rho)=1-sqrt(rho), this lies
strictly between delta and 1. For a fixed strictly admissible sigma,
the local constants C_s,L_s have only polynomial dependence on n,
while

```text
log2 A_s
 = n[H_2(delta)-sigma H_2(delta/sigma)]+O(log n).        (38.9)
```

Approaching sigma_J from below gives the infimal exponential rate

```text
Psi_rho(delta)
 = H_2(delta)-sigma_J H_2(delta/sigma_J).                (38.10)
```

The boundary itself is not an admissible local-Johnson test; finite
certificates use (38.3)--(38.7) with positive margin. The rate is zero
at the original Johnson boundary and positive beyond it. Therefore
a positive usable budget proportional to n can buy a fixed post-Johnson
radius. When (log q-lambda)/n tends to zero, this argument alone
cannot certify a fixed positive improvement beyond Johnson.

This is consistent with the shortening strategy described in
[ePrint 2026/1463](https://eprint.iacr.org/2026/1463); it is not a claim
of a new resolution of that work's remaining frontier.

### 38.6 How close this gets to a closing proof

This replaces an unspecified comparison remainder by a complete finite
certificate wherever (38.5) holds. It also locates a genuine failure
of the method: beyond Johnson, treating successful shortenings through
the incidence factor A_s costs positive exponential entropy. A stronger
physics comparison would need to control correlations BETWEEN these
tests well enough to reduce that cost, not merely re-express it as a
free energy.

For the sharp prize the remaining requirement is still an upper bound
meeting q*2^(-128) at the candidate grid rung, together with a matching
attack at every larger rung. We have not proved that this certificate
meets the candidate rung. It would be incorrect to call the sharp
problem solved merely because the budget now has a closed formula.

**Status.** The finite shortening transfer is proved here and the
external MCA input is identified with explicit constants. This gives
a sufficient finite safety certificate, conditional only on the
specified numerical inequalities and the protocol's semantic reductions.
No general closing proof of the prize or a new production-STARK
instantiation is claimed.

## 39. A genuinely closed general regime: exact MCA numerator and a sharp grid frontier

**2026-10-26. [P] the upper bound, matching attack, and restricted-regime
frontier proved below.** This closes a general regime rather than
declaring the outstanding near-capacity prize solved. It extends the
calculation of §29.3 to arbitrary linear codes using minimum distance.
No numerical experiment or prize-result banking is involved.

### 39.1 Exact theorem for every linear code below one third of its distance

Let C be a proper linear code of length n and minimum Hamming distance
d, and fix an integer 1<=r<n with 3r<d. Suppose q>=r+1. Then, at every
radius with floor(delta*n)=r,

```text
epsilon_MCA(C,delta)=(r+1)/q.                          (39.1)
```

The r=0 proper-code value is 1/q, as already proved in §36.8.

**Upper bound [P].** Fix a line and select one noncoherent error
e_z of weight <=r for each exceptional challenge z. For three
distinct challenges x,y,z, the vector

```text
(y-z)e_x+(z-x)e_y+(x-y)e_z
```

has zero syndrome, so it belongs to C. Its weight is at most 3r<d,
so it is zero. If there are at least two exceptional challenges,
interpolate their errors as e_z=A+zB. The triple identity forces
the same representation for every selected error. For exactly two
it holds directly; at most one is already within the claimed bound.

Let J={i:(A_i,B_i)!=(0,0)} and h=|J|. Each coordinate in J vanishes
for at most one challenge. Each selected error has at least h-r
zero coordinates in J. It also has at least one: if its exact support
were all of J, then the original coefficient syndromes HA,HB would
both be represented on that support, giving joint explanation and
contradicting noncoherence. Therefore

```text
M_L max(1,h-r)<=h.
```

If h<=r, this gives M_L<=r. If h>r, then
h/(h-r)=1+r/(h-r)<=r+1. This proves M_L<=r+1 without MDS, field
genericity, or an overlap hypothesis.

**Matching attack [P].** Choose r+1 coordinates J. Their parity-check
columns are independent: a dependence would give a nonzero codeword
of weight at most r+1<d. Choose distinct alpha_i in F_q for i in J,
and define words supported on J by

```text
f_1(i)=-alpha_i,       f_2(i)=1,       i in J.
```

At z=alpha_i the folded word is zero at coordinate i and has exact
error support J\{i}, of weight r, relative to the zero codeword.
The syndrome Hf_2 is not in the span of the H-columns on J\{i},
by independence on J. Hence this support is noncoherent. These
r+1 distinct challenges attain the upper bound. End proofs.

### 39.2 The strict distance restriction matters even for RS codes

The result cannot be extended to 3r=d using only these hypotheses.
For an MDS code of codimension 2, d=3, r=1, §36.9 gives

```text
epsilon_MCA=min(q,n)/q,
```

which can be much larger than 2/q. Taking the ordinary full-domain
RS code with n=q and dimension q-2 gives error 1 at this endpoint.
This is a direct consequence of the projective counting identity,
not a sampling argument. Its rate tends to 1; it is not presented
as an attack on the fixed rates in the prize menu.

Thus the proof really uses exclusion of nonzero codewords on three
error supports. Beyond that point, their dependence circuits cannot
be discarded, and the represented RS geometry becomes essential.

### 39.3 A sharp MCA grid answer when the budget lies in this regime

Fix lambda>0 and put

```text
B=floor(q*2^(-lambda)).
```

Suppose 1<=B<n and 3B<d. Since B<q, the matching construction is
available for r<=B. Equation (39.1), together with the r=0 case,
shows that the largest admissible integer error budget is exactly

```text
r_star=B-1.                                          (39.2)
```

Indeed every r<=B-1 has numerator r+1<=B<=q*2^(-lambda), whereas
r=B has numerator B+1>q*2^(-lambda). Monotonicity makes all larger
radii unsafe. On the radius grid {j/n}, the answer is (B-1)/n.
For arbitrary real/rational radii the admissible set has supremum
B/n, and that endpoint itself is unsafe; this is exactly why the
grid and supremal conventions must be distinguished.

For an MDS code the condition is 3B<=n-k. This is a complete sharp
MCA answer in that parameter regime, including the attack direction.
It does not cover configurations for which B is much larger than
the code redundancy, including the main large-field prize window.
It also does not determine the separate list-prize frontier.

### 39.4 A completely explicit arithmetic-and-query safety bound

In the same regime, 2r<d ensures every interleaved list at radius
delta has at most one candidate: two distinct tuples would give a
nonzero component difference of weight at most 2r<d. The maximum
list size is therefore exactly 1. Consequently

```text
epsilon_MCA(C,delta)+K_2(C,delta)/q <= (r+2)/q.         (39.3)
```

For an actual block satisfying the extraction theorem, its knowledge
error is bounded by

```text
epsilon_block <= (r+2)/q+(1-delta)^t.                  (39.4)
```

For a desired epsilon>(r+2)/q and 0<delta<1, a sufficient query count is

```text
t >= ceil[ ln(1/(epsilon-(r+2)/q)) /(-ln(1-delta)) ].   (39.5)
```

There is no unknown cavity moment, pressure constant, or list estimate
in this arithmetic calculation. Its radius and field-budget conditions
are explicit configuration conditions. The actual extractor,
composition, and cryptographic reductions must still connect it to
false-statement acceptance for the chosen protocol.

**Status.** The MCA numerator and its restricted grid frontier are
proved with matching attacks in the regime 3r<d. This supplies a
closed general benchmark and a conservative safety certificate. The
large-field near-capacity prize remains outside this theorem.

## 40. The spin-glass and graph-theory formulation: colored circuits and a relative Potts partition function

**2026-10-26. [P] exact factor-graph, circuit, and partition identities
proved below; [D] the graph/Potts connection; [C] a uniform inequality
strong enough for the outstanding prize window.** No family partition,
random code ensemble, or ultrametric premise is required.

### 40.1 The factor graph has actual arithmetic spins and interactions

For C=ker H, take q-ary spins e_1,...,e_n and a challenge spin z.
Each row a of H is an interaction factor enforcing

```text
sum_i H_(a,i)e_i = a_0(a)+z b_0(a).
```

The Hamming energy is sum_i 1[e_i!=0]. The interaction incidence graph
is the bipartite factor graph of the nonzero H_(a,i). The matrix is
fixed; its entries are the actual finite-field interaction coefficients.
An RS matrix can be dense and its row-basis changes alter the drawing
without altering the code. Thus ordinary graph degree or graph girth
is not an invariant substitute for the arithmetic dependencies.

Let Z_z(beta) sum exp(-beta*wt(e)) over syndrome-correct errors whose
exact support does NOT jointly explain the coefficient syndromes.
For beta>=0,

```text
Y_L(z) <= exp(beta*r) Z_z(beta),
M_L <= exp(theta*beta*r) sum_z Z_z(beta)^theta.          (40.1)
```

This is an exact constrained-spin pressure bound. Its zero-temperature
low-weight sector is the MCA event; it is not the unfiltered spin
partition function. Coordinate energy and linear checks are local in
the factor-graph representation, while the joint-explanation exclusion
must also be preserved or encoded in auxiliary state.

### 40.2 Quotienting the syndrome plane gives the circuit hypergraph

Fix a two-dimensional syndrome subspace U and let P_U be a linear map
with kernel U. Put

```text
H_bar=P_U H,
C_U=ker H_bar,
C subset C_U,       dim C_U=dim C+2.
```

Assume r<d(C). For every circuit T of the represented column matroid
of H_bar with |T|<=r, choose a circuit vector e_T, unique up to nonzero
scale. The original H-columns on T are independent, so

```text
H e_T != 0,       H e_T in U,
color(T)=span(H e_T), a projective direction in U.      (40.2)
```

The coordinate set [n] is the vertex set of a circuit hypergraph;
its hyperedges are these minimal supports, colored by syndrome
directions. This use of a hypergraph is necessary in general: a
linear matroid circuit is not automatically an ordinary graph cycle.

**Exact graph-count identity [P].**

```text
D_r(U) = {colors of H_bar-circuits of size <=r}.        (40.3)
```

**Proof.** If an error support T witnesses a transverse intersection,
H_T is injective and U intersect span(H_T) is one-dimensional. Thus
ker(H_bar|T) has dimension one, generated by the actual error with
all coordinates nonzero. No proper subset is dependent, so T is a
circuit. Conversely a circuit of size <=r has a one-dimensional
kernel after projection and an injective original H_T. Its original
syndrome is nonzero and spans exactly the transverse intersection.
End proof. A non-minimal support witnessing a direction can first
be reduced to the exact support of an error, as in §36.8.

MCA is therefore a count of distinct colors in short circuits of a
rank-two quotient of the code's represented matroid. Counting all
circuits without their colors is generally an overcount.

### 40.3 Distance becomes a hierarchy of graph exclusion rules

**Same-color rule [P].** For distinct circuits T,T' of the same color,
rescale their vectors so H e_T=H e_(T'). Their difference is a nonzero
codeword, since distinct minimal supports cannot give proportional
vectors. Hence

```text
|T union T'|>=d(C),
|T intersect T'|<=|T|+|T'|-d(C).                       (40.4)
```

In particular there are no repeated colors among size-<=r circuits
when 2r<d. Above that radius (40.4) supplies a packing constraint on
the replica supports of EACH color.

**Three-color rule [P].** Three pairwise different colors in U have
a linear syndrome relation with all three coefficients nonzero.
The corresponding error-vector relation is either zero, or a nonzero
codeword supported on the union of the three circuits. In the latter
case the union has size at least d. When 3r<d only the zero relation
is possible, recovering the exact pencil proof of §39.

**Higher-rank rule [P].** If t>=3 circuit/error vectors in C_U are
linearly independent and J is their joint support, their span contains
a subspace of C of dimension at least t-2. Therefore

```text
|J|>=d_(t-2)(C),                                      (40.5)
```

where d_j(C) is the minimum support size of a j-dimensional subcode.
For an MDS code, d_j(C)=n-k+j, yielding |J|>=n-k+t-2.
This MDS identity follows directly from
dim{c in C:supp(c) subset J}=max(0,|J|-(n-k)).

These are concrete constraints on the circuit hypergraph, not claims
that it is a random graph or a lattice. A graph/replica bound can use
the whole hierarchy instead of retaining only pairwise distances.
The inequality alone does not bound how many colors coexist.

### 40.4 A relative Tutte/Potts identity, proved directly

For any linear code D=ker A define its Hamming partition polynomial

```text
W_D(t)=sum_(e in D) t^(wt(e)).
```

For 0<=t<=1, expanding each coordinate factor as
t+(1-t)1[e_i=0] proves

```text
W_D(t)=sum_(T subset [n]) t^|T|(1-t)^(n-|T|)
                            q^(|T|-rank(A_T)).        (40.6)
```

Indeed the term indexed by T allows nonzero entries only in T,
and that shortened kernel has q^(|T|-rank(A_T)) elements.

The [multivariate Tutte/Potts formalism for matroids](https://arxiv.org/abs/math/0503607)
uses the partition polynomial sum_T q^(-rank(A_T)) product_(i in T)v_i.
Equation (40.6) is its specialization with v_i=qt/(1-t), multiplied
by (1-t)^n, for 0<t<1. We use the matroid version; planarity or an
ordinary graphic representation has not been established for RS.

For the rank-two extension C subset C_U, define

```text
Delta_U(T)=rank(H_T)-rank(H_bar_T)
          =dim(U intersect span(H_T)) in {0,1,2}.
```

Subtracting the two exact partition identities gives

```text
W_(C_U)(t)-W_C(t)
 = sum_T t^|T|(1-t)^(n-|T|)
       q^(|T|-rank(H_T)) [q^(Delta_U(T))-1].            (40.7)
```

For MDS codes the ordinary rank is min(|T|,n-k), so all dependence
on the adversarial plane is concentrated in the rank-defect profile
Delta_U(T). The subtraction removes the original-code configurations;
it is a relative partition function, rather than an unconstrained
ground-state count. It has nonnegative coefficients as a difference
of weight enumerators because C is a subcode of C_U.

### 40.5 Below unique decoding the graph partition counts colors exactly

Assume 2r<d. First suppose U is not contained in span(H_T) for ANY
|T|<=r. Then every nonzero weight-<=r vector of C_U has nonzero
syndrome and is a transverse circuit vector. Its direction determines
it up to scale by (40.4). Consequently

```text
d_r(U) = (1/(q-1)) sum_(j=1)^r [t^j]
                              (W_(C_U)(t)-W_C(t)).    (40.8)
```

For 0<t<=1 this also gives the upper certificate

```text
d_r(U) <= [W_(C_U)(t)-W_C(t)] /[(q-1)t^r].             (40.9)
```

The remaining coherent-plane case is controlled separately. If
U subset span(H_(T_0)) with |T_0|<=r, every syndrome in U has an
error representative on T_0. Any other weight-<=r representative
would differ by a codeword of weight <=2r<d, so it is the same.
All short errors thus lie in a two-dimensional error space supported
on at most r coordinates. A transverse circuit direction must set
at least one coordinate of its joint support to zero; each coordinate
vanishes on at most one projective direction. Hence d_r(U)<=r.

Thus the relative Potts polynomial plus this coherent-plane exception
gives an exact route to the MCA count below unique decoding. An upper
bound on the polynomial must still be proved; having a partition
identity is not an evaluation algorithm or a numerical certificate.

### 40.6 Above unique decoding: the colored circuit pressure is essential

For r<d let N_ell be the number of short H_bar-circuits of color ell.
Then the exact target for each U is

```text
d_r(U)=#{ell:N_ell>0},
F_U(theta)=sum_ell N_ell^theta,
d_r(U)<=F_U(theta),       theta>0.                     (40.10)
```

When 2r<d, every N_ell is at most one, so the fractional moment is
unnecessary. When 2r>=d, several error configurations can carry the
same color, subject to (40.4)--(40.5). The physical multiplicity then
has to be separated from challenge occupancy. This is the reason to
use replica moments here; no thermodynamic RSB transition is asserted.

The uncolored Tutte specialization alone does not perform that
separation. A successful graph-theoretic upper certificate must retain
color compatibility, or otherwise bound the resulting overcount. The
Poisson lift and comparison from §§33–35 apply to this colored pressure
without assuming that the physical states form families.

The uniform safety objective is to bound the color count (or F_U)
over every syndrome plane U by the available numerator budget.
For the MCA prize that budget is q*2^(-128); the protocol additionally
pays the list, query, composition, and compilation terms already stated.

**Status.** The problem is now an exact constrained-spin model and a
colored-circuit hypergraph problem. Distance supplies exclusion rules,
and the unique-decoding regime admits a relative Tutte/Potts expression.
No graph inequality has yet been proved that controls the colored
pressure throughout the outstanding near-capacity prize window.

## 41. Use the horizon and prime fine structure without a family-classification hypothesis

**2026-10-26. [D] repository reconciliation; [P] the aggregate counting
implication and obstruction-cover formulation below; [C] their missing
quantitative estimates.** This follows the user's correction: the
campaign has already exposed fine structure, including horizon
sporadics and prime accidents. Rephrasing it as graph theory does not
identify or eliminate those obstructions.

### 41.1 What is already known, and what must not be restarted

The syndrome-plane geometry of §§36 and 40 is already present in
[round note §227](PRIZE_PROOF_O026_20260902.md). Its restatement here
connects it to spin-system notation; it is not a newly discovered
reduction of the repository's open problem.

The [conditional note §9.45](CONDITIONAL_THEOREM_20261022.md) explicitly
separates the all-complex-lines extremal problem from nonflat reduction
at a prime. Its lifting statement applies to simultaneous incidence
data, not arbitrary coefficient-by-coefficient lifts. The earlier
sporadic analyses, including §§9.37–9.44 and round-note §§198–225,
show why a sub-horizon pattern or a list of named families is not
an exhaustive upper bound. The horizons and sporadic sectors differ
between window types; there is no single universal onset to assume.

The status in STATE and [round-note §§230–232](PRIZE_PROOF_O026_20260902.md)
also matters: bounded full associate classes are retracted. What the
attack direction currently needs is a bound on FULLY COMPATIBLE
associates, with the support and exponent constraints retained.
Windowed counts, log-lattice volume estimates, and a uniform
anti-concentration assumption cannot be substituted for that result.

### 41.2 An aggregate characteristic-zero term must include all sporadics

For the fixed smooth code parameters let B_0 be a proved upper bound
on the number of distinct exceptional directions of EVERY syndrome
plane over the characteristic-zero algebraic closure. It includes
every isolated sporadic incidence and every positive-dimensional
configuration that contributes. No hypothesis that named families
exhaust the configurations is built into this definition.

Known explicit configurations give lower bounds on B_0. They are
mandatory checks on any trial pressure, not an automatic formula for
the maximum. A valid global upper certificate may use fold records,
rank defects, carry equations, or a transfer operator without solving
for its individual extremizers. Its scope must still cover every
boundary state reachable at and beyond the relevant horizon.

This is where the spin-glass method can help: certify the total
constrained pressure while retaining the actual arithmetic overlap
data. It cannot replace B_0 by the pressure of a random plane.
In particular §227's MDS-universal first two INCIDENCE moments do
not distinguish the competing configurations. This is a statement
about those specified moments, not a proof that every possible
two-replica observable is uninformative.

### 41.3 Prime accidents require simultaneous lifting, not independent witness lifts

Fix a prime ideal mathfrak_p of the integral cyclotomic model and
a plane U over its residue field. For each exceptional direction choose
one actual witness support, and keep the full rank and distinctness
conditions. A collection of these chosen incidences is called liftable
if its SIMULTANEOUS point lies in the special fiber of the generic-fiber
closure, in the sense of §9.45. The closure is taken in a chart/open
locus retaining the needed nonzero minors and distinct directions.

Let tau_p(U) be the minimum number of directions to delete so that
the remaining chosen incidence collection is simultaneously liftable;
one may minimize over the initial choices of one witness per direction.
Deleting all directions is allowed. By the lifting lemma, the remaining
distinct directions lift together to a single characteristic-zero plane.
Consequently, if B_0 is a uniform characteristic-zero bound,

```text
d_r(U)<=B_0+tau_p(U),
sup_U d_r(U)<=B_0+A_p,
              provided sup_U tau_p(U)<=A_p.            (41.1)
```

**[P]** The first inequality counts the liftable directions using
B_0 and then restores at most tau_p(U) deleted directions. The
second takes the supremum. This is a sufficient aggregate architecture;
it does not itself bound tau_p.

Individual incidences might lift to different characteristic-zero
planes. That does NOT imply (41.1) with zero deletion cost. The
simultaneous condition is essential. Sporadic incidences that already
exist in characteristic zero belong in B_0, not automatically in A_p.

Generic flatness supplies a finite exceptional set of primes for
fixed parameters, as the conditional note proves. It does not supply
a useful value of A_p at a named cryptographic prime. Average-prime
norm estimates do not prove the needed named-prime inequality.

### 41.4 A precise graph meaning for the prime contribution

For any fixed witness choices, form a hypergraph whose vertices are
the exceptional directions. Its edges are the inclusion-minimal
collections which fail simultaneous lifting at mathfrak_p. Liftability
is hereditary under forgetting incidences. Therefore deleting a vertex
set restores liftability exactly when it hits every obstruction edge.
For these witness choices the deletion number is the integral vertex
cover number of this obstruction hypergraph.

This gives a graph-theoretic route to bounding A_p, without a list of
accident families. For example, if a maximal matching of obstruction
edges has union V_*, then V_* hits every obstruction edge. Hence

```text
tau_p(U)<=|V_*|.
```

If edge sizes are uniformly at most R and the matching number is at
most v, this yields tau_p(U)<=R*v. Neither a bounded R nor a small
matching number is assumed here; horizon sporadics make such assertions
substantive. A fractional-cover lower bound cannot be used as an upper
bound on the required integral deletion cost without a proved rounding
or explicit covering construction.

The arithmetic content is to constrain these obstruction hyperedges
using the actual elimination ideals, valuations, and fold/carry records.
This formulation organizes a possible bound; it is not a quantitative
prime-accident theorem by itself.

### 41.5 Keep the attack and safety inequalities in the right direction

For a certificate map with fiber sizes m_gamma and total certificate
count N, its collision count is E_2=sum_gamma m_gamma^2. Cauchy–Schwarz
gives

```text
#{gamma:m_gamma>0}>=N^2/E_2.                           (41.2)
```

Thus an upper bound on compatible sharing can strengthen an ATTACK
by guaranteeing many distinct values. That is the role of (D0).
It is not, on its own, an upper bound on the number of bad challenges.
Conversely a large collision count does not force a small image:
one large fiber can coexist with many singleton fibers.

The safety direction requires a global occupied-count majorant or
pressure bound. The fractional/Poisson constructions in this note
give valid languages for that task, but the compatible-associate
attack estimate cannot be relabeled as its missing upper certificate.

### 41.6 The corrected global target

Subject to a proved B_0 and named-prime deletion bound A_p, and using
the rank-one exception of §36.8, a sufficient MCA budget is

```text
max(1,B_0+A_p)<=q*epsilon_MCA_target.                   (41.3)
```

For a protocol with its independently proved list budget B_L, the
algebraic-and-query sufficient condition is

```text
[max(1,B_0+A_p)+B_L]/q+(1-delta)^t<=epsilon_block.      (41.4)
```

All sporadic characteristic-zero contributions must be included in
B_0 and all simultaneous-lift failures in A_p. No fixed-family
classification is required. Both quantitative estimates remain open
at the outstanding configurations. A fold-scale comparison is useful
only if its states retain the actual boundary/carry data and its
pressure bound is uniform over those states; reducing to named
families or a random-plane approximation would lose the point of
the repository's fine-structure results.

**Status.** The revised direction uses the existing horizon/sporadic
and prime-accident separation as inputs to a global bound. The graph
and spin language is a certificate framework, not evidence that those
two open estimates have been supplied. No new safety threshold or
prize resolution is claimed.

## 42. A statistical parametric route that preserves worst-case safety

**2026-10-26. [P] finite distribution, tail, and nested-pressure
identities; [C] the arithmetic bounds on these observables.** This
formulates an alternative to classifying individual families. The
statistics below refer to the actual fixed code and specified field,
not to a fitted random-code model or an average over primes.

### 42.1 Put a distribution on all syndrome planes of the fixed code

Fix H over F_q, rank m>=2, and the integer error budget r. Sample U
uniformly from the finite Grassmannian Gr(2,F_q^m). Let

```text
X(U)=d_r(U),
N_planes = ((q^m-1)(q^(m-1)-1))/((q^2-1)(q-1)).
```

X is the exact occupied-direction count of §36.8. It includes every
configuration over the named field, including horizon sporadics and
prime-specific effects. The randomness here is a proof device over
a finite set of adversarial configurations; safety still asks for
max_U X(U), not its expectation.

For a desired MCA error epsilon with 0<epsilon<1, put B=floor(q*epsilon).
When B>=1, the exact target is max_U X(U)<=B. The distributional
criterion is

```text
Pr_U[X(U)>=B+1] < 1/N_planes
   ==> max_U X(U)<=B.                                 (42.1)
```

**Proof [P].** If a violating plane existed, its probability under
the uniform distribution would be at least 1/N_planes. End proof.
This is the exact step that turns a sufficiently strong statistical
bound into a worst-case certificate.

### 42.2 Finite tail inequalities specify the required strength

For t>0 define the actual log moment-generating function

```text
Psi_r(t)=log E_U exp(t X(U)).
```

Chernoff's inequality and (42.1) give the sufficient condition

```text
t(B+1)-Psi_r(t)>log N_planes.                         (42.2)
```

Equivalently, an upper bound on the GLOBAL partition sum
sum_U exp(t X(U)) strictly below exp(t(B+1)) excludes every violating
plane. This is a parametric free-energy upper-bound problem, not a
classification of its maximizing configurations.

An integer-moment alternative retains the distinct-direction constraint.
For 1<=h<=B+1,

```text
N_planes * E_U binom(X(U),h) < binom(B+1,h)
   ==> max_U X(U)<=B.                                 (42.3)
```

**Proof [P].** A single plane with X>=B+1 contributes at least
binom(B+1,h) to the sum over planes. End proof. The moment counts h
DISTINCT exceptional directions on the SAME plane. Expanding it via
supports must preserve those distinctions and the compatibility of
their circuit coefficients. Replacing it by independent support
events would change the moment being bounded.

These criteria do not claim that a low-order moment bound suffices.
The MDS-universal incidence moments recorded in §227 are a known
warning against that substitution.

### 42.3 The entropy price of upgrading an average to a maximum

The outer configuration entropy is

```text
log2 N_planes = (2m-4)log2 q + O(1).                   (42.4)
```

For example, at m=128 and log2 q near 255 this leading term is
64,260 bits. This is an illustration of the formula, not a measured
tail estimate or an identification with any other census's entropy.
A rigorous statistical proof must beat this configuration entropy
through a sufficiently strong tail bound, or reduce the search entropy
using a proved structural compression. A typical-plane result does
not do that automatically.

### 42.4 Two temperatures separate witness multiplicity from worst-case selection

For r<d(C), let N_ell(U) be the physical short-circuit multiplicity
of color ell from §40, and put

```text
F_U(theta)=sum_ell N_ell(U)^theta,       theta>0,
Z_out(beta,theta)=sum_U F_U(theta)^beta,       beta>0.
```

The inner small-theta parameter counts occupied colors rather than
duplicate circuit witnesses. The outer large-beta parameter selects
the worst plane. These are different roles; neither parameter is
an analytic continuation assumption in this finite definition.

Suppose an independent scalar list bound K_1 is available. For each
projective direction choose any nonzero representative syndrome.
Its circuit vectors correspond to a subset of nearby codewords, so
N_ell(U)<=K_1. Thus, with B_r=max_U X(U),

```text
B_r <= Z_out(beta,theta)^(1/beta)
    <= N_planes^(1/beta) K_1^theta B_r.                (42.5)
```

**Proof [P].** For each U, X(U)<=F_U(theta)<=K_1^theta X(U).
Take the maximum, then bound the finite beta-norm between its largest
entry and N_planes^(1/beta) times that entry. The empty-color case is
immediate. End proof.

The total logarithmic approximation cost is at most

```text
(log2 N_planes)/beta + theta log2 K_1.                 (42.6)
```

Hence a family-free parametric theorem of the form

```text
Z_out(beta,theta)<=B^beta                             (42.7)
```

certifies B_r<=B directly. A small finite approximation cost can be
ensured by choosing beta and theta using (42.6), but choosing the
parameters does not evaluate the partition sum. In particular the
large outer entropy may require a large beta or strong direct tail
control; a generic low-order replica calculation does not close it.

### 42.5 Statistical profiles can retain fine structure without named families

Let A(U) be any FINITE, exhaustive profile computed from actual
incidence data, such as specified rank defects and fold/carry records.
Write N_a for the number of planes with profile a. If proved bounds
on the conditional moment-generating functions are available,

```text
E[exp(t X)|A=a]<=M_a(t),
```

then the sufficient global certificate is

```text
sum_a N_a M_a(t) < exp(t(B+1)).                        (42.8)
```

The profiles need not classify extremizers or correspond to named
families. They must cover every plane, and both their populations
and conditional bounds must be certified. A profile omitting the
first horizon sporadics or mod-prime rank drops would not be exhaustive.
Likewise parameters fitted from samples cannot replace the displayed
inequalities in a soundness proof.

This is where the established fine structure can improve the statistical
model: it constrains admissible profiles and their correlations. The
same-prime distribution includes prime accidents intrinsically; if
characteristic-zero comparison is used instead, §41's simultaneous
lifting cost must be included explicitly.

### 42.6 The resulting research target

The proposed direction is a proved parametric upper bound on the
actual tail or on Z_out, using the fixed code's rank, carry, and
prime-valuation constraints. Any convenient trial model is acceptable
only with a comparison in the required upper-bound direction. Family
identification is optional; complete configuration coverage is essential.

Once (42.2), (42.3), or (42.7) certifies B_r<=B with B>=1, §36.8
gives the MCA error budget. The independently proved list bound and
protocol query/composition/compilation estimates then apply. Sharpness
for the prize still requires attacks above the proposed frontier.

**Status.** A statistical parametric approach is mathematically viable
without a family classification. The exact finite criteria and both
entropy costs are explicit. The required arithmetic tail/free-energy
upper bound remains to be proved; no sampled distribution or physical
ansatz is being asserted as that bound.

## 43. Compute the statistical observable: replica moments as a block-rank partition sum

**2026-10-26. [P] exact moment formulas, positive comparison, and rank-tail
identities proved below; [C] the quantitative arithmetic rank-tail
estimate.** This turns §42's proposed statistical bound into concrete
finite-field matrices, with no classification of extremizing families.
No experiments or new Lean assertions are used.

### 43.1 A projective frame removes redundant replica parameters

Fix H of rank m>=2 and 1<=r<d(C). Initially let T_1,...,T_h be
r-subsets, r<m, and put K_i=span(H_(T_i)). Let Q_i be a full-row-rank
matrix with kernel K_i. For h>=3 ordered distinct projective directions
on a two-plane, choose the frame

```text
lambda_1=0,       lambda_2=1,       lambda_3=infinity.
```

The remaining lambda_4,...,lambda_h are distinct field elements outside
{0,1}. A pair (a,b) represents the syndromes a, a+b, b, and
a+lambda_i b respectively. Each ordered projective configuration
has exactly q-1 such framed bases, differing by common scalar.

Its linear constraints have block matrix

```text
R_T(lambda) = [ Q_1       0       ]
              [ Q_2       Q_2     ]
              [ 0         Q_3     ]
              [ Q_4       lambda_4 Q_4 ]
              [ ...       ...     ].
                                                               (43.1)
```

Let V=ker R_T, D=dim V=2m-rank R_T. For each i let V_i be its
subspace where a,b BOTH lie in K_i; those are the coherent solutions
for that test. Write D_i=dim V_i. More generally D_J is the dimension
after imposing coherence for every i in J. All these dimensions are
ranks of explicitly stacked matrices over the specified field.

**Exact count [P].** The number of transverse framed solutions is

```text
N_T(lambda)=|V minus union_i V_i|
          =sum_(J subset [h]) (-1)^|J| q^(D_J),
D_empty=D.                                           (43.2)
```

Every such solution has a,b independent. If they were dependent,
any nonzero tested syndrome would force both into its K_i, while
at most one of the distinct tested syndromes can be zero. Thus it
cannot pass all the noncoherence conditions. The frame really
parametrizes planes, without a separate rank-one subtraction.

### 43.2 Exact incidence moments and a finite safety criterion

Let w_U(ell) count r-subsets T with U intersect K_T=ell. Define

```text
M_h^inc = sum_U sum_(A subset P(U), |A|=h)
                            product_(ell in A) w_U(ell).
```

In the MDS regime r<m, every exceptional direction has such an
r-subset representative: extend a smaller support inside a basis
hyperplane still avoiding the other direction of U. Hence

```text
sum_U binom(d_r(U),h) <= M_h^inc.
```

The frame counting above gives exactly, for 3<=h<=q+1,

```text
M_h^inc
 = 1/[h!(q-1)] sum_(T_1,...,T_h)
     sum_(lambda_4,...,lambda_h distinct, outside {0,1})
                                N_T(lambda).          (43.3)
```

There is no remaining random-plane approximation or a sum over
individual named families. The factor h! converts ordered directions
to unordered h-subsets; q-1 removes the common basis scalar.

For a target integer B>=1 and 3<=h<=B+1, the strict inequality

```text
M_h^inc < binom(B+1,h)                                (43.4)
```

excludes any plane with more than B exceptional directions, by §42.2.
This is sufficient; failure of this moment certificate is not an attack.

### 43.3 The first explicit higher-order arithmetic statistic

For h=3 and all |T_i|=r, set

```text
u=dim(K_1+K_2+K_3),
d_ij=dim(K_i intersect K_j),
c=dim(K_1 intersect K_2 intersect K_3).
```

Directly counting the coherent subspaces in (43.2) yields

```text
N(T_1,T_2,T_3)
 = q^(3r-u)
   -q^(d_12+d_13)-q^(d_12+d_23)-q^(d_13+d_23)
   +q^c [q^d_12+q^d_13+q^d_23] -q^(2c).              (43.5)
```

**Proof [P].** Before exclusions, choose a in K_1 and b in K_3
with a+b in K_2; this solution space has dimension 3r-u.
Coherence for test 1 has dimension d_12+d_13, and similarly for
tests 2 and 3. Coherence for tests i,j has dimension d_ij+c;
coherence for all three has dimension 2c. Inclusion–exclusion gives
the formula. End proof.

For MDS columns,

```text
u=min(m, |T_1 union T_2 union T_3|),
d_ij=max(2r-m, |T_i intersect T_j|).
```

Those quantities are fixed by ordinary support data. The triple
intersection c contains additional represented arithmetic information.
For example, when r=2, m=3, all d_ij=1 and u=3, (43.5) is
(q-1)^3 if c=0, and q^2(q-1) if c=1. These are symbolic evaluations,
not a census or a claim that every abstract profile is realized.

For fixed u,d_ij, increasing c from c_0 changes the count by

```text
(q^c-q^c_0)
 * [q^d_12+q^d_13+q^d_23-q^c-q^c_0] >= 0.            (43.6)
```

The sign follows from c<=min d_ij. A triple-intersection jump is
therefore priced explicitly. Such information is absent from the
pair-incidence moments of §227. It need not be enough by itself:
the example's leading q-power is unchanged, so even this third-moment
correction can be too small for the required extreme tail.

### 43.4 A positive rank partition sum replaces alternating exclusions

If any D_i=D, every solution is coherent for that test and N_T=0.
Otherwise each V_i is a proper subspace of V and has size at most
q^(D-1). The union bound gives the proved two-sided comparison

```text
(1-h/q) q^D <= N_T(lambda) <= q^D,
                       when every D_i<D.              (43.7)
```

The lower bound is useful for q>h. Define the actual-field partition sum

```text
Z_h^rank = sum_(T,lambda: every D_i<D) q^D.
```

Then (43.3) implies

```text
(1-h/q) Z_h^rank/[h!(q-1)]
 <= M_h^inc <= Z_h^rank/[h!(q-1)].                     (43.8)
```

Thus a sufficient family-free certificate is

```text
Z_h^rank < h!(q-1) binom(B+1,h).                       (43.9)
```

The rank and eligibility conditions are evaluated in the named field.
They are not replaced by their generic values. The positive comparison
has an explicit relative error and does not assume independence
between tests or a distribution of matrix entries.

### 43.5 Remove support-padding multiplicity when necessary

The r-subset version can overcount a smaller physical error support.
There is an exact refinement: allow 1<=|T_i|<=r, keep (43.1) with
the corresponding Q_i, and require that the uniquely represented
error on T_i has every coordinate nonzero. H_(T_i) is injective
because |T_i|<d, so these error coordinates are linear functions
on V, obtained with any left inverse of H_(T_i).

Each forbidden zero coordinate is another linear subspace to exclude.
There are at most h+sum_i |T_i|<=h(r+1) forbidden subspaces, including
the h coherence conditions. If any is all of V, the tuple contributes
zero. Otherwise

```text
[1-h(r+1)/q] q^D <= N_T^phys(lambda) <= q^D.           (43.10)
```

For q>h(r+1) this again gives a positive comparison. Its partition
sum runs only over tuples where all forbidden subspaces are proper.
The normalized sum counts h distinct projective colors, weighted by
the product of their TRUE circuit multiplicities from §40. It avoids
padding one error by many larger supports. Distinct codewords at one
color remain genuine multiplicity; a scalar list bound controls them.

The analogue of (43.9) using this physical-support partition is still
a sufficient occupied-count certificate. It may remain too strong
at a chosen h; the derivation does not assert otherwise.

### 43.6 Statistical parameters now have a definite meaning

Let Omega_h(D) count eligible support/frame tuples having nullity D
(with either incidence or physical eligibility, consistently). Then

```text
Z_h^rank = sum_(D=0)^(2m) Omega_h(D) q^D.              (43.11)
```

This is an exact finite entropy–energy decomposition. If proved
upper bounds log Omega_h(D)<=S_h^up(D) are available, then

```text
max_D [S_h^up(D)+D log q] + log(2m+1)
  < log[h!(q-1)binom(B+1,h)]                           (43.12)
```

is sufficient for safety of the MCA numerator. Empty profile classes
are omitted rather than taking their logarithm as a finite value.

The unknown is now a rank-profile histogram of explicit finite
matrices. Its parameters may be refined by support overlaps, fold
records, carry depths, and valuations. A statistical model must
dominate these actual profile counts. Matching sampled means or
variances would not prove (43.12).

### 43.7 The arithmetic tail estimate to prove

Fix a support tuple and regard lambda_4,...,lambda_h as variables over
F_q. Let D_gen be the nullity over the rational function field in
those variables, and Delta(lambda)=D(lambda)-D_gen>=0. Work only
on the eligible distinct-frame locus. Set

```text
A_j = #{eligible lambda: Delta(lambda)>=j},       j>=0.
```

A tail-sum identity gives exactly

```text
sum_(eligible lambda) q^D(lambda)
 = q^D_gen [ A_0 + sum_(j>=1)(q^j-q^(j-1)) A_j ].      (43.13)
```

If one proves A_j<=C_j q^(h-3-c_j), the rank-defect contribution is
bounded by

```text
q^(D_gen+h-3) sum_(j>=1) C_j(q^j-q^(j-1))q^(-c_j).    (43.14)
```

Thus the rank-defect entropy penalty must pay for the factor q^j
and for the population of support tuples. A single nonzero minor
only bounds its zero set by degree times q^(h-4); it does NOT prove
codimension c_j=j for a jump of size j. That stronger estimate needs
additional compatible minors or another proved arithmetic inequality.
Assuming independent matrix entries would skip precisely this task.

The generic rank here is taken over F_q, not silently imported from
characteristic zero. At a prime the generic rank, special rank, and
eligibility gaps can change; all are part of the actual profile.
Characteristic-zero sporadics and prime accidents can therefore be
retained without identifying their individual families. The matrix
profile must see both rather than declaring either negligible.

**Status.** The statistical direction now has an explicit block-rank
partition sum, a nonuniversal third-moment formula, a positive
comparison with controlled error, and a precise rank-tail inequality
to target. No bound strong enough for the outstanding prize window
has yet been proved for the histogram or rank-defect tails.

## 44. Remove witness entropy exactly and extract the certified radius set

**2026-10-26. [P] finite identities and conditional safety implications
proved below on paper; [C] the uniform arithmetic estimate remains open.
No experiment, new formal certificate, or prize solution is claimed.**

### 44.1 Separate occupied directions from their witness multiplicities

Work over the specified F_q, with rank(H)=m>=2 and 1<=r<d(C).
Use all supports S with 1<=|S|<=r; no MDS padding assumption is needed.
For a two-plane U and projective direction ell define

```text
w_U(ell) = #{S: U intersect K_S = ell},
X(U) = #{ell: w_U(ell)>0},
J_h = sum_U binom(X(U),h),             3<=h<=q+1.
```

The incidence moment weights each h-set of colors by the product of
its positive w-values. Consequently, if w_U(ell)<=W uniformly on
occupied colors, then

```text
J_h <= M_h^inc <= W^h J_h.                            (44.1)
```

This statement uses the all-support incidence moment just defined;
the equal-r-support moment of §43.2 has its own corresponding W.
For the physical-support version, replace w by the number of
full-support projective error witnesses, and use a proved scalar
list bound for W. Equation (44.1) follows term by term. A large
incidence moment therefore does not establish a large occupied
moment: witness entropy can cost as much as h log W in the logarithm.

An exact correction is possible. Given an independent framed pair
(a,b), let v_i=a+lambda_i b, with v_3=b at infinity, and define

```text
E_(i,S) = {v_i in K_S, but not (a,b both in K_S)}.
```

Then ell_i is occupied exactly when at least one E_(i,S) holds.
Each E_(i,S) consists of linear equations minus a linear subspace;
its intersections are still counted by ranks and inclusion–exclusion.

### 44.2 An exact rank formula for the occupied moment

For each i choose a nonempty collection A_i of allowed supports.
Let V(A,lambda) be the solution space of all equations

```text
Q_S v_i = 0,             i in [h], S in A_i.
```

For each selected pair (i,S), its forbidden coherent subspace adds
Q_S a=Q_S b=0. Let D_J(A,lambda) be the dimension after imposing
these additional equations for pairs in J. Define

```text
N(A,lambda)
 = sum_(J subset {(i,S): S in A_i}) (-1)^|J| q^D_J.
                                                               (44.2)
```

This is exactly the number of pairs satisfying every selected
E_(i,S). Such pairs are independent: if a,b were dependent, at most
one of the distinct v_i could vanish, while a nonzero v_i in K_S
would force a,b both into K_S. Since every i has a selected support,
no dependent pair survives. Thus no additional independence
subtraction is hidden in (44.2).

Apply the finite identity

```text
1_(union_S E_(i,S))
 = sum_(nonempty A_i) (-1)^(|A_i|+1)
                         1_(intersection_(S in A_i) E_(i,S))
```

at each of the h directions, and then count framed bases as in §43.
The result is the exact occupied-direction formula

```text
J_h = 1/[h!(q-1)] sum_(distinct lambda_4,...,lambda_h outside {0,1})
        sum_(A_1,...,A_h nonempty)
          (-1)^(sum_i |A_i|+h) N(A,lambda).            (44.3)
```

All sums are finite and all dimensions are taken over the named
field. The formula includes characteristic-zero-type sporadics
and prime-specific intersections without a list of families.
It is generally enormous; this is an identity, not an efficient
algorithm or an asserted analytic estimate.

In particular, for 3<=h<=B+1,

```text
J_h < binom(B+1,h)  ==>  max_U X(U)<=B.               (44.4)
```

This removes witness multiplicity exactly. The challenge has moved
to controlling the cancellations in (44.3), rather than assuming
that the positive annealed rank sum automatically describes occupied
colors. The h>=3 frame does not supply the cases h=1,2; those require
their direct moments or another certificate, especially when B=1.

There is also a finite truncation that remains an UPPER certificate.
For an odd integer s>=1 define

```text
p_s(w) = sum_(j=1)^s (-1)^(j+1) binom(w,j).
```

For integer w>=1 the binomial identity gives
p_s(w)=1+binom(w-1,s), whereas p_s(0)=0. Hence p_s is nonnegative
and majorizes the occupied indicator. It follows that

```text
U_(h,s) = sum_U sum_(A subset P(U), |A|=h)
                            product_(ell in A) p_s(w_U(ell))
          >= J_h.                                    (44.4a)
```

Expanding each p_s expresses U_(h,s) by the ranks in (44.2), now
with only 1<=|A_i|<=s supports per direction. Thus

```text
U_(h,s) < binom(B+1,h)  ==>  max_U X(U)<=B.           (44.4b)
```

The s=1 certificate is the incidence moment. For an odd s>=W,
where W bounds every w, it is the exact occupied moment. The
intermediate bounds are not necessarily monotone in s: for large
w a small higher truncation can be worse. Taking the minimum of
any collection of proved upper bounds is valid; simply dropping
negative terms or assuming a monotone replica improvement is not.
This supplies a rigorous finite route for exploiting cancellations
without evaluating the full support power set.

### 44.3 What the glass analogy has to deliver

There are now two distinct rigorous routes:

* Bound the positive rank partition of §43 strongly enough despite
  its witness multiplicity. That is a sufficient certificate.
* Bound (44.3), or an equivalent fractional/normalized witness
  expression, while retaining the occupancy cancellations. That
  targets the actual extreme occupied count.

Calling the first route an annealed estimate describes its counting
structure; it does not import an independent-disorder theorem.
Likewise, the second route does not follow merely from assuming
ultrametricity: the arithmetic count of eligible configurations
still needs an upper bound. A cavity interpolation would help if
it provided that uniform upper inequality, with a remainder whose
sign is proved for these actual rank/occupancy observables.

The exact identities make no ultrametricity, replica-symmetry,
independent-entry, random-domain, or generic-characteristic
assumption. Their limitation is the absent quantitative estimate.

### 44.4 From an occupied-count certificate to a parametric radius set

To avoid conflating a code distance with a security frontier, fix
the block reduction used in §§39.4 and 41.6, a query count t>=1,
and a target block error epsilon in (0,1). For each integer radius
r, suppose proved upper bounds are available:

```text
max_U X_r(U) <= B_r,
K_2(C,r) <= L_r.
```

Here the list budget uses the same at-most-r coordinate-error
convention as the extraction theorem. Define

```text
A_r = [max(1,min(q,B_r)) + L_r]/q,
eta_r = epsilon-A_r.
```

The first term is the exact rank-two-to-affine conversion including
the rank-one exception. The block theorem gives the sufficient bound

```text
epsilon_block <= A_r+(1-delta)^t,
                    whenever floor(n delta)=r.        (44.5)
```

This is conditional on that block theorem's hypotheses and the
proved B_r,L_r, not a claim about every STARK compiler. For
0<=r<=n-1 and eta_r>0, put

```text
ell_r = 1-eta_r^(1/t),
I_r = [r/n,(r+1)/n) intersect [ell_r,1].              (44.6)
```

Since epsilon<1 and A_r>=0, eta_r<1. The inequality (44.5)<=epsilon
holds throughout I_r. If eta_r<=0 there is no certified delta in
this cell: delta<1 makes the query term strictly positive. Thus

```text
S_cert = union_(r: eta_r>0) I_r,                       (44.7)
delta_cert^* = sup S_cert,       when S_cert nonempty.
```

The separate endpoint delta=1 must be checked using its own radius
r=n and the actual theorem's admissibility; it is not silently
included in the last half-open cell. For admissible cells r<n,

```text
I_r nonempty <==> eta_r>0 and
                         max(r/n,ell_r)<(r+1)/n.
```

If at least one such cell is nonempty and no extra endpoint is
admitted, finiteness yields

```text
delta_cert^* = max_(r: I_r nonempty) (r+1)/n.          (44.8)
```

This is a supremum, not necessarily an admitted safe endpoint.
Nor is S_cert assumed to be an initial interval: the algebraic
budget can worsen with r while the query term improves with delta.
If delta* elsewhere denotes an intrinsic proximity-gap threshold,
(44.8) is its protocol-budget analogue, not a redefinition or an
unconditional identification with it. The code's relative distance
d(C)/n remains a separate structural parameter.

For security target epsilon=2^(-lambda_sec), (44.5) also gives the
explicit sufficient query count, when A_r<epsilon and 0<delta<1,

```text
t >= ceil[ log(1/(epsilon-A_r)) / (-log(1-delta)) ].   (44.9)
```

A whole-protocol claim must allocate the error budget across its
blocks and add the independently justified composition and
cryptographic reduction terms. An attack providing B_r>=b instead
gives an MCA lower bound max(1,min(q,b))/q; it does not by itself
construct a false-statement attack against the complete protocol.

**Status.** The family-free target can now be written either as a
positive sufficient rank sum or as an exact multiplicity-corrected
occupied moment. Any proved uniform estimate feeds into an explicit
finite radius set and query/security budget. The missing estimate,
and hence the outstanding prize and general safety frontier, remain
open.

## 45. Selected proof strategy: Guerra comparison, with a CA boundary trial

**2026-10-26. [P] finite comparison and conditional certificates below;
[D] Guerra/cavity and cellular-automaton inspiration; [C] a sufficiently
strong uniform arithmetic remainder bound. No prize solution claimed.**

This section selects a proof direction rather than another attack-family
census. The actual model retains every witness, including sporadics and
prime-specific degeneracies. A simpler trial model supplies an upper
pressure, and a signed interpolation remainder must pay the security
budget. We use the finite identity already proved in §33; we do not
apply a Gaussian-disorder theorem directly to finite-field arithmetic.

### 45.1 The actual Hamiltonian and its occupancy error are explicit

Fix a syndrome line L=(a,b) and radius r. Let E_r be all errors of
weight at most r, and write

```text
N_r = |E_r| = sum_(j=0)^r binom(n,j)(q-1)^j,
Gamma_L = {(z,e): z in F_q, e in E_r,
                         not (a,b both in K_supp(e))}.
```

This domain excludes coherent witnesses exactly. Its challenge fibers
may be empty; omit empty fibers in every pressure and conditional
replica measure. If the whole domain is empty, the bad-challenge
count is zero and no interpolation is necessary.

For penalty beta>0, the exact finite actual Hamiltonian is

```text
H_A(z,e) = beta * 1_(He != a+zb),       (z,e) in Gamma_L.
Y_L(z) = #{e: (z,e) in Gamma_L, He=a+zb},
Z_A(z) = sum_(e:(z,e) in Gamma_L) exp(-H_A(z,e)),
M_L = #{z: Y_L(z)>0}.
```

For 0<theta<=1, define P_theta as in §33. If W>=1 is any proved
upper bound on the positive Y_L(z), then subadditivity of u^theta
for nonnegative u gives

```text
M_L <= exp(P_theta(H_A))
    <= W^theta M_L + q N_r^theta exp(-theta beta).     (45.1)
```

Indeed Z_A(z)=Y_L(z)+B_z exp(-beta), with 0<=B_z<=N_r.
Thus theta log W is an explicit multiplicity overhead, while the
finite-penalty tail per challenge is at most
N_r^theta exp(-theta beta). For example, tail <=tau is ensured by

```text
beta >= log N_r + theta^(-1) log(1/tau).              (45.2)
```

These are proof parameters, not a temperature or randomness assumption
on the prover. The upper certificate M_L<=exp(P_theta(H_A)) is valid
at every finite beta,theta; taking singular limits is unnecessary.

### 45.2 The Guerra remainder that must close the proof

On the SAME domain Gamma_L choose a trial Hamiltonian H_T and two
centered auxiliary Gaussian fields with covariance kernels K_A,K_T.
Require both kernels to be positive semidefinite and

```text
K_A(x,x)=K_T(x,x)<=v.
```

Unit-norm feature maps give admissible examples K(x,y)=v<eta(x),eta(y)>.
Features can record support, residual syndrome, and boundary state.
Positive semidefiniteness follows from the Gram construction; a
favorable sign for their difference does NOT follow from it.

Set D=H_A-H_T and interpolate as in §33.3. Its exact sum rule is

```text
Phi'(t)=-theta R_t,
R_t = E<D>_t
    + (1-theta)/2 E<K_A-K_T>_(t,same challenge)
    + theta/2 E<K_A-K_T>_(t,independent joint replicas).
                                                               (45.3)
```

The two replica laws are different and must remain different. No
Ghirlanda–Guerra identity or ultrametricity is assumed. All averages
include the auxiliary fields; the arithmetic instance stays fixed.

Suppose deterministic trial pressure satisfies P_theta(H_T)<=T_L,
and prove the CUMULATIVE lower bound

```text
integral_0^1 R_t dt >= C_L.                           (45.4)
```

Individual t or individual constraint insertions need not have
positive loss. Gaussian smoothing and the sum rule imply

```text
M_L/q <= exp[T_L + theta*v/2 - theta*C_L - log q].     (45.5)
```

Consequently the precise sufficient closing inequality for an MCA
budget epsilon_MCA is, uniformly over all relevant lines L,

```text
theta*C_L >= T_L + theta*v/2 - log(q*epsilon_MCA).
                                                               (45.6)
```

For a lambda_MCA-bit allocation this becomes
theta*C_L >= T_L+theta*v/2-log q+lambda_MCA*log 2.
This is the specific Guerra-style inequality we seek. Neither the
trial pressure nor the remainder is declared small by analogy.

### 45.3 What a cellular-automaton representation contributes

A CA space-time history is a collection of local constraints. For
one-dimensional preimages, overlapping neighborhoods can be encoded
by a de Bruijn graph, and matrix products count compatible paths.
The analogous construction here scans the coordinates of an error
and retains a boundary state sufficient to evaluate the trial weight.

For instance the exact syndrome recurrence is local in scan time:

```text
s_(j+1) = s_j + H_j e_j,
w_(j+1) = w_j + 1_(e_j != 0).
```

This is a finite layered automaton, generally inhomogeneous rather
than a translation-invariant elementary CA. Tracking s in F_q^m
is exact but can be enormous. Coherence or other retained conditions
require extra state or a terminal test. A smaller state must be
proved sufficient; discarding residual components without a bound
would lose precisely the prime-dependent structure we need.

Assume for each z a nonnegative transfer representation upper-bounds
the trial fiber partition by

```text
Z_T(z) <= alpha_z^T T_(z,1)...T_(z,n) omega_z.
```

An exact bijection is sufficient, as is a proved weighted covering
that can overcount. Here alpha_z,omega_z are nonnegative and each
matrix may have a different finite boundary space. Find positive
vectors v_(z,j), positive scalars Lambda_(z,j), and c_z>=0 with

```text
omega_z <= c_z v_(z,n),
T_(z,j) v_(z,j) <= Lambda_(z,j) v_(z,j-1).
```

Repeated componentwise multiplication proves the trial bound

```text
Z_T(z) <= c_z (alpha_z^T v_(z,0)) product_j Lambda_(z,j),
T_L <= log sum_z
       [c_z (alpha_z^T v_(z,0)) product_j Lambda_(z,j)]^theta.
                                                               (45.7)
```

This is a positive-potential certificate for the entire boundary
graph, not a classification of its paths. It need not provide a
positive loss per coordinate: Lambda_j may exceed one. Only its
total pressure and the cumulative Guerra remainder matter.

Rule 30 is an illustration of simple local rules generating complex
global patterns. Its apparent randomness is not used as a theorem.
The transferable tool is boundary/preimage counting and a proved
matrix inequality. Path multiplicity is handled by the fractional
pressure overhead in (45.1), or by the occupied-count refinements
of §44 when a smaller sufficient state can be proved.

### 45.4 What is proved, and the remaining arithmetic lemma

The strategy now has three reviewable obligations:

1. Construct a trial boundary graph and verify its weighted covering
   and positive-potential inequalities, giving the explicit T_L.
2. Construct admissible overlap kernels, calculate the ACTUAL
   remainder (45.3), and prove its cumulative lower bound uniformly
   in L for the fixed field and evaluation configuration.
3. Verify (45.6), then combine the resulting MCA budget with list,
   query, composition, and cryptographic terms as in §44.4.

For the physical Gaussian models, Guerra's interpolation obtains a
signed remainder from convexity of the covariance as a function of
overlap: xi(u)-xi(v)-xi'(v)(u-v)>=0. Our corresponding arithmetic
lemma must dominate the energy difference and BOTH replica terms
in (45.3). Showing that an overlap kernel is positive semidefinite,
or that some configurations are ultrametric, does not prove that
domination. No such sufficient uniform estimate is proved here.

The approach remains parametric in n,k,q,r and the actual H. A
code-specific theorem can use its proved rank/distance structure;
an all-linear-code claim must respect the existing counterexamples
and benchmarks. The eventual certified delta* is obtained by applying
the proved budgets radius by radius, as in (44.6)–(44.8), rather than
identifying delta* with relative distance or a physical transition.

**Sources [D].** [Guerra, Broken Replica Symmetry Bounds (2002)](https://arxiv.org/abs/cond-mat/0205123);
[Aizenman–Sims–Starr, extended variational principle (2003)](https://arxiv.org/abs/cond-mat/0306386);
[Jeras–Dobnikar, preimage counting by de Bruijn matrices (2007)](https://doi.org/10.1016/j.physd.2007.06.003).

**Status.** Guerra comparison is the selected proof strategy; CA-style
boundary potentials are a candidate trial-pressure certificate. The
finite sum rule and implication are proved on paper. No useful
trial/remainder pair meeting (45.6) in the outstanding prize window
has yet been constructed. The prize remains open.

## 46. First explicit Guerra kernel and a projected-syndrome CA trial

**2026-10-26. [P] finite identities and conditional bounds below are
proved on paper. [C] the needed uniform projected-fiber rejection
estimate remains unproved. No experiments or prize claim.**

This specializes §45 enough to calculate both the covariance
remainder and the arithmetic term. In particular, the auxiliary
Gaussian field cannot manufacture a security gain by itself.

### 46.1 Choose kernels that isolate challenge concentration

Keep the fixed domain Gamma_L, actual/trial Hamiltonians, and
0<theta<=1 from §45. Let g and (g_z)_(z in F_q) be independent
standard Gaussian variables. Choose

```text
G_A(z,e)=sqrt(v) g,       G_T(z,e)=sqrt(v) g_z,
K_A(x,y)=v,              K_T(x,y)=v*1_(z_x=z_y).
```

Both covariance matrices are positive semidefinite and have diagonal
v. Their difference is v*1_(z_x!=z_y). For the Gibbs challenge
weights nu_t(z), set

```text
J_t = E sum_z nu_t(z)^2,
E_t = E<D>_t,                 D=H_A-H_T.
```

Since the fields are constant inside each challenge fiber, they do
not change the conditional witness measure at a fixed t,z. The
same-challenge covariance difference is identically zero; the
independent-joint-replica average is v(1-J_t). Thus (45.3) becomes

```text
R_t = E_t + theta*v/2 * (1-J_t).                      (46.1)
```

The actual endpoint field is common to ALL witnesses. It adds the
mean-zero constant theta*sqrt(v)*g to the pressure. Consequently

```text
Phi(1)=P_theta(H_A)                                   (46.2)
```

exactly, without an actual-endpoint smoothing inequality.

### 46.2 A sharper trial smoothing cost and exact collision correction

Let nu_(T,s) be the challenge Gibbs weights for the fixed trial
Hamiltonian with challenge noise sqrt(s*v)*g_z, and write
J_(T,s)=E sum_z nu_(T,s)(z)^2. Gaussian integration by parts in
the finite challenge log-sum gives

```text
S_T(v) := Phi(0)-P_theta(H_T)
 = theta^2*v/2 * integral_0^1 (1-J_(T,s)) ds,
0<=S_T(v)<=theta^2*v/2.                              (46.3)
```

The extra theta is substantive: noise acts on challenge weights
Z_T(z)^theta, rather than independently on individual witnesses.
Combining (46.1)–(46.3) yields the EXACT sum rule

```text
P_theta(H_A) = P_theta(H_T) - theta*integral_0^1 E_t dt
 + theta^2*v/2 * [ integral_0^1 J_t dt
                         - integral_0^1 J_(T,s) ds ]. (46.4)
```

In particular a deterministic trial bound P_theta(H_T)<=T_L gives

```text
P_theta(H_A) <= T_L - theta*integral_0^1 E_t dt
                         + theta^2*v/2*integral_0^1 J_t dt.
                                                               (46.5)
```

For example, if proved bounds give integral E_t dt>=C_L and the
collision-integral difference in square brackets <=B_L^coll, then

```text
M_L/q <= exp[T_L-theta*C_L
                       +theta^2*v*B_L^coll/2-log q].  (46.6)
```

B_L^coll is a signed upper bound on that difference, not a list-size
budget. A universal upper bound is 1; a useful sharper bound needs
proof. No assumption that it is negative is made.

**No free covariance gain [P].** If H_A=H_T, the interpolating
challenge weights have the distribution of the trial weights with
noise variance (1-t)*v: the common g cancels in their normalization.
Therefore J_t=J_(T,1-t), their integrals coincide, E_t=0, and (46.4)
reduces exactly to P_theta(H_A)=P_theta(H_T). A favorable-looking
term v(1-J_t) in isolation cannot be counted as security bits while
discarding the trial smoothing cost. This check also fixes the sign
and normalization of the comparison.

### 46.3 An actual trial model, with a finite boundary graph

Choose a fixed rank-ell linear map A:F_q^m -> F_q^ell, 0<=ell<=m,
and use on the SAME noncoherent domain Gamma_L

```text
H_T(z,e)=beta*1_(AHe != A(a+zb)).
```

A projected mismatch implies a full mismatch, so

```text
D(z,e)=beta*1_(AHe=A(a+zb), He!=a+zb) >=0.             (46.7)
```

Thus the energy remainder is exactly the Gibbs probability that
an error passes the retained syndrome equations but fails the
omitted ones, multiplied by beta. These errors will be called
projected false witnesses here; no independence is assumed.

The trial partition has a weighted covering by the coordinate-scan
automaton with boundary state

```text
(s,w) in F_q^ell x {0,...,r},
(s,w) -> (s+A H_j c, w+1_(c!=0)),       c in F_q,
```

discarding transitions with w>r. Start at (0,0). At the terminal
boundary give weight 1 if s=A(a+zb), and exp(-beta) otherwise.
Every error of weight <=r has one coordinate-labeled path. Parallel
transitions must keep their multiplicities. Omitting the coherence
restriction only ADDS paths and is a valid upper covering.

Writing

```text
P_A(z) = #{e: wt(e)<=r, AHe=A(a+zb)},
W_A(z) = P_A(z)+(N_r-P_A(z))*exp(-beta),
```

the resulting explicit trial bound is

```text
T_L = log sum_z W_A(z)^theta.                         (46.8)
```

The same quantity can be majorized analytically by the positive
boundary potentials of (45.7); enumeration is not part of this
derivation. The state size is at most (r+1)q^ell before any proved
compression. Keeping the actual A H_j in every transition preserves
the named field; treating them as independent random labels would
be an additional, unjustified assumption.

This is the concrete CA contribution: deterministic local updates
and a finite boundary partition function. It is not a claim that
the syndrome automaton is Rule 30, nor an appeal to Rule 30 mixing.

### 46.4 The remaining lemma is a Gibbs rejection estimate

For (46.7) define the averaged rejection probability

```text
Q_L(t) = E <1_(AHe=A(a+zb), He!=a+zb)>_t.
```

Then E_t=beta Q_L(t), exactly. In the chosen kernel comparison,
inside each challenge the deterministic interpolating weights are

```text
exp(-[(1-t)H_T+t H_A])
 = 1               for full syndrome solutions,
   exp(-t*beta)    for projected false witnesses,
   exp(-beta)      for projected mismatches.
```

More explicitly let y_z,f_z,b_z count these three disjoint classes
WITHIN the noncoherent domain. Put

```text
Z_t^0(z)=y_z+f_z*exp(-t*beta)+b_z*exp(-beta),
nu_t(z) proportional to Z_t^0(z)^theta
                         *exp(theta*sqrt((1-t)*v)*g_z).
```

The common actual Gaussian again cancels. Hence

```text
Q_L(t)=E sum_z nu_t(z)
                f_z*exp(-t*beta)/Z_t^0(z).            (46.9)
```

Empty fibers are omitted as before. Formula (46.9) identifies the
arithmetic quantity to bound without a family decomposition. It
requires the actual joint distribution of full and projected
syndrome fibers under the tilted challenge weights. A bound on
their unweighted average alone does not give this lower bound.

For an MCA target epsilon_MCA a sufficient closing inequality is

```text
theta*beta*integral_0^1 Q_L(t) dt
 >= T_L + theta^2*v*B_L^coll/2 - log(q*epsilon_MCA),   (46.10)
```

uniformly over L, with a proved collision bound as in (46.6).
At v=0 this is a deterministic cavity interpolation with no
smoothing charge. Nonzero v is worthwhile only if it enables a
better PROVED tilted rejection/collision estimate after costs.

The endpoint choices are consistency checks: A of full rank gives
no projected false witnesses, so Q_L=0 and the trial is already the
actual hard count; A of rank zero makes the trial cheap but leaves
the entire syndrome exclusion to Q_L. An intermediate projection
is useful only when its trial pressure and rejection estimate can
both be controlled. Optimizing ell alone is not a proof.

**Status.** We now have an admissible explicit kernel, an exact
collision-corrected Guerra identity, and a concrete projected-syndrome
boundary automaton. The needed uniform lower bound in (46.10) has
not been established in the outstanding prize regime. The simpler
Gaussian comparison does not itself furnish the physical convexity
remainder needed for a closing arithmetic theorem.

## 47. Reveal a random syndrome basis: exact rank-replica cavity inequalities

**2026-10-27. [P] finite rank probabilities, cavity bounds, and the
truncation obstruction proved below on paper. [C] the sufficient
uniform cumulative bound is open. No experiment or prize solution.**

The random object in this section is an invertible change of basis
of the FIXED syndrome equations. It is not a random code, random
evaluation domain, or random adversary. This extends the reveal-order
device of §32.6: intermediate projections vary, but the final
arithmetic count is exactly unchanged.

### 47.1 A random flag with a deterministic endpoint

Fix H,L=(a,b),r and the noncoherent error set E_L from §45. Membership
in E_L does not depend on z. Let N_L=|E_L|. If N_L=0 there are no
bad challenges. Otherwise choose an ordered uniform basis of the
dual syndrome space (F_q^m)^*, and let W_j be the span of its first
j functionals. Define

```text
Z_j(z) = #{e in E_L: w(He-a-zb)=0 for every w in W_j},
Q_j = sum_z Z_j(z)^theta,                    0<theta<1.
```

Then, for EVERY basis,

```text
Q_0=q*N_L^theta,
Q_m=sum_z Y_L(z)^theta,
M_L<=Q_m.                                             (47.1)
```

If Q_m=0 safety of the MCA event is immediate. In deriving logarithms
assume Q_m>0; then Q_j>0 for every intermediate flag and every next
row. The endpoint is independent of all proof randomness.

Given W_j, use challenge weights nu_j(z)=Z_j(z)^theta/Q_j and the
uniform error measure mu_(j,z) on each nonempty fiber. Residual
vectors v(e,z)=He-a-zb lie in W_j^perp, a space of dimension d=m-j.
The next row w is uniform outside W_j. Its class modulo W_j is
uniform over the nonzero functionals on W_j^perp. Put

```text
p_(z,w)=Pr_(e~mu_(j,z))[w(v(e,z))=0],
Q_(j+1)/Q_j=sum_z nu_j(z)*p_(z,w)^theta.              (47.2)
```

These are hard constraints. They have no finite-penalty or Gaussian
smoothing error, and already form a legitimate cavity interpolation.

### 47.2 Exact replica probabilities depend on residual rank

Draw h errors independently from mu_(j,z) and let s be the rank of
their residual vectors. A nonzero functional on a d-dimensional
space annihilates their span with probability

```text
g_d(s)=(q^(d-s)-1)/(q^d-1),              0<=s<=d.      (47.3)
```

Proof: there are q^(d-s)-1 nonzero functionals in the annihilator,
out of q^d-1 in total. In particular g_d(0)=1 and g_d(d)=0.
Independence of matrix entries is neither required nor true here.

For h>=1 define the conditional replica moment

```text
M_(j,h)=sum_z nu_j(z) E_(e_1,...,e_h~mu_(j,z))
                           g_d(rank(v_1,...,v_h)),
M_(j,0)=1.
```

Fubini's theorem for finite sums gives exactly

```text
M_(j,h)=E_w sum_z nu_j(z)*p_(z,w)^h.                 (47.4)
```

Thus actual rank distributions supply the ordinary replica moments
of the next-row survival fraction. All projective coincidences,
support relations, and prime-dependent rank drops remain present.

For h=1, let alpha_j be the nu_j-weighted probability that a sampled
error ALREADY satisfies the full syndrome, v=0. Then

```text
M_(j,1)=alpha_j+(1-alpha_j)*(q^(d-1)-1)/(q^d-1).
```

This shows why replacing the next-row survival probability by 1/q
is wrong: fully valid witnesses always survive, and the posterior
weight alpha_j changes during the reveal process.

### 47.3 A finite, explicitly signed replica inequality

Write the positive binomial expansion

```text
p^theta=1-sum_(h>=1) a_h(theta)*(1-p)^h,
a_h(theta)=(-1)^(h+1) binom(theta,h)>0.
```

For each h define

```text
B_(j,h)=sum_(ell=0)^h (-1)^ell binom(h,ell) M_(j,ell)
       =E_w sum_z nu_j(z)*(1-p_(z,w))^h >=0,
D_(j,R)=sum_(h=1)^R a_h(theta) B_(j,h).
```

The alternating expression in rank moments is nonnegative because
it is exactly a failure moment; an approximation to its rank inputs
must preserve a proved lower bound, not merely estimate them.
Truncating the positive expansion gives

```text
E_w[Q_(j+1)/Q_j | W_j] <= 1-D_(j,R),
E_w[log(Q_j/Q_(j+1)) | W_j]
                          >= -log(1-D_(j,R)).         (47.5)
```

The second line uses convexity of -log. The finite R bound is valid
with no independence between challenges, no ultrametric ansatz,
and no assumed distribution of errors beyond the actual Gibbs
measure. It is the positive-series cavity inequality of §32 now
equipped with an EXACT syndrome-rank formula for all its moments.

Taking expectations along the random flag and telescoping yields

```text
log(Q_m/q) <= theta*log N_L
  - E_flag sum_(j=0)^(m-1) [-log(1-D_(j,R))].         (47.6)
```

Consequently a sufficient uniform lambda_MCA-bit certificate is

```text
inf_L {E_flag sum_j [-log(1-D_(j,R))] - theta*log N_L}
                                      >= lambda_MCA*log 2,
                                                               (47.7)
```

where the infimum ranges over lines with N_L>0 and Q_m>0;
equivalently require the budget inequality line by line, or replace
N_L by a proved uniform upper bound. Empty domains and
zero endpoints were already disposed of. No union bound over the
adversarial lines or concentration over random codes is needed:
the endpoint is deterministic for each fixed L.

### 47.4 A real obstruction to closing with a few replicas

Since B_(j,h)<=1,

```text
D_(j,R)<=1-T_R(theta),
T_R(theta)=product_(h=1)^R (1-theta/h)
 = Gamma(R+1-theta)/[Gamma(1-theta)*Gamma(R+1)].
```

Therefore this particular finite-replica certificate can extract
at most

```text
E_flag sum_j [-log(1-D_(j,R))] <= -m*log T_R(theta).  (47.8)
```

If -m log T_R(theta)<theta log N_L+lambda_MCA log 2,
no sharper calculation of these first R moments can make (47.7)
hold for that line. This is an obstruction to the certificate, not
an attack or a statement that the actual endpoint is unsafe.

For fixed theta in (0,1), as R grows,

```text
-log T_R(theta)=theta*log R+log Gamma(1-theta)+o(1).
```

Thus in configurations where log N_L is of order r log q, a fixed
small number of replicas generally cannot pay that witness entropy
and a substantial security allocation. The exact necessary test is
(47.8), not the asymptotic wording. A useful proof must improve the
trial entropy, resum the high-replica tail, or exploit more joint
structure. Merely invoking more RSB terminology does not do so.

### 47.5 A second boundary automaton: replica spans

At fixed j,z, the residual span of independently sampled replicas
is itself an exact finite-state process. Starting at V_0={0},

```text
V_(h+1)=V_h+span(v(e_(h+1),z)),   e_(h+1)~mu_(j,z).
```

For a function f on subspaces of W_j^perp its transition operator is

```text
(T_(j,z) f)(V)=sum_e mu_(j,z)(e)*f(V+span(v(e,z))).
```

Then the replica contribution to M_(j,h) is
(T_(j,z)^h g_d)({0}), where g_d(V) means g_d(dim V).
This is another CA-style boundary representation: the boundary is
the residual span. The dimension alone is generally NOT sufficient
state, because future growth depends on how the error distribution
meets the particular subspace, not only its dimension.

A proved symmetry, stochastic domination, or positive potential
could compress this span process and control the whole replica
series. Replacing it by an isotropic random-subspace process without
such a proof would erase the arithmetic fine structure. The state
representation provides a target for a tail resummation; it is not
yet that bound.

**Status.** The chosen direction now supplies an explicit signed
cavity inequality whose replica inputs are exact finite-field ranks,
using proof randomness that preserves every adversarial endpoint.
It also quantifies why a low-order replica truncation may be unable
to close. The cumulative estimate (47.7), or a stronger resummation
or trial-pressure version, remains unproved in the prize window.

## 48. Framework selection and an unconditional resummation (2026-10-29)

### 48.1 What the two-part programme does and does not establish

**[D]** The structured/arithmetic split is a useful proof architecture:
control the characteristic-zero configurations, then control additional
incidences at the actual characteristic and prime ideal. It becomes a
sufficient two-conjecture reduction only after stating the two bounds,
their uniform quantifiers, their budgets, and the theorem assembling them.
It is not a universal decomposition of every code or protocol.

The CA connection in §§45--47 is an exact boundary-state counting
representation. We have not constructed a reduction to or from the
[Rule 30 prize problems](https://rule30prize.org/), which concern the
center column from a particular initial condition. In particular those
open problems are not additional assumptions needed for our certificates.

Likewise the spin-glass representation permits rigorous finite-sum
identities, interpolation, fractional moments, and variational bounds.
It does not establish the Gaussian covariance, disorder law, overlap
identities, or limiting hypotheses needed to import the Parisi formula
or ultrametricity theorems. The signed remainder in §33 is the transfer
test. The exact arithmetic matrix must survive that test.

### 48.2 Resum the replica series by concavity

**[P, paper derivation]** Keep the setup and exclusions of §47: a fixed
line L with N_L>0 and Q_m>0, a random ordered dual basis, and 0<theta<1.
Set d=m-j and

```text
kappa_d=(q^(d-1)-1)/(q^d-1),
alpha_j=sum_z nu_j(z)*Y_L(z)/Z_j(z).
```

Terms with Z_j(z)=0 have nu_j(z)=0 and are omitted. These definitions
retain the fully valid witnesses, which survive every subsequent row.
For the next random row w, let

```text
R_j(w)=Q_(j+1)/Q_j=sum_z nu_j(z)*p_(z,w)^theta.
```

Apply concavity of x^theta to the joint probability space of z,w.
Using the exact first-rank moment from §47.2 gives

```text
E_w R_j(w)
 <= (E_w sum_z nu_j(z)*p_(z,w))^theta
 = [kappa_d+(1-kappa_d)*alpha_j]^theta.       (48.1)
```

Convexity of -log then yields the conditional cavity loss

```text
E_w log(Q_j/Q_(j+1))
 >= -theta*log[kappa_d+(1-kappa_d)*alpha_j].  (48.2)
```

This inequality sums the full survival-fraction dependence without a
finite replica cutoff. It therefore avoids the truncation ceiling
(47.8); that ceiling still applies to the particular truncated
certificate (47.7). There is no contradiction and no new rank-distribution
assumption. Concavity can, however, lose information about heterogeneity.

A stronger bound retaining the challenge-resolved zero-residual masses
is available by applying concavity separately for each z:

```text
E_w R_j(w)
 <= sum_z nu_j(z)*[kappa_d+(1-kappa_d)*Y_L(z)/Z_j(z)]^theta
 <= [kappa_d+(1-kappa_d)*alpha_j]^theta.       (48.3)
```

Use the middle expression in -log whenever it can be bounded more
effectively. No independence between different challenges is asserted.

### 48.3 The remaining inequality is posterior control

**[P, paper derivation]** Telescoping (48.2) along the flag gives

```text
log(M_L/q) <= log(Q_m/q)
 <= theta*log N_L
  + theta*E_flag sum_(j=0)^(m-1)
        log[kappa_(m-j)+(1-kappa_(m-j))*alpha_j].       (48.4)
```

Consequently a sufficient lambda_MCA-bit certificate, uniform in L, is

```text
inf_L {E_flag sum_j
       -log[kappa_(m-j)+(1-kappa_(m-j))*alpha_j]
       -log N_L} >= lambda_MCA*log(2)/theta.           (48.5)
```

This is conditional only at the step of proving its numerical lower
bound. Equations (48.1)--(48.4) are unconditional finite inequalities.
For example, deterministic bounds alpha_j<=A_j(L)<=1 valid at every
reachable flag give

```text
M_L/q <= N_L^theta * product_j
  [kappa_(m-j)+(1-kappa_(m-j))*A_j(L)]^theta.           (48.6)
```

The trivial A_j=1 gives no contraction. The unavailable estimate is
precisely how quickly true witnesses take over the posterior after
false witnesses are eliminated. The quantities Y_L already encode the
hard endpoint; merely defining alpha_j is not an independent bound.
In physics language this is posterior condensation along constraint
revelation. Here that phrase describes an observable; it supplies no
theorem about its value. At d=1, kappa_d=0, so a small-survival assertion
cannot silently discard the zero-residual mass.

The most useful combined framework is therefore exact finite-field
constraint counting, a trial measure or positive boundary potential,
and a proved interpolation/cavity loss. Structured clusters can be
charged collectively. Arithmetic rank drops must remain in the same
state or be bounded uniformly at the specified prime. A typical-instance
or average-prime calculation cannot replace that last quantifier.

### 48.4 Beyond Johnson: distinguish the existing theorem from our target

**[D, literature status checked 2026-10-29]**
[Harsha--Kumar--Saptharishi, Theorems 1.1--1.2](https://arxiv.org/html/2610.08610v1)
present capacity-approaching list decoding and proximity gaps for
arbitrary prescribed RS evaluation sets in large characteristic
(their statements assume p>k). These are fixed-slack, asymptotic
guarantees, not a certificate for our exact prize parameters.

The abstract of
[Dao--Kominers--Thaler 2026/2056](https://eprint.iacr.org/2026/2056)
reports an explicit first-derivative agreement threshold a_1(rho)<sqrt(rho),
with list size O_rho(n/eta^2) and MCA error O_rho(n^2/(q eta^4)) at
agreement a_1(rho)+eta, in sufficiently large characteristic. The PDF
fetch was blocked in this pass; no exact constants or characteristic
cutoff have been independently audited here. This is the direct
comparison target for a useful unconditional bound.

[Dao--Kominers--Thaler--Zheng, TR26-237](https://eccc.weizmann.ac.il/report/2026/237/)
give binary-field counterexamples to a general beyond-Johnson proximity
gap claim. Thus no conclusion covering all hash-based SNARKs follows
from the large-characteristic results or the physics representation.

**[P, conditional protocol arithmetic]** If a proved bound yields a
protocol algebraic term A(delta) and the established protocol reduction
gives A(delta)+(1-delta)^t, then security target 2^(-lambda) requires

```text
A(delta)<2^(-lambda),
t >= ceil(log(1/(2^(-lambda)-A(delta)))/(-log(1-delta))).
```

For example, a certified A(delta)<=C(rho)*n^2/(q*eta^4) would require
q>C(rho)*n^2*2^lambda/eta^4 before query amplification can help. List,
round-composition, and commitment terms must be included where the
actual reduction requires them. The certified delta* is the supremum
of radii satisfying the entire budget, as in §44; it is neither the
minimum distance nor a universal spin-glass transition.

**Status.** A full-series cavity inequality has been proved on paper;
the uniform posterior estimate (48.5) is open. Existing literature
already supplies beyond-Johnson results under characteristic and slack
conditions. Our exact prize certificate and its arithmetic estimates
remain unproved. No experiments or new formal verification were run.

## 49. An optimal two-moment cavity bound and its projective order parameter (2026-10-29)

### 49.1 A finite variational lemma

**[P, paper derivation]** Let X be any random variable in [0,1],
0<theta<1, c=E X, and u=E X^2. Thus c^2<=u<=c. Define

```text
F_theta(1,1)=1.
For c<1:
  a=(c-u)/(1-c),
  pi=(u-c^2)/(1-2c+u),
  F_theta(c,u)=pi+(1-pi)*a^theta.                     (49.1)
```

Here 0<=a<=c<1, 0<=pi<=1, and 0^theta=0. Then

```text
E X^theta <= F_theta(c,u) <= c^theta.                (49.2)
```

Moreover F_theta is the OPTIMAL upper bound knowing only c and u:
the random variable supported at a and 1, with mass pi at 1,
has exactly these moments and attains (49.2)'s first bound.
In particular

```text
F_theta(c,c^2)=c^theta,    F_theta(c,c)=c.            (49.3)
```

**Proof.** The endpoint c=1 is deterministic. For c<1 and a>0,
let P be the quadratic interpolant with

```text
P(a)=a^theta,  P'(a)=theta*a^(theta-1),  P(1)=1.
```

The third derivative of f(x)=x^theta is positive on (0,1].
The Hermite interpolation remainder has the sign of
(x-a)^2*(x-1), hence f(x)<=P(x) for x in (0,1].
Continuity includes x=0. Therefore E f(X)<=E P(X).
The two-point law described above has mean c and second moment u:
its second moment is c-(1-c)*a=u. As P and f agree on its
support, E P(X)=F_theta(c,u). Jensen on this law proves the
second inequality in (49.2). If a=0 then u=c, so
E[X(1-X)]=0 and X is supported on {0,1}; the bound is exact.
This also covers c=u=0. The endpoint a=0 does not require a
quadratic with finite derivative at zero. QED.

This is an explicitly signed finite variational bound. It needs no
Gaussian disorder, limiting free energy, or replica-symmetry ansatz.
Optimality concerns the two-moment information, not all information
available from the actual code.

### 49.2 Apply the lemma to one syndrome row

**[P, paper derivation]** At a reachable state W_j of §47, fix a
challenge z with Z_j(z)>0. Let p_z(w) be its survival fraction for
the next uniform nonzero residual functional. Compute

```text
c_z=E_w p_z(w),      u_z=E_w p_z(w)^2.
```

These are EXACTLY the one- and two-replica rank probabilities,
without a truncation of the binomial series. Consequently

```text
E_w[Q_(j+1)/Q_j | W_j]
 <= F_j := sum_z nu_j(z)*F_theta(c_z,u_z).            (49.4)
```

Separate challenge-wise application is at least as strong as
applying the same lemma after mixing z and w: both moments of
that mixture are known, and its extremal two-point bound is an
upper bound for the mixture of the challenge-wise extremal laws.

For comparison with §48, F_theta(c_z,u_z)<=c_z^theta.
Thus (49.4) improves or matches the challenge-resolved concavity
bound (48.3). It uses a different, globally valid majorant, rather
than the first two terms of a positive-series truncation. The
finite-cutoff ceiling (47.8) does not apply to this majorant.

### 49.3 The second replica is exact projective concentration

**[P, paper derivation]** Let d=m-j>=2. Under the current uniform
fiber measure mu_(j,z), write

```text
alpha_z = Pr[v=0],
b_z(ell) = Pr[v is nonzero and span(v)=ell],
beta_z = sum_(ell in projective(W_j^perp)) b_z(ell)^2,
v_d = (q^d-1)/(q-1),
kappa = (q^(d-1)-1)/(q^d-1),
g_2 = (q^(d-2)-1)/(q^d-1).
```

Two independent residuals have rank zero with probability alpha_z^2,
rank one with probability 2*alpha_z*(1-alpha_z)+beta_z, and rank two
with the remaining probability. Hence

```text
c_z = alpha_z+(1-alpha_z)*kappa,
u_z = alpha_z^2
    + kappa*[2*alpha_z*(1-alpha_z)+beta_z]
    + g_2*[(1-alpha_z)^2-beta_z].                     (49.5)
```

Subtracting c_z^2 gives the especially simple identity

```text
Var_w p_z(w)
 = q^(d-2)*(q-1)/(q^d-1)
       *[beta_z-(1-alpha_z)^2/v_d].                 (49.6)
```

The bracket is nonnegative by Cauchy--Schwarz. It is exactly the
excess collision probability of nonzero residual directions above
the uniform-projective baseline. No independent-entry or isotropy
assumption was used. At d=1 every nonzero functional has kernel zero,
so p_z(w)=alpha_z deterministically, c_z=alpha_z, u_z=alpha_z^2.

Two limiting examples clarify the sign of the cluster correction:

* If alpha_z=0 and all nonzero residual mass is on one projective
  direction, p_z(w) is 0 or 1. Then c_z=u_z=kappa and the exact
  fractional survival is kappa, rather than the looser kappa^theta.
* If alpha_z=0 and nonzero residual mass is uniform over all v_d
  projective directions, every w sees survival kappa. Then
  u_z=c_z^2 and the exact fractional survival is kappa^theta.

Thus clustering can HELP eliminate entire challenge fibers. It is
not correct to treat every cluster as a safety loss. The zero-residual
atom is different: it survives every row and can obstruct contraction.
These examples describe possible residual measures, not asserted
properties of the STARK configuration.

For fixed c_z, the extremal upper bound decreases as the supplied
second moment u_z increases. One can see this without differentiation:
the quadratic majorant in the proof has nonpositive quadratic
coefficient, so increasing u can only lower the optimum dual bound.
Thus a certified LOWER bound on beta_z, with alpha_z fixed, can
improve the cavity upper bound. Approximate inputs still need a
proved envelope over all admissible (alpha_z,beta_z); estimates of
the two coordinates cannot be substituted with arbitrary signs.

### 49.4 Reveal whole blocks: the same theorem uses only ranks

**[P, paper derivation]** Instead of one row, choose uniformly a
b-dimensional subspace A of the residual dual, 1<=b<=d, and impose
all its constraints. For h replicas whose residual span has
dimension s, their common survival probability is

```text
g_(d,b)(s) = GaussianBinomial(d-s,b;q)
                         /GaussianBinomial(d,b;q),   (49.7)
```

with numerator zero if b>d-s. This counts the b-subspaces of the
annihilator of that residual span. For b=1 it is (47.3).

In (49.4), replace c_z,u_z by the first two moments computed from
g_(d,b) and the current rank-zero/one/two distribution. This gives
a valid block bound F_(W,b). In particular it permits blocks with
strong contraction to compensate for other blocks with little loss.
For b=d the block is the entire residual dual and survival is
deterministic p_z=Y_L(z)/Z_j(z); this is exact but does not make
the endpoint count easier to bound.

Block size may depend on the current state. At each choice the
distribution over the next subspace is uniform as specified, and
after at most m rows of total dimension the endpoint is the same
Q_m for every proof path. This is proof randomness at fixed H and L.

### 49.5 A general closing certificate, and what is still missing

**[P, paper derivation]** For any such finite block policy, let S_t
be its current constraint state and F_t=F_(S_t,b_t). On a line with
Q_m>0 all ratios and bounds used below are positive. Jensen and
(49.4) imply

```text
log(M_L/q)
 <= theta*log N_L + E_policy sum_t log F_t.           (49.8)
```

Thus the single cumulative condition

```text
inf_L { E_policy sum_t [-log F_t] - theta*log N_L }
                                      >= lambda_MCA*log 2       (49.9)
```

is sufficient. No positive contraction at every individual step is
assumed, no line is averaged away, and no attack families are listed.

There is also a direct positive-potential formulation. Seek V_L(S)>=0
with V_L(S_terminal)>=1 and

```text
E_A [ (Q_(S+A)/Q_S)*V_L(S+A) | S ] <= V_L(S).        (49.10)
```

Then Q_S*V_L(S) is a supermartingale and the endpoint is independent
of the proof path, so

```text
M_L/q <= Q_m/q <= N_L^theta*V_L(S_initial).           (49.11)
```

A uniform bound N_L^theta*V_L(S_initial)<=2^(-lambda_MCA)
therefore closes this component. The two-moment bound (49.4) can
verify (49.10) when an appropriate upper envelope for the successor
potential is available. Unweighted survival moments alone do not
control their correlation with an arbitrary successor potential.

The boundary state can be exact, but a useful proof must give an
explicit potential with an inequality justified by accessible code
structure. Defining V from the unknown endpoint would be circular.
Similarly, (49.9) is not established merely by expressing its inputs
as ranks. The open work is a uniform bound on their evolution, or a
potential proving it, with constants strong enough for the prize.

**[D, programme]** This is the general framework to pursue: block
cavity interpolation with an optimal two-moment variational bound,
using zero-residual mass and excess projective concentration as local
observables. Fold geometry and prime-dependent dependencies both enter
the same actual rank law. Its next proof target is (49.10), rather
than an assumed ultrametric classification. The Rule 30 dictionary
already in conditional note §9.16 and the paper remains relevant to
the distinction between average laws and the fixed arithmetic object;
it is richer than the CA boundary representation alone.

**Status.** The variational lemma, exact projective variance, block
rank formula, and conditional certificate are proved on paper. No
uniform potential satisfying the prize budget has been proved. The
prize remains open in this repository. No experiments or new Lean
verification were performed.

## 50. Backtrack: the missing estimate, and a stronger geometric counting lemma (2026-10-29)

### 50.1 The cavity potential has not closed the problem

**[P, diagnostic identity]** For the fixed line and fixed endpoint of
§49, the least possible nonnegative potential satisfying (49.10) and
the terminal condition is

```text
V_*(S)=Q_m/Q_S.                                      (50.1)
```

Indeed every admissible potential obeys Q_S V(S)>=Q_m by iterating
its inequality from S to the deterministic endpoint. Conversely
(Q_(S+A)/Q_S)*V_*(S+A)=Q_m/Q_S for every successor, so V_* attains
equality. Likewise every complete reveal path has exactly

```text
sum_t log(Q_(S_t)/Q_(S_(t+1)))=log(q*N_L^theta/Q_m).
```

Thus an unrestricted optimization over potentials is the original
endpoint counting problem. The inequalities in §§47--49 remain valid,
but no independently bounded potential or posterior profile was
constructed. Their existence alone is not evidence of a closing proof.

There is a further limitation on the two-moment compression. If
c^2<=u<c with c>0, its extremal law in §49 is supported on two
STRICTLY POSITIVE values (one value when u=c^2). Therefore those
moments cannot force any positive probability that a whole fiber
dies. Correspondingly F_theta(c,u)->1 as theta->0. The endpoint
u=c is different: then the law is Bernoulli. This explains why an
optimal moment bound can still discard precisely the occupancy
information needed for a sharp bad-challenge count.

**[D, backtrack decision]** Retain §§47--49 as conditional tools.
Stop treating "find a potential" as a completed reduction in difficulty.
Return to §29's geometric cover, where dimension and degree can be
bounded by a separate algebraic construction. A useful improvement
there can be proved without knowing the endpoint.

### 50.2 Correct the all-line scope before attempting assembly

**[X, scope correction to the earlier strategy]** Model-line
Conjecture B plus the model fold recursion is not established to
imply safety for all adversarial lines. The source itself retracts
that implication in conditional note §4 and replaces it in
[§9.45](CONDITIONAL_THEOREM_20261022.md#945-the-lifting-lemma-every-line-over-f_p-is-a-characteristic-0-line-or-an-elimination-accident-4-restated-for-every-line-2026-10-25-p-for-the-lemma-theorem-1-and-corollary-2-x-on-4-d-for-the-readings).
Its replacement requires characteristic-zero extremality over ALL
lines, an all-line descent clause, and control of exceptional
specialization at the named prime. Grouping these into "structure"
and "primes" does not prove the missing coverage or descent clause.
The Rule 30 dictionary does not supply those clauses either.

### 50.3 Count rich isolated points by incidence, not by cut sequences

**[P, paper derivation]** Work over the algebraic closure of any field.
Fix distinct evaluation points x_1,...,x_n, 1<=k<n, and arbitrary
words f_1,f_2. In affine space with coordinates (z,c_0,...,c_(k-1)),
let the n agreement hyperplanes be

```text
H_i: sum_(j=0)^(k-1) c_j*x_i^j=f_1(i)+z*f_2(i).
```

Fix an INTEGER agreement threshold k+1<=A<=n. Let W be the set
of points lying on at least A of these hyperplanes for which the
intersection of ALL their agreement hyperplanes is a single point.
These are exactly the noncoherent witness points of §29.5. In
particular W is finite, since each such point is isolated by a
subset of the finite hyperplane arrangement.

Write

```text
m=n-k,               R=(n-k+1)/(A-k+1).
b_0=1,               b_d=m*R^(d-1) for d>=1.         (50.2)
```

For EVERY affine algebraic variety V, if D_d is the sum of degrees
of its distinct irreducible components of dimension d, then

```text
|W intersect V| <= sum_d D_d*b_d.                    (50.3)
```

No generic position assumption on V or the words is needed. Degree
here is the degree of the projective closure; the standard hyperplane
section inequality bounds the sum of component degrees of a proper
section by the original degree.

**Proof.** It suffices to treat an irreducible component V of degree D
and dimension d. Let c be the number of H_i containing V identically.
Any k distinct agreement equations solve the k coefficients uniquely
as affine functions of z, by Vandermonde inversion. Their intersection
is therefore an affine line.

If d>=2, necessarily c<=k-1. Every point of W intersect V belongs
to at least A-c hyperplanes which do NOT contain V. Each such proper
section has dimension d-1 and cumulative degree at most D. Induction
and incidence double counting give

```text
(A-c)*|W intersect V| <= (n-c)*D*b_(d-1).
```

Since A<=n, the ratio (n-c)/(A-c) increases with c, and consequently
is at most R when c<=k-1. This proves the induction step d>=2.

For d=1 and c<=k-1, the same incidence count with zero-dimensional
sections gives |W intersect V|<=D*R. Since A>=k+1,
R<=(m+1)/2<=m, which gives the claimed D*b_1.

For d=1 and c>=k, V is the entire affine line cut out by some k
agreement equations, and D=1. A point of W on this line must lie
on at least one H_i which does not contain the line: otherwise its
full agreement intersection would contain the line, contradicting
the definition of W. Each of the n-c remaining hyperplanes meets
the line in at most one point. Thus |W intersect V|<=n-c<=m.
Finally a zero-dimensional component contributes at most its degree.
Summing over components, with overcounting harmless, proves (50.3).
QED.

The exceptional final line is where a coherent polynomial pencil can
live. The proof pays at most n-k for its noncoherent intersections;
all higher-dimensional steps pay the agreement ratio R. It does not
classify which pencils or witness families occur.

### 50.4 The scalar-list version and explicit cover budgets

**[P, paper derivation]** For a fixed received word, work instead in
coefficient space with no z coordinate. Any k agreement hyperplanes
intersect in a single point. Thus EVERY positive-dimensional component
has c<=k-1, and the same induction starts at b_0=1 without a special
line case. If a scalar-list cover has cumulative degree L_d in
dimension d, then

```text
list size <= sum_d L_d*R^d.                          (50.4)
```

Suppose, uniformly over the actual adversarial words and lines, an
independent construction covers the noncoherent witnesses outside
at most E challenge values by a variety of dimension at most s>=1
and cumulative degree D. Then (50.3) yields

```text
M_L <= min(q, E + D*(n-k)*R^(s-1)).                  (50.5)
```

If the scalar-list cover has dimension at most s_list and cumulative
degree D_list, then L_1<=D_list*R^s_list. The elementary two-interleaved
bound L_2<=L_1^2 remains available where the protocol needs it.
All cover existence and characteristic hypotheses must be supplied
separately; (50.3)--(50.4) themselves work in every characteristic.

This improves the cover-to-count conversion in (29.11), which charged
D*sum_(j<=s) n^j by counting cut sequences. It uses the multiplicity
of incidences at each rich point. No novelty relative to the pruning
literature is asserted here.

For the MCA allocation epsilon=2^(-lambda), E<q*epsilon and

```text
log_2 D + log_2(n-k) + (s-1)*log_2 R
                      <= log_2(q*epsilon-E)         (50.6)
```

are sufficient. With error radius r=floor(n*delta), A=n-r, the ratio
is exactly R=(n-k+1)/(n-k-r+1), provided r<=n-k-1.
This retains finite rounding, the actual field, and every prefactor.

For scale only, at n=2^20, k=n/2 and A=k+8193, R is approximately
64. With E=0, the cover costs about
log_2 D + 19 + 6*(s-1) bits. This is an analytic reading of (50.6),
not a cover construction or a certified prize answer point.

### 50.5 Where this genuinely moves the proof, and where it stops

**[P]** Taking V to be the whole ambient space gives unconditional,
usually coarse bounds

```text
M_L <= min(q, (n-k)*R^k),
L_1 <= R^k.                                         (50.7)
```

Their exponential cost at large k does not close the intended prize
parameters. Their role is to make the missing improvement explicit:
replace ambient dimension k+1 by a small dimension s while keeping
the cumulative degree D and exceptional count E within (50.6).

**[D, next algebraic task]** Use an independently constructed
interpolating differential equation or other bounded-complexity
constraint to supply that cover. Audit its finite (E,D,s) bounds,
its characteristic restrictions, and its coverage of exact
noncoherent supports. The hidden-derivative literature cited in
§48.4 is an actual source of such constructions; no admissible
numerical triple for our target has been established here.

This backtrack leaves a stronger proved geometric counting lemma
and removes the unsupported suggestion that the cavity formulation
or model-line B was already a route closing all lines. A cover
defined as the set of unknown witnesses would again be circular;
its small complexity must come from the algebraic construction.

**Status.** No closing proof. The all-line scope correction is
inherited from the repository's existing retraction. Equations
(50.3)--(50.7) are proved on paper; a sufficiently small uniform
cover and the exact prize frontier remain open here. No experiments
or new formal verification were performed.

## 51. Entropy--Brascamp--Lieb: an exact dependency cost, and the limit of a Sanov shortcut (2026-10-29)

### 51.1 The literature inequality that survives the transfer test

**[D, primary sources checked]**
[Carlen--Cordero-Erausquin](https://arxiv.org/abs/0710.0870)
establish the duality between Brascamp--Lieb inequalities and entropy
subadditivity, including optimal constants. For finite abelian groups,
[Christ, Theorem 1.1](https://arxiv.org/pdf/1307.8442)
identifies the optimal functional constant by a maximum over subgroups.
These results supply an applicable finite inequality without a Gaussian
or random-code hypothesis. The derivation below spells out what it
counts in our setting; it does not assert a new version of those theorems.

Let G be a finite abelian group, B_i:G->G_i homomorphisms, and
0<s_i<=1. Define

```text
K_s = max_(U subgroup G)
          [log|U| - sum_i s_i*log|B_i U|].            (51.1)
```

The finite-group theorem says that exp(K_s) is the optimal constant
in the corresponding multilinear norm inequality. Its entropy form is

```text
H(X) <= sum_i s_i*H(B_i X) + K_s                    (51.2)
```

for EVERY distribution X on G. For G=F_p^d and F_p-linear maps,

```text
K_s = log(p)*max_(U <= F_p^d)
          [dim U - sum_i s_i*dim B_i U].             (51.3)
```

For extension fields, (51.1) remains valid with all additive
subgroups; equivalently use underlying F_p-subspaces and log p.
One must not silently replace that maximization by F_q-subspaces.

**[P, finite entropy deduction from the cited theorem]** Let nu_i
be the law of B_i X. Apply the functional theorem to f_i=nu_i^s_i;
their required norms are one. The finite Gibbs inequality gives

```text
H(X) + E log product_i nu_i(B_i X)^s_i
 <= log sum_(x in G) product_i nu_i(B_i x)^s_i <= K_s.
```

The left side is H(X)-sum_i s_i H(B_i X), proving (51.2).
Zero marginal probabilities are handled on the support of X.
Uniform X on a maximizing subgroup attains the entropy constant.

The directly related energy--entropy inequality, for real functions
phi_i on G_i, is

```text
log sum_(x in G) exp(sum_i phi_i(B_i x))
 <= K_s + sum_i s_i*log sum_(y in G_i) exp(phi_i(y)/s_i).
                                                               (51.4)
```

Its left side is a finite free energy. Its right side consists of
local partition functions plus an EXACT dependency cost K_s. The
cost increases when common directions are poorly seen by the maps.
All quantities concern the actual maps over the actual field.

### 51.2 Apply it to occupied challenges, with witness entropy removed

**[P, paper derivation]** Fix any RS code on distinct x_i, any line
f_1+z f_2, and integer radius r. Suppose its noncoherent bad-challenge
set has size M>0. For each bad z let Y(z) be the number of nearby
polynomials with noncoherent exact agreement support. Choose Z
uniformly among bad challenges, then choose the polynomial C
uniformly among its Y(Z) witnesses. Regard X=(Z,coeff(C)) as a
random variable on the additive group G=F_q^(k+1), and set

```text
B_i(z,c)=sum_(j=0)^(k-1) c_j*x_i^j - z*f_2(i),
alpha_i=Pr[B_i X != f_1(i)],
h_q(t)=-t log t-(1-t) log(1-t)+t log(q-1).
```

Every sampled witness has at most r errors, hence sum_i alpha_i<=r.
The elementary entropy bound for a variable with a specified atom
of mass 1-alpha_i is H(B_i X)<=h_q(alpha_i). The chain rule and
(51.2) therefore give the family-free inequality

```text
log M
 <= K_s + sum_i s_i*h_q(alpha_i)
                 - (1/M)*sum_(z bad) log Y(z).        (51.5)
```

The last term subtracts witness multiplicity exactly: the left side
counts occupied challenges, not configurations. No distribution of
the adversary, no generic rank, and no ultrametricity were assumed.
The distribution used to prove the inequality exists for every fixed
line; using it in a certificate still requires bounds on its marginals.

One unconditional relaxation drops the nonnegative subtraction and
maximizes sum_i s_i h_q(alpha_i) subject to alpha_i in [0,1] and
sum_i alpha_i<=r. This is an explicit concave optimization problem.
For equal weights s_i=s and r/n<=1-1/q it is at most s*n*h_q(r/n).
The exact rank cost K_s must still be bounded uniformly in f_2.

Equation (51.5) is a valid entropy-versus-dependence inequality.
It is not yet a useful numerical prize bound: the relaxed marginal
entropy is generally extensive, and the witness subtraction can
vanish when every bad challenge has just one witness.

### 51.3 Why plain coordinate entropy is not enough

**[P, paper derivation]** On any dimension-h MDS code C in F_q^n,
every h coordinates determine the entire codeword. For any law nu
on C and any h-subset I,

```text
H_nu(X)=H_nu(X_I)<=sum_(i in I) H_nu(X_i).
```

Averaging over I proves

```text
H_nu(X) <= (h/n)*sum_i H_nu(X_i).                    (51.6)
```

With U_C uniform on C and U_q uniform on F_q, this is equivalently

```text
D_KL(nu || U_C) >= (h/n)*sum_i D_KL(nu_i || U_q).
                                                               (51.7)
```

The coefficient h/n cannot be replaced by 1 uniformly: for a
point mass on a codeword the two sides before the coefficient are
h log q and n log q. This obstruction persists for a nonzero word.

Using the finite Gibbs variational identity, (51.6) gives, for any
strictly positive f:F_q->R,

```text
log E_(X uniform C) product_i f(X_i)
 <= h*log E_(v uniform F_q) f(v)^(n/h).               (51.8)
```

This is a rigorous product-test bound, but it only uses the MDS
property. It has no way to distinguish different RS evaluation
domains with that same property. For the positive odd-sector tilt
f(v)=1+kappa*cos(2*pi*v/p), it need not give the polynomial bound
needed in the model-line programme. A stronger bound must use the
particular tilt, additional algebraic relations, or controlled
conditioning, rather than assert full product-measure entropy.

### 51.4 A full Sanov bound is too strong, even for a positively tilted type

**[X, correction to a proposed route, not to the counting identities]**
Conditional note §9 describes an unrestricted type-class/Sanov bound
as equivalent to its positive partition-function bound. A bound for
one family of exponential tests does not imply that full type-class
bound. The following elementary obstruction also covers a type with
positive logarithmic tilt for some kappa>0.

**[P, counterargument]** Work over an odd prime p, with 2n dividing
p-1 and p>4n. Choose one representative x_i from each antipodal pair
of mu_(2n). The dimension-h odd-window code, 1<=h<n, consists of
evaluations of sum_(j=0)^(h-1) eta_j X^(2j+1) on these n points.
It is a GRS code: divide coordinate i by x_i and use the distinct
evaluation points x_i^2. In particular it contains g_a(x)=a*x for
each nonzero a. Each such word has n distinct values, so its empirical
type rho_a has entropy log n and KL(rho_a || U_p)=log(p/n).

Since at least one codeword has that type,

```text
Pr_(X uniform C)[type(X)=rho_a] >= p^(-h).
```

A proposed Sanov inequality with prefactor P(n) would give instead
P(n)*exp[-n*KL(rho_a||U_p)]=P(n)*(n/p)^n. Thus it requires

```text
P(n) >= p^(n-h)/n^n.                                (51.9)
```

This cannot be a polynomial in n uniform in p. The exact fair-share
type-class version is even stronger, replacing n^n by n!.

To ensure positive tilt, set T(a)=sum_i cos(2*pi*a*x_i/p).
Character orthogonality and the distinctness of all +/-x_i give

```text
sum_(a in F_p) T(a)=0,
sum_(a in F_p) T(a)^2=p*n/2,
T(0)=n.
```

If all nonzero a had T(a)<=0, then T(a)^2<=-n*T(a), giving
p*n/2-n^2<=n^2 and hence p<=4n, a contradiction. Choose a with
T(a)>0. For sufficiently small positive kappa,
sum_i log[1+kappa*cos(2*pi*a*x_i/p)]>0 by its derivative at zero.
The same type therefore violates the proposed uniform Sanov scaling
even within the positive-tilt class. This does NOT refute the much
weaker partition-function conjecture: one tilted codeword contributes
only its actual product weight divided by p^h to that average.

### 51.5 The restricted inequality worth targeting

**[D, research decision]** The applicable general tool is (51.2),
with the exact dependency correction (51.1), and its occupied-label
form (51.5). It does not establish the required small entropy by
itself. The model odd-sector problem needs a RESTRICTED exponential
moment bound for its specific cosine tilt, not a full Sanov theorem.
That model problem still does not cover all adversarial lines, as
§50.2 records.

For all-line safety, the concrete target remains an entropy bound
using algebraic compression, such as the cover inequality (50.5),
or a strengthening of (51.5) that uses compatibility beyond the
ordinary coordinate marginals. Any purported strengthening must
survive the point-mass test in (51.7) and count distinct challenges.
The finite-group theorem supplies a rigorous connection between
free energy, entropy, and arithmetic dependencies; it does not make
the outstanding arithmetic estimate automatic.

**Status.** The cited functional theorem is established literature;
the entropy application, MDS limitation, and Sanov counterargument
are proved above on paper. No inequality closing the prize budget
has been proved. No experiments or new Lean verification were run.

## 52. The hidden torus: spins, Mellin transforms, and a finite crossing dictionary (2026-10-29)

### 52.1 Identify the pi reference and what it supplies

**[D, primary sources checked]** The names are Arnab Priya Saha and
Aninda Sinha. Their
[Field Theory Expansions of String Theory Amplitudes, PRL 132, 221601 (2024)](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.132.221601)
constructs parameterized, crossing-symmetric representations of
Euler-Beta/string amplitudes and obtains a series for pi at a special
argument. It does not establish a coding-theoretic bound.
The methodological lesson is that a representation preserving the
full identity can be much more effective to truncate or estimate.

**[P, elementary identity]** The circle behind the relevant special
value is explicit:

```text
B(1/2,1/2)=integral_0^1 dx/sqrt(x*(1-x))=pi.
```

Substituting x=sin(phi)^2 turns this into twice the integral over
phi from 0 to pi/2. No conjectured physical mechanism is needed
for this occurrence of pi. A tunable representation is useful to
our proof only if its truncation remainder has a certified sign or
magnitude bound.

### 52.2 The actual hidden circle in the arithmetic count

**[P, paper derivation]** Let B be an h-by-d matrix over F_p, with p
odd. The model odd-window count concerns pairs of occupation bits
(x_i^+,x_i^-) in {0,1}^2 and the constraint

```text
B*(x^+-x^-)=0 in F_p^h.
```

Let Z_B(y) count these configurations with weight
y^(sum_i(x_i^++x_i^-)), for y>0. Character orthogonality gives

```text
theta_i(eta)=2*pi*(B^T eta)_i/p,
Z_B(y)=p^(-h)*sum_(eta in F_p^h)
              product_i [1+y^2+2*y*cos theta_i(eta)]. (52.1)
```

The entries in theta are represented modulo p; the exponential is
well-defined independently of their integer lifts. No embedding
of the FIELD F_p into C is being asserted. The map
x -> exp(2*pi*i*x/p) is an additive character into U(1).

Consider the function on the d-dimensional torus

```text
F_y(theta)=product_i [1+y^2+2*y*cos theta_i].
```

Its normalized Haar average is (1+y^2)^d. Its Fourier expansion is

```text
F_y(theta)=sum_(t in {-1,0,1}^d)
            y^wt(t)*(1+y^2)^(d-wt(t))*exp(i*t.dot(theta)).
```

The finite subgroup consisting of theta(eta) has annihilator
Bt=0 mod p. Therefore the exact normalized excess is

```text
Z_B(y)/(1+y^2)^d
 = 1 + sum_(t!=0, t in {-1,0,1}^d, Bt=0 mod p)
                         [y/(1+y^2)]^wt(t).          (52.2)
```

The constant term counts x_i^+=x_i^- for every pair: precisely the
antipodally closed configurations at this fold. The other terms are
nonzero frequencies aliased to zero by the modular sampling map.
This is an exact Fourier meaning for the modular excess in this
paired model. For an arbitrary B those nonzero terms need not all
be new relative to a characteristic-zero algebraic model; that
identification requires the appropriate cyclotomic independence.

There are thus two related circles in the programme: the complex
roots of unity used for the characteristic-zero domain, and the
additive-character circle enforcing constraints modulo p. For h
constraints and many coordinates the latter is naturally a torus,
not a single geometric circle. The factor 2*pi normalizes its
period; it does not itself bound the aliased frequencies.

### 52.3 Spin one-half is an exact local representation

**[P, character identity]** For
g_theta=diag(exp(i*theta/2),exp(-i*theta/2)) in SU(2), write

```text
chi_0(theta)=1,
chi_(1/2)(theta)=2*cos(theta/2),
chi_1(theta)=1+2*cos theta.
```

The tensor-product identity one-half tensor one-half = zero plus one
is the elementary character identity

```text
chi_(1/2)(theta)^2=chi_0(theta)+chi_1(theta)
                              =2+2*cos theta.        (52.3)
```

More generally, our fugacity-weighted pair factor is

```text
1+y^2+2*y*cos theta
 = (y^2-y+1)*chi_0(theta)+y*chi_1(theta).             (52.4)
```

Both coefficients are positive for y>0. This decomposes the local
factor into spin-zero and spin-one characters. Individual characters
can have negative values; coefficient positivity does not authorize
dropping arbitrary character terms in an upper bound.

At the occupation level, the difference x^+-x^- has values -1,0,1,
with two states at zero. These are the four states represented by
the character in (52.3). The spin-zero summand of a representation
must not be identified with the TWO neutral occupation states;
the two decompositions have different bases.

Only the torus character and the finite subgroup projection are
used in (52.1). The arithmetic interaction has not been shown to
possess full SU(2) symmetry, and replacing its finite average by
SU(2) Haar integration would change the problem.

Since Z_B has nonnegative coefficients, its fixed-occupation count
C_j obeys the exact coefficient bound

```text
C_j <= inf_(y>0) y^(-j)*Z_B(y).                      (52.5)
```

This is the chemical-potential/entropy bound available from the spin
representation. Estimating Z_B beyond (52.2)'s unknown arithmetic
sum is still necessary. These paired model counts do not restore
the missing all-line reduction discussed in §50.2.

### 52.4 Mellin acts on scale; use a convergent positive transform

**[P, paper derivation]** A bare polynomial in the fugacity generally
has no Mellin integral over (0,infinity) without regularization.
For our finite witness counts there is instead a convergent identity:
for 0<theta<1 and Y>=0,

```text
Y^theta = theta/Gamma(1-theta)
             *integral_0^infinity (1-exp(-t*Y))*t^(-1-theta) dt.
                                                               (52.6)
```

For Y>0 substitute u=tY and integrate by parts; the boundary
terms vanish and the remaining integral is Gamma(1-theta)/theta.
For Y=0 both sides vanish. Summing over challenges gives the
fractional partition sum from the positive heat-kernel statistic

```text
S_L(t)=sum_z [1-exp(-t*Y_L(z))].
```

Because each occupied challenge has integer Y_L(z)>=1,

```text
S_L(t) <= M_L <= S_L(t)/(1-exp(-t)),       t>0,       (52.7)
lim_(t->infinity) S_L(t)=M_L.
```

Thus a UNIFORM bound S_L(t)<=q*epsilon*(1-exp(-t)) at even one
positive t would certify the MCA target. The transform preserves
distinct-challenge occupancy and has a positive kernel. It does
not supply this upper bound: expanding S_L in witness moments
produces an alternating series, and uncontrolled truncation remains
invalid. This is a possible resummation interface, not a solved
large-deviation problem.

### 52.5 Conformal inspiration: finite cross-ratios and positivity

**[D, literature]**
[Gopakumar--Kaviraj--Sen--Sinha](https://arxiv.org/abs/1611.08407)
use Mellin-space crossing-symmetric expansions and consistency
constraints in the conformal bootstrap. We have not established
a conformal field theory for the arithmetic problem. There is,
however, an elementary finite counterpart of two of its ingredients.

**[P, finite construction]** Fix a syndrome plane U, identify P(U)
with X=P^1(F_q), and let w(x) indicate its occupied exceptional
directions. For g uniform in PGL_2(F_q), set a_g(x)=w(g*x). The
four-point function

```text
C(t)=E_g a_g(0)*a_g(1)*a_g(infinity)*a_g(t),
                                  t != 0,1,infinity,
```

satisfies

```text
C(t)=C(1-t)=C(1/t).                                  (52.8)
```

Indeed a projective change of coordinates preserves the averaging
measure, and permuting the four factors preserves their product.
The six usual cross-ratios are the resulting orbit. This is the
projective geometry already present in the framing of §43.

For unordered pairs A={x,y}, define v_g(A)=a_g(x)*a_g(y). Then

```text
K(A,B)=E_g v_g(A)*v_g(B) is positive semidefinite,    (52.9)
```

since c^T K c=E_g (sum_A c_A v_g(A))^2>=0. Thus crossing and
positivity have genuine finite meanings without postulating CFT
unitarity or a continuum limit. The averaging changes the chart
of one FIXED plane; it does not average away an adversarial plane.

These properties alone allow w identically one, so they cannot
give a small exceptional count. Any useful bootstrap must ALSO
impose the code-specific constraints, such as the actual-field
rank identities in §§43--44, with occupied directions distinguished
from support multiplicities. No finite-field conformal block basis
or positive spectral expansion sufficient for the prize is claimed.

### 52.6 What to carry into the proof

**[D, research direction]** The hidden torus and spin identities
provide exact representations. Mellin supplies a positive resummation
of the occupied-label statistic. Cross-ratio symmetry and Gram
positivity supply admissibility tests for a proposed comparison.
The potentially useful move is to choose a representation in which
the arithmetic constraints and a signed upper-bound remainder are
simultaneously simple. A faster series for the same unknown count,
or a basis change without a bound, does not close the proof.

The theta-series direction has already been considered in conditional
note §9.10; its recorded estimates do not control the required small
coefficients at the named prime. A Mellin transform of that series
would still need new coefficient control. It should not be presented
as an unexamined shortcut around the arithmetic obstruction.

**Status.** Equations (52.1)--(52.9) are finite identities or bounds
proved above on paper. The physical interpretations are readings.
No SU(2) invariance, conformal limit, or prize-closing arithmetic
estimate is assumed or proved. No experiments or Lean changes.

## 53. Choose algebraic compression: a finite all-line certificate (2026-10-29)

### 53.1 Strategy and its precise stopping point

**[D, strategy choice]** Use hidden-derivative interpolation to compress
ALL agreeing polynomials into a low-dimensional algebraic cover, then
apply (50.3). This avoids classifying locator families. The physical
interpretation is an upper bound on the number of surviving states;
the proof mechanism is algebraic dimension, degree, and incidence.
Neither ultrametricity nor an ensemble hypothesis is an input.

The recent [Harsha--Kumar--Saptharishi preprint, Sections 5--6](https://arxiv.org/html/2610.08610v1)
constructs differential interpolants and uses geometric pruning to
obtain large-characteristic, fixed-slack proximity bounds. Its displayed
asymptotic constants do not certify our finite prize point. Ordinary
correlated agreement alone also must not be substituted for MCA.

The concrete target remains a uniform triple (E,Delta,s) satisfying

```text
E + Delta*(n-k)*[(n-k+1)/(A-k+1)]^(s-1) <= q*epsilon_MCA. (53.1)
```

Here E counts exceptional challenge values and Delta is cumulative
degree, not the number of witnesses. A construction must work for
every pair of received words at the actual field characteristic.
The following makes the interpolation part finite without assuming
that such a sufficiently cheap triple already exists.

### 53.2 An explicit finite interpolation test

**[P, paper derivation]** Fix distinct x_i in F_q, arbitrary words
u,v, and y_i(Z)=u_i+Z*v_i. Choose differential order 0<=d<k,
multiplicity mu>=1, and a finite nonempty set J of distinct monomials
X^a Y_0^alpha_0 ... Y_d^alpha_d. Put

```text
N=|J|,
T=max_J [a+sum_(j=0)^d (k-1-j)*alpha_j],
B=max_J sum_j alpha_j,        b=max_J alpha_0.
```

Define a FINITE index set C as follows. For each (a,alpha) in J,
each 0<=ell<=a, and each tuple b_0,...,b_d,w>=0 with
b_0+...+b_d+w=alpha_0, include

```text
(h,beta_1,...,beta_d,w),
h=ell+sum_(j=1)^d j*b_j+(d+1)*w < mu,
beta_j=alpha_j+b_j.
```

Repeated indices are included only once. If

```text
N > n*|C|,                 T < mu*A,                (53.2)
```

there exists a nonzero polynomial Q(Z,X,Y_0,...,Y_d), supported
on J in its X,Y variables, with

```text
deg_Z Q <= b*min(n*|C|,N-1),   deg_Y Q <= B,          (53.3)
```

whose coefficients have gcd 1 in F_q[Z]. For EVERY z and EVERY
polynomial f of degree <k agreeing with u+z*v at >=A positions,

```text
Q(z,X,f,f^[1],...,f^[d])=0 identically.              (53.4)
```

Moreover Q(z,X,Y) is nonzero at every z in the algebraic closure.
The interpolation statement itself needs no characteristic restriction.

**Proof.** Impose at each i the polynomial congruence

```text
Q(Z,x_i+t,
  y_i(Z)+sum_(j=1)^d (-1)^(j+1)*t^j Y_j+t^(d+1)*V,
  Y_1,...,Y_d) = 0 mod t^mu.                        (53.5)
```

The index set C contains every possible coefficient of this remainder
in t,Y_1,...,Y_d,V. Thus these are at most n*|C| homogeneous
linear equations in N coefficients over F_q(Z). Each matrix entry
has Z-degree at most b. Equation (53.2) gives a nonzero kernel.
If the matrix rank is h, signed maximal minors of h independent
rows and h+1 suitably selected columns give a kernel vector of
degree <=bh. Divide its common polynomial factor. This preserves
the equations and degree bound and makes the vector primitive.
Primitivity prevents simultaneous vanishing at any algebraic z.
This kernel-vector step is also [Jeronimo, Lemma 5.1](https://arxiv.org/html/2609.05870v1).

The Hasse--Taylor identity, evaluated backwards from X to x_i,
gives, whenever f(x_i)=y_i(z),

```text
f(X)=y_i(z)+sum_(j=1)^d (-1)^(j+1)*(X-x_i)^j f^[j](X)
                    +(X-x_i)^(d+1)*V_i(X)
```

for a polynomial V_i. Substitute this into (53.5). Each agreement
position supplies a root of multiplicity >=mu of the left side
of (53.4). That polynomial has degree <=T<mu*A, so it is zero.
QED. The coefficient index set can overcount constraints; this only
makes (53.2) sufficient rather than necessary. No numerical search
or generic-rank assumption enters the argument.

### 53.3 From interpolation to the actual closing inequality

**[D, imported theorem and derived assembly]**
[Jeronimo, Theorem 5.5](https://arxiv.org/html/2609.05870v1)
provides the needed parametric jet cover: if k-1<p, B<p and
Q is primitive with deg_Z Q,deg_X Q<=D_0, D_0>=2, then

```text
s<=d+1,
E+Delta <= (D_0+k+1)^C_0(d,B),                      (53.6)
```

with an effective exponent. The theorem covers all polynomial
solutions outside E exceptional parameters. We have not extracted
a numerical value of C_0; effectivity is not a finite security estimate.

For (53.2), an independently bounded choice is

```text
D_0=max(2, max_J a, b*min(n*|C|,N-1)).
```

Apply this cover to the exact noncoherent witness points of §50.
Since all their full agreement intersections are isolated, (50.3)
counts them directly. Coherent pencils need not be discarded by
guessing their families. The resulting derived bound is

```text
M_L <= min(q, (D_0+k+1)^C_0(d,B) * (n-k) * R^d),
R=(n-k+1)/(A-k+1),                A>=k+1.           (53.7)
```

Indeed E+Delta*(n-k)*R^d is at most the displayed expression
because (n-k)*R^d>=1. A sufficient finite closing condition is

```text
C_0(d,B)*log_2(D_0+k+1) + log_2(n-k) + d*log_2 R
                      <= log_2 q - lambda_MCA.      (53.8)
```

This exposes a real optimization: higher derivative order can make
interpolation possible closer to capacity, but increases geometric
complexity. Optimizing agreement alone can destroy the security budget.
Use the sharper separated E and Delta whenever available.

The obligations are now explicit: construct J meeting (53.2), obtain
usable jet-degree constants or a sharper cover for that J, check
p>max(k-1,B), and verify (53.1). No acceptable finite tuple for the
prize has been established in this section. In particular, (53.8)
with an unspecified exponent is not a prize certificate.

### 53.4 Relation to delta* and the limits of the claim

**[D]** At relative radius delta set A=n-floor(n*delta).
The supremum of radii for which these certificates meet the chosen
MCA budget is a certified lower bound on the intrinsic MCA safety
threshold at that budget. It is not the code's relative minimum
distance and is not automatically an attained endpoint. For the
protocol version of delta*, combine the certificate with the actual
reduction's query, list, round, and cryptographic errors as in §44;
an MCA estimate alone is not a complete STARK soundness theorem.

Physics supplies the useful question: can the enormous apparent
configuration space be compressed before counting it? Here the
derivative order measures remaining degrees of freedom and the
cumulative degree charges branching. A Parisi formula for a random
ensemble is not a substitute for this worst-case, fixed-field charge.

**Status.** Strategy selected. Equations (53.2)--(53.5) have the paper
proof above; (53.6) is an imported preprint theorem, and (53.7)--(53.8)
are its assembly with §50. No exact prize closure, no asserted optimal
frontier, no experiments, and no new Lean verification. This is a
research-note continuation, not a banked campaign result.

## 54. Cover only what must be counted: one anchor and incomplete jets (2026-10-29)

### 54.1 The proposed signature move

**[P, paper derivation using the jet recurrence below]** The cover in
§53 is stronger than counting needs. We need a small-dimensional
superset of finitely many bad witnesses, not a description of the
entire differential-equation solution locus. Two savings follow:

1. Choose one generic Taylor anchor simultaneously for all nonsingular
   witnesses in a finite set. There is no need to union over a hitting
   set of anchors large enough for every possible polynomial solution.
2. Extend the triangular Taylor recurrence to all initial jets obeying
   its first equation and having nonzero separant. Discard the later
   consistency equations. The resulting overcover still has small
   dimension; it need not consist entirely of genuine ODE solutions.

The algebraic tools behind this are the triangular recurrence and
rational-graph degree bound in
[Jeronimo, Lemmas 5.4--5.7](https://arxiv.org/html/2609.05870v1).
Here they are applied to a different, weaker covering obligation.
No novelty claim is made without a separate literature audit.

### 54.2 A finite-witness covering lemma with explicit constants

Let Q be Z-primitive as in §53, with

```text
deg_X Q, deg_Z Q <= D,     deg_Y Q <= B,
D>=2, B>=1,               p>max(k-1,B),
0<=d<k.
```

Let T be ANY finite set of pairs (z,f), over the algebraic closure,
with deg f<k and Q(z,X,f,...,f^[d]) identically zero. Then, outside
at most BD values of z, T is covered by algebraic sets of dimension
at most d+1 and total cumulative degree at most

```text
Delta_fin = B*(D+B)*[8*(D+B)*(k+1)^2+2]^(d+1).      (54.1)
```

The cover can depend on T. The bound does not, and does not involve
|T|. This is an existential counting certificate, not an algorithm
for recovering the witnesses or a cover of all ODE solutions.

**Proof: nonsingular step.** Let s<=d be the highest derivative
variable on which the current primitive polynomial Q depends. Put
H=partial Q/partial Y_s. Since 0<deg_(Y_s) Q<p, H is nonzero.
For every witness under consideration for which

```text
H(z,X,f,...,f^[s]) is not identically zero,
```

its zeros in X are finite. The union of those zero sets over finitely
many witnesses is finite. Choose alpha in the infinite algebraic
closure outside that union. This one anchor works simultaneously.
It need not belong to the evaluation domain or even to F_q.

Write f(alpha+U)=sum_(j=0)^(k-1) c_j U^j and let

```text
Q_alpha(z,c_0,...,c_s)=Q(z,alpha,c_0,...,c_s),
H_alpha=partial Q_alpha/partial c_s.
```

For 1<=t<=k-1-s, the coefficient of U^t in the ODE equals

```text
binom(s+t,s)*H_alpha*c_(s+t) + G_t(z,c_0,...,c_(s+t-1)).
```

The binomial coefficient is nonzero because s+t< p. Thus, on
H_alpha!=0, these equations recursively define c_(s+t) as rational
functions of the initial variables (z,c_0,...,c_s).

For completeness, the degree estimate needed here is

```text
c_(s+t)=N_t/H_alpha^(2*t-1),
deg N_t <= 4*(D+B)*t^2.                             (54.2)
```

Constant nonzero binomial factors are absorbed into N_t. To check
this recurrence, any monomial contributing to coefficient U^t has
noninitial indices s+h_1,...,s+h_v with sum h_i<=t. Once the
isolated linear term is removed, either sum h_i<=t-1 or v>=2.
Consequently its denominator exponent is at most 2*t-2. Clearing
that denominator and dividing by H_alpha gives 2*t-1. For t>=2,
sum h_i^2<=t^2-2*t+2. The numerator-degree induction closes using

```text
1 + 4*(t^2-2*t+2) + (2*t-2) <= 4*t^2.
```

The t=1 case follows directly from G_1. Factors involving only
initial jets and the coefficients of Q contribute degree at most
D+B in this estimate.

Now take the whole constructible base

```text
U_alpha = { Q_alpha=0, H_alpha!=0 }
```

in the s+2 initial variables. Do NOT impose the remaining ODE
coefficient equations. If this base is nonempty, Q_alpha is nonzero,
its closure has dimension <=s+1 and cumulative degree <=D+B.
Indeed it is the union of components of the hypersurface Q_alpha=0
not contained in H_alpha=0. Saturation by H_alpha removes those
components; it cannot increase this degree bound.

Extend the rational Taylor recurrence over U_alpha. Set
E_0=4*(D+B)*(k+1)^2. Its numerator degrees and its common-denominator
degree are <=E_0 by (54.2). Clearing denominators in the projective
graph map gives forms of degree at most 2*E_0+2. Pulling back a
generic linear slice of codimension at most s+1 and applying Bezout
bounds the graph closure's cumulative degree by

```text
(D+B)*(2*E_0+2)^(s+1).                              (54.3)
```

The graph retains its initial variables, so dimension is unchanged.
Changing from Taylor to monomial coefficients is invertible linear.
Every nonsingular witness lies on this graph, even though arbitrary
points of the graph need not solve all ODE coefficient equations.

**Proof: singular step.** Factor H=c(Z)*Q_next with Q_next primitive
in Z. Exclude the roots of c, at most D values. Every remaining
singular witness solves the differential equation Q_next=0. Its
total Y-degree has decreased by at least one; its X- and Z-degrees
remain <=D. Repeat, using one generic anchor for the nonsingular
finite witnesses at each stage. There are at most B stages.

When the polynomial becomes independent of Y, Z-primitivity means
it cannot specialize to the zero polynomial in X, so it has no
polynomial-solution witnesses. Thus the recursion ends. Summing
(54.3) over at most B stages proves (54.1), with at most BD
exceptional parameter values. QED.

The finite-set anchor choice is not circular: avoidance of a finite
union of roots over an infinite field needs no bound on its size.
The degree estimate is uniform in alpha. Nor does extending scalars
replace the adversarial finite field: we still count only the original
F_q challenge values; the auxiliary varieties live over its closure.

### 54.3 Explicit assembly and what it buys

**[P, derived bound]** For each bad challenge select one noncoherent
polynomial witness. These form a finite set T with distinct z values.
Use Q from §53 and the cover just proved, then apply (50.3). With
R=(n-k+1)/(A-k+1) and A>=k+1, this gives

```text
M_L <= min(q, BD + Delta_fin*(n-k)*R^d).            (54.4)
```

Thus (53.2), the characteristic conditions, and

```text
BD + B*(D+B)*[8*(D+B)*(k+1)^2+2]^(d+1)
                         *(n-k)*R^d <= q*2^(-lambda_MCA)
                                                               (54.5)
```

are a completely explicit sufficient certificate. D can be the
D_0 of §53.3; there is no unspecified C_0 in this version. Every
assumption and constant remains visible. If B=0, a primitive
interpolant has no solution witnesses, so that case is treated
directly rather than through the displayed formula.

This saves the union over anchors and the degree cost of imposing
all residual consistency equations in the initial-jet space. It
does not establish that the resulting certificate is numerically
strong enough: the graph degree still costs roughly
(d+1)*[2*log_2(k)+log_2(D+B)+3] bits, besides the other factors.
Interpolation close to capacity may require d large enough to make
even this improved estimate unusable. Optimizing J and replacing
total graph degree by a sharper incidence estimate remain substantive
tasks, not consequences of the covering lemma.

**[D, physics interpretation]** This is controlled overcounting:
retain enough constraints to bound the degrees of freedom and charge
the remaining branches, while allowing extra states. Its advantage
is a one-sided certificate; it makes no claim that the physical
analogy determines the answer. A sharp delta* still requires the
finite inequality and the protocol composition to pass.

**Status.** Explicit paper bound, not Lean-verified. No finite prize
parameter tuple has been certified, no optimal frontier claimed,
and no experiments run. This continues the research note without
banking a campaign result.

## 55. Charge numerator degree against its pole order (2026-10-29)

### 55.1 A linear degree bound for Taylor reconstruction

**[P, paper derivation]** The quadratic numerator estimate in §54 is
valid but unnecessary for this overcover. Track numerator degree
together with the exponent of the common denominator. This improves
the bound without adding any assumptions.

At a nonsingular stage use the notation of §54: s is the highest
derivative order, H=H_alpha, and L=D+B. For
1<=t<=K:=k-1-s, write the triangular reconstruction with the fixed
denominator exponent e_t=2*t-1. Then

```text
c_(s+t)=N_t/H^(2*t-1),
deg N_t <= (2*t-1)*L.                              (55.1)
```

All degrees here are total degrees in the base variables
(z,c_0,...,c_s). Nonzero scalar binomial factors are absorbed in N_t.

**Proof.** Each coefficient equation before reconstruction has total
degree <=L in z and all Taylor coefficients. After isolating the
linear term in c_(s+t), a monomial of G_t can be written as an
initial-variable polynomial of degree <=L times a product of
noninitial coefficients c_(s+h_1),...,c_(s+h_v). As in §54,

```text
sum_i (2*h_i-1) <= 2*t-2.                          (55.2)
```

For t=1 there are no such noninitial coefficients and deg N_1<=L.
For the induction step substitute the earlier fractions and put
all terms over H^(2*t-2). By induction their numerator degrees
are at most

```text
L + sum_i e_(h_i)*L
       + [2*t-2-sum_i e_(h_i)]*deg H
    <= (2*t-1)*L,
```

since deg H<=L. Solving for c_(s+t) adds one factor of H to the
denominator and none to the numerator. This proves (55.1). QED.

This bookkeeping is why the recurrence need not accumulate a
quadratic degree: clearing a missing denominator power consumes
the same degree allowance already assigned to that power.

### 55.2 Smaller graph degree, with singular stages kept separate

**[P, paper derivation]** Let ell=max(0,2*K-1). After putting all
reconstructed coefficients over H^ell, (55.1) bounds each numerator
degree by ell*L. The initial coordinates, including z, have
numerators of degree at most 1+ell*L. Hence the projective graph
map has degree at most

```text
F_s=1+max(0,2*(k-1-s)-1)*(D+B).                    (55.3)
```

When K=0 the map is the identity and F_s=1. The base hypersurface
has cumulative degree <=D+B and dimension <=s+1. The same generic
linear-section argument as §54 therefore gives the stage bound

```text
Delta_stage <= (D+B)*F_s^(s+1).                    (55.4)
```

For a specific primitive-derivative chain Q_j, let B_j be its
total Y-degree, s_j its highest derivative order, and D_j>=2 a
bound on both coefficient degrees. Keep the actual chain data:

```text
L_j=D_j+B_j,
F_j=1+max(0,2*(k-1-s_j)-1)*L_j,
E <= sum_j deg(content_Z(partial Q_j/partial Y_(s_j))),
M_L <= min(q, E + (n-k)*sum_j L_j*F_j^(s_j+1)*R^(s_j)),
R=(n-k+1)/(A-k+1).                                (55.5)
```

There are at most B stages. The first bound is on the union of
roots of the contents; repeated roots or values need be counted
only once. Equation (55.5) follows from the dimension-specific
bound (50.3), rather than rounding every stage to dimension d+1.
It applies to a constructed Q. A uniform all-line theorem still
needs uniform chain bounds or the envelope below; favorable data
for one line do not establish safety for all lines.

With only the original uniform bounds D,B,d known, put

```text
L=D+B,                    F=1+2*k*L.
```

The deliberately loose inequality F_j<=F gives the simple uniform
replacement for (54.4):

```text
M_L <= min(q, BD + B*L*F^(d+1)*(n-k)*R^d).          (55.6)
```

The previous estimate remains valid. This one replaces its
quadratic-in-k map-degree factor by a linear-in-k factor. It is
still potentially expensive when the required differential order
is large, and neither estimate claims an optimal degree bound.

### 55.3 Optimize interpolation and counting together

**[P, rearrangement of a sufficient certificate]** Suppose the
MCA error allocation is 2^(-lambda). For a proposed monomial set
J and its resulting bounds B,D,d, let

```text
Q_budget=q*2^(-lambda)-BD.
```

If Q_budget<=0 this envelope cannot certify the target. Otherwise
(55.6) is within budget exactly when its untruncated numerator is,
which is the finite inequality

```text
d*log_2(F*R)
 <= log_2 Q_budget - log_2(B*L) - log_2(n-k) - log_2 F.
                                                               (55.7)
```

This statement assumes 0<2^(-lambda)<1, so the trivial truncation
at q cannot itself pass. The bound does not assume D and B are
independent of d: recompute them for each candidate J. A negative
right-hand side rejects that candidate even at order zero.

The joint analytic design problem is therefore

```text
|J| > n*|C(J,mu)|,
max_(a,alpha in J) [a+sum_j(k-1-j)*alpha_j] < mu*A,
p>max(k-1,B(J)),
and (55.7), with D from (53.3).
```

Taking multiplicity or differential order to infinity is not a
free limiting argument for the finite prize. Both alter the
counting cost. The stage-specific expression (55.5), or a sharper
uniform estimate for it, can outperform this envelope.

### 55.4 An analytic baseline checks where an improvement must enter

**[P, exact monomial count and its asymptotic consequence]** For
k>=2 and derivative order zero, take the usual weighted triangle

```text
J_mu={(a,b): a,b>=0, a+(k-1)*b < mu*A},
b_max=floor((mu*A-1)/(k-1)).
```

Its exact size and a sufficient local constraint count are

```text
N_mu=(b_max+1)*mu*A
                -(k-1)*b_max*(b_max+1)/2,
|C| <= mu*(mu+1)/2.                                (55.8)
```

Indeed the local substitution is Y=y_i+t*V, and its remainder
only contains t^h*V^w with 0<=w<=h<mu. The sufficient finite
interpolation test is N_mu>n*mu*(mu+1)/2. Its leading terms are

```text
N_mu=mu^2*A^2/[2*(k-1)] + O_(A,k)(mu),
n*mu*(mu+1)/2=n*mu^2/2+O_n(mu).
```

Thus this standard order-zero construction, in its large-multiplicity
limit, crosses at A^2=n*(k-1): the familiar Johnson agreement
threshold. This is a diagnosis of this construction, not a no-go
theorem for all possible interpolants or codes. Finite boundary
effects are governed by (55.8), not suppressed into an assertion
at equality.

The order-zero baseline exposes the two distinct requirements:
hidden-derivative interpolation must improve the agreement threshold,
while the pole-order and finite-witness arguments must keep its
counting cost within the field's security budget. Improving only
one side does not close the proof.

**Status.** Equations (55.1)--(55.8) are paper derivations, not new
Lean certificates. The linear degree bound strengthens §54. No
finite beyond-Johnson prize tuple is certified here; no experiment,
commit, or campaign-result banking is performed.

## 56. Audit and retain the Taylor-order coupling (2026-10-29)

### 56.1 Audit of the inputs and of the quantifiers

**[P, paper audit; not Lean-verified]** The arguments in §§50 and
53--55 survive the following checks. These checks concern those
arguments, not the earlier proposed physics or heights closures.

* In §50, any k agreement hyperplanes intersect in an affine line,
  by the Vandermonde equations. An exact support of size at least
  k+1 is either jointly explained, or its full intersection is one
  point. A jointly explained exact support is automatically maximal:
  its explaining pair is unique on any k positions, and any additional
  joint agreement would also be an agreement of the original witness.
  Thus the isolated-point count really counts the MCA failures.
* In §53, the local equations are polynomial identities in the hidden
  variables. No independence of their coefficients is assumed. Dividing
  a polynomial kernel vector by its content preserves those identities
  in the integral domain F_q[Z]. Primitivity prevents a zero
  specialization, including after extending to the algebraic closure.
* In §54, select one witness per bad challenge before choosing anchors.
  This is a finite set. At each derivative stage the nonzero evaluated
  separants have finitely many roots, so a common anchor exists over
  the algebraic closure. The degree estimate is uniform in that anchor.
  At a nonempty nonsingular stage Q_alpha is a genuine nonzero
  hypersurface equation: its derivative H_alpha is nonzero there.
* In §55, a remainder monomial with noninitial excesses h_i has
  sum_i(2h_i-1)<=2t-2. This bounds both the denominator and the
  numerator after clearing denominators. Generic linear slices of
  the rational image give the stated degree bound; saturation only
  removes hypersurface components. Singular differentiation decreases
  total Y-degree, and content roots account for the excluded z values.

The only characteristic requirements used in this cover proof are
p>k-1 for the triangular binomial factors and p>B for nonvanishing
ordinary partial derivatives. The local interpolation uses Hasse
derivatives and does not require p>mu or p>deg_X Q.

The hidden-derivative mechanism and rational-graph framework are
consistent with [Harsha--Kumar--Saptharishi, §3.3.1](https://arxiv.org/html/2610.08610v1)
and [Jeronimo, §5](https://arxiv.org/html/2609.05870v1).
The finite estimates below are proved here; neither preprint's
unspecified asymptotic exponent is used as a security certificate.

### 56.2 The coupled count for an arbitrary finite tail set

**[P]** Fix k>=2, 0<=d<k, integer mu>=1, and a finite nonempty
S subset of N^d. Write kappa=k-1 and, for beta in S, set

```text
T_beta = mu*A - sum_(j=1)^d (k-1-j)*beta_j,
J = { X^a Y_0^r Y_1^beta_1 ... Y_d^beta_d :
      beta in S, a,r>=0, a+kappa*r<T_beta }.
```

Discard beta with T_beta<=0. The exact number of unknown monomials is

```text
N = sum_(beta in S) sum_(r>=0) max(0,T_beta-kappa*r).       (56.1)
```

All quantities inside max are integers, so this is exactly the number
of allowed a, with no endpoint adjustment. Define the Minkowski sum
of exponent sets in the ordinary additive sense and put

```text
Lambda(ell) = { gamma in N^d : sum_(j=1)^d j*gamma_j<=ell },
C = sum_(w=0)^floor((mu-1)/(d+1))
       sum_(ell=0)^(mu-1-(d+1)*w) |S+Lambda(ell)|.          (56.2)
```

There are at most C local coefficient constraints. Consequently

```text
N > n*C                                                     (56.3)
```

suffices to construct a primitive symbolic interpolant covering every
polynomial with at least A agreements, for every received-word pair.

**Proof of the coupled count.** In (53.5), an output monomial has the
form t^nu Y^(beta+gamma) V^w. If e is the Taylor power selected from
(x_i+t)^a, then

```text
nu = e + sum_j j*gamma_j + (d+1)*w.
```

For a fixed surviving pair (nu,w), put ell=nu-(d+1)*w. Necessarily
gamma belongs to Lambda(ell), rather than merely Lambda(mu-1).
Summing the possible Y-exponents over all such pairs gives (56.2).
Restrictions from r, from a, and from vanishing multinomial
coefficients can reduce this count further. They cannot increase it.
Thus C is a bound on the number of coefficient slots, not an assertion
about the rank of the local map. The weighted degree of every monomial
in J is <mu*A, so §53's root-multiplicity proof applies. QED.

For use in the cover, exact degree bounds read

```text
b = max_(T_beta>0) floor((T_beta-1)/kappa),
B = max_(T_beta>0) [|beta|_1+floor((T_beta-1)/kappa)],
D_X = max_(T_beta>0) (T_beta-1).                           (56.4)
```

Here b bounds deg_(Y_0), while B bounds total Y-degree. They must not
be interchanged. We assume N>0 whenever using these maxima.

### 56.3 One derivative: exact finite formulas

**[P]** For k>=3, d=1 and S={0,...,h}, write tau=k-2. For each
0<=b_tail<=h, put T=mu*A-tau*b_tail. If T>0, its contribution to N is

```text
j=floor((T-1)/kappa),
(j+1)*T-kappa*j*(j+1)/2.                                 (56.5)
```

The contribution is zero if T<=0. The coupled constraint bound becomes

```text
C_(mu,h) = sum_(w=0)^floor((mu-1)/2)
             sum_(ell=0)^(mu-1-2w) (h+ell+1).

C_(2m,h)   = m*(m+1)*[h+(4m+5)/6],
C_(2m+1,h) = (m+1)^2*(h+1)+m*(m+1)*(4m+5)/6.             (56.6)
```

These are exact evaluations of the sufficient count C, not exact
local ranks. They follow by summing t*(h+1)+t*(t-1)/2 over
t=mu,mu-2,... . They keep the Taylor/derivative coupling that is
lost by replacing every h+ell+1 with h+mu.

## 57. Optimize the one-derivative comparison before taking limits (2026-10-29)

### 57.1 A finite multiplicity condition without hidden constants

**[P]** Let c>0 be rational, choose an even mu with h=c*mu an integer,
and assume c<=A/tau. Left-endpoint sums dominate the integrals of the
nonnegative decreasing functions in (56.1). Therefore

```text
N >= mu^3 * I(c),
I(c) = [A^3-(A-tau*c)^3]/(6*kappa*tau),

C_(mu,c*mu) = mu^3*(c/4+1/12)
                +mu^2*(c/2+3/8)+5*mu/12.                 (57.1)
```

For clarity, first sum over r to obtain at least
(mu*A-tau*b_tail)^2/(2*kappa), then integrate b_tail from 0 to h.
No asymptotic remainder is needed for the lower bound on N.

Define the normalized positive slack, when it exists, by

```text
g(c) = I(c)/n - c/4 - 1/12.
```

A fully finite sufficient test is

```text
g(c)>0,
mu*g(c) > c/2+3/8+5/(12*mu).                             (57.2)
```

In particular, it suffices to take an even denominator-compatible mu
such that mu>(c/2+7/12)/g(c). The latter uses mu>=2. The cover's
separate requirement p>B must still be checked: one cannot send mu
to infinity inside a fixed finite-characteristic application.

### 57.2 Exact optimizer of the leading comparison

**[P]** The leading slack G(c)=I(c)-n*(c/4+1/12) is maximized at

```text
u=sqrt(n*kappa/2),
c_*=(A-u)/tau                                             (57.3)
```

when A>u. If A<=u its maximum over c>=0 is at c=0 and is negative.
Here extend I(c) by replacing A-tau*c with its positive part when
c>A/tau. On the relevant interval,

```text
G'(c)=(A-tau*c)^2/(2*kappa)-n/4.
```

It changes sign once, from positive to negative, and beyond A/tau
the derivative is -n/4. Substitution gives

```text
G(c_*) = (A-u)^2*(A+2u)/(6*kappa*tau)-n/12.               (57.4)
```

Thus the optimized strict leading condition is

```text
A>sqrt(n*(k-1)/2),
2*(A-sqrt(n*(k-1)/2))^2*(A+2*sqrt(n*(k-1)/2))
                                      > n*(k-1)*(k-2).   (57.5)
```

With strict slack, choose a rational c sufficiently close to c_* and
then use (57.2). This converts the leading comparison into a finite
interpolation statement. It does not by itself pass a field budget.

At the finite Johnson agreement J=sqrt(n*(k-1)), (57.5) reduces to

```text
(k-2)^2/[n*(k-1)] < 3-2*sqrt(2).                         (57.6)
```

This tests whether the leading comparison has room immediately below
J; the integer threshold A and finite mu must still pass (56.3).
When k/n tends to a fixed rate rho, the cutoff becomes exactly
rho<3-2*sqrt(2). The proposed low-rate conclusion is therefore correct.
It does not include rate 1/2 (or rate 1/4).

Equivalently, with a=A/n at fixed rate, the optimized boundary is

```text
2*(a-sqrt(rho/2))^2*(a+2*sqrt(rho/2)) = rho^2,
a>sqrt(rho/2).                                           (57.7)
```

The left side is strictly increasing in this range. For
rho<3-2*sqrt(2), its unique crossing lies below sqrt(rho).
This is an optimization of this sufficient one-derivative monomial
count, not an impossibility theorem for other interpolants, for
higher derivative orders, or for the actual codes.

## 58. Spend interpolation surplus on challenge degree (2026-10-29)

### 58.1 A polynomial-kernel bound from dimension alone

**[P]** The maximal-minor degree bound of §53 is unnecessarily large
when N substantially exceeds the number of equations. Let M=n*C,
assume N>M, and let b bound deg_(Y_0) in J. The interpolation matrix
has entries of Z-degree at most b. Seek each of its N unknown
coefficients as a polynomial in Z of degree at most e.

There are N*(e+1) scalar unknowns and at most M*(e+b+1) scalar
equations. Hence any nonnegative integer e satisfying

```text
(N-M)*(e+1) > M*b                                         (58.1)
```

works uniformly for every received-word pair. In particular, take

```text
e = floor(M*b/(N-M)).                                    (58.2)
```

Divide the resulting nonzero vector by its common polynomial factor.
This gives a primitive Q with deg_Z Q<=e and the same monomial
support and multiplicity guarantees as before. This proof needs
neither a rank computation nor a favorable choice of the adversarial
line. If b=0, e=0 suffices. Since N-M is a positive integer, (58.2)
is never worse than the old bound b*M.

At a fixed positive fractional surplus, M/(N-M) is bounded as n
grows. Challenge degree e can therefore be independent of n, even
though the number of interpolation equations grows with n.

### 58.2 Remove deg_X Q from the cover-degree charge

**[P]** Revisit §§54--55 with separate bounds

```text
deg_Z Q<=e,       deg_Y Q<=B,       deg_X Q finite,
p>max(k-1,B),     L=e+B.
```

There is no need to include deg_X Q in L. After choosing alpha,
the coefficients of Q(Z,alpha+U,Y) are polynomials in Z,Y of total
degree at most e+B. Powers of alpha and their binomial coefficients
are scalars. Every coefficient equation used in the Taylor recurrence
therefore has degree at most L in Z and the Taylor coefficients,
regardless of deg_X Q.

The numerator proof of (55.1) now gives

```text
deg N_t <= (2t-1)*(e+B).                                 (58.3)
```

At a singular step, the Z-content of the highest-variable derivative
has degree at most e. Dividing it out does not increase e or the
X-degree. Finite X-degree is enough for anchor avoidance; the number
of excluded anchor values is never charged against challenge values.
This is the precise reason the X-degree can disappear from this
finite-witness cover. It would not follow from a requirement that
one fixed finite anchor set work for all polynomial solutions.

With F=1+2*k*L, at most B derivative stages now give the all-line bound

```text
U_M = B*e + B*L*F^(d+1)*(n-k)*R^d,
R=(n-k+1)/(A-k+1),
M_bad <= min(q,U_M).                                    (58.4)
```

Its proof is exactly the finite-witness construction followed by
(50.3), with the degree bookkeeping just established. In particular
there is no uncontrolled exceptional-prime set. The bound holds over
every F_q of characteristic p>max(k-1,B), for every evaluation set
and every pair u,v in F_q^n. Stages of lower order can still be charged
separately using (55.5), with e_j in place of D_j.

### 58.3 The corresponding scalar-list bound

**[P]** For a fixed scalar received word, interpolation can be performed
over F_q without Z. Repeat the finite-witness proof in coefficient
space, choosing anchors for the finite list of F_q-polynomials.
Each nonsingular base has dimension at most s, rather than s+1,
and degree at most B. There are no exceptional challenge values.
Using §50.4, a uniform scalar-list bound is

```text
F_0=1+2*k*B,
U_1=B^2*F_0^d*R^d,
L_1<=U_1,                  L_2<=U_1^2.                  (58.5)
```

The second inequality holds because both rows of a two-interleaved
list member are scalar list members at the same agreement threshold.
No independence of their supports is asserted. If an interpolant has
B=0, it has no polynomial-solution witnesses and is handled directly.

### 58.4 The joint finite objective

**[P, certificate interface]** Equations (56.1)--(56.4), (58.1),
and (58.4) supply a fully explicit optimization problem:

```text
choose d,mu,S,e with N>n*C and (N-n*C)*(e+1)>n*C*b;
require p>max(k-1,B), A>=k+1;
minimize B*e+B*(e+B)*[1+2*k*(e+B)]^(d+1)*(n-k)*R^d.
                                                               (58.6)
```

At the same time retain U_1 from (58.5) if the application needs a
list bound. To allocate lambda_MCA bits to this single MCA event,
require U_M<=q*2^(-lambda_MCA). More explicitly, for B>=1 and
q*2^(-lambda_MCA)>B*e, this is

```text
log2(B*(e+B))+(d+1)*log2(1+2*k*(e+B))
       +log2(n-k)+d*log2 R
                   <= log2(q*2^(-lambda_MCA)-B*e).        (58.7)
```

The choice maximizing interpolation slack need not minimize (58.6).
Larger mu increases B and e, while too little surplus makes (58.2)
expensive. These formulas expose that tradeoff without an experiment
or a generic-rank assumption. For fixed interpolation parameters,
fixed rate and positive slack, this cover costs O(n^(d+2)) for MCA
and O(n^d) for the scalar list, with explicit constants above.

## 59. An unconditional finite beyond-Johnson certificate (2026-10-29)

### 59.1 A uniform rate-1/16 family with explicit constants

**[P, paper theorem; not Lean-verified]** Let n>=512 be a multiple
of 16, and set

```text
k=n/16,       A=ceil(6*n/25),       delta=1-A/n.
```

Let F_q have characteristic p>max(k-1,517), with q>=n. For EVERY
set of n distinct evaluation points in F_q and EVERY pair of
received words u,v in F_q^n, the number of challenges admitting a
degree-below-k explanation with at least A agreements whose exact
support is noncoherent satisfies

```text
M_bad <= min(q, 2^49*n^3).                                (59.1)
```

The scalar and two-interleaved lists at the same radius obey

```text
L_1 < 2^27*n,             L_2 < 2^54*n^2.                (59.2)
```

The proof below also gives the strict inequality M_bad<2^49*n^3;
it does not assert M_bad<q when the polynomial bound is vacuous.
These are all-line and all-word bounds over the stated actual field,
not results for random lines or selected witness families.

**Proof of interpolation, including every constant.** Choose

```text
d=1,     mu=h=128,     S={0,...,128}.
```

The exact constraint bound from (56.6) is

```text
C=64*65*[128+261/6]=713440.
```

For c=1, A>=6n/25, kappa<=n/16 and tau<=n/16. On 0<=x<=1,
A-tau*x is positive. Therefore (57.1) implies

```text
N/(n*128^3) >= 288/625-3/25+1/96
            = 21073/60000 = 1/3+1073/60000.

C/128^3 = 1/3+7/1024+5/196608 < 341/1000,
(N-n*C)/(n*128^3)
       >=1073/60000-7/1024-5/196608 > 11/1000.           (59.3)
```

These are rational inequalities, not sampled counts. In particular
N>n*C with a uniform fractional surplus.

All tail exponents are active. From (56.4),

```text
b=floor((128*A-1)/(k-1)) <=511,
B=floor((128*A+127)/(k-1)) <=517.                        (59.4)
```

For example, these follow directly from A<=6n/25+1 and

```text
128*A-1 <=(768/25)*n+127 <512*(n/16-1),
128*A+127 <=(768/25)*n+255 <518*(n/16-1),
```

where both strict inequalities hold for n>=512. Thus

```text
b*n*C/(N-n*C) < 511*(341/11)=15841.
```

Taking e=15841 satisfies (58.1). We consequently have a primitive
interpolant with deg_Z Q<=15841 and total Y-degree at most 517,
uniformly in u,v. A smaller e can be retained from (58.2), but is
unnecessary for this certificate.

**Proof of the counts.** Use the uniform envelopes

```text
L=e+B<=16358<2^14,
F=1+2*k*L <2^11*n,
R <=((15/16)*n+1)/((71/400)*n+1) <375/71<6,
B*e<2^24.
```

Equation (58.4) gives

```text
U_M <2^24 + 6*2^46*n^3 <2^49*n^3.
```

For the scalar list, F_0=1+2kB<=65n. Hence (58.5) gives

```text
U_1 <=517^2*65*n*6 =104242710*n <2^27*n.
```

Squaring proves the two-interleaved bound. QED.

Finally this radius is strictly beyond even the finite Johnson
threshold based on k-1. Indeed, for n>=512,

```text
A^2 <=(6*n/25+1)^2 < n*(n/16-1)=n*(k-1).                (59.5)
```

The difference in the last strict inequality is
(49*n^2-14800*n-10000)/10000, which is positive in this range.
Thus delta>1-sqrt((k-1)/n)>3/4, while
delta>=19/25-1/n. There is no asymptotic qualification in
(59.1)--(59.5).

### 59.2 A protocol block for which the query dependence is proved

**[P, explicitly scoped ideal-oracle consequence]** The preceding
MCA theorem is not by itself a full STARK soundness reduction.
Here is a self-contained block to which it does apply. This is the
same kind of constrained-code experiment discussed in §27 and in
the [Arnon--Boneh--Fenzi survey](https://eprint.iacr.org/2026/680).

The words u,v are fixed as oracles before a uniform z in F_q is
sampled. A public linear functional ell on coefficient vectors and
targets a_0,a_1 are fixed as well. After seeing z, the prover sends
the coefficients of a polynomial f of degree <k. The verifier checks

```text
ell(f)=a_0+z*a_1
```

and then samples t independent uniform domain positions, with
replacement, checking f(x_i)=u_i+z*v_i at every sampled position.
The extraction relation asks for degree-below-k polynomials g,h
jointly agreeing with (u,v) on at least A coordinates and satisfying
ell(g)=a_0 and ell(h)=a_1.

For ANY certified bounds U_M on the bad-challenge count and U_1 on
the scalar list, the probability of acceptance without this
extraction guarantee is at most

```text
epsilon_block <= (U_M+U_1^2)/q + (A/n)^t.                 (59.6)
```

**Proof.** Outside the at most U_M MCA challenges, a response f with
at least A agreements has a jointly explained exact support S. The
unique pair g,h is recovered by interpolating u,v on any k points
of S, and f=g+zh by agreement on those k points. This pair belongs
to the two-interleaved list of (u,v). If it violates either target
constraint, the verifier's linear check becomes a nonzero affine
equation in z and holds for at most one z. Union over all such
listed pairs costs at most U_1^2 challenges. This union is fixed
before z is sampled; the prover may choose f adaptively afterward.

If f has fewer than A agreements, it is fixed before the fresh
query positions are drawn, so its probability of passing all t
checks is at most (A/n)^t. Conditioning on any prover randomness
does not change this bound. The extractor can evaluate the two
oracles and f on the domain to recover S and then interpolate;
it needs no enumeration of the algebraic overcover. This proves
(59.6) for the stated experiment. QED.

For lambda security bits, write H=(U_M+U_1^2)/q. Whenever
H<2^(-lambda), a sufficient query count is

```text
t >= ceil( log2(1/(2^(-lambda)-H)) / log2(n/A) ).          (59.7)
```

For (59.1)--(59.2), a simpler conservative allocation is

```text
q >= 2^(lambda+51)*n^3,
t >= ceil((lambda+1)/log2(n/A)).                         (59.8)
```

Indeed U_M+U_1^2 <2^49*n^3+2^54*n^2 <2^50*n^3 for
n>=512. The algebraic term then consumes less than half of the
target error budget, and the query term consumes at most half.

For multiple blocks the same reasoning is usable conditionally on
each prior transcript, because the MCA theorem is uniform over the
resulting words. If a proved extraction composition permits a union
bound, allocate error to each block and add the other reduction errors.
Shared queries, commitment binding, Fiat--Shamir, grinding, and the
relation to a computation statement require their own reductions.
Nothing in (59.6) supplies these automatically.

### 59.3 An actual-field finite arithmetic certificate

**[P, arithmetic specialization of the paper theorem]** Take the
BLS12-381 scalar prime

```text
p=q=52435875175126190479447740508185965837690552500527637822603658699938581184513.
```

This is the scalar prime, not the curve's 381-bit base-field modulus;
see the primary [Zcash specification, §5.4.9.2](https://zips.z.cash/protocol/protocol.pdf)
and [Aiken scalar-field definition](https://aiken-lang.github.io/stdlib/v3.1.0/aiken/crypto/bls12_381/scalar.html).
In particular 2^254<p<2^255. For every multiple of 16 with
512<=n<=2^25, the characteristic condition holds and

```text
2^(128+51)*n^3 <=2^254 < q.
```

Thus (59.8) is a finite 128-bit certificate for the stated block,
at k=n/16 and A=ceil(6n/25). Since A/n<=1/4 for n>=512,
t=65 queries always suffice; t=63 suffices when n>=2600, as shown
below. This works for every evaluation set
in that field, for example the distinct elements 0,...,n-1; it also
applies unchanged to any available multiplicative evaluation domain.

One explicit point is

```text
n=1048576=2^20,      k=65536=2^16,
A=251659,           delta=796917/1048576,
mu=h=128,           e=15841,          B<=517.

M_bad <2^109,        epsilon_MCA <2^(-145),
L_2 <2^94,          L_2/q <2^(-160),
(A/n)^63 <2^(-129).
```

For the last inequality, n>=2600 gives
A/n<=6/25+1/n<=25/104=(1/4)*(25/26). By the binomial theorem,

```text
(26/25)^21 >=1+21/25+210/625 >2,
(A/n)^63 <=2^(-126)*(25/26)^63 <2^(-129).
```

Consequently epsilon_block <2^(-145)+2^(-160)+2^(-129)
<2^(-128). All inequalities come from the displayed symbolic
envelopes; no experiment, parameter search, or line enumeration is
being used. The deliberately rounded constants and query choices
are sufficient bounds, not optimized performance claims.

### 59.4 What is now established, and what remains open

**[P]** There is now an unconditional paper proof of a finite,
uniform beyond-Johnson MCA bound with explicit characteristic,
field-size, radius, and security dependencies. It covers every
adversarial line over the actual field in its stated regime. It is
accompanied by scalar/interleaved list bounds and an explicit proof
of soundness for the ideal-oracle block of §59.2.

**[D, scope]** This does not solve the Ethereum Proximity Prize.
The one-derivative interpolation comparison does not reach the
rate-1/2 target, and this low-rate safety point neither determines
an optimal delta* nor supplies matching attacks or a complete
deployed-STARK reduction. The earlier proposed 8193 frontier and
model-line/height arguments are not inputs. The older Ethereum
deployment estimates are not validated by this new theorem.

The next analytic task is to use (58.6) with higher-order tail sets
or sharper local rank bounds while retaining the two degree savings:
polynomial-coefficient interpolation and the removal of X-degree
from the finite-witness cover. The remaining prize obligation is a
finite certificate at its actual target parameters, followed by the
required optimality and protocol statements; an asymptotic claim
cannot replace it.

**Status.** §§56--59 are paper derivations, not Lean certificates.
Only this working note was continued. No experiments, commit, push,
or campaign-result banking were performed.

## 60. Record of 2026-10-31: tail shapes, higher order, and the local rank (2026-10-31)

### 60.1 The literature was already in the repository

**[D, correction of a reading]** The hidden-derivative mechanism of §53
is the one of Brakensiek--Chen--Putterman--Zhang--Zheng, reparametrized by
Jeronimo (arXiv 2609.05870, also ECCC TR26-169) and expounded by
Harsha--Kumar--Saptharishi (arXiv 2610.08610). The repository recorded
these per-line bounds on 2026-10-25 in
`notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md` §12.9. Jeronimo's
Theorem 1.2 gives, for fixed gap gamma, prime q>=n and n>=n_0(gamma),
at most n^C(gamma) bad parameters per line up to radius 1-rho-gamma,
with effective but unoptimized C(gamma). It does not certify the prize:
at n=2^20 and |F|<2^256 a certificate n^C/q<=2^(-128) needs C<=6.4,
while reaching the answer point (gamma about 2^(-7) at rate 1/2) needs
derivative order of order 1/gamma. What §§53--59 add is a finite
version with explicit constants.

### 60.2 The tail set should be a Wulff shape

**[D, leading order]** Write (56.2) at leading order in mu, with
S'=S/mu and Lambda'(l)={gamma: sum_j j*gamma_j<=l}:

```text
N/(n*mu^(d+2)) -> int_(S') (a-rho*|b|_1)_+^2/(2*rho) db,
C/mu^(d+2)     -> int_0^1 vol(S'+Lambda'(l)) (1-l)/(d+1) dl.        (60.1)
```

Expanding vol(S'+lW) in mixed volumes, the linear term is
d*V(S',...,S',W): an anisotropic surface energy of S' with support
function h_W(u)=max_j u_j/j. At fixed volume, Minkowski's mixed-volume
inequality makes it smallest for S' homothetic to W={sum_j j*b_j<=1}.
So the natural tail set is S'=c*W (the Wulff shape of the weights), and

```text
cost(c) = vol(W) int_0^1 (c+l)^d (1-l)/(d+1) dl,   vol(W)=1/(d!)^2.  (60.2)
```

For d=1 this is the interval of §56. For d=2 a box or simplex loses
about 0.008 in agreement against c*W.

### 60.3 Measured thresholds

**[M, leading order, Monte Carlo error about 1e-3; scratch script]**
These are the agreement thresholds a*=A/n with S'=c*W, optimized over c
(Johnson in brackets):

```text
 d   rho=1/16(.250) rho=1/8(.354) rho=1/4(.500) rho=1/3(.577) rho=1/2(.707)
 1     .2344          .3460         .5135         .6058         .7659
 2     .2231          .3368         .5123         .6110         .7851
 4     .2081          .3222         .5035         .6078         .7946
 8     .1911          .3034         .4869         .5945         .7900
16     .1743          .2833         .4659         .5745         .7744
24     .1651          .2717         .4525         .5610         .7617
```

The d=1 row reproduces (57.7). Rate 1/4 passes Johnson from d=5 and
rate 1/3 from d=16. Rate 1/2 is non-monotone: it worsens up to d about 4
and improves afterwards, but it is still above Johnson at d=24. Every
extra derivative multiplies the cover count by about F=1+2kL, which is
about 2^34 at n=2^20 and rate 1/2. So the field budget, not the
interpolation, caps d at the prize. The leading-order behaviour as d
goes to infinity is open.

### 60.4 The local constraint count C overcounts

**[M, exact ranks modulo 32749, d=1]** For the full local monomial set
{t^a Y_0^r Y_1^b : a<mu, r<mu, b<=h}, the true rank of the local map at
one agreement point is below C(mu,h) of (56.6):

```text
(mu,h):  (4,4)  (6,6)  (8,8)  (10,10) (12,12) (10,20) (10,0) (12,0)
C:        37    106    230     425     707     725    125    203
rank:     35     98    210     385     637     685     55     78
```

For h=mu the deficit is exactly 2*binom(mu/2+1,3), about mu^3/24, and
it stays at 40 for (10,20). At h=0 the rank is the Guruswami--Sudan
count mu(mu+1)/2. Treating the hidden jet as a contact (Legendrian) germ
gives no extra saving: the rank with Y_0=f(t), Y_1=f'(t) for random
polynomial jets equals the rank with (Y_1,V) independent. Replacing C by
the rank is a free constant-level improvement of §§56--59. A proof of
the deficit formula is owed.

## 61. Rotation is the derivative of the smooth domain (2026-10-31)

### 61.1 Frobenius realizes rotation

**[P]** Let n | q-1, let omega be a primitive n-th root of unity in
F_q, and choose c in F_q* with c^((q-1)/n)=omega. Then

```text
X^q = X*(X^n)^((q-1)/n) == omega*X        mod (X^n - c),
f(omega*X) == f(X)^q                      mod (X^n - c)          (61.1)
```

for every f in F_q[X]. For n a power of 2 with 4 | q-1, X^n-c is
irreducible exactly when c is a non-square, and then
F_q[X]/(X^n-c)=F_(q^n). Thus Reed--Solomon on mu_n is natively a folded
Reed--Solomon code: rotation of the domain is the Frobenius of the
residue field, as in the Guruswami--Rudra construction. The repository's
orbit law (bad sets are unions of cosets of subgroups of mu_n) is the
same symmetry seen on the error side.

The geometric picture changes from tangency to contact along orbits.
Hidden derivatives (§53) express agreement as contact of order d+1 at
one point in the tangent direction. On mu_n the natural derivative is
the Jackson derivative D_omega f=(f(omega X)-f(X))/((omega-1)X). Its jet
at x is the list of values f(x), f(omega x), f(omega^2 x), ..., on the
orbit. A received word agreeing on a run x, omega x, ..., omega^(s-1) x
has q-contact of order s at x, and that contact is visible: no hidden
variable is needed.

### 61.2 The kernel lemma for linear shift operators

**[P]** Let omega in F_q* have order M, and let A_1,...,A_s in F_q[X]
be not all zero. Define

```text
L f = sum_(j=1)^s A_j(X) f(omega^(j-1) X),
v   = min_j ord_X A_j,     a_j = coefficient of X^v in A_j,
B(T)= sum_(j=1)^s a_j T^(j-1)   (a nonzero polynomial, deg<=s-1).   (61.2)
```

For every g, the set {f : deg f<k, L f=g} is empty or an affine space of
dimension at most

```text
#{ 0<=l<k : B(omega^l)=0 }  <=  (s-1)*ceil(k/M).                     (61.3)
```

In particular it is at most s-1 when M>=k.

**Proof.** Write f=sum_l c_l X^l. The coefficient of X^(v+l) in L f is
B(omega^l)*c_l plus a linear form in c_0,...,c_(l-1). The system is
therefore triangular. Each c_l with B(omega^l) nonzero is determined by
the earlier ones, and only the c_l with B(omega^l)=0 are free. The
number of l<k with omega^l a root of B is at most (s-1) times the
number of l<k in one residue class modulo M. QED.

**Corollary [P].** If the A_j are constants (v=0), the kernel of L is
exactly the span of {X^l : l<k, B(omega^l)=0}. For M<k it is a sum of
mu_M-isotypic pieces X^r*F[X^M], one for each residue r mod M with
B(omega^r)=0.

### 61.3 What the lemma says about Conjectures A and B

**[D, dictionary]**

* **Structure (A).** Large solution spaces occur only for rotations of
  small order M<k. Their free parameters are indexed by characters r of
  mu_M killed by B. Polynomials fixed by a subgroup up to a character
  are exactly the divisor families of "structure = symmetry". Here they
  are the degenerate kernels of a linear q-difference operator.
* **Accidents (B).** With a challenge, B=B_z depends on z through the
  interpolant. The dimension jumps at z only when B_z(omega^l)=0 for a
  further l. Each such l is a polynomial in z of degree at most e, so
  at every prime it has at most e roots unless it vanishes identically
  modulo the prime. Identical vanishing modulo p while nonzero in
  characteristic 0 means its content lies in the prime. That is the
  "classes through the prime" of round note §225 and the content shell
  of §208.

## 62. Linear shift covers count with n-exponent one (2026-10-31)

### 62.1 Interpolation with runs

**[P]** Fix the domain mu_n in F_q, a rotation omega of order at least
k, words u,v and y_x(Z)=u_x+Z*v_x. For s>=1 and D>=0, consider

```text
Q(Z,X,U_1..U_s) = A_0(Z,X) + sum_(j=1)^s A_j(Z,X)*U_j,
deg_X A_0 <= D+k-1,    deg_X A_j <= D,
Q(Z, x, y_x, y_(omega x), ..., y_(omega^(s-1) x)) = 0   for all x in mu_n.   (62.1)
```

There are N=(s+1)D+k+s unknown coefficients and n conditions, each of
Z-degree at most 1 in the unknowns. If N-n>=sigma*n, then seeking each
coefficient as a polynomial in Z of degree at most e works whenever

```text
(N-n)*(e+1) > n,    e.g.  e = ceil(1/sigma).                          (62.2)
```

Divide by the content to make the vector primitive. Not all of
A_1,...,A_s vanish: otherwise A_0 would vanish on n points with
deg_X A_0<n.

For a challenge z and f of degree below k, call x a run start if
x, omega x, ..., omega^(s-1) x all lie in the agreement set S of f with
y(z), and let r_s(S) be the number of run starts. Then
R(X)=Q(z,X,f(X),f(omega X),...,f(omega^(s-1) X)) has degree at most
D+k-1 and vanishes at every run start, so

```text
r_s(S) >= D+k   implies   sum_j A_j(z,X) f(omega^(j-1) X) = -A_0(z,X).   (62.3)
```

At any z where all of A_1,...,A_s vanish, A_0(z,.) is nonzero by
primitivity and (62.3) has no solution. Otherwise §61.2 applies at z.
So, for every z, the covered witnesses lie in an affine space W_z of
dimension at most s-1. No characteristic condition enters.

### 62.2 The count

**[P, paper proof; harness owed]** Call z bad and covered if some f with
r_s(S)>=D+k has a noncoherent exact agreement support S with |S|>=A>k.
Put r=s-1 and R=n/(A-k+1). Then

```text
#{bad covered z} <= k*e + n*R^r*[ (k*e+1)/(A-k) + 1 ].               (62.4)
```

With k=rho*n and A-k about gamma*n, this is O_(rho,gamma,e,s)(n): the
n-exponent is one, and all gap dependence sits in R^r, about gamma^(-r).
The bound holds at every prime: only n | q-1 and ord(omega)>=k are used.

**Proof.** Write (62.3) as a linear system M(z)c=b(z) in the coefficient
vector c of f, with entries of Z-degree at most e.

1. *Generic rank.* Let k-r_0 be its generic rank, and fix one nonzero
   (k-r_0)-minor. Its roots form a set E_0 of at most k*e challenges.
   Count E_0 as bad. For z outside E_0, the chosen k-r_0 rows cut out
   W_z (or W_z is empty), and dim W_z=r_0<=r.
2. *Chains.* Fix a bad covered z outside E_0 with witness f and support
   S. Any k of the hyperplanes H_x={c : sum_j c_j x^j=y_x(z)} have
   independent normals (Vandermonde), so at most k-1 of them contain a
   given positive-dimensional affine subspace. Because f is isolated in
   the intersection of the H_x over x in S, we can choose x_1,...,x_(r_0)
   in S, at least A-k+1 choices at each step, each cutting the dimension
   by one. That gives at least (A-k+1)^(r_0) ordered proper chains.
3. *Incidence polynomials.* For a chain ch, f is the Cramer solution of
   the fixed rows plus the chain rows, whose determinant Delta_ch(z) is
   nonzero at z. For x' in mu_n, the incidence f in H_(x') is the
   vanishing of a (k+1)x(k+1) determinant P_(ch,x')(z) of degree at most
   (k-r_0)e+r_0+1<=k*e+1. Let T_ch be the set of x' with P identically
   zero; it contains the chain.
4. *Noncoherent chains (|T_ch|<=k).* S minus T_ch has at least A-k
   elements, and each gives a root of a nonzero P. The number of
   (chain, x', root) triples is at most n^(r_0+1)(k*e+1).
5. *Coherent chains (|T_ch|>=k+1).* Then f(z)=g+z*h identically, since
   k+1 independent incidences, affine in z, hold identically. (g,h)
   explains T_ch jointly, so badness needs some x' in S minus T_ch, and
   each such x' gives P=Delta_ch*(a polynomial of degree at most 1) with
   at most one root where Delta_ch is nonzero. The number of these
   triples is at most n^(r_0+1).
6. *Double counting.* Each bad covered z contributes at least
   (A-k+1)^(r_0) chains, each worth at least A-k triples (noncoherent)
   or at least 1 triple (coherent). Dividing gives (62.4), using
   r_0<=r. QED.

Identical vanishing of P modulo the prime only enlarges T_ch, which
steps 4 and 5 already handle. In the run-rich regime no
Conjecture-B-type input is needed: accidents at a large prime are
absorbed pointwise.

### 62.3 The arc criterion

**[P]** If S has b maximal arcs along the omega-cycle (S not all of
mu_n), then r_s(S)>=|S|-b(s-1). With a=|S|/n=rho+gamma and beta=b/n, the
condition r_s>=D+k of (62.3) holds when

```text
gamma - beta*(s-1) > (1+sigma-rho)/(s+1) + O(1/n).                   (62.5)
```

Optimizing over s (s+1 about 2(1-rho)/gamma) shows that witnesses with

```text
beta < gamma^2/(4*(1-rho))   (approximately)                          (62.6)
```

are covered by a linear cover. At s=1 the cover is unique decoding; as
s grows with beta=0 the threshold tends to capacity.

### 62.4 Prize scale

**[D, arithmetic of (62.2)--(62.5); scratch computation, harness
owed]** Take n=2^20, log2 q=255 and 128 bits, require (62.4)<=q*2^(-128),
and optimize s and sigma. The largest certified radius for covered
witnesses is:

```text
           beta=0                 beta=2^-12        beta=2^-9       Johnson  capacity
rho=1/2    0.4746 (s=19)          0.4708            0.4414          0.2929   0.5
rho=1/4    0.7152 (s=21)          0.7110            0.6773          0.5000   0.75
rho=1/8    0.8363 (s=22)          0.8319            0.7962          0.6464   0.875
rho=1/16   0.8967 (s=22)          0.8927            0.8558          0.7500   0.9375
```

At rate 1/2 this is within 0.018 of the answer point 0.49219, but only
for witnesses whose agreement set has few arcs along the chosen
rotation. Covering all witnesses is the open problem, and the next
section explains why the known attacks are never covered.

## 63. Folds do not lower the order; rotations do (2026-10-31)

### 63.1 The fold commutes with rotation

**[P]** Let phi(x)=x^2 map mu_n onto mu_(n/2). Then
phi(omega x)=omega^2*phi(x), and ord(omega^2)=n/2. In exponents
(x=zeta^j), rotation by zeta^t is translation by t, and phi is
reduction mod n/2. For a pair-closed set S=phi^(-1)(S_bar) and t a unit
mod n:

```text
|S| = 2|S_bar|,   b_t(S) = 2*b_t(S_bar),   r_s(S) = 2*r_s(S_bar).       (63.1)
```

The quotient line has dimension k/2 on n/2 points (round note §187).
So (a, rho, beta, r_s/n) are all invariant under pull-back and quotient
of closed sets. The same holds for polyphase quotients by any mu_M.

### 63.2 Folding an open set loses agreement and keeps the boundary

**[P]** For a general S, the fold keeps only full pairs: P=S cap (S+n/2),
with image P_bar. Then

```text
|P_bar| = (|S| - #singles)/2,     b(P_bar) = b(P)/2 <= b(S),
a(P_bar) = a - #singles/n,         beta(P_bar) <= 2*beta(S).          (63.2)
```

### 63.3 Answer to the bridge question

**[P for the linear cover; P for the hidden-derivative leading
comparison]** Both interpolation thresholds depend only on (a, rho) for
hidden derivatives, or on (a, rho, beta) for shift covers. By (63.1)
these are invariant under folds of closed sets. By (63.2) they get no
better under folds of open sets: a does not increase and beta does not
decrease. **A fold step never lowers the needed derivative or shift
order.** It lowers only n, and only for the closed part:

```text
Bad_n(l) = Bad_n^closed(l) cup Bad_n^open(l),
Bad_n^closed(l) -> Bad_(n/2)(fold l)        (polyphase reduction, §187),
N(n) <= N(n/2) + N_open(n) <= sum_j N_open(n/2^j)     [D, fibre one assumed]. (63.3)
```

What lowers the order is the choice of rotation. Arcs of S along
translation by t are arcs of t^(-1)*S along translation by 1, so the
relevant boundary is

```text
beta*(S) = min over units t of  b_1(t^(-1) S)/n,                      (63.4)
```

the least boundary over the Galois dilates of S. The fold tower moves in
the dilation-by-2 direction of the affine group of Z/n. Rotation moves
in the translation direction. Only the translation direction carries
q-contact.

### 63.4 Conductor separates the two regimes

**[P]** If S is pulled back from conductor N, that is S=pi^(-1)(S_bar)
with S_bar in Z/N, a proper nonempty subset, then the translation cycle
by a unit t visits the residues mod N in the order of the N-cycle,
repeated n/N times. So

```text
beta_t(S) = b_t(S_bar)/N >= 1/N        for every unit t.               (63.5)
```

With (62.6), a linear cover reaches only witnesses whose pulled-back
conductor exceeds about 4(1-rho)/gamma^2, which is 2^15 at the rate-1/2
answer point (gamma about 2^(-7)). The repository's attack families come
from conductor 256 and have beta at least 2^(-8). They are never
covered, consistent with their being attacks.

## 64. Synthesis: two directions in the affine group (2026-10-31)

### 64.1 The dictionary

**[D]** The affine group of Z/n acts on exponents, and both mechanisms
live in it:

```text
direction             group element                 role
translation, order M  rotation by mu_M (M small)    subgroup families (A); degenerate kernels (61.3)
translation, unit t   rotation of order n           q-contact; linear covers; n-exponent one (62.4)
dilation by 2         Graeffe fold (non-invertible) the tower; preserves (a, rho, beta) (63.1)
dilation by unit u    Galois conjugation            chooses the rotation, beta* (63.4)
reflection j -> -j    dihedral families             reflection strata (Lane G G28/G29)
```

Witnesses are thereby sorted by conductor and boundary:

* **Low conductor (pull-backs from N<=2^15 at the answer point):** the
  repository's horizon census and its structured families. The user
  states that the sporadics are fully explained at the horizon.
* **High conductor, low boundary (62.6):** linear shift covers, with
  n-exponent one and no input on the prime.
* **High conductor, high boundary:** neither. Here hidden derivatives
  apply, but only far from the threshold (§60.3).

### 64.2 The induction this suggests

**[C, programme]** Combine (63.3) with the sorting above. At each level
of the tower, split the open bad witnesses into run-rich ones (counted
by (62.4) at that level) and run-poor ones. Pair-closed witnesses
descend. A proof of the safety half along these lines would need:

```text
(H) at the answer point, every bad witness of conductor >= 2^15
    either has beta* < gamma^2/(4(1-rho)) or is pair-closed at some
    level of the tower.
```

(H) is a statement about boundaries of agreement sets, and it can be
tested exactly at small conductor: compute beta* of every bad support in
the existing censuses (conductor 32 and 64) and compare with (62.6) at
the matching gamma. If it fails, the high-boundary witnesses form the
residual problem, and hybrid interpolants (shift slots at run starts,
hidden-derivative slots elsewhere) are the next tool. Their
leading-order comparison as a function of run density has not been
derived.

### 64.3 Owed checks

1. A harness for §62: brute-force n=16, q=17 lines against (62.4), and
   check the kernel lemma (61.3).
2. A proof of the rank deficit of §60.4, with (56.6) replaced by the
   rank in §59.
3. The beta* census of §64.2.
4. Nonlinear shift interpolants (with multiplicities) need the Frobenius
   relation (61.1) to bound roots. That gives a degree of order q^(s-1)
   in F_(q^n), which is useless for counting. Linear covers are the
   counting tool.

**Status.** §§60--64 are paper derivations plus scratch computations.
Lemma 61.1, Lemma 61.2, the theorem (62.4) and Lemmas 63.1--63.2 have
proofs above, with harnesses owed. (H) is a conjecture. Nothing is
banked in the round note, and the prize is not proved.

## 65. Regularity, energy, and where the volume argument stops (2026-10-31)

### 65.1 Three kinds of support

**[D]** Sort agreement (equivalently error) supports by arithmetic
regularity in the exponent group Z/n:

```text
subgroup-periodic   Bohr set at a subgroup frequency (cosets of mu_M)   census, attacks, Conjecture A
long-progression    Bohr set along a unit step (few arcs, §63.4)        linear shift covers, §62
uniform             no large nontrivial Fourier coefficient            neither; this is where B lives
```

In classical terms: Archimedes for the subgroup class (exhaustion down
the fold tower), Dirichlet and Euclid for the progression class (best
rotation by continued fractions; three-gap theorem), and Kronecker and
Weyl for the uniform class.

### 65.2 No linear shift cover reaches uniform supports

**[P, sketch]** A linear shift interpolant with an arbitrary pattern
Sigma (|Sigma|=s, shifts of order at least k) needs at least
D+k=((1+sigma)n+sk)/(s+1) pattern starts x with x*Sigma in S; the proof
of (62.3) does not depend on the pattern. If S has density a and every
nontrivial Fourier coefficient is o(n), the number of pattern starts is
(a^s+o(1))n for every fixed Sigma, by the standard counting lemma. So a
cover needs a^s>(1+s*rho)/(s+1). At s=2 this is a^2>(1+2*rho)/3, which
at rate 1/2 means a>0.816, worse than Johnson (0.707). Larger s is
worse. Uniform supports are outside every shift cover. This is a no-go
for the mechanism, not for the prize.

### 65.3 Intersecting interpolants removes R^r from the count

**[P]** Let K be the space of interpolants of (62.1). Every covered
witness at z lies in the intersection of W_z(Q) over Q in K. If that
intersection has generic dimension 0, then the argument of §62.2 runs
with r_0=0 and no chains:

```text
#{bad covered z} <= k*e + n*(k*e+1)/(A-k) + n.                        (65.1)
```

At n=2^20, rate 1/2, A-k=2^13 and e about 2^7, this is about 2^33.
Positive generic dimension requires B_Z(omega^l) to vanish identically
for some l and for every Q in K. That is a degeneracy of the line, and
it should be tied to Conjecture A; this is not proved. The reach is
unchanged: the interpolation bound (62.6), beta<gamma^2/(4(1-rho)), was
already the binding limit, not the count.

### 65.4 Census: the conductor-32 zero set by regularity

**[T, exact on the complete set; scratch scripts reg32.py and freq.py]**
These are the 723 280 zeros of e_7 on 14-subsets of mu_32 (round note
§220, data `notes/o026_scripts/middle32_20261021/zeros_e7_n32_t14.npz`),
with the §220 classes and the class-(c) mechanism labels. The control is
200 000 random 14-subsets.

*Boundary.* Minimal arcs over the 16 unit rotations: zeros have b* with
mode 8 (6--9 for 89 %); random sets have mode 6. Bad sets do not have low
boundary. This is expected, since (62.6) admits nothing at n=32. So the
progression class plays no role at the horizon.

*Fourier energy by 2-adic valuation of the frequency.* Mean |T^(m)|^2;
Parseval fixes the nontrivial total at 252, about 8.13 per frequency:

```text
class        v2=0    v2=1    v2=2  | v2=3    v2=4      count
random       8.13    8.12    8.14  |  8.14    8.14
all zeros    4.93    6.03    6.56  | 32.39   33.94    723 280
a anti       0.00   16.80   16.80  | 16.80   16.80     11 440
a refl       7.25    8.51    8.54  |  8.54   16.70     79 520
b pad        4.60    4.93    5.44  | 39.00   39.12    553 984
b lift       4.00   10.59   13.35  | 17.08   15.69     28 032
c free       5.56   10.78    9.11  |  8.89   22.67      9 216
c mirror     6.66    8.18   10.14  | 10.56   18.33     30 592
c sporadic   6.66   10.51    8.88  |  6.05   13.76     10 496
```

The window e_7 sees, through the Newton identities, exactly the power
sums p_m with m<=7 and their Galois conjugates: the frequencies with
v2<=2. The structured zeros (padding, the largest class) move energy out
of these visible frequencies into the invisible ones (8, 16, 24). The
sporadic zeros do not: their visible energy is at the random level.

### 65.5 The Pythagorean identity behind it

**[P]** Let H be a subgroup of Z/N of order h, with annihilator H^perp.
For T in Z/N let n_c=|T cap c| for the cosets c of H. Projecting 1_T
onto H-periodic functions and applying Parseval gives

```text
sum over m in H^perp     of |T^(m)|^2 = (N/h) * sum_c n_c^2,
sum over m not in H^perp of |T^(m)|^2 = (N/h) * sum_c n_c (h - n_c).    (65.2)
```

So the energy visible outside H^perp is a sum of local Pythagorean
defects, one per coset. It vanishes exactly when every coset is full or
empty, and it is small exactly when few cosets are partially occupied.
For e_7 on mu_32, H^perp={0,8,16,24}, H=4Z/32 (cosets of mu_8), and the
visible energy is 4*sum_c n_c(8-n_c) over four residue classes mod 4.

**[P]** If T is a union of mu_(2^a)-cosets with 2^a>j, then
prod over x in T of (1+x*w) is a polynomial in w^(2^a), so e_j(T)=0. That
is the zero-energy extreme of (65.2). The padding class is its
perturbation: a full/empty pattern on most cosets, plus a few partial
cosets whose pairs' squares form a core that kills the window.

### 65.6 What a volume proof would be, and where it stops

**[D]** Geometrically: 1_T lies on the Parseval sphere of radius
sqrt(|T|(N-|T|)). The window splits the frequencies into a visible and
an invisible orthogonal subspace, and (65.2) identifies the invisible
part with coset occupancy. Zeros come in two kinds:

1. **Energy-displaced zeros.** The visible component is short. Their
   number is at most the number of sets with few partially occupied
   cosets: an elementary count (choose the full/empty pattern, then the
   partial cosets), and an honest volume of a spherical cap of the
   occupancy simplex. This is the structured half, proved in closed form
   by occupancy counting. It reproduces the families: when all
   cosets are full or empty, the count is the binomial coefficient of
   full cosets, as in the clique layer.
2. **Arithmetic zeros.** The visible component has generic length, yet
   the window vanishes exactly. Volume heuristics (local central limit
   theorem for the visible moments) predict their number on average.
   §186 already found that random-wave statistics overestimate them by a
   factor of at least 7 at conductor 32. In characteristic 0 these are
   the sporadics, which the user reports fully explained at the horizon.
   Modulo the prize prime they are the accidents of Conjecture B.

A volume argument bounds kind 1 pointwise and kind 2 only on average.
Pointwise control of kind 2 at one prime is Conjecture B restricted to
uniform supports, which is strictly smaller than B but still beyond the
no-go triangle of STATE (exponential sums, rigidity, heights). The
geometric content of this section is that the boundary between the two
kinds is a Pythagorean identity, so the structured half closes by
elementary occupancy counting and the arithmetic half is isolated
exactly.

### 65.7 Next

1. Bank (65.2) and the occupancy count of kind 1 as an inequality,
   counting T with sum_c n_c(h-n_c)<=tau for the subgroup H blind to a
   given window (any conductor, any window, in particular the Hankel
   windows of the prize lines). Check it against the §220 classes (a),
   (b).
2. Run the §65.4 profile on conductor 64 samples, to see whether the
   sporadics stay at random visible energy as N grows.
3. For kind 2 modulo p: the visible moment vector of a uniform set is
   near-Gaussian, and the window is a fixed polynomial in it. A
   pointwise statement would be a minor-arc estimate for that
   polynomial at one prime. That is the circle-method form of B, and it
   is the open problem.

**Status.** §65.2, (65.1) given its hypothesis, (65.2) and the
coset-zero lemma are proved. §65.4 is an exact census with scratch
scripts (harness owed). §65.6 is a reading. The prize is not proved.

## 66. The classical picture: MCA counts rulings of a rational normal scroll (2026-10-31)

### 66.1 The shortened dual

**[P, standard]** Let C=RS_k on D (|D|=n) with dual pairing <g,w>=sum_x lambda_x g(x) w(x), so that
C^perp={g : deg g<n-k} (GRS duality). For E subset of D with |E|=e=n-A, a word w agrees with some
codeword off E exactly when

```text
L_i^E(w) := < X^i * Lambda_E , w > = 0     for i = 0, ..., a-1,      a := A-k (the rung),   (66.1)
```

with Lambda_E=prod over x in E of (X-x). The dual codewords vanishing on E are exactly Lambda_E*g
with deg g<a.

### 66.2 Bad challenges are rulings

**[P]** Fix a line u+z*v. For a locator Lambda put

```text
M(Lambda) = [ L_i(u)  L_i(v) ]_(i<a)  in  F^(a x 2),      L_i(w) = <X^i Lambda, w>,          (66.2)
```

which is linear in the coefficients of Lambda. By (66.1), E is a bad support for z exactly when
M(Lambda_E)*(1,z)^T=0. Hence:

* **M(Lambda_E)=0** means both u and v agree with codewords off E: the support is jointly explained
  (coherent).
* **rank M(Lambda_E)=1** with kernel (1,z) gives exactly one challenge z(E). This is the noncoherent
  case counted by MCA.
* **rank 2** means E is never bad.

In the projective space of locators of degree e, the locus {rank M<=1} is the 2x2-minor variety of a
2xa matrix of linear forms. When it has the expected codimension a-1 it is a rational normal scroll
of degree a (Eagon--Northcott). Its rulings are the linear spaces

```text
R_z = { Lambda : M(Lambda)*(1,z)^T = 0 }        (codimension a),                             (66.3)
```

any two of which meet in the vertex V={M=0} (codimension 2a), the coherent locus. Let
Sigma_e(D)={Lambda_E : |E|=e} be the split set (Vieta image of the e-subsets of the domain). Then

```text
q * eps_mca(line) = #{ z : the ruling R_z meets Sigma_e(D) outside the vertex V }.          (66.4)
```

**The prize is the statement that, at rung a*=8193, no line's scroll has more than q*2^(-128)
rulings meeting the split set off the vertex.** Everything else is bookkeeping.

### 66.3 The known results in this picture

**[D, each item checked against the cited sections]**

* **The REM frontier.** The scroll has codimension a-1 and each ruling codimension a. If split points
  were in general position, about C(n,e)/q^(a-1) of them would lie on the scroll, on
  min(q, C(n,e)/q^(a-1)) rulings. The budget q*2^(-128) is crossed at
  a about log2 C(n,e)/log2 q + 1, which for e about n/2 is the REM rung (about 4115 at the prize,
  route-B note). The answer point 8193 lies one bracket above, where the structured families live
  (ratio about 2, as in the crystal frontier).
* **Structured families are sub-scrolls.** Locators of mu_M-coset unions are polynomials in X^M, a
  linear subspace. The scroll meets it in the scroll of the quotient line at level n/M: this is the
  polyphase reduction (§187) and pull-back monotonicity, read as linear sections. Coset-union split
  points are therefore not in general position: they fill whole sub-scrolls, and that is the
  attack.
* **Linear shift covers (§62)** bound the split points whose E has long runs along a rotation: on
  those, the locator equations reduce to a degree-1 cover, so few rulings are hit.
* **The energy identity (65.2)** says which linear sections are blind to which windows: the
  invisible frequencies are those of the subgroups whose sub-scrolls the window cannot see.

### 66.4 What a classical proof would have to be

**[D]** A classical geometric proof of the safety half is a Bezout-type theorem for split points:

```text
(SB) For every line, the split points of Sigma_e(D) on its scroll, off the vertex, meet at most
     q*2^(-128) rulings, beyond those accounted for by the sub-scrolls of subgroups
     (the families) at rung a*.
```

Three classical tools stop short of (SB), each for a precise reason:

1. **Bezout and dimension counting** (degree a, codimension a-1) bound the points of a variety, not
   of a finite grid image on it. The grid form (points of D^e on a variety of dimension r and degree
   delta number at most delta*n^r) gives a saving of n^(-(a-1)) where (SB) needs q^(-(a-1)). With
   n=2^20 and q=2^255, that misses by 235*(a-1) bits.
2. **Interpolation covers** (hidden derivatives, shifts) reach only supports with exploitable
   structure (§§60--65). The uniform supports are outside them (§65.2).
3. **Averaging over primes** proves (SB) for almost every prime (round note §183), never at the
   given one.

The factor q^(-(a-1)) in (SB) is arithmetic: whether a split point lies on a ruling is a congruence
modulo the prize prime. A proof by incidence, dimension and degree alone is valid uniformly for all
primes of the same size, so it would prove (SB) at every such prime at once. Classical geometry can
deliver that only if (SB) holds at the worst prime of the size, which nobody has established. This is
the precise sense in which the remaining step is Conjecture B, restricted (§65) to uniform supports.

### 66.5 The classical result that does hold

**[P]** Combining 66.2 with §62 and §65:

1. Coherence is the vertex of the scroll, so joint explanation is a linear condition (classical: a
   point on every ruling).
2. Structured families are the split points of subgroup sub-scrolls, counted exactly by the quotient
   (pull-back monotonicity).
3. Split points whose supports are long-run sets along some unit rotation meet at most
   k*e+n*R^r*[(k*e+1)/(A-k)+1] rulings (62.4), and at most k*e+n*(k*e+1)/(A-k)+n under the
   generic-point hypothesis of §65.3.

The open piece is the split points of uniform supports, the step (SB) above.

**Status.** 66.1--66.2 are classical and proved; 66.3 is a reading consistent with the route-B note
and round note §187; 66.4 states the remaining step and why incidence geometry alone does not reach
it. The prize is not proved.

## 67. The rate-1/2 Lagrangian structure gives no pairing of bad challenges (2026-10-31)

**[P]** On mu_n with the twisted form <a,b>=sum_x x*a_x*b_x, the code RS_(n/2)(mu_n) is totally
isotropic (x*f*g has exponents 1 to n-1, which sum to zero over mu_n). So it is Lagrangian. The
high-frequency complement H=span{X^(n/2),...,X^(n-1)} is isotropic as well, so F^n = C (+) H is a
hyperbolic splitting. Since x^(n/2)=+-1 on mu_n, H is the sign twist of C.

**[P, why it cannot pair challenges]** An MCA instance is a line modulo C x C: adding codewords to u
or v leaves the bad challenges unchanged. The form does not descend to F^n/C, because
<w+c,w'>=<w,w'>+<c,w'>. It induces only the perfect pairing C x F^n/C -> F, under which the syndrome
space is C^*. That identification holds at every rate (GRS duality), so the Lagrangian property adds
no quadric on the space where the line lives. The polar involution of the line, z -> z' with
<u+zv,u+z'v>=0, therefore depends on the chosen representatives. With representatives in H it is
undefined, since q vanishes identically there. Intrinsically, a line is a pencil of hyperplanes
K_z in C, and z is bad exactly when some shortened subcode C_E=Lambda_E*P_(<a) lies in K_z but not in
the axis. This is the dual form of (66.4), and it has no distinguished involution.

**[T, brute force; scratch script lagr_pairing_p97.py]** At p=97, n=8, k=4, A=5, over 80 random
lines:

* the bad-challenge set is invariant under adding random codewords to u and v (asserted);
* the polar involution changes with the representative on 80 of 80 lines;
* the polar partner of a bad challenge is bad in 1613 of 3498 cases (0.461), against a bad density of
  0.455 and 0.455 under a random involution.

At p=17 the bad set is nearly all of F_17, so that run is uninformative.

**[X]** The suggestion (in conversation, 2026-10-31) that self-polarity of the scroll pairs rulings
z <-> z' is withdrawn: no such intrinsic involution exists, and the measured closure is the random
baseline. **Do not repeat:** quadric or polar constructions on the line itself; any symmetry must be
invariant modulo C x C, that is, an automorphism of the pencil-and-subcodes configuration (rotations,
dilations, reflections), which are already used. The prize is not proved.

## 68. Worst-prime test at conductor 16 (2026-10-31)

**Question.** A proof using only incidence, degree and volume holds at every prime of the same size
at once. Its target statement (SB) of §66.4 therefore has to be prime-uniform: no admissible prime
can have many more accidents than a typical one. This section tests that directly at the smallest
conductor where every set can be enumerated.

**Setup [T, scratch script worstprime/wp.py, results wp_16h.json and wp_16q.json].**

* N=16, rung 2, with rate 1/2 (k=8, A=10) and rate 1/4 (k=4, A=6), and all 8008 error sets each.
* Lines with a characteristic-0 lift: eight monomial pairs and two two-term lines per rate. Two
  degenerate rate-1/2 lines with u=0 are excluded.
* Characteristic-0 badness and challenge identity are decided modulo six or seven 31-bit primes
  congruent to 1 mod 16, whose product exceeds the norm bound 2(A*2^e)^2 raised to the power phi(16)
  on every 2x2 and cross minor. So those decisions are rigorous.
* Test primes: every p congruent to 1 mod 16 below 2^10, then 60 sampled primes per octave up to
  2^20, for 542 primes in all.
* An accident is a set that is bad modulo p but not in characteristic 0. It is compared with the
  random model (sets not bad in characteristic 0)/p.

**Results [T].**

1. **Accidents are not more frequent than random.** Summed over the 542 primes, accidental sets
   number 0.09 to 0.69 times the random-model expectation, line by line (for example 864 against
   1244 for the worst line, rate 1/4, U=X^7, V=X^13).
2. **They come in whole orbits.** For the monomial lines every accidental count is a multiple of 16 (§69.1; the two-term line at p=17 is an exception, [X] in §69.1): one norm divisible by
   the prime makes an entire rotation orbit of error sets bad at once, as in the "classes through
   the prime" of round note §225. Measured per set, the worst single prime is 27.5 to 33 times the
   random rate (p=13649 and p=16529, each carrying one orbit of 16 sets). Measured per orbit it is
   about 2 times, within Poisson fluctuation over about 500 orbits.
3. **They stop early.** The last prime with any accident is 13649 (rate 1/2) and 16529 (rate 1/4),
   about 2*8008. That is what the random model predicts, and it is far below the height bound
   (about 2^157 to 2^210), which therefore overestimates the bad primes enormously.
4. **Monomial lines with no characteristic-0 bad sets** (U=X^8, V=X^9 and others) have no
   accidents at any tested prime.

**Reading [D].** At conductor 16 the worst prime behaves like a typical prime, up to orbit
granularity and Poisson fluctuation. There is no conspiracy prime, and the accidents look like a
random process on Galois/rotation orbits. This is evidence for prime-uniformity, the necessary
condition for a classical proof, and against the possibility that the problem hides isolated bad
primes. It suggests the uniform target

```text
(SB-orb) at every admissible prime, the accidental bad orbits of a liftable line are at most
         C * (random expectation per orbit) + O(log #primes),
```

which at the prize gives at most about orbit size times O(1) extra challenges (orbit size at most
about n*phi(n), about 2^39, far below 2^128).

**Limits [D].** The test lives in the regime p ≳ #sets, where accidents die out by counting alone.
At the prize, p is far below the number of configurations, which only the low octaves here (p below
8008) imitate. There the ratio is at most about 1.2 per prime. Only lines with characteristic-0 lifts
are tested, and above 2^10 the primes are sampled rather than enumerated. The next test is
conductor 32 (rate 1/8, rung 2, 906 192 sets), which needs a streaming version of the script.

**Status.** (SB-orb) is a conjecture supported at conductor 16; it is Conjecture B in a uniform,
orbit-quantized form. The prize is not proved.

## 69. What can be proved about (SB-orb), and what cannot (2026-10-31)

Notation of §68: for a line (u,v) with entries in Z[zeta_N], a rung-2 error set E (agreement set S,
|S|=A), and

```text
L_i(w)(E) = sum_(x in S) x^i w(x) / prod_(m in S\x)(x-m),
alpha_E   = L_0(u) L_1(v) - L_1(u) L_0(v).                                       (69.0)
```

N^2*alpha_E is an algebraic integer, since it equals the Lambda-form minor up to a power of zeta. E is
accidental at a prime frak p (above p, p not dividing N) exactly when alpha_E is nonzero and lies in
frak p.

### 69.1 Orbit lemma

**[P]** Let u=X^(c_1) and v=X^(c_2) (a monomial line), and E'=zeta^t*E. Substituting x'=zeta^t*x,

```text
L_i(w)(E') = zeta^(t(i+c-A+1)) * L_i(w)(E)     for w = X^c,
alpha_(E') = zeta^(t(1+c_1+c_2-2A+2)) * alpha_E,
z(E')      = zeta^(t(c_1-c_2)) * z(E).                                          (69.1)
```

So alpha generates the same ideal on a whole rotation orbit, and an accident at frak p always takes
the entire orbit (16 sets at N=16 for free orbits). **[X] correction to §68 item 2:** "every
accidental count is a multiple of 16" holds for the monomial lines, as this lemma proves. It fails
for the two-term rate-1/2 line at p=17 (232 sets), where the line is not rotation-homogeneous.

### 69.2 Galois transport

**[P]** For a unit u mod N, sigma_u(zeta)=zeta^u sends the monomial line (X^(c_1),X^(c_2)) to
(X^(u c_1),X^(u c_2)) and E to u*E, and

```text
alpha_(uE)(line^u) = sigma_u( alpha_E(line) ).                                  (69.2)
```

### 69.3 The only pointwise bound: the product formula over a Galois-closed family

**[P]** Let F be the Galois orbit of a monomial line, of size at most phi(N), and let frak p be one
prime of degree 1 above p. Then

```text
sum over l in F of #{E : alpha_E(l) in frak p}
   = sum over E of #{u : alpha_E(line) in sigma_u^(-1)(frak p)}
  <= sum over E of v_p(N(N^2 alpha_E)) <= #sets * phi(N) * log H / log p,      (69.3)
```

where H bounds every archimedean conjugate of N^2*alpha_E. This is the conjugacy lever (round note
framework §385) for this family. It is deterministic at the one given prime, but it saves only a
factor log H/log p, not the factor 1/p of the random model. At N=16, log2 H is about 26 to 29, so it
is vacuous below p of about 2^29, and it certifies the absence of accidents only once p exceeds the norm,
at the floor.

### 69.4 The floor

**[P]** If p > max over E of |N(N^2 alpha_E)|, there are no accidents at any prime above p. At N=16
this is about 2^157 to 2^210, while §68 measures the last accident at about 2^14.

### 69.5 Why (SB-orb) is not proved here

**[D]** (SB-orb) asks, for each single frak p, that

```text
#{E : alpha_E in frak p, alpha_E != 0} <= C * #{E} / p + O(orbit size * log #primes).   (69.5)
```

That is an equidistribution statement for the values alpha_E modulo one prime, at the residue 0.
The tools available are:

* the product formula (69.3), which saves log H/log p, not 1/p;
* the floor (69.4), which needs p > H^phi;
* averaging over primes (round note §183), which is not pointwise;
* character sums over the e-subsets, which cap at the square root of the number of sets (§219).

None of them yields (69.5). Proving (69.5) for liftable lines is Conjecture B in orbit form, and the
conductor-16 data is evidence, not proof. The gap is the same as in §66.4: a factor 1/p per prime has
to come from arithmetic of the residues, and nothing geometric supplies it.

**Status.** 69.1 to 69.4 are proved. (SB-orb) remains a conjecture. The prize is not proved.

## 70. The general pencil as a polygon-rooted series approximation (2026-10-31)

**Scope [D].** Working derivation, not a banked prize result. Everything below is for arbitrary
words u,v and arbitrary supports; no monomial or symmetry assumption. The place is the split,
unramified prime: n=2^m divides p-1, D=mu_n in F_p, k+A-k=A=k+a, e=n-A.
No archimedean positivity or ramified valuation is used.

### 70.1 Exact series equivalence

**[P]** Define m_j(w)=n^(-1) sum_(x in D) x^(j+1)w(x) and
F_w(t)=sum_(j>=0) m_j(w)t^j=n^(-1)sum_x xw(x)/(1-xt).
The moments are n-periodic. Every polynomial word of degree <k has m_j=0 for
0<=j<n-k: the relevant monomial exponents run from 1 to n-1. These n-k independent
Fourier equations characterize RS_k.

For E of size e put Q_E(t)=prod_(x in E)(1-xt). Then

    w agrees with RS_k outside E
    iff Q_E F_w = P mod t^(e+a), for some deg P<e.                 (70.1)

Proof: a word supported on E has a generating function P/Q_E of that form. Conversely,
partial fractions of P/Q_E define a word supported on E; the first n-k moments of its
difference from w vanish. This proves both directions, including zero coefficients at
some points of E. For e=0, read P=0.

Let B_E(w) be the a-vector of coefficients of Q_E F_w in degrees e through e+a-1.
For the pencil the equations are B_E(u)+Z B_E(v)=0. Both vectors zero means coherence;
a finite noncoherent solution has B_E(v) nonzero and determines exactly one Z.

### 70.2 The split-root constraint is Boolean convolution

**[P]** Put b_j=sum_(x in E)x^j. Then

    -t Q'_E/Q_E = sum_(j>=1)b_j t^j
                = (sum_(j=1)^n b_j t^j)/(1-t^n),
    sum_(l mod n) b_l b_(j-l) = n b_j.                           (70.2)

Indeed the inverse Fourier transform epsilon_r=n^(-1)sum_j b_j omega^(-rj)
is the indicator of E, so epsilon_r^2=epsilon_r. Conversely (70.2) implies that
the inverse transform is Boolean. The additional equation b_0=e selects size e:
cardinalities lie between 0 and n<p, so there is no modular ambiguity.

**[D]** These equations, not unrestricted rational approximation, retain the split polygon.
Frobenius fixes its vertices (x^p=x); rotation-as-Frobenius in §61 uses a different,
nonsplit auxiliary algebra and is not an extra equation on these vertices.

### 70.3 Smooth descent without throwing away singleton pairs

**[P]** For each pair {x,-x}, choose a representative x and set
c_x=epsilon_x+epsilon_(-x), d_x=epsilon_x-epsilon_(-x). Then

    d_x^2=c_x(2-c_x),       (c_x-1)d_x=0,                        (70.3)
    b_(2j)=sum_pairs c_x (x^2)^j,
    b_(2j+1)=sum_pairs x d_x (x^2)^j,
    Q_E(t)Q_E(-t)=prod_pairs (1-x^2 t^2)^(c_x).                 (70.4)

The four states are (c,d)=(0,0),(2,0),(1,1),(1,-1). Conversely (70.3) has exactly
these states in odd characteristic: either d=0 and c=0 or 2, or c=1 and d=+/-1.
Thus this is an exact encoding for every support. The folded occupancy has multiplicities
0,1,2; it is not itself a subset indicator. Further descent must retain this additional
state and its orientation data, not simply apply the Boolean equations again to c.

**Status.** The identities and equivalence above are proved algebraically. They supply no
challenge-count bound yet. The prize is not proved.

## 71. Backtracking from the bound: eliminate supports, preserve challenges (2026-10-31)

### 71.1 An exact one-variable object for the target

**[P]** For each size-e support with B_E(v) nonzero, define the monic polynomial

    g_E(Z)=gcd_(0<=i<a) (B_E(u)_i + Z B_E(v)_i).

The gcd is either 1 (inconsistent equations) or Z-z_E (one finite challenge).
Omit supports with B_E(v)=0: they are either inconsistent or coherent, and contribute
no finite noncoherent challenge. Define

    G_(u,v)(Z)=lcm_E g_E(Z),                                    (71.1)

with empty lcm equal to 1. Every factor splits over F_p and is simple. Consequently
deg G is exactly the number of distinct finite challenges having a noncoherent size-e
support. This is the support-incidence target of §66.2, before any additional global
coherence exclusions a chosen MCA definition may require. Such exclusions can only
reduce this count. Supports with more than A agreements are covered by size-e supports.

Proof: gcd intersects the a linear conditions for a fixed support; lcm takes the union
of the resulting singleton sets over supports, retaining each challenge once.

### 71.2 What an actual descent inequality must say

**[D]** Partition the supports into any disjoint classes I and J, for example by the
occupancy states of §70.3. Their challenge polynomials satisfy

    G_(I union J)=lcm(G_I,G_J),
    deg G_(I union J)=deg G_I+deg G_J-deg gcd(G_I,G_J).             (71.2)

This identity identifies the saving that counting locators misses: overlap of challenges
between support branches. It also identifies the danger in a naive binary induction:
discarding the gcd term is just a union bound and can retain the exponential number
of supports. The coupling (70.3) is necessary for exact descent but by itself supplies
no lower bound on this gcd.

**[C, intuition, not a theorem]** The most promising general proof would construct a
low-degree polynomial H_(u,v)(Z), nonzero at the actual split prime, divisible by every
nontrivial g_E. Then G divides H and the challenge bound follows without proving a
random-rate bound for the number of supports. At the prize one needs deg H <= p*2^(-128).
Such an H is a sufficient certificate; defining it to be G proves no bound.

### 71.3 Backtracking obligations

**[D]** Work backward in this order:

1. Target a degree bound for the squarefree challenge eliminant, not a count of locators.
2. Seek a descent operation on the pencil's recurrence equations that retains the SAME
   challenge Z and the singleton orientations. A folded support alone is insufficient.
3. Prove a compression statement: either many branch polynomials share factors, or their
   union divides a controlled-degree polynomial obtained directly from the parent pencil.
4. Treat coherent branches before forming an eliminant. An identically zero family of
   equations must be removed, not mistaken for a polynomial vanishing at every bad Z.
5. Establish nonvanishing directly over F_p. A characteristic-zero eliminant can become
   identically zero after reduction and would not be a certificate at the split prime.

**[D]** This is a distinct sufficient route from per-prime random-rate equidistribution:
many accidental supports may share few challenges. No claim is made that §70 forces
the compression in item 3. That is the precise missing lemma, rather than a hidden
consequence of trigonometry or of splitting.

**Status.** (71.1)--(71.2) are exact algebraic reformulations. The proposed low-degree
certificate and its descent are unproved. No census, new numerical bound, or banked
result is claimed. The prize is not proved.

## 72. Exact series fold: a unit transfer, not yet a compression (2026-10-31)

**Scope [D].** This is the series form of the shared-certificate descent already in
O026 §126 (and the deeper polyphase description in §144), not a new descent mechanism.
It tests the proposed certificate route of §71 for every support and every pencil.
All identities hold over the actual split prime, with no characteristic-zero lift.

### 72.1 Fold the equations, keeping the same challenge

**[P]** Write s=t^2 and decompose uniquely

    Q(t)=A(s)+t B(s),
    F_(u+Zv)(t)=C_Z(s)+t D_Z(s).

Both C_Z and D_Z are affine in the SAME Z. Multiplication by the locator becomes

    even(QF)=A C_Z+s B D_Z,
    odd(QF) =B C_Z+A D_Z,
    T_Q(s)=[[A,sB],[B,A]].                                    (72.1)

For L=e+a, the exact folded conditions from (70.1) are

    [s^j](A C_Z+s B D_Z)=0 for ceil(e/2)<=j<ceil(L/2),
    [s^j](B C_Z+A D_Z)=0   for floor(e/2)<=j<floor(L/2).         (72.2)

There are exactly a scalar equations in total. Their degrees in Z remain at most one.
Their gcd in F_p[Z] is precisely the gcd of the original a equations: folding merely
reorders them. In particular one must intersect the two conditions, by gcd of their
equation polynomials, not choose a separate challenge for each half. An identically
zero half contributes no restriction; both halves zero is the coherent case removed
in §71.

### 72.2 The determinant and what splitting actually guarantees

**[P]** The determinant is

    det T_Q=A(s)^2-s B(s)^2
           =Q(t)Q(-t)
           =prod_(pairs {x,-x})(1-x^2 s)^(c_x)=:R(s).           (72.3)

Since Q(0)=1, R(0)=1. Thus T_Q is invertible over F_p[[s]], and over every
truncated series ring F_p[s]/(s^h), with inverse

    T_Q^(-1)=R^(-1)*[[A,-sB],[-B,A]].                          (72.4)

This is a local-at-t=0 statement, valid for every support. The roots of R are at
the nonzero inverse squared polygon vertices; its multiplicities are 0,1,2 and
its degree in s is e. It is not generally a squarefree locator on the smaller domain.
Although R is a unit locally, its global split factorization retains the support
information. Invertibility does not preserve a prescribed degree window or justify
discarding the low coefficients of QF.

### 72.3 Backtracking consequence

**[D]** The one-step fold proves the first obligation of §71.3: the challenge is
preserved exactly. It does not prove the compression obligation. For a fixed Q the
map on full jets is invertible, and the a scalar restrictions are simply distributed
between two channels. Repetition doubles the number of channels as it shortens them.
There is no automatic rank loss or factor-of-two saving in the challenge count.

**[D]** The relevant invariant is therefore global, not just the rank of T_Q at zero:
the same Q has (i) split roots with occupancy 0/1, (ii) a prescribed degree, and
(iii) a product with the pencil series having a prescribed zero window. The norm R
forgets singleton orientations while T_Q retains them. Bounding norms alone would
lose exactly the information needed to intersect the channels at a common challenge.

**[C, sharpened proof intuition]** A useful general theorem would control the union
of challenge roots over all split transfer matrices T_Q satisfying the degree budget,
using the simultaneous zero windows (72.2). One possible form is a common annihilating
polynomial of controlled degree as in §71, derived from compatibility across channels.
The hard statement is uniform in Q; no single-support determinant estimate proves it.
This remains a proposal, not evidence that such a polynomial has the required degree.

**Status.** (72.1)--(72.4) follow by polynomial multiplication and parity indexing.
They recover the known shared-certificate descent and expose its exact counting gap.
No numerical claim, new safety bound, or banked result. The prize is not proved.

## 73. Eliminate the locator only together with its split complement (2026-10-31)

### 73.1 Why ordinary series compatibility cannot give the certificate

**[P]** Suppose e>=a. For moments m_j=m_j(u+Zv), seek an unrestricted normalized
polynomial Q=1+q_1 t+...+q_e t^e with the zero window of §70. The equations are

    sum_(l=1)^e m_(e+j-l) q_l = -m_(e+j),  0<=j<a.             (73.1)

This is an a-by-e affine linear system. Let Delta(Z) be any a-by-a minor of its
coefficient matrix that is not identically zero. Then deg Delta<=a, and for every
z with Delta(z)!=0 the system has a normalized solution. Thus unrestricted series
approximation holds at all but at most a challenges for any pencil admitting such
a minor. It is generically feasible, not an exceptional condition.

The generic full-row-rank assertion is literal: choose moments m_(e-1)=1 and all
other moments through e+a-1 zero. Columns l=1,...,a of the coefficient matrix then
form the identity. These moments are realizable on D since e+a=n-k<=n and the
Fourier transform is invertible. This proves the minor is not the zero polynomial
on the space of words. No assertion about every exceptional pencil is made.

**[D]** Therefore an annihilating polynomial obtained solely by eliminating an
unrestricted locator from the zero-window equations will not isolate the bad
challenges in this regime. Folding those same equations cannot repair that loss.
At the rate-1/2 answer point e greatly exceeds a, so this obstruction applies to
the proposed unrestricted relaxation. It does not refute a split-locator bound.

### 73.2 A compact exact replacement retaining the whole polygon

**[P]** Put L=e+a=n-k and

    H_w(t)=sum_(j=0)^(n-1) m_j(w)t^j,
    F_w(t)=H_w(t)/(1-t^n).

For a genuine support E, put R_E(t)=prod_(x in D minus E)(1-xt). Then

    Q_E R_E=1-t^n,
    Q_E F_w=H_w/R_E.

Because R_E(0)=1, (70.1) is equivalent to the simultaneous polynomial conditions

    QR=1-t^n,  Q(0)=R(0)=1,  deg Q=e, deg R=A,
    H_u+Z H_v = P R mod t^L,  deg P<e.                         (73.2)

Conversely the first line forces Q and R to partition the simple, split factors
of 1-t^n, so every solution of (73.2) gives a genuine support and a valid agreement
certificate. The noncoherence condition of §71 must still be imposed. This is a
general equivalence, not a reduction to a special family.

### 73.3 The next proof obligation is a simultaneous factorization bound

**[D]** The promising elimination problem is (73.2), not (73.1): one factorization
of the fixed polygon polynomial and one truncated factorization of the pencil
numerator, sharing R. Both must be retained throughout any degree estimate.
In particular R cannot be replaced by a freely varying denominator after a fold.

**[C, revised intuition]** An elegant proof, if this route succeeds, would bound
the distinct Z for which these two factorizations are compatible. The smooth
factorization tower of 1-t^n supplies the recursive geometry; the common factor R
couples that geometry to the pencil. The needed estimate is on the projection to Z,
with coherent components removed, not on the number of choices of R. No such estimate
is proved here, and the compact equations alone do not guarantee a small eliminant.

**Status.** The unrestricted-feasibility lemma and the split-complement equivalence
are proved by linear algebra and formal series multiplication. This narrows the
certificate search; it gives no new safety bound. The prize is not proved.

## 74. A local challenge certificate from injective syndrome geometry (2026-10-31)

**Scope [D].** This uses the MDS/circuit geometry already in §§39--40, not a new
multi-challenge rank theorem. It makes a local instance of the certificate sought
in §71 explicit. It holds for every pencil and any common coordinate set of the
stated size; there is no symmetry assumption on the supports or words.

### 74.1 A certificate of degree at most the common support size

**[P]** Let H:F_p^n -> F_p^L be a parity-check map for RS_k, L=n-k, and put
s(Z)=Hu+Z Hv. Fix J subset D with |J|<=L. H restricted to vectors supported on J
is injective: its kernel would be a nonzero codeword of weight <=L, whereas the
minimum distance is L+1. Let V_J be its image.

If s(Z) is not identically in V_J, it belongs to V_J for at most one finite Z.
Indeed two distinct such Z imply both Hu and Hv belong to V_J. A nonzero linear
functional on the quotient syndrome space therefore gives a polynomial of degree
at most one vanishing at every feasible challenge (or a nonzero constant if none).

If the whole syndrome pencil lies in V_J, its unique lift supported on J is

    r(Z)=r_0+Z r_1.

Let K be the coordinates where r_x(Z) is not the zero polynomial. Define

    H_J(Z)=prod_(x in K) (r_(0,x)+Z r_(1,x)).                   (74.1)

This is nonzero and has degree <=|J|. Suppose a support E subset J explains a
challenge z, so its error vector is supported on E. Injectivity forces that error
to equal r(z). If K subset E, the support is coherent: u-r_0 and v-r_1 are
codewords, and both r_0,r_1 are supported on E. Otherwise some x in K minus E
has r_x(z)=0, and H_J(z)=0. Thus every noncoherent support E subset J contributes
a root of (74.1). Empty products are 1. For J empty there are no such supports.

### 74.2 Why this does not yet globalize

**[P]** If J_1,...,J_M, each of size <=L, cover all size-e supports in the sense
that each support is contained in some J_i, the product of the preceding local
certificates vanishes on all their noncoherent challenges and has degree at most
L*M (for L>=1). Its lcm can only have smaller degree. More generally it suffices
to cover the supports that actually contribute noncoherent challenges.

**[D]** Covering ALL supports by size-L sets cannot itself give an inexpensive
certificate: elementary counting requires

    M >= binom(n,e)/binom(L,e).                               (74.2)

Each block contains at most binom(L,e) size-e supports. At the prize both n and e
are large; this covering cost must not be silently omitted. A useful proof needs
either a much smaller cover of contributing supports or substantial common factors
between the H_J. No such improvement is established here.

**[D]** This supplies an actual, directly nonzero certificate over the split prime
on each injective coordinate chart. It locates the remaining issue in combining
charts. The rank constraint for larger unions is already §40.3: independent error
vectors of rank t require union size >=L+t-2. Re-deriving that inequality does not
bound the number of challenge colors and is not a substitute for combining charts.

**Status.** The local certificate and covering implication are proved by injectivity
and affine linearity. They use only the MDS property; exploiting smoothness to reduce
the global degree remains open. No prize bound or banked result is claimed.

## 75. Adjacent coordinate charts: exact transport and its counting cost (2026-10-31)

### 75.1 The transition is one minimum-weight codeword

**[P]** Use the moment parity-check matrix H_(j,x)=lambda_x x^j for 0<=j<L,
where lambda_x=x/n. Let J have size L and J'=J minus {b} plus {c}, with c outside J.
Both H_J and H_J' are invertible. On T=J union {c}, of size L+1, define

    h_x=1/(lambda_x prod_(y in T minus {x})(x-y)), x in T,
    h_x=0 outside T.                                         (75.1)

Lagrange interpolation gives sum_(x in T) x^j/prod_(y!=x)(x-y)=0 for j<L.
Hence Hh=0, and every coordinate of h on T is nonzero. If r_J(Z) and r_J'(Z)
are the unique supported lifts of the syndrome pencil, then

    r_J'(Z)=r_J(Z)-(r_J(Z)_b/h_b) h.                          (75.2)

The right side has the same syndrome and has coordinate b zero, proving the formula.
In particular r_J'(Z)_c=-(h_c/h_b)r_J(Z)_b. The exchanged coordinate factors are
proportional; if this polynomial is nonzero, its root is shared by both chart
certificates. At such a root the entire error vectors agree, not just their syndromes.
If it is identically zero, the lifts agree identically and that coordinate supplies
no challenge factor. This distinction is essential for coherent components.

### 75.2 The connected set of charts of one witness

**[P]** Fix a challenge z with an error vector r of exact support E, |E|=t<=e.
Every size-L chart J containing E has r_J(z)=r by injectivity. These charts form
the connected exchange graph of (L-t)-subsets of D minus E: adjoining or removing
coordinates outside E transports the same vector by (75.2), since the removed
coordinate is zero at z. There are exactly

    binom(n-t,L-t)                                           (75.3)

such charts. If E is noncoherent, each chart certificate H_J vanishes at z:
otherwise the generic support of the lift would be contained in E, explaining
that support for the whole pencil. The count (75.3) is at least binom(n-e,L-e).

### 75.3 Why shared factors alone have not yet saved enough

**[P]** Summing the degree bound L over all binom(n,L) chart certificates and
dividing by the guaranteed witness multiplicity yields at most

    L binom(n,L)/binom(n-e,L-e)
      = L binom(n,e)/binom(L,e)                              (75.4)

distinct noncoherent challenges. This is precisely the elementary covering scale
of §74, not a new saving. Shared factors under zero-coordinate exchanges are real,
but their guaranteed multiplicity alone cancels only the multiplicity of charts.
One must not claim that connectedness of the witness charts bounds the number of
different roots carried by all these connected sets.

### 75.4 Where the polygon can still enter

**[D]** Formula (75.1) is explicit over the split prime, with all denominators
nonzero. Over the complex polygon each difference also has the chord expression
x-y=2i exp(i(theta_x+theta_y)/2) sin((theta_x-theta_y)/2). Thus the transition
coefficients have exact chord-product formulas. Their algebraic identities transfer
to the split prime; real inequalities between chord lengths do not automatically
transfer. The extra theorem would have to control correlations of (75.2) across
different witness supports using these coefficients, beyond the forced zero-coordinate
transport already counted in (75.4). No such correlation bound is established here.

**Status.** The chart transition, connected witness charts, and cancellation of the
naive multiplicity saving are proved. This tests and limits the intuition of §74;
it supplies no improvement to the prize bound. The prize is not proved.

## 76. Sharp local counting and the freedom of a pencil (2026-10-31)

### 76.1 The zero budget counts local challenges more sharply

**[P]** Fix a size-L chart J as in §74, and let s be the generic support size of
its lift r_J(Z). Let d be the number of coordinates that are nonconstant affine
polynomials in Z; thus d<=s. At a challenge z write q(z) for the number of these
nonzero coordinate polynomials that vanish. Each such polynomial has at most one
root, and distinct challenges consume disjoint coordinates, so sum_z q(z)=d.

To have an error of weight <=e requires q(z)>=s-e. To have a noncoherent support
inside this chart requires q(z)>=1 as well: with no coordinate disappearing, every
support containing the error also contains the generic support and is coherent.
Consequently the number of locally noncoherent challenges is at most

    floor(d/max(1,s-e)) <= floor(s/max(1,s-e)).                 (76.1)

For s=L this gives floor(L/a), since e=L-a. Uniformly in s it gives at most e+1
when e<L. For s<=e use s<=e; for s>e put r=s-e>=1 and use s/r=1+e/r<=e+1.
This concerns the support-level notion used in §§70--75; globally coherent lines
may require further exclusions and cannot increase this upper bound.

### 76.2 The full-support local bound can be attained

**[P]** In any fixed size-L chart choose arbitrary alpha_x in F_p and nonzero
b_x, and set r_J(Z)_x=b_x(Z-alpha_x). This is realizable by an arbitrary received
pencil: take u_x=-b_x alpha_x and v_x=b_x on J and zero outside J. Its chart
lift is exactly the specified vector. Thus the local root positions can be prescribed
freely, regardless of the polygon geometry or the split prime, provided p>n.

For s=L, a challenge has weight <=e precisely when its alpha value occurs at
least a times. Partition the L coordinates into floor(L/a) groups of size >=a
(distributing any remainder among them), and give the groups distinct alpha values.
There are exactly floor(L/a) such challenges. Each is noncoherent as a support
inside J: the generic support is J, while the error has size <=e<L; injectivity
forbids any other lift supported in that smaller support. If a size-e support is
required, pad the error within J. It still omits a generic nonzero coordinate.
For at least two groups the two syndrome directions are independent. No assertion
of global MCA badness after additional coherence exclusions is made.

**[D, symbolic horizon example]** L=4, e=2, a=2: on any four-coordinate chart
take r_J(Z)=(Z-alpha,Z-alpha,Z-beta,Z-beta), alpha!=beta. Exactly alpha and beta
have weight two. This verifies the mechanism directly without a census.

### 76.3 What this says about the prospective geometric proof

**[D]** A single-chart argument can improve the crude degree L to the zero-budget
bound (76.1), but cannot beat it uniformly: the root clusters are arbitrary. The
dyadic polygon does not constrain a pencil inside one invertible chart. Its extra
content can enter only through simultaneous constraints in several charts, where
the same u,v must realize all root assignments via (75.2).

**[D]** This also refines the global accounting: replacing L in (75.4) by e+1
is valid uniformly. Replacing it by L/a requires full generic support in every
chart being counted and must not be done without that hypothesis. Neither the
uniform improvement nor this conditional improvement removes the covering cost.

**Status.** The local zero-budget bound, prescribed-root construction, and the
full-support sharpness example are proved directly. This locates a necessary
multi-chart ingredient; no global safety theorem or banked result is claimed.

## 77. All adjacent charts at once: weighted rich lines in a plane (2026-10-31)

### 77.1 The plane configuration

**[P]** Fix T subset D of size N=L+1, where L=n-k and e=L-a with a>=1.
Let h be the nonzero kernel vector of H_T from (75.1), with every h_x nonzero.
Choose any lifts u^T,v^T supported on T with Hu^T=Hu and Hv^T=Hv; they exist
because H_T has rank L. Assign to each coordinate the plane point

    P_x=(V_x,U_x)=(v^T_x/h_x,u^T_x/h_x).                      (77.1)

Coincident points are allowed and carry their coordinate multiplicities. Changing
the two chosen lifts translates every point by the same vector, since ker H_T is
the line spanned by h. Thus directions and collinearities are intrinsic.

The lift in chart T minus {b} is

    r^(b)_x(Z)=h_x[(U_x-U_b)+Z(V_x-V_b)].                     (77.2)

Its zero coordinates are exactly the points on the line U+Z V=U_b+Z V_b.
This simultaneously describes all N neighboring charts with the SAME plane points.

### 77.2 Exact support-level incidence equivalence

**[P]** A finite challenge z admits a noncoherent support E subset T of size e
if and only if some line of the form

    U+z V=c                                                 (77.3)

contains at least a+1 coordinate points counted with multiplicity, including at
least two DISTINCT plane points.

Proof: every error lift on T is u^T+z v^T-c h. It is supported on E precisely
when U_x+z V_x=c for all x in T minus E, a set of a+1 coordinates. The support E
is coherent precisely when the two lifts can separately be made zero there, which
means U_x and V_x are both constant on T minus E. Thus noncoherence means that
these complementary coordinates include distinct plane points. Conversely, from
a line of weight >=a+1 with distinct points choose a+1 coordinates including two
distinct points, and use their complement as E. Lines V=constant are omitted:
they correspond to the projective challenge at infinity, not a finite z.

### 77.3 An elementary bound across the entire collection of charts

**[P]** Let the distinct plane points have positive integer weights w_1,...,w_s,
with sum w_i=N. A line of weight m>=a+1 containing distinct points contains at
least m-1>=a pairs of coordinates at distinct point locations. Indeed, among
partitions of m into at least two positive parts, the cross-part pair count is
minimized by (m-1,1), giving m-1. Each pair at distinct locations determines just
one line. Consequently the number of these lines, and hence of their finite
challenge directions, is at most

    floor((N^2-sum_i w_i^2)/(2a)) <= floor(N(N-1)/(2a)).       (77.4)

If all points are distinct, every qualifying line uses at least binom(a+1,2)
pairs, giving the stronger bound

    floor(N(N-1)/(a(a+1))).                                  (77.5)

These are upper bounds; parallel lines share a challenge, which only reduces the
direction count. No real-plane incidence theorem or ordering is used, so the proof
is valid at the split prime. Multiplicity matters: (77.5) must not be used when
points coincide, even though a line supported on just one location is excluded.

### 77.4 What has and has not been compressed

**[D]** This replaces a collection of adjacent-chart root equations by one exact
plane-incidence problem and handles coherence as coincident points. However the
configuration on any fixed T can be arbitrary: choose u^T_x=h_x U_x and
v^T_x=h_x V_x for any assigned points. Therefore a stronger polygon-specific
constraint must relate configurations on different T, not restrict this one in
isolation. The smooth-domain coefficients h give the explicit changes between
these configurations, but no global estimate for those changes is proved here.

**Status.** The weighted plane model and pair-count bounds are proved for all
pencils on each size-(L+1) coordinate set. This is a local geometric continuation,
not a bound for all supports in D. The prize is not proved.

## 78. Audit of the subspace-design shortcut: the scalar rank obstruction (2026-10-31)

### 78.1 The source and the hypothesis to check

**[D, source]** Alrabiah--Goyal--Guruswami, *Explicit Reed-Solomon Subspace Designs:
Optimal List and Line Decoding*, arXiv:2610.36215v1, Definition 2.1 and §8.2:
https://arxiv.org/html/2610.36215v1#S8.SS2 . Their reduction uses a bound
average_i dim U_i <= tau dim U for coordinate kernels U_i. The proof applies it
both to spans selected from witness generators and to subspaces obtained during
coordinate pruning. Their extension-field/subfield setting is material.

### 78.2 Exact obstruction over the scalar prime field

**[P, independent specialization]** Let U be ANY nonzero M-dimensional subspace
of F_p^n, and let h be the fraction of coordinates on which every vector of U is
zero. At a common-zero coordinate dim U_i=M. At every other coordinate, evaluation
is a nonzero scalar linear functional, so dim U_i=M-1. Therefore

    (1/n) sum_i dim U_i = M-1+h,
    tau >= 1-(1-h)/M >= 1-1/M.                              (78.1)

This holds for witness-generated spaces as well as arbitrary spaces. Restricting
the quantifier does not defeat it. If one needs tau below 1/2+8193/2^20, any
M>=3 is already impossible, since tau>=2/3. Common zeros only worsen the bound.

Moreover F_p has no proper subfield. The challenge-product spaces in the source's
Lemma 8.4 have dimension one when the base and ambient field both equal F_p.
The scalar specialization removes the nontrivial extension-field dimension mechanism;
it does not create the required design property.

### 78.3 Consequence for the suggested restricted theorem

**[X, correction of the preceding conversation's proposed shortcut]** Proving the
SAME near-rate subspace-design inequality only for witness-generated spaces is not
a viable direct route if those spaces can have dimension >=3. Formula (78.1) rules
it out before any cyclotomic analysis. A theorem forcing those spaces to have
dimension <=2 would be a separate strong statement, not a consequence of the
restricted design hypothesis. Also, the source's pruning invokes further subspaces,
so checking only the initial witness span would not justify its proof.

**[D]** An extension field alone does not repair this: the subfield-linear coordinate
ranks of the embedded original witness space remain at most one. Grouping several
evaluations can raise coordinate rank, but agreement at one point does not imply
agreement on that block. That is exactly the agreement-coverage issue of §§61--65,
not a free application of the new theorem.

### 78.4 What can still be borrowed

**[D]** The usable principle is simultaneous pruning toward a common codeword line,
not its scalar dimension inequality. A replacement would have to retain the
challenge labels and coordinate agreement incidences, rather than only dim U_i:
the latter is completely determined by M and the common-zero count in (78.1).
The weighted plane configurations of §77 retain such labels and incidences, but
no global pruning inequality for them has been established.

**Status.** The scalar rank obstruction is proved exactly. This rejects a proposed
transfer of the literature result; it does not reject that result or a different
geometric proof. The prize is not proved.

## 79. Direct core target: cover witness codewords by affine codeword lines (2026-10-31)

### 79.1 One codeword line has a finite exception budget

**[P]** Fix the received pencil u+zv and a codeword pencil g+zh, with g,h in RS_k.
Let J={x:u(x)=g(x) and v(x)=h(x)}, j=|J|. At each x outside J the equation

    u(x)+z v(x)=g(x)+z h(x)

holds at at most one finite challenge. Thus, if S_z is the exact agreement set
of these two words, S_z contains J for every z, and

    sum_(z in F_p) (|S_z|-j) <= n-j.                          (79.1)

The sets S_z minus J are disjoint. If j<A, there are at most

    floor((n-j)/(A-j)) <= n-A+1=e+1                          (79.2)

parameters with |S_z|>=A. If j>=A, all parameters have a common explanation on J;
any support-level noncoherent agreement for this particular witness must involve
at least one point outside J, hence occurs at at most n-j<=e parameters.
In either case a codeword pencil contributes at most e+1 support-level exceptions.
For the last assertion, an agreement support contained in J is coherent by g,h.

### 79.2 A precise sufficient closing lemma

**[P, conditional reduction]** Let the witness graph consist of ALL pairs (z,f)
with f in RS_k and agreement(u+zv,f)>=A. Suppose it is contained in the union of
K affine codeword graphs {(z,g_l+z h_l):z in F_p}. Then (79.1)--(79.2) imply

    # parameters with any noncoherent size-A agreement support <= K(e+1).  (79.3)

Consequently K(e+1)<=p*2^(-128) is sufficient for the desired support-level bound,
and hence for any weaker notion excluding further globally coherent cases. Covering
only one arbitrarily selected witness per parameter does NOT prove this assertion:
other witnesses at the same parameter may have noncoherent supports.

### 79.3 Intuition disciplined by the actual target

**[C]** A possible closing theorem is a bound on affine-line covering complexity of
this witness graph, using D=mu_(2^m), at the prescribed prime. This asks for a
controlled collection of affine dependencies among the polynomial witnesses, not
for a low-dimensional span of all of them. The distinction matters after §78:
a union of many affine lines may have large span and still admit the exception
bound (79.3). The allowed K is explicitly p*2^(-128)/(e+1), not an unspecified
small constant. This is only a sufficient route; it may be stronger than necessary.

**[D]** The work needed is now a single quantitative statement: cover the FULL
witness graph with that budget, or prove a comparable weighted version of (79.1)
without a literal cover. Nothing in §§70--78 establishes this cover. The new
subspace-design theorem cannot be imported to prove it by §78. A proof must use
constraints on the witness graph specific to the smooth evaluation domain, and
must accommodate the known attack families rather than assume generic position.

**Status.** The exception budget and conditional reduction are elementary proved
statements. The proposed covering theorem is open, not a solution of the core.
The prize is not proved.

## 80. Basel conservation tested on arbitrary supports (2026-10-31)

### 80.1 The algebraic lighthouse identity

**[P]** Set B(z)=-z/(1-z)^2. Away from poles,

    B(z)+B(-z)=4 B(z^2),
    sum_(omega in mu_n) B(z omega)=n^2 B(z^n), n=2^m.         (80.1)

The first identity is direct addition; the second follows by pairing antipodes
and induction. These are rational identities valid at every odd split prime.
On the complex unit circle B(exp(i theta))=1/(4 sin^2(theta/2)), and the two
normalized summands are cos^2(theta/2) and sin^2(theta/2). This is the finite
polygon conservation mechanism suggested by the geometric Basel proof; see
https://mattbaker.blog/2018/03/14/circles-the-basel-problem-and-the-apparent-brightness-of-stars/ .
Positivity is an archimedean fact, not a consequence of the finite-field identity.

### 80.2 The exact defect for a subset

**[P]** For an arbitrary E subset mu_n let epsilon_x be its indicator, and use
c_x=epsilon_x+epsilon_(-x), d_x=epsilon_x-epsilon_(-x) from §70. Define
I_E(z)=sum_x epsilon_x B(zx). Then

    I_E(z)=sum_pairs [2c_x B(z^2 x^2)
                     +(d_x/2)(B(zx)-B(-zx))].               (80.2)

Thus the complete-polygon conservation (80.1) does NOT give a closed recursion
for arbitrary supports: singleton pairs carry an orientation-dependent term.
Over the complex circle the total I_E is nonnegative, but this contrast term
can have either sign. Over the split prime it remains an exact rational term,
with no real ordering. Discarding it loses the same singleton information as
discarding the off-diagonal channel in §72.

### 80.3 A positive conservation law, and its exact limitation

**[P, real combinatorial identity]** For each j=0,...,m let f_j(x) be the average
of the Boolean indicator of E on the coset x mu_(2^j). Use the real inner product
<f,g>=n^(-1)sum_x f(x)g(x). These are nested orthogonal projections,
f_0=1_E and f_m=theta=|E|/n. Pythagoras gives

    sum_(j=0)^(m-1) ||f_j-f_(j+1)||_2^2=theta(1-theta).       (80.3)

Proof: the successive differences are orthogonal and telescope to 1_E-theta.
At the first level a singleton antipodal pair contributes 1/(2n) to the squared
norm; a full or empty pair contributes zero. This extends the occupancy-energy
identity of §65.5 across the whole subgroup tower, not a new source of positivity
in F_p. It is a real identity about finite sets, so it can be applied to supports
defined by modular conditions without assigning an order to field elements.

**[D]** Equation (80.3) shows precisely why unweighted support energy cannot close
the problem: EVERY size-e support has the same total energy, whether or not its
RS recurrence vanishes at the split prime. Applying this conservation separately
to each witness still charges every witness separately. Neither (80.1) nor (80.3)
proves a lower bound per distinct bad challenge against a shared global budget.

### 80.4 What the core would still require

**[C, sharpened target]** A useful conserved mass must depend jointly on the pencil,
the challenge, and the support's orientation data. It must use the simultaneous
RS windows B_E(u)+zB_E(v)=0 to connect masses of DIFFERENT witnesses, while counting
one challenge once. The split prime guarantees those equations and transfer
denominators are meaningful; it supplies neither positivity nor independence.
No incidence-sensitive positive mass with the required bound has been constructed.

**Status.** The rational conservation, subset defect, and real telescoping identity
are proved. They test the Basel analogy on arbitrary supports and expose the missing
bridge to RS incidence. The prize is not proved.

## 81. Return to the existing geometric budget: nonlinear families are cheaper (2026-10-31)

**Scope [D].** The following is an explicit polynomial-family specialization of
§50.3, not a new geometric counting theorem. It corrects the emphasis on affine
families in §79 and makes the certificate search less restrictive.

### 81.1 A direct budget for a nonlinear polynomial family

**[P]** Let F(Z,X)=sum_(j=0)^d Z^j f_j(X), with deg_X f_j<k, d>=2 and f_d nonzero.
Consider parameters z for which F(z,.) agrees with u+zv at >=A=k+a coordinates.
At coordinate x the discrepancy F(Z,x)-u(x)-Zv(x) is either identically zero or
a nonzero polynomial of degree <=d. Let c count the identically zero coordinates.
Each of those is a root of f_d, so c<=k-1. If t parameters meet the agreement
threshold, counting their incidences outside these c coordinates gives

    t(A-c) <= d(n-c),
    t <= d(n-k+1)/(A-k+1)=d R.                               (81.1)

The last inequality uses monotonicity of (n-c)/(A-c) in c. The argument holds at
the actual prime and for arbitrary received words and evaluation sets. It counts
ALL such parameters, not merely their noncoherent subset. No real positivity or
characteristic-zero lifting is involved. For d>=p the estimate may be weak, but
the polynomial root bound remains valid.

### 81.2 A mixed cover is a more flexible sufficient target

**[P, conditional]** Suppose the entire witness graph is covered by K affine
codeword families and nonlinear polynomial families with sum of challenge degrees
D_tot. Combining (79.3) and (81.1) gives

    #noncoherent challenges <= (e+1)K + R D_tot.              (81.2)

Overlaps only reduce the union count. A cover of only selected witnesses is still
insufficient. Arbitrary interpolation of the witnesses supplies no useful degree
bound and must not be substituted for an independent construction of this cover.

**[D]** At n=2^20, k=2^19, a=8193, e=516095 and
R=524289/8194<64. Thus an affine family costs at most 516096 exceptions under §79,
whereas a nonlinear degree-d polynomial family costs less than 64d. A quadratic
family costs fewer than 128 challenges. Requiring a cover solely by affine lines
was unnecessarily restrictive: low-degree nonlinear curves have an inexpensive,
already-proved incidence budget. The codeword witness graph need not have small
linear span for (81.2) to hold.

### 81.3 Research consequence

**[D]** The core task is an independent bounded-degree cover construction using
the smooth-domain equations, not another derivation of the cover-to-count step.
The general algebraic-variety version and its dimension-degree budget already
appear in §50.3--50.4; finite interpolation constructions are investigated in
§§54--65. The Basel potential of §80 has not supplied such a construction or an
alternative bound. Its unconstrained existence would repeat the circular-potential
problem already diagnosed in §50.1.

**Status.** (81.1)--(81.2) are proved conditional counting tools, with (81.1) a
specialization of the existing incidence lemma. A cover satisfying the prize
budget is not constructed. The prize is not proved.

## 82. Arbitrary supports occur: structure must follow from many challenges (2026-10-31)

### 82.1 Every large agreement set is a noncoherent witness on some pencil

**[P]** Let S be ANY subset of D with |S|=A>k. Define words

    u(x)=0 for x in S, u(x)=1 otherwise;     v(x)=x^k.

At z=0 the zero codeword agrees with u exactly on S. This support is noncoherent:
if g,h of degree <k jointly explained u,v on S, then h(X)-X^k would have more
than k distinct roots while having degree k and leading coefficient -1, impossible.
Thus no necessary condition on the support alone can restrict all noncoherent
witnesses to periodic, low-boundary, or otherwise special subsets of the polygon.
This uses the RS degree bound and works at the split prime without lifting.

**[D]** In particular an individual support's disorder is not evidence against its
being a witness. The sought inverse statement must start from MANY distinct
challenges of the SAME pencil. The construction above establishes one challenge,
not a large exceptional set, and is not a counterexample to the desired safety bound.

### 82.2 Correct the Fourier step in §65.2

**[X]** The assertion in §65.2 that small nontrivial Fourier coefficients imply
(alpha^s+o(1))n starts for every fixed shift pattern is false. Even the fixed
two-point correlation need not have that value. This retracts that inference;
the random-support obstruction to universal shift coverage has a different proof below.

**[P, probabilistic existence proof]** In the exponent cycle Z/n, choose independent
Bernoulli(1/2) variables X_j for j=0,...,n/2-1 and include both 2j and 2j+1 when
X_j=1. The density tends to 1/2. Every nontrivial Fourier coefficient has mean zero
and is a sum of independent bounded terms, so a concentration bound and union
bound give maximum magnitude O(sqrt(n log n))=o(n) with probability tending to one.
But the number of adjacent included pairs is

    sum_j X_j + sum_j X_j X_(j+1) = (3/8+o(1))n,

not (1/4+o(1))n. Concentration of this count follows because changing one X_j
changes it by at most three. The example concerns translations in the exponent
cycle, hence rotations of the smooth domain. It is an analytic existence argument,
not a sampled or computed census.

### 82.3 The valid obstruction to covering every support by shift patterns

**[P, fixed pattern size, asymptotic]** Instead choose each coordinate independently
with probability alpha. For a pattern Sigma of s distinct shifts, the expected
number of starts is n alpha^s. Changing one membership bit changes this count by
at most s. Bounded-difference concentration and a union bound over at most n^s
patterns imply, for fixed s, that simultaneously for ALL such patterns

    r_Sigma(S)=n alpha^s+o(n)

with probability tending to one. This also holds simultaneously for any fixed
finite range of s. The support density is alpha+o(1). This proof does not claim
that every Fourier-uniform set has these correlations.

Combined with §62's interpolation threshold, whenever alpha^s<(1+s*rho)/(s+1)
by a fixed margin, these supports evade those shift covers. By §82.1 they can
nevertheless be exact noncoherent agreement sets on some pencils. Hence full
coverage cannot follow from a universal per-support shift lemma. This is not
a claim that every method using rotations fails or a finite prize-scale estimate.

### 82.4 The corrected closing-proof question

**[C, target only]** If one pencil has more than the allowed number of distinct
noncoherent challenges, must a sufficiently large part of its FULL witness graph
lie in algebraic families within the degree budget of §81 (or the general budget
of §50)? The quantifier over many challenges is essential. Neither Boolean support
energy nor one-support structure can supply that implication, by §82.1.

**Status.** Arbitrary-support realizability and the correction to Fourier uniformity
are proved. The random-support obstruction is an asymptotic existence proof with
fixed shift order, not a prize certificate. The global inverse statement is open.
The prize is not proved.

## 83. Eliminate the received pencil: the simultaneous compatibility matrix (2026-10-31)

### 83.1 Exact equations on the witness codewords alone

**[P]** Choose t>=2 DISTINCT finite challenges z_1,...,z_t and assigned polynomial
witnesses f_i of degree <k with agreement sets S_i of size >=A. At coordinate x put
I_x={i:x in S_i}, m_x=|I_x|. The existence of scalar received values u_x,v_x
consistent with these agreements is exactly the condition that the values f_i(x),
i in I_x, are affine functions of z_i. If m_x>=2 choose a,b in I_x. For each
i in I_x minus {a,b}, the independent local equations are

    (z_b-z_i) f_a(x)+(z_i-z_a) f_b(x)+(z_a-z_b) f_i(x)=0.     (83.1)

For m_x<=2 there is no equation. Conversely these equations allow one to recover
u_x,v_x coordinate by coordinate (with freedom when m_x<2). They impose agreement
on the selected sets; extra agreements elsewhere are permitted. Thus u,v are
eliminated exactly, not by a generic-position relaxation.

### 83.2 Projective tensor form

**[P]** Let V_z=span{(1,...,1),(z_1,...,z_t)} subset F_p^t and define

    C_x={lambda in F_p^t: supp lambda subset I_x,
                            sum_i lambda_i=sum_i z_i lambda_i=0},
    nu_k(x)=(1,x,...,x^(k-1)).

Then dim C_x=(m_x-2)_+, and the row space of (83.1) on all polynomial coefficients is

    R = sum_(x in D) C_x tensor span{nu_k(x)}
      subset V_z^perp tensor F_p^k.                          (83.2)

The kernel always contains the 2k-dimensional space f_i=g+z_i h. It contains ONLY
those affine families precisely when

    dim R=(t-2)k.                                           (83.3)

This follows from rank-nullity: the ambient coefficient space has dimension tk,
and V_z has dimension two because the challenges are distinct. Geometrically the
second tensor factor ranges over the rational normal curve at polygon vertices;
the first records the projective relations between challenges agreeing there.

### 83.3 The surplus and the missing rank theorem

**[P]** The number of local rows is

    C=sum_x (m_x-2)_+ >= sum_x m_x-2n >= tA-2n.

Subtracting the required rank (t-2)k gives a lower bound on the row surplus:

    C-(t-2)k >= t a-2(n-k).                                 (83.4)

At n=2^20,k=2^19,a=8193 this lower bound is positive already for t=128:
128*8193-2*524288=128. This is ONLY a row count. Local independence at each x
does not imply independence of their tensor rows across x. No rank conclusion
is drawn from this surplus, and no generic theorem is asserted at the split polygon.

**[P, consequence if full rank holds]** If (83.3) holds for actual witnesses,
they all lie on one affine codeword family. By §79, at most e+1 of the selected
distinct challenges can have the selected witness explain a noncoherent support.
In particular any collection of more than e+1 such witnesses necessarily gives
a rank-deficient matrix (83.2). Conversely a rank-deficient matrix alone does NOT
ensure many noncoherent challenges: the kernel may encode other degeneracies.

### 83.4 Where the smooth domain enters exactly

**[P]** Write each witness f_i(X)=g_i(X^2)+X h_i(X^2), with degrees bounded by
ceil(k/2)-1 and floor(k/2)-1 respectively. A relation lambda in C_x becomes

    sum_i lambda_i g_i(x^2)+x sum_i lambda_i h_i(x^2)=0.

At -x the sign changes, but the allowable relation space is C_(-x), which need
not equal C_x. Only relations in C_x intersect C_(-x) separate into even and odd
equations by addition and subtraction. The prime being split and odd makes this
operation valid and 2x invertible. The unmatched relation spaces must remain
coupled. Ignoring them would repeat the singleton-loss error at the matrix level.

**[C, direct core target]** Bound the number of challenge labels compatible with
large, noncoherent agreement sets by controlling the persistent rank defects of
(83.2) through this coupled descent. Neither full rank for all configurations nor
simple row-count genericity is a viable unproved assumption. The theorem needed
must quantify the defect and its associated affine or nonlinear witness families.

**Status.** The compatibility equations, tensor rank criterion, surplus, and exact
fold are proved by linear algebra. They expose the global arithmetic rank problem
without replacing it by an assumption of independence. The prize is not proved.
