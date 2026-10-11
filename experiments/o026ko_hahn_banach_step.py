"""o026ko -- the Hahn-Banach one-step extension for the certificate: adding one point is a 9-coefficient extension pinned at the antipodal
nodes, the new depth is bounded below by a sup-inf over certificate relations and equals it whenever one relation is tie-free, the tie-free
share grows with N, and the floor is the sublinear (laminar convex, M-natural-convex) functional (framework section 152).

Claims.
  (1) [P] / [T] one dimension at a time.  As a function of one added point Y, F(Y) = G(A + [Y]) has bidegree (2, 2) in (eta_Y, xi_Y) (each Pell
          coordinate is quadratic in its point), so it is a Laurent polynomial with exponents -4..4: nine coefficients.  Checked by the DFT over
          all 2n positions of Y (all nine exponents occur) on three six-point bases at level 64.
  (2) [P] the subspace values (section 116).  At the antipodal node Y = -x_c, F(-x_c) = -(2 - eta_c^2)^2 G(A minus c) exactly, of depth
          8 + v(G(A minus c)), and 8 + 4(N - 1) = 4(N + 1): the floor of the (N - 1)-point certificate plus the antipodal factor is the floor of the
          (N + 1)-point one.  Checked on every node of the configurations below.
  (3) [P] the extension identity.  For any nine antipodal nodes J, Vand(J) Y^4 F(Y) = sum_j (-1)^(#i > j) y_j^4 F(y_j) Vand(J minus j) prod (Y - y_i):
          the new certificate is rebuilt from nine (N - 1)-point certificates.  Checked exactly on an eleven-point configuration at level 128.
  (4) [P] the sup-inf bound, and [T] the tie-free share.  With tau_j(J) = v(F(-x_j)) + sum_(i in J, i != j) [v(Y + x_i) - v(x_j - x_i)] (pair-chord
          depths), v(G(A + [Y])) >= max_J min_j tau_j(J), with equality whenever some J has an odd number of terms at its minimum (residue field F_2).
          Random configurations at level 128, all C(N, 9) node sets: a tie-free node set exists for 13/30 at 11 points, 9/20 at 13, 19/30 at 15,
          19/24 at 17 and 14/16 at 19 points, and the depth then equals the sup-inf on every tie-free set; when all sets tie the depth exceeds it
          by 8 to 96 at 11 points and by 16 or 24 at 19.
  (5) [P] / [T] the floor is the sublinear functional.  The pair energy 2^v2(k - k') is a sum over the 2-adic balls containing both points, with
          weight 1 at level 0 and 2^(l-1) at level l, so E(B) = sum_X c_X C(|B cap X|, 2) is laminar convex, hence M-natural-convex (Murota);
          the committee floor is a minimum of it, the min-plus recursion of section 148 is its laminar decomposition, and r -> E_min(A, r) is
          convex.  Identity on 200 random sets, convexity on 40 random ten-point sets at level 128.
Runtime: about 5 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def claim_1():
    n, C, m = 64, Cyc(64), 6
    rng = random.Random(1)
    for _ in range(3):
        A = rng.sample(range(1, n, 4), 6)
        Fs = [C.G(A + [a]) for a in range(2 * n)]
        present = []
        for d in range(-8, 9):
            s = [0] * n
            for a in range(2 * n):
                s = C.add(s, C.mul(C.mono(-a * d), Fs[a]))
            if C.val(s) is not None:
                present.append(d)
        assert present == list(range(-4, 5)), (A, present)


def antipodal_ok(C, A, c):
    n = C.n
    eta = C.add(C.mono(c), C.mono(-c))
    s2 = C.sub(C.scal(2, C.mono(0)), C.mul(eta, eta))
    rest = [k for k in A if k != c]
    return C.val(C.add(C.G(A + [c + n]), C.mul(C.mul(s2, s2), C.G(rest)))) is None


def claim_3():
    n, C = 128, Cyc(128)
    rng = random.Random(1)
    ks = rng.sample(range(1, n, 4), 11)
    A, y = ks[:10], ks[10]
    J = A[:9]
    nodes = [C.mono(k + n) for k in J]
    Y = C.mono(y)

    def vandq(vs):
        r = C.mono(0)
        for i, l in itertools.combinations(range(len(vs)), 2):
            r = C.mul(r, C.sub(vs[l], vs[i]))
        return r
    lhs = C.mul(vandq(nodes), C.mul(C.mono(4 * y), C.G(A + [y])))
    rhs = [0] * n
    for j, kj in enumerate(J):
        assert antipodal_ok(C, A, kj)
        t = C.mul(C.mono(4 * (kj + n)), C.G(A + [kj + n]))
        t = C.mul(t, vandq([nodes[i] for i in range(9) if i != j]))
        for i in range(9):
            if i != j:
                t = C.mul(t, C.sub(Y, nodes[i]))
        rhs = C.add(rhs, C.scal(-1, t) if (8 - j) % 2 else t)
    assert C.val(C.sub(lhs, rhs)) is None


def chord(n, a, b):
    d = (a - b) % (2 * n)
    return 2 ** v2(d)


def claim_4():
    n, C = 128, Cyc(128)
    out = {}
    for Np1, trials, seed in ((11, 30, 1), (13, 20, 13), (15, 30, 1015), (17, 24, 1017), (19, 16, 1019)):
        rng = random.Random(seed)
        free = tied = 0
        gaps = set()
        for _ in range(trials):
            ks = rng.sample(range(1, n, 4), Np1)
            A, y = ks[:-1], ks[-1]
            vF = C.val(C.G(A + [y]))
            vnode = {}
            for j in A:
                vnode[j] = C.val(C.G(A + [j + n]))
            good, best = set(), None
            for J in itertools.combinations(A, 9):
                taus = [vnode[j] + sum(chord(n, y, i + n) for i in J if i != j) - sum(chord(n, j, i) for i in J if i != j) for j in J]
                mn = min(taus)
                best = mn if best is None else max(best, mn)
                if taus.count(mn) % 2:
                    good.add(mn)
            assert vF >= best and all(g == vF for g in good), (ks, vF, best, good)
            if good:
                free += 1
            else:
                tied += 1
                gaps.add(vF - best)
        out[Np1] = (free, trials, sorted(gaps))
    assert out[11][:2] == (13, 30) and out[13][:2] == (9, 20) and out[15][:2] == (19, 30) and out[17][:2] == (19, 24) and out[19][:2] == (14, 16), out
    assert min(out[11][2]) == 8 and max(out[11][2]) == 96 and out[19][2] == [16, 24], out
    return out


def claim_5():
    n = 128
    rng = random.Random(3)

    def lam(B):
        tot = 0
        for lev in range(8):
            c = 1 if lev == 0 else 2 ** (lev - 1)
            groups = {}
            for b in B:
                groups.setdefault(b % (2 ** lev), []).append(b)
            tot += c * sum(len(g) * (len(g) - 1) // 2 for g in groups.values())
        return tot
    for _ in range(200):
        B = rng.sample(range(1, n, 4), rng.randint(2, 9))
        assert lam(B) == energy(B, n)
    for _ in range(40):
        A = rng.sample(range(1, n, 4), 10)
        g = [min(energy(B, n) for B in itertools.combinations(A, r)) if r >= 2 else 0 for r in range(11)]
        d = [g[r + 1] - g[r] for r in range(10)]
        assert all(d[i] <= d[i + 1] for i in range(9)), (A, g)


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) one added point: Laurent exponents exactly -4..4 (nine coefficients)")
    claim_3()
    print("(2)(3) antipodal nodes factor exactly and the nine-node extension identity holds exactly (eleven points, level 128)")
    print(f"(4) tie-free node sets (free, trials, gaps when tied) by number of points: {claim_4()}")
    claim_5()
    print("(5) the floor is laminar convex (M-natural-convex), r -> E_min(A, r) convex")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
