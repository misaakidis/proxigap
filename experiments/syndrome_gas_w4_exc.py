#!/usr/bin/env python3
r"""w=4 Exc condensation probe — streaming syndrome gas (no p^4 array).

The classified exceptional set {1217,1249,2113,2273,2657} is a w=4 census.
The w=2 projection did NOT cleanly mark them as condensation loci
(`syndrome_gas_behavior_probe.md`). This script tests the honest claim:

    At n=32, m=8, w=4, do Exc primes show macroscopic peak occupation
    N̄ = max_z G(z) (and collision mass) vs matched smooth controls?

Method: enumerate all C(32,8)≈10.5M m-subsets, encode syndromes
(s1,s2,s3,s4)∈F_p^4 as uint64 keys, sort+run-length count (O(N log N),
~80MB keys). No p^4 histogram.

Reports: N̄, #colliding syndromes (count≥2), collision mass, R=N̄/λ with
λ=C(n,m)/p^4 (site-mean), and dens=λ/(2 log p). Sparse by construction at
Exc-scale p — compare Exc vs Ctrl at matched p, not against dense w=2 liquid.
"""
from __future__ import annotations

import itertools
import math
import time

import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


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
    raise RuntimeError(f"no primitive root for {p}")


def mu_n(p: int, n: int) -> np.ndarray:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def gas_w4_stats(p: int, n: int = 32, m: int = 8, chunk: int = 250_000) -> dict:
    assert (p - 1) % n == 0
    H = mu_n(p, n)
    powers = [H]
    for _ in range(3):
        powers.append((powers[-1] * H) % p)  # H^2, H^3, H^4
    # powers[j] = H^{j+1}
    Cnm = math.comb(n, m)
    keys = np.empty(Cnm, dtype=np.uint64)
    # fill in chunks
    idx = 0
    buf = []
    p1 = np.uint64(p)
    p2 = p1 * p1
    p3 = p2 * p1
    for comb in itertools.combinations(range(n), m):
        buf.append(comb)
        if len(buf) >= chunk:
            C = np.asarray(buf, dtype=np.int64)
            s = [(powers[j][C].sum(axis=1) % p).astype(np.uint64) for j in range(4)]
            keys[idx:idx + len(buf)] = s[0] + s[1] * p1 + s[2] * p2 + s[3] * p3
            idx += len(buf)
            buf = []
    if buf:
        C = np.asarray(buf, dtype=np.int64)
        s = [(powers[j][C].sum(axis=1) % p).astype(np.uint64) for j in range(4)]
        keys[idx:idx + len(buf)] = s[0] + s[1] * p1 + s[2] * p2 + s[3] * p3
        idx += len(buf)
    assert idx == Cnm

    keys.sort()
    # run-length counts
    uniq, counts = np.unique(keys, return_counts=True)
    # exclude the all-zero syndrome if present
    zero = np.uint64(0)
    mask = uniq != zero
    counts_nz = counts[mask]
    Nbar = int(counts_nz.max()) if len(counts_nz) else 0
    n_occ = int(len(counts_nz))
    n_coll = int((counts_nz >= 2).sum())
    coll_mass = int(counts_nz[counts_nz >= 2].sum()) if n_coll else 0
    # site-mean λ over all p^4 syndromes (almost empty)
    n_sites = p ** 4 - 1
    # particles not at zero
    g0 = int(counts[uniq == zero].sum()) if np.any(uniq == zero) else 0
    lam = (Cnm - g0) / n_sites
    # occupied-only mean/var (more informative when sparse)
    mean_occ = float(counts_nz.mean()) if n_occ else 0.0
    var_occ = float(counts_nz.var()) if n_occ else 0.0
    fano_occ = var_occ / mean_occ if mean_occ > 0 else float("nan")
    dens = lam / (2 * math.log(p)) if p > 1 else float("nan")
    R = Nbar / lam if lam > 0 else float("nan")  # enormous in sparse; report also Nbar raw
    return dict(
        p=p, n=n, m=m, w=4, Cnm=Cnm, g0=g0,
        n_occ=n_occ, n_coll=n_coll, coll_mass=coll_mass,
        Nbar=Nbar, lam=lam, dens=dens, R=R,
        mean_occ=mean_occ, fano_occ=fano_occ,
        frac_coll=n_coll / max(1, n_occ),
        coll_frac_particles=coll_mass / max(1, Cnm - g0),
    )


def fmt(tag: str, r: dict) -> str:
    return (
        f"{tag:6s} p={r['p']:5d}  N̄={r['Nbar']:3d}  "
        f"n_coll={r['n_coll']:5d} coll_mass={r['coll_mass']:7d} "
        f"({100 * r['coll_frac_particles']:.2f}% particles)  "
        f"n_occ={r['n_occ']:8d}  mean_occ={r['mean_occ']:.3f} F_occ={r['fano_occ']:.3f}  "
        f"λ={r['lam']:.3e} dens={r['dens']:.3e}"
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 96)
    print("w=4 EXC CONDENSATION PROBE  n=32 m=8")
    print("metric: N̄, colliding syndromes, collision mass — Exc vs smooth Ctrl")
    print("=" * 96)

    EXC = [1217, 1249, 2113, 2273, 2657]
    CTRL = [p for p in range(1000, 2800)
            if is_prime(p) and (p - 1) % 32 == 0 and p not in EXC][:6]
    # one denser small smooth control for reference
    SMALL = [97, 193, 353]

    rows = []
    print("\n-- small smooth (reference; denser) --")
    for p in SMALL:
        if not is_prime(p) or (p - 1) % 32:
            continue
        t1 = time.time()
        r = gas_w4_stats(p)
        rows.append(("small", r))
        print(fmt("SMALL", r) + f"  ({time.time() - t1:.1f}s)")

    print("\n-- classified Exc --")
    for p in EXC:
        t1 = time.time()
        r = gas_w4_stats(p)
        rows.append(("exc", r))
        print(fmt("EXC", r) + f"  ({time.time() - t1:.1f}s)")

    print("\n-- matched smooth Ctrl --")
    for p in CTRL:
        t1 = time.time()
        r = gas_w4_stats(p)
        rows.append(("ctrl", r))
        print(fmt("CTRL", r) + f"  ({time.time() - t1:.1f}s)")

    def summary(label, rs):
        if not rs:
            return
        Nb = [r["Nbar"] for r in rs]
        cm = [r["coll_frac_particles"] for r in rs]
        nc = [r["n_coll"] for r in rs]
        print(f"  {label}: N̄∈[{min(Nb)},{max(Nb)}] mean={np.mean(Nb):.2f}  "
              f"n_coll mean={np.mean(nc):.1f}  "
              f"coll_particle_frac mean={100 * np.mean(cm):.3f}%")

    print("\nSUMMARY")
    summary("EXC ", [r for t, r in rows if t == "exc"])
    summary("CTRL", [r for t, r in rows if t == "ctrl"])
    summary("SMALL", [r for t, r in rows if t == "small"])

    exc_N = [r["Nbar"] for t, r in rows if t == "exc"]
    ctrl_N = [r["Nbar"] for t, r in rows if t == "ctrl"]
    exc_c = [r["coll_frac_particles"] for t, r in rows if t == "exc"]
    ctrl_c = [r["coll_frac_particles"] for t, r in rows if t == "ctrl"]
    print("\nVERDICT")
    if exc_N and ctrl_N:
        if np.mean(exc_N) > np.mean(ctrl_N) * 1.5 or np.mean(exc_c) > np.mean(ctrl_c) * 1.5:
            print("  EXC shows elevated N̄ / collision mass vs Ctrl at w=4 —")
            print("  condensation-locus claim SUPPORTED at the census weight.")
        elif max(exc_N) <= max(ctrl_N) and abs(np.mean(exc_c) - np.mean(ctrl_c)) < 0.01:
            print("  EXC ≈ Ctrl at w=4 on N̄/collisions — condensation-locus claim")
            print("  NOT supported by the full m-subset gas (Exc may be pair-census specific).")
        else:
            print("  MIXED: inspect per-prime rows; no clean factor-1.5 separation.")
    print(f"\nDone in {time.time() - t0:.1f}s")
