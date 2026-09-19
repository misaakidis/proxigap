r"""All polygons tile the horizon surface -- in two precise senses.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 163.
  TL1  THE MODULAR SENSE.  The dual {N,3} of the map {3,N} of section 127: on X(N) the TILES are regular N-gons, one round each cusp, three at every vertex.  Built from
       scratch (cusps = primitive vectors mod +-1, Farey edges det = +-1): every cusp has exactly N neighbours forming ONE N-cycle, every edge is in 2 triangles,
       chi = F - E + V; for N = 2^m >= 4 there are 3 N^2 / 8 tiles; the fold X(2N) -> X(N) puts four 2N-gons over each N-gon, each 2 : 1.   N = 3, 4, 5, 6, 7, 8, 16
  TL2  THE CHORD IS THE PAIRING OF TWO TILES.  The neighbours of the tile at infinity are the cusps k/1, k in Z/N -- the vertices of the polygon -- and
       det(k/1, l/1) = k - l.  Under the stabiliser of the tile (k -> g k + c) the pairs of neighbours are classified by v_2(k - l): the octave of the chord  (N = 16, 32)
  TL3  THE TREE SENSE.  The sphere of radius m of the Bruhat-Tits tree of PGL_2(Q_2) is P^1(Z/2^m) (3 * 2^(m-1) points), the 2^m-gon is its affine chart, the parent map
       is the fold, every vertex has 3 neighbours: the polygons of the tower are the spheres of the tree, and together they are ALL its vertices.
       Tree distance d(a, b) = 2 (m - v_2(a - b)), so the depth of a chord is 2^(m - d/2) and  Omega(A) = sum_pairs 2^(m - d(a,b)/2):  the ENERGY of the configuration on the tree
  TL4  the extremals of the energy (16-gon, t = 2, 4, 8): minimal exactly on the sets that split evenly at every node (J = {0..t-1}: the 2-orderings = Fekete points of Z_2,
       among them the arcs), maximal exactly on the cosets (the cliques)
"""
import sys, os, itertools, collections
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006dq_simplex_flag import spectrum
v2 = lambda x: (x & -x).bit_length() - 1
def cusps(N):
    out = set()
    for a in range(N):
        for b in range(N):
            if gcd(gcd(a, b), N) == 1: out.add(min((a, b), ((-a) % N, (-b) % N)))
    return sorted(out)
def TL1():
    ntiles = {}
    for N in (3, 4, 5, 6, 7, 8, 16):
        C = cusps(N); idx = {c: i for i, c in enumerate(C)}
        adj = {c: set() for c in C}
        for c, d in itertools.combinations(C, 2):
            if (c[0] * d[1] - c[1] * d[0]) % N in (1, N - 1): adj[c].add(d); adj[d].add(c)
        E = sum(len(v) for v in adj.values()) // 2; tri = 0
        for c in C:
            nb = adj[c]; assert len(nb) == N                                           # the tile round the cusp c has N sides
            deg = {x: len(adj[x] & nb) for x in nb}; assert all(v == 2 for v in deg.values())
            start = next(iter(nb)); seen = {start}; cur = start                        # the link is ONE N-cycle
            while True:
                nxt = [x for x in adj[cur] & nb if x not in seen]
                if not nxt: break
                cur = nxt[0]; seen.add(cur)
            assert len(seen) == N
            tri += sum(1 for x, y in itertools.combinations(nb, 2) if y in adj[x])
        tri //= 3; assert 3 * tri == 2 * E and tri * 3 == len(C) * N                   # every edge in 2 triangles; three tiles at each vertex of {N,3}
        chi = len(C) - E + tri; ntiles[N] = (len(C), chi)
        inf = (1, 0) if (1, 0) in idx else min((1, 0), (N - 1, 0)); assert adj[inf] == {min((k, 1), ((-k) % N, N - 1)) for k in range(N)}
    assert [ntiles[N][0] for N in (4, 8, 16)] == [3 * N * N // 8 for N in (4, 8, 16)] and ntiles[8][0] == 4 * ntiles[4][0] and ntiles[16][0] == 4 * ntiles[8][0]
    print("PASS TL1  {N,3} on X(N): every tile is an N-gon (one N-cycle of neighbours round each cusp), three tiles at each vertex; (tiles, chi) =", ntiles)
    print("         2-power tower: 3 N^2/8 tiles, four 2N-gons over each N-gon; the neighbours of the tile at infinity are the cusps k/1, k in Z/N: the vertices of the polygon")
def TL2():
    for N in (16, 32):
        orb = {}
        for k, l in itertools.combinations(range(N), 2):
            key = min(tuple(sorted(((g * k + c) % N, (g * l + c) % N))) for g in range(1, N, 2) for c in range(N)); orb.setdefault(key, set()).add(v2(k - l))
        assert all(len(v) == 1 for v in orb.values()) and sorted(next(iter(v)) for v in orb.values()) == list(range(N.bit_length() - 1))
    print("PASS TL2  det(k/1, l/1) = k - l; under the stabiliser of the tile the pairs of neighbouring tiles fall into exactly m orbits, labelled by v_2(k - l): the octave of the chord (N = 16, 32)")
def p1(m):
    n = 1 << m
    return {min((a * u % n, b * u % n) for u in range(1, n, 2)) for a in range(n) for b in range(n) if a % 2 or b % 2} if m else {(0, 0)}
def TL3():
    M = 6; sph = {m: p1(m) for m in range(M + 1)}
    red = lambda pt, m: min(((pt[0] % (1 << m)) * u % (1 << m), (pt[1] % (1 << m)) * u % (1 << m)) for u in range(1, 1 << m, 2)) if m else (0, 0)
    for m in range(1, M + 1): assert len(sph[m]) == 3 << (m - 1)
    for m in range(0, M):
        kids = collections.Counter(red(pt, m) for pt in sph[m + 1]); assert set(kids) == sph[m]
        assert all(v == (3 if m == 0 else 2) for v in kids.values())                   # 3 neighbours everywhere: 3 children at the root, parent + 2 children elsewhere
    m = 5; n = 1 << m; poly = {a: red((a, 1), m) for a in range(n)}; assert len(set(poly.values())) == n and set(poly.values()) <= sph[m]
    for a in range(n): assert red(poly[a], m - 1) == red((a % (n // 2), 1), m - 1)     # the parent map is the fold a mod 2^m -> a mod 2^(m-1)
    def dist(x, y, m):
        d = 0
        while x != y: x, y, m, d = red(x, m - 1), red(y, m - 1), m - 1, d + 2
        return d
    for a, b in itertools.combinations(range(n), 2): assert dist(poly[a], poly[b], m) == 2 * (m - v2(a - b))
    print(f"PASS TL3  spheres of the Bruhat-Tits tree = P^1(Z/2^m) (3*2^(m-1) points, m <= {M}), the 2^m-gon is the affine chart, parent = fold, every vertex has 3 neighbours; d(a,b) = 2(m - v_2(a-b)): chord depth = 2^(m - d/2), Omega = energy")
def TL4():
    h = 16; om = lambda A: sum(1 << v2(b - a) for a, b in itertools.combinations(A, 2))
    for t in (2, 4, 8):
        by = collections.defaultdict(list)
        for A in itertools.combinations(range(h), t): by[om(A)].append(A)
        lo, hi = min(by), max(by)
        assert all(spectrum(A) == list(range(t)) for A in by[lo]) and sum(1 for A in itertools.combinations(range(h), t) if spectrum(A) == list(range(t))) == len(by[lo])
        arcs = {tuple(sorted((c + j) % h for j in range(t))) for c in range(h)}; assert arcs <= set(by[lo])
        assert set(by[hi]) == {tuple(sorted((c + j * (h // t)) % h for j in range(t))) for c in range(h // t)}
    print("PASS TL4  the energy Omega on the 16-gon (t = 2, 4, 8): minimal exactly on the evenly split sets (J = {0..t-1}, the 2-orderings, arcs among them), maximal exactly on the cosets")
if __name__ == "__main__":
    TL1(); TL2(); TL3(); TL4()
