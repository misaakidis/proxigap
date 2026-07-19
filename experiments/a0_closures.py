#!/usr/bin/env python3
"""A0 closures: verify the C1 closed-form factorization of the twisted
cross-moment (notes/a0_closures.md).

C1 identity (derived): for j != j' (mod d), chi nontrivial,
mu := rho^{j-j'} chi^2:
  S_chi := Sum_{t != 0} T_j(t) conj(T_{j'}(t)) conj(chi(t))
         = g(conj chi) * g(mu) * J          if mu nontrivial,
    J := Sum_{x != 0, +-1} rho^j(x) chi(x^2-1) conj(mu)(x-1)
       = Sum_x rho^j(x) chi(x+1) (chi conj mu)(x-1),
and |J| <= 2 sqrt(p) by Weil unless the character data degenerates
(enumerable: rho^j trivial — excluded).  Hence |S_chi| <= (2+o(1)) p^{3/2}
for ALL chi — an isomorphism F_j = F_{j'} (x) L_chi would force
|S_chi| ~ p^2: CLOSURE 1 proved (Kummer case; det comparison already
forces L tame, so this is the only case).

PREDICTIONS:
  C1a: the identity S_chi = g(conj chi) g(mu) J holds EXACTLY (1e-9 rel)
       for random (j, j', chi) at (p,d) = (101,4), (113,8), (229,4).
  C1b: max_chi |S_chi| / p^{3/2} <= 2.5 at these domains (matching the
       derived 2 sqrt(p) Jacobi bound + lower-order terms; consistent with
       E5's measured 2.0-2.9 which included the extreme-value tail).
  C1c: the mu-trivial degenerate chi (chi^2 = rho^{j'-j}, <= 2 of them)
       give |S_chi| = O(p), not p^{3/2}-breaking.
"""

import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def run(p, d, pairs):
    n = p - 1
    g = primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(n):
        ind[x] = k
        x = x * g % p
    a = np.arange(1, p)
    psi_a = np.exp(2j * np.pi * a / p)
    E2 = np.exp(2j * np.pi * np.outer(np.arange(p), (a * a) % p) / p)

    def T(j):
        return E2 @ (np.exp(2j * np.pi * j * ind[a] / d) * psi_a)

    def chi_e(e, v):
        return np.exp(2j * np.pi * e * ind[v % p] / n) if v % p else 0

    def gauss_e(e):
        return (np.exp(2j * np.pi * e * ind[a] / n) * psi_a).sum()

    print(f"\n=== p={p}, d={d} ===")
    rng = np.random.default_rng(7)
    tv = np.arange(1, p)
    for (j, jp) in pairs:
        Tj, Tjp = T(j), T(jp)
        base = Tj[1:] * Tjp[1:].conj()
        # C1a: exact identity at random chi
        errs = []
        for _ in range(6):
            e = int(rng.integers(1, n))
            mu_e = ((j - jp) * n // d + 2 * e) % n
            if mu_e == 0:
                continue
            chi_t = np.exp(-2j * np.pi * e * ind[tv] / n)
            S = (base * chi_t).sum()
            xs = np.array([x for x in range(2, p - 1) if x != p - 1])
            # J = sum over x != 0, 1, -1
            xs = np.array([x for x in range(1, p) if x not in (1, p - 1)])
            J = sum(chi_e((j * n // d) % n, x)
                    * chi_e(e, (x + 1) % p)
                    * chi_e((e - mu_e) % n, (x - 1) % p)
                    for x in xs)
            pred = gauss_e((-e) % n) * gauss_e(mu_e) * J
            # x=1 correction term: a=b => excluded by a^2 != b^2 already;
            # b-sum special cases at x = -1 (a = -b: a^2 = b^2, excluded)
            errs.append(abs(S - pred) / max(abs(S), 1))
        print(f"  (j,j')=({j},{jp}): C1a max rel err {max(errs):.2e}")
        # C1b/C1c: full chi scan
        order = np.argsort(ind[tv])
        spec = np.abs(np.fft.fft(base[order]))
        mx = spec[1:].max() / p ** 1.5   # exclude chi trivial (e=0 slot)
        # degenerate chi: 2e = (jp-j) n/d mod n
        target = ((jp - j) * n // d) % n
        deg = [e for e in range(1, n) if (2 * e) % n == target]
        degvals = []
        for e in deg:
            chi_t = np.exp(-2j * np.pi * e * ind[tv] / n)
            degvals.append(abs((base * chi_t).sum()) / p ** 1.5)
        print(f"    C1b max_chi |S|/p^1.5 = {mx:.3f}; "
              f"C1c degenerate-chi values/p^1.5 = "
              f"{[f'{v:.3f}' for v in degvals]}")


if __name__ == "__main__":
    run(101, 4, [(1, 2), (1, 3), (2, 3)])
    run(113, 8, [(1, 3), (2, 5), (1, 4)])
    run(229, 4, [(1, 2), (1, 3)])
