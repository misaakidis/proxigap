#!/usr/bin/env python3
"""Split S_NP = p*Q_NP - D_NP into connected (period) and disconnected (Gauss-monomial)
parts and measure which carries the d^4 p^3 main term.

  S_NP  = AGG - PAIRED                      (engine; exact integer)
  D_NP  = sum_res L conjL - sum_paired L conjL
        = [d^5 sum_m|eta_m|^6]  -  [sum_{ordered J} n(J) prod_i c(j_i)],  c(j)=p (j!=0) / 1 (j=0)
        = disconnected term  (closed form: Gaussian-period 6th moment minus elementary)
  pQ_NP = S_NP + D_NP                        (connected quadric period, = p * integer)
"""
import itertools
import math
import cmath
import numpy as np

TAU = 2j * math.pi


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def build_line_kernel(p, d, chunk=512):
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    a2 = (a * a) % p
    base = np.exp(TAU * a / p)
    rho = np.exp(TAU * np.outer(np.arange(d), np.arange(p - 1)) / d)
    weighted = rho * base[None, :]
    tj = np.empty((d, p - 1), dtype=np.complex128)
    tline = np.arange(1, p)
    for lo in range(0, p - 1, chunk):
        tc = tline[lo:lo + chunk]
        quad = np.exp(TAU * np.outer(tc, a2) / p)
        tj[:, lo:lo + chunk] = weighted @ quad.T
    return tj


def perm_mult(d):
    j = np.arange(d)
    e12 = (j[:, None, None] == j[None, :, None])
    e13 = (j[:, None, None] == j[None, None, :])
    e23 = (j[None, :, None] == j[None, None, :])
    n = np.full((d, d, d), 6, dtype=np.int64)
    n[(e12 | e13 | e23)] = 3
    n[e12 & e13] = 1
    return n


def d_cube(W):
    d = W.shape[0]
    D = np.empty((d, d, d), dtype=np.float64)
    Wt = W.T.copy()
    for j in range(d):
        D[j] = (W * W[j][None, :]) @ Wt
    return D


def periods_eta(p, d):
    g = primitive_root(p)
    eta = np.zeros(d, dtype=np.complex128)
    x = 1
    for i in range(p - 1):
        eta[i % d] += cmath.exp(TAU * x / p)
        x = x * g % p
    return eta


def gauss_rho(p, d):
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        a[i] = x
        x = x * g % p
    psi_a = np.exp(TAU * a / p)
    rho = np.exp(TAU * np.outer(np.arange(d), np.arange(p - 1)) / d)
    return (rho * psi_a[None, :]).sum(axis=1)


def measure(p, d):
    s = (p - 1) // d
    tj = build_line_kernel(p, d)
    # AGG via stripe identity
    Vm = np.fft.fft(tj, axis=0)
    AGG = float((np.abs(Vm) ** 6).sum() / d)
    # PAIRED
    W = np.abs(tj) ** 2
    D = d_cube(W)
    nJ = perm_mult(d)
    PAIRED = float((nJ * D).sum())
    S_NP = AGG - PAIRED

    # disconnected term D_NP (closed form)
    eta = periods_eta(p, d)
    sum_eta6 = float((np.abs(eta) ** 6).sum())
    disc_res = d ** 5 * sum_eta6                       # sum_res L conjL = sum_sigma|W^L|^2
    # sum_paired L conjL = sum_{ordered J} n(J) prod c(j_i)
    c = np.full(d, float(p)); c[0] = 1.0
    cc = c[:, None, None] * c[None, :, None] * c[None, None, :]
    disc_paired = float((nJ * cc).sum())
    D_NP = disc_res - disc_paired
    pQ_NP = S_NP + D_NP

    print(f"p={p:5d} d={d:3d} s={s:4d} rho={s/math.sqrt(p):.2f} | "
          f"S_NP={S_NP:+.5g}  D_NP={D_NP:+.5g}  pQ_NP={pQ_NP:+.5g} | "
          f"S/d4p3={S_NP/(d**4*p**3):+.3f} D/d4p3={D_NP/(d**4*p**3):+.3f} "
          f"pQ/d4p3={pQ_NP/(d**4*p**3):+.3f} | D/d3p3={D_NP/(d**3*p**3):+.3f}")
    return dict(p=p, d=d, s=s, rho=s / math.sqrt(p), S_NP=S_NP, D_NP=D_NP, pQ_NP=pQ_NP)


def fit2(rows, key):
    pts = [(math.log(r["d"]), math.log(r["p"]), math.log(abs(r[key])))
           for r in rows if abs(r[key]) > 0]
    X = np.array([[x, y, 1.0] for x, y, _ in pts]); Y = np.array([z for *_, z in pts])
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    pred = X @ coef
    r2 = 1 - ((Y - pred) ** 2).sum() / ((Y - Y.mean()) ** 2).sum()
    return coef[0], coef[1], r2


if __name__ == "__main__":
    CRITICAL = [(41, 5), (73, 9), (97, 8), (113, 8), (157, 13), (193, 12), (241, 10),
                (257, 16), (337, 14), (433, 18), (577, 24), (1153, 32), (2161, 45),
                (3169, 48), (4177, 58)]
    FIXED_P577 = [(577, 8), (577, 12), (577, 16), (577, 24), (577, 32), (577, 48)]
    FIXED_D = [(241, 24), (337, 24), (433, 24), (577, 24), (1009, 24), (2161, 24), (4177, 24)]
    rows = []
    seen = set()
    for (p, d) in CRITICAL + FIXED_P577 + FIXED_D:
        if (p, d) in seen: continue
        seen.add((p, d))
        rows.append(measure(p, d))
    print("\n--- global fits log|y| = a log d + b log p + c ---")
    for k in ["S_NP", "D_NP", "pQ_NP"]:
        a, b, r2 = fit2(rows, k)
        print(f"  {k:6s}: d^{a:.3f} p^{b:.3f}  R^2={r2:.4f}")
    # sign census
    for k in ["S_NP", "D_NP", "pQ_NP"]:
        neg = sum(1 for r in rows if r[k] < 0)
        print(f"  {k}: negative in {neg}/{len(rows)}")
