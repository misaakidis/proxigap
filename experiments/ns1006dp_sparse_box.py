r"""The sparse family comes from a box too -- the box of the field.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 153.
A line inside W_S, |S| = t + 1, lives in the coordinate simplex of W_S = F^(t+1) (coordinates = tone coefficients).  Its WALLS are the t + 1 facets W_(S minus x); a line
crosses each wall once: t + 1 bad points.  The symmetry group of this box is the diagonal torus (F^x)^(t+1) -- a symmetry of the FIELD, not of the polygon.
  SB1  the torus acts on the lines of the box and leaves the ratio map rho(x) = -a_x/b_x, hence the set of bad gammas, unchanged; two lines with the same rho differ by a
       torus element: the bad points (t + 1 points of the pencil P^1(F_p)) are the complete invariant of a sparse line modulo the symmetry of its box
  SB2  every map rho: S -> P^1(F_p) occurs, and the number of bad points is the number of distinct values of rho (a collision of walls merges two bad points into one)
  SB3  the number of lines in general position in a box with t + 1 walls is (p - 1)^t * (p - 2)(p - 3)...(p - t + 1): a polynomial in the PRIME
       (brute force in P^2 and P^3 over F_5, F_7): many lines, t + 1 bad points each -- the opposite of the periodic family (few lines, exponentially many bad points)
"""
import sys, random, itertools, math
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
from ns1006cu_toy_game_16_8 import bad_points
def SB12():
    n, k, a, p = 16, 8, 4, 1179649; N = n - k; D = Dom(n, p, k, a); t = D.t; rng = random.Random(8); inv = lambda z: pow(z, p - 2, p)
    def line(S, A, B): return ([sum(A[x] * pow(D.pts[x], i, p) for x in S) % p for i in range(N)], [sum(B[x] * pow(D.pts[x], i, p) for x in S) % p for i in range(N)])
    for _ in range(15):
        S = rng.sample(range(n), t + 1); A = {x: rng.randrange(1, p) for x in S}; B = {x: rng.randrange(1, p) for x in S}
        lam = {x: rng.randrange(1, p) for x in S}
        b1, _ = bad_points(D, *line(S, A, B)); b2, _ = bad_points(D, *line(S, {x: lam[x] * A[x] % p for x in S}, {x: lam[x] * B[x] % p for x in S}))
        assert set(b1) == set(b2) == {(-A[x] * inv(B[x])) % p for x in S}
    for _ in range(15):                                                  # prescribe rho, with collisions
        S = rng.sample(range(n), t + 1); vals = [rng.randrange(p) for _ in range(3)]; rho = {x: rng.choice(vals) for x in S}
        B = {x: rng.randrange(1, p) for x in S}; A = {x: (-rho[x] * B[x]) % p for x in S}
        bp, ca = bad_points(D, *line(S, A, B))
        expect = {g for g in set(rho.values())}                           # every value of rho is a bad point, unless all of S collapses onto it
        assert set(bp) == expect and len(bp) == len(set(rho.values()))
    print("PASS SB1/SB2  the torus of the box fixes rho and the bad set; any rho can be prescribed, and #bad = number of distinct values of rho")
def SB3():
    for p, d in ((5, 3), (7, 3), (5, 4), (7, 4)):                        # d = t + 1 walls, projective space P^(d-1)
        pts = [v for v in itertools.product(range(p), repeat=d) if any(v) and next(c for c in v if c) == 1]
        seen = set(); good = 0
        for i, u in enumerate(pts):
            for w in pts[i + 1:]:
                line_pts = set()
                for s_, t_ in [(1, g) for g in range(p)] + [(0, 1)]:
                    v = tuple((s_ * x + t_ * y) % p for x, y in zip(u, w)); c = next(z for z in v if z); ic = pow(c, p - 2, p)
                    line_pts.add(tuple(z * ic % p for z in v))
                key = frozenset(line_pts)
                if key in seen: continue
                seen.add(key)
                hits = [[v for v in line_pts if v[j] == 0] for j in range(d)]
                if all(len(hh) == 1 for hh in hits) and len({hh[0] for hh in hits}) == d: good += 1
        formula = (p - 1) ** (d - 1) * math.prod(p - i for i in range(2, d - 1))
        assert good == formula, (p, d, good, formula)
        print(f"PASS SB3  P^{d-1}(F_{p}): lines crossing the {d} walls in {d} distinct points: {good} = (p-1)^{d-1} * prod_(i=2)^({d-2}) (p - i)")
if __name__ == "__main__":
    SB12(); SB3()
