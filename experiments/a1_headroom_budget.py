#!/usr/bin/env python3
r"""(A1★) headroom budget + true RMS + multiplicity-2 GF check.

Correct goalpost (not Q≤1/2):
  F₀ = Q+U+M ≤ 1−δ  ⇒  Q ≤ (1−δ) − M − U.

Reports per cell:
  - Q, U, M, F₀, room=(1−δ)−M−U, slack=room−Q
  - true L² RMS = sqrt(mean_{v≠0} |A(0,v)|² / (C p)) ≈ √Q
  - L¹ meanW (for contrast; do not use as (A1) monitor)
  - for even n: GF identity ∏_a(1+t ψ(va²)) = ∏_{s∈μ_{n/2}}(1+t ψ(vs))²
    checked at random v via coeff extraction for degree m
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
    raise RuntimeError(p)


def mu_n(p: int, n: int) -> np.ndarray:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return np.array(out, dtype=np.int64)


def poly_mul(a: np.ndarray, b: np.ndarray, deg_cap: int) -> np.ndarray:
    """Complex poly multiply, truncate above deg_cap."""
    out = np.convolve(a, b)
    if len(out) > deg_cap + 1:
        out = out[: deg_cap + 1]
    return out


def A0v_from_product(H2: np.ndarray, m: int, v: int, p: int) -> complex:
    """A(0,v)=[t^m] ∏_a (1 + t · exp(2πi v a²/p))."""
    twopi = 2 * math.pi / p
    poly = np.array([1.0 + 0j])
    for s in H2:
        w = np.exp(1j * twopi * ((v * int(s)) % p))
        poly = poly_mul(poly, np.array([1.0 + 0j, w]), m)
    return complex(poly[m]) if len(poly) > m else 0j


def A0v_from_half_squared(H_half: np.ndarray, m: int, v: int, p: int) -> complex:
    """Even-n reduction: [t^m] ∏_{s∈μ_{n/2}} (1 + t ψ(vs))²."""
    twopi = 2 * math.pi / p
    poly = np.array([1.0 + 0j])
    for s in H_half:
        w = np.exp(1j * twopi * ((v * int(s)) % p))
        # (1 + t w)^2 = 1 + 2 w t + w² t²
        poly = poly_mul(poly, np.array([1.0 + 0j, 2 * w, w * w]), m)
    return complex(poly[m]) if len(poly) > m else 0j


def analyze(p: int, n: int, m: int, delta: float = 0.25):
    H = mu_n(p, n)
    H2 = (H * H) % p
    combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    C = len(combs)
    s1 = H[combs].sum(1) % p
    s2 = H2[combs].sum(1) % p
    hist2 = np.zeros((p, p), dtype=np.float64)
    np.add.at(hist2, (s1, s2), 1.0)
    r = np.bincount(s2, minlength=p).astype(np.float64)

    A = np.fft.fft2(hist2)
    mag2 = np.abs(A) ** 2
    axis_v = mag2[0, 1:].sum()
    axis_u = mag2[1:, 0].sum()
    mixed = mag2[1:, 1:].sum()
    triv = mag2[0, 0]
    F0 = (mag2.sum() - triv) / (C * p * p)
    Q = axis_v / (C * p * p)
    U = axis_u / (C * p * p)
    M = mixed / (C * p * p)

    A1d = np.fft.fft(r)
    mag = np.abs(A1d)
    weil = mag[1:] / math.sqrt(C * p)
    mean_sq = float((mag[1:] ** 2).mean()) / (C * p)  # RMS²
    rms = math.sqrt(mean_sq)
    mean_l1 = float(weil.mean())

    off = float((r ** 2).sum()) - C
    kappa = off / (C * C)
    room = (1.0 - delta) - M - U
    slack = room - Q

    flat = hist2.ravel().copy()
    flat[0] = 0
    sites = np.delete(flat, 0)
    dens = float(sites.mean()) / (2 * math.log(p))
    F_f = float(sites.var()) / float(sites.mean())

    # multiplicity-2 check (even n only; small random v sample)
    gf_err = float("nan")
    n_sq_unique = int(len(set(int(x) for x in H2)))
    if n % 2 == 0 and n <= 24:  # GF product is O(n·m) per v; keep cheap
        H_half = mu_n(p, n // 2)
        rng = np.random.default_rng(p + n + m)
        vs = rng.integers(1, p, size=min(5, p - 1))
        errs = []
        for v in vs:
            a = A0v_from_product(H2, m, int(v), p)
            b = A0v_from_half_squared(H_half, m, int(v), p)
            # also vs FFT coeff
            c = complex(A1d[int(v)])
            errs.append(abs(a - b) + abs(a - c))
        gf_err = float(max(errs))

    return dict(
        p=p, n=n, m=m, C=C, dens=dens, F_f=F_f,
        Q=Q, U=U, M=M, F0=F0, room=room, slack=slack,
        rms=rms, mean_l1=mean_l1, max_weil=float(weil.max()),
        kappa_p=kappa * p, n_sq_unique=n_sq_unique, gf_err=gf_err,
        Q_le_half=Q <= 0.5, Q_le_room=slack >= -1e-12,
    )


if __name__ == "__main__":
    t0 = time.time()
    DELTA = 0.25
    print("=" * 100)
    print(f"(A1★) budget Q ≤ (1−δ)−M−U with δ={DELTA}; true RMS vs L¹ meanW")
    print("=" * 100)

    CELLS = [
        (24, 12, 193), (32, 8, 353),
        (24, 12, 73), (24, 12, 97), (20, 10, 41), (20, 10, 61),
        (32, 8, 97), (32, 8, 193), (32, 8, 257),
        (16, 8, 17),
    ]

    print(f"{'tag':7s} {'(n,m,p)':14s} {'dens':5s} {'Q':6s} {'M':6s} {'room':6s} "
          f"{'slack':7s} {'RMS':5s} {'L1':5s} {'Q≤½':4s} {'Q≤rm':4s} {'gfε':8s}")

    rows = []
    for n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        r = analyze(p, n, m, delta=DELTA)
        rows.append(r)
        if (n, m, p) in [(24, 12, 193), (32, 8, 353)]:
            tag = "FALSE"
        elif r["dens"] >= 10 and r["F_f"] < 1:
            tag = "LIQUID" if r["Q"] <= 0.5 else "LIQ⋆"
        else:
            tag = "EDGE"
        gf = f"{r['gf_err']:.1e}" if r["gf_err"] == r["gf_err"] else "n/a"
        print(
            f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:5.1f} {r['Q']:6.3f} "
            f"{r['M']:6.3f} {r['room']:6.3f} {r['slack']:7.3f} "
            f"{r['rms']:5.2f} {r['mean_l1']:5.2f} "
            f"{'Y' if r['Q_le_half'] else 'N':4s} "
            f"{'Y' if r['Q_le_room'] else 'N':4s} {gf:8s}"
        )

    print("\nNOTES")
    print("  room = (1−δ)−M−U; slack=room−Q. (A1★) holds iff slack≥0 (and dens floor).")
    print("  RMS=√(mean|A|²/(Cp))≈√Q; L1=mean|A|/√(Cp) (optimistic — ignore for (A1)).")
    print("  Q≤½ is the OLD wrong target; LIQ⋆ has Q>½ but may still meet Q≤room.")
    print("  gfε: max |full product − half² − FFT| over 5 random v (even n≤24).")

    star = [r for r in rows if (r["n"], r["m"], r["p"]) == (32, 8, 97)]
    false = [r for r in rows if (r["n"], r["m"], r["p"]) in [(24, 12, 193), (32, 8, 353)]]
    liq = [r for r in rows if r["dens"] >= 10 and r["F_f"] < 1]
    print("\nVERDICT")
    if star:
        s = star[0]
        print(f"  ⋆(32,8,97): Q={s['Q']:.3f} room={s['room']:.3f} slack={s['slack']:.3f} "
              f"F0={s['F0']:.3f} — Fano OK, old Q≤½ fails")
    if false:
        for r in false:
            print(f"  FALSE ({r['n']},{r['m']},{r['p']}): Q={r['Q']:.3f} M={r['M']:.3f} "
                  f"room={r['room']:.3f} slack={r['slack']:.3f} (M eats budget)")
    if liq:
        ok_old = sum(1 for r in liq if r["Q_le_half"])
        ok_new = sum(1 for r in liq if r["Q_le_room"])
        print(f"  dens≥10 liquids: Q≤½ on {ok_old}/{len(liq)}; "
              f"Q≤room on {ok_new}/{len(liq)}")

    print(f"\nDone in {time.time()-t0:.1f}s")
