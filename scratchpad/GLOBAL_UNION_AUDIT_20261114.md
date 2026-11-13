# Global support-union inequality: proof and obstruction

Working audit, not a banked result or a change to the scoreboard.
The prize is not proved. The subgroup construction below rederives the
repository's known two-term mechanism; no novelty is claimed.

Harness: `scratchpad/global_union_test_20261114.py` (stdlib; under a second
in this environment). [P] denotes the arguments below, not Lean verification.
[T] denotes exact finite enumeration; [M] denotes deterministic samples.

## 1. Quantifiers

Let C=RS[F,H,k], |H|=n, q=|F|, and u,v be arbitrary received words.
For s>=k+1, B_s(u,v) counts distinct gamma for which some S of size >=s
satisfies u+gamma*v in C|S but (u,v) not in (C|S)^2. This is the MCA
bad event from Proxigap/Agreement.lean, not merely line proximity.

## 2. A global inequality that is true [P]

    B_s(u,v) <= min(q, floor(C(n,k+1)/C(s-1,k))).             (U)

This requires distinct evaluation points, not smoothness or a split prime.
It is related to the seed counts B12-B13 in bridging_lemma.md, but the
argument here directly handles arbitrary u,v using only unambiguous seeds.

Proof. A (k+1)-set T on which v is not a degree-<k evaluation determines
at most one gamma with u+gamma*v in C|T. In fact exactly one: the quotient
F^T/(C|T) has dimension one, and the nonzero class of v is invertible as a
scalar direction. Call this the owner of T. Different owners have disjoint
seed sets.

For each bad gamma choose one witnessing S of size t>=s. On this S, v is
not in C|S: otherwise u=(u+gamma*v)-gamma*v would also be in C|S.
The t columns (1,x,...,x^(k-1),v(x)) have rank k+1, and every k columns
are independent by Vandermonde. At least C(t-1,k) of their (k+1)-subsets
are bases, by the lemma below. Every such subset is a seed owned by gamma.
Thus each bad gamma owns at least C(s-1,k) seeds, out of C(n,k+1) total.

Basis lemma. A rank-(k+1) collection of t vectors with every k independent
has at least C(t-1,k) bases. Induct on t. If there is a coloop (a vector
whose deletion lowers rank), adjoining it to any k of the others gives a
basis. Otherwise every deletion has rank k+1. Induction and double counting
bases across deletions give

    b*(t-k-1) >= t*C(t-2,k),

which is stronger than b>=C(t-1,k), since the ratio of these lower bounds
is t/(t-1). The base t=k+1 consists of a single basis.

Tests: all 625 ordered quotient pairs for (q,n,k)=(5,4,2) [T]; 256 sampled
pairs each for (17,8,4) and (97,8,4) [M], checking every s and all supports.
The harness also checks the seed lower bound inside every bad support found.

At n=2^20,k=n/2,s=k+8192, the raw right side of (U) has approximately
987517.10 bits. Hence after capping by q, it supplies only B_s<=q in the
prize field range. The counting proof works; it does not give prize safety.

## 3. A natural stronger test fails [T]

The previous discussion had not specified a quantitative global conjecture.
This audit tests the explicit random-constraint refinement

    B_s <= n + C(n,s)/q^(s-k-1).                            (R)

The added n permits a linear exceptional term; the second term treats each
constraint after the first as an independent field equation. This is a
testable candidate, not a previously established or endorsed theorem.

At q=65537, n=16, k=8, s=10, take u=X^10, v=X^8 on mu_16.
There are exactly 40 bad challenges, while (R) is about 16.12219.
The harness enumerates all C(16,10)=8008 supports. A support T works iff
e1(T)=0, with gamma=e2(T): the monic degree-10 difference must be its
locator, and the degree-9 coefficient must vanish. Since X^8 cannot agree
with a degree-<8 polynomial at ten points, no witness is jointly explained.

## 4. Backtracking the failed step, parametrically [P]

Let n=M*N, k=n/2, N>=4 a power of two, M>=1, and n divide q-1.
Take u=X^(k+M), v=X^k and s=k+M. Set r=N/2+1. For each r-element subset
A of mu_N, its pullback T under x->x^M has size Mr=s, with locator

    Q_A(X)=prod_{y in A}(X^M-y)
          = X^(k+M) - (sum A) X^k + terms of degree at most k-M.

At gamma=-sum A, u+gamma*v-Q_A is a degree-<k codeword agreeing on T.
No joint explanation is possible, since v=X^k agrees with a degree-<k
polynomial at at most k points. Thus B_s is at least the number of distinct
r-subset sums of mu_N. The extra M-1 leading coefficient equations vanish
identically, so they do not each cost a factor q^-1.

In characteristic zero put L=N/2 (even). The roots are the opposite pairs
{xi^i,-xi^i}, 0<=i<L, and 1,xi,...,xi^(L-1) are a rational basis.
An r=L+1 subset has a signed sum vector in {-1,0,1}^L with odd nonzero
weight w<=L-1. Every such vector occurs: fill the remaining r-w positions
with (r-w)/2 whole opposite pairs among the L-w zero coordinates.
Distinct vectors give distinct algebraic sums. Therefore the exact number is

    sum_{w odd} C(L,w) 2^w = (3^L-1)/2.

Split-prime fence. A nonzero difference of two such vectors has coefficients
in {-2,...,2}. Each conjugate has absolute value <=2L=N, so its nonzero
integer norm has absolute value <=N^L. If a prime p>N^L splits and the
difference vanished at one prime over p, p would divide this norm, impossible.
Consequently the same distinctness count holds at all such split primes.
This is a sufficient height bound, not a claim at every split prime.

Exact checks: quotient sizes N=4,8,16 give 4,40,3280 distinct challenges.
For N<=8 use p=65537; for N=16 use p=2^64-2^32+1, with the norm condition
and primality checked by the harness. These are lower bounds for the full
line count; only the n=16 exact census in section 3 claims equality for it.

Writing eta=(s-k)/n=1/N, the lower bound is

    B_s >= (3^(1/(2 eta))-1)/2.

Thus an upper bound with modest dependence on n must account for exponential
dependence on inverse capacity slack in regimes with certified distinctness.
This alone is not an upper bound, and mixed/reflection families in the current
notes prevent promoting this construction to a universal extremizer.

## 5. What remains open

(U) pays for all interpolation seeds. (R) tries to reduce that payment using
independent extra equations, but the parametric example makes those equations
identically zero while retaining many distinct gamma values.

A sufficient global proof must bound the number of distinct owners whose
seeds extend to large supports, allowing correlated extension events. The
existence of such an upper bound with useful constants is still open here.
This audit identifies the failed proof step; it does not replace it with an
unproved claim that the known subgroup family is extremal.
