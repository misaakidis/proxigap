#!/usr/bin/env python3
"""Verify: <T_J, T_J'> = (p-1) S_match - S_full  (matching-variety expansion).

See notes/prove_G_matching_variety.md
"""
import cmath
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


def run(p, d, J, Jp):
    assert (p - 1) % d == 0
    assert sum(J) % d == sum(Jp) % d
    prim = find_gen(p)
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    dlog = [0] * p
    pk = 1
    for m in range(p - 1):
        dlog[pk] = m
        pk = (pk * prim) % p

    # Precompute rho^j(a) for j in J∪Jp, a in F^x
    js = sorted(set(J) | set(Jp))
    rho = {j: [0j] * p for j in js}
    for j in js:
        for a in range(1, p):
            rho[j][a] = cmath.exp(2j * math.pi * (j * dlog[a]) / d)

    # Precompute f_j(t)
    f = {j: [0j] * p for j in js}
    for j in js:
        for t in range(1, p):
            s = 0j
            for a in range(1, p):
                s += rho[j][a] * tw[(a + t * ((a * a) % p)) % p]
            f[j][t] = s

    gram = 0j
    for t in range(1, p):
        TJ = f[J[0]][t] * f[J[1]][t] * f[J[2]][t]
        TJp = f[Jp[0]][t] * f[Jp[1]][t] * f[Jp[2]][t]
        gram += TJ * TJp.conjugate()

    # Matching: still (p-1)^6 but with table lookups
    xs = list(range(1, p))
    S_match = 0j
    S_full = 0j
    for a0 in xs:
        for a1 in xs:
            for a2 in xs:
                sa = a0 + a1 + a2
                qa = (a0 * a0 + a1 * a1 + a2 * a2) % p
                ca = rho[J[0]][a0] * rho[J[1]][a1] * rho[J[2]][a2]
                for b0 in xs:
                    for b1 in xs:
                        for b2 in xs:
                            chi = ca * (rho[Jp[0]][b0] * rho[Jp[1]][b1] * rho[Jp[2]][b2]).conjugate()
                            term = chi * tw[(sa - b0 - b1 - b2) % p]
                            S_full += term
                            if qa == (b0 * b0 + b1 * b1 + b2 * b2) % p:
                                S_match += term

    # Σ_{t≠0} ψ(tΔ) = (p-1)1_{Δ=0} - 1_{Δ≠0}  ⇒  gram = p S_match - S_full
    pred = p * S_match - S_full
    err = abs(gram - pred)
    print(f"p={p} d={d} J={J} Jp={Jp}")
    print(f"  |gram|={abs(gram):.6e}  |pred|={abs(pred):.6e}  "
          f"relerr={err / max(abs(gram), 1e-30):.3e}")
    print(f"  |S_match|={abs(S_match):.6e}  |S_match|/p^{{5/2}}={abs(S_match) / p ** 2.5:.4f}")
    print(f"  |S_full|={abs(S_full):.6e}  paired={sorted(J) == sorted(Jp)}")
    assert err / max(abs(gram), 1e-12) < 1e-8, "expansion failed"
    return err


if __name__ == "__main__":
    run(13, 3, (0, 0, 0), (0, 1, 2))
    run(13, 4, (0, 0, 0), (0, 2, 2))
    run(13, 4, (0, 0, 0), (0, 0, 0))
    run(17, 4, (0, 0, 0), (0, 2, 2))
    print("OK: expansion identity holds on tested (p,d,J,J').")
