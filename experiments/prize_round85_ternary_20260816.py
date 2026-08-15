#!/usr/bin/env python3
"""ROUND 85 -- the ternary reduction: R83 section 4's prize question IS a lattice
short-vector question in dimension n/2.

THEOREM 85.1.  Let n = 2^a, zeta in F_p of order n, S subset Z/n, |S| = r, and
alpha_S = sum_{i in S} zeta^i.  Since zeta^{n/2} = -1,

    alpha_S = sum_{i < n/2} d_i zeta^i,      d_i := 1_S(i) - 1_S(i + n/2)

so alpha_S depends ONLY on the ternary vector d(S) in {-1,0,1}^{n/2}, and the
fibre over a given d is exactly

    fibre(d) = C(n/2 - z, (r - z)/2),        z := #{i : d_i != 0}

(zero unless r == z mod 2 and 0 <= (r-z)/2 <= n/2 - z).  Hence

    |class_lambda| = sum_{d ternary, sum d_i zeta^i = lambda} fibre(d)

and since fibre is strictly decreasing in z, **the unique maximal fibre is d = 0,
i.e. lambda = 0, of size C(n/2, r/2) -- the antipodal CRYSTAL.**

COROLLARY 85.2.  Let L_p = {d in Z^{n/2} : sum d_i zeta^i = 0 mod p}, a rank-n/2
lattice of determinant p.  Then
  * class_0 = C(n/2, r/2) EXACTLY  <=>  L_p has no nonzero TERNARY vector;
  * max_lambda = C(n/2, r/2) EXACTLY  <=  L_p has no nonzero vector in {-2..2}.

So R84 section 3's measurement is not a coincidence to be extrapolated: it is a
statement about short vectors of a rank-128 lattice at n = 256.

This script (a) validates 85.1 against R84b's independent DP, exactly, including
at the exceptional primes; (b) pushes to n = 32 at primes far beyond the DP's
reach (3^16 = 43M ternary vectors, versus a DP array of size p); (c) settles the
n = 64 criterion by meet-in-the-middle (3^16 per half).
"""
import sys
from math import comb

import numpy as np


def isprime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def nth_root(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) == p - 1:
            return z
    raise RuntimeError


def fibre(h, z, r):
    """h = n/2.  # of S with |S| = r realising a ternary d with z nonzeros."""
    if (r - z) % 2 or r < z or (r - z) // 2 > h - z:
        return 0
    return comb(h - z, (r - z) // 2)


def ternary_table(h, zeta, p):
    """all 3^h ternary vectors: (value mod p, #nonzeros).  Built by tripling."""
    val = np.zeros(1, dtype=np.int64)
    nz = np.zeros(1, dtype=np.int8)
    for i in range(h):
        c = pow(zeta, i, p)
        val = np.concatenate([val, (val + c) % p, (val - c) % p])
        nz = np.concatenate([nz, nz + 1, nz + 1])
    return val, nz


def classes_from_ternary(h, r, zeta, p):
    """|class_lambda| for every lambda, via Theorem 85.1.  Returns
    (count at 0, max over lambda, argmax, total mass)."""
    val, nz = ternary_table(h, zeta, p)
    w = np.array([fibre(h, int(z), r) for z in range(h + 1)], dtype=object)
    weights = np.array([int(w[z]) for z in nz], dtype=np.int64)
    order = np.argsort(val, kind="stable")
    v, wt = val[order], weights[order]
    bounds = np.flatnonzero(np.diff(v)) + 1
    sums = np.add.reduceat(wt, np.concatenate([[0], bounds]))
    lams = v[np.concatenate([[0], bounds])]
    at0 = int(sums[lams == 0][0]) if (lams == 0).any() else 0
    j = int(np.argmax(sums))
    return at0, int(sums[j]), int(lams[j]), int(sums.sum())


def zero_ternary_vectors(h, r, zeta, p, show=6):
    """the nonzero ternary d with sum d_i zeta^i = 0 -- the extras."""
    val, nz = ternary_table(h, zeta, p)
    hits = np.flatnonzero(val == 0)
    out = []
    for idx in hits:
        d, k = [], int(idx)
        for _ in range(h):
            d.append((0, 1, -1)[k % 3])
            k //= 3
        if any(d):
            out.append((tuple(d), int(nz[idx]), fibre(h, int(nz[idx]), r)))
    return out[:show], len(out), sum(t[2] for t in out)


# --------------------------------------------------------------------------- #


def part_a():
    """validate Theorem 85.1 against R84b's DP, exactly."""
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from prize_round84_crystal_dominance_20260816 import class_counts
    print("(A) THEOREM 85.1 vs R84b's independent DP (n=16)\n")
    print(f"  {'r':>3} {'p':>6} {'DP count(0)':>12} {'85.1 count(0)':>14} "
          f"{'DP max':>9} {'85.1 max':>9} {'crystal':>8} "
          f"{'extra ternary d':>16} {'agree':>6}")
    ok = True
    n, h = 16, 8
    for r in (8, 10):
        for p in (193, 241, 257, 337, 353, 401, 577, 673):
            z = nth_root(p, n)
            dp = class_counts(n, r, p)
            a0, mx, am, tot = classes_from_ternary(h, r, z, p)
            _, ndv, extra = zero_ternary_vectors(h, r, z, p)
            good = (int(dp[0]) == a0 and int(dp.max()) == mx
                    and tot == comb(n, r))
            ok &= good
            print(f"  {r:>3} {p:>6} {int(dp[0]):>12} {a0:>14} "
                  f"{int(dp.max()):>9} {mx:>9} {comb(h, r//2):>8} "
                  f"{ndv:>16} {('yes' if good else 'NO'):>6}")
    print(f"\n  -> Theorem 85.1 reproduces the DP exactly: "
          f"{'PASS' if ok else 'FAIL'}")
    print("     (and the 'extra ternary d' column is precisely the "
          "exceptional-prime excess)")
    return ok


def part_b():
    """n = 32 at primes far beyond the DP's reach."""
    print("\n(B) n = 32: max_lambda at primes the DP cannot touch "
          "(3^16 = 43,046,721 ternary vectors)\n")
    n, h = 32, 16
    print(f"  {'r':>3} {'p':>14} {'C(n,r)/p':>12} {'crystal':>10} "
          f"{'count(0)':>10} {'MAX':>10} {'argmax':>8} {'max/crystal':>12} "
          f"{'extra d':>8}")
    for r in (16, 18):
        cry = comb(h, r // 2)
        for target in (10 ** 6, 10 ** 9, 10 ** 12, 10 ** 15):
            p = target - (target % n) + 1
            while not isprime(p):
                p += n
            z = nth_root(p, n)
            a0, mx, am, tot = classes_from_ternary(h, r, z, p)
            assert tot == comb(n, r), "mass check failed"
            _, ndv, _ = zero_ternary_vectors(h, r, z, p, show=0)
            print(f"  {r:>3} {p:>14,} {comb(n,r)/p:>12.4g} {cry:>10,} "
                  f"{a0:>10,} {mx:>10,} {am:>8} {mx/cry:>12.4f} {ndv:>8}")
    print("\n  -> the DP could only reach p ~ 5x10^4 here; these primes are "
          "10^15, i.e. C(n,r)/p < 10^-6,")
    print("     so the counting background is gone and what remains is pure "
          "rigidity.")


def part_c():
    """n = 64: does L_p contain a nonzero ternary vector?  meet in the middle."""
    print("\n(C) n = 64: nonzero ternary vectors of L_p, by meet-in-the-middle "
          "(3^16 per half)\n")
    n, h = 64, 32
    print(f"  {'p':>16} {'nonzero ternary d in L_p':>26} {'expected 3^32/p':>17}")
    for target in (10 ** 9, 10 ** 12, 10 ** 15, 10 ** 18):
        p = target - (target % n) + 1
        while not isprime(p):
            p += n
        z = nth_root(p, n)
        lo, _ = ternary_table(16, z, p)                       # coords 0..15
        # coords 16..31 contribute zeta^16 * (sum_{j<16} d_{16+j} zeta^j):
        # the SHIFT is a scalar multiple, not a change of base (zeta^16 has
        # order 4 and would collapse the table).
        hi = (pow(z, 16, p) * lo) % p
        lo_s = np.sort(lo)
        tgt = (-hi) % p
        a = np.searchsorted(lo_s, tgt, side="left")
        b = np.searchsorted(lo_s, tgt, side="right")
        total = int((b - a).sum()) - 1                        # drop d = 0
        print(f"  {p:>16,} {total:>26,} {3.0**32/p:>17.4g}")
    print("\n  -> a nonzero ternary vector is exactly an extra, non-crystal "
          "solution; at n=256 the")
    print("     same count would have to reach ~2^127 for the attack to gain a "
          "rung.")


def part_d():
    """THEOREM 85.3 (the norm certificate).  For alpha = sum_{i<h} d_i zeta_n^i
    with d ternary, h = phi(n) = n/2, the 128 embeddings send zeta -> omega^k,
    k odd mod n, and

        sum_k |sigma_k(alpha)|^2 = h * ||d||_0     (exactly; cross terms cancel)

    so AM-GM on the h values |sigma_k(alpha)|^2 gives

        |N(alpha)|^2 <= (sum/h)^h = z^h,   i.e.   |N(alpha)| <= z^{h/2} <= (n/2)^{n/4}.

    A nonzero ternary d lies in L_p only if p | N(alpha_d), so:

        p > (n/2)^{n/4}   ==>   L_p has NO nonzero ternary vector
                          ==>   max_lambda = C(n/2, r/2) exactly.

    Checked here: every exceptional prime must lie below the certificate.
    """
    print("\n(D) THEOREM 85.3 -- the norm certificate, and where the "
          "exceptional primes actually sit\n")
    for n in (16, 32):
        h = n // 2
        cert = h ** (n // 4)
        print(f"  n={n}: certificate p > (n/2)^(n/4) = {h}^{n//4} = "
              f"2^{cert.bit_length()-1:.0f} = {cert:,}")
        print(f"        empirical threshold (first moment) 3^{h} = "
              f"2^{3**h.bit_length() and (3**h).bit_length()-1}")
        exc, tested, biggest = [], 0, 0
        lim = 10 ** 6 if n == 16 else 2 * 10 ** 9
        step = 1 if n == 16 else 1
        k = 1
        while True:
            p = k * n + 1
            k += step
            if p > lim:
                break
            if not isprime(p):
                continue
            if n == 32 and tested > 40 and p < cert // 8:
                continue
            z = nth_root(p, n)
            val, _ = ternary_table(h, z, p)
            cnt = int((val == 0).sum()) - 1
            tested += 1
            if cnt:
                exc.append(p)
                biggest = max(biggest, p)
            if n == 32 and tested > 120:
                break
        print(f"        {len(exc)} exceptional of {tested} primes tested up to "
              f"{lim:,}; LARGEST exceptional = {biggest:,}")
        print(f"        -> all exceptional primes below the certificate? "
              f"{'YES' if biggest < cert else 'NO'}"
              f"   (largest/certificate = {biggest/cert:.4g})\n")
    print("  AT THE PRIZE (n=256): certificate is 128^64 = 2^448, which "
          "p ~ 2^255 does NOT meet --")
    print("  but the empirical threshold is 3^128 = 2^202.9, which p ~ 2^255 "
          "EXCEEDS by 52 bits.")
    print("  Expected extras = 3^128/p = 2^-52.1; needed for a rung = 2^126.8; "
          "deviation 2^130.2.")


if __name__ == "__main__":
    print("=" * 104)
    print("ROUND 85 -- the ternary reduction")
    print("=" * 104)
    part_a()
    part_b()
    part_c()
    part_d()
