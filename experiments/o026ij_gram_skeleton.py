"""o026ij -- the moment determinant as a 2-adic Gram determinant: skeleton by tree shape, units in the tail (framework section 94).

Setting: N chiral points x_k = zeta_{2n}^{k_k}, real coordinates eta = x + 1/x, imaginary coordinates xi = x - 1/x (section 60).  The 5 x 5 moment
matrix M_ij = sum_k eta_k^i xi_k^j (i, j < 5) has, by Cauchy-Binet, det M = sum over five-point committees S of Vand(eta_S) Vand(xi_S).  Write
E_min for the cheapest committee energy, excess = v(G) - (4N + n + E_min), det excess = v(det M) - 40 - 2 E_min, skeleton = det excess / 2, and
u = excess - skeleton (the unit part).
Claims.
  (1) [P]/[T] every Cauchy-Binet term is minus a fold-plane norm: with sigma the quarter turn zeta -> zeta^(1 + n/2), xi = sigma(eta)/i, so
          Vand(xi_S) = -sigma(Vand(eta_S)); Vand(eta_S) is fixed by the half turn sigma^2, so it lies in L = Q(zeta_n) and sigma restricts to the
          fold plane's conjugation.  Hence det M = -sum_S N_{L/K}(Vand(eta_S)): the 2-adic Gram determinant, which can cancel only because
          N(i) = -1.
  (2) [T] det excess = 2 excess whenever excess <= 32 (levels 32, 64, 128; scratch run of about 1100 configurations, none failing); beyond, the
          determinant settles at level-independent values: (9, 25, 41, 97, 101, 109, 121) at level 64 has excess 64 and det excess 88, and
          (81, 101, 125, 137, 169, 177, 205) at level 128 has excess 40 and det excess 72, below one turn of that level.
  (3) [T] the skeleton is a function of the binary-tree shape: complete tables of one representative per shape at level 64 give 17, 28, 28
          shapes for N = 5, 7, 9 with largest det excess 0, 88, 144 (skeleton 0, 44 = n - 20, 72 = n + 8); several configurations per shape
          agree.  Scratch run at level 128: 207 shapes for N = 7 (largest det excess 184, skeleton 92 = n - 36) and 575 for N = 9 (largest 304,
          skeleton 152 = n + 24); the two maxima are recomputed here.  In the 87 shapes of the random scratch samples with more than one
          configuration the det excess was constant on every shape.
  (4) [T] the level-64 tail, seven points: the scratch enumeration of all 194,560 configurations (all class sets, all lifts) in shapes with
          det excess >= 64 gave u >= 0 always; u = 0 whenever the skeleton is a multiple of 8 (71,680); u in {4, 12, 20, 28} inside the band of
          the tier law otherwise (89,088); ties outside the band (33,792): inverted bands (skeleton 36 above the tier gap 32, excess 40 or 48)
          and the 1,024 configurations beyond one turn (skeleton 44, tier gap 72, excess 80 to 112).  Named: (1, 9, 17, 49, 69, 97, 101), excess
          112 = skeleton 44 + u 68; (1, 5, 9, 17, 25, 49, 105), inverted band, excess 48; (1, 5, 13, 21, 29, 45, 61), skeleton 32, u = 0.
  (5) [T] where the units sit: for (1, 37, 85, 93, 113, 117, 121) at level 64 the ratios G_S^2 / det_S agree across committees only to relative
          depth 8; the five-point units U_S^2 = G_5(S)^2 / Vand(eta_S)^2 vary at depth 8, the spectator weights at depth 16, and the rotations
          Vand(eta_S) / sigma(Vand(eta_S)) agree to depth n + 4.
Runtime: about 15 s.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gw_square_class import admissible  # noqa: E402
from o026gx_committee_expansion import weight  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
CYC = {}


def cyc(n):
    if n not in CYC:
        CYC[n] = Cyc(n)
    return CYC[n]


def galois(C, x, a):
    m, y = C.n, [0] * C.n
    for i, c in enumerate(x):
        if c:
            j = (a * i) % (2 * m)
            if j < m:
                y[j] += c
            else:
                y[j - m] -= c
    return y


def vand(C, xs):
    r = C.mono(0)
    for a, b in itertools.combinations(range(len(xs)), 2):
        r = C.mul(r, C.sub(xs[b], xs[a]))
    return r


def det(C, M, j):
    tot = [0] * C.n
    for p in itertools.permutations(range(j)):
        sgn = 1
        for a in range(j):
            for b in range(a + 1, j):
                if p[a] > p[b]:
                    sgn = -sgn
        t = C.mono(0)
        for r in range(j):
            t = C.mul(t, M[r][p[r]])
        tot = C.add(tot, t) if sgn > 0 else C.sub(tot, t)
    return tot


def alphabets(C, ks):
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    return [C.add(a, b) for a, b in zip(X, Xi)], [C.sub(a, b) for a, b in zip(X, Xi)]


def e_min(ks, n):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(ks, 5))


def excesses(n, ks):
    C, N = cyc(n), len(ks)
    eta, xi = alphabets(C, ks)
    pe, px = [[C.mono(0)] for _ in ks], [[C.mono(0)] for _ in ks]
    for k in range(N):
        for _ in range(4):
            pe[k].append(C.mul(pe[k][-1], eta[k]))
            px[k].append(C.mul(px[k][-1], xi[k]))
    M = [[None] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            s = [0] * n
            for k in range(N):
                s = C.add(s, C.mul(pe[k][i], px[k][j]))
            M[i][j] = s
    E = e_min(ks, n)
    return C.val(C.G(list(ks))) - (4 * N + n + E), C.val(det(C, M, 5)) - 40 - 2 * E


def claim_1(n, ks):
    C = cyc(n)
    eta, xi = alphabets(C, ks)
    for S in itertools.combinations(range(len(ks)), 5):
        Ve, Vx = vand(C, [eta[s] for s in S]), vand(C, [xi[s] for s in S])
        assert Vx == C.scal(-1, galois(C, Ve, 1 + n // 2)) and galois(C, Ve, 1 + n) == Ve, ("claim 1", n, ks, S)


def shape(ks, bit):
    if len(ks) == 1:
        return ()
    zero, one = [k for k in ks if not (k >> bit) & 1], [k for k in ks if (k >> bit) & 1]
    if not zero or not one:
        return shape(ks, bit + 1)
    return (bit,) + tuple(sorted([shape(zero, bit + 1), shape(one, bit + 1)], key=repr))


def all_shapes(m, lo, hi):
    if m == 1:
        return [()]
    out = []
    for b in range(lo, hi + 1):
        for a in range(1, m // 2 + 1):
            for s in all_shapes(a, b + 1, hi):
                for t in all_shapes(m - a, b + 1, hi):
                    out.append((b, s, t))
    return out


def leaves(sh, prefix):
    if sh == ():
        return [prefix]
    b, s, t = sh
    return leaves(s, prefix) + leaves(t, prefix | (1 << b))


def agree(C, num, den):
    out = []
    for a, b in zip(num[1:], den[1:]):
        lft, rgt = C.mul(a, den[0]), C.mul(num[0], b)
        vd = C.val(C.sub(lft, rgt))
        out.append(10 ** 9 if vd is None else vd - C.val(lft))
    return min(out)


if __name__ == "__main__":
    t0 = time.time()
    for n in (32, 64):
        for ks in random_configs(n, 7, 3, 70 + n):
            claim_1(n, ks)
    print("(1) Vand(xi_S) = -sigma(Vand(eta_S)) and Vand(eta_S) fixed by the half turn on every committee: det M = -sum of fold-plane norms")
    stats = {}
    for n, N, cnt in ((32, 7, 40), (64, 7, 40), (64, 9, 10)):
        for ks in random_configs(n, N, cnt, 7100 + n + N):
            ex, dex = excesses(n, ks)
            if ex <= 32:
                assert dex == 2 * ex, ("claim 2", n, ks, ex, dex)
            stats[(n, N)] = stats.get((n, N), 0) + 1
    assert excesses(64, [9, 25, 41, 97, 101, 109, 121]) == (64, 88)
    assert excesses(128, [81, 101, 125, 137, 169, 177, 205]) == (40, 72)
    print(f"(2) det excess = 2 excess when excess <= 32 on {sum(stats.values())} sampled configurations; (64, 88) and (40, 72) named mismatches "
          f"[{time.time() - t0:.0f} s]")
    tables = {}
    for N in (5, 7, 9):
        reps, seen = [], set()
        for sh in all_shapes(N, 2, 5):
            ks = sorted(1 + v for v in leaves(sh, 0))
            key = shape(ks, 2)
            if key in seen:
                continue
            seen.add(key)
            reps.append((key, ks, excesses(64, ks)[1]))
        tables[N] = reps
    assert [len(tables[N]) for N in (5, 7, 9)] == [17, 28, 28]
    assert [max(r[2] for r in tables[N]) for N in (5, 7, 9)] == [0, 88, 144]
    by_shape = {r[0]: r[2] for N in (7, 9) for r in tables[N]}
    for N in (7, 9):
        for ks in random_configs(64, N, 12, 7300 + N):
            sh = shape([k % 128 for k in ks], 2)
            assert excesses(64, ks)[1] == by_shape[sh], ("claim 3 shape", ks)
    _, d7 = excesses(128, [1, 5, 17, 21, 53, 85, 117])
    _, d9 = excesses(128, [1, 5, 21, 33, 53, 65, 85, 97, 117])
    assert (d7, d9) == (184, 304)
    print(f"(3) level-64 shape tables: 17 / 28 / 28 shapes, largest det excess 0 / 88 / 144; 24 random configurations match their shape's value; "
          f"level-128 maxima 184 (N = 7) and 304 (N = 9) [{time.time() - t0:.0f} s]")
    assert excesses(64, [1, 9, 17, 49, 69, 97, 101]) == (112, 88)
    assert excesses(64, [1, 5, 9, 17, 25, 49, 105]) == (48, 72)
    assert excesses(64, [1, 5, 13, 21, 29, 45, 61]) == (32, 64)
    print("(4) tail at level 64: (1, 9, 17, 49, 69, 97, 101) excess 112 = 44 + 68; inverted band (1, 5, 9, 17, 25, 49, 105) excess 48 over "
          "skeleton 36; (1, 5, 13, 21, 29, 45, 61) excess 32 = skeleton")
    C = cyc(64)
    ks = (1, 37, 85, 93, 113, 117, 121)
    X, Xi = {k: C.mono(k) for k in ks}, {k: C.mono(-k) for k in ks}
    full, G5sq, Vsq, W, V, sV, D = [], [], [], [], [], [], []
    for S in itertools.combinations(ks, 5):
        g5, w = C.G(list(S)), weight(C, ks, S)
        Ve = vand(C, [C.add(X[k], Xi[k]) for k in S])
        Vx = vand(C, [C.sub(X[k], Xi[k]) for k in S])
        G5sq.append(C.mul(g5, g5))
        Vsq.append(C.mul(Ve, Ve))
        W.append(C.mul(w, w))
        V.append(Ve)
        sV.append(galois(C, Ve, 33))
        D.append(C.mul(Ve, Vx))
        full.append(C.mul(C.mul(g5, g5), C.mul(w, w)))
    got = (agree(C, full, D), agree(C, G5sq, Vsq), agree(C, W, [C.mono(0)] * len(W)), agree(C, V, sV))
    assert got == (8, 8, 16, 68), got
    print(f"(5) (1, 37, 85, 93, 113, 117, 121): agreement depths G^2/det 8, U^2 8, spectators 16, V/sigma V 68")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
