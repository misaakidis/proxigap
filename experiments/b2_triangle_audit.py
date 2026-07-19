"""Route D audit: is the triangle step in prove_B2_assemble.md Sec 2 lossy by a factor d?

Sec 2 bounds  |NP| <= B d^5 p^{7/2}  by triangle over |N| <= d^5 resonant pairs.
B2_assemble needs |NP| << d^{4-delta} p^{7/2}, i.e. ONE factor of d past triangle.

So the audit quantity is

    tri  := |NP| / (d^5 p^{7/2})        must be  << 1/d
    KEY  := |NP| / (d^4 p^{7/2}) = d*tri  must be  << 1   <-- the real test

The corpus's 3-point table (prove_B2_assemble.md Sec 5) had 2 passes and one bad
miss (p=163,d=9: tri=0.541 vs 1/d=0.111).  This extends it, and in particular
walks the PRIZE DIAGONAL s ~ sqrt(p) using p = k^2+1 prime with d=k, s=k, where
the asymptotic question actually lives.

Speed: f_j(t) = sum_a rho^j(a) psi(a+t a^2) is the DFT over j of the coset sums,
so build the d x p coset-sum array and FFT along the twist axis.
"""

import numpy as np


def find_gen(p):
    n, fac, x, q = p - 1, [], p - 1, 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, n // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def compute_f(p, d):
    """Return f[j, t] for j in [0,d), t in [0,p)."""
    g = find_gen(p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for m in range(p - 1):
        dlog[x] = m
        x = x * g % p
    a = np.arange(1, p, dtype=np.int64)
    cls = dlog[a] % d                       # coset index of each a
    t = np.arange(p, dtype=np.int64)
    # phase[t, a] = psi(a + t a^2)
    expo = (a[None, :] + t[:, None] * (a * a % p)[None, :]) % p
    ph = np.exp(2j * np.pi * expo / p)
    # coset sums C[t, c]
    C = np.zeros((p, d), dtype=np.complex128)
    np.add.at(C.T, cls, ph.T)               # sum ph over a in each class
    # f_j(t) = sum_c e(jc/d) C[t,c]  = inverse-DFT-like; use explicit matrix
    jj = np.arange(d)
    W = np.exp(2j * np.pi * np.outer(jj, np.arange(d)) / d)
    f = (W @ C.T)                           # shape (d, p)
    return f


def run(p, d):
    assert (p - 1) % d == 0
    s = (p - 1) // d
    f = compute_f(p, d)
    f = f[:, 1:]                            # t in F_p^*, matching corpus convention
    g = np.abs(f) ** 2                      # g[j, t]

    total = float(np.sum(np.abs(f.sum(axis=0)) ** 6))

    # Paired = sum over multisets M of size 3 of n_M^2 * sum_t g_a g_b g_c
    paired = 0.0
    for i in range(d):
        for j in range(i, d):
            gij = g[i] * g[j]
            for k in range(j, d):
                if i == j == k:
                    n = 1
                elif i == j or j == k or i == k:
                    n = 3
                else:
                    n = 6
                paired += (n * n) * float(np.dot(gij, g[k]))

    npv = total - paired
    p72 = p ** 3.5
    tri = abs(npv) / (d ** 5 * p72)
    key = abs(npv) / (d ** 4 * p72)
    return dict(p=p, d=d, s=s, ratio=s / p ** 0.5, NP=npv, tri=tri,
                inv_d=1.0 / d, key=key, sign="-" if npv < 0 else "+")


if __name__ == "__main__":
    # prize diagonal: p = k^2+1 prime, d=k, s=k  =>  s/sqrt(p) ~ 1
    diag = [(37, 6), (101, 10), (197, 14), (257, 16), (401, 20), (577, 24),
            (677, 26), (1297, 36), (1601, 40)]
    other = [(73, 8), (163, 9), (97, 8), (241, 12), (281, 14), (409, 17)]

    print("PRIZE DIAGONAL  s ~ sqrt(p)   [B2_assemble needs KEY << 1]")
    print(f"{'p':>6}{'d':>4}{'s':>5}{'s/√p':>7}{'sgn':>4}{'tri':>9}{'1/d':>8}{'KEY=d*tri':>11}")
    for p, d in diag:
        r = run(p, d)
        print(f"{r['p']:>6}{r['d']:>4}{r['s']:>5}{r['ratio']:>7.3f}{r['sign']:>4}"
              f"{r['tri']:>9.4f}{r['inv_d']:>8.4f}{r['key']:>11.4f}")

    print("\nOFF-DIAGONAL")
    print(f"{'p':>6}{'d':>4}{'s':>5}{'s/√p':>7}{'sgn':>4}{'tri':>9}{'1/d':>8}{'KEY=d*tri':>11}")
    for p, d in other:
        if (p - 1) % d:
            continue
        r = run(p, d)
        print(f"{r['p']:>6}{r['d']:>4}{r['s']:>5}{r['ratio']:>7.3f}{r['sign']:>4}"
              f"{r['tri']:>9.4f}{r['inv_d']:>8.4f}{r['key']:>11.4f}")
