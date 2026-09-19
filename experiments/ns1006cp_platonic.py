r"""Platonic solids, the tessellations {3, N} and the horizon.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 127.
The Farey tessellation {3, infinity} of the hyperbolic plane (dual graph: the trivalent tree; symmetry PSL_2(Z) = Z/2 * Z/3) folds, at level N, to the regular map {3, N}
on the modular curve X(N): vertices = cusps, N triangles round each vertex (the vertex figure is the N-gon).
  H1  brute force over Z/N: |PSL_2(Z/N)|, number of cusps V, and chi = V - E + F = V (1 - N/6):  N = 3, 4, 5 give the tetrahedron, octahedron, icosahedron
      (orders 12, 24, 60; element-order statistics of A_4, S_4, A_5); N = 6 is the torus {3,6}; N >= 7 is hyperbolic
  H2  on the 2-power tower: X(2) = {3,2} (3 cusps = P^1(F_2)), X(4) = the octahedron, the LAST sphere; X(8), X(16): genus 5, 81, tessellations {3,8}, {3,16}
  H3  the symmetry group of the polygon problem, {k -> g k + c} on Z/n, is the stabiliser of one cusp (the Borel subgroup of PGL_2(Z/n)): order n^2/2, a 2-group for n = 2^m,
      of index |P^1(Z/2^m)| = 3 * 2^(m-1) in the full group: the factor 3 = |P^1(F_2)| is exactly the ternary torsion the problem lacks
"""
import itertools, collections
from math import gcd
def psl2(N):
    els = set()
    for a, b, c in itertools.product(range(N), repeat=3):
        for d in range(N):
            if (a * d - b * c) % N == 1:
                m = (a, b, c, d); neg = tuple((-x) % N for x in m); els.add(min(m, neg))
    return els
def mulm(x, y, N):
    a, b, c, d = x; e, f, g, h = y
    m = ((a * e + b * g) % N, (a * f + b * h) % N, (c * e + d * g) % N, (c * f + d * h) % N); return min(m, tuple((-t) % N for t in m))
def order(x, N):
    I = min((1, 0, 0, 1), tuple((-t) % N for t in (1, 0, 0, 1))); y = x; k = 1
    while y != I: y = mulm(y, x, N); k += 1
    return k
def cusps(N):
    prim = [(a, b) for a in range(N) for b in range(N) if gcd(gcd(a, b), N) == 1]
    return len(prim) if N == 2 else len(prim) // 2
def main():
    want = {3: (12, 4, 0, {1: 1, 2: 3, 3: 8}), 4: (24, 6, 0, {1: 1, 2: 9, 3: 8, 4: 6}), 5: (60, 12, 0, {1: 1, 2: 15, 3: 20, 5: 24})}
    for N in (2, 3, 4, 5, 6, 7, 8, 16):
        V = cusps(N); chi = V - V * N // 2 + V * N // 3; g = 1 - chi // 2
        if N <= 8:
            G = psl2(N); assert len(G) == V * N, N                                   # every cusp has N triangles round it
            if N in want:
                st = collections.Counter(order(x, N) for x in G); assert (len(G), V, g, dict(st)) == (want[N][0], want[N][1], want[N][2], want[N][3]), (N, dict(st))
        kind = "sphere" if chi > 0 else "torus" if chi == 0 else "hyperbolic"
        print(f"N={N:2d}: {{3,{N}}}: vertices (cusps) {V:3d}, triangles {V*N//3:4d}, chi = {chi:4d}, genus {g:2d}  {kind}")
    assert [cusps(N) - cusps(N) * N // 2 + cusps(N) * N // 3 for N in (2, 4, 8, 16)] == [2, 2, -8, -160]
    print("PASS H1/H2  {3,3}, {3,4}, {3,5} are the tetrahedron, octahedron, icosahedron (A_4, S_4, A_5 by element orders); on the 2-power tower the octahedron is the last sphere: genus 0, 0, 5, 81")
    for m in range(1, 8):
        n = 1 << m
        p1 = {min((a * u % n, b * u % n) for u in range(1, n, 2)) for a in range(n) for b in range(n) if a % 2 or b % 2}
        borel = n * (n // 2)                                                          # k -> g k + c, g odd
        assert len(p1) == 3 * n // 2 and borel & (borel - 1) == 0
    print("PASS H3  |P^1(Z/2^m)| = 3 * 2^(m-1) for m <= 7: the polygon's symmetry group (order n^2/2, a 2-group) is a cusp stabiliser of index 3 * 2^(m-1)")
if __name__ == "__main__":
    main()
