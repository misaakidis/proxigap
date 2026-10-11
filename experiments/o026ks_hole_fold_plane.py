"""o026ks -- the fold plane at the hole: the 4N of the floor is the fold-plane norm of the polygon read at the hole, the Pell coordinates
are a secant line through the two holes read at two centres, to leading order two hook Schur functions, and the first one is the
Lagrange (Cauchy-Schwarz) defect of the distances to the hole; plus three negatives about how the fold-plane split of the excess relates
to the rotation pencil (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M1).

Conventions of o026gi (Cyc, clock 2n, chiral k = 1 mod 4).  J = sqrt2 = zeta_8 + zeta_8^-1, omega(Y) = prod (Y - eta_i), W+- = omega(+-sqrt2),
nu_i = eta_i - sqrt2 (the hole alphabet), e_k = e_k(eta), q1, q2 the Pell coordinates (Cyc's G), q~2 = q2 + (N-1) q1, sigma = tau = zeta -> zeta^(1+n/2),
G = q~2 sigma(q1) + sigma(q~2) q1.

Claims.
  (1) [P] The Pell coordinates are a secant line read at two centres.  omega(Y) = b + aY mod (Y^2 - 2) (the Pell recursion), so
          r(Y) = b + aY is the line through (sqrt2, W+) and (-sqrt2, W-), and q1 = b + e1 a = r(e1), q2 = e3 a + e2 b; exactly
              2 sqrt2 q1 = W+ (e1 + sqrt2) - W- (e1 - sqrt2),   2 sqrt2 q~2 = W+ c+ - W- c-,  c+- = a2 +- sqrt2 b2,
          a2 = e3 + (N-1) e1, b2 = e2 + N - 1.  So q~2 = b2 r(a2/b2), and with lambda = -omega[sqrt2, -sqrt2]/omega(sqrt2) and the secant root
          Y* = sqrt2 + 1/lambda:  r(Y) = W+ lambda (Y* - Y).  Checked exactly for N = 5 (level 32) and N = 7, 9 (level 64).
  (2) [P] The 4N of the floor is the hole norm.  sqrt2 - eta = -x^-1 (x - zeta_8)(x - zeta_8^7), each factor of depth 1 at a chiral point, so
          v(W+) = 2N, v(N_sigma(W+)) = 4N exactly, and by bilinearity G = N_sigma(W+) B(p, sigma p) with p = q / W+:
              v(G) = 4N + v(B(p, sigma p)),
          the reduced form carrying n + E_min + excess.  Checked on all configurations of the harness.
  (3) [P] / [T] Hooks.  Section 60's series is a hook expansion: with e1 e_(j-1) - e_j = s_(2,1^(j-2)) (dual Jacobi-Trudi), exactly
              Q1 = sum_(j odd >= 3) 2^((N-j)/2) s_(2,1^(j-2))(eta) = s_(2,1^(N-2))(eta) + 2 s_(2,1^(N-4))(eta) + ...,
          and to leading order q~2 = s_(2,2,2,1^(N-4)) + (N - 1) s_(2,1^(N-2)) (e3 e_(N-1) - e2 e_N = s_(2,2,2,1^(N-4))).  Since
          W+ = -e_N(nu), the same leading terms hold in the hole alphabet nu = eta - sqrt2.  On the named level-64 seeds the leading hook is
          at least 62 ticks (q1) and 28 ticks (q~2) above the remainder, in either alphabet.
  (4) [P] Lagrange's identity: s_(2,1^(N-2))(nu) = e1 e_(N-1) - e_N = (N^2 - 1) e_N + sum_(i<j) (nu_i - nu_j)^2 prod_(k != i,j) nu_k, i.e.
          s_(2,1^(N-2))(nu) / e_N(nu) = (sum nu)(sum 1/nu) - 1 = (N^2 - 1) + sum_(i<j) (eta_i - eta_j)^2 / (nu_i nu_j): to leading order the first
          Pell coordinate is the 2-adic Cauchy-Schwarz defect of the distances to the hole (N^2 - 1 = 48 is four turns deep for N = 7).  Polynomial identity, checked on random
          integers for N = 5, 7, 9.  Its depth is NOT the first odd pair tier: [T] (scratch pairtier.py) on 300 random seven-point configurations at level 64 the tier
          law (first pair distance 2^v2(k_i - k_j) with odd multiplicity gives depth 2^(v+1)) holds on 187 and the depth is shallower on 113 (the even
          tiers leave a carry): named rows below.
  (5) [T] Constants: v(lambda) = -2, v(e1) = 2, v(e2 + N - 1) = 4 on every configuration of the harness (N = 7, level 64), so the whole depth is in
          the two centre distances Y* - Y1, Y* - Y2 and the fold-plane trace.
  (6) [T] Negatives (scratch runs seeds.py / fp_census.py of this note, 120 random two-pair seeds at 64 and 150 random sets at 128):
          (a) the fold-plane split (tie offset w - 4N - E_min, excess over the tie excT) is not the pencil split (kappa, rho) of section 147:
              named rows below;
          (b) "rho > 0 only in the square class" is false: [125, 73, 105, 13, 121, 89, 33] is ramified (excT = 52) with rho = 16, and
              [113, 97, 81, 9, 25, 57, 53] is square-class (excT = 68) with rho = -8;
          (c) at level 64 every sampled set without a quarter-turn pair has (tie offset, excT) = (12, 4); this does not persist: at 128
              [scratch] excT reaches 68 without quarter-turn pairs (not re-run here).
Runtime: about 3 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def tau(C, a):
    n, r = C.n, [0] * C.n
    for e, c in enumerate(a):
        if c:
            f = (e * (1 + n // 2)) % (2 * n)
            if f < n:
                r[f] += c
            else:
                r[f - n] -= c
    return r


def esym(C, vs, m):
    e = [C.mono(0)] + [[0] * C.n for _ in range(m)]
    for v in vs:
        for r in range(m, 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    return e


def pell(C, ks):
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    a, b = [0] * C.n, C.mono(0)
    for v in eta:
        a, b = C.sub(b, C.mul(v, a)), C.sub(C.scal(2, a), C.mul(v, b))
    e = esym(C, eta, 3)
    return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))


def hole(C, ks):
    n, N = C.n, len(ks)
    r2 = C.add(C.mono(n // 4), C.mono(-n // 4))
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    Wp, Wm = C.mono(0), C.mono(0)
    for v in eta:
        Wp, Wm = C.mul(Wp, C.sub(r2, v)), C.mul(Wm, C.sub(C.scal(-1, r2), v))
    return r2, eta, Wp, Wm


def claim1(C, ks):
    N = len(ks)
    r2, eta, Wp, Wm = hole(C, ks)
    e = esym(C, eta, 3)
    q1, q2 = pell(C, ks)
    qt2 = C.add(q2, C.scal(N - 1, q1))
    a2, b2 = C.add(e[3], C.scal(N - 1, e[1])), C.add(e[2], C.scal(N - 1, C.mono(0)))
    assert C.mul(C.scal(2, r2), q1) == C.sub(C.mul(Wp, C.add(e[1], r2)), C.mul(Wm, C.sub(e[1], r2))), ("claim 1 q1", ks)
    cp, cm = C.add(a2, C.mul(r2, b2)), C.sub(a2, C.mul(r2, b2))
    assert C.mul(C.scal(2, r2), qt2) == C.sub(C.mul(Wp, cp), C.mul(Wm, cm)), ("claim 1 q~2", ks)
    G = C.add(C.mul(qt2, tau(C, q1)), C.mul(tau(C, qt2), q1))
    assert G == C.G(ks), ("certificate", ks)
    return r2, eta, Wp, Wm, e, q1, qt2, b2, G


def schur_hooks(C, vs):
    N = len(vs)
    e = esym(C, vs, N)
    h1 = C.sub(C.mul(e[1], e[N - 1]), e[N])                      # s_(2,1^(N-2))
    h3 = C.sub(C.mul(e[3], e[N - 1]), C.mul(e[2], e[N]))         # s_(2,2,2,1^(N-4))
    return h1, C.add(h3, C.scal(N - 1, h1))


if __name__ == "__main__":
    t0 = time.time()
    C32, C64 = Cyc(32), Cyc(64)
    named = ([1, 5, 9, 25, 33, 49, 57], [1, 5, 17, 25, 33, 49, 61], [65, 5, 73, 17, 33, 101, 49], [1, 13, 41, 57, 85, 101, 117],
             [125, 73, 105, 13, 121, 89, 33], [113, 97, 81, 9, 25, 57, 53], [41, 73, 25, 61, 1, 5, 97], [53, 5, 13, 121, 33, 25, 1])
    # (1) exact secant form
    claim1(C32, [1, 9, 13, 29, 37])
    claim1(C64, [1, 5, 9, 29, 53, 61, 77, 105, 121])
    for ks in named:
        claim1(C64, ks)
    print(f"(1) 2 sqrt2 q1 = W+(e1 + sqrt2) - W-(e1 - sqrt2) and 2 sqrt2 q~2 = W+ c+ - W- c-, exactly (N = 5, 7, 9) [{time.time() - t0:.0f} s]")
    # (2) hole norm 4N; (5) constants
    for ks in named:
        N = len(ks)
        r2, eta, Wp, Wm, e, q1, qt2, b2, G = claim1(C64, ks)
        assert C64.val(Wp) == 2 * N and C64.val(C64.mul(Wp, tau(C64, Wp))) == 4 * N, ("claim 2", ks)
        E = min(energy(S, 64) for S in itertools.combinations(ks, 5))
        assert C64.val(G) - 4 * N >= 64 + E, ("claim 2 floor", ks)
        assert C64.val(C64.sub(Wm, Wp)) - C64.val(Wp) - 96 == -2, ("claim 5 lambda", ks)
        assert C64.val(e[1]) == 2 and C64.val(b2) == 4, ("claim 5", ks)
    print(f"(2) v(omega(sqrt2)) = 2N, v(N_sigma omega(sqrt2)) = 4N, v(G) - 4N >= n + E_min; (5) v(lambda) = -2, v(e1) = 2, v(e2 + N - 1) = 4 [{time.time() - t0:.0f} s]")
    # (3) hooks: exact series for Q1, leading hooks in eta and in nu
    for ks in named:
        N = len(ks)
        r2, eta, Wp, Wm, e, q1, qt2, b2, G = claim1(C64, ks)
        E = esym(C64, eta, N)
        ser = [0] * 64
        for j in range(3, N + 1, 2):
            ser = C64.add(ser, C64.scal(2 ** ((N - j) // 2), C64.sub(C64.mul(E[1], E[j - 1]), E[j])))
        assert ser == q1, ("claim 3 series", ks)
        for alph in (eta, [C64.sub(v, r2) for v in eta]):
            h1, h2 = schur_hooks(C64, alph)
            m1 = C64.val(C64.sub(q1, h1)) - C64.val(q1)
            m2 = C64.val(C64.sub(qt2, h2)) - C64.val(qt2)
            assert m1 >= 62 and m2 >= 28, ("claim 3", ks, m1, m2)
    print(f"(3) Q1 = sum 2^((N-j)/2) s_(2,1^(j-2))(eta) exactly; leading hooks s_(2,1^5), s_(2,2,2,1^3) + 6 s_(2,1^5) to >= 62 / 28 ticks in eta and in nu [{time.time() - t0:.0f} s]")
    # (4) Lagrange identity on random integers; tier law rows
    rng = random.Random(5)
    for N in (5, 7, 9):
        for _ in range(20):
            nu = [rng.randrange(-50, 50) or 1 for _ in range(N)]
            e = [1] + [sum(map(lambda c: eval('*'.join(map(str, c))) if c else 1, itertools.combinations(nu, r))) for r in range(1, N + 1)]
            rhs = (N * N - 1) * e[N] + sum((nu[i] - nu[j]) ** 2 * eval('*'.join(str(nu[k]) for k in range(N) if k not in (i, j)))
                                            for i, j in itertools.combinations(range(N), 2))
            assert e[1] * e[N - 1] - e[N] == rhs
    def p1depth(ks):
        r2, eta, Wp, Wm = hole(C64, ks)
        return C64.val(pell(C64, ks)[0]) - C64.val(Wp)
    def tier(ks):
        cnt = {}
        for a, b in itertools.combinations(ks, 2):
            v = v2((a - b) % 128)
            cnt[v] = cnt.get(v, 0) + 1
        return min(2 ** (v + 1) for v, c in cnt.items() if c % 2)
    assert p1depth([53, 45, 57, 5, 41, 77, 21]) == 24 and tier([53, 45, 57, 5, 41, 77, 21]) == 32
    assert p1depth([21, 65, 93, 89, 45, 49, 117]) == 24 and tier([21, 65, 93, 89, 45, 49, 117]) == 64
    print(f"(4) Lagrange identity (N = 5, 7, 9); the Cauchy-Schwarz defect carries below its first odd pair tier (24 < 32, 24 < 64) [{time.time() - t0:.0f} s]")
    # (6) negatives: fold-plane split versus pencil split
    def fast_pencil_split(C, ks):
        n, N, M = C.n, len(ks), C.n // 2
        vals = [C.mul(C.mono(2 * N * m), C.G([(k + m) % (2 * n) for k in ks])) for m in range(M)]
        cs = []
        for j in range(N + 1):
            s = [0] * n
            for m in range(M):
                s = C.add(s, C.mul(C.mono(-4 * m * j), vals[m]))
            cs.append([c // M for c in s])
        mu = min(v for v in (C.val(c) for c in cs) if v is not None)
        E = min(energy(S, n) for S in itertools.combinations(ks, 5))
        vG = C.val(C.G(ks))
        return mu - n - E, vG - mu - 4 * N
    def foldsplit(C, ks):
        n, N = C.n, len(ks)
        q1, q2 = pell(C, ks)
        qt2 = C.add(q2, C.scal(N - 1, q1))
        A = C.mul(qt2, tau(C, q1))
        vT, vD = C.val(C.sub(A, tau(C, A))) - n, C.val(C.add(A, tau(C, A))) - n
        w = C.val(q1) + C.val(qt2)
        assert w == min(vT, vD)
        E = min(energy(S, n) for S in itertools.combinations(ks, 5))
        return w - 4 * N - E, vT - w
    rows = (([1, 5, 9, 25, 33, 49, 57], (40, 8), (-28, 76)), ([1, 5, 17, 25, 33, 49, 61], (56, -8), (4, 44)),
            ([125, 73, 105, 13, 121, 89, 33], (48, 16), (12, 52)), ([113, 97, 81, 9, 25, 57, 53], (48, -8), (-28, 68)))
    for ks, pen, fold in rows:
        assert fast_pencil_split(C64, ks) == pen and foldsplit(C64, ks) == fold, (ks, fast_pencil_split(C64, ks), foldsplit(C64, ks))
    print(f"(6) (kappa, rho) vs (tie offset, excT): (40, 8)/(-28, 76), (56, -8)/(4, 44), (48, 16)/(12, 52) ramified, (48, -8)/(-28, 68) square [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
