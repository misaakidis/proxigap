"""o026hp -- the 2-adic angle of the doubled fold-plane rotation: the excess is the depth of the logarithm of -Z^2/N(Z) beyond one turn
(framework section 75).

Setting (sections 54, 57, 66, 73): Z = T + zeta_n D in the fold plane L = K(zeta_n), N(Z) = T^2 - d D^2, d = zeta_{n/2}; tie w~ = v(q_1) + v(q~2),
exc_T = v(T) - w~, exc_D = v(D) - w~ (one of them is 0 and the other is 4 times an odd number, by the parity law of o026hf).
Claims.
  (1) [P]/[T] cos 2phi = (T^2 + d D^2)/N(Z) is a unit: v_K(T) and v_K(D) have opposite parity, so T^2 and d D^2 never tie; and
          v(sin 2phi) = v(2TD/N(Z)) = n + exc_T + exc_D.  Hence the doubled rotation rho^2 = Z^2/N(Z) (norm one, no square root needed) is congruent to
          eps = +-1 to depth n + exc (eps = -1 when T is the deep leg, +1 when D is), and under further doublings the sine gains exactly one turn per
          octave while the cosine stays a unit: v(sin 2^j phi) = (j - 1) n + v(sin 2phi) for j >= 1.  The fold-plane angle flows to the axis.
  (2) [P]/[T] the 2-adic logarithm Theta = log_L(eps rho^2) converges (v(eps rho^2 - 1) >= n > n/2), lies in the odd channel zeta_n K (norm one
          forces trace zero), and
              v(Theta) = v(sin 2phi) = n + exc_T + exc_D:
          the excess over the tie is the depth of the 2-adic angle of the doubled rotation beyond one turn, with no square-class condition.  The
          angle phi itself needs sqrt(N(Z)) in K (the split case, section 57); the fold makes the angle exist.  Checked on five- and seven-point
          configurations at levels 32 and 64 (exact rational arithmetic, log series to 13 terms, even channel vanishing to the truncation depth).
  (3) [P] the glued wave of the fold-plane angle (section 70), W(phi) = the nearer chart = (deeper leg)/(shallower leg), has depth
          |v(T) - v(D)| = 4 * odd >= 4: the fold-plane angle is never within a click of a hole, by the parity law.
Runtime: about 1 min.
"""
import itertools
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords  # noqa: E402
from o026gy_parity_law import divide  # noqa: E402


def val_frac(C, v):
    L = 1
    for f in v:
        L = L * f.denominator // math.gcd(L, f.denominator)
    w = [int(f * L) for f in v]
    dv = C.val(w)
    return None if dv is None else dv - C.val([L] + [0] * (C.n - 1))


def mulf(C, a, b):
    n = C.n
    r = [Fraction(0)] * (2 * n)
    for i, p in enumerate(a):
        if p:
            for j, q in enumerate(b):
                if q:
                    r[i + j] += p * q
    return [r[i] - r[i + n] for i in range(n)]


def check(C, ks):
    n, N = C.n, len(ks)
    d = C.mono(4)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    NZ = C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
    w = C.val(q1) + C.val(q2t)
    excT, excD = C.val(T) - w, C.val(D) - w
    assert min(excT, excD) == 0 and (max(excT, excD) // 4) % 2 == 1 and max(excT, excD) % 4 == 0, ("claim 3", ks, excT, excD)
    cos2 = C.add(C.mul(T, T), C.mul(d, C.mul(D, D)))
    assert C.val(cos2) == C.val(NZ) == 2 * w, ("claim 1 cos unit", ks)
    vsin = n + C.val(T) + C.val(D) - C.val(NZ)
    assert vsin == n + excT + excD, ks
    # further doublings: Z^(2^j) channels
    Zp = C.add(T, C.mul(C.mono(2), D))
    prev = vsin
    for j in range(2, 4):
        Zp = C.mul(Zp, Zp)
        Z2 = C.mul(Zp, Zp)
        ev = [Z2[e] if e % 4 == 0 else 0 for e in range(n)]
        od = C.mul([Z2[e] if e % 4 == 2 else 0 for e in range(n)], C.mono(2 * n - 2))
        NZp = C.mul(Zp, [(-1) ** (e // 2) * Zp[e] if e % 2 == 0 else Zp[e] for e in range(n)])   # sigma
        vs = C.val(od) - C.val(NZp)
        assert C.val(ev) == C.val(NZp) and vs == prev + n, ("claim 1 doubling", ks, j, vs, prev)
        prev = vs
    # claim 2: logarithm
    Z = C.add(T, C.mul(C.mono(2), D))
    rho2 = divide(C, C.mul(Z, Z), NZ)
    one = [Fraction(1)] + [Fraction(0)] * (n - 1)
    eps = -1 if excT > 0 else 1
    u = [eps * a - b for a, b in zip(rho2, one)]
    assert val_frac(C, u) == vsin, ("claim 2 congruence", ks)
    logv = [Fraction(0)] * n
    uk = one[:]
    for k in range(1, 14):
        uk = mulf(C, uk, u)
        logv = [l + Fraction((-1) ** (k + 1), k) * c for l, c in zip(logv, uk)]
    even = [logv[e] if e % 4 == 0 else Fraction(0) for e in range(n)]
    odd = [logv[e] if e % 4 == 2 else Fraction(0) for e in range(n)]
    ve, vo = val_frac(C, even), val_frac(C, odd)
    assert vo == vsin and (ve is None or ve > 10 * vsin), ("claim 2 log", ks, ve, vo)
    return excT + excD


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(75)
    out = []
    for n, N, reps in ((32, 5, 3), (32, 7, 3), (64, 5, 2), (64, 7, 2)):
        C = Cyc(n)
        done = 0
        while done < reps:
            ks = sorted(rng.sample(range(1, 2 * n, 4), N))
            if len({k % n for k in ks}) < N:
                continue
            out.append((n, N, check(C, ks)))
            done += 1
    print(f"(1)-(3) cos 2phi a unit, sin 2phi of depth n + excess, one turn more per octave; log(eps rho^2) in the odd channel with v = n + excess; legs never tie: {out}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
