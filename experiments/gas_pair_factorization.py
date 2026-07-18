"""Gas-pair count lemma: the pair-correlation factors through the disagreement.

Claim (worked out, to verify): E_w(M)=E_w(M') for distinct m-sets M,M'
<=> E_w(A)=E_w(B) where A=M\M', B=M'\M (the disagreement j-sets), INDEPENDENT
of T=M∩M'. Hence the ordered pair-correlation factors EXACTLY:

  P = sum_{j>=w+1} C(n-2j, m-j) * G_j,
  G_j = #{ ordered (A,B): |A|=|B|=j, A∩B=∅, A≠B, E_w(A)=E_w(B) }.

G_j is the clean object for the gas bound (annealed G_j ~ C(n,j)C(n-j,j)/q^w).
For j=w+1: E_w(A)=E_w(B) with |A|=w+1 means prod_A, prod_B agree in all but
the constant term, so prod_B = prod_A - c: B is the root set of prod_A(x)=c.
So G_{w+1} = level-set count: #{(A,c): prod_A(x)-c splits fully over mu_n into
w+1 distinct roots disjoint from A}. Gas bound => level sets of prod_A over
mu_n are annealed for generic A (condensate = structured A).

Setting: mu_16=F_17^*, k=8, m=10 (w=2) and m=11 (w=3).

PREDICTIONS:
 P1 the factorization P = sum_j C(n-2j,m-j)*G_j holds EXACTLY (ordered).
 P2 G_j / [C(n,j)C(n-j,j)/q^w] (annealed ratio) is O(1) at these params.
"""
import itertools
from collections import defaultdict
from math import comb

p, n, k = 17, 16, 8
g = 3
xi = pow(g, (p - 1) // n, p)
MU = [pow(xi, i, p) for i in range(n)]
MUset = set(MU)

def esym(S, w):
    poly = [1]
    for a in S:
        new = [0] * (len(poly) + 1)
        for j, cf in enumerate(poly):
            new[j] = (new[j] - a * cf) % p
            new[j + 1] = (new[j + 1] + cf) % p
        poly = new
    d = len(poly) - 1
    return tuple(poly[d - i] * ((-1) ** i) % p for i in range(1, w + 1))

def ordered_P(m, w):
    fibers = defaultdict(list)
    for M in itertools.combinations(MU, m):
        fibers[esym(M, w)].append(frozenset(M))
    P = 0
    for Ms in fibers.values():
        P += len(Ms) * (len(Ms) - 1)   # ordered distinct pairs in fiber
    return P

def G(j, w):
    """ordered (A,B) disjoint j-sets, A!=B, E_w(A)=E_w(B)."""
    groups = defaultdict(list)
    for A in itertools.combinations(MU, j):
        groups[esym(A, w)].append(frozenset(A))
    cnt = 0
    for z, As in groups.items():
        for A in As:
            for B in As:
                if A != B and A.isdisjoint(B):
                    cnt += 1
    return cnt

for m in (10, 11):
    w = m - k
    P = ordered_P(m, w)
    Gsum = 0
    parts = []
    for j in range(w + 1, m + 1):
        Gj = G(j, w)
        c = comb(n - 2 * j, m - j) if n - 2 * j >= m - j >= 0 else 0
        Gsum += c * Gj
        ann = comb(n, j) * comb(n - j, j) / p ** w if Gj else 0
        parts.append(f"j={j}: G={Gj} C(n-2j,m-j)={c}"
                     + (f" (G/ann={Gj/ann:.2f})" if ann else ""))
    print(f"m={m} w={w}: P(direct)={P}  sum_j C*G_j={Gsum}  "
          f"{'MATCH' if P == Gsum else 'MISMATCH'}")
    for pt in parts:
        print("   " + pt)
    assert P == Gsum, f"factorization failed at m={m}"
print("FACTORIZATION VERIFIED: P = sum_j C(n-2j,m-j)*G_j exactly.")
