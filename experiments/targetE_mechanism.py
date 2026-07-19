#!/usr/bin/env python3
"""Target E mechanism: is the worst-case excess driven by the ARITHMETIC OF s
(not of p)?  targetE_excess.md sec5 found "no arithmetic pattern in the bad
primes" -- [NOT FOUND].  Hypothesis here: the pattern is in s, not p.  The
worst-case max_p excess(p,s)/s^2 should correlate with s having small odd prime
factors (which create near-degenerate collision families), explaining why
s = 2^v (no odd factors) is the best-behaved -- the prize's own domain.

excess(p,s) = R_3(F_p) - R_3(C),  R_3(C) = D_3 + [3|s](4s^2 - 12s)  (route1a THM).
R_3(F_p) by hashing s^3 triples on (sum, sumsq) mod p.  We scan primes p = 1 mod s
in [0.5 s^2, 8 s^2], report max excess / s^2 and / s^3, grouped by the arithmetic
type of s.
"""

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for q in range(3, int(n ** 0.5) + 1, 2):
        if n % q == 0:
            return False
    return True


def primroot(p):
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


def mu_s(p, s):
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return np.array(sorted(set(out)), dtype=np.int64)


def R3_Fp(p, s):
    a = mu_s(p, s)
    if len(a) != s:
        return None
    A = a[:, None, None]
    B = a[None, :, None]
    C = a[None, None, :]
    keys = (((A + B + C) % p) * p + (A * A + B * B + C * C) % p).ravel()
    _, cnts = np.unique(keys, return_counts=True)
    return int((cnts.astype(np.int64) ** 2).sum())


def D3(s):
    return s * (s - 1) * (s - 2) * 6 + 9 * s * (s - 1) + s


def R3_C(s):
    return D3(s) + (4 * s * s - 12 * s if s % 3 == 0 else 0)


def odd_part(s):
    while s % 2 == 0:
        s //= 2
    return s


def small_odd_factor(s):
    """smallest odd prime factor of s, or 1 if s is a power of 2."""
    o = odd_part(s)
    if o == 1:
        return 1
    for q in range(3, o + 1, 2):
        if o % q == 0:
            return q
    return o


def scan(s, lo=0.5, hi=8.0, maxprimes=40):
    rc = R3_C(s)
    best, bp, count = 0, None, 0
    p = int(lo * s * s)
    p += (1 - p) % s          # make p = 1 mod s
    if p < 2:
        p = 1 + s
    while p <= hi * s * s and count < maxprimes:
        if is_prime(p):
            r = R3_Fp(p, s)
            if r is not None:
                exc = r - rc
                if exc > best:
                    best, bp = exc, p
                count += 1
        p += s
    return best, bp, count


if __name__ == "__main__":
    # group s by arithmetic type
    groups = {
        "2^v": [16, 32, 64, 128],
        "3*2^k": [12, 24, 48, 96],
        "5*2^k": [20, 40, 80],
        "7*2^k": [28, 56, 112],
        "2*prime": [22, 26, 34, 38, 46, 58, 62],   # odd part = prime >= 11
        "prime": [17, 23, 29, 31, 37, 41, 47],
    }
    print(f"{'type':>9} {'s':>5} {'sof':>4} {'maxexc':>9} {'/s^2':>7} {'/s^3':>8}"
          f" {'p*':>7} {'#pr':>4}")
    summary = {}
    for typ, slist in groups.items():
        r2s = []
        for s in slist:
            best, bp, cnt = scan(s)
            sof = small_odd_factor(s)
            print(f"{typ:>9} {s:>5} {sof:>4} {best:>9} {best/s**2:>7.2f}"
                  f" {best/s**3:>8.4f} {str(bp):>7} {cnt:>4}")
            r2s.append(best / s ** 2)
        summary[typ] = (np.median(r2s), max(r2s))
    print("\n  type       median(maxexc/s^2)   max(maxexc/s^2)")
    for typ, (med, mx) in summary.items():
        print(f"  {typ:>9}      {med:>8.2f}            {mx:>8.2f}")
    print("\nHypothesis: max_exc/s^2 grows with the smallest odd prime factor of s;")
    print("s=2^v (no odd factor) is the tightest => Target E best in the prize domain.")
