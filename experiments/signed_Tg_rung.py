#!/usr/bin/env python3
"""
signed_Tg_rung.py -- signed-weight / twisted-sum spectral test of the rung.

Twisted sums over Gamma = mu_s:
    P(t,w) = sum_{a in Gamma}        e_p(t a + w a^2)      (plain eigenvalue)
    Q(t,w) = sum_{a in Gamma} lam(a) e_p(t a + w a^2)      (lambda-twisted / signed eigenvalue)
with lam the order-2 character of Gamma; mu_{s/2} = {a: lam(a)=+1}, so
    P'(t,w) := sum_{a in mu_{s/2}} e_p(...) = (P+Q)/2.

Exact spectral identity for the FULL signed twist sum (S ranges over subsets of [2k]):
    sum_{S} R_k^{lam_S}(mu_s) = (1/p^2) sum_{t,w} |P+Q|^{2k} = 2^{2k} R_k(mu_{s/2}),
so the S != empty part is
    SIGNED_k := sum_{S != 0} R_k^{lam_S} = 2^{2k} R_k(mu_{s/2}) - R_k(mu_s)
             = (1/p^2) sum_{t,w} ( |P+Q|^{2k} - |P|^{2k} ).
This is a SIGNED functional (integrand takes both signs).  We measure:
  - SIGNED_k                          (the signed sum)
  - ABS_k = (1/p^2) sum | |P+Q|^{2k} - |P|^{2k} |   (the sign-BLIND triangle bound)
  - ratio = SIGNED_k / ABS_k          (how much cancellation; ~1 = little, ~0 = heavy)
  - cross-check against R_k(mu_s), R_k(mu_{s/2}) computed directly.
  - eigenvalue magnitudes max|P|, max|Q| (what OSV bounds).
  - the EXCESS-level residual using exact diagonal D_k.
kappa=2 is the exact control (excess = 0 identically at every level).
"""
import sys
import numpy as np
from sympy import isprime, primitive_root


def setup(p, s):
    g = int(primitive_root(p)); d = (p - 1) // s
    h = pow(g, d, p)
    a = np.empty(s, dtype=np.int64); lam = np.empty(s, dtype=np.int64)
    x = 1
    for k in range(s):
        a[k] = x; lam[k] = 1 if k % 2 == 0 else -1; x = x * h % p
    return a, lam


def PQ(p, s, a, lam):
    """Return |P|^2-grid and P+Q, P as complex grids (p x p), via p FFTs each."""
    asq = a * a % p
    w = np.exp(2j * np.pi / p)
    P = np.empty((p, p), dtype=np.complex128)
    Q = np.empty((p, p), dtype=np.complex128)
    for u in range(p):
        ph = w ** ((u * asq) % p)
        Vp = np.zeros(p, dtype=np.complex128); Vp[a] = ph
        Vq = np.zeros(p, dtype=np.complex128); Vq[a] = lam * ph
        P[:, u] = np.fft.fft(Vp)
        Q[:, u] = np.fft.fft(Vq)
    return P, Q


def Dk(k, s):
    if k == 2:
        return 2 * s**2 - s
    if k == 3:
        return 6 * s**3 - 9 * s**2 + 4 * s
    raise ValueError


def run(p, s):
    a, lam = setup(p, s)
    P, Q = PQ(p, s, a, lam)
    absP2 = P.real**2 + P.imag**2
    PQg = P + Q
    absPQ2 = PQg.real**2 + PQg.imag**2
    out = {}
    for k in (2, 3):
        term = absPQ2**k - absP2**k
        signed = term.sum() / p**2
        absb = np.abs(term).sum() / p**2
        Rk = (absP2**k).mean()
        Rkh = (absPQ2**k).mean() / 2**(2*k)          # R_k(mu_{s/2})
        # cross check: signed should equal 2^{2k} R_k(mu_{s/2}) - R_k(mu_s)
        cross = 2**(2*k) * Rkh - Rk
        exc = Rk - Dk(k, s)
        exch = Rkh - Dk(k, s // 2)
        out[k] = dict(signed=signed, absb=absb, ratio=signed/absb if absb else 0,
                      Rk=Rk, Rkh=Rkh, cross=cross, exc=exc, exch=exch,
                      rung_resid=exch - exc / 2**k)
    out['maxP'] = float(np.sqrt(absP2.max() if True else 0))
    # exclude (0,0) for max
    m = absP2.copy(); m[0, 0] = 0
    mq = Q.real**2 + Q.imag**2; mq[0, 0] = 0
    out['maxP_x'] = float(np.sqrt(m.max()))
    out['maxQ_x'] = float(np.sqrt(mq.max()))
    out['s'] = s; out['p'] = p; out['rho'] = s / p**0.5
    return out


def main():
    jobs = []
    for arg in sys.argv[1:]:
        s, p = arg.split(":"); jobs.append((int(s), int(p)))
    if not jobs:
        jobs = [(64, 4289), (64, 7937), (32, 1153), (32, 2081), (16, 257)]
    for s, p in jobs:
        r = run(p, s)
        print(f"=== s={s} p={p} rho={r['rho']:.2f}  "
              f"maxP/vs={r['maxP_x']/s**.5:.2f} maxQ/vs={r['maxQ_x']/s**.5:.2f} "
              f"(maxP/s={r['maxP_x']/s:.3f} maxQ/s={r['maxQ_x']/s:.3f}) ===")
        for k in (2, 3):
            d = r[k]
            ok = "OK" if abs(d['signed'] - d['cross']) < 1e-3 * max(1, abs(d['cross'])) else "MISMATCH"
            print(f"  k={k}: SIGNED={d['signed']:.1f}  ABS={d['absb']:.1f}  "
                  f"ratio={d['ratio']:.3f}  |  R_k(s)={d['Rk']:.1f} exc={d['exc']:.2f}  "
                  f"R_k(s/2)={d['Rkh']:.2f} exc'={d['exch']:.3f}  "
                  f"rung_resid(exc'-exc/2^k)={d['rung_resid']:.3f}  [{ok}]")
        # k=2 exact diagonal check: SIGNED_2 should equal 6s^2-7s
        print(f"  k=2 exact: SIGNED_2={r[2]['signed']:.3f}  vs  6s^2-7s={6*s**2-7*s}")


if __name__ == "__main__":
    main()
