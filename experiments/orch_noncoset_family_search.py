"""Search for list-maximising families and classify them as coset-derived or not.

A list of size M at radius j around a received word w is a set of degree-<k
polynomials f_i with |agree(f_i, w)| >= n - j.  The banked obstructions at the
prize are all COSET FAMILIES: the agreement sets are unions of cosets of a
subgroup mu_{2^v} of mu_n.  The registered falsifier for delta* = 520192/2^20 is
a family below that radius which is NOT coset-derived.

This searches small cells exhaustively (or by hill-climbing where exhaustive is
impossible) and classifies every extremal family found.

DEFINITION USED.  A family is COSET-DERIVED if there is a nontrivial subgroup
H <= mu_n such that every agreement set A_i is a union of cosets of H.
Otherwise it is NON-COSET.
"""
import sys, random
from itertools import product

def prim_root(N, p):
    for x in range(2, p):
        if pow(x, N, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, N)):
            return x

def cell(n, p, k, exhaustive, trials=4000, seed=12345):
    w0 = prim_root(n, p)
    pts = [pow(w0, i, p) for i in range(n)]
    # all codewords: evaluations of polys of degree < k
    cws = []
    for c in product(range(p), repeat=k):
        cws.append(tuple(sum(c[d]*pow(x, d, p) for d in range(k)) % p for x in pts))
    cws = list(dict.fromkeys(cws))
    # subgroups of Z/n (as index sets), nontrivial proper
    subs = []
    for d in range(1, n):
        if n % d == 0 and 1 < n//d < n:
            subs.append(sorted({(i*d) % n for i in range(n)}))
    subs = [s for s in {tuple(s) for s in subs}]

    def is_coset_derived(As):
        for H in subs:
            H = set(H)
            ok = True
            for A in As:
                # A must be a union of H-cosets
                for x in A:
                    if not all(((x + h) % n) in A for h in H): ok = False; break
                if not ok: break
            if ok: return True, len(H)
        return False, 0

    def listsize(w, j):
        out = []
        for c in cws:
            if sum(1 for i in range(n) if c[i] == w[i]) >= n - j: out.append(c)
        return out

    print(f"\ncell n={n} p={p} k={k}:  {len(cws)} codewords, "
          f"{'exhaustive over all ' + str(p**n) + ' words' if exhaustive else str(trials)+' random+hillclimb words'}")
    lo = (n - k + 2)//2                       # below this the list is forced to 1
    for j in range(lo, n):
        best, bestw = 0, None
        if exhaustive:
            for w in product(range(p), repeat=n):
                L = listsize(w, j)
                if len(L) > best: best, bestw = len(L), w
        else:
            rng = random.Random(seed + j)
            for _ in range(trials):
                w = tuple(rng.randrange(p) for _ in range(n))
                L = listsize(w, j)
                improved = True
                while improved:                      # hill-climb on w
                    improved = False
                    for i in range(n):
                        cur = len(L)
                        for v in range(p):
                            if v == w[i]: continue
                            w2 = w[:i] + (v,) + w[i+1:]
                            L2 = listsize(w2, j)
                            if len(L2) > cur:
                                w, L, cur, improved = w2, L2, len(L2), True
                if len(L) > best: best, bestw = len(L), w
        L = listsize(bestw, j)
        As = [frozenset(i for i in range(n) if c[i] == bestw[i]) for c in L]
        cd, hsz = is_coset_derived(As) if len(L) > 1 else (True, 0)
        print(f"  j={j:>2} (delta={j/n:.4f})  max list = {best:>4}   "
              f"{'coset-derived (|H|=' + str(hsz) + ')' if cd else '*** NON-COSET ***'}")

cell(6, 7, 3, exhaustive=True)
cell(8, 17, 4, exhaustive=False, trials=60)
