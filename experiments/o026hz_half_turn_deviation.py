"""o026hz -- the two Pell deviations are half-turn images of each other up to the certificate (framework section 85).

With u_j = q_j / sigma(q_j) - 1 (q_1 = Q_1/zeta, q~2 = (Q_2 + (N-1)Q_1)/zeta, sigma the half turn of the fold plane), exactly:
    u_1 + u_2 + 2 = 2 T / (sigma q_1 * sigma q~2)          (T = <q_1, q~2> the certificate up to a unit)
    u_2 - u_1     = 2 zeta_n D / (sigma q_1 * sigma q~2)    (D = det(q_1, q~2) the anti-certificate)
because q_1/sigma q_1 + q~2/sigma q~2 = Tr(q~2 sigma q_1)/(sigma q_1 sigma q~2) and the difference is the odd channel.  In the digit language of
section 80 (S: u -> -2 - u the half turn), u_2 = S(u_1) + 2T/(sigma q_1 sigma q~2): the second Pell deviation is the half-turn image of the first,
corrected by the certificate.
Claims.
  (1) [P]/[T] both identities, exactly, on five- and seven-point configurations at levels 32 and 64.
  (2) [P]/[T] depths: v(u_1 + u_2 + 2) = n + exc_T and v(u_2 - u_1) = n + exc_D, exc_T = v(T) - w~, exc_D = v(D) - w~ (one of them 0, the other
          4 * odd): the excess over the tie is the depth beyond one turn of u_2 - S(u_1), i.e. of how far the two deviations fail to be half-turn
          images; each deviation alone has depth n - 2 (channel cancellation 2, o026hq), so the agreement is of the second and higher digits.
  (3) [D] status: this is the missing theorem in the language of periodicities (the half turn S of period 2 relating the two Pell vectors); it is
          not proved here.  What is proved: the identities, the parity (one of exc_T, exc_D is 0 and the other 4 * odd), the ramified bound (exc <= n - 12
          when the norm product is a 2-adic non-square), and the octave step (each fold of the plane adds one turn to the depth of sin 2phi).
Runtime: about 30 s.
"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gy_parity_law import divide  # noqa: E402
from o026hp_doubled_angle import val_frac  # noqa: E402


def check(C, ks):
    n, N = C.n, len(ks)
    d = C.mono(4)
    one = [Fraction(1)] + [Fraction(0)] * (n - 1)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = C.sub(C.mul(A1, A2), C.mul(d, C.mul(B1, B2)))
    D = C.sub(C.mul(A1, B2), C.mul(A2, B1))
    w = C.val(q1) + C.val(q2t)
    excT, excD = C.val(T) - w, C.val(D) - w
    assert min(excT, excD) == 0 and (max(excT, excD) // 4) % 2 == 1
    den = C.mul(sigma(C, q1), sigma(C, q2t))
    u1 = [a - b for a, b in zip(divide(C, q1, sigma(C, q1)), one)]
    u2 = [a - b for a, b in zip(divide(C, q2t, sigma(C, q2t)), one)]
    s = [a + b for a, b in zip(u1, u2)]
    s[0] += 2
    assert s == divide(C, C.scal(2, T), den), ("identity T", ks)
    assert [a - b for a, b in zip(u2, u1)] == divide(C, C.scal(2, C.mul(C.mono(2), D)), den), ("identity D", ks)
    assert val_frac(C, s) == n + excT and val_frac(C, [a - b for a, b in zip(u2, u1)]) == n + excD, ("depths", ks)
    assert val_frac(C, u1) == n - 2 and val_frac(C, u2) == n - 2, ("deviation depth", ks)
    return excT + excD


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(85)
    out = []
    for n, N, reps in ((32, 5, 12), (32, 7, 12), (64, 5, 6), (64, 7, 8)):
        C = Cyc(n)
        done = 0
        while done < reps:
            ks = sorted(rng.sample(range(1, 2 * n, 4), N))
            if len({k % n for k in ks}) < N:
                continue
            out.append(check(C, ks))
            done += 1
    print(f"(1)-(2) u_1 + u_2 + 2 = 2T/(sigma q_1 sigma q~2) and u_2 - u_1 = 2 zeta_n D/(sigma q_1 sigma q~2) exactly, depths n + exc_T and n + exc_D, on {len(out)} configurations; excesses {sorted(set(out))}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
