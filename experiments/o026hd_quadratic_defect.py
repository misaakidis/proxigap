"""o026hd -- the quadratic defect of the Pell norm product decides the excess over the tie (framework section 64).

Setting (o026gw): q_1, q~2 = q_2 + (N - 1) q_1 the Pell coordinates in the fold plane Q(zeta_n) over K = Q(zeta_{n/2}), d = zeta_{n/2},
T~ = <q_1, q~2>, D = det(q_1, q~2), M~ = -N(q_1)N(q~2)/d, tie w~ = v(q_1) + v(q~2), excess = v(G) - n - w~ (level-2n units, v(2) = n).
K is totally ramified over Q_2 with e = n/4, a K-unit of depth is four level units.  The relative quadratic defect of M~ is
delta = sup_x v_K(M~ - x^2) - v_K(M~) (O'Meara 63A): infinite for a square, 2e when K(sqrt M~)/K is unramified, odd < 2e when it is ramified.
It is computed by o026gw's lifting chain, keeping the depth where the chain stops.  r = v_K(M~ - D^2) - v_K(M~).
Claims.
  (0) [P] classical / [T] the defect: delta(zeta_{n/2}) = 1, delta(1 + pi^j) = j for odd j < 2e, delta(5) = delta(3) = 2e (unramified),
          -1 and squares of random elements are squares, and delta is a square-class invariant (levels 16, 32, 64, 128).
  (1) [P]/[T] M~ - D^2 = -T~^2/d exactly, so r is even; no tie means r = 0.
  (2) [P] the defect law: if r < 2e - 2 then delta(M~) = r + 1 (x = D + T~ reaches odd depth r + 1 because v_K(1 + d) = 1, and an odd
          depth below 2e cannot be improved); with no tie delta = 1.  Since excess = 2r in level units:
              excess over the tie = 2(delta(M~) - 1) whenever K(sqrt M~)/K is ramified, which is exactly the range excess < n - 4.
          r = 2e - 2 forces M~ square or unramified (the two depth-(2e-1) terms cancel over F_2), r = 2e forces unramified, r > 2e square;
          hence delta = 2e - 1 never occurs and "M~ square => excess >= n - 4" (half of o026gw claim 3) is proved.
          [T] every configuration below obeys excess = 2(delta - 1) when M~ is not a square, r = delta - 1, and r >= 2e - 2 when it is.
  (3) [T] the unramified class never occurs (every non-square is ramified), the tie depth r is 2 mod 4 (o026gw claim 4), so the other half
          of claim 3 holds in every case checked: M~ square iff excess >= n - 4.
  (4) [T] the census: level 32, all 2816 five- and seven-point configurations: (delta, excess) = (3, 4) x 256, (11, 20) x 512, square (28)
          x 1024 for N = 5; (3, 4) x 1024 for N = 7.  Level 64 (o026gw's 150 + 150 samples, and 60 nine-point ones): ramified defects
          3, 7, ..., 27 with excess 4, 12, ..., 52, squares at 60, 68, 76.  Level 128 (200 random configurations each of N = 5, 7, 9): defects
          up to 59 with excess up to 116 = n - 12, squares at 124, 132, 140, 148.
Runtime: about 60 s.
"""
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gw_square_class import admissible, power, to_K  # noqa: E402


def defect(CK, X):
    """Relative quadratic defect of X in Q_2(zeta_{n/2}) (CK = Cyc(n/4), e = CK.n): None for a square, else 2e or an odd k < 2e."""
    e = CK.n
    k0 = CK.val(X)
    assert k0 is not None and k0 % 2 == 0
    pi = CK.sub(CK.mono(1), CK.mono(0))
    pik0 = power(CK, pi, k0)
    X, P = CK.mul(X, pik0), CK.mul(pik0, pik0)
    while True:
        k = CK.val(CK.sub(X, P))
        if k is None:
            return None
        k -= 2 * k0
        if k > 2 * e:
            return None
        if k % 2 or k == 2 * e:
            return k
        s = CK.add(CK.mono(0), power(CK, pi, k // 2))
        X = CK.mul(X, CK.mul(s, s))


def claim_0(n):
    CK = Cyc(n // 4)
    e, one = CK.n, CK.mono(0)
    pi = CK.sub(CK.mono(1), one)
    assert defect(CK, CK.mono(1)) == 1
    for j in range(1, 2 * e, 2):
        assert defect(CK, CK.add(one, power(CK, pi, j))) == j
    assert defect(CK, CK.scal(5, one)) == 2 * e and defect(CK, CK.scal(3, one)) == 2 * e
    assert defect(CK, CK.scal(-1, one)) is None
    rng = random.Random(n)
    for _ in range(10):
        s = [rng.randint(-4, 4) for _ in range(e)]
        if CK.val(s) is None:
            continue
        s2 = CK.mul(s, s)
        assert defect(CK, s2) is None
        assert defect(CK, CK.mul(s2, CK.mono(1))) == 1 and defect(CK, CK.scal(5, s2)) == 2 * e


def analyse(C, CK, ks):
    n, N = C.n, len(ks)
    e = CK.n
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = to_K(C, C.sub(C.mul(A1, A2), C.mul(C.mono(4), C.mul(B1, B2))))
    D = to_K(C, C.sub(C.mul(A1, B2), C.mul(A2, B1)))
    NN = C.mul(C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t)))
    M = to_K(C, C.scal(-1, C.mul(NN, C.mono(-4))))
    d = CK.mono(1)
    assert CK.add(CK.mul(d, CK.sub(M, CK.mul(D, D))), CK.mul(T, T)) == [0] * e, ("claim 1", ks)
    vM = CK.val(M)
    r = CK.val(CK.sub(M, CK.mul(D, D))) - vM
    tie = 2 * CK.val(D) == vM
    assert r % 2 == 0 and (tie or r == 0), ("claim 1", ks, r, tie)
    exc = C.val(C.G(ks)) - n - C.val(q1) - C.val(q2t)
    assert exc == 2 * r, ("excess = 2r", ks, exc, r)
    delta = defect(CK, M)
    if r < 2 * e - 2:
        assert delta == r + 1, ("claim 2 [P]", ks, delta, r)
    elif r == 2 * e - 2:
        assert delta in (None, 2 * e), ("claim 2 [P] boundary", ks, delta)
    elif r == 2 * e:
        assert delta == 2 * e, ("claim 2 [P] r = 2e", ks, delta)
    else:
        assert delta is None, ("claim 2 [P] r > 2e", ks, delta)
    assert delta != 2 * e, ("claim 3: unramified class", ks)
    assert (delta is None) == (exc >= n - 4), ("claim 3", ks, delta, exc)
    assert r % 4 == 2 if tie else r == 0, ("claim 3: r mod 4", ks, r)
    if delta is not None:
        assert exc == 2 * (delta - 1) and delta <= 2 * e - 3
    return delta, exc


def random_configs(n, N, count, seed):
    rng, pool, out = random.Random(seed), list(range(1, 2 * n, 4)), []
    while len(out) < count:
        ks = tuple(sorted(rng.sample(pool, N)))
        if len({k % n for k in ks}) == N:
            out.append(ks)
    return out


if __name__ == "__main__":
    t0 = time.time()
    for n in (16, 32, 64, 128):
        claim_0(n)
    print("(0) defect: zeta -> 1, 1 + pi^j -> j (j odd < 2e), 3 and 5 -> 2e, -1 and squares -> square, class-invariant; levels 16-128")
    C, CK = Cyc(32), Cyc(8)
    tab = Counter()
    for N in (5, 7):
        for ks in admissible(range(1, 64, 4), 32, N):
            tab[(N,) + analyse(C, CK, ks)] += 1
    assert tab == Counter({(5, 3, 4): 256, (5, 11, 20): 512, (5, None, 28): 1024, (7, 3, 4): 1024})
    print(f"(1)-(4) level 32, all 2816 five- and seven-point configurations: {dict(tab)}")
    C, CK = Cyc(64), Cyc(16)
    tab = Counter()
    for N in (5, 7):
        for ks in random.Random(6400 + N).sample(admissible(range(1, 128, 4), 64, N), 150):
            tab[(N,) + analyse(C, CK, ks)] += 1
    for ks in random_configs(64, 9, 60, 9064):
        tab[(9,) + analyse(C, CK, ks)] += 1
    ram = {k[1] for k in tab if k[1] is not None}
    assert ram == {1, 3, 7, 11, 15, 19, 23, 27} and max(k[2] for k in tab if k[1] is not None) == 52
    assert {k[2] for k in tab if k[1] is None} == {60, 68, 76}
    print(f"(1)-(4) level 64, 150 + 150 + 60 configurations (N = 5, 7, 9): ramified defects {sorted(ram)}, "
          f"squares at excess {sorted({k[2] for k in tab if k[1] is None})}")
    C, CK = Cyc(128), Cyc(32)
    tab = Counter()
    for N in (5, 7, 9):
        for ks in random_configs(128, N, 200, 12800 + N):
            tab[(N,) + analyse(C, CK, ks)] += 1
    assert max(k[2] for k in tab if k[1] is not None) == 116 and max(k[1] for k in tab if k[1] is not None) == 59
    assert {k[2] for k in tab if k[1] is None} == {124, 132, 140, 148}
    print(f"(1)-(4) level 128, 200 configurations each of N = 5, 7, 9: ramified defects up to 59 (excess up to 116 = n - 12), "
          f"squares at excess {sorted({k[2] for k in tab if k[1] is None})}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
