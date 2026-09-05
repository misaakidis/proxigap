"""O026 §78 — mass 10: the even-halves split (4,6) is impossible, and (5,5) is one equation.

Notation of §60(b): an exact zero T subset Z/2h is T = 2A u (2B+1) with A, B subset Z/h
pair-free (no two elements h/2 apart), y = zeta_h, a = e1(A), b = e1(B), and

    (i)  e3(A) = -y a e2(B),        (ii)  e2(A) b = -y e3(B)     in Z[zeta_h].

Write X* for the image of X under y -> y^{-1}.  For a set X of size m,
e_k(X) = e_m(X) e_{m-k}(X)*, i.e. e_k(X) = y^{sum X} e_{m-k}(X)*.

(A) |A| = 4, |B| = 6.  Then e3(A) = y^{sA} a* and e2(A) = y^{sA} e2(A)* and
    e3(B) = y^{sB} e3(B)*, so (i) reads e2(B) = -y^{sA-1} a*/a -- an algebraic integer of
    absolute value 1 in every embedding, hence a ROOT OF UNITY -- and (ii) together with its
    conjugate reads b = y^m b* with m = 2 + sB - sA, i.e. B = m - B.  B is then 3 orbits
    {c, m-c} (no fixed point: 2b = m has two solutions, h/2 apart, and B is pair-free), so

        e2(B) y^{-m} = 3 + sum_{i<j} ( y^{g_ij} + y^{-g_ij} + y^{d_ij} + y^{-d_ij} ),
        g_ij = c_i + c_j - m,   d_ij = c_i - c_j,

    and no g_ij or d_ij is 0 or h/2 (pair-freeness and distinctness of the orbits).  The
    constant coefficient of an element is its mean over the embeddings, so the constant
    coefficient of e2(B) y^{-m} is 3, while a root of unity times y^{-m} that is totally real
    is +-1.  Contradiction.  The same argument kills every even-even split with |A| = 4:
    (6,4) is (4,6) under T -> T+1.

(B) |A| = |B| = 5.  Then e3(A) = y^{sA} e2(A)* and e3(B) = y^{sB} e2(B)*, and dividing (i)
    by the conjugate of (ii) gives  a b* = y^{sA - sB - 2}: e1(A) e1(B)* is a root of unity.
    Exhaustively there is no such pair at h = 16, 32, 64.

Runtime ~ 6 min.
"""
import itertools, math, cmath, sys
import numpy as np

# --------------------------------------------------------------- Z[y]/(y^H + 1), H = h/2
def zero(H): return [0] * H

def add_pow(v, e, h, s=1):
    H = h // 2
    e %= h
    if e < H: v[e] += s
    else:     v[e - H] -= s

def mul(u, v, H):
    w = [0] * H
    for i, ui in enumerate(u):
        if not ui: continue
        for j, vj in enumerate(v):
            if not vj: continue
            k = i + j
            if k < H: w[k] += ui * vj
            else:     w[k - H] -= ui * vj
    return w

def star(u, H):
    """y -> y^{-1};  y^0 -> 1,  y^r -> -y^{H-r} for 0 < r < H."""
    w = [0] * H
    w[0] = u[0]
    for r in range(1, H):
        w[H - r] -= u[r]
    return w

def esym(X, k, h):
    H = h // 2
    v = [0] * H
    for K in itertools.combinations(X, k):
        add_pow(v, sum(K), h)
    return v

def is_root_of_unity(v):
    nz = [x for x in v if x]
    return len(nz) == 1 and abs(nz[0]) == 1

def pairfree(X, h):
    return all((X[j] - X[i]) % h != h // 2 for i in range(len(X)) for j in range(i + 1, len(X)))

# --------------------------------------------------------------- (1) the duality identities
print("(1) e_k(X) = y^{sum X} e_{m-k}(X)*  for every m-set X")
import random
rng = random.Random(778)
for h in (16, 32, 64):
    H = h // 2
    for m in (4, 5, 6):
        for _ in range(6):
            X = rng.sample(range(h), m)
            if not pairfree(X, h): continue
            s = sum(X) % h
            ys = zero(H); add_pow(ys, s, h)
            for k in range(m + 1):
                lhs = esym(X, k, h)
                rhs = mul(ys, star(esym(X, m - k, h), H), H)
                assert lhs == rhs, (h, m, k, X)
    print(f"    h = {h:3d}: verified for m = 4, 5, 6 and every k   OK")

# --------------------------------------------------------------- (2) the (4,6) theorem
print("(2) |B| = 6, B = m - B pair-free:  const. coeff. of e2(B) y^{-m} is 3, never +-1")
for h in (16, 32, 64):
    H = h // 2
    seen = 0
    for m in range(h):
        # build all symmetric pair-free 6-sets B = {c1,m-c1,c2,m-c2,c3,m-c3}
        orbits = []
        for c in range(h):
            d = (m - c) % h
            if d == c: continue                       # fixed point
            if min(c, d) == c: orbits.append((c, d))
        for tri in itertools.combinations(orbits, 3):
            B = [x for o in tri for x in o]
            if len(set(B)) != 6: continue
            if not pairfree(B, h): continue
            seen += 1
            ym = zero(H); add_pow(ym, (-m) % h, h)
            v = mul(esym(B, 2, h), ym, H)
            assert v[0] == 3, (h, m, B, v[0])
            assert not is_root_of_unity(v), (h, m, B)
            # the two structural facts the proof uses
            cs = [o[0] for o in tri]
            for i in range(3):
                for j in range(i + 1, 3):
                    assert (cs[i] + cs[j] - m) % h not in (0, H)
                    assert (cs[i] - cs[j]) % h not in (0, H)
        if seen > 4000: break
    print(f"    h = {h:3d}: {seen} symmetric pair-free 6-sets, constant coefficient 3 on all   OK")

print("(3) exhaustive: no pair-free 6-set B in Z/h has e2(B) a root of unity  (h = 16, 32)")
for h in (16, 32):
    tot = hits = 0
    for B in itertools.combinations(range(h), 6):
        if not pairfree(B, h): continue
        tot += 1
        if is_root_of_unity(esym(B, 2, h)): hits += 1
    assert hits == 0, (h, hits)
    print(f"    h = {h:3d}: {tot} pair-free 6-sets, {hits} with e2 a root of unity   OK")

# --------------------------------------------------------------- (4) the (5,5) equation
print("(4) exhaustive: no pair-free 5-sets A, B in Z/h with e1(A) e1(B)* a root of unity")
def unit_5sets(h):
    """A with 0 in A, pair-free, |A| = 5, |Norm(e1(A))| = 1 (numeric prefilter)."""
    c = np.array([k for k in range(h) if k % 2 == 1])
    M = np.exp(2j * np.pi * np.outer(c, np.arange(h)) / h)
    out = []
    for comb in itertools.combinations(range(1, h), 4):
        A = (0,) + comb
        if not pairfree(A, h): continue
        z = np.abs(M[:, list(A)].sum(axis=1))
        if z.min() < 1e-12: continue
        if abs(math.exp(np.log(z).sum()) - 1.0) < 1e-6: out.append(A)
    return out

for h in (16, 32, 64):
    H = h // 2
    U = unit_5sets(h)
    hits = 0
    for A in U:
        ea = esym(A, 1, h)
        for B in U:
            if is_root_of_unity(mul(ea, star(esym(B, 1, h), H), H)): hits += 1
    assert hits == 0, (h, hits)
    print(f"    h = {h:3d}: {len(U)} unit 5-sets (0 in A), {len(U)**2} ordered pairs, {hits} hits   OK")
    sys.stdout.flush()

print()
print("all assertions passed -- §78")
