r"""Steiner / Poncelet / tangent circles, PG(3,2), incidence and inversive geometry.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 162.
  IG1  THE TOY GAME AS INCIDENCE GEOMETRY.  In PG(3, F) the polygon lies on the twisted cubic v_x = (1, x, x^2, x^3); W_T (|T| = 2) is a CHORD of the cubic, W_S (|S| = 3) a
       trisecant PLANE; gamma is bad iff the line l MEETS the chord.  Laplace / Klein: det[v_x v_y u w] / (y - x) = Q_l(e_1, e_2), a CONIC in the plane of pairs Sym^2 P^1 whose six
       coefficients are the Pluecker coordinates of l (the chords are a Veronese surface on the Klein quadric, 'l meets' is a hyperplane section).   Any field elements x != y.
  IG2  PG(3,2) IS THE HORIZON OF THE OCTAGON.  Z[zeta_8]/2 = F_2[w]/(w^4) = F_2^4: its 15 non-zero elements are the 15 points, = the non-empty faces of the simplex Z/4 (4 + 6 + 4 + 1).
       Depth is a COMPLETE FLAG  point (w^3) < line (w^2) < Fano plane (w) < space  (1, 3, 7, 15 points); every one of the 35 lines is ISOSCELES (depths d, d, e > d);
       the collineations preserving depth are the Borel subgroup of GL(4,2) = A_8, order 64 = the Sylow 2-subgroup; the octagon covers 4 of the 8 units 2 : 1 (antipodes),
       so pair-free = injective
  IG3  INVERSIVE GEOMETRY.  A cross-ratio of four vertices is a ratio of products of chords, |1 - zeta^d| = product of its 2^(v_2 d) odd LEAVES (fold), and the odd chords are
       multiplicatively independent (Bass / Ennola; section 3): two 4-tuples have the same |cross-ratio| iff the same leaf vector (n = 16, 32).
       [measured] MOEBIUS RIGIDITY: a Moebius map that is not a symmetry of the polygon sends at most 6 vertices to vertices (n = 8, 16, 32); involutions (Theorem O) are a small part
  IG4  [measured] TANGENT LINES TO A CIRCLE: a non-concentric circle (radius > 0) is tangent to at most 5 (n = 8), 6 (n = 16; also 6 at n = 32 in a 9-minute scratch run) chord lines of the polygon; radius 0 is Theorem O,
       concentric circles are the rotation family (n chords)
"""
import sys, os, itertools, random, collections, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1006dq_simplex_flag import qpow
def IG1():
    p = 1179649; rng = random.Random(1); cnt = 0
    def det4(M):
        M = [r[:] for r in M]; d = 1
        for c in range(4):
            pr = next((r for r in range(c, 4) if M[r][c] % p), None)
            if pr is None: return 0
            if pr != c: M[c], M[pr] = M[pr], M[c]; d = -d
            d = d * M[c][c] % p; inv = pow(M[c][c], -1, p)
            for r in range(c + 1, 4):
                f = M[r][c] * inv % p
                if f: M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
        return d % p
    for _ in range(60):
        u = [rng.randrange(p) for _ in range(4)]; w = [rng.randrange(p) for _ in range(4)]
        q = {(k, l): (u[k] * w[l] - u[l] * w[k]) % p for k, l in itertools.combinations(range(4), 2)}
        for _ in range(10):
            x, y = rng.randrange(1, p), rng.randrange(1, p)
            if x == y: continue
            e1, e2 = (x + y) % p, x * y % p
            P = {(0, 1): 1, (0, 2): e1, (0, 3): (e1 * e1 - e2) % p, (1, 2): e2, (1, 3): e1 * e2 % p, (2, 3): e2 * e2 % p}       # (x^i y^j - x^j y^i)/(y - x)
            Q = 0
            for (i, j), v in P.items():
                k, l = [r for r in range(4) if r not in (i, j)]; Q += (-1) ** (i + j + 1) * v * q[(k, l)]
            full = det4([[pow(x, s, p), pow(y, s, p), u[s], w[s]] for s in range(4)])
            assert full == Q * (y - x) % p; cnt += 1
    print(f"PASS IG1  det[v_x v_y u w] = (y - x) Q_l(e_1, e_2): 'the line meets the chord' is a conic in the plane of pairs, with the Pluecker coordinates of l as coefficients ({cnt} random chords)")
def IG2():
    h = 4; pts = list(range(1, 16)); depth = {x: (x & -x).bit_length() - 1 for x in pts}                       # x = element of F_2[w]/(w^4) as a bit mask
    faces = {}
    for m in range(1, 16):
        x = 0
        for b in range(4):
            if m >> b & 1: x ^= qpow(b) & 15
        faces[m] = x
    assert sorted(faces.values()) == pts                                                                      # faces of the simplex Z/4 <-> the 15 points
    assert [sum(1 for x in pts if depth[x] >= k) for k in range(4)] == [15, 7, 3, 1]
    assert {qpow(b) & 15 for b in range(8)} == {qpow(b) & 15 for b in range(4)} and len({qpow(b) & 15 for b in range(4)}) == 4
    lines = {frozenset((a, b, a ^ b)) for a, b in itertools.combinations(pts, 2)}; assert len(lines) == 35
    types = collections.Counter()
    for L in lines:
        d = sorted(depth[x] for x in L); assert d[0] == d[1] < d[2]; types[(d[0], d[2])] += 1
    planes = 0
    for a, b, c in itertools.combinations(pts, 3):
        if c != a ^ b: planes += 1
    assert planes // 28 == 15                                                                                  # 15 planes, 28 independent ordered-free triples each
    # collineations = GL(4,2); those preserving depth
    def apply(M, x): return sum((bin(M[i] & x).count("1") & 1) << i for i in range(4))
    G = B = 0
    for rows in itertools.product(range(16), repeat=4):
        img = [apply(rows, x) for x in pts]
        if len(set(img)) == 15 and 0 not in img:
            G += 1; B += all(depth[y] == depth[x] for x, y in zip(pts, img))
    assert (G, B) == (20160, 64)
    print(f"PASS IG2  PG(3,2) = P(Z[zeta_8]/2) = the faces of the simplex Z/4; depth is the complete flag 1 < 3 < 7 < 15 (the Fano plane is the ideal (w)); all 35 lines are isosceles, by (d, e): {dict(sorted(types.items()))};")
    print(f"         |GL(4,2)| = {G} = |A_8|, depth-preserving collineations: {B} = the Borel (Sylow 2-) subgroup; the octagon covers 4 of the 8 units 2:1, so pair-free = injective")
def leaf(d, n):
    d %= n; e = (d & -d).bit_length() - 1; v = [0] * (n // 4)
    for k in range(1 << e):
        j = (d >> e) + k * (n >> e); j %= n; j = min(j, n - j); v[(j - 1) // 2] += 1
    return v
def IG3():
    for n in (16, 32):
        z = np.exp(2j * np.pi * np.arange(n) / n)
        for d in range(1, n): assert abs(abs(1 - z[d]) - math.prod(abs(1 - z[2 * i + 1]) ** c for i, c in enumerate(leaf(d, n)))) < 1e-9
        by_leaf = {}; cnt = 0
        for b, c, d in itertools.permutations(range(1, n), 3):
            a = 0; L = tuple(x + y - s - t for x, y, s, t in zip(leaf(a - c, n), leaf(b - d, n), leaf(a - d, n), leaf(b - c, n)))
            cr = abs((z[a] - z[c]) * (z[b] - z[d]) / ((z[a] - z[d]) * (z[b] - z[c]))); by_leaf.setdefault(L, cr); assert abs(by_leaf[L] - cr) < 1e-9 * max(1, cr); cnt += 1
        vals = sorted(by_leaf.values()); assert all(v2 - v1 > 1e-9 * max(1, v1) for v1, v2 in zip(vals, vals[1:]))         # distinct leaf vectors give distinct |cross-ratios|
        print(f"PASS IG3  n = {n}: |cross-ratio| of four vertices is determined by, and determines, the leaf vector ({cnt} 4-tuples, {len(vals)} values): coincidences come from the fold and the mirror only")
    res = {}
    for n in (8, 16, 32):
        z = np.exp(2j * np.pi * np.arange(n) / n); tgt = np.array(list(itertools.permutations(range(n), 3))); B = z[tgt]; best = 0; invol = 0
        b0, b1, b2 = B[:, 0:1], B[:, 1:2], B[:, 2:3]
        for i, j in itertools.combinations(range(1, n), 2):
            a = z[[0, i, j]]
            with np.errstate(all='ignore'):
                cr = (z[None, :] - a[0]) * (a[1] - a[2]) / ((z[None, :] - a[2]) * (a[1] - a[0])); k = cr * (b1 - b0) / (b1 - b2); W = (b0 - k * b2) / (1 - k)
            W[:, j] = B[:, 2]; ang = np.angle(W) * n / (2 * np.pi)
            cnt = ((np.abs(np.abs(W) - 1) < 1e-9) & (np.abs(ang - np.round(ang)) < 1e-7)).sum(axis=1); best = max(best, int(cnt[cnt < n].max()))
        res[n] = best
    assert res == {8: 6, 16: 6, 32: 6}
    print(f"PASS IG3  [measured] Moebius rigidity: a Moebius map that is not dihedral sends at most {res} vertices to vertices")
def IG4():
    out = {}
    for n in (8, 16):
        th = 2 * np.pi * np.arange(n) / n; ch = [(i, j) for i in range(n) for j in range(i + 1, n)]
        A = np.array([[np.cos((th[i] + th[j]) / 2), np.sin((th[i] + th[j]) / 2), np.cos((th[i] - th[j]) / 2)] for i, j in ch]); nc = len(ch); best = 0
        for f in [k for k, (i, j) in enumerate(ch) if i == 0]:
            pairs = np.array([(k, l) for k in range(nc) for l in range(k + 1, nc) if k != f and l != f])
            for s in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)):
                M = np.zeros((len(pairs), 3, 3)); rhs = np.zeros((len(pairs), 3))
                for row, (idx, sg) in enumerate(zip((np.full(len(pairs), f), pairs[:, 0], pairs[:, 1]), s)):
                    M[:, row, 0] = A[idx, 0]; M[:, row, 1] = A[idx, 1]; M[:, row, 2] = -sg; rhs[:, row] = A[idx, 2]
                ok = np.abs(np.linalg.det(M)) > 1e-9; sol = np.linalg.solve(M[ok], rhs[ok][..., None])[..., 0]
                x, y, r = sol[:, 0], sol[:, 1], sol[:, 2]; keep = (np.hypot(x, y) > 1e-7) & (np.abs(r) > 1e-7) & (np.hypot(x, y) < 50); x, y, r = x[keep], y[keep], r[keep]
                for c0 in range(0, len(x), 100000):
                    xs, ys, rs = x[c0:c0 + 100000], y[c0:c0 + 100000], r[c0:c0 + 100000]
                    d = np.abs(np.abs(xs[:, None] * A[None, :, 0] + ys[:, None] * A[None, :, 1] - A[None, :, 2]) - np.abs(rs)[:, None]) < 1e-8
                    best = max(best, int(d.sum(axis=1).max()))
        out[n] = best
    assert out == {8: 5, 16: 6}
    print(f"PASS IG4  [measured] chord lines of the polygon tangent to one non-concentric circle of positive radius: at most {out}")
if __name__ == "__main__":
    IG1(); IG2(); IG3(); IG4()
