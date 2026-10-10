"""o026gw -- the square class of the Pell norm product, with the full second vector; the dichotomy sharpened by the data (framework section 57).

Setting (o026gv): q_1 = Q_1/zeta, q_2 = Q_2/zeta in Z[zeta_n], fold plane Q(zeta_n) over K = Q(zeta_{n/2}), x = A + zeta_n B, <x, y> = A_x A_y - d B_x B_y,
d = zeta_{n/2}.  The certificate pairs q_1 with the FULL second vector q~2 = q_2 + (N - 1) q_1, so the right triangle of section 54 is the one of
(q_1, q~2): T~ = <q_1, q~2>, D = det(q_1, q~2) = det(q_1, q_2), M~ = -N(q_1)N(q~2)/d = N(q~2 sigma q_1 / zeta_n), T~^2 = -d (M~ - D^2),
tie w~ = v(q_1) + v(q~2), excess = v(G) - n - w~.  The square test is Hensel lifting in K = Q_2(zeta_{n/2}) (ramification e = n/4) by multiplication
with squares only: a unit u is a square iff the chain u <- u(1 + pi^{k/2})^2 at even k = v_K(u - 1) < 2e reaches k > 2e; it is not a square if the
chain reaches an odd k < 2e or k = 2e (residue field F_2, Artin-Schreier x^2 + x + 1 irreducible).
Claims.
  (0) [T] the square test: squares of random elements, -7, 17, zeta_{n/2}^2 are squares; 3, 5, zeta_{n/2}, -d = N(zeta_n) are not; 2 is a square
          iff e is even (levels 16, 32, 64).
  (1) [P]/[T] v(G) = n + v(T~) for every configuration (G = 2u T~, u a root of unity), so the "regular / exceptional regime" of o026gv claim 3 is
          an artefact of pairing q_1 with q_2 alone; with q~2 there is no case split.  [X] on o026gv's statement "in the exceptional regime
          v(G) < n + v(T)": with T = <q_1, q_2> the constant term can also cancel the trace and make G deeper, e.g. (5, 13, 45, 61, 85, 117, 121) at
          level 64 has v(G) = 220 > n + v(T) = w + 108.
  (2) [P]/[T] the dichotomy for (q_1, q~2): if M~ is not a square in K the excess over the tie is at most n.  Level 32, every admissible
          configuration: N = 5 (1792): non-square with excess 4 (256) or 20 (512), square with excess 28 (1024); N = 7 (1024): all non-square,
          excess 4.  Level 64, 150 random configurations each: N = 5 non-square excess in {4, 20, 28, 36, 44, 52}, square in {60, 68};
          N = 7 non-square excess in {0, 4, 12, 20, 28, 36, 44, 52}, square in {60, 68, 76}.
  (3) [M] sharper than Hensel in every checked case: M~ is a square iff the excess is at least n - 4; non-squares stop at n - 12 (Hensel allows n).
  (4) [T] in every tie case the excess is four times an odd number (v_K(T~/D), the K-depth of the cotangent of the fold-plane angle, is odd);
          the tie fails only with excess 0.
  (5) [T] five points: w~ + excess = 20 + E (E the energy of the five points) on all 1792 configurations at level 32 and the 150 at level 64:
          the five-point lemma v(G) = 4N + n + E read as a conservation law between the depth of the Pell coordinates and the Pythagorean cancellation.
  (6) [P]/[T] N = 3: q~2 = q_2 + 2 q_1 = 0 (Q_2 = -2 Q_1, o026gu claim 5), so G = 0 identically; the certificate is empty below five points
          (all 448 admissible three-point configurations at level 32).
Runtime: about 40 s.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def power(C, a, k):
    r = C.mono(0)
    for _ in range(k):
        r = C.mul(r, a)
    return r


def is_square(CK, X):
    """X in Z[zeta_{n/2}] (CK = Cyc(n/4), so v(2) = n/4): is X a square in Q_2(zeta_{n/2})?"""
    e = CK.n
    k0 = CK.val(X)
    if k0 is None:
        return None
    if k0 % 2:
        return False
    pi = CK.sub(CK.mono(1), CK.mono(0))
    pik0 = power(CK, pi, k0)
    X, P = CK.mul(X, pik0), CK.mul(pik0, pik0)
    while True:
        k = CK.val(CK.sub(X, P))
        if k is None:
            return True
        k -= 2 * k0
        if k > 2 * e:
            return True
        if k % 2 or k == 2 * e:
            return False
        s = CK.add(CK.mono(0), power(CK, pi, k // 2))
        X = CK.mul(X, CK.mul(s, s))


def to_K(C, v):
    assert all(v[e] == 0 for e in range(C.n) if e % 4)
    return [v[4 * j] for j in range(C.n // 4)]


def claim_0(n):
    CK = Cyc(n // 4)
    rng = random.Random(3)
    for _ in range(20):
        r = [rng.randint(-5, 5) for _ in range(CK.n)]
        if CK.val(r) is not None:
            assert is_square(CK, CK.mul(r, r)) is True
    one = CK.mono(0)
    assert [is_square(CK, CK.scal(c, one)) for c in (3, 5, -7, 17)] == [False, False, True, True]
    assert is_square(CK, CK.mono(1)) is False and is_square(CK, CK.mono(2)) is True
    assert is_square(CK, CK.scal(-1, CK.mono(1))) is False
    assert is_square(CK, CK.scal(2, one)) is (CK.n % 2 == 0)


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def analyse(C, CK, ks):
    n, N, d = C.n, len(ks), C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    det = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    NN = C.mul(C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t)))
    sq = is_square(CK, to_K(C, C.scal(-1, C.mul(NN, C.mono(-4)))))
    w = C.val(q1) + C.val(q2t)
    vG = C.val(C.G(ks))
    assert vG == n + C.val(T), ("claim 1", ks, vG, n + C.val(T))
    tie = C.val(C.mul(d, C.mul(det, det))) == C.val(NN)
    exc = vG - n - w
    assert sq or exc <= n, ("claim 2 Hensel", ks, exc)
    assert sq == (exc >= n - 4), ("claim 3", ks, sq, exc)
    assert (exc // 4) % 2 == 1 and exc % 4 == 0 if tie else exc == 0, ("claim 4", ks, tie, exc)
    if N == 5:
        assert w + exc == 20 + energy(ks, n), ("claim 5", ks, w, exc, energy(ks, n))
    return sq, tie, exc


def admissible(ks_all, n, N):
    return [ks for ks in itertools.combinations(ks_all, N) if len({k % n for k in ks}) == N]


if __name__ == "__main__":
    import time

    t0 = time.time()
    for n in (16, 32, 64):
        claim_0(n)
    print("(0) square test sane at levels 16, 32, 64")
    C32, CK32 = Cyc(32), Cyc(8)
    tab = Counter()
    for N in (5, 7):
        for ks in admissible(range(1, 64, 4), 32, N):
            tab[(N,) + analyse(C32, CK32, ks)] += 1
    assert tab[(5, False, True, 4)] == 256 and tab[(5, False, True, 20)] == 512 and tab[(5, True, True, 28)] == 1024
    assert tab[(7, False, True, 4)] == 1024 and sum(tab.values()) == 2816
    print(f"(1)-(5) level 32, all 2816 five- and seven-point configurations: {dict(sorted(tab.items()))}")
    C64, CK64 = Cyc(64), Cyc(16)
    tab64 = Counter()
    for N in (5, 7):
        rng = random.Random(6400 + N)
        for ks in rng.sample(admissible(range(1, 128, 4), 64, N), 150):
            tab64[(N,) + analyse(C64, CK64, ks)] += 1
    assert {k[3] for k in tab64 if k[0] == 5 and k[1]} == {60, 68} and {k[3] for k in tab64 if k[0] == 7 and k[1]} == {60, 68, 76}
    assert max(k[3] for k in tab64 if not k[1]) == 52
    print(f"(1)-(5) level 64, 150 random five- and 150 seven-point configurations: {dict(sorted(tab64.items()))}")
    ks = [5, 13, 45, 61, 85, 117, 121]
    q1, q2 = pell_coords(C64, ks)
    A1, B1 = channels(C64, q1)
    A2, B2 = channels(C64, q2)
    T = C64.sub(C64.mul(A1, A2), C64.mul(C64.mono(4), C64.mul(B1, B2)))
    assert C64.val(C64.G(ks)) == 220 > 64 + C64.val(T) == C64.val(q1) + C64.val(q2) + 108
    print("(1) [X] level 64, (5, 13, 45, 61, 85, 117, 121): v(G) = 220 > n + v(<q_1, q_2>) = w + 108; with q~2 the identity v(G) = n + v(T~) holds")
    for ks in admissible(range(1, 64, 4), 32, 3):
        q1, q2 = pell_coords(C32, ks)
        assert C32.add(q2, C32.scal(2, q1)) == [0] * 32 and C32.G(ks) == [0] * 32
    print("(6) N = 3: q~2 = 0 and G = 0 for all 448 admissible configurations at level 32")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
