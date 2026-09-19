r"""Petrie polygons.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 128.
  PT1  the polygon is the Petrie polygon of the orthoplex: the orbit of e_0 under the Coxeter element of B_h (the signed cyclic shift = multiplication by zeta) has 2h = n
       vertices; any h consecutive ones are pair-free (they span a facet), any h + 1 contain an antipodal pair; the Coxeter-plane projection sends it to the regular n-gon
  PT2  the Petrie polygon of the dual cube: the 2h sign vectors with one sign change = the half-circle arcs = the facets above; their centres of gravity are the vertices
       of the boundary n-gon of the zonogon of section 88, at radius 1/sin(pi/n)
  PT3  Petrie polygons of {3, N} (Singerman-Strudwick: the zigzag of the Farey map is the Fibonacci matrix; length = the least k with F_k = 0, F_{k+1} = +-1 mod N):
       N = 3, 4, 5: 4, 6, 10 -- the skew quadrilateral, hexagon and decagon of the tetrahedron, octahedron, icosahedron (Coxeter numbers of A_3, B_3, H_3);
       N = 2^m: 3 * 2^(m-1), m <= 14 (= the Pisano period, = |P^1(Z/2^m)|)
  PT4  the Fibonacci matrix is the ternary torsion lifted: x^2 - x - 1 = x^2 + x + 1 mod 2, so phi = omega mod 2, and F cycles the three points of P^1(F_2);
       on P^1(Z/2^m) its orbits have length 3 * 2^(m-2) (m >= 3): two orbits, not one
"""
import cmath, math, itertools
def PT12():
    for h in (4, 8, 16, 32):
        n = 2 * h; z = cmath.exp(2j * math.pi / n)
        def cox(v): return [-v[-1]] + v[:-1]                                   # signed cyclic shift: e_k -> e_{k+1}, e_{h-1} -> -e_0
        v = [1] + [0] * (h - 1); orb = []
        for _ in range(n): orb.append(tuple(v)); v = cox(v)
        assert len(set(orb)) == n and tuple(v) == orb[0]
        proj = lambda u: sum(c * z ** k for k, c in enumerate(u))              # Coxeter plane: the eigenvector of eigenvalue zeta
        assert all(abs(proj(orb[k]) - z ** k) < 1e-9 for k in range(n))
        neg = lambda u: tuple(-c for c in u)
        for s in range(n):
            win = [orb[(s + i) % n] for i in range(h)]
            assert not any(neg(a) in win for a in win) and neg(orb[s]) == orb[(s + h) % n]
        # the dual cube's Petrie polygon: sign vectors with one sign change = sums over the h-arcs
        R = 1 / math.sin(math.pi / n)
        for s in range(n):
            g = sum(proj(orb[(s + i) % n]) for i in range(h)); assert abs(abs(g) - R) < 1e-9
    print("PASS PT1/PT2  the 2^m-gon is the Petrie polygon of the orthoplex (h consecutive vertices = a facet = a half-circle arc); the dual Petrie polygon is the rim of the zonogon, radius 1/sin(pi/n)  [h = 4..32]")
def semi(N):
    a, b, k = 0, 1, 0
    while True:
        a, b, k = b, (a + b) % N, k + 1
        if a == 0 and b in (1, N - 1): return k
def pisano(N):
    a, b, k = 0, 1, 0
    while True:
        a, b, k = b, (a + b) % N, k + 1
        if (a, b) == (0, 1): return k
def PT34():
    assert [semi(N) for N in (3, 4, 5)] == [4, 6, 10]
    for m in range(1, 15):
        N = 1 << m; assert semi(N) == pisano(N) == 3 * N // 2
    out = {}
    for m in range(1, 9):
        N = 1 << m
        norm = lambda a, b: min((a * u % N, b * u % N) for u in range(1, N, 2))
        pts = {norm(a, b) for a in range(N) for b in range(N) if a % 2 or b % 2}; assert len(pts) == 3 * N // 2
        seen = set(); lens = []
        for p in sorted(pts):
            if p in seen: continue
            q = p; L = 0
            while q not in seen: seen.add(q); q = norm((q[0] + q[1]) % N, q[0]); L += 1
            lens.append(L)
        out[m] = sorted(lens)
    assert out[1] == [3] and out[2] == [6] and all(out[m] == [3 * 2 ** (m - 2)] * 2 for m in range(3, 9))
    print("PASS PT3  Petrie polygons of {3,N}: 4, 6, 10 for the tetrahedron, octahedron, icosahedron; 3 * 2^(m-1) on the 2-power tower (m <= 14)")
    print("PASS PT4  the Fibonacci matrix is a 3-cycle on P^1(F_2) (phi = omega mod 2); orbits on P^1(Z/2^m):", out)
if __name__ == "__main__":
    PT12(); PT34()
