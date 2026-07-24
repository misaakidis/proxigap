#!/usr/bin/env python3
r"""DP prize-range census + quotient-Fano / orbit baseline (D4, D6).

No subset enumeration: fibre G via Pascal/DP automaton
  layers[j] ← layers[j] + roll(layers[j−1], (a,a²))
cost O(n m p²).

For each dens≥6 cell (even n∈[12,32]):
  F, Taylor-(B), N̄/pois, N̄/pois_orb,
  orbit heights g_O, F_O, F_bulk (max-orbit removed),
  max-orbit mass fraction.

Usage:
  python3 experiments/c1_dp_quotient_census.py
  python3 experiments/c1_dp_quotient_census.py --no-cmax --ops-max 2e8
"""
from __future__ import annotations

import argparse
import math
import sys
import time

import numpy as np


def primes_upto(N: int) -> list[int]:
    sieve = bytearray(b"\x01") * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * (((N - i * i) // i) + 1)
    return [i for i in range(2, N + 1) if sieve[i]]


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


def p_max_for_dens(C: int, dens_min: float) -> int:
    target = C / (2 * dens_min)
    lo, hi = 3, max(4, int(target**0.5) + 5000)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * math.log(mid) <= target:
            lo = mid
        else:
            hi = mid - 1
    return lo


def fibre_dp(p: int, n: int, m: int) -> np.ndarray:
    """Return hist[s1,s2] = # m-subsets with (Σa, Σa²) = (s1,s2)."""
    H = mu_n(p, n)
    H2 = (H * H) % p
    layers = [np.zeros((p, p), dtype=np.float64) for _ in range(m + 1)]
    layers[0][0, 0] = 1.0
    for a, a2 in zip(H.tolist(), H2.tolist()):
        for j in range(m, 0, -1):
            layers[j] += np.roll(np.roll(layers[j - 1], a, axis=0), a2, axis=1)
    return layers[m]


def orbit_stats(hist: np.ndarray, H: np.ndarray, p: int) -> dict:
    """Fold μ_n-orbits; return height list and max-orbit info."""
    seen = np.zeros((p, p), dtype=bool)
    heights: list[float] = []
    sizes: list[int] = []
    max_g = -1.0
    max_size = 0
    max_rep = (0, 0)
    for s1 in range(p):
        for s2 in range(p):
            if (s1 == 0 and s2 == 0) or seen[s1, s2]:
                continue
            orb_idx = []
            for lam in H.tolist():
                t1 = (lam * s1) % p
                t2 = (lam * lam * s2) % p
                if not seen[t1, t2]:
                    seen[t1, t2] = True
                    orb_idx.append((t1, t2))
            g = float(hist[s1, s2])
            # sanity: constant on orbit
            for t1, t2 in orb_idx:
                if hist[t1, t2] != g:
                    # allow tiny float noise
                    if abs(hist[t1, t2] - g) > 1e-6:
                        raise RuntimeError("orbit not constant")
            heights.append(g)
            sizes.append(len(orb_idx))
            if g > max_g:
                max_g = g
                max_size = len(orb_idx)
                max_rep = (s1, s2)
    return dict(
        heights=np.array(heights, dtype=np.float64),
        sizes=np.array(sizes, dtype=np.int64),
        max_g=max_g,
        max_size=max_size,
        max_rep=max_rep,
        n_orb=len(heights),
    )


def analyze(p: int, n: int, m: int) -> dict:
    H = mu_n(p, n)
    hist = fibre_dp(p, n, m)
    C = math.comb(n, m)
    flat = hist.ravel().copy()
    flat[0] = 0
    x = np.delete(flat, 0)
    lam = float(x.mean())
    xc = x - lam
    m2 = float(np.mean(xc**2))
    m4 = float(np.mean(xc**4))
    k4 = m4 - 3 * m2 * m2
    F = m2 / lam
    dens = lam / (2 * math.log(p))
    Nz = p * p - 1
    need = 12 * (1 - F) / (2 * math.log(Nz) / lam) if F < 1 else float("nan")
    holdsB = F < 1 and abs(k4 / lam) <= need
    Nbar = float(x.max())
    pois = lam + math.sqrt(2 * lam * math.log(Nz))

    orb = orbit_stats(hist, H, p)
    gO = orb["heights"]
    nu = len(gO)
    # orbit-Poisson baseline: ν independent heights, each ~ Poisson(λ)
    # (same λ: height = G on a site). Use exact ν = #orbits.
    pois_orb = lam + math.sqrt(2 * lam * math.log(nu)) if nu > 1 else lam
    # F_O on orbit heights
    lam_O = float(gO.mean())
    F_O = float(gO.var()) / lam_O if lam_O > 0 else float("nan")
    # F_bulk: remove all sites of the max orbit
    s1, s2 = orb["max_rep"]
    hist2 = hist.copy()
    for lam_ in H.tolist():
        t1 = (lam_ * s1) % p
        t2 = (lam_ * lam_ * s2) % p
        hist2[t1, t2] = 0.0
    flat2 = hist2.ravel().copy()
    flat2[0] = 0
    # drop zeros we set + original zero — use positive mask of remaining nonzero sites
    # Better: sites not in max orbit and not (0,0)
    mask = np.ones((p, p), dtype=bool)
    mask[0, 0] = False
    for lam_ in H.tolist():
        mask[(lam_ * s1) % p, (lam_ * lam_ * s2) % p] = False
    xb = hist[mask]
    lam_b = float(xb.mean()) if len(xb) else float("nan")
    F_bulk = float(xb.var()) / lam_b if lam_b and lam_b > 0 else float("nan")
    mass_max = orb["max_size"] * Nbar / C
    on_axis = s2 == 0
    # orbit-spike diagnostics (D4 refined)
    gO = orb["heights"]
    sz = orb["sizes"]
    ss = float(np.sum(sz * (gO - lam) ** 2))
    var_frac = (
        orb["max_size"] * (Nbar - lam) ** 2 / ss if ss > 0 else float("nan")
    )
    z_max = (Nbar - lam) / math.sqrt(lam) if lam > 0 else float("nan")

    return dict(
        n=n, m=m, p=p, dens=dens, F=F, F_O=F_O, F_bulk=F_bulk,
        k4_over=k4 / lam, holdsB=holdsB, Nbar=Nbar, pois=pois,
        Nbar_pois=Nbar / pois, pois_orb=pois_orb,
        Nbar_pois_orb=Nbar / pois_orb, nu=nu, max_size=orb["max_size"],
        mass_max=mass_max, on_axis=on_axis, max_rep=orb["max_rep"],
        lam=lam, var_frac=var_frac, z_max=z_max,
    )


def candidate_cells(cmax: float | None, ops_max: float | None, dens_min: float):
    cells = []
    for n in range(12, 33, 2):
        for m in range(max(1, n // 4), n // 2 + 1):
            C = math.comb(n, m)
            if C < 100:
                continue
            if cmax is not None and C > cmax:
                continue
            for p in primes_upto(p_max_for_dens(C, dens_min)):
                if p <= n or (p - 1) % n:
                    continue
                if (C / (p * p)) / (2 * math.log(p)) < dens_min - 0.5:
                    continue
                ops = n * m * p * p
                if ops_max is not None and ops > ops_max:
                    continue
                cells.append((n, m, p))
    return sorted(set(cells))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-cmax", action="store_true", help="drop C≤1.2e7 bound")
    ap.add_argument("--cmax", type=float, default=1.2e7)
    ap.add_argument("--ops-max", type=float, default=None)
    ap.add_argument("--dens-min", type=float, default=6.0)
    args = ap.parse_args()
    cmax = None if args.no_cmax else args.cmax

    t0 = time.time()
    cells = candidate_cells(cmax, args.ops_max, args.dens_min)
    print(
        f"candidates dens≳{args.dens_min}: {len(cells)} "
        f"(cmax={cmax}, ops_max={args.ops_max})",
        flush=True,
    )
    rows = []
    for n, m, p in cells:
        t1 = time.time()
        r = analyze(p, n, m)
        if r["dens"] < args.dens_min:
            continue
        rows.append(r)
        tag = "FALSE" if r["F"] >= 1 else ("SOFT_B" if not r["holdsB"] else "OK")
        cond = ">" if r["Nbar_pois"] > 1 else ("*" if r["Nbar_pois_orb"] > 1 else " ")
        print(
            f"{tag:6s} ({n:2d},{m:2d},{p:4d}) dens={r['dens']:6.1f} "
            f"F={r['F']:5.2f} F_b={r['F_bulk']:5.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f} N̄/orb={r['Nbar_pois_orb']:.3f}{cond} "
            f"z={r['z_max']:.2f} vf={r['var_frac']:.3f} "
            f"axis={int(r['on_axis'])} [{time.time()-t1:.1f}s]",
            flush=True,
        )

    print("\n" + "=" * 72)
    print(
        f"DP+QUOTIENT CERTIFICATE dens≥{args.dens_min} "
        f"cmax={cmax} ops_max={args.ops_max}"
    )
    print(f"  total cells: {len(rows)}")
    exc = [r for r in rows if r["Nbar_pois"] > 1]
    exc_orb = [r for r in rows if r["Nbar_pois_orb"] > 1]
    fano_ok = [r for r in rows if r["F"] < 1]
    fano_exc = [r for r in fano_ok if r["Nbar_pois"] > 1]
    # conjectured two-entropy: F<1 AND F_bulk<1 ⇒ max OK?
    # or: F<1 AND N̄≤pois_orb
    pred_bulk = [r for r in fano_ok if r["F_bulk"] < 1 and r["Nbar_pois"] > 1]
    pred_orb = [r for r in fano_ok if r["Nbar_pois_orb"] <= 1]
    pred_orb_fail = [r for r in fano_ok if r["Nbar_pois_orb"] > 1]

    print(f"  Exc_max (N̄>pois): {len(exc)}")
    for r in sorted(exc, key=lambda z: -z["Nbar_pois"]):
        print(
            f"    ({r['n']},{r['m']},{r['p']}) F={r['F']:.2f} F_b={r['F_bulk']:.2f} "
            f"N̄/pois={r['Nbar_pois']:.3f} N̄/orb={r['Nbar_pois_orb']:.3f} "
            f"mass={r['mass_max']:.3f} axis={r['on_axis']}"
        )
    print(f"  Exc_orb (N̄>pois_orb): {len(exc_orb)}")
    for r in sorted(exc_orb, key=lambda z: -z["Nbar_pois_orb"]):
        mark = "F<1!" if r["F"] < 1 else ""
        print(
            f"    ({r['n']},{r['m']},{r['p']}) F={r['F']:.2f} "
            f"N̄/orb={r['Nbar_pois_orb']:.3f} N̄/pois={r['Nbar_pois']:.3f} {mark}"
        )
    print(f"  F<1 ⇒ N̄≤pois exceptions: {[(r['n'],r['m'],r['p']) for r in fano_exc]}")
    print(
        f"  F<1 ∧ F_bulk<1 still N̄>pois: "
        f"{[(r['n'],r['m'],r['p'], round(r['F_bulk'],3)) for r in pred_bulk]}"
    )
    print(
        f"  F<1 ⇒ N̄≤pois_orb exceptions: "
        f"{[(r['n'],r['m'],r['p']) for r in pred_orb_fail]}"
    )
    for zcut in (4.0, 4.5):
        zfail = [r for r in fano_ok if r["z_max"] <= zcut and r["Nbar_pois"] > 1]
        print(
            f"  F<1 ∧ z≤{zcut} ⇒ N̄≤pois exceptions: "
            f"{[(r['n'],r['m'],r['p'], round(r['z_max'],2)) for r in zfail]}"
        )
    softB = [r for r in fano_ok if not r["holdsB"]]
    print(f"  SOFT_B: {[(r['n'],r['m'],r['p']) for r in softB]}")
    # ★ status under orbit baseline
    star = [r for r in rows if (r["n"], r["m"], r["p"]) == (32, 8, 97)]
    if star:
        s = star[0]
        print(
            f"  ★(32,8,97): N̄/pois={s['Nbar_pois']:.3f} N̄/orb={s['Nbar_pois_orb']:.3f} "
            f"F={s['F']:.3f} F_b={s['F_bulk']:.3f}"
        )
    print(f"Done in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
