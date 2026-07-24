#!/usr/bin/env python3
r"""Non-Taylor probe at ★: exact CGF on [0,θ*] vs L4 / Chernoff ceilings.

Reports:
  c* = max_{[0,θ*]} K(θ) / (θ² λ/2)
  minimal t with Nz exp(-sup_{θ≤θ*}(θt−K)) < 1  (deterministic Markov)
  compare λ+t to poisMax and N̄.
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


def mu_n(p: int, n: int) -> np.ndarray:
    g = prim_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def fibre(p: int, n: int, m: int) -> np.ndarray:
    H = mu_n(p, n)
    H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    hist = np.zeros(p * p, dtype=np.float64)
    np.add.at(hist, (H[C].sum(1) % p) * p + (H2[C].sum(1) % p), 1.0)
    return np.delete(hist, 0).astype(np.float64)


def analyze(p: int, n: int, m: int) -> None:
    G = fibre(p, n, m)
    lam = float(G.mean())
    Nz = len(G)
    Nbar = float(G.max())
    th_star = math.sqrt(2 * math.log(Nz) / lam)
    pois = lam + math.sqrt(2 * lam * math.log(Nz))
    F = float(G.var()) / lam
    ths = np.linspace(0.0, th_star, 121)

    def K(th: float) -> float:
        if th == 0:
            return 0.0
        x = th * (G - lam)
        mx = float(x.max())
        return mx + math.log(float(np.exp(x - mx).mean()))

    Ks = np.array([K(th) for th in ths])
    Kg = 0.5 * lam * ths**2
    mask = ths > 0
    c_star = float((Ks[mask] / Kg[mask]).max())
    # minimal t with ub<1
    def ub(t: float) -> float:
        I = ths[mask] * t - Ks[mask]
        return float(Nz * math.exp(-I.max()))

    lo, hi = 50.0, 300.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if ub(mid) < 1:
            hi = mid
        else:
            lo = mid
    t_cert = hi
    print(
        f"({n},{m},{p}): F={F:.3f} θ*={th_star:.4f} c*={c_star:.3f} "
        f"N̄={Nbar:.0f} pois={pois:.1f} cert={lam+t_cert:.1f} "
        f"ub(pois)={ub(pois-lam):.2f}"
    )


def main(argv: list[str]) -> None:
    cells = [(32, 8, 97), (24, 12, 73), (32, 8, 193), (24, 12, 97)]
    if len(argv) == 4:
        cells = [(int(argv[1]), int(argv[2]), int(argv[3]))]
    for n, m, p in cells:
        analyze(p, n, m)


if __name__ == "__main__":
    main(sys.argv)
