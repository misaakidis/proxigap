#!/usr/bin/env python3
r"""TARGET B probe: is the -26/26 sign of pQ_NP a Hodge-index positivity?
If pQ_NP is a PRIMITIVE self-intersection D.D on the arithmetic surface, the
Hodge index theorem forces D.D <= 0 (negative-definite on the primitive part).
Fingerprint: pQ_NP should be explained by a manifestly NEGATIVE-DEFINITE
quadratic form in the Gauss periods eta_m = sum_{x in coset m} psi(x).

We test candidate neg-def forms and regress pQ_NP against them:
  Vminus = -(sum|eta|^4 - (sum|eta|^2)^2/d)      # -variance of |eta|^2, <=0
  Gap    = -(d*sum|eta|^4 - (sum|eta|^2)^2)       # -Cauchy-Schwarz defect, <=0
If pQ_NP ~ (positive const) * (neg-def form) with stable sign & good fit, the
sign is a Hodge-index positivity (self-intersection), supporting Target B.
Self-contained (reuses split machinery inline). Light (no heavy sums).
"""
import math, cmath
import numpy as np

TAU = 2j * math.pi


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def build_line_kernel(p, d, chunk=1024):
    g = primitive_root(p)
    a = np.empty(p - 1, dtype=np.int64); x = 1
    for i in range(p - 1):
        a[i] = x; x = x * g % p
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
    d = W.shape[0]; D = np.empty((d, d, d)); Wt = W.T.copy()
    for j in range(d):
        D[j] = (W * W[j][None, :]) @ Wt
    return D


def periods_eta(p, d):
    g = primitive_root(p); eta = np.zeros(d, dtype=np.complex128); x = 1
    for i in range(p - 1):
        eta[i % d] += cmath.exp(TAU * x / p); x = x * g % p
    return eta


def measure(p, d):
    tj = build_line_kernel(p, d)
    Vm = np.fft.fft(tj, axis=0)
    AGG = float((np.abs(Vm) ** 6).sum() / d)
    W = np.abs(tj) ** 2
    nJ = perm_mult(d)
    PAIRED = float((nJ * d_cube(W)).sum())
    S_NP = AGG - PAIRED
    eta = periods_eta(p, d)
    e2 = np.abs(eta) ** 2
    disc_res = d ** 5 * float((np.abs(eta) ** 6).sum())
    c = np.full(d, float(p)); c[0] = 1.0
    cc = c[:, None, None] * c[None, :, None] * c[None, None, :]
    D_NP = disc_res - float((nJ * cc).sum())
    pQ = S_NP + D_NP
    # candidate negative-definite forms in the Gauss periods
    s1 = float(e2.sum()); s2 = float((e2 ** 2).sum())
    Vminus = -(s2 - s1 * s1 / d)                # -var(|eta|^2) <= 0
    Gap = -(d * s2 - s1 * s1)                    # -CS defect <= 0
    return dict(p=p, d=d, S_NP=S_NP, pQ=pQ, Vminus=Vminus, Gap=Gap)


DOMS = [(97, 8), (113, 8), (193, 12), (241, 10), (257, 16), (337, 14), (433, 18),
        (577, 24), (601, 5), (769, 24), (1009, 24), (1153, 32)]

rows = [measure(p, d) for (p, d) in DOMS if (p - 1) % d == 0]
print(f"{'p':>5}{'d':>4} {'pQ/d4p3':>9} {'Vminus_sign':>11} {'Gap_sign':>9} "
      f"{'pQ/Vminus':>11}")
for r in rows:
    n = r["d"] ** 4 * r["p"] ** 3
    print(f"{r['p']:>5}{r['d']:>4} {r['pQ']/n:>+9.3f} "
          f"{'neg' if r['Vminus']<0 else 'POS':>11} "
          f"{'neg' if r['Gap']<0 else 'POS':>9} "
          f"{r['pQ']/r['Vminus'] if r['Vminus'] else float('nan'):>11.3e}")

# do the neg-def forms have the SAME sign as pQ (both negative)? and does pQ/Vminus
# stay POSITIVE (=> pQ is a positive multiple of a neg-def form => neg-definite)?
pos_ratio = sum(1 for r in rows if r["Vminus"] and r["pQ"] / r["Vminus"] > 0)
print(f"\npQ same sign as -var(|eta|^2) [pQ/Vminus>0]: {pos_ratio}/{len(rows)}")
print("If ~all: pQ is a positive multiple of a manifestly neg-def form")
print("=> sign is a Hodge-index positivity (Target B fingerprint present).")
