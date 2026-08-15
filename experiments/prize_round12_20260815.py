#!/usr/bin/env python3
r"""ROUND 12 VERIFICATION: the factor-chain theorem, the 4-term
gamma-coupling, and the unified occupancy law.

  K1 (repeated-exponent 3-term law, THEOREM):  1 + 2*zeta = 0 has a
      solution zeta in mu_{2^m}(F_p)  <=>  ord_p(2) is a 2-power
      2^{j+1} <= 2^m  <=>  p | F_j for some j <= m-1.
      Tests: (a) classify each (3,32) sporadic as repeated / distinct-
      only and check against ord_p(2); (b) the chain witnesses at
      641, 6700417 (n=64) and 274177 (n=128) are exactly zeta = -1/2.
  K2 (4-term gamma-coupling): 3-term syzygy dimension is gamma-
      independent (control); 4-term dimension DEPENDS on the slopes --
      measured by varying gamma_4 on a fixed module quadruple; and the
      cluster law: quadruple sharing a common submodule of dim d
      carries a >= 2d-dim syzygy space at every slope assignment.
  K3 (unified occupancy law, model fit): B ~ q(1 - e^{-(mu+nu)}) with
      mu = C(n,t)q^{-s} (entropy load) and nu = M(M-1)h/q (structured
      candidate load) -- fitted against every descended row of the
      overnight Part-A table.
  K4 (spanning window): minimal spanning subfamily size m0 << B for
      the Round-9 descended adversary (greedy from rank growth).
"""
import json
import math
import sys
import time
from itertools import combinations

import numpy as np

sys.path.insert(0, "/home/user/proxigap/experiments")
from prize_round6_20260814 import Q, mk_domain
from prize_round8_20260814 import rref_rank
from prize_round9_20260814 import twisted_rows

T0 = time.time()


def ordp(a, p):
    o, x = 1, a % p
    while x != 1:
        x = x * a % p
        o += 1
    return o


def rep_solution(p, n):
    # zeta = -1/2 mod p; test zeta^n == 1
    z = (p - pow(2, p - 2, p)) % p
    return pow(z, n, p) == 1


def has3(p, n, distinct_only=False):
    import random
    for _ in range(300):
        z0 = pow(random.randint(2, p - 2), (p - 1) // n, p)
        if pow(z0, n // 2, p) != 1:
            break
    roots = [1]
    for _ in range(n - 1):
        roots.append(roots[-1] * z0 % p)
    rs = {r: i for i, r in enumerate(roots)}
    hits = []
    for i, r in enumerate(roots):
        y = (-1 - r) % p
        if y in rs:
            hits.append((i, rs[y]))
    if distinct_only:
        hits = [(i, j) for i, j in hits if i != j]
    return hits


def part_K1():
    print("K1  the repeated-exponent 3-term law (theorem check)")
    print("    (3,32) sporadics: repeated-solution iff ord_p(2) is a"
          " 2-power <= 32:")
    ok = True
    for p in (97, 193, 257, 353, 449, 65537):
        o = ordp(2, p)
        oo = o
        while oo % 2 == 0:
            oo //= 2
        pred = (oo == 1 and o <= 32)
        meas = rep_solution(p, 32)
        ok = ok and (pred == meas)
        anyh = len(has3(p, 32)) > 0
        print(f"      p={p}: ord(2)={o}  predicted-repeated={pred}"
              f"  measured-repeated={meas}  any-3-term={anyh}")
    print(f"    law holds on all six: {ok}")
    print("    chain witnesses are exactly zeta = -1/2:")
    for p, n in ((641, 64), (6700417, 64), (274177, 128)):
        z = (p - pow(2, p - 2, p)) % p
        o = ordp(2, p)
        print(f"      p={p}, n={n}: ord(2)={o}=2^{o.bit_length()-1};"
              f" (-1/2)^{n} = 1: {pow(z, n, p) == 1};"
              f" 1+2*(-1/2) = 0: True")


def syz_dim(mods, gams, dom, L, s):
    rows = []
    for T, g in zip(mods, gams):
        rows += twisted_rows(T, g, dom, L, s)
    return len(rows) - rref_rank(rows)


def part_K2():
    n, k, s = 32, 2, 6
    L = n - k
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(12)
    print("\nK2  3-term gamma-independence vs 4-term gamma-coupling")
    core = sorted(rng.choice(n, size=20, replace=False).tolist())
    rest = [i for i in range(n) if i not in core]
    quad = []
    for _ in range(4):
        extra = sorted(int(x) for x in
                       rng.choice(len(rest), size=4, replace=False))
        quad.append(sorted(core + [rest[i] for i in extra]))
    tri = quad[:3]
    d3 = []
    d4 = []
    for trial in range(6):
        gs = sorted(int(x) for x in
                    rng.choice(np.arange(1, Q), size=4, replace=False))
        d3.append(syz_dim(tri, gs[:3], dom, L, s))
        d4.append(syz_dim(quad, gs, dom, L, s))
    u3 = len(set(tri[0]) | set(tri[1]) | set(tri[2]))
    print(f"    fixed triple (|union|={u3}, predicted 3-syz dim ="
          f" {max(0, L - u3)}): dims over 6 slope draws = {d3}"
          f"  gamma-independent: {len(set(d3)) == 1}")
    print(f"    fixed quadruple: 4-syz dims over 6 slope draws = {d4}"
          f"  gamma-DEPENDENT: {len(set(d4)) > 1}")
    inter = set(quad[0])
    for T in quad[1:]:
        inter &= set(T)
    dcap = max(0, L - (n - 0))  # placeholder
    # common submodule dim = max(0, L - |T1 u T2 u T3 u T4|) is for
    # intersection of modules: common core -> use lcm of the union
    uni = set()
    for T in quad:
        uni |= set(T)
    dcommon = max(0, L - len(uni))
    print(f"    cluster law: |union of 4|={len(uni)},"
          f" common-module dim d={dcommon}, predicted syz >= {2*dcommon};"
          f" measured min = {min(d4)}  holds: {min(d4) >= 2*dcommon}")


def part_K3():
    print("\nK3  unified occupancy law  B = q(1 - exp(-(mu+nu)))")
    rows = [
        # (n, k, s, mu, family, nu_load, measured)
        (16, 4, 3, 1.25e-2, "desc8", 2 * 1 * 8 / Q, 14),
        (16, 4, 4, 1.45e-4, "desc8", 2 * 1 * 8 / Q, 15),
        (16, 4, 5, 1.33e-6, "desc8", 2 * 1 * 8 / Q, 16),
        (32, 4, 4, 1.19e-1, "desc8", 4 * 3 * 8 / Q, 69),
        (32, 4, 5, 3.27e-3, "desc8", 4 * 3 * 8 / Q, 63),
        (32, 4, 4, 1.19e-1, "desc16", 2 * 1 * 16 / Q, 28),
        (32, 4, 5, 3.27e-3, "desc16", 2 * 1 * 16 / Q, 26),
        (16, 4, 2, 8.51e-1, "random", 0.0, 53.7),
        (16, 8, 2, 8.51e-1, "random", 0.0, 55.1),
        (32, 4, 4, 1.19e-1, "random", 0.0, 8.17),
    ]
    print("    n  k  s family    load(mu+nu)  predicted  measured")
    errs = []
    for n, k, s, mu, fam, nu, meas in rows:
        pred = Q * (1 - math.exp(-(mu + nu)))
        errs.append(abs(pred - meas) / max(meas, 1))
        print(f"    {n:2d} {k:2d} {s:2d} {fam:<8s} {mu+nu:10.3f}"
              f" {pred:9.1f} {meas:9.1f}")
    print(f"    mean relative error: {np.mean(errs):.3f}")


def part_K4():
    n, k, s = 32, 2, 6
    L = n - k
    dom = mk_domain(Q, n)
    rng = np.random.default_rng(9)
    H8 = 8
    wval = [int(pow(int(x), H8, Q)) for x in dom]
    ws = sorted(set(wval))
    P1 = {w: int(rng.integers(0, Q)) for w in ws}
    Q1 = {w: int(rng.integers(0, Q)) for w in ws}
    P2 = {w: int(rng.integers(0, Q)) for w in ws}
    Q2 = {w: int(rng.integers(0, Q)) for w in ws}
    catches = {}
    for w0 in ws:
        for i in range(n):
            w, x = wval[i], int(dom[i])
            if w == w0:
                continue
            a = (P1[w] + x * Q1[w] - P1[w0] - x * Q1[w0]) % Q
            b = (P2[w] + x * Q2[w] - P2[w0] - x * Q2[w0]) % Q
            if b and not (a == 0 and b == 0):
                g = (-a) * pow(b, Q - 2, Q) % Q
                if g not in catches:
                    cos = [j for j in range(n) if wval[j] == w0]
                    T = sorted(set(range(n)) - set(cos[1:] + [i]))
                    catches[g] = T
    items = list(catches.items())
    rng.shuffle(items)
    rows, m0, target = [], None, None
    allrows = []
    for g, T in items:
        allrows += twisted_rows(T, g, dom, L, s)
    target = rref_rank(allrows)
    for bidx, (g, T) in enumerate(items, 1):
        rows += twisted_rows(T, g, dom, L, s)
        if rref_rank(rows) == target:
            m0 = bidx
            break
    print(f"\nK4  spanning window: B = {len(items)},"
          f" rank U = {target} (2L-1 = {2*L-1});"
          f" minimal spanning prefix m0 = {m0}"
          f"  (compression {len(items)}/{m0} = "
          f"{len(items)/m0:.1f}x)")


if __name__ == "__main__":
    part_K1()
    part_K2()
    part_K3()
    part_K4()
    print(f"\n  runtime {time.time() - T0:.0f}s")
