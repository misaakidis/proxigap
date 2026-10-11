"""o026lh -- the figure in the centre: what the quarter turns of a point's rectangle and of the configuration polygon cut out (mod + fold
plane note MOD_FOLD_PLANE_20261011.md, section M9; the user's question after M8).

Claims.
  (1) [P] One point.  The Klein rectangle of x = e^(i theta) has corners (+-cos theta, +-sin theta), its quarter turn (+-sin, +-cos).  Their
          intersection is the square of half-side m = min(|cos|, |sin|) with corners on the diagonals (the hole directions zeta_8^odd), their
          hull the square of half-side M = max, and with the hole factor h = 2 - eta^2 = -2cos 2theta:
              (2m)^2 = 2 - |h|,   (2M)^2 = 2 + |h|,   (2 - |h|)(2 + |h|) = (2 sin 2theta)^2 = (rectangle area)^2.
          Exactly in the cyclotomic ring, eta^2 = 2 + eta(x^2) and xi^2 = eta(x^2) - 2: the constant 2 is the still (weight-0) mode, the circle,
          and eta(x^2) = -h the up-and-down (weight-2) mode, the folded cosine (section M8); the central square is the still part minus the
          size of the up-and-down part.  h = 0 (x at a hole) makes the rectangle its own quarter turn; h is the scalar an antipodal pair
          contributes (section M3, section 116).
  (2) [P] The configuration.  The Klein hull P = conv{+-x_i^(+-1)} is symmetric under conjugation and the half turn, so its quarter turn is its
          mirror in the hole diagonal, iP = {i conj(z)}: the central figure P cap iP is the largest sub-polygon of P symmetric under the diagonal
          flip tan <-> cot (the D4 element of section 96 that the fold plane realises only as a similarity).  Its vertices are crossings of an
          edge pq of P with a quarter-turned edge (ic)(id),
              z = (i pq (c + d) + cd (p + q)) / (pq + cd),
          and how parallel the two edges are is read 2-adically on the sum tree: v(pq + cd) = 2^v2(k_c + k_d - k_p - k_q + n).
  (3) [T] Examples at level 64 (float): the central figure of the 28-vertex Klein hull is a 36-gon (generic), a 16-gon (square-class seed
          [1, 5, 9, 17, 25, 49, 57]) and a 24-gon (octagon set), with 98 to 99 percent of the hull's area, and its axis support is
          min(width, height) of the hull; for one point it is the square of claim 1.
Runtime: [X] about 1 s -> under 1 s (review, M20).  The prize is not proved.
"""
import cmath
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def clip(poly, a, b):
    out = []
    side = lambda z: ((b - a).conjugate() * (z - a)).imag
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        sp, sq = side(P), side(Q)
        if sp >= -1e-12:
            out.append(P)
        if (sp >= 0) != (sq >= 0):
            out.append(P + sp / (sp - sq) * (Q - P))
    return out


def hull(pts):
    pts = sorted(set((round(z.real, 12), round(z.imag, 12)) for z in pts))
    cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return [complex(*p) for p in lo[:-1] + up[:-1]]


def area(P):
    return 0.5 * abs(sum((P[i].conjugate() * P[(i + 1) % len(P)]).imag for i in range(len(P))))


if __name__ == "__main__":
    # (1) one point
    for t in [0.1, 0.4, 0.7, 1.0, 1.3, math.pi / 4, 2.0, 2.9]:
        c, s = math.cos(t), math.sin(t)
        h, m, M = 2 - (2 * c) ** 2, min(abs(c), abs(s)), max(abs(c), abs(s))
        assert abs(h + 2 * math.cos(2 * t)) < 1e-12 and abs((2 * m) ** 2 - (2 - abs(h))) < 1e-12 and abs((2 * M) ** 2 - (2 + abs(h))) < 1e-12
    C = Cyc(64)
    for k in range(1, 128, 4):
        eta, xi, e2 = C.add(C.mono(k), C.mono(-k)), C.sub(C.mono(k), C.mono(-k)), C.add(C.mono(2 * k), C.mono(-2 * k))
        two = C.scal(2, C.mono(0))
        assert C.mul(eta, eta) == C.add(two, e2) and C.mul(xi, xi) == C.sub(e2, two)
    print("(1) central square (2m)^2 = 2 - |h|, hull (2M)^2 = 2 + |h|; eta^2 = 2 + eta(x^2), xi^2 = eta(x^2) - 2 exactly")
    # (2) mirror identity, crossing formula, sum-tree depth
    rng = random.Random(1)
    for _ in range(200):
        p, q, c, d = [cmath.exp(1j * rng.uniform(0, 2 * math.pi)) for _ in range(4)]
        z = (1j * p * q * (c + d) + c * d * (p + q)) / (p * q + c * d)
        on = lambda z, a, b: abs(((z - a) / (b - a)).imag) < 1e-8
        assert on(z, p, q) and on(z, 1j * c, 1j * d)
    for _ in range(200):
        kp, kq, kc, kd = [rng.randrange(1, 128, 4) for _ in range(4)]
        if (kc + kd - kp - kq) % 128 == 64:
            continue
        assert C.val(C.add(C.mono(kp + kq), C.mono(kc + kd))) == 2 ** v2((kc + kd - kp - kq + 64) % 128)
    print("(2) chord crossing z = (i pq(c+d) + cd(p+q))/(pq + cd); v(pq + cd) read on the sum tree")
    # (3) examples
    for ks, verts in (([1, 13, 41, 57, 85, 101, 117], 36), ([1, 5, 9, 17, 25, 49, 57], 16), ([1, 5, 9, 17, 29, 33, 49], 24), ([5], 4)):
        xs = [cmath.exp(1j * math.pi * k / 64) for k in ks]
        P = hull([s * z ** e for z in xs for s in (1, -1) for e in (1, -1)])
        iP = [1j * z for z in P]
        key = lambda L: sorted((round(z.real, 9), round(z.imag, 9)) for z in L)
        assert key(iP) == key([complex(z.imag, z.real) for z in P])
        core = P[:]
        for i in range(len(iP)):
            core = clip(core, iP[i], iP[(i + 1) % len(iP)])
        core = [z for i, z in enumerate(core) if abs(z - core[i - 1]) > 1e-9]
        sx = lambda Q, phi: max((z * cmath.exp(-1j * phi)).real for z in Q)
        assert len(core) == verts and abs(sx(core, 0) - min(sx(P, 0), sx(P, math.pi / 2))) < 1e-9
        assert len(ks) == 1 or area(core) / area(P) > 0.97
    print("(3) Klein hull: iP = mirror in y = x; central figure a 36-, 16-, 24-gon (98-99% of the hull), axis support min(width, height)")
    print("runtime 1 s. The prize is not proved.")
