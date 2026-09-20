"""(Rank-core), pair-free branch: do the relations guaranteed by the energy identity always span?

Setting (note §238.3): at (M,e) = (4,2) the eight exponents b of a rank-two flat base satisfy the three
flatness relations; their row space has rank 3, the global rotation 1 = (1,...,1) is independent of it and
is a degenerate direction, so the parameter family has 4 free dimensions modulo rotation.  The energy
identity (§224.4, corrected §225.2) guarantees THREE unordered subset-sum relations in general and SIX when
T is pair-free, each of the form
    b_i + b_j - b_k - b_l = n/2        (disjoint pairs), or
    b_i + b_j + b_k - b_l - b_m - b_p = n/2   (disjoint triples).
By (Match)'s dichotomy, full rank modulo the degenerate direction means the solutions are SPORADIC rather
than a family.  So the pair-free branch closes iff no six of those relations can span fewer than 4 dimensions.

This script answers that by exhaustion, exactly: it projects all relation vectors into the 4-dimensional
quotient, reduces them to projective classes, and finds the maximum number of classes lying in a common
hyperplane of the quotient.  Exact rational arithmetic; no conductor, no floating point.  Runtime seconds.
"""
from itertools import combinations
from fractions import Fraction

N = 8
FLAT = [[1,1,-1,-1,0,0,0,0], [0,0,0,0,1,1,-1,-1], [1,0,1,0,-1,0,-1,0]]   # A16's representative
ROT  = [1]*8
DEGEN = FLAT + [ROT]          # rank 4; the family is the 4-dimensional quotient of Q^8 by this row space

def rref(rows, ncols):
    M = [[Fraction(x) for x in r] for r in rows]; piv = []; rk = 0
    for c in range(ncols):
        s = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if s is None: continue
        M[rk], M[s] = M[s], M[rk]
        p = M[rk][c]; M[rk] = [v / p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]; M[i] = [M[i][j] - f * M[rk][j] for j in range(ncols)]
        piv.append(c); rk += 1
    return M[:rk], piv

def rank(rows):
    return len(rref(rows, N)[0]) if rows else 0

R0, piv0 = rref(DEGEN, N)
free = [c for c in range(N) if c not in piv0]      # 4 free coordinates: coordinates on the quotient
assert len(free) == 4

def project(v):
    """Coordinates of v in the quotient Q^8 / rowspace(DEGEN): reduce v against R0, read the free slots."""
    w = [Fraction(x) for x in v]
    for i, c in enumerate(piv0):
        if w[c] != 0:
            f = w[c]
            w = [w[j] - f * R0[i][j] for j in range(N)]
    return tuple(w[c] for c in free)

def canon(p):
    """Projective canonical form of a non-zero rational 4-vector: clear denominators, sign-normalise."""
    from math import gcd
    dens = 1
    for x in p: dens = dens * x.denominator // gcd(dens, x.denominator)
    ints = [int(x * dens) for x in p]
    g = 0
    for x in ints: g = gcd(g, abs(x))
    ints = [x // g for x in ints]
    for x in ints:
        if x != 0:
            if x < 0: ints = [-y for y in ints]
            break
    return tuple(ints)

rels = []
for P in combinations(range(N), 2):
    rest = [i for i in range(N) if i not in P]
    for Q in combinations(rest, 2):
        if P < Q:
            v = [0]*N
            for i in P: v[i] += 1
            for i in Q: v[i] -= 1
            rels.append(("2+2", P, Q, v))
for P in combinations(range(N), 3):
    rest = [i for i in range(N) if i not in P]
    for Q in combinations(rest, 3):
        if P < Q:
            v = [0]*N
            for i in P: v[i] += 1
            for i in Q: v[i] -= 1
            rels.append(("3+3", P, Q, v))

classes = {}
zero = 0
for kind, P, Q, v in rels:
    p = project(v)
    if all(x == 0 for x in p):
        zero += 1
        continue
    classes.setdefault(canon(p), []).append((kind, P, Q))
print("relation vectors: %d ; lying in the degenerate row space: %d ; distinct projective classes: %d"
      % (len(rels), zero, len(classes)))

keys = list(classes)
print("quotient dimension: %d  (so 4 independent classes kill the family: (Match) -> sporadic)" % len(free))

# maximum number of classes in a common hyperplane of the 4-dimensional quotient
best = (0, None)
seen = set()
for tri in combinations(range(len(keys)), 3):
    rows = [list(keys[i]) for i in tri]
    if len(rref(rows, 4)[0]) != 3:
        continue
    # the hyperplane spanned by these three: its normal, found as the kernel of the 3x4 system
    Rr, pv = rref(rows, 4)
    fr = [c for c in range(4) if c not in pv]
    if len(fr) != 1: continue
    fc = fr[0]
    nrm = [Fraction(0)]*4; nrm[fc] = Fraction(1)
    for i, c in enumerate(pv): nrm[c] = -Rr[i][fc]
    key = canon(tuple(nrm))
    if key in seen: continue
    seen.add(key)
    cnt = sum(1 for k in keys if sum(Fraction(k[j]) * nrm[j] for j in range(4)) == 0)
    if cnt > best[0]: best = (cnt, key)
print("distinct hyperplanes spanned by relation classes: %d" % len(seen))
print("MAXIMUM number of relation classes in one hyperplane: %d" % best[0])
print()
if best[0] < 6:
    print("VERDICT: fewer than six classes fit in any hyperplane, so ANY six of the relations")
    print("guaranteed in the pair-free branch span the whole 4-dimensional quotient:")
    print("the solutions are sporadic and the pair-free branch of (Rank_2-flat) CLOSES.")
else:
    print("VERDICT: some hyperplane carries %d classes, so six relations need NOT span." % best[0])
    print("The pair-free branch does not close by counting alone; the surviving hyperplane is")
    print("   normal =", best[1])
    print("and the relations lying in it must be excluded by another mechanism.")
