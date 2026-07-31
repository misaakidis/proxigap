"""R116 -- THE KILL-TEST: does the p-adic AdS/CFT bulk propagator identity hold
on OUR fold tower?

HMSS eq. 4.27-4.29 (scan note, sec.2): on the (p+1)-REGULAR Bruhat-Tits tree,
eps_{kappa,x}(v) = p^{-kappa d(x,v)} is a Laplacian eigenfunction with
  m^2_kappa = (p^kappa + p^{1-kappa}) - (p+1),
harmonic at kappa = 0 and kappa = 1.  Take p = 2, kappa = 1: m^2 = (2+1)-3 = 0,
so phi(v) = 2^{-d(x,v)} must be EXACTLY HARMONIC.

Our fold tower (scan note sec.1) is a FINITE ROOTED BINARY SUBTREE of T_2,
depth k = log2 n, root = mu_1, leaves = mu_n.  Test the identity vertex by
vertex with exact rational arithmetic.  Graph Laplacian: (L phi)(v) = sum over
neighbours w of (phi(w) - phi(v)).
"""
from fractions import Fraction as F

def build(k):
    """vertices = (level, index), level 0 = root, level k = leaves."""
    V = [(l, i) for l in range(k+1) for i in range(2**l)]
    nb = {v: [] for v in V}
    for l in range(k):
        for i in range(2**l):
            for c in (2*i, 2*i+1):
                nb[(l, i)].append((l+1, c)); nb[(l+1, c)].append((l, i))
    return V, nb

def dist(u, v):
    """tree distance in a rooted binary tree via the meet."""
    (lu, iu), (lv, iv) = u, v
    a, b = iu, iv; la, lb = lu, lv
    du = dv = 0
    while la > lb: a //= 2; la -= 1; du += 1
    while lb > la: b //= 2; lb -= 1; dv += 1
    while a != b: a //= 2; b //= 2; du += 1; dv += 1
    return du + dv

for k in (3, 4, 5):
    V, nb = build(k)
    x = (k, 0)                       # a boundary point (leaf)
    phi = {v: F(1, 2**dist(x, v)) for v in V}
    good = bad = 0; bad_kinds = {}
    for v in V:
        Lphi = sum(phi[w] for w in nb[v]) - len(nb[v]) * phi[v]
        deg = len(nb[v])
        kind = ('ROOT' if v[0] == 0 else 'LEAF' if v[0] == k else 'INTERNAL')
        if Lphi == 0: good += 1
        else:
            bad += 1
            bad_kinds.setdefault(kind, []).append((v, deg, Lphi))
    tot = len(V)
    print(f"k={k}  n=2^{k}={2**k}  vertices={tot}  (root 1, internal {2**k-2}, leaves {2**k})")
    print(f"   phi(v) = 2^-d(x,v) with x a leaf:  HARMONIC at {good}/{tot} vertices, FAILS at {bad}")
    for kind, lst in sorted(bad_kinds.items()):
        degs = sorted({d for _, d, _ in lst})
        print(f"     FAILS at {len(lst):>3} {kind:<9} vertices (degrees {degs}); "
              f"e.g. {lst[0][0]} -> L.phi = {lst[0][2]}")
    ints = [v for v in V if 0 < v[0] < k]
    ok_int = all((sum(phi[w] for w in nb[v]) - len(nb[v])*phi[v]) == 0 for v in ints)
    print(f"   harmonic on ALL {len(ints)} degree-3 INTERNAL vertices: {ok_int}")
    print()

print("Degree census (why the identity can hold at all):")
for k in (4, 20):
    print(f"  k={k}: root degree 2, internal degree 3 = p+1 for p=2, leaf degree 1;"
          f"  internal fraction = {(2**k-2)}/{2**(k+1)-1} = {(2**k-2)/(2**(k+1)-1):.4f}")

print()
print("Boundary 2-point function check (the CFT side):")
print("  p-adic CFT: <O(x)O(y)> ~ |x-y|_p^{-2Delta}, NONZERO at every separation.")
print("  On leaves, |x-y|_2 = 2^{-v_2(x-y)} and d(x,y) = 2(k - v_2(x-y)), so")
print("  a tree propagator between leaves is 2^{-Delta d} = |x-y|_2^{2Delta} * 2^{-2 Delta k}")
for k in (4,):
    for v2 in range(k+1):
        print(f"    v_2(x-y)={v2}: |x-y|_2 = 2^-{v2}, leaf distance d = {2*(k-v2)}, "
              f"propagator 2^-d = {F(1,2**(2*(k-v2)))}  -- STRICTLY POSITIVE")
