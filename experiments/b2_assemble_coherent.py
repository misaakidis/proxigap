#!/usr/bin/env python3
"""B2_assemble empiric: coherent NP = Total - Paired on the dense line.

Total = sum_t |sum_j f_j(t)|^6 = sum_{J,J'} <T_J, T_J'>
Paired = sum_M n_M^2 ||T_M||^2
NP = Total - Paired

See notes/prove_B2_assemble.md. Scales:
  triangle:     |NP| / (d^5 p^{7/2})
  random-phase: |NP| / (d^{3.5} p^{7/2})
"""
from collections import defaultdict
from itertools import product
import cmath
import math


def find_gen(p):
    n = p - 1
    fac, x, q = [], n, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    return 2


def run(p, d):
    assert (p - 1) % d == 0
    s = (p - 1) // d
    prim = find_gen(p)
    dlog = [0] * p
    x = 1
    for m in range(p - 1):
        dlog[x] = m
        x = x * prim % p
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    f = [[0j] * p for _ in range(d)]
    for t in range(1, p):
        for a in range(1, p):
            ph = tw[(a + t * a * a) % p]
            ang = 2 * math.pi * dlog[a] / d
            for j in range(d):
                f[j][t] += cmath.exp(1j * j * ang) * ph
    total = 0.0
    for t in range(1, p):
        S = sum(f[j][t] for j in range(d))
        total += abs(S) ** 6
    count = defaultdict(int)
    for J in product(range(d), repeat=3):
        count[tuple(sorted(J))] += 1
    norms = {}
    for ms in count:
        a, b, c = ms
        nrm = 0.0
        for t in range(1, p):
            nrm += abs(f[a][t] * f[b][t] * f[c][t]) ** 2
        norms[ms] = nrm
    paired = sum((n * n) * norms[ms] for ms, n in count.items())
    np_ = total - paired
    p72 = p ** 3.5
    print(f"=== p={p} d={d} s={s} s/√p={s / p**0.5:.3f} ===")
    print(f"  Total={total:.6e}  Paired={paired:.6e}  NP={np_:.6e}")
    print(f"  |NP|/(d^5 p^{{7/2}})={abs(np_) / (d**5 * p72):.4e}  [triangle]")
    print(f"  |NP|/(d^{{3.5}} p^{{7/2}})={abs(np_) / (d**3.5 * p72):.4e}  [random-phase]")
    print(f"  |NP|/(d^3 p^{{7/2}})={abs(np_) / (d**3 * p72):.4e}")
    D3 = 6 * s**3
    R3d = (p - 1) / p**2 * total / d**6
    eta = abs((p - 1) / p**2 * np_ / d**6) / D3
    print(f"  R3_dense~{R3d:.4e}  D3={D3:.4e}  |NP|-eta~{eta:.4e}")
    print(flush=True)


if __name__ == "__main__":
    for p, d in (
        (41, 4),
        (41, 5),
        (73, 8),
        (73, 9),
        (97, 6),
        (97, 8),
        (101, 10),
        (163, 9),
    ):
        if (p - 1) % d == 0:
            run(p, d)
