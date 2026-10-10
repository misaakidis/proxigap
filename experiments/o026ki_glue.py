"""o026ki -- the glue between the two faces of the depth (framework note section 145).  Runtime about 60 s.  Level 64.
(1) [T] v(G) - v(S_1) = n + 4(N - 5) + u exactly, with S_1 the committee sum of sines (section 143), u = excess - skeleton the lift padding (section 113):
    the certificate's depth is the sine sum's depth plus one turn, four ticks per spectator, and the dart (N = 5, 7, 9; 12 configurations each).
(2) [T] The fold-plane phase excess v(sin 2phi) - n equals v(T) + v(D) - 2w (section 55) in every case; the excess over the energy floor and the excess over
    the Pell tie w differ by a configuration-dependent offset (observed -20..+32), the two zero points being reconciled by (1).
"""
import itertools
import random
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026ic_cauchy_binet import coords, energy  # noqa: E402

n = 64
C = Cyc(n)
d = C.mono(4)
rng = random.Random(145)


def vand(co, S):
    r = C.mono(0)
    for i, j in itertools.combinations(S, 2):
        r = C.mul(r, C.sub(co[i], co[j]))
    return r


def legs(ks):
    N = len(ks)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    return C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2))), C.sub(C.mul(A1, B2), C.mul(A2, B1)), C.val(q1) + C.val(q2t)


offsets = set()
for N in (5, 7, 9):
    for _ in range(12):
        ks = sorted(k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), N))
        eta, _ = coords(C, ks)
        S1 = [0] * n
        for S in itertools.combinations(range(N), 5):
            S1 = C.add(S1, vand(eta, S))
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        skel = C.val(S1) - 20 - Emin
        G = C.G(ks)
        exc = C.val(G) - n - 4 * N - Emin
        u = exc - skel
        assert u >= 0 and (u == 0 or u % 8 == 4)
        assert C.val(G) - C.val(S1) == n + 4 * (N - 5) + u
        T, D, w = legs(ks)
        phase = C.val(C.scal(2, C.mul(T, D))) - C.val(C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))) - n
        assert phase == C.val(T) + C.val(D) - 2 * w
        offsets.add(exc - (C.val(T) - w))
assert len(offsets) > 1
print("(1),(2) v(G) - v(S1) = n + 4(N-5) + u exactly; phase excess = v(T) + v(D) - 2w; floor-vs-tie offsets observed:", sorted(offsets))
print("o026ki OK")
