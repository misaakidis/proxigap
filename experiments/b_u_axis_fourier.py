#!/usr/bin/env python3
r"""Check derived B(u) orbit-constancy and axis reconstruction via (♡).

B(u)=Σ_{Σa²=0} ψ(u Σa) should be constant on μ_n-orbits in u.
G(s1,0) =?= Z/p + p^{-1} Σ_{u≠0} B(u) ψ(-u s1).
Also report K_B = max|B|/√Z and axis L4 from orbit heights.
"""
from __future__ import annotations

import itertools
import math
import sys
import time

import numpy as np


def primitive_root(p: int) -> int:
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


def mu_n(p: int, n: int) -> list[int]:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def analyze(p: int, n: int, m: int):
    H = mu_n(p, n)
    H2 = [(a * a) % p for a in H]
    # collect subsets with q=0 and all G via hist
    hist = np.zeros((p, p), dtype=np.float64)
    zero_sums = []  # Σa for subsets with Σa²=0
    for S in itertools.combinations(range(n), m):
        s1 = sum(H[i] for i in S) % p
        s2 = sum(H2[i] for i in S) % p
        hist[s1, s2] += 1
        if s2 == 0:
            zero_sums.append(s1)
    Z = len(zero_sums)
    # B(u) via definition
    twopi = 2 * math.pi / p
    B = np.zeros(p, dtype=np.complex128)
    for u in range(p):
        B[u] = sum(np.exp(1j * twopi * ((u * s1) % p)) for s1 in zero_sums)
    # check B(0)=Z
    # orbit constancy of B
    orbits = []
    seen = set()
    for x in range(1, p):
        if x in seen:
            continue
        orb = tuple(sorted((lam * x) % p for lam in H))
        for y in orb:
            seen.add(y)
        orbits.append(orb)
    B_const = True
    B_spread = []
    for orb in orbits:
        vals = [B[u] for u in orb]
        spread = max(abs(vals[i] - vals[0]) for i in range(len(vals)))
        B_spread.append(spread)
        if spread > 1e-6:
            B_const = False
    # reconstruct G from (♡)
    G_axis = hist[:, 0].copy()
    G_rec = np.zeros(p, dtype=np.complex128)
    for s1 in range(p):
        acc = Z / p
        for u in range(1, p):
            acc += (B[u] / p) * np.exp(-1j * twopi * ((u * s1) % p))
        G_rec[s1] = acc
    rec_err = float(np.max(np.abs(G_rec.real - G_axis)))
    # also via formula with S
    # G = Z/p + p^{-1} Σ_{orbits} β_orb * S(-u0*s1)
    def S(w):
        return sum(np.exp(1j * twopi * ((w * lam) % p)) for lam in H)

    G_rec2 = np.zeros(p, dtype=np.complex128)
    for s1 in range(p):
        acc = Z / p + 0j
        for orb in orbits:
            u0 = orb[0]
            beta = B[u0]
            acc += (beta / p) * S(((-u0 * s1) % p))
        G_rec2[s1] = acc
    rec2_err = float(np.max(np.abs(G_rec2.real - G_axis)))

    maxB = float(np.max(np.abs(B[1:])))
    KB = maxB / math.sqrt(Z) if Z else float("nan")
    # Parseval check
    lhs = float(np.sum((G_axis - Z / p) ** 2))
    rhs = float(np.sum(np.abs(B[1:]) ** 2) / p)
    # orbit heights
    g_orb = []
    for orb in orbits:
        g_orb.append(float(G_axis[orb[0]]))
    lam = float(np.delete(hist.ravel(), 0).mean())
    eps = max(g_orb) - lam if g_orb else 0.0
    # exact axis contribution to m4 over fibre sites
    # fibre = all except (0,0)
    flat = hist.ravel().copy()
    flat[0] = 0
    sites = np.delete(flat, 0)
    # m4 full
    xc = sites - lam
    m4 = float(np.mean(xc ** 4))
    # m4 from axis s2=0,s1≠0 only
    axis_excess = np.array([G_axis[s] - lam for s in range(1, p)])
    m4_axis = float(np.sum(axis_excess ** 4) / (p * p - 1))
    # formula (♯)
    sharp = n * (eps ** 4) / ((p * p - 1) * lam) if lam else float("nan")

    return dict(
        p=p, n=n, m=m, Z=Z, C=math.comb(n, m),
        B_const=B_const, max_B_spread=max(B_spread) if B_spread else 0,
        rec_err=rec_err, rec2_err=rec2_err, KB=KB, maxB=maxB,
        parseval_err=abs(lhs - rhs),
        n_orb=len(orbits), g_orb=sorted(g_orb, reverse=True),
        lam=lam, eps=eps, dens=lam / (2 * math.log(p)),
        m4=m4, m4_axis=m4_axis, m4_axis_frac=m4_axis / m4 if m4 else 0,
        sharp_over_lam=sharp, k4_proxy=m4 / lam,  # not κ4 but m4/λ scale
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 96)
    print("B(u) orbit-constancy + (♡)/(♡′) reconstruction")
    print("=" * 96)
    CELLS = [(32, 8, 97), (24, 12, 73), (24, 12, 97), (32, 8, 193)]
    for n, m, p in CELLS:
        print(f"# ({n},{m},{p})...", flush=True)
        t1 = time.time()
        r = analyze(p, n, m)
        print(f"  dens={r['dens']:.1f} Z={r['Z']} n_orb={r['n_orb']} "
              f"B_orbit_const={r['B_const']} (max spread {r['max_B_spread']:.2e})")
        print(f"  (♡) rec_err={r['rec_err']:.2e}  (♡′) S-formula err={r['rec2_err']:.2e}  "
              f"Parseval err={r['parseval_err']:.2e}")
        print(f"  K_B=max|B|/√Z={r['KB']:.3f}  eps=N̄_axis−λ={r['eps']:.1f}  "
              f"g_O={r['g_orb']}")
        print(f"  m4_axis/m4={r['m4_axis_frac']:.3f}  (♯)/λ={r['sharp_over_lam']:.1f}  "
              f"[{time.time()-t1:.1f}s]")
    print(f"\nDone in {time.time()-t0:.1f}s")
