#!/usr/bin/env python3
"""M4 probe: |S_match|/p^{5/2} for non-paired classes vs d.

Uses S_match = (gram + S_full)/p from the verified expansion.
If Betti is d-stable, non-paired ratios stay O(1) as d grows.
See notes/M4_betti_stability.md
"""
import cmath
import itertools
import math


def powmod(b, e, m):
    r = 1
    b %= m
    while e:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def find_gen(p):
    n = p - 1
    f, x, q = [], n, 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f):
            return g
    return 2


def gauss_table(p, dlog, tw):
    n = p - 1
    out = [0j] * n
    out[0] = -1.0
    for e in range(1, n):
        s = 0j
        for a in range(1, p):
            s += cmath.exp(-2j * math.pi * e * dlog[a] / n) * tw[a]
        out[e] = s
    return out


def run(p, d, jmax=None):
    assert (p - 1) % d == 0
    if jmax is None:
        jmax = min(d, 4)
    prim = find_gen(p)
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    dlog = [0] * p
    pk = 1
    for m in range(p - 1):
        dlog[pk] = m
        pk = (pk * prim) % p
    gtab = gauss_table(p, dlog, tw)
    n = p - 1
    e_rho = n // d

    def g_char(j):
        e = (-j * e_rho) % n
        return gtab[e]

    js = list(range(jmax))
    f = {j: [0j] * p for j in js}
    for j in js:
        for t in range(1, p):
            s = 0j
            for a in range(1, p):
                s += cmath.exp(2j * math.pi * j * dlog[a] / d) * tw[
                    (a + t * ((a * a) % p)) % p
                ]
            f[j][t] = s

    tuples = list(itertools.product(js, repeat=3))
    paired_r, non_r = [], []
    for J, Jp in itertools.product(tuples, repeat=2):
        if sum(J) % d != sum(Jp) % d:
            continue
        gram = 0j
        for t in range(1, p):
            TJ = f[J[0]][t] * f[J[1]][t] * f[J[2]][t]
            TJp = f[Jp[0]][t] * f[Jp[1]][t] * f[Jp[2]][t]
            gram += TJ * TJp.conjugate()
        S_full = 1 + 0j
        for j in J:
            S_full *= g_char(j)
        for j in Jp:
            S_full *= g_char(j).conjugate()
        S_match = (gram + S_full) / p
        ratio = abs(S_match) / (p ** 2.5)
        if sorted(J) == sorted(Jp):
            paired_r.append(ratio)
        else:
            non_r.append(ratio)

    print(f"p={p} d={d} jmax={jmax}  s/√p={(p - 1) / d / p ** 0.5:.3f}")
    print(
        f"  paired:   n={len(paired_r)}  mean={sum(paired_r) / len(paired_r):.3f}  "
        f"max={max(paired_r):.3f}"
    )
    print(
        f"  nonpair:  n={len(non_r)}  mean={sum(non_r) / len(non_r):.3f}  "
        f"max={max(non_r):.3f}  median={sorted(non_r)[len(non_r) // 2]:.3f}"
    )
    print(flush=True)


if __name__ == "__main__":
    for p, d in (
        (61, 3),
        (61, 4),
        (61, 5),
        (61, 6),
        (61, 10),
        (73, 4),
        (73, 8),
        (73, 9),
        (101, 4),
        (101, 5),
        (101, 10),
    ):
        if (p - 1) % d == 0:
            run(p, d)
