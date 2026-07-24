#!/usr/bin/env python3
r"""(B)/η — coset reduction of Σ_{v≠0} A(0,v) and Weil ratios.

For even n, N=n/2: A(0,v) is constant on cosets of μ_N in F_p^*, and
    Σ_{v≠0} A(0,v) = N · Σ_c A_c,
    η ≈ (N/p²) Σ_c A_c.
Also A_c ∈ ℝ when −1∈μ_N (i.e. N even).
"""
from __future__ import annotations

import itertools
import math
import sys

import numpy as np


def prim_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def mu(p: int, n: int) -> list[int]:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def analyze(p: int, n: int, m: int) -> dict:
    assert n % 2 == 0
    N = n // 2
    H = mu(p, n)
    H2 = [(a * a) % p for a in H]
    C = math.comb(n, m)
    r = np.zeros(p, dtype=np.float64)
    hist = np.zeros((p, p), dtype=np.float64)
    for S in itertools.combinations(range(n), m):
        s1 = sum(H[i] for i in S) % p
        s2 = sum(H2[i] for i in S) % p
        r[s2] += 1
        hist[s1, s2] += 1
    A = p * np.fft.ifft(r)
    fibre = np.delete(hist.ravel(), 0)
    lam = float(fibre.mean())
    F = float(np.mean((fibre - lam) ** 2)) / lam
    Z = float(r[0])
    eta = Z / p - lam
    g = prim_root(p)
    HN = mu(p, N)
    ncos = (p - 1) // N
    coset_A = []
    max_spread = 0.0
    for j in range(ncos):
        c = pow(g, j, p)
        vals = [A[(c * h) % p] for h in HN]
        max_spread = max(max_spread, max(abs(vals[i] - vals[0]) for i in range(len(vals))))
        coset_A.append(vals[0])
    coset_A = np.asarray(coset_A)
    sumAc = coset_A.sum()
    signed = N * sumAc
    bias = Z - C / p
    th2 = 2 * math.log(p * p - 1) / lam
    need = 12 * (1 - F) / th2
    nu = (p - 1) // n
    eta_m4 = n * nu * (eta**4) / ((p * p - 1) * lam)
    budget = need * (p * p - 1) * lam / (n * nu)
    eta_max = budget**0.25 if budget > 0 else float("nan")
    Lmax = float(np.abs(coset_A).max() / math.sqrt(C * p))
    coh = float(abs(sumAc) / np.abs(coset_A).sum()) if np.abs(coset_A).sum() else 0.0
    return {
        "p": p,
        "n": n,
        "m": m,
        "N": N,
        "ncos": ncos,
        "Q": float(r.var()) / C,
        "F": F,
        "eta": eta,
        "eta_pred": float(signed.real) / (p * p),
        "bias": bias,
        "signed_err": abs(signed.real - (p * Z - C)) + abs(signed.imag),
        "max_spread": max_spread,
        "coh": coh,
        "Lmax": Lmax,
        "need": need,
        "eta_m4": eta_m4,
        "eta_max": eta_max,
        "coset_A": coset_A,
        "all_real": float(np.abs(coset_A.imag).max()) < 1e-6,
    }


def main(argv: list[str]) -> None:
    cells = [(32, 8, 97), (24, 12, 73), (24, 12, 97), (32, 8, 193)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        a = analyze(p, n, m)
        print(
            f"({n},{m},{p}): Q={a['Q']:.3f} F={a['F']:.3f} η={a['eta']:.2f} "
            f"η_pred={a['eta_pred']:.2f} Lmax={a['Lmax']:.3f} coh={a['coh']:.3f}"
        )
        print(
            f"  ncos={a['ncos']} spread={a['max_spread']:.1e} signed_err={a['signed_err']:.1e} "
            f"real={a['all_real']} need={a['need']:.1f} η-m4={a['eta_m4']:.1f} η_max={a['eta_max']:.2f}"
        )
        mags = np.abs(a["coset_A"])
        args = np.angle(a["coset_A"])
        print(f"  |A_c|={np.array2string(mags, precision=1)}")
        print(f"  arg/π={np.array2string(args / np.pi, precision=3)}")


if __name__ == "__main__":
    main(sys.argv)
