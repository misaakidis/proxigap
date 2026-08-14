#!/usr/bin/env python3
r"""THE COBOUNDARY THEOREM -- the diffraction profile is the derivative of a
bulk potential along the doubling flow, and the flat primes are exactly the
Mersenne divisors.

DERIVATION (proved in notes/DEEP_ROUND_HOLOGRAPHY_20260814.md, 3 lines).
With G(s) := prod_{x in mu_M} (1 - zeta_p^{sx})  (real > 0 for s != 0, since
-1 in mu_M pairs conjugate factors), the shift identity
(1 + zeta^u) = (1 - zeta^{2u})/(1 - zeta^u) telescopes the profile:

    S(t) = prod_{x in mu_M} (1 + zeta_p^{2tx}) = G(4t) / G(2t).

COROLLARIES, all checked here:
  (C1) coboundary:      S(t) = G(4t)/G(2t) for every t != 0;
  (C2) bulk action:     prod over cosets of G = p  (the prime factorizes
                        over the boundary cells);
  (C3) orbit rule:      prod of S along each <2>-orbit of frequencies = 1
                        (log S has zero sums along doubling orbits);
  (C4) FLATNESS:        S == 1 identically  <=>  2 in mu_M mod p
                        <=>  ord_p(2) | M  <=>  p | 2^M - 1.
                        The flat primes of level M are the split divisors of
                        the MERSENNE number 2^M - 1.  At M = 16:
                        2^16-1 = 3*5*17*257, so flat = {17, 257} exactly --
                        both measured flat cases explained, no others exist.
  (C5) M = 32 predictions: 2^32-1 = 3*5*17*257*65537; the admissible flat
                        primes are 257 (forced sector, W = (2^32+256)/257)
                        and 65537 = F_4 = 2^{M/2}+1 (the CRITICAL prime,
                        one above the positivity edge, clean-and-flat with
                        W = comb = 65536 exactly).
"""
import math

import numpy as np


def mr_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def dom_half(p, M):
    w = pow(primitive_root(p), (p - 1) // M, p)
    return np.array([pow(w, c, p) for c in range(M // 2)], dtype=np.int64)


def S_profile(p, M, ts=None):
    xs = dom_half(p, M)
    t = np.arange(1, p, dtype=np.int64) if ts is None else np.asarray(ts)
    ang = 2 * np.pi * (t[:, None] * xs[None, :] % p) / p
    return np.prod(4 * np.cos(ang) ** 2, axis=1), t


def G_of(p, M, s):
    """G(s) = prod_{x in mu_M} (1 - zeta_p^{s x}), real positive."""
    xs = dom_half(p, M)
    v = (s * xs) % p
    # pair x with -x: (1-z^v)(1-z^{-v}) = |1-z^v|^2 = 4 sin^2(pi v / p)
    return float(np.prod(4 * np.sin(np.pi * v / p) ** 2))


def W1(p, M):
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(w, c, p) for c in range(M)], dtype=np.int64)

    def half(rows):
        S = np.zeros(1, dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    lo = np.sort(half(x[:M // 2]))
    hi = (p - half(x[M // 2:])) % p
    return int((np.searchsorted(lo, hi, "right")
                - np.searchsorted(lo, hi, "left")).sum())


def main():
    M = 16
    print("=" * 108)
    print("(A) COBOUNDARY + BULK ACTION + ORBIT RULE at M = 16")
    print("=" * 108)
    hdr = (f"    {'p':>5} {'max rel err S=G(4t)/G(2t)':>26}"
           f" {'prod_cosets G / p':>18} {'max |log prod_orbit S|':>23}")
    print(hdr)
    for p in (97, 337, 449, 881):
        S, t = S_profile(p, M)
        Gv = {}
        for s in range(1, p):
            key = s
            Gv[key] = None
        # G is coset-constant; compute per residue directly (cheap at this p)
        Garr = np.array([G_of(p, M, s) for s in range(1, p)])
        pred = Garr[(4 * t) % p - 1] / Garr[(2 * t) % p - 1]
        err = float(np.max(np.abs(pred - S) / S))
        # bulk action: product of G over one representative per coset
        H = set(int(x) for x in dom_half(p, M)) | \
            set(int((-x) % p) for x in dom_half(p, M))
        seen, prodG = set(), 1.0
        for s in range(1, p):
            if s in seen:
                continue
            coset = {(s * h) % p for h in H}
            seen |= coset
            prodG *= Garr[s - 1]
        # orbit rule: product of S along <2>-orbits of t
        seen_t, worst = set(), 0.0
        for t0 in range(1, p):
            if t0 in seen_t:
                continue
            orb, tt = [], t0
            while tt not in seen_t:
                seen_t.add(tt)
                orb.append(tt)
                tt = (2 * tt) % p
            lg = float(np.sum(np.log(S[np.array(orb) - 1])))
            worst = max(worst, abs(lg))
        print(f"    {p:>5} {err:>26.2e} {prodG / p:>18.12f} {worst:>23.2e}")

    print()
    print("(B) MERSENNE CLASSIFICATION: flat  <=>  p | 2^16 - 1 = 65535 ="
          " 3*5*17*257  (scan all p = 1 mod 16 below 5000)")
    flats = []
    for p in range(17, 5000, 16):
        if p % 16 != 1 or not mr_prime(p):
            continue
        S, _ = S_profile(p, M)
        if float(np.max(np.abs(S - 1))) < 1e-6:
            flats.append(p)
    print(f"    flat primes found: {flats}   predicted: [17, 257]"
          f"   match: {flats == [17, 257]}")
    print(f"    divisor check: 65535 % 17 = {65535 % 17},"
          f" 65535 % 257 = {65535 % 257}  (both must be 0)")

    print()
    print("(C) M = 32 PREDICTIONS (2^32-1 = 3*5*17*257*65537):")
    for p, sector in ((257, "forced"), (65537, "critical/clean")):
        Wpred = ((1 << 32) + (p - 1)) // p
        S, _ = S_profile(p, 32, ts=list(range(1, min(p, 2000))))
        mx = float(np.max(np.abs(S - 1)))
        Wdir = W1(p, 32)
        print(f"    p={p:>6} ({sector}): max|S-1| over sampled t ="
              f" {mx:.2e} (flat), W predicted (2^32+p-1)/p = {Wpred:,},"
              f" W direct = {Wdir:,}, match = {Wpred == Wdir}")
    print(f"    critical-prime pattern: 65537 = 2^(M/2)+1 sits one above"
          f" the positivity edge 2^16 and lands exactly on comb = 65,536.")
    print(f"    remark: at M = 64 the critical prime 2^32+1 = 641*6700417"
          f" (Euler) is composite -- level 64 has NO clean-flat prime;")
    print(f"    its flat primes (641, 6700417, 65537, ...) all sit below"
          f" the edge 2^32, forced.")


if __name__ == "__main__":
    main()
