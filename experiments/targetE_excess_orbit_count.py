"""How many SYMMETRY CLASSES does the R_3 excess consist of?

Excess = non-diagonal solutions of  sum a = sum b, sum a^2 = sum b^2  in mu_n^3.
Symmetry acting on them: mu_n scaling (a,b)->(ca,cb); S_3 x S_3 on the labels
(quotiented by using multisets); and the swap (A,B)->(B,A).

Observed divisibility: excess/144 = 1, 32, 32, 160, 32 with 144 = 3!*3!*2*2, and
excess/lcm(144,n) = 1, 16, 8, 20, 8.  If those are genuine classes, the excess is
a HANDFUL of configurations, not O(n^2) of them -- far stronger than Target E.

TEST: enumerate the excess exactly and count orbits under mu_n x swap on
multiset pairs.  Class count O(1)-O(log n) -> structural handle.
Class count ~ n -> the quantisation is bookkeeping and this dies.
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import defaultdict
from math import factorial, comb
from vacuity import Harness, require_prime

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    return [pow(g, j, p) for j in range(n)], g

def excess_classes(p, n):
    H, g = setup(p, n)
    idx = {H[i]: i for i in range(n)}
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(range(n), 3):
        e1 = sum(H[i] for i in t) % p
        e2 = sum(H[i] * H[i] for i in t) % p
        buckets[(e1, e2)].append(t)
    sols = []
    for _, mem in buckets.items():
        if len(mem) < 2: continue
        for A in mem:
            for B in mem:
                if A != B: sols.append((A, B))       # ordered pairs of MULTISETS
    # orbit under mu_n scaling + swap, on multiset pairs
    def mult(t):
        from collections import Counter
        c = Counter(t); m = factorial(3)
        for v in c.values(): m //= factorial(v)
        return m
    def canon(A, B):
        best = None
        for k in range(n):
            sA = tuple(sorted((i + k) % n for i in A))
            sB = tuple(sorted((i + k) % n for i in B))
            for cand in ((sA, sB), (sB, sA)):
                if best is None or cand < best: best = cand
        return best
    orbits = {}
    for (A, B) in sols:
        orbits.setdefault(canon(A, B), []).append((A, B))
    # ordered-TUPLE excess, for cross-check against R_3 - D_3
    tup = sum(mult(A) * mult(B) for (A, B) in sols)
    return tup, len(sols), len(orbits)

def Dk(m): return 36 * comb(m, 3) + 9 * m * (m - 1) + m

H = Harness("symmetry classes of the R_3 excess",
            informative="the excess is nonempty at this (n,p)")
H.expect("n=16,p=257")
print(f"{'n':>5}{'p':>7}{'excess(tuples)':>16}{'multiset pairs':>16}"
      f"{'CLASSES':>9}{'tuples/class':>14}")
for (n, p) in [(16,257),(32,1217),(32,929),(64,4481),(64,4673),(128,16001),(128,15233)]:
    if (p - 1) % n: continue
    require_prime(p)
    tup, npair, ncls = excess_classes(p, n)
    H.row(f"n={n},p={p}", informative=(tup > 0), ok=True,
          data={"classes": ncls})
    print(f"{n:>5}{p:>7}{tup:>16}{npair:>16}{ncls:>9}"
          f"{(tup/ncls if ncls else 0):>14.1f}", flush=True)
raise SystemExit(H.report(verbose=False))
