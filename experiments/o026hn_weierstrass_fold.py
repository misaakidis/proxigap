"""o026hn -- the fold as the Weierstrass substitution: the chart-independent function of the slope connects holes and poles (framework section 73).

Phi(t) = 2t/(1 + t^2) = 2/(t + 1/t) is invariant under inversion t -> 1/t, so it is a single function on the slope circle P^1 that does not know
which chart, tan or cot, it was written in; Phi(tan theta) = sin 2 theta, and (1 - t^2)/(1 + t^2) = cos 2 theta: the Weierstrass substitution is the
fold.  It is continuous through the holes (t = +-1, maxima +-1) and the poles (t = 0, infinity, zeros).
Claims.
  (1) [P]/[T]: 2 W/(1 + W^2) = sin 2 theta exactly for the glued wave W of section 70 (W = tan or cot, the formula does not care), on a fine grid; the
          corner of W becomes a smooth maximum and all overtones m >= 3 of W disappear.
  (2) [P]/[T]: 2-adically, for the point x = zeta^k, tan theta - i = -2 i x^2/(x^2 + 1), so v(tan theta - i) = n - v(x - i) - v(x + i); for every chiral k
          this is n - 2: the chiral slope sits on the light cone (the pole of the arctangent chart) to within two ticks of a full turn, while it is
          one click from the holes +-1 (o026hm).  Levels 32, 64, 128, all chiral k.
  (3) [P]/[T]: the fold's sine is the spectator weight, 2 sin 2 theta_k = -i (x_k^2 - x_k^-2), depth 4 = the two chords of x_k to +-i doubled; and
          2 cos 2 theta_k = eta(x_k^2), the folded real coordinate.
  (4) [P]/[T]: in the fold plane, for Z = T + zeta_n D (certificate T, anti-certificate D, plane's -1 = d), sin 2 phi = 2TD/(T^2 - d D^2) = 2TD/N(Z) and
          v(sin 2 phi) = n + (v(T) - w~) + (v(D) - w~): one turn plus the excesses of both legs over the tie (levels 32, 64; five and seven points).
          The continuous connection of the two legs through the hypotenuse measures the accident directly.
Runtime: seconds.
"""
import itertools
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026hk_fold_wave import W  # noqa: E402


def claim_1():
    for i in range(-2000, 2000):
        t = i * math.pi / 1000 + 1e-7
        w = W(t)
        assert abs(2 * w / (1 + w * w) - math.sin(2 * t)) < 1e-9, t


def claims_23(n):
    C = Cyc(n)
    I = C.mono(n // 2)
    for k in range(1, 2 * n, 4):
        x = C.mono(k)
        x2 = C.mul(x, x)
        s = C.mul(C.scal(-1, I), C.sub(x, C.mono(-k)))
        c = C.add(x, C.mono(-k))
        # tan - i = (s - i c)/c ; identity: (s - i c) * (x^2 + 1) == -2 i x^2 * c
        assert C.mul(C.sub(s, C.mul(I, c)), C.add(x2, C.mono(0))) == C.mul(C.scal(-2, C.mul(I, x2)), c), (n, k)
        vt = C.val(C.sub(s, C.mul(I, c))) - C.val(c)
        assert vt == n - C.val(C.sub(x, I)) - C.val(C.add(x, I)) == n - 2, (n, k, vt)
        two_sin2 = C.scal(-1, C.mul(I, C.sub(x2, C.mono(-2 * k))))
        assert two_sin2 == C.mul(s, c) and C.val(two_sin2) == 4, (n, k)      # 2 sin 2theta = (2 sin)(2 cos)
        assert C.add(x2, C.mono(-2 * k)) == C.sub(C.mul(c, c), C.scal(2, C.mono(0))), (n, k)


def claim_4(n, N, reps, rng):
    C = Cyc(n)
    d = C.mono(4)
    done = 0
    while done < reps:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if len({k % n for k in ks}) < N:
            continue
        done += 1
        q1, q2 = pell_coords(C, ks)
        q2t = C.add(q2, C.scal(N - 1, q1))
        A1, B1 = channels(C, q1)
        A2, B2 = channels(C, q2t)
        T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
        D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
        NZ = C.sub(C.mul(T, T), C.mul(d, C.mul(D, D)))
        assert NZ == C.mul(C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t)))
        w = C.val(q1) + C.val(q2t)
        vsin2 = n + C.val(T) + C.val(D) - C.val(NZ)
        assert vsin2 == n + (C.val(T) - w) + (C.val(D) - w), (n, ks)


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) 2W/(1 + W^2) = sin 2theta exactly on the glued wave")
    for n in (32, 64, 128):
        claims_23(n)
    print("(2)-(3) v(tan theta_k - i) = n - v(x - i) - v(x + i) = n - 2 for all chiral k; 2 sin 2theta = spectator weight of depth 4; 2 cos 2theta = eta(x^2); levels 32, 64, 128")
    rng = random.Random(73)
    for n, N in ((32, 5), (32, 7), (64, 5), (64, 7)):
        claim_4(n, N, 6, rng)
    print("(4) v(sin 2phi) = n + excess_T + excess_D in the fold plane, 24 configurations")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
