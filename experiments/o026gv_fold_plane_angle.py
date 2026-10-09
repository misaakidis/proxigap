"""o026gv -- the certificate as the fold-plane inner product of the two Pell coordinates, and the Pythagorean identity (framework §47).

Setting: q_j = Q_j / zeta in Z[zeta_n]; the fold plane is Q(zeta_n) over Q(zeta_{n/2}) with x = A + zeta_n B, norm N(x) = A^2 - d B^2,
d = zeta_{n/2}, half turn sigma (zeta_n -> -zeta_n), and polar form <x, y> = (x sigma y + y sigma x)/2 = A_x A_y - d B_x B_y.
Claims (levels 32, 64; N = 5, 7; random admissible configurations):
  (1) [P]/[T] Tr(q_2 sigma q_1) = 2 <q_1, q_2>, so G = 2 u <q_1, q_2 + (N-1) q_1> with u a root of unity (section 25).
  (2) [P]/[T] Lagrange: <q_1, q_2>^2 = N(q_1) N(q_2) + d det^2, det = A_1 B_2 - A_2 B_1 (the odd channel of q_2 sigma q_1), exact.
  (3) [P]/[T] v(N(q_1) N(q_2)) = 2 w with w = v(q_1) + v(q_2) (norms), and v(d det^2) >= v(N(q_1) N(q_2)) always (the odd channel is never
              shallower than the norms).  With U = -d det^2 / (N(q_1) N(q_2)) (= sin^2 of the fold-plane angle), in the regular regime (constant
              term 2(N-1) N(q_1) deeper than the trace) v(G) = n + v(T): equal to n + w + v(1 - U)/2 when the two terms tie (U a unit, the
              cancellation case) and to n + w exactly when d det^2 is strictly deeper (U non-unit, cos of the angle a unit, zero excess over the
              tie: e.g. (25, 33, 53, 65, 85, 113, 121) at level 64, v(N N) = 264 < v(d det^2) = 288, v(G) = 196 = 64 + 132).  In the exceptional
              regime v(G) < n + v(T) (e.g. (5, 29, 77, 81, 85, 109, 125) at level 64: v(G) = 204 < 212).
  (4) [P]/[T] the square-class dichotomy (section 49).  With M = -N(q_1)N(q_2)/zeta_{n/2}, the identity reads T^2 = -zeta_{n/2}(M - det^2), so the
              excess over the tie, v(G) - n - w, is half the relative depth of M - det^2.  In K = Q_2(zeta_{n/2}) (ramification e = n/4) a unit that
              is not a square is at relative depth at most 2e in K-units, i.e. at most 2n in level units, from every square (Hensel: U^(2e+1) consists
              of squares); hence if the unit part of M is not a square in K the excess is at most n, one turn.  Conversely an excess above n forces M
              to be a square: the five-point configurations (5, 21, 25, 93, 117) and (13, 25, 65, 105, 121) at level 64 have excess 68 > 64, so
              there M is a 2-adic square.  Both cases occur.
Runtime: seconds.
"""
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402


def pell_coords(C, ks):
    n = C.n
    X = [C.mono(k) for k in ks]
    Xi = [C.mono(-k) for k in ks]
    eta = [C.add(p, q) for p, q in zip(X, Xi)]
    e = [C.mono(0)] + [[0] * n for _ in range(len(ks))]
    for v in eta:
        for r in range(len(ks), 0, -1):
            e[r] = C.add(e[r], C.mul(v, e[r - 1]))
    a, b = [0] * n, C.mono(0)
    for et in eta:
        a, b = C.sub(b, C.mul(et, a)), C.sub(C.scal(2, a), C.mul(et, b))
    Q1 = C.add(C.mul(e[1], a), b)
    Q2 = C.add(C.mul(e[3], a), C.mul(e[2], b))
    zinv = C.mono(2 * n - 1)
    return C.mul(Q1, zinv), C.mul(Q2, zinv)


def channels(C, v):
    n = C.n
    assert all(v[e] == 0 for e in range(1, n, 2))
    A = [v[e] if e % 4 == 0 else 0 for e in range(n)]
    B = C.mul([v[e] if e % 4 == 2 else 0 for e in range(n)], C.mono(2 * n - 2))
    return A, B


def sigma(C, v):
    return [(-1) ** (e // 2) * v[e] if e % 2 == 0 else v[e] for e in range(C.n)]


def check(C, ks):
    n = C.n
    N = len(ks)
    d = C.mono(4)
    q1, q2 = pell_coords(C, ks)
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    det = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    N1, N2 = C.mul(q1, sigma(C, q1)), C.mul(q2, sigma(C, q2))
    z = C.mul(q2, sigma(C, q1))
    assert C.add(z, sigma(C, z)) == C.scal(2, T), ("claim 1", ks)
    lag = C.sub(C.mul(T, T), C.add(C.mul(N1, N2), C.mul(d, C.mul(det, det))))
    assert all(c == 0 for c in lag), ("claim 2", ks)
    vNN, vdd = C.val(C.mul(N1, N2)), C.val(C.mul(d, C.mul(det, det)))
    w = C.val(q1) + C.val(q2)
    assert vNN == 2 * w and vdd >= vNN, ("claim 3 inequality", ks, vNN, vdd)
    tie = vdd == vNN
    assert (C.val(T) >= w) if tie else (C.val(T) == w), ("claim 3 T", ks)
    const = C.scal(2 * (N - 1), N1)
    vG = C.val(C.G(ks))
    regular = C.val(const) > n + C.val(T)
    if regular:
        assert vG == n + C.val(T), ("claim 3 regular", ks, vG, n + C.val(T))
    else:
        assert vG < n + C.val(T), ("claim 3 exceptional", ks)
    return regular, tie


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(9)
    reg = exc = ties = 0
    for n in (32, 64):
        C = Cyc(n)
        ks_all = list(range(1, 2 * n, 4))
        for N in (5, 7):
            for _ in range(4):
                while True:
                    ks = sorted(rng.sample(ks_all, N))
                    if len({k % n for k in ks}) == N:
                        break
                regular, tie = check(C, ks)
                reg += regular
                exc += not regular
                ties += tie
    C64 = Cyc(64)
    for ks in ([5, 21, 25, 93, 117], [13, 25, 65, 105, 121]):
        q1, q2 = pell_coords(C64, ks)
        w = C64.val(q1) + C64.val(q2)
        assert C64.val(C64.G(ks)) - 64 - w == 68, ("claim 4", ks)
    for ks, vexp in (([25, 33, 53, 65, 85, 113, 121], 196), ([5, 29, 77, 81, 85, 109, 125], 204)):
        assert Cyc(64).val(Cyc(64).G(ks)) == vexp
        check(Cyc(64), ks)
    print(f"claim 4: two level-64 five-point configurations have excess 68 over the tie, above one turn, so M is a square there")
    print(f"claims 1-3 hold on {reg + exc} configurations at levels 32 and 64 ({reg} regular, {exc} exceptional, {ties} with the two Pythagorean terms tied); the two named level-64 cases confirmed")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
