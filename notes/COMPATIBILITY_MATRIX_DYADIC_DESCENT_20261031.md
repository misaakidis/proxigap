# Compatibility matrices: exact dyadic rank descent

Working note, 2026-10-31. Continues [RSB §83](RSB_SIMPLE_GLASSES_STARK_20261026.md#83-eliminate-the-received-pencil-the-simultaneous-compatibility-matrix-2026-10-31).
Claims marked [P] have the algebraic proofs below, not Lean verification. [C] denotes an
unproved target. No numerical safety bound or banked result is claimed. The prize is not proved.

## 1. The core matrix

Fix an odd prime p, n=2^m dividing p-1, D=mu_n in F_p, and t>=2 distinct challenges
z_1,...,z_t. Set

    W={lambda in F_p^t: sum lambda_i=sum z_i lambda_i=0}, r=dim W=t-2.
    C(I)={lambda in W: supp lambda subset I}.

For agreement sets S_i subset D let I_x={i:x in S_i}, C_x=C(I_x), and
nu_k(x)=(1,x,...,x^(k-1)). The compatibility row space is

    R_k = sum_(x in D) C_x tensor span{nu_k(x)} subset W tensor F_p^k.

**[P]** The witnesses f_i of degree <k satisfy these rows exactly when their values
on I_x are affine in z_i at every x. The received values u_x,v_x can then be recovered
at each coordinate. The kernel contains f_i=g+z_i h, a space of dimension 2k; it equals
that space iff rank R_k=rk. Define the rank defect Delta_k=rk-dim R_k.
This is RSB §83's criterion; the question is how Delta_k behaves under folding.

## 2. Pairwise sum and intersection of challenge relations

Choose one x above each y=x^2 in mu_(n/2). Put

    A_y=C_x, B_y=C_(-x), K_y=A_y intersect B_y, S_y=A_y+B_y.

**[P]** K_y=C(I_x intersect I_(-x)). This follows directly from support restrictions.

**[P]** If |I_x|,|I_(-x)|>=2 and b=|I_x intersect I_(-x)|, then

    codim_(C(I_x union I_(-x))) S_y = max(0,2-b).               (2.1)

Proof: distinct challenges imply dim C(I)=(|I|-2)_+. Apply the dimension formula
for a sum, using the preceding intersection identity, and subtract from
|I_x union I_(-x)|-2. In particular, when b>=2,

    S_y=C(I_x union I_(-x)), K_y=C(I_x intersect I_(-x)).       (2.2)

Geometrically two common challenge labels determine the affine function, so the
two local affine-consistency systems glue on their union. With one common label
one compatibility condition remains missing; with none, two remain missing.
When either set has size <2 use the dimension formula directly, not (2.1).

## 3. The full fold, including cancellations between different pairs

Let k_0=ceil(k/2), k_1=floor(k/2), and split polynomial coefficients into even and
odd parts. Define the input space E=direct_sum_y (A_y direct_sum B_y), and maps

    P:E -> W tensor F_p^(k_0),
      P((lambda_y,mu_y)_y)=sum_y (lambda_y+mu_y) tensor nu_(k_0)(y),
    Q:E -> W tensor F_p^(k_1),
      Q((lambda_y,mu_y)_y)=sum_y x(lambda_y-mu_y) tensor nu_(k_1)(y).

**[P]** Up to coefficient reordering, R_k=image(P,Q). This is the identity
f(x)=g(y)+x h(y), f(-x)=g(y)-x h(y), applied to every row. No relation is discarded.
Consequently

    dim R_k = dim image P + dim Q(ker P).                     (3.1)

Proof: project image(P,Q) to its first component. Its image is image P and its
kernel is {0} direct_sum Q(ker P). Apply rank-nullity.

Define smaller-domain row spaces

    R_sum = sum_y S_y tensor span{nu_(k_0)(y)},
    R_int = sum_y K_y tensor span{nu_(k_1)(y)}.

Then image P=R_sum and R_int subset Q(ker P). For the inclusion choose
lambda_y=v, mu_y=-v for v in K_y; P=0 and Q=2x v tensor nu_(k_1)(y).
The factors 2x are invertible at the split odd prime.

Define the nonnegative integer

    omega = dim(Q(ker P)/R_int).

**[P, exact rank recursion]**

    dim R_k = dim R_sum + dim R_int + omega,
    Delta_k = Delta_sum + Delta_int - omega,                 (3.2)

where Delta_sum=r*k_0-dim R_sum and Delta_int=r*k_1-dim R_int.
Thus the sum/intersection recursion is always an upper bound on the parent defect;
the cross-pair cancellation term omega improves it. Setting omega=0 without proof
can discard precisely the extra compatibility sought in RSB §§70--83.

All statements also allow k_1=0, with the odd coefficient space interpreted as zero.

## 4. An explicit description of the extra term

For sigma in S_y choose lambda in A_y, mu in B_y with sigma=lambda+mu and define

    T_y(sigma)=x(lambda-mu) mod K_y in W/K_y.

**[P]** This is well-defined and linear. Two decompositions differ by
(lambda,mu) -> (lambda+v,mu-v) with v in K_y, changing the expression by 2xv.

Let

    Z_even=ker[direct_sum_y S_y -> W tensor F_p^(k_0),
                        (sigma_y) -> sum_y sigma_y tensor nu_(k_0)(y)].

For an element of Z_even, choose any representatives of T_y(sigma_y) in W and map it to

    sum_y T_y(sigma_y) tensor nu_(k_1)(y) mod R_int.           (4.1)

**[P]** The image of (4.1) is exactly Q(ker P)/R_int, so its dimension is omega.
Choices alter the sum by R_int. Every input in ker P supplies such a tuple sigma;
conversely each tuple can be decomposed locally to give an input in ker P.
This proves both inclusions. Changing a square-root representative x to -x swaps
A_y and B_y and leaves this construction unchanged.

This is a concrete matrix whose rank can be studied; omega is not an unspecified
error term or an independence assumption.

## 5. Why this is more than the singleton-support fold

**[D]** The earlier single-support descent separated occupancies and orientations.
Here the folded objects are spaces of relations BETWEEN challenges. A pair with
two common labels admits exact union/intersection gluing by (2.2), and relations
from distinct pairs can cancel in the even channel while surviving in the odd
channel. Their surviving rank is omega.

This gives two possible sources of a full-rank theorem: large ranks of R_sum and
R_int, and a lower bound for omega when these ranks are insufficient. A proof need
not classify individual supports, which is impossible by RSB §82.1.

**[D, limitation]** Even when (2.2) holds everywhere, union and intersection supports
do not both preserve the original agreement threshold. For each challenge, the
numbers of pair-unions and full pairs add to |S_i|; the full-pair count can be small.
Therefore (3.2) is an exact rank identity, not an induction proving safety by itself.
After a fold, arbitrary subspaces S_y,K_y can also occur; one must retain this
generality rather than assume all descendants are coordinate-supported C(I).

## 6. The next concrete proof obligation

**[C]** Use the large total agreement sum_i |S_i|>=t(k+a) to bound the persistent
defect in (3.2), including the explicit map (4.1), in a way that forces many
witnesses into families satisfying the degree budget of RSB §81 or §50.
The known attacks rule out an unconditional assertion of full rank for every
configuration. A useful theorem must distinguish defects carrying many genuinely
different challenge witnesses from defects describing coherent families.

**[D]** The first symbolic question is whether deficient R_sum and R_int force a
large image of (4.1), except for a describable common algebraic structure. This is
the exact point where the two channels can compensate for one another. Merely
assuming that they are independent would be circular.

**Status.** Sections 1--4 give exact algebraic identities at the split prime.
The rank-defect recursion and its correction map are proved on paper. The lower
bound on that correction needed for safety is open. The prize is not proved.

## 7. At k=2, zero correction means one common linear extension

Here k_0=k_1=1. Set S=sum_y S_y and K=sum_y K_y, and write
bar T_y:S_y -> W/K for the map of §4 followed by the quotient W/K_y -> W/K.

**[P]** omega=0 if and only if there exists one linear map T:S -> W/K such that
T|S_y=bar T_y for every y.

Proof: the addition map pi:direct_sum S_y -> S has kernel Z_even. The map
q((sigma_y))=sum_y bar T_y(sigma_y) vanishes on ker pi precisely when it factors
through pi. By §4, its image on ker pi has dimension omega. This proves both
directions. More generally omega is exactly the dimension of the obstruction
to making these prescribed local maps into one common linear map.

Thus zero correction is a concrete extension condition, not an informal claim
that the two channels happen to align.

## 8. Distinct squared vertices force a rank gain

The following is a nonzero lower bound for the correction mechanism. Its full-sum
hypothesis is explicit; it is not asserted for every witness configuration.

### 8.1 Algebraic separation of square-root operators

**[P]** If U,V are endomorphisms of an r-dimensional space with
U^2=y I, V^2=z I and y!=z, then

    rank(U-V) >= ceil(r/2).                                  (8.1)

Proof: with D=U-V,

    D U + V D = U^2-V^2 = (y-z) I.

The two terms on the left each have rank at most rank D. Since y-z is nonzero,
r<=2 rank D. No commutativity, real inner product, or spectral ordering is used.

### 8.2 Application to two folded pairs with full local sums

**[P]** Suppose k=2 and two distinct folded vertices y,z satisfy
S_y=S_z=W. Let K_all=sum_w K_w and kappa=dim K_all. Then

    omega >= max(0,ceil(r/2)-kappa),
    dim R_2 >= r+max(kappa,ceil(r/2)),
    Delta_2 <= r-max(kappa,ceil(r/2)) <= floor(r/2).           (8.2)

Proof: since A_y+B_y=W, choose a decomposition
W=A_y^0 direct_sum K_y direct_sum B_y^0 with
A_y=A_y^0 direct_sum K_y, B_y=B_y^0 direct_sum K_y. Define U_y to be +x on
A_y^0 and K_y, and -x on B_y^0, where x^2=y. Then U_y^2=y I, and U_y represents
T_y modulo K_y: assigning the intersection to either sign changes only K_y.
Construct U_z similarly.

The tuple with sigma at y and -sigma at z belongs to Z_even. Its image under
(4.1) is (U_y-U_z)sigma modulo K_all. Therefore

    omega >= rank(U_y-U_z)-kappa >= ceil(r/2)-kappa.

Also R_sum=W and R_int=K_all because both coefficient blocks have size one.
Insert this into (3.2) to obtain (8.2). This proves the bound even when the
local intersections are different and nonzero. Additional pairs can only add rows.

**[D]** On a split polygon the hypotheses y!=z and x^2=y are automatic for two
distinct antipodal pairs. For original coordinate-supported relation spaces, a
sufficient condition for S_y=W is that the two membership sets cover all challenge
labels and share at least two labels, by (2.2). This is a sufficient condition,
not a consequence of the overall agreement threshold.

### 8.3 Why the gain is not automatically full rank

**[P]** The half-rank bound is sharp for abstract two-pair relation spaces. In
dimension two take

    U_y=[[0,y],[1,0]], U_z=[[0,z],[1,0]], y!=z.

Their squares are yI and zI, but U_y-U_z has rank one. If y,z are nonzero squares
in an odd field, each operator has eigenspaces for its two distinct square roots.
Take those as A_y,B_y and A_z,B_z. Their sums are W and their intersections zero.
The two graph row spaces then have total dimension 2+1=3, not 4.
This example concerns the general subspace-valued recursion, not a claimed
realization by initial coordinate-supported C(I) for a particular witness graph.

## 9. Consequence for further descent

**[D]** There is now an actual compensation inequality at the first nontrivial
coefficient dimension: two full-sum pairs halve the possible defect. The source
is the difference of squared polygon vertices, through DU+VD=(y-z)I. It survives
unchanged at the split prime and does not require importing complex positivity.

The next problem is to generalize this to the evaluation-weighted maps in §4
when k_0,k_1>1, or to show enough full-sum configurations persist at terminal
levels. Neither follows from the present proof. Descendant relation spaces can
be arbitrary, and threshold loss under intersections remains an obstacle.

**Status.** The common-extension characterization and (8.1)--(8.2) are proved
algebraically. They provide a conditional rank gain, not the global counting
theorem. The prize is not proved.

## 10. Rethink: a common operator and separated eigenspaces

### 10.1 Zero correction has an exact global classification when K=0

Assume k=2 and K=sum_y K_y=0. No full-sum hypothesis S_y=W is imposed.

**[P]** omega=0 if and only if the sum of the S_y is a direct sum.

Proof: if omega=0, §7 gives one operator T:S -> W restricting to T_y on S_y.
Since K_y=0, S_y=A_y direct_sum B_y and T_y acts as +x on A_y and -x on B_y.
It preserves S_y, so T maps S into S and T^2 acts as yI on S_y. Distinct y are
distinct field elements. Eigenspaces of T^2 for distinct eigenvalues are linearly
independent, proving directness. Conversely, on a direct sum the local operators
define a common operator, so §7 gives omega=0.

Equivalently, all the original spaces C_x are independent eigenspaces with
distinct eigenvalues x. In particular

    omega=0 and K=0 imply sum_x dim C_x <= r.                 (10.1)

This is a structural classification of the zero-correction case for arbitrary
relation spaces, not just the two full-sum pairs of §8.

### 10.2 Nonzero correction as a common operator modulo an error space

**[P]** Still at k=2, put S=sum_x C_x and H=Q(ker P) subset W, h=dim H.
Then h=dim K+omega, and there exists a linear operator T:W -> W such that

    (T-xI) C_x subset H for every x in D.                    (10.2)

Proof: view P as addition on direct_sum_x C_x, and Q as weighted addition with
weights x. Modulo H the latter factors through P. Lift this map S -> W/H to
S -> W, then extend linearly to W. Equation (10.2) follows. Conversely, any
operator satisfying (10.2) forces Q(ker P) subset H, so the smallest possible
error-space dimension is exactly h.

For any such operator, dim C_x<=h+dim ker(T-xI), by restricting T-xI to C_x.
The kernels for distinct x are independent, so

    sum_x dim C_x <= n h+r,
    h >= max(0,ceil((sum_x dim C_x-r)/n)).                    (10.3)

This is a universal quantitative bound, but it can be too weak for the prize.
It pays the same error dimension h separately at all n vertices.

### 10.3 The genuine inverse question

**[D]** The right geometric question is now whether a small error space H in
(10.2) must be reused in a structured way. Let U be the smallest T-invariant
subspace containing H, namely span{H,TH,...,T^(r-1)H}. On W/U, the images of
the C_x are honest eigenspaces with distinct eigenvalues. Thus all failure of
spectral independence is confined to U. This follows by quotienting (10.2).

**[C]** A closing argument could bound the growth of H+TH+... using the actual
coordinate-supported challenge relations and agreement budget, and identify the
slow-growth case with controlled witness families. Neither small dim H nor the
mere existence of U proves this: U can be all W even when dim H=1. A cyclic
operator with a cyclic vector gives that obstruction immediately.

**[D]** Hence a valid missing lemma must exploit the incidence structure of C_x,
not arbitrary operators. The arbitrary-subspace recursion alone cannot justify
the desired growth-versus-structure assertion. The zero-error classification is
proved; the quantitative inverse theorem with the necessary incidence hypotheses
remains open. The prize is not proved.

## 11. The joint structure: split evaluation algebra and the RS degree filtration

### 11.1 Splitting gives exact projectors, not generic position

**[P]** Let A=F_p[X]/(X^n-1). Since p does not divide n and all roots lie in F_p,
evaluation identifies A with F_p^D. For x in D the primitive projector is

    e_x(X)=(1/n) sum_(j=0)^(n-1) (X/x)^j.

At y in D it equals 1 if y=x and 0 otherwise, by the finite geometric series.
Thus e_x e_y=0 for x!=y, e_x^2=e_x, and sum_x e_x=1. Every support E has its own
projector sum_(x in E)e_x. In particular splitting does not restrict arbitrary
supports to subgroup unions: every subset gives an idempotent.

**[P]** RS_k is the degree filtration P_<k inside A. A nonzero element of P_<k
cannot be supported on fewer than n-k+1 vertices, by the polynomial root bound.
This is the basic incompatibility between coordinate sparsity and degree sparsity.
The compatibility matrix asks for a simultaneous version involving many witnesses.

### 11.2 Two operators relate the polygon and the degree filtration

Choose omega of order n. Let M f=Xf modulo X^n-1 and R f(X)=f(omega X). Then

    R M = omega M R,    M^n=R^n=I.                           (11.1)

**[P]** There is no nonzero proper subspace of A invariant under BOTH M and R.
In the monomial basis R has the n distinct eigenvalues omega^j. Any R-invariant
subspace is a sum of its eigenlines (spectral projectors are polynomials in R).
M moves those eigenlines cyclically and transitively. A subset of eigenlines
closed under M is therefore empty or all of them.

The code P_<k is R-invariant, while multiplication M increases its degree by one
until the end of the filtration. On the vertex side R permutes vertices and M
acts diagonally. Smoothness supplies the nested subgroups generated by powers
of R; splitting supplies the distinct eigenvalues and the invertible Fourier map.

### 11.3 The missing condition cannot be replaced by invariance without proof

**[D]** The common-operator defect H of §10 is a subspace of the CHALLENGE-relation
space W, not of A. No intertwining map has been constructed carrying it to a
subspace invariant under M and R. Also rotating a witness rotates the received
words u,v; an arbitrary received pencil need not be invariant under this rotation.
Thus (11.1) cannot be applied as if every witness generated its whole rotation
orbit on the same pencil. Doing so would introduce the missing hypothesis silently.

**[C, concrete structural target]** A useful theorem could convert many compatible
challenge witnesses into a controlled defect of invariance under these operators,
and then bound that defect using the degree filtration and the subgroup tower.
The exact invariance theorem above is elementary; the conversion from agreement
incidences to controlled invariance is unproved. Even small boundary under the two
operators need not mean a subgroup pattern: P_<k itself is R-invariant and has
only one extra dimension after multiplication by X.

**Status.** The projectors, commutation relation, and common-invariance theorem are
proved at the split prime. They specify the joint algebraic structure available;
they do not establish the additional condition needed by §10. The prize is not proved.

## 12. Both tensor factors are Reed--Solomon: Gale coordinates for the challenges

Put N(Z)=prod_i (Z-z_i) and, for each column x, the challenge-side error locator
E_x(Z)=prod_(i not in I_x) (Z-z_i).

**[P]** W={(c(z_i)/N'(z_i))_i : deg c<=t-3}, and under this identification

    C_x = E_x(Z) * F_p[Z]_(<m_x-2),
    R_k = sum_x E_x(Z) F_p[Z]_(<m_x-2) tensor nu_k(x)
        subset F_p[Z]_(<t-2) tensor F_p[X]_(<k).                 (12.1)

Proof: by Lagrange interpolation, sum_i g(z_i)/N'(z_i) is the Z^(t-1) coefficient
of g when deg g<=t-1. For g=c, Zc with deg c<=t-3 it vanishes, so the vectors
lie in W. The weights 1/N'(z_i) are nonzero and the map c -> vector is injective,
so dimensions match (t-2). A vector is supported on I_x iff c vanishes at every
z_i with i not in I_x, i.e. iff E_x divides c.

**[D]** W is the dual of RS_2 on the challenges, a generalized RS code. The
compatibility matrix is therefore an incidence structure between two RS codes:
the challenge line in the Z direction and the polygon code in the X direction.
In the Z direction the condition is divisibility by an error locator; in the X
direction it is evaluation. Section 13 makes the two directions symmetric.

## 13. The defect is the superabundance of the error incidences

Let G={z_i} x D be the grid, Gamma={(z_i,x): x in S_i} the agreement incidences,
and E=G minus Gamma the error incidences. For a finite point set P and a bidegree
(a,b) let h_P(a,b)=|P|-rank[Z^i X^j evaluated on P, i<=a, j<=b]. This counts the
conditions that P fails to impose independently on curves of bidegree (a,b).

**[P, exact defect identity]**

    Delta_k = h_E(t-3, n-k-1) - sum_x (2-m_x)_+ .              (13.1)

Proof: let M_Gamma be the t x n matrices supported on Gamma whose columns lie
in W. Then dim M_Gamma=sum_x dim C_x=:C. The map M -> sum_x M(.,x) tensor nu_k(x)
has image R_k. Its kernel consists of those M whose rows are orthogonal to every
nu_k(x)-evaluation, i.e. lie in RS_k(D)^perp. On mu_n,
RS_k^perp={(x g(x)) : deg g<n-k}, because sum_(x in mu_n) x^j=0 for 0<j<n.
Hence, by §12, the kernel is the tensor code W tensor RS_k^perp restricted to
support in Gamma:

    {(x B(z_i,x)/N'(z_i)) : deg_Z B<=t-3, deg_X B<=n-k-1, B=0 on E}.

The weights are units, so the kernel has dimension (t-2)(n-k)-|E|+h_E.
Substitute |E|=tn-sum m_x and C=sum m_x-2n+sum(2-m_x)_+ into rank-nullity.
This gives dim R_k=(t-2)k+sum(2-m_x)_+-h_E, which is (13.1).

Scratch check (exact arithmetic over F_97, n=16; harness owed): 700 random
configurations with k in {2,3,4,6,8}, t in 3..8 and half of the supports
+-symmetric gave 0 mismatches between the rank of R_k and (13.1).

**[D, reading]** The received pencil and the witnesses have both been eliminated.
What remains is a set of points on the quadric P^1 x P^1 lying on t horizontal
and n vertical rulings, and one box of monomials of size (t-2) x (n-k). Each row
has at most e=n-k-a<n-k error points, so each row on its own imposes independent
conditions. Each column with m_x>=2 has at most t-2 points, so it does too.
A positive defect is therefore a JOINT dependence across both directions. This
is the classical question whether points impose independent conditions on a
linear system.

**[D, why not plain Cayley--Bacharach]** G is a complete intersection of
type (t,0),(0,n). Naive liaison would make the residual system the bidegree
(1,k-1) forms g(X)+Zh(X). The exact orthogonal complement of W tensor RS_k^perp
is larger: RS_2(z) tensor F^n + F^t tensor RS_k, a staircase whose Z-affine part
has UNRESTRICTED X-degree. That extra part is exactly the received pencil u+Zv,
and dually

    Delta_k = dim{psi in RS_2(z) tensor F^n + F^t tensor RS_k : psi=0 on Gamma}
              - sum_x (2-m_x)_+ .                              (13.2)

The textbook duality would delete precisely the pencil; (13.1)--(13.2) keep it.
This is the H^1 correction of P^1 x P^1 in negative bidegree.

## 14. Two Lagrange bounds visible only in the error form

**[P, row bound]** Let e_(1)<=e_(2) be the two smallest row error counts. Then

    Delta_k <= e_(1)+e_(2)-sum_x (2-m_x)_+ <= 2e.              (14.1)

Proof: keep the t-2 rows other than these two. Lagrange interpolation in Z
identifies bidegree (t-3,n-k-1) forms restricted to those rows with the direct
sum of F[X]_(<n-k), one copy per row. Fewer than n-k points on a row impose
independent conditions. So the rank on E is at least |E|-e_(1)-e_(2).

**[D]** The row surplus (83.4) grows linearly in t, but the defect never exceeds
the errors of two challenges. Two challenges pin the pencil off their error
sets, and every further challenge is a check against it. Any growth of
noncoherent challenges must therefore be paid for by a defect of size at most 2e
per selected family, not one that scales with t.

**[P, column bound]** For the k columns K of largest multiplicity,

    Delta_k <= (t-2)k - sum_(x in K) (m_x-2)_+ .               (14.2)

Proof: the same argument in X, keeping the other n-k columns. In particular, k
columns where every challenge agrees force Delta_k=0. Scratch check: 0 violations
of (14.1), (14.2) in 400 random configurations; the bounds were attained in 173
and 221 of them respectively.

## 15. The subgroup attack is a curve on the quadric

**[P, containment bound]** If Y is a curve of bidegree (alpha,beta) with
alpha<=t-3 and beta<=n-k-1, then every Y*B' with B' of bidegree
(t-3-alpha,n-k-1-beta) vanishes on E intersect Y. Since h is nondecreasing
under adding points,

    h_E(t-3,n-k-1) >= |E intersect Y| - [alpha(n-k)+beta(t-2)-alpha*beta].   (15.1)

**[P, the coset family]** Let d|n, let the challenges be t elements of mu_(n/d),
and let the errors of challenge z be the coset fiber {x: x^d=z}. Then E lies on
Y={Z=X^d}, which has bidegree (1,d) and |E|=td. Every m_x=t-1>=2, so (15.1) gives

    Delta_k >= 3d-(n-k),                                       (15.2)

independent of t. For t=n/d the witnesses are explicit. On the grid, X^n=1 and
z^t=1, so

    chi(Z,X) = (Z^t-X^n)/(Z-X^d) = sum_(j=0)^(t-1) Z^j X^(d(t-1-j))

equals t z^(t-1) at x^d=z and 0 elsewhere. Take u=X^(d(t-1)), v=X^(d(t-2)) and
f_z=-sum_(j>=2) z^j X^(d(t-1-j)). Then u+zv-f_z=chi(z,.) vanishes exactly off
the fiber, and deg f_z=d(t-3)<k iff 3d>n-k. This is the same threshold as (15.2).

Scratch check: for Z=X^d with d in {2,4}, all 3<=t<=n/d and all admissible k
at n=16, Delta_k EQUALS 3d-(n-k). For Z^2=X^d (bidegree (2,d)), equality holds
whenever t>=4. At t=3 the defect exceeds the bound because the chosen rows +-z
share a fiber, which places E on a smaller curve.

**[P, which curves can matter]** Suppose (15.1) is to be positive for a curve
with alpha<t-2. Each row contributes at most min(beta,e) points of E
intersect Y. A two-case computation then shows that 2e>alpha*a is necessary:

    alpha < 2e/a.                                              (15.3)

At n=2^20, k=2^19, a=8193, e=516095 this gives alpha<=125. That is the same
order as the t=128 at which (83.4) first becomes positive. The Z-degree of a
containing curve is capped by the same rung arithmetic as the row surplus.

**[D, where the smooth domain enters]** Y={Z=X^d} meets every row z in mu_(n/d)
in d points, and ALL of them lie in the polygon. A curve can contribute to (15.1)
only if its fibers over many rows lie entirely inside D. A generic rational
function of degree beta has a fiber inside D over essentially no row. On mu_n,
X -> X^d (and its compositions) has complete fibers everywhere. This is the
geometric form of "subgroup structure".

## 16. Intuition for the closing proof

**[D]** By (13.1), safety is a statement about point sets on a ruled quadric:
error incidences whose rows are sub-capacity must impose nearly independent
conditions on (t-3,n-k-1) forms, except where they lie on curves with complete
fibers in mu_n. I expect the proof to have three steps. Each step corresponds to
an existing item in the repository.

1. **Superabundance forces a curve (geometric, prime-uniform).**
   **[C, (CB-grid)]** If E is contained in {z_i} x mu_n with at most e<n-k points
   per row and h_E(t-3,n-k-1)>H, then a subset of E of size growing with H lies
   on a curve of bidegree (alpha,beta) with alpha<2e/a, satisfying (15.1).
   - This is a Castelnuovo lemma for the quadric. On P^2: if 2d+2 points fail on
     degree-d curves, then d+2 of them are collinear (Castelnuovo; Ellia--Peskine
     for longer ranges). The bigraded theory of points on grids of rulings
     (separators, ACM sets in P^1 x P^1: Guardo--Van Tuyl) is the nearest
     literature. Neither the source nor the range has been checked here.
   - This step is linear algebra on the grid, so a proof would hold at every prime.
   - (14.1) is its trivial case: with no curve at all, the defect is still at most 2e.

2. **A curve with complete fibers is a pullback (arithmetic; Conjecture B).**
   - If Y has complete fibers in mu_n over t rows, its fiber correspondence
     {(x,x'): same row} is a curve in G_m x G_m containing at least t*beta*(beta-1)
     off-diagonal points of mu_n x mu_n. These are TORSION points.
   - Over C, Lang/Manin--Mumford for G_m^2 forces such a curve to be a union of
     torsion cosets x'=zeta x unless it is small: Beukers--Smyth bound non-coset
     curves by 22 times the area of the Newton polygon. A component x'=zeta x means
     Y is invariant under X -> zeta X, so Y is pulled back along X -> X^(ord zeta).
   - Over F_p every point of G_m^2 is torsion, so this step can fail only through
     accidents at the split prime. This is Conjecture B in Lang form, with the same
     height-versus-1/p gap as §§68--69 of the RSB note.

3. **A pullback is a fold (structural; Conjecture A).** Write
   B(Z,X)=B_0(Z,X^2)+X B_1(Z,X^2). An error pair {(z,x),(z,-x)} becomes a double
   point, B_0=B_1=0 at (z,x^2). A single error becomes one twisted condition,
   B_0+xB_1=0. This is the dual of §3: double points correspond to the
   intersection channel and twisted points to the sum channel. omega measures the
   superabundance created by the twisted points. Pulled-back curves halve
   cleanly, so the structured families are counted one level down. That is the
   existing subgroup/fold census.

**[D, what this buys]** The three open ingredients separate by place:
(CB-grid) is geometric and should hold at every prime; the torsion step is the
only arithmetic input; the fold is the existing census. Nothing here proves any
of them.

The first concrete tasks:
- harness (13.1), (14.1), (14.2) and (15.2);
- search for the smallest superabundant E at n=16 that lies on NO curve
  satisfying (15.1). Such a set would refute (CB-grid) in its simplest form, or
  point to the right range.

**[M, scratch probe]** At n=16, k=8, uniformly random error sets with every row
of size exactly e were never superabundant:
- (a,e,t)=(3,5,8): 0 of 600 per prime;
- (a,e,t)=(4,4,6): 0 of 1500 per prime;
- primes tested: the ten primes p ≡ 1 mod 16 from 97 to 2113.

Both settings have positive row surplus (83.4). A positive defect therefore needs
more than one coincidence, which is rarer than 1/p. At this size, every
superabundance observed came from a curve. This is evidence for the shape of
(CB-grid), not for its range.

**Status.** (12.1), (13.1), (13.2), (14.1), (14.2), (15.1)--(15.3) are proved by
linear algebra and checked exactly on scratch configurations; their harnesses
are owed. (CB-grid) and the torsion step are conjectures. The prize is not proved.

## 17. Pattern, coordinates, and the exact fold of the error form

### 17.1 The identity does not use the polygon; separate pattern from coordinates

**[P]** (13.1) holds for every evaluation set D of distinct points. For general D,
RS_k(D)^perp is a weighted RS code of dimension n-k with unit weights, and the
proof of §13 goes through unchanged. Hence Delta_k depends on D only through the
COORDINATES of the error points E, and on the witnesses only through the PATTERN
of E. Specialization can only lower a rank, so

    h_E = h_E^gen + (coordinate excess),     h_E^gen >= max(0,|E|-(t-2)(n-k)),

where h_E^gen is the value at algebraically independent z_i, x.

Scratch check: the coset pattern of §15 (rows = disjoint d-sets), with random
coordinates over F_1000003 and with mu_16 over F_97.
- At t=3 both equal 3d-(n-k). This is the pure count: three rows against one row
  of X-capacity.
- For t>=4 the generic value FALLS to the count max(0,td-(t-2)(n-k)), while mu_16
  keeps 3d-(n-k) for every t.

**[D]** Hence the part of the subgroup defect that persists in t is entirely a
coordinate coincidence, not a property of the incidence pattern. In the prize
range the count term is zero (t>=128), so ONLY coordinate excess can matter.
This is the precise sense in which §16 step 1 is geometric and step 2 arithmetic.

### 17.2 The exact fold of a pulled-back error set

Let d|n with p not dividing d, let pi(x)=x^d map mu_n onto mu_(n/d), and suppose
E=pi^(-1)(E'), i.e. every row's error set is a union of full fibers. Set
b=n-k-1 and, for 0<=r<d,

    b_r=floor((b-r)/d),    k_r=n/d-1-b_r     (so sum_r k_r=k by Hermite's identity).

**[P, fold identity]**

    h_E(t-3,b) = sum_(r<d) h_(E')(t-3,b_r),
    Delta_k(E) = sum_(r<d) Delta_(k_r)(E').                        (17.1)

Proof: write B(Z,X)=sum_(r<d) X^r B_r(Z,X^d) with deg_W B_r<=b_r. On a fiber
c^(1/d)*mu_d, the matrix (x^r) indexed by x in the fiber and r<d is a diagonal
matrix times the character table of mu_d, hence invertible since p does not
divide d. So B vanishes on a full fiber iff every B_r vanishes at the folded
point. The space of forms splits into d channels and the point conditions
respect the splitting. The multiplicities m_x are constant on fibers, so the
correction term of (13.1) is d times the folded one, once per channel.

Scratch check: 219 random pullback patterns at p=97, n=16, d in {2,4},
3<=t<=7, all k, folded rows of random size below capacity: 219 exact.

**[P, corollary for §3]** For d=2 and a pulled-back pattern, I_x=I_(-x), so
S_y=K_y=C_x. Then (17.1) and (3.2) together give omega=0. Cross-pair
cancellation occurs only on patterns that are NOT unions of +-pairs. The
cancellation term of §3 measures exactly the departure from a pullback.

**[D]** The fold is self-similar: n'=n/d, e'=e/d, a' is about a/d, while t and the
Z-degree t-3 are unchanged. The curve-degree cap 2e/a of (15.3) is invariant
under the fold. A pulled-back attack is the SAME problem one level down, with
the k split into d channel dimensions k_r. Pulling back neither creates nor
removes difficulty.

### 17.3 Closed form for one coset per row: the defect is a cross-ratio coincidence

Take E'_i={c_i} (a single folded point per row), with distinct c_i and t>=4.
Write mu for the dimension of the space of bidegree (1,1) forms
l_0(Z)W-l_1(Z) vanishing at the t points (z_i,c_i).

**[P]**

    h_(E')(t-3,b') = t (b'<0),  2 (b'=0),  mu (b'=1),  0 (b'>=2).     (17.2)

Proof: by §12 a dependency among the point functionals is lambda in F^t with
(lambda_i c_i^j) orthogonal to RS_(t-2)(z) for every j<=b'. That is,
lambda_i c_i^j=w_i l_j(z_i) with l_j affine and w_i=1/N'(z_i).
- j=0 gives lambda_i=w_i l_0(z_i), which is free for b'=0 (dimension 2).
- j=1 gives c_i l_0(z_i)=l_1(z_i): exactly a (1,1) form through the points, and
  the map to lambda is injective since t>=3.
- j=2 additionally gives l_1^2-l_0 l_2=0 at t>=3 points, hence identically.
  Then either l_1 is a constant multiple of l_0, which forces at least t-1 equal c_i,
  or l_0 is constant, which forces all c_i equal. Both contradict distinctness.

A reducible (1,1) curve holds at most 2 of the points. So for t>=4, mu=1 iff
c_i=M(z_i) for one Moebius map M, and mu=0 otherwise.

With n-k=qd+s, 0<=s<d, channels r<s have b_r=q and the rest q-1. Since every
m_x=t-1>=2, (17.1)--(17.2) give the complete answer for coset patterns:

    q>=3:  Delta_k=0
    q=2:   Delta_k=(d-s) mu
    q=1:   Delta_k=s mu+2(d-s).                                     (17.3)

All runs of §§15 and 17.1 agree with (17.3):
- curve, Moebius-transformed and full-cycle-shifted challenges have mu=1;
- random challenges have mu=0;
- d=2, t>=5, n-k=3 gives 2 from the starved odd channel. These are the 9 cases
  where the single-curve containment bound fell short. The starved channel is
  the missed term.

**[D]** Two mechanisms, both classical:
- A channel with b_r=0 has no X-freedom, so two challenges always remain free
  (cost 2).
- A channel with b_r=1 is superabundant iff the challenges are a PROJECTIVE IMAGE
  of the coset labels: equal cross-ratios of (z_1,...,z_t) and (c_1,...,c_t) on P^1.
  This is the Pappus/Moebius condition, and §15's Z=X^d is the case M=id.

**[P, consequence]** Single-coset patterns need q<=2, i.e. d>(n-k)/3, so
t<=n/d<3n/(n-k). At rate 1/2, t<=4. Such patterns never carry many challenges.
Any family of many noncoherent challenges must have several fibers per folded
row, which by (17.1) is the general problem one level down.

### 17.4 Full-domain primes: the torsion step genuinely fails

97 is not a Fermat prime (97=3*2^5+1). What is special is the INDEX (p-1)/n.
When it is 1, e.g. the Fermat prime p=17 with n=16, D=F_p^* and every split
polynomial without the root 0 has all its roots in D.

**[M, scratch]** Z=X^2+X is not a pullback along any X^d. At p=17, n=16, seven
rows z have their full fiber {x^2+x=z} inside D. For every t in 3..7 and
k in {11,12,13}, Delta_k=6-(n-k), the curve value, against count 0 once t>=6.
At p=97 and p=193 the same curve has no complete-fiber row.

**[D, heuristic count for step 2]** A fixed curve with fibers of degree beta has
a complete fiber in mu_n over about p(n/p)^beta/beta! rows. Over the
p^((alpha+1)(beta+1)-1) curves of bidegree (alpha,beta), the expected number
with complete fibers over t rows is at most

    p^((alpha+1)(beta+1)-1) * (p (n/p)^beta / beta!)^t / t!,

which tends to zero once p is much larger than n^(beta/(beta-1)) and t exceeds
(alpha+1)(beta+1). At the prize prime (p about 2^255 >> n^2=2^40) only the
structured curves (pullbacks and their Moebius twists) should survive. That is
Conjecture B in its torsion form. At full-domain primes it is false outright,
as the p=17 run shows. Any proof of step 2 must use p>>n^2, i.e. small index is
an obstruction, not a simplification.

### 17.5 Where this leaves the closing proof

**[D]**
- Step 3 of §16 (pullback ⇒ fold) is now PROVED exactly, as (17.1).
- On coset patterns the whole of §16 is proved: (17.3) is a complete
  classification, with the only coordinate condition the cross-ratio
  coincidence mu=1.
- The open parts are now:
  (CB-grid) for patterns that are not pullbacks, where the cross term omega is
  nonzero; and the torsion step at p>>n^2.
- The next derivation is therefore omega itself. Following 17.1, the conjecture
  is that the coordinate excess of a non-pullback E is governed by a curve whose
  fibers are complete in D.
- The first test is a mixed pattern: a pullback with a few fibers broken at the
  smallest conductor. Measure omega against the containment bounds of the broken
  and unbroken parts.

**Status.** (17.1), (17.2), (17.3) and the omega=0 corollary are proved by linear
algebra and checked exactly on scratch runs; their harnesses are owed. The
full-domain failure and the heuristic count are evidence and a heuristic. The
prize is not proved.

## 18. The defect cannot count; the count is a window uncertainty principle

### 18.1 Correction to §16

**[P]** If one pencil has t>e+1 noncoherent challenges, the compatibility kernel
for their agreement sets contains the actual witness tuple. By §79 that tuple is
not on one affine family. Hence Delta_k>=1, and Delta_k=1 means the kernel holds
nothing beyond the actual family.

**[M, scratch, before this section]** On monomial pencils at n=16, k=4, A=6:
- every family with t>e+1 had Delta_k in {1,2,3,5}, mostly 1;
- t ranged from 12 to 72 with Delta_k=1;
- across p=97,...,449, t did not scale like 1/p.

**[X]** The reading in §16 is retracted: "safety is a statement about error sets
imposing nearly independent conditions, except on curves". Near-independence
(h_E=1+corr) coexists with many bad challenges. No inequality t<=F(Delta_k)
can hold with F(1) below the prize count itself. §§13--17 remain correct, but
they classify only the EXCESS witness freedom: positive-dimensional families,
which are curves and pullbacks. The count lives elsewhere. The rest of this
section locates it.

### 18.2 Trigonometric form: an uncertainty principle on the 2-adic circle

**[P]** On mu_n, sum_(x in mu_n) x^j=0 for 0<j<n gives:
- RS_k = {w : s_j(w)=0 for j=1..N}, where s_j(w)=sum_x w(x) x^j and N=n-k;
- the syndrome window of a word is its Fourier window W=[1,N];
- X^c with k<=c<n has the single spike s_j=n*[j=n-c].

So z is bad for the pencil iff there is a signal eps on mu_n with

    |supp eps| <= e = N-a,
    hat-eps restricted to W = hat-u|W + z hat-v|W.                (18.1)

Here eps=u+zv-f_z is the error vector. For a monomial pencil (X^c1,X^c2) the
right side has two spikes. So:

**A bad challenge is an e-sparse signal on the circle mu_n whose spectrum on a
window of length N vanishes except at two prescribed frequencies.**

The ratio of the two surviving coefficients is z. Counting: supports E give
e unknowns against N-2 forced zeros, overdetermined by a-1. This is the
codimension a-1 of RSB §66.

Classical anchors:
- **Donoho--Stark:** |supp f|*|supp hat-f|>=n, with equality on coset
  indicators.
- **Chebotarev / Tao:** at PRIME order every minor of the DFT is nonzero in
  characteristic 0, so |supp f|+|supp hat-f|>=n+1 and (18.1) has no solution
  with a>=2.
- **Meshulam:** for prime-power order the extremal trade-off is governed by
  subgroups.

On the 2-adic circle the missing minors are exactly the subgroup structures.

### 18.3 Poisson summation is the fold

**[P]** If eps(zeta x)=chi(zeta) eps(x) for zeta in mu_d, with chi(zeta)=zeta^r,
then hat-eps(j)=0 unless j ≡ -r mod d. This is the roots-of-unity filter.

A d-pulled-back error set splits eps into d such twisted pieces, one per
residue r. Piece r has spectrum on one residue class, and its zeros on the
other classes cost nothing. This is the trigonometric content of the channel
identity (17.1): channel r of §17 is the spectral coset of r. Lacunary spectra
from coset structure are the ONLY way a signal gets forced Fourier zeros for
free.

### 18.4 Symmetric-function form: two-row Schur polynomials in Plücker coordinates

**[P, Cauchy--Binet]** Take a general pencil reduced modulo RS_k,
u=sum_(c>=k) u_c X^c and v=sum v_c X^c, and write

    pi_(c,c') = u_c v_c' - u_c' v_c

for its Plücker coordinates in the quotient F^n/RS_k. For T in mu_n with
|T|=k+2, the maximal minor of [x^0..x^(k-1) | u(x) | v(x)] over x in T is

    V(T) * sum_(c>c'>=k) pi_(c,c') s_((c-k-1, c'-k))(T),          (18.2)

by expanding in columns and the bialternant formula. The exponents
(c,c',k-1,...,0) give lambda=(c-k-1,c'-k,0,...).

S is a bad support (rank k+1 on S) iff the Plücker-weighted two-row Schur form
Omega_pi vanishes on every (k+2)-subset of S. By Jacobi--Trudi, the 2x2 minors
of the syndrome matrix are two-row skew Schur functions of S.

**[D, classical, statement to verify against Macdonald]** Littlewood: when the
variables are closed under multiplication by mu_d, s_lambda factors through the
d-quotient of lambda in the variables x^d, or vanishes, according to the d-core
of lambda. This is (17.1) in symmetric-function language. The d channels are
the d-quotient.

### 18.5 Projective form: Sylvester apolarity and the Kronecker scroll

**[P, Sylvester 1851 / Prony 1795 / Berlekamp--Massey]** (18.1) says the
syndrome point P_z=hat-u|W+z hat-v|W is an e-term exponential sum with nodes in
mu_n. Equivalently, the locator L_E=prod_(x in E)(X-x) lies in

    K_z = ker Cat_e(P_z),

where Cat_e is the a x (e+1) Hankel (catalecticant) matrix. Cat_e(P_z) is a
LINEAR MATRIX PENCIL in z.

By Kronecker's canonical form, its polynomial kernel over F_p[z] is generated
by vectors of z-degrees epsilon_i (column minimal indices). If the pencil has
normal rank a, then sum epsilon_i<=a. Hence the union of the P(K_z) is a
rational scroll Y_l in P^e=Sym^e P^1 of degree <=a. The number of bad z is
the number of points of Y_l on the split grid

    G_e = {L_E : E subset mu_n, |E|=e} = Sym^e(mu_n).               (18.3)

This derives the scroll picture of RSB §66 from Kronecker theory. Each ruling
P(K_z) has codimension a in P^e. A uniformly random ruling contains a given
grid point with probability p^(-a), so the random rate is
p*C(n,e)*p^(-a)=C(n,e)p^(1-a).

### 18.6 Why the closing proof should hold

**[D]**
1. **Dimension.** Each bad (z,E) is a codimension-(a-1) event in the pencil's
   parameter space: N-2 forced Fourier zeros against e-1 free amplitudes.
2. **Structure.** Characteristic-0 incidences beyond that codimension need
   vanishing Fourier minors on mu_(2^m). By §18.2--18.4 these are spectral
   lacunarity (Poisson / Littlewood cores), i.e. pullbacks. By (17.1) pullbacks
   are the same problem one level down, so the structured count is a finite
   recursion, the existing census.
   This is the Elekes--Szabó philosophy: many points of a product-like grid on
   an algebraic family force group structure. Here the group is the rotation
   torus, and its special subvarieties are pullbacks along x -> x^d.
3. **Arithmetic.** Sporadic incidences are minors vanishing mod p without
   vanishing over Q(zeta_n): Chebotarev minors failing at the split prime.
   At p>>n^2 each such condition should cost about 1/p.
4. **Margin.** At n=2^20, k=2^19, a=8193:
   - log2 C(n,e)=1048381;
   - the sporadic total stays below 2^127 as soon as about 4112 of the a-1=8192
     conditions act independently mod p: 255*theta>=1048381+255-127.

   So full independence is not needed. Roughly HALF the window conditions
   suffice. The binding constraint at the answer point is the structured
   census, not the sporadics.

### 18.7 The missing lemma

**[C, (WUP): window uncertainty with stability at a split prime]**
Setup:
- n=2^m, p ≡ 1 mod n, p>=n^C;
- W=[1,N] with N=n-k, and e=N-a;
- alpha, beta in F_p^W.

Claim: the number of z in F_p for which some signal eps on mu_n with
|supp eps|<=e has hat-eps|W=alpha+z beta is at most

    (contribution of eps that are sums of twisted mu_d-periodic pieces,
     counted recursively by (17.1))  +  C(n,e) p^(1-theta),
    with theta >= (1/2+o(1))(a-1).

It splits into two halves, fenced by place:
- **(WUP-0), characteristic 0, structural.** Over Q(zeta_n), the partial-DFT
  minors of 2-power order vanish only through coset/core structure: a
  Chebotarev theorem for 2-power order with an explicit structural exception
  set. This is the Meshulam-type trade-off made exact on windows, the
  conjecture-A side. The single-coset case is proved, as (17.3).
- **(WUP-p), arithmetic.** At p>=n^C, the reductions of the remaining a-1 window
  conditions are jointly nonzero except on a set of relative size p^(-theta).
  This is Conjecture B in "half-Chebotarev mod p" form. The norm floor of RSB
  §69.4 proves it only for p above the minor norms, far above 2^255.

**[D, why this is the right lemma]** Earlier attempts assumed full independence
(random-model heuristics) or tried to bound the rank defect (§§1--17, now shown
blind to the count). (WUP) asks for half the independence, and it isolates the
only structure the smooth domain has: Poisson summation over its subgroup tower.

**Status.** (18.1)--(18.3) are classical identities specialized here, with
proofs above. The retraction in 18.1 rests on the elementary bound Delta_k>=1
and on scratch data. (WUP) is a conjecture. The prize is not proved.

## 19. The gap form, the pairing lemma, and the scoped missing lemma

Notation:
- n=2^m, p ≡ 1 mod n, D=mu_n, N=n-k.
- For a word w, w^(j)=sum_(x in D) w(x) x^j. RS_k is the set of words with w^(j)=0
  for j=1..N (§18.2).
- For E subset D put

      F_E(T)=prod_(x in E)(1-xT)=sum_i l_i T^i,     l_i=(-1)^i e_i(E).

### 19.1 The key equation in gap form

**[P]** Let sigma_z(T)=sum_(j=1)^N (u^(j)+z v^(j)) T^j. The following are
equivalent:
- some f in RS_k has u+zv-f supported in E;
- the coefficients of F_E(T) sigma_z(T) vanish at every degree m in
  [|E|+1, N].                                                   (19.1)

Proof: eps=u+zv-f has eps^(j)=sigma_z coefficient for j in [1,N], since f^(j)=0
there. Words supported in E (|E|<=e<N) map injectively to their windows
(Vandermonde). The image is exactly the sequences on [1,N] satisfying the
recurrence with characteristic polynomial F_E, i.e. sum_i l_i s_(m-i)=0 for
m in [|E|+1,N]. Only window entries enter these relations. Conversely, a window
satisfying them lifts to eps on E, and f:=u+zv-eps has empty window spectrum,
so f is in RS_k.

The challenge is noncoherent iff the v-part of (19.1) is nonzero. Then z is
determined by E.

**[P, monomial pencils]** For u=X^c1, v=X^c2 with n>c1>c2>=k, set delta=c1-c2.
Then sigma_z=n(T^(n-c1)+zT^(n-c2)) and (19.1) becomes, with |E|=e:

    l_i + z l_(i-delta) = 0   for i in J=[c1-k-a+1, c1-k],
    i.e. F_E(T)(1+zT^delta) has zero coefficients on J.          (19.2)

A bad challenge is a GAP of length a in the product of the error locator with
the binomial 1+zT^delta.
- Under S union E=D, F_E(T)/(1-T^n)=1/F_S(T) gives h_j(S)=(-1)^j e_j(E) for
  j<n. So (19.2) is the same condition as the h-window form of §18.4.
- For the subgroup attack (E a coset of mu_d, F_E=1-xi^d T^d, d=delta) the gap
  is the run of zeros between the two terms.

### 19.2 Newton triangularity: badness prescribes a Fourier window of 1_E

**[P]** Let p_j(E)=sum_(x in E) x^j be the Fourier coefficients of the
indicator 1_E. For m<p, Newton's identity gives

    l_m = -p_m/m + G_m(p_1,...,p_(m-1)).

With delta>0, condition (19.2) at i in J involves p_i linearly with coefficient
-1/i, plus lower power sums and z. So the a conditions PRESCRIBE the a
consecutive Fourier coefficients 1_E^(i), i in J, as polynomial functions of
the lower ones and of z.

**[D]** The bad event is "a window of a consecutive Fourier coefficients of the
error indicator takes prescribed values". Under uniform E each prescription
should cost 1/p. That gives the random rate C(n,e) p^(1-a) (one free z).

### 19.3 Exact coset strata (the fold in gap form)

**[P]** Let E = (a union of mu_d-cosets) union B with |B|<d, so
F_E=Phi(T^d)F_B(T) with deg F_B<d.
- If d does not divide delta and B is empty, (19.2) forces z=0 or both windows
  zero (coherent). The windows' nonzero entries lie in residue classes -o1 and
  -o1+delta mod d, which are disjoint.
- If d divides delta, (19.2) holds iff Phi(U)(1+zU^(delta/d)) has zero
  coefficients on the folded window {q : dq+r in J for some r with
  [T^r]F_B != 0}. This is J/d, of length floor(a/d) or ceil(a/d), plus at most
  one endpoint.

So it is (19.2) on mu_(n/d) with budget (e-|B|)/d and step delta/d. The set B
is a FREE RIDER: it changes no bad z and costs at most one extra condition.

### 19.4 On mu_(2^m) all structure passes through antipodal pairs

**[P]** Every subgroup mu_d with d>1 contains -1. So every mu_d-coset with d>=2
is a union of antipodal pairs {x,-x}, and coset structure at any scale implies
+-pairing. Decompose any E uniquely as

    E = P union Sg,   P = E intersect (-E) (the pairs),
                      Sg = E minus (-E) (singles, pair-free),   s=|Sg|.

### 19.5 The pairing lemma (proved, any field of odd characteristic)

Write F_E(T)=Phi(T^2)[G_0(T^2)+T G_1(T^2)]. Here Phi(U)=prod_(pairs)(1-x^2 U),
and F_Sg(T)=G_0(T^2)+T G_1(T^2) with deg G_0<=s/2, deg G_1<=(s-1)/2.

**[P] Lemma (pairing, delta even).** Let L=[ceil(o1/2), floor((o1+a'-2)/2)],
where o1=c1-k-a'+1 and a'=N-|E|, so |L|>=floor((a'-1)/2). If

    floor(s/2) <= |L|   (roughly s <= a'-2),

then every bad z with error set E satisfies

    R(U) := Phi(U)(1+zU^(delta/2)) has zero coefficients on L.  (19.3)

That is, z is bad for the FOLDED instance built from the pairs alone, with
budget |P|/2 and gap L. The singles never create a bad challenge.

Proof:
1. Split (19.2) by parity of the index. Even degrees 2q give
   [U^q](R G_0)=0 for 2q in J. Odd degrees 2q+1 give [U^q](R G_1)=0. Both hold
   on L.
2. Write R G_i = A_i + U^(qmax+1) B_i with deg A_i < qmin. From
   G_0(R G_1)=G_1(R G_0):

       G_0 A_1 - G_1 A_0 = U^(qmax+1)(G_1 B_0 - G_0 B_1).

   The left side has degree <= floor(s/2)+qmin-1 < qmax+1, by the hypothesis.
   So both sides vanish.
3. Put Gamma=gcd(G_0,G_1) and H_i=G_i/Gamma. Coprimality gives A_i=H_i C and
   B_i=H_i D. Cancelling H_i gives R*Gamma = C + U^(qmax+1) D with
   deg C<qmin. So R*Gamma has the gap.
4. Gamma(T^2) divides both parity parts, hence divides F_Sg. A nonconstant
   Gamma(T^2) has roots in +- pairs, which would make Sg contain an antipodal
   pair. Gamma(0)=0 is impossible because G_0(0)=F_Sg(0)=1. So Gamma is
   constant, and R itself has the gap.

**[P, scope]** (19.3) constrains z only when the folded window is active, i.e.
L-delta/2 meets [0,|P|/2]. Roughly this needs c2 <= n-s-1. For larger c2 the
gap lies above the degree of Phi, and the lemma is vacuous. Inversion E -> E^(-1)
reverses coefficient sequences and should move that case to the bottom of the
window; that is not written out.

**[P, odd delta, the first identity]** For delta odd the parity channels cross.
- The conditions become Phi K_0 and Phi K_1 with gaps on L, where
  K_0=G_0+zU^((delta+1)/2)G_1 and K_1=G_1+zU^((delta-1)/2)G_0.
- These satisfy K_0 - zU^((delta+1)/2)K_1 = G_0(1-z^2 U^delta).
- The Padé--gcd argument applies when (delta+s)/2 <= |L|. Its output is a gap
  for Phi*gcd(K_0,K_1), where the gcd divides (1-z^2 U^delta) (Sg pair-free).
- The folded instance is in z^2. This matches the antipodal symmetry
  X -> -X, which sends z to -z.
- The case analysis is not completed here.

**[D, induction]** Apply the lemma at each dyadic level to the pairs. As long as
each level has at most about its window length of singles and delta stays even,
bad z descend exactly to the deepest level. The descent stops in three ways:
(i) many singles at some level; (ii) delta odd; (iii) a non-monomial pencil,
whose parity matrix below is not scalar.

### 19.6 Arithmetic: one Fourier coefficient is equidistributed at the prize prime

**[P, given Bourgain--Glibichuk--Konyagin]** Let E contain each x in mu_n
independently with probability 1/2, let m be odd, and suppose n>=p^eta for a
fixed eta>0. Then for every c in F_p,

    Pr[p_m(E)=c] <= 1/p + cos(pi/8)^(c(eta) n).

Proof:
1. Fourier inversion gives a sum over xi in F_p^* of
   prod_(y in mu_n) |cos(pi xi y/p)|. Odd m permutes mu_n.
2. BGK: |sum_(y in mu_n) e_p(xi y)| <= n p^(-eps(eta)). So a positive
   proportion c(eta) of y have ||xi y/p||>=1/8.
3. Each such factor is <= cos(pi/8). Summing over xi costs only a factor p.

**[D]** At p about 2^255 and n=2^20=p^0.078, the Weil-type bound sqrt(p) on
subgroup sums is useless, because n<sqrt(p). Sum-product (BGK) is the ONLY tool
that sees equidistribution there. Even m with large gcd(m,n) fail, because x^m
then takes few values. These are the channel frequencies of §17--18 again.

### 19.7 The missing lemma, scoped by 19.3--19.6

**[D]** Structured error sets are now handled exactly by algebra valid at every
prime: coset unions (19.3), free riders, and nearly paired sets via the pairing
lemma. What remains:

- **(M1) The singles regime [C].** Error sets with s >= about a' unpaired
  points at some dyadic level. There the multipliers G_0, G_1 are longer than
  the window, the Padé--gcd rigidity disappears, and no algebraic structure is
  forced. The claim needed is that the a gap conditions (19.2) on such E are
  jointly equidistributed mod p: at most C(n,e) p^(1-theta) bad pairs (E,z),
  with theta >= (n-127)/log2(p), i.e. about 4112 of the 8192 conditions.
  - 19.6 proves this for ONE condition.
  - The joint, conditional version (Newton-triangular, 19.2) is open.
  - In characteristic 0 it is a Manin--Mumford/Laurent statement: bad E are
    torsion points of the bad-locator variety in Sym^e(G_m). Laurent puts them
    in finitely many torsion cosets, which are the structured strata, plus
    isolated points, with no usable count in dimension e.
  - This is Conjecture B, now confined to error sets far from +-symmetry.
- **(M2) General pencils.** The parity split of sigma_z gives the matrix
  [[sigma0, sigma1],[U sigma1, sigma0]] with determinant sigma_z(T)sigma_z(-T)
  (in U=T^2). The pairing lemma used that this matrix is scalar. A matrix
  Padé--gcd (Hermite--Padé, a mu-basis of the 2x2 module) is the needed
  generalization.
- **(M3) Odd delta.** Finish the K_0, K_1 analysis above.

**Status.** (19.1)--(19.3), the coset-strata classification, the antipodal
observation, the pairing lemma (even delta, with the stated hypotheses) and the
one-coefficient equidistribution (conditional only on the published BGK theorem)
are proved on paper. Harnesses are owed. (M1)--(M3) are open. The prize is not
proved.
