r"""The rich cubic pencils, geometrically: a polygon triangle and its inconic centred halfway to a vertex.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 171.
  GC1  THEOREM [P].  For ANY three points x_1, x_2, x_3 of the circle the three cubics with root sets
           T = {x_1, x_2, x_3},   R_+ = {+-u_+, y_+},  u_+^2 = -x_1 x_3,  y_+ = -x_3 x_2 / x_1,   R_- = {+-u_-, y_-},  u_-^2 = -x_2 x_3,  y_- = -x_3 x_1 / x_2
       are linearly dependent: they are the fibres lambda = x_1 x_2 x_3, -x_3^2 x_2, -x_3^2 x_1 of  e_1 = sigma + lambda conj(pi), e_2 = pi + lambda conj(sigma), e_3 = lambda
       with  SIGMA = x_3,  PI = x_3 (x_1 + x_2).   An algebraic identity: random points of the circle, and random elements of F_p^x (conj(x) := 1/x)
  GC2  GEOMETRY [P].  sigma = a_1 + a_2 = x_3: the conic of the family is THE INCONIC OF THE TRIANGLE CENTRED AT THE MIDPOINT OF O AND THE VERTEX x_3.  A central conic is
       symmetric about its centre, so the reflections of the two sides through x_3 are tangent too -- and they pass through O: the two tangents from the centre are the
       DIAMETERS PARALLEL TO THE SIDES x_3 x_1 AND x_3 x_2, the hypotenuses of R_+ and R_-.  All nine sides have the same signed product of distances to the foci
  GC3  ON THE POLYGON.  The diameter parallel to the chord (p, q) is a polygon diameter iff p + q is even: for a polygon triangle with positions of equal parity and any of its
       vertices, all nine points are polygon vertices.  [exhaustive] these ARE the rich cubic pencils: the construction gives exactly the 64 (n = 16) and 1920 (n = 32) of the census
  GC4  [measured] in the sporadic quartic pencils of the 16-gon all three fibres contain a diameter: every tangent from the centre is used
"""
import sys, os, cmath, math, random, itertools, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006ef_target_R import census
def GC1():
    rng = random.Random(1); cnt = 0
    for _ in range(200):                                                                  # over C
        x1, x2, x3 = (cmath.exp(2j * math.pi * rng.random()) for _ in range(3))
        T = [1, -(x1 + x2 + x3), x1 * x2 + x1 * x3 + x2 * x3, -x1 * x2 * x3]
        Rp = [1, -(-x3 * x2 / x1), -(-x1 * x3), (-x1 * x3) * (-x3 * x2 / x1)]; Rm = [1, -(-x3 * x1 / x2), -(-x2 * x3), (-x2 * x3) * (-x3 * x1 / x2)]
        lam = [x1 * x2 * x3, -x3 * x3 * x2, -x3 * x3 * x1]; rows = [T, Rp, Rm]
        comb = [sum(c * r[j] for c, r in zip((lam[1] - lam[2], lam[2] - lam[0], lam[0] - lam[1]), rows)) for j in range(4)]
        assert max(abs(v) for v in comb) < 1e-9
        sig, pi_ = x3, x3 * (x1 + x2)
        for l, r in zip(lam, rows): assert abs(-r[1] - (sig + l * pi_.conjugate())) < 1e-9 and abs(r[2] - (pi_ + l * sig.conjugate())) < 1e-9 and abs(-r[3] - l) < 1e-9
        cnt += 1
    p = 1179649
    for _ in range(200):                                                                  # the same identity over F_p, conj(x) := 1/x, no square root needed
        x1, x2, x3 = (rng.randrange(1, p) for _ in range(3)); inv = lambda v: pow(v, -1, p)
        T = [1, -(x1 + x2 + x3), x1 * x2 + x1 * x3 + x2 * x3, -x1 * x2 * x3]
        yp, ym = -x3 * x2 * inv(x1), -x3 * x1 * inv(x2); Rp = [1, -yp, x1 * x3, -x1 * x3 * yp]; Rm = [1, -ym, x2 * x3, -x2 * x3 * ym]
        lam = [x1 * x2 * x3, -x3 * x3 * x2, -x3 * x3 * x1]
        comb = [sum(c * r[j] for c, r in zip((lam[1] - lam[2], lam[2] - lam[0], lam[0] - lam[1]), (T, Rp, Rm))) % p for j in range(4)]
        assert comb == [0, 0, 0, 0]; cnt += 1
    print(f"PASS GC1  theorem: for any x_1, x_2, x_3 the cubics of T, R_+, R_- are dependent, fibres of the family sigma = x_3, pi = x_3 (x_1 + x_2)  ({cnt} random triples over C and over F_p)")
def GC2():
    rng = random.Random(2); cnt = ell = 0
    while cnt < 100:
        th = sorted(rng.random() * 2 * math.pi for _ in range(3)); x1, x2, x3 = (cmath.exp(1j * t) for t in th)
        sig, pi_ = x3, x3 * (x1 + x2); d = cmath.sqrt(sig * sig - 4 * pi_); f1, f2 = (sig + d) / 2, (sig - d) / 2
        up, um = cmath.sqrt(-x1 * x3), cmath.sqrt(-x2 * x3); yp, ym = -x3 * x2 / x1, -x3 * x1 / x2
        sides = [(x1, x2), (x1, x3), (x2, x3), (up, -up), (up, yp), (-up, yp), (um, -um), (um, ym), (-um, ym)]
        def sdist(P, A, B): return ((B - A).conjugate() * (P - A)).imag / abs(B - A)
        prods = [sdist(f1, A, B) * sdist(f2, A, B) for A, B in sides]
        assert abs((f1 + f2) / 2 - x3 / 2) < 1e-12                                          # centre of the conic = midpoint of O and x_3
        assert abs((up / (x1 - x3)).imag) < 1e-9 and abs((um / (x2 - x3)).imag) < 1e-9      # the diameters +-u are parallel to the sides x_3 x_1, x_3 x_2
        assert max(prods) - min(prods) < 1e-7 * max(1, abs(prods[0]))                       # the nine sides are tangent to ONE conic with foci f1, f2: constant signed product of distances
        ell += prods[0] > 0
        cnt += 1
    print(f"PASS GC2  the conic is centred at the midpoint of O and x_3; the hypotenuses are the diameters parallel to the sides x_3 x_1, x_3 x_2; all nine sides are tangent to one conic with foci a_1, a_2 (100 random triangles: {ell} ellipses, {100 - ell} hyperbolas)")
def GC3():
    out = {}
    for n in (16, 32):
        h = n // 2; built = set(); why = collections.Counter()
        for T in itertools.combinations(range(n), 3):
            for p3 in T:
                p1, p2 = [q for q in T if q != p3]
                if (p1 + p3) % 2 or (p2 + p3) % 2: why['a side at x_3 not parallel to a polygon diameter'] += 1; continue
                R1 = tuple(sorted({((p1 + p3 + h) // 2) % n, ((p1 + p3 + h) // 2 + h) % n, (p3 + p2 - p1 + h) % n}))
                R2 = tuple(sorted({((p2 + p3 + h) // 2) % n, ((p2 + p3 + h) // 2 + h) % n, (p3 + p1 - p2 + h) % n}))
                if len(R1) < 3 or len(R2) < 3 or len(set(T) | set(R1) | set(R2)) < 9: why['degenerate'] += 1; continue
                built.add(frozenset((T, R1, R2)))
        ref = set(census(n, 3)); assert built == ref; out[n] = (len(built), dict(why))
    assert out[16][0] == 64 and out[32][0] == 1920
    print(f"PASS GC3  [exhaustive] (polygon triangle of equal parity, one of its vertices) -> pencil: exactly the census, as sets: {out}")
def GC4():
    n = 16; h = 8; pencils = census(n, 4); spor = 0
    for F in pencils:
        if len(F) != 3: continue
        if all(all((a + h) % n in T for a in T) for T in F): continue                        # folded (unions of antipodal pairs): Theorem-O triple points of the octagon / periodic
        assert all(any((a - b) % n == h for a, b in itertools.combinations(T, 2)) for T in F); spor += 1
    assert spor == 32
    print(f"PASS GC4  [measured] the {spor} sporadic quartic pencils of the 16-gon: every one of their three fibres contains a diameter")
if __name__ == "__main__":
    GC1(); GC2(); GC3(); GC4()
