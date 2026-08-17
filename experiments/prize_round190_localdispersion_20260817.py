"""ROUND 190 -- THEOREM 190-A (local dispersion): the cube is a strict local max of Theta along
every dispersion direction, at every t -- with margin exactly the modular anomaly.

Setup: Q_c(x) = sum_k c_k q_k(x), q_k(x) = (2/h)|x-hat(k)|^2 >= 0, sum_k q_k(x) = |x|^2
(Parseval over the odd characters).  Path c(sigma) = e^{sigma delta}, sum delta_k = 0, stays on
prod c = 1 and stays stable (AM >= GM).  phi(sigma) = log Theta.

Wick at the cube (x_j iid discrete Gaussians, mu2 = E x^2, mu4 = E x^4):
    E[q_k] = 2 mu2,     Cov(q_k, q_l) = 4 mu2^2 delta_{kl} + 4(mu4 - 3 mu2^2)/h,
so on the trace-zero hyperplane Var(sum delta_k q_k) = 4 mu2^2 |delta|^2 and
    phi''(0) = 2 pi t mu2 |delta|^2 (psi(t) - 1),   psi(t) = 2 pi t mu2(t).
Jacobi theta(t) = t^{-1/2} theta(1/t) differentiates to  psi(t) + psi(1/t) = 1,
and psi > 0, so psi(t) < 1 STRICTLY for every t > 0:  phi''(0) < 0 in every direction.

This script verifies: (i) the Cov formula, (ii) phi'' by finite differences, (iii) the
functional equation, (iv) the margin at the prize's temperature.
"""
import math
import numpy as np
from itertools import product

RNG = np.random.default_rng(5)


def mom(t, R=40):
    xs = np.arange(-R, R + 1)
    w = np.exp(-math.pi * t * xs ** 2)
    Z = w.sum()
    return (xs ** 2 * w).sum() / Z, (xs ** 4 * w).sum() / Z


def qmats(h):
    half = h // 2
    Q = []
    for k in range(half):
        v = np.exp(1j * math.pi * (2 * k + 1) * np.arange(h) / h)
        Q.append((2.0 / h) * np.real(np.outer(v, v.conj())))
    return Q


def verify(h, t, box):
    half = h // 2
    Q = qmats(h)
    M = np.array(list(product(range(-box, box + 1), repeat=h)), dtype=np.float64)
    w0 = np.exp(-math.pi * t * (M ** 2).sum(1))
    qv = np.stack([np.einsum('ij,jk,ik->i', M, Qk, M) for Qk in Q])   # (half, N)
    mu2, mu4 = mom(t)
    Z = w0.sum()
    Eq = (qv * w0).sum(1) / Z
    Cov = (qv * w0) @ qv.T / Z - np.outer(Eq, Eq)
    pred = 4 * mu2 ** 2 * np.eye(half) + 4 * (mu4 - 3 * mu2 ** 2) / h
    print(f"h={h}, t={t}: E[q_k] = {Eq[0]:.6f} (pred {2*mu2:.6f}); "
          f"Cov dev = {np.max(np.abs(Cov - pred)):.2e}")
    # finite-difference phi''
    psi = 2 * math.pi * t * mu2
    for _ in range(3):
        d = RNG.normal(0, 1, half)
        d -= d.mean()
        s = 0.04
        vals = []
        for sg in (-s, 0.0, s):
            c = np.exp(sg * d)
            cost = np.tensordot(c, qv, 1)
            vals.append(math.log(np.exp(-math.pi * t * cost).sum()))
        fd = (vals[0] + vals[2] - 2 * vals[1]) / s ** 2
        pr = 2 * math.pi * t * mu2 * (psi - 1) * (d ** 2).sum()
        print(f"    delta rand: phi'' fd = {fd:+.6f}   formula = {pr:+.6f}   "
              f"ratio {fd/pr:.4f}")
    return psi


if __name__ == "__main__":
    print("(iii) functional equation psi(t) + psi(1/t) = 1:")
    for t in (0.217, 0.5, 1.0, 2.3):
        p1 = 2 * math.pi * t * mom(t)[0]
        p2 = 2 * math.pi / t * mom(1.0 / t)[0]
        print(f"    t={t}: psi(t)={p1:.6f}, psi(1/t)={p2:.6f}, sum={p1+p2:.9f}")
    print()
    verify(4, 1.0, 6)
    verify(4, 0.6, 6)
    verify(8, 1.0, 3)
    print()
    t0 = 0.217
    psi0 = 2 * math.pi * t0 * mom(t0)[0]
    print(f"(iv) the prize's temperature t0 ~ {t0}: margin 1 - psi(t0) = psi(1/t0) = "
          f"{1-psi0:.3e}  (thin but strictly positive)")
