#!/usr/bin/env python3
"""
skewness_sign_census.py -- sign structure of the kappa=3 face.

kappa=3 face:  R_3 = 4s^3 - 3s^2 + E[Delta^3],  Delta(t,u) = |P(t,u)|^2 - s,
P(t,u) = sum_{a in mu_s} e_p(t a + u a^2).  Target R_3 <= C s^3  <=>  E[Delta^3] <= C s^3
(Gaussian value 2 s^3).  E[Delta^3] = (1/p^2) sum_{t,u} Delta^3 is an ODD moment.

Questions:
  (Q1) how much sign cancellation:  S3 = sum Delta^3  vs  A3 = sum |Delta|^3 ?
       (S3/A3 ~ 1 => little cancellation, distributional skew; ~0 => delicate cancellation)
  (Q2) do the natural involutions flip the sign of Delta or only permute it?
       tested identities (all should hold EXACTLY, => they preserve Delta, cannot antisymmetrize):
         P(-t,u) = P(t,u)      [a -> -a, since -1 in mu_s]  => Delta even in t
         P(t,-u) = conj P(t,u)                              => Delta even in u
         P(-t,-u) = conj P(t,u)                             => Delta(-t,-u)=Delta(t,u)
         P(t g, u g^2) = P(t,u), g in mu_s [twisted dilation]=> Delta orbit-invariant
  (Q3) split S3 into Delta>0 (few peaks) vs Delta<0 (bulk) mass.

Computes X=|P|^2 via p FFTs of length p (P(.,u) = FFT of a=e_p(u a^2) on mu_s).
"""
import sys
import numpy as np
from sympy import isprime, primitive_root


def mu_s(p, s):
    g = int(primitive_root(p)); d = (p - 1) // s
    h = pow(g, d, p)
    out = np.empty(s, dtype=np.int64); x = 1
    for k in range(s):
        out[k] = x; x = x * h % p
    return out, h


def Xgrid(p, s, elts):
    """X[t,u] = |P(t,u)|^2 over the full p x p plane."""
    ap = elts.astype(np.int64)
    asq = ap * ap % p
    w = np.exp(2j * np.pi / p)
    X = np.empty((p, p), dtype=np.float64)
    # precompute e_p(u * a^2) columns via outer
    for u in range(p):
        V = np.zeros(p, dtype=np.complex128)
        V[ap] = w ** ((u * asq) % p)
        col = np.fft.fft(V)            # col[t] = P(-t,u); |.| same as P(t,u)
        X[:, u] = (col.real ** 2 + col.imag ** 2)
    return X


def verify_involutions(p, s, elts, h):
    """Return max deviation of the four claimed Delta-preserving identities."""
    ap = elts.astype(np.int64); asq = ap * ap % p
    def P(t, u):
        return np.sum(np.exp(2j * np.pi * ((t * ap + u * asq) % p) / p))
    import random
    random.seed(1)
    d1 = d2 = d3 = d4 = 0.0
    for _ in range(40):
        t = random.randrange(p); u = random.randrange(p)
        Ptu = P(t, u)
        d1 = max(d1, abs(P(-t % p, u) - Ptu))                 # even in t
        d2 = max(d2, abs(P(t, -u % p) - np.conj(Ptu)))        # conj in u
        d3 = max(d3, abs(P(-t % p, -u % p) - np.conj(Ptu)))   # (-t,-u)=conj
        d4 = max(d4, abs(P(t * int(h) % p, u * int(h) * int(h) % p) - Ptu))  # dilation
    return d1, d2, d3, d4


def analyse(p, s):
    elts, h = mu_s(p, s)
    X = Xgrid(p, s, elts)
    D = X - s
    D3 = D ** 3
    # exclude principal (0,0)
    mask = np.ones_like(D, dtype=bool); mask[0, 0] = False
    S3 = D3.sum(); S3x = D3[mask].sum()
    A3 = np.abs(D3).sum(); A3x = np.abs(D3[mask]).sum()
    pos = D3[(D > 0)].sum(); neg = D3[(D < 0)].sum()          # neg is negative
    posx = D3[mask & (D > 0)].sum(); negx = D3[mask & (D < 0)].sum()
    R3 = (X ** 3).mean()
    Ed3 = S3 / p ** 2
    D3diag = 6 * s ** 3 - 9 * s ** 2 + 4 * s
    return dict(p=p, s=s, rho=s / p ** 0.5, R3=R3, excess=R3 - D3diag,
                Ed3=Ed3, Ed3_s3=Ed3 / s ** 3,
                cancel_full=S3 / A3, cancel_x00=S3x / A3x,
                S3=S3, A3=A3, S3x=S3x, A3x=A3x,
                posx=posx, negx=negx,
                elts=elts, h=h)


def main():
    jobs = []
    args = sys.argv[1:]
    if args:
        for a in args:
            s, p = a.split(":"); jobs.append((int(s), int(p)))
    else:
        # critical-band primes (rho ~ 1), plus a couple deeper
        jobs = [(64, 4289), (64, 6529), (64, 7937), (64, 8641),
                (32, 1153), (32, 2081)]
    print(f"{'s':>4} {'p':>7} {'rho':>5} {'R3/s3':>7} {'exc/s3':>7} {'E[D3]/s3':>9} "
          f"{'S3/A3':>7} {'S3/A3(x00)':>10} {'pos/|neg|(x00)':>13}")
    for s, p in jobs:
        r = analyse(p, s)
        d1, d2, d3, d4 = verify_involutions(p, s, r['elts'], r['h'])
        print(f"{s:>4} {p:>7} {r['rho']:>5.2f} {r['R3']/s**3:>7.3f} "
              f"{r['excess']/s**3:>7.3f} {r['Ed3_s3']:>9.3f} "
              f"{r['cancel_full']:>7.3f} {r['cancel_x00']:>10.3f} "
              f"{r['posx']/abs(r['negx']):>13.3f}")
        print(f"        involution max-dev (even-t, conj-u, (-,-), dilation): "
              f"{d1:.1e} {d2:.1e} {d3:.1e} {d4:.1e}  (0 => preserves Delta)")


if __name__ == "__main__":
    main()
