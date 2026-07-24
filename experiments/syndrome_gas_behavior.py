#!/usr/bin/env python3
r"""Syndrome-gas behavior probe — how G(z) actually behaves.

Checks (priority order from the research continuation):
  (1) Phase diagram: Fano F=Var/Mean and order param R=N̄/λ vs density λ/(2 log p)
  (2) Exc condensation: classified exceptional primes vs smooth controls (n=32,m=8,w=2)
  (3) Annealed ↔ fibre transfer: Sato–Tate κ₄ proxy (Kloosterman) vs fibre Fano on same p
  (4) Poisson-max baseline: N̄ vs λ + √(2 λ log N_z) in dense cells

Literal object: G(z) = #{m-subsets of μ_n : (Σa, Σa²) ≡ z (mod p)}, z≠0.
C1 slogan: no condensation ⇔ R→1 off Exc, in the dense regime λ ≫ log p.

Self-contained (numpy). n=32/m=8 cells are heavier (~10M subsets); others are light.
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


def gas_stats(p: int, n: int, m: int, chunk: int = 200_000) -> dict:
    """Enumerate G(z) for w=2 syndromes; return Fano, N̄, λ, Poisson-max, g2 proxy."""
    assert (p - 1) % n == 0
    H = mu_n(p, n)
    H2 = (H * H) % p
    hist = np.zeros(p * p, dtype=np.int64)
    total = 0
    Cnm = math.comb(n, m)
    if Cnm <= 3_000_000:
        C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
        s1 = H[C].sum(axis=1) % p
        s2 = H2[C].sum(axis=1) % p
        np.add.at(hist, s1 * p + s2, 1)
        total = Cnm
    else:
        buf = []
        for comb in itertools.combinations(range(n), m):
            buf.append(comb)
            if len(buf) >= chunk:
                C = np.asarray(buf, dtype=np.int64)
                s1 = H[C].sum(axis=1) % p
                s2 = H2[C].sum(axis=1) % p
                np.add.at(hist, s1 * p + s2, 1)
                total += len(buf)
                buf = []
        if buf:
            C = np.asarray(buf, dtype=np.int64)
            s1 = H[C].sum(axis=1) % p
            s2 = H2[C].sum(axis=1) % p
            np.add.at(hist, s1 * p + s2, 1)
            total += len(buf)

    g0 = int(hist[0])
    nz = hist.copy()
    nz[0] = 0
    occupied = nz[nz > 0]
    n_sites = p * p - 1
    mean = (total - g0) / n_sites
    sumsq = float((nz.astype(np.float64) ** 2).sum())
    var = sumsq / n_sites - mean ** 2
    fano = var / mean if mean > 0 else float("nan")
    Nbar = int(nz.max())
    typ_occ = float(occupied.mean()) if len(occupied) else 0.0
    Nz = float(p * p)
    pois_max = mean + math.sqrt(max(0.0, 2.0 * mean * math.log(Nz))) if mean > 0 else 0.0
    G2 = nz.reshape(p, p)
    shift = np.roll(G2, 1, axis=0)
    cov = float(((G2 - mean) * (shift - mean)).mean())
    g2 = cov / var if var > 1e-12 else float("nan")
    return dict(
        p=p, n=n, m=m, total=total, g0=g0, n_occ=int(len(occupied)),
        lam=mean, typ_occ=typ_occ, var=var, fano=fano,
        Nbar=Nbar, R=Nbar / mean if mean > 0 else float("nan"),
        R_occ=Nbar / typ_occ if typ_occ > 0 else float("nan"),
        pois_max=pois_max,
        ratio_vs_pois=Nbar / pois_max if pois_max > 0 else float("nan"),
        dens=mean / (2 * math.log(p)),
        g2_nn=g2,
    )


def kloosterman_kappa4(p: int, n_sample: int | None = None):
    """Annealed κ₄ proxy from Kloosterman traces a_t=Kl(t)/√p. Target κ₄=−1."""
    x = np.arange(1, p, dtype=np.int64)
    xinv = np.array([pow(int(v), p - 2, p) for v in x], dtype=np.int64)
    twpi = 2 * math.pi / p
    if n_sample is None or n_sample >= p - 1:
        ts = range(1, p)
    else:
        rng = np.random.default_rng(0)
        ts = rng.choice(np.arange(1, p), size=n_sample, replace=False)
    acc2 = acc4 = 0.0
    n = 0
    for t in ts:
        ph = (x + (int(t) * xinv) % p) % p
        a = np.exp(1j * twpi * ph).sum().real / math.sqrt(p)
        acc2 += a * a
        acc4 += a ** 4
        n += 1
    m2 = acc2 / n
    m4 = acc4 / n
    return m4 - 3.0 * m2 * m2, m2, m4


def fmt(row: dict, tag: str = "") -> str:
    return (
        f"{tag:10s} n={row['n']:2d} m={row['m']:2d} p={row['p']:5d}  "
        f"λ={row['lam']:7.2f} dens={row['dens']:6.2f}  "
        f"F={row['fano']:5.2f} g2={row['g2_nn']:+.3f}  "
        f"N̄={row['Nbar']:4d} R=N̄/λ={row['R']:5.2f}  "
        f"poisMax={row['pois_max']:6.1f} N̄/pois={row['ratio_vs_pois']:4.2f}"
    )


if __name__ == "__main__":
    t0 = time.time()
    print("=" * 96)
    print("SYNDROME-GAS BEHAVIOR PROBE")
    print("object G(z); C1 = no condensation (R=N̄/λ→1) in dense regime off Exc")
    print("=" * 96)

    print("\n(1) PHASE DIAGRAM  (dense → crossover)")
    PHASE = [
        (20, 10, 41), (20, 10, 61), (20, 10, 101),
        (24, 12, 73), (24, 12, 97), (24, 12, 193),
        (20, 10, 181), (20, 10, 241),
        (24, 12, 241), (24, 12, 337),
        (16, 8, 97), (16, 8, 193), (16, 8, 241),
    ]
    phase_rows = []
    for n, m, p in PHASE:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = gas_stats(p, n, m)
        phase_rows.append(r)
        regime = "DENSE" if r["dens"] >= 1.5 else ("XOVER" if r["dens"] >= 0.5 else "SPARSE")
        print(fmt(r, regime))

    dense = [r for r in phase_rows if r["dens"] >= 1.5]
    xover = [r for r in phase_rows if r["dens"] < 1.5]
    if dense:
        print(f"  dense mean F={np.mean([r['fano'] for r in dense]):.3f}  "
              f"mean R={np.mean([r['R'] for r in dense]):.3f}  "
              f"mean N̄/pois={np.mean([r['ratio_vs_pois'] for r in dense]):.3f}")
    if xover:
        print(f"  xover mean F={np.mean([r['fano'] for r in xover]):.3f}  "
              f"mean R={np.mean([r['R'] for r in xover]):.3f}")

    print("\n(2) EXC CONDENSATION TEST  n=32 m=8 w=2")
    print("  classified Exc (w=4 census): {1217,1249,2113,2273,2657}")
    print("  question: do they condense already in the w=2 projection?")
    EXC = [1217, 1249, 2113, 2273, 2657]
    CTRL = [p for p in range(1000, 2800)
            if is_prime(p) and (p - 1) % 32 == 0 and p not in EXC][:6]
    SMALL = [97, 193, 353, 449, 577, 641]
    exc_like = []
    print("  -- small smooth controls --")
    for p in SMALL:
        if not is_prime(p) or (p - 1) % 32:
            continue
        r = gas_stats(p, 32, 8)
        print(fmt(r, "CTRL-s"))
        exc_like.append(("ctrl_small", r))
    print("  -- classified Exc --")
    for p in EXC:
        if not is_prime(p):
            continue
        t1 = time.time()
        r = gas_stats(p, 32, 8)
        print(fmt(r, "EXC") + f"  ({time.time() - t1:.1f}s)")
        exc_like.append(("exc", r))
    print("  -- matched smooth controls --")
    for p in CTRL:
        t1 = time.time()
        r = gas_stats(p, 32, 8)
        print(fmt(r, "CTRL") + f"  ({time.time() - t1:.1f}s)")
        exc_like.append(("ctrl", r))

    def summarize(label, rows):
        if not rows:
            return
        Fs = [r["fano"] for r in rows]
        Rs = [r["R"] for r in rows]
        print(f"  {label}: n={len(rows)}  F∈[{min(Fs):.2f},{max(Fs):.2f}] mean={np.mean(Fs):.2f}"
              f"  R∈[{min(Rs):.2f},{max(Rs):.2f}] mean={np.mean(Rs):.2f}")

    summarize("EXC ", [r for t, r in exc_like if t == "exc"])
    summarize("CTRL", [r for t, r in exc_like if t in ("ctrl", "ctrl_small")])

    print("\n(3) ANNEALED κ₄ (Kloosterman) ↔ FIBRE FANO")
    print("  USp target κ₄=−1; fibre F<1 = sub-Poisson")
    TRANSFER = [(24, 12, 73), (24, 12, 97), (24, 12, 241),
                (20, 10, 61), (20, 10, 101), (32, 8, 97), (32, 8, 193)]
    for n, m, p in TRANSFER:
        if not is_prime(p) or (p - 1) % n:
            continue
        match = next((r for r in phase_rows if r["p"] == p and r["n"] == n and r["m"] == m), None)
        if match is None:
            match = next((r for t, r in exc_like if r["p"] == p and r["n"] == n), None)
        if match is None:
            match = gas_stats(p, n, m)
        sample = None if p < 400 else min(400, p - 1)
        k4, m2, m4 = kloosterman_kappa4(p, sample)
        agree = (k4 < 0 and match["fano"] < 1) or (k4 > 0 and match["fano"] > 1)
        print(f"  p={p:5d} n={n} m={m}: κ4_Kl={k4:+.3f} (m2={m2:.3f} m4={m4:.3f})  "
              f"F_fibre={match['fano']:.3f}  dens={match['dens']:.2f}  "
              f"sign-agree={'YES' if agree else 'no'}")

    for p in (1217,):
        r = next((r for t, r in exc_like if r["p"] == p), None)
        if r is None:
            continue
        k4, m2, m4 = kloosterman_kappa4(p, 400)
        agree = (k4 < 0 and r["fano"] < 1) or (k4 > 0 and r["fano"] > 1)
        print(f"  p={p:5d} EXC:     κ4_Kl={k4:+.3f}  F_fibre={r['fano']:.3f}  R={r['R']:.2f}  "
              f"sign-agree={'YES' if agree else 'no'}")

    print(f"\nDone in {time.time() - t0:.1f}s")
    print("\nVERDICT KEYS")
    print("  dens≳1.5 & F<1 & R≲2 & N̄≲poisMax  ⇒ liquid / C1-consistent")
    print("  dens≲1 & F>1 & R growing          ⇒ crossover artifact (not C1 fail)")
    print("  EXC with R≫CTRL R at matched dens ⇒ condensation locus confirmed at w=2")
    print("  EXC≈CTRL at w=2                   ⇒ Exc condensation is w=4-specific")
    print("  κ4<0 but F>1 on dense             ⇒ annealed↛fibre (drop transfer step)")
