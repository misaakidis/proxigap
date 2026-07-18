"""Collision taxonomy for the L1 second-moment route (lit sweep #6, Q4).

Sweep #6's method: bound the residual (gas) pair correlation
  #{ (M,M') distinct : E_w(M)=E_w(M') }
by a COMBINATORIAL taxonomy (Janson second moment), partitioning colliding
pairs by intersection size and condensate/gas, WITHOUT character sums.

Structural lemma (my derivation, the foundation): a colliding distinct pair
must disagree in MORE than w positions on each side. Proof: M = T∪A,
M' = T∪B with T = M∩M', |A|=|B|=j. E_w(M)=E_w(M') <=> the top-w coeffs of
prod_M and prod_{M'} agree <=> prod_T*(prod_A - prod_B) has vanishing coeffs
in degrees [m-w, m-1]. deg(prod_A - prod_B) <= j-1. If j <= w, the top-w
conditions force e_1..e_j(A) = e_1..e_j(B) => prod_A = prod_B => A = B =>
M = M'. So DISTINCT colliding pairs have j = |M\M'| > w.

Consequence for L1: colliding pairs are "far apart" (disagree in >w each
side), and per pair-type the match is a q^{-w} constraint (root/coeff
counting, no Weil) -- the mechanism that dodges sqrt(q) vacuity.

Setting: mu_16 = F_17^*, k=8, interior m=10 (w=2), and m=11 (w=3).

PREDICTIONS (pre-registered):
 P1 EVERY colliding distinct pair has j = |M\M'| >= w+1 (>2 for m=10,
    >3 for m=11). This is the structural lemma -- exact, must hold with
    NO exceptions.
 P2 the pair-correlation sum X_z(X_z-1) is dominated by the smallest
    admissible j (= w+1); larger j rarer.
 P3 report the total gas pair count vs annealed A^2*q^w (should be O(1)
    factor -- confirming residual ~ annealed at this scale).
"""
import itertools
from collections import defaultdict, Counter

p, n, k = 17, 16, 8
g = 3
xi = pow(g, (p - 1) // n, p)
MU = [pow(xi, i, p) for i in range(n)]

def esym(M, w):
    poly = [1]
    for a in M:
        new = [0] * (len(poly) + 1)
        for j, cf in enumerate(poly):
            new[j] = (new[j] - a * cf) % p
            new[j + 1] = (new[j + 1] + cf) % p
        poly = new
    d = len(poly) - 1
    return tuple(poly[d - i] * ((-1) ** i) % p for i in range(1, w + 1))

for m in (10, 11):
    w = m - k
    fibers = defaultdict(list)
    for M in itertools.combinations(MU, m):
        fibers[esym(M, w)].append(frozenset(M))
    # within each fiber, all pairs are colliding; record j = |M \ M'|
    jdist = Counter()
    minj = 10 ** 9
    total_pairs = 0
    for z, Ms in fibers.items():
        if len(Ms) < 2:
            continue
        for M1, M2 in itertools.combinations(Ms, 2):
            j = len(M1 - M2)   # = |M1\M2| = |M2\M1| since |M1|=|M2|
            jdist[j] += 1
            total_pairs += 1
            minj = min(minj, j)
    A = (len(list(itertools.combinations(MU, m))) if False else
         sum(len(v) for v in fibers.values())) / p ** w
    annealed_pairs = A * A * p ** w   # ~ A^2 q^w, ordered/2 -> use A*C(n,m)/...
    Cnm = sum(len(v) for v in fibers.values())
    annealed_ord = A * Cnm            # E[sum X_z(X_z-1)] Poisson approx (ordered)
    print(f"m={m} w={w}: min j among {total_pairs} colliding pairs = {minj} "
          f"(predict >= {w+1})  {'OK' if minj >= w+1 else 'VIOLATION'}")
    print(f"      j-distribution: " +
          " ".join(f"j={j}:{jdist[j]}" for j in sorted(jdist)))
    print(f"      unordered gas pairs = {total_pairs}; annealed ~ "
          f"{annealed_ord/2:.0f} (A={A:.2f})  ratio={2*total_pairs/annealed_ord:.2f}")
    assert minj >= w + 1, f"STRUCTURAL LEMMA VIOLATED at m={m}"
print("STRUCTURAL LEMMA HOLDS: colliding distinct pairs disagree in > w positions.")
