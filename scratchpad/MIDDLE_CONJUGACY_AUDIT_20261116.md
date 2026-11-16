# Middle coefficient: exact dependence and the failed first-digit shortcut

Working audit, not a banked result. [P] below denotes a mathematical proof,
not Lean verification. BCH+1, finite-field safety and the prize remain open.
Harness: `middle_conjugacy_work_20261114.py`, stdlib, approximately 15 seconds.
The harness's original expected enumeration totals were incorrect; corrected
totals are 3324 even nonempty pair-free supports, 1620 with odd exponent sum.
Every mathematical assertion passed before that bookkeeping assertion.

## Quadratic valuation law [P]

Let N>=4, zeta primitive of order N, eta=zeta^2, lambda=1-zeta,
pi=1-eta. For U,V in Z[eta], write h=v_pi(U), k=v_pi(V), with
v(0)=infinity. Then

    v_lambda(U+zeta V) = 2 min(h,k)       if h!=k,
                         2h+1           if h=k<infinity.

If both vanish the valuation is infinite. For unequal depths, the two
summands have unequal valuations and the minimum survives. For equal
depths, the residue field is F_2, so v_pi(U+V)>=h+1. In
U+zeta V=(U+V)-lambda V the two depths are at least 2h+2 and exactly
2h+1, respectively. This proves the formula. At N=4 the lower ring is Z,
with pi=2, and the same argument holds.

This law determines parent depth from child depths, but supplies no reason
that either child must be nonzero.

## Central conjugacy [P]

Let |T|=2j and S=sum T using root exponents. Complementation gives

    alpha=e_j(T)=zeta^S conjugate(alpha).

Write alpha=U+zeta V with U,V in Q(eta).
For S=2s+1, comparison in the basis {1,zeta} gives

    U=eta^s conjugate(V),    V=eta^s conjugate(U).

Thus U vanishes iff V vanishes, and their Galois energies and pi-depths
agree. If alpha is nonzero its lambda-depth is 2 v_pi(U)+1.
For S=2s the corresponding formulas are

    U=eta^s conjugate(U),    V=eta^(s-1) conjugate(V).

More generally, a nonzero alpha=zeta^S conjugate(alpha) has valuation
congruent to S modulo 2: divide by lambda^v and use
conjugate(lambda)=-zeta^(-1)lambda. For the real subfield this says a real
nonzero integer has even lambda-depth, since its ramification index in
Q(zeta) is 2. For N>=8, applying this to the two even-S child equations shows their
finite pi-depths have opposite parity.

The odd-S middle coefficient is therefore precisely a regime where the
two block equations are dependent. Treating them as independent conditions
would overstate the available rigidity.

## A shallow case that is actually proved [P]

If j is a power of two and S is odd, v_lambda(e_j(T))=1 for N>=4.
Pair-freeness is unnecessary, and repeated roots are allowed. Expand at
zeta=1-lambda. The constant term is C(2j,j), which has 2-adic valuation 1.
The linear coefficient is -C(2j-1,j-1) S, which is odd. Thus its depth is
1, the constant has depth N/2>=2, and all higher terms have depth >=2.
There is a unique least-depth term.

## The general first-digit guess is false [T]

At N=64 take

    T={0,1,2,3,4,6,7,8,10,13,14,15,18,20,22,23,24,25,26,28,29,31}.

It is pair-free, has size 22 and exponent sum 329. For j=11,

    v_pi(U)=v_pi(V)=16,    v_lambda(e_11)=33.

All canonical coordinates of e_11 are even, so reduction modulo 2 is zero.
Its exact energy is 90565272. This refutes the candidate that odd S forces
middle nonvanishing at the first mod-2 digit. It does not refute BCH+1.

## Validation and remaining joint

The harness tests 1872 arbitrary quadratic-extension examples, all 3324
nonempty even-sized pair-free supports at N=4,8,16, 1200 sampled supports
at N=32,64,128, and 240 multiset examples of the power-of-two statement.
All arithmetic is exact; sampling refers only to coverage.

The general middle case still requires proving one component nonzero from
the structure of its locator. Conjugacy supplies dependence and an exact
depth formula; it does not supply that nonvanishing. Current STATE.md also
records the separate codimension-three window results and the sparse-syndrome
ideal approach. Neither is a general resolution of BCH+1 or of the prize.
