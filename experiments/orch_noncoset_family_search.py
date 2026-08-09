"""Search for list-maximising families and classify them coset-derived or not.

A list of size M at radius j around a received word w is a set of degree-<k
polynomials f_i with |agree(f_i, w)| >= n - j.  Every obstruction banked at the
prize is a COSET FAMILY: the agreement sets are unions of cosets of a subgroup
of mu_n.  The registered falsifier for delta* = 520192/2^20 is a family below
that radius that is NOT coset-derived.  This settles the question exhaustively
at the cells small enough to settle it.

COSET-DERIVED means: there is a nontrivial subgroup H <= mu_n (equivalently a
proper divisor structure on Z/n) such that EVERY agreement set A_i is a union of
cosets of H.  Otherwise the family is NON-COSET.

One pass over received words computes agreements for every radius at once.
"""
import numpy as np
from itertools import product

def prim_root(N, p):
    for x in range(2, p):
        if pow(x, N, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, N)):
            return x

def subgroups(n):
    """Nontrivial proper subgroups of Z/n, as sorted index tuples."""
    out = set()
    for d in range(1, n):
        if n % d: continue
        H = tuple(sorted({(i*d) % n for i in range(n)}))
        if 1 < len(H) < n: out.add(H)
    return sorted(out, key=len)

def coset_derived(As, n, subs):
    """Is there one nontrivial H making every A_i a union of H-cosets?"""
    for H in subs:
        if all(all(((x + h) % n) in A for x in A for h in H) for A in As):
            return True, len(H)
    return False, 0

def run(n, p, k):
    w0 = prim_root(n, p)
    pts = [pow(w0, i, p) for i in range(n)]
    cws = sorted({tuple(sum(c[d]*pow(x, d, p) for d in range(k)) % p for x in pts)
                  for c in product(range(p), repeat=k)})
    C = np.array(cws, dtype=np.int8)
    subs = subgroups(n)
    lo = max(1, (n - k + 2)//2)          # below this the list is forced to 1
    best = {j: (0, None) for j in range(lo, n)}
    for w in product(range(p), repeat=n):
        agree = (C == np.array(w, dtype=np.int8)).sum(axis=1)
        for j in range(lo, n):
            m = int((agree >= n - j).sum())
            if m > best[j][0]: best[j] = (m, w)
    print(f"\ncell n={n} p={p} k={k} (rate {k}/{n}):  {len(cws)} codewords, "
          f"EXHAUSTIVE over all {p**n} received words")
    for j in range(lo, n):
        M, w = best[j]
        agree = (C == np.array(w, dtype=np.int8)).sum(axis=1)
        idx = np.nonzero(agree >= n - j)[0]
        As = [frozenset(i for i in range(n) if C[t][i] == w[i]) for t in idx]
        if M > 1:
            cd, h = coset_derived(As, n, subs)
            tag = f"coset-derived (|H|={h})" if cd else "*** NON-COSET ***"
        else:
            tag = "trivial (list 1)"
        print(f"  j={j} (delta={j/n:.4f})  max list = {M:>4}   {tag}")

run(6, 7, 3)
run(6, 7, 2)
run(4, 5, 2)
