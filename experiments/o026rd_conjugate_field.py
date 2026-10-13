"""o026rd -- the mod induction is a Taylor expansion along the conjugate field: the sine vector is the cosine vector minus one turn times
the conjugate point, y = eta - 2 x-bar, so the sine-channel Pell coordinates are the cosine-channel ones expanded along sum_a x-bar_a d/d eta_a,
one turn per order; section 204's closed form is the first-order term (fold calculus section XX).

Setting.  On the ray x_a = (1 + T)^(k_a): cosine vector eta_a = x_a + x_a^(-1), sine vector y_a = x_a - x_a^(-1), fold vectors
eta' = eta^2 - 2, y' = eta y (double angle), Pell hyperbola eta^2 - y^2 = 4.  The real halved certificate is
Psi = W/2, W = (q2 + (N-1) q1) m1 - q1 (m2 - (N-1) m1), with (q1, q2) = pell(eta, +1) and (m1, m2) = pell(y, -1) (o026nl).

Claims (orbit (1, 5, 9, 17, 33, 37, 49) at 64 and two random chiral 7-sets, 300 coefficients).
  (1) [P] y = eta - 2 x-bar and eta' = eta^2 - 2, y' = eta y, eta^2 - y^2 = 4 (checked as series).
  (2) [P] m_j = q_j mod 2: the sine-channel Pell coordinates equal the cosine-channel ones to one turn.
  (3) [P] (m_j - q_j)/2 = - sum_a x-bar_a dq_j/d eta_a mod 2: the second digit is the first derivative along the conjugate field.
  (4) [T] m_1 = q_1(eta - 2 x-bar) mod 4 exactly (second-order Taylor), the sign term of the sine recursion (-2a against +2a) first
          appearing modulo 8 (at position 82 on the orbit).
  (5) [P] hence Psi-bar = q2-bar D1 + q1-bar D2 = sum_a x_a^(-1) d(q1-bar q2-bar)/d eta_a, section 204's closed form, as the first-order
          term of the expansion (N - 1 even kills the q1^2 term).
Runtime: about 20 s.
"""
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026qy_affine_in_lifts as qy  # noqa: E402
from o026nl_one_power_series import Ser, pell, series  # noqa: E402

M = 300


def first_nonzero_mod(c, mod):
    for j, x in enumerate(c):
        if x % mod:
            return j
    return None


def run_one(ks, S, sign_pos=None):
    N = len(ks)
    eta = [S.add(S.mono(k), S.mono(-k)) for k in ks]
    y = [S.sub(S.mono(k), S.mono(-k)) for k in ks]
    xbar = [S.mono(-k) for k in ks]
    for a in range(N):
        assert y[a] == S.sub(eta[a], S.scal(2, xbar[a]))
        e2 = S.add(S.mono(2 * ks[a]), S.mono(-2 * ks[a]))
        y2 = S.sub(S.mono(2 * ks[a]), S.mono(-2 * ks[a]))
        assert e2 == S.sub(S.mul(eta[a], eta[a]), [2] + [0] * (M - 1)) and y2 == S.mul(eta[a], y[a])
        assert S.sub(S.mul(eta[a], eta[a]), S.mul(y[a], y[a])) == [4] + [0] * (M - 1)
    q1, q2 = pell(S, eta, 1)
    m1, m2 = pell(S, y, -1)
    d = [S.sub(m1, q1), S.sub(m2, q2)]
    assert all(c % 2 == 0 for dd in d for c in dd)
    qy.ORDER = 2
    J = qy.Jet(M)
    Q = qy.pell_jet(J, [[eta[a], xbar[a]] for a in range(N)], 1)
    D = [Q[0][1], Q[1][1]]
    for j in range(2):
        assert all((c // 2 + e) % 2 == 0 for c, e in zip(d[j], D[j]))
    qy.ORDER = 3
    J3 = qy.Jet(M)
    Q3 = qy.pell_jet(J3, [[eta[a], S.scal(-2, xbar[a]), [0] * M] for a in range(N)], 1)
    tay = [a + b + c for a, b, c in zip(*Q3[0])]
    diff = S.sub(m1, tay)
    assert first_nonzero_mod(diff, 4) is None
    p8 = first_nonzero_mod(diff, 8)
    if sign_pos is not None:
        assert p8 == sign_pos, p8
    psi = series(ks, M)
    pred = S.add(S.mul(q2, D[0]), S.mul(q1, D[1]))
    assert all((a - b) % 2 == 0 for a, b in zip(psi, pred))
    return p8


def run():
    S = Ser(M)
    base = [1, 5, 9, 17, 33, 37, 49]
    p8 = run_one(base, S, sign_pos=82)
    rng = random.Random(224)
    others = [run_one(sorted(rng.sample(range(1, 128, 4), 7)), S) for _ in range(2)]
    return p8, others


if __name__ == "__main__":
    t0 = time.time()
    p8, others = run()
    print(f"(1)-(5) y = eta - 2 x-bar; m = q mod 2; (m - q)/2 = -D mod 2; m1 = q1(eta - 2 x-bar) mod 4, sign term at mod 8 from position {p8} (random: {others}); Psi-bar = q2 D1 + q1 D2")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
