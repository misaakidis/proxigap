#!/usr/bin/env python3
r"""(A1★) occupancy collisions — within-fiber vs cross, and δ-types.

Even n: ν: μ_{n/2}→{0,1,2}, Σν=m, w(ν)=∏ binom(2,ν). L(ν)=Σ ν_s·s.
  Off = Σ_{S≠T} 1_{q equal}
      = within + cross
  within = Σ_ν w(ν)(w(ν)−1)   # same occupancy, different preimage choices
  cross  = Σ_{ν≠μ, L(ν)=L(μ)} w(ν)w(μ)

within is combinatorial in the mult-2 cover (independent of p!).
cross is the additive relation count on μ_{n/2}.

δ-types on cross pairs (small N only): supp, L1, shape of ν−μ.
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from collections import Counter, defaultdict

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


def mu_n(p: int, n: int) -> list[int]:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def binom2(k: int) -> int:
    return (1, 2, 1)[k]


def n_occupancy(N: int, m: int) -> int:
    poly = [1]
    for _ in range(N):
        nxt = [0] * (len(poly) + 2)
        for i, c in enumerate(poly):
            nxt[i] += c
            nxt[i + 1] += c
            nxt[i + 2] += c
        poly = nxt
    return poly[m]


def iter_occupancies(N: int, m: int):
    for nu in itertools.product((0, 1, 2), repeat=N):
        if sum(nu) == m:
            w = 1
            for k in nu:
                w *= binom2(k)
            yield nu, w


def delta_type(delta) -> tuple:
    nz = sorted(abs(d) for d in delta if d)
    return (len(nz), sum(nz), tuple(nz))


def analyze(p: int, n: int, m: int, do_types: bool):
    assert n % 2 == 0
    N = n // 2
    half = mu_n(p, N)
    buckets: dict[int, list] = defaultdict(list)  # L -> list of (nu, w)
    within = 0.0
    C = 0.0
    for nu, w in iter_occupancies(N, m):
        L = 0
        for i, k in enumerate(nu):
            if k:
                L = (L + k * half[i]) % p
        buckets[L].append((nu, w))
        within += w * (w - 1)
        C += w

    assert abs(C - math.comb(n, m)) < 1e-6

    # r hist and Off
    r = np.zeros(p, dtype=np.float64)
    cross = 0.0
    type_mass = Counter()
    for L, items in buckets.items():
        mass = sum(w for _, w in items)
        r[L] = mass
        # cross: all ordered pairs from different configs in bucket
        # (Σ w)² - Σ w²  = cross mass; within already counted per ν as w(w-1)
        sum_w2 = sum(w * w for _, w in items)
        cross += mass * mass - sum_w2
        if do_types and len(items) <= 5000:
            for i in range(len(items)):
                nu_i, w_i = items[i]
                for j in range(i + 1, len(items)):
                    nu_j, w_j = items[j]
                    delta = tuple(nu_i[k] - nu_j[k] for k in range(N))
                    type_mass[delta_type(delta)] += 2 * w_i * w_j

    Off = float((r ** 2).sum()) - C
    # Off should equal within + cross
    Q = float(r.var()) / C
    dens = (C / (p * p)) / (2 * math.log(p))
    excess = Off - C * C / p

    out = dict(
        p=p, n=n, m=m, N=N, C=C, dens=dens, Q=Q, Off=Off, excess=excess,
        kappa_p=p * Off / (C * C),
        within=within, cross=cross,
        within_frac=within / Off if Off else 0.0,
        cross_frac=cross / Off if Off else 0.0,
        check=abs(Off - within - cross),
        # p-independent within share of null scale
        within_over_C2 = within / (C * C),
        null_over_C2=1.0 / p,
    )
    if do_types and type_mass:
        ranked = sorted(type_mass.items(), key=lambda kv: -kv[1])[:10]
        out["top_types"] = [
            dict(supp=t[0], L1=t[1], shape=t[2],
                 frac=(mass / cross if cross else 0.0))
            for t, mass in ranked
        ]
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 92)
    print("(A1★) within-fiber (p-free) vs cross additive collisions")
    print("=" * 92)

    CELLS = [
        ("EDGE", 16, 8, 17),
        ("LIQUID", 20, 10, 41),
        ("EDGE", 20, 10, 61),
        ("LIQUID", 24, 12, 73),
        ("FALSE", 24, 12, 193),
        ("LIQUID", 32, 8, 193),
        ("LIQ⋆", 32, 8, 97),
        ("FALSE", 32, 8, 353),
        ("LIQUID", 32, 8, 257),
    ]

    print(f"{'tag':7s} {'cell':14s} {'dens':5s} {'Q':6s} {'κp':7s} "
          f"{'within%':7s} {'cross%':7s} {'with/C²':9s} {'1/p':8s}")

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        N = n // 2
        ncfg = n_occupancy(N, m)
        # types only when buckets small enough overall
        do_types = ncfg <= 8000
        t1 = time.time()
        print(f"# computing {tag} ({n},{m},{p}) cfg={ncfg} types={do_types}...",
              flush=True)
        r = analyze(p, n, m, do_types=do_types)
        rows.append((tag, r))
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:5.1f} {r['Q']:6.3f} "
              f"{r['kappa_p']:7.4f} {100*r['within_frac']:6.2f}% {100*r['cross_frac']:6.2f}% "
              f"{r['within_over_C2']:9.6f} {r['null_over_C2']:8.6f}  "
              f"[{time.time()-t1:.1f}s check={r['check']:.1e}]")
        if r.get("top_types"):
            print("  cross δ-types (frac of cross):")
            for t in r["top_types"][:6]:
                print(f"    supp={t['supp']} L1={t['L1']} shape={t['shape']} "
                      f"frac={t['frac']:.3f}")

    print("\nVERDICT")
    print("  within = Σ_ν w(w−1) is p-independent (mult-2 cover entropy).")
    print("  If within/C² ≪ 1/p, within is negligible vs null; excess is in cross.")
    print("  If within/C² ≳ 1/p, the cover itself forces collision bias.")
    for tag, r in rows:
        ratio = r["within_over_C2"] * r["p"]  # within / (C²/p)
        print(f"  {tag:7s} ({r['n']},{r['m']},{r['p']}): within/(C²/p)={ratio:.3f}  "
              f"cross/Off={r['cross_frac']:.3f}  Q={r['Q']:.3f}")

    print(f"\nDone in {time.time()-t0:.1f}s")
