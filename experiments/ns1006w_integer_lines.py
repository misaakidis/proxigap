"""Lattice + curve at (t, a) = (3, 2), N = 5, exactly over Q-bar.  A line l = span(u, w) with u, w in {-1,0,1}^5 has integer Plucker
coordinates, so F_l(T) = sum_{i<j} P_ij m_ij(T) lies in Z[zeta] and vanishes iff it is zero coefficientwise: no primes, no accidents.
N does not depend on n, so the SAME line can be followed through n = 16, 32, 64: by Laurent's theorem the torsion points of the surface
X_l that lie on no torsion coset are finite in number, so the 'isolated' count must stabilise, while coset families grow with n.
Classes of a piercing 3-set: P = contains an antipodal pair; M = isosceles (mirror-symmetric), no pair; S = scalene and pair-free."""
import itertools, sys, numpy as np
def zeta_tab(n):
    h = n // 2; Z = np.zeros((n, h), dtype=np.int64)
    for e in range(n):
        if e >= h: Z[e, e - h] = -1
        else: Z[e, e] = 1
    return Z
def mvec(n):
    """for every 3-set: the 10 Plucker coordinates as vectors in Z^{n/2}, plus its class."""
    h = n // 2; Z = zeta_tab(n)
    def add(*ts):                     # ts: list of (sign, exponent) -> vector
        v = np.zeros(h, dtype=np.int64)
        for s, e in ts: v += s * Z[e % n]
        return v
    sets = list(itertools.combinations(range(n), 3)); M = np.zeros((len(sets), 10, h), dtype=np.int64); cls = []
    idx = list(itertools.combinations(range(5), 2))
    for r, (a, b, c) in enumerate(sets):
        e1 = [(1, a), (1, b), (1, c)]; e2 = [(1, a + b), (1, b + c), (1, a + c)]; e3 = [(1, a + b + c)]
        r0 = [[(1, 0)], [(-s, e) for s, e in e1], e2, [(-s, e) for s, e in e3], []]
        r1 = [[]] + r0[:4]
        for q, (i, j) in enumerate(idx):
            terms = [(s1 * s2, x + y) for s1, x in r0[i] for s2, y in r1[j]] + [(-s1 * s2, x + y) for s1, x in r0[j] for s2, y in r1[i]]
            M[r, q] = add(*terms)
        pair = any((y - x) % n == h for x, y in ((a, b), (b, c), (a, c)))
        iso = any((2 * x - y - z) % n == 0 for x, y, z in ((a, b, c), (b, a, c), (c, a, b)))
        cls.append('P' if pair else 'M' if iso else 'S')
    return sets, M, np.array(cls), idx
def lines():
    V = list(itertools.product((-1, 0, 1), repeat=5)); seen = {}; idx = list(itertools.combinations(range(5), 2))
    for u in V:
        for w in V:
            P = tuple(u[i] * w[j] - u[j] * w[i] for i, j in idx)
            if not any(P): continue
            k = next(x for x in P if x)
            P = tuple(x * (1 if k > 0 else -1) for x in P)
            seen.setdefault(P, (u, w))
    return seen
def count(M, cls, P):
    F = np.tensordot(M, np.array(P, dtype=np.int64), axes=([1], [0]))      # (sets, h)
    z = ~F.any(axis=1)
    return {c: int((z & (cls == c)).sum()) for c in 'PMS'}, z
if __name__ == "__main__":
    L = lines(); print(len(L), "distinct integer lines with entries in {-1,0,1}")
    sets16, M16, cls16, idx = mvec(16)
    Pm = np.array(list(L.keys()), dtype=np.int64)                          # (L, 10)
    res = []
    for s in range(0, len(Pm), 2000):
        F = np.einsum('rqh,lq->lrh', M16, Pm[s:s + 2000]); z = ~F.any(axis=2)   # (l, sets)
        for k in range(z.shape[0]):
            zz = z[k]; res.append((int((zz & (cls16 == 'S')).sum()), int((zz & (cls16 == 'M')).sum()), int((zz & (cls16 == 'P')).sum()), tuple(Pm[s + k])))
    res.sort(reverse=True)
    import collections
    print("n=16: histogram of the number of scalene pair-free piercing sets per line:", dict(sorted(collections.Counter(r[0] for r in res).items())))
    data = {n: mvec(n) for n in (32, 64)}
    print("top lines by scalene pair-free count at n=16, followed to n = 32, 64   (S / M / P):")
    shown = set()
    for S, Mi, Pp, P in res[:400]:
        key = (S, Mi, Pp)
        if key in shown: continue
        shown.add(key)
        row = [f"n=16: {S}/{Mi}/{Pp}"]
        for n in (32, 64):
            c, _ = count(data[n][1], data[n][2], P); row.append(f"n={n}: {c['S']}/{c['M']}/{c['P']}")
        print("   ", L[P], " ", "  ".join(row))
        if len(shown) >= 12: break
