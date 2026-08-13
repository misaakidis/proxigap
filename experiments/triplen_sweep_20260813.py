#!/usr/bin/env python3
r"""THE TRIPLEN TEST: does the accidental excess live in the 3 | p-1 channel?

MOTIVATION (harmonics round).  The domain n = 2^b has NO 3-fold symmetry --
triplen harmonics (multiples of 3) cannot resonate with any subgroup of mu_n.
But the FIELD can carry cube roots of unity: mu_3 lives in F_p^x iff p = 1 mod 3.
The registered anomalies split suspiciously along exactly this line:
    excess primes   12289 (1 mod 3), 786433 (1 mod 3)   ratio 1.92-4.5x
    rigid primes      257 (2 mod 3), 641 (2 mod 3), 65537 (2 mod 3)   zero asym
though the rigid three also have the PROVEN dyadic-registration mechanism
(ord_p(2) small), which confounds.  This sweep separates the variables.

DESIGN.  n = 32, h = 1.  For ~40 primes = 1 mod 32 in each class mod 3
(p in [10^4, 4x10^5], so lambda is deep but supply-rich), exact census by MITM:
    asym(p) = N(p) - 65535    (every symmetric subset solves h = 1),
    ratio(p) = asym / [(2^32 - 2^16)/p].
Also ord_p(2) per prime, to flag dyadic registration separately.

SECOND PANEL.  The flat-weight certificate catalogue (2048 negacyclic norms at
n = 32): distribution of N mod 3, and the mod-3 class of the carrying primes.
Since Q(zeta_3) is NOT a subfield of the 2-power cyclotomic (the forced
quadratic structures are x^2+y^2 and x^2+2y^2 only), I PRE-REGISTER: no mod-3
bias in the norms, and no skew among carrying primes -- if the census skew is
real it must come from mid-sigma structured families, not maximal asymmetry.

PRE-REGISTERED for the sweep: genuinely uncertain.  Hypothesis under test: the
p = 1 mod 3 class shows mean ratio > 1 (carrying quantized structured families)
while p = 2 mod 3 shows ratio <= 1 after removing dyadically registered primes.
Null: both classes sit at ratio ~ 1 and the two known excess primes are flukes.
"""
import math
from array import array
from collections import Counter, defaultdict


def is_prime(m):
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


def ord2(p):
    o, x = 1, 2
    while x != 1:
        x = x * 2 % p
        o += 1
    return o


def asym_count(p, n=32):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    dom = [pow(w, e, p) for e in range(n)]
    H = n // 2
    lo = array('i', [0]) * (1 << H)
    hi = array('i', [0]) * (1 << H)
    for arr, base in ((lo, 0), (hi, H)):
        for mask in range(1, 1 << H):
            low = mask & -mask
            v = arr[mask ^ low] + dom[base + low.bit_length() - 1]
            arr[mask] = v - p if v >= p else v
    tab = Counter(lo)
    N = 0
    for mask in range(1 << H):
        N += tab.get((p - hi[mask]) % p, 0)
    return N - 1 - 65535        # minus empty, minus the symmetric block


def bareiss_det(M):
    M = [row[:] for row in M]
    m, sign, prev = len(M), 1, 1
    for k in range(m - 1):
        if M[k][k] == 0:
            for i in range(k + 1, m):
                if M[i][k]:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[-1][-1]


def negacyclic_norm(eps):
    L = len(eps)
    M = [[0] * L for _ in range(L)]
    for c in range(L):
        for b, e in enumerate(eps):
            r, wrap = (b + c) % L, (b + c) // L
            M[r][c] += e * (-1) ** wrap
    return abs(bareiss_det(M))


def main():
    n = 32
    print("=" * 104)
    print("(A) THE TRIPLEN SWEEP  (n = 32, h = 1; ~40 primes = 1 mod 32 per class mod 3)")
    print("=" * 104)
    classes = {1: [], 2: []}
    start = 10000 + ((1 - 10000) % 32)      # smallest >= 10^4 with p = 1 mod 32
    assert start % 32 == 1 and start % 2 == 1
    p = start - 32
    while min(len(v) for v in classes.values()) < 40 and p < 600000:
        p += 32
        if not is_prime(p):
            continue
        r3 = p % 3
        if len(classes[r3]) >= 40:
            continue
        a = asym_count(p, n)
        ann = (2 ** 32 - 2 ** 16) / p
        classes[r3].append((p, a, a / ann, ord2(p)))
    for r3 in (1, 2):
        rows = classes[r3]
        ratios = sorted(x[2] for x in rows)
        mean = sum(ratios) / len(ratios)
        med = ratios[len(ratios) // 2]
        reg = [x for x in rows if x[3] <= 64]
        big = sorted(rows, key=lambda x: -x[2])[:5]
        print(f"\n  class p = {r3} mod 3:  {len(rows)} primes,"
              f"  mean ratio {mean:.4f},  median {med:.4f},"
              f"  min {ratios[0]:.4f},  max {ratios[-1]:.4f}")
        print(f"    dyadically registered (ord_2(p) <= 64): {len(reg)}"
              + (f"  -> {[(x[0], round(x[2], 3)) for x in reg]}" if reg else ""))
        print(f"    top ratios: {[(x[0], round(x[2], 3)) for x in big]}")

    print("\n" + "=" * 104)
    print("(B) THE CERTIFICATE PANEL: flat-weight norms mod 3, and carrying primes mod 3")
    print("=" * 104)
    L = 16
    seen = bytearray(1 << L)
    reps = []
    for mask in range(1 << L):
        if seen[mask]:
            continue
        m2 = mask
        for _ in range(2 * L):
            seen[m2] = 1
            top = (m2 >> (L - 1)) & 1
            m2 = ((m2 << 1) & ((1 << L) - 1)) | (1 - top)
        reps.append(mask)
    mod3 = Counter()
    carrying = Counter()
    sieve_limit = 1 << 16
    sieve = bytearray([1]) * (sieve_limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(sieve_limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    plist = [i for i in range(2, sieve_limit + 1) if sieve[i]]
    for mask in reps:
        eps = [1 if (mask >> i) & 1 else -1 for i in range(L)]
        N = negacyclic_norm(eps)
        mod3[N % 3] += 1
        x = N
        for q in plist:
            if q * q > x:
                break
            if x % q == 0:
                while x % q == 0:
                    x //= q
                if q % 32 == 1:
                    carrying[q % 3] += 1
        if x > 1 and x % 32 == 1:
            carrying[x % 3] += 1
    tot = sum(mod3.values())
    print(f"  norms mod 3 over {tot} orbits:  0: {mod3[0]}  1: {mod3[1]}  2: {mod3[2]}"
          f"   (uniform would be ~{tot // 3} each)")
    print(f"  carrying-prime incidences (p = 1 mod 32) by class mod 3:"
          f"  1 mod 3: {carrying[1]},  2 mod 3: {carrying[2]}")


if __name__ == "__main__":
    main()
