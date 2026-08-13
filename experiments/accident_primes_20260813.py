#!/usr/bin/env python3
r"""THE STRUCTURE OF THE ACCIDENT PRIMES: the registration index d(p), the
Proth family, and where the accident lives on the crystal.

THE INVARIANT.  d(p) := min{d >= 1 : 2^d in mu_n mod p} = ord_p(2)/gcd(ord_p(2), n)
-- the index of the doubling map's orbit over the code crystal.  d = 1 is
strict registration (2 in mu_n: the halo/rigidity screens); small d means the
powers of 2 nearly align with the domain, so Z-relations with small binary
weight (p itself has NAF weight 3: p = 2^{a}+2^{b}+1 for the known excess
primes) descend to DOMAIN relations mod p.

PRE-REGISTERED (H1) excess at the (n = 32, h = 1) census correlates with small
d(p): the top-excess primes concentrate at small d.  (H2) the small-odd-
cofactor Proth primes t*2^m + 1 (t <= 15) have elevated mean excess.  (H3) the
solutions of small-d excess primes concentrate on <2^d>-ray-structured
supports: the mean overlap |S cap (S + s)| between a solution support and its
shift by s = dlog_w(2^{d}) exceeds the random-mask null |S|^2/32.  Honest
risk: the triplen round's mod-3 hypothesis died in exactly this arena; these
may too.

Full census: every prime p = 1 mod 32 in (10^3, 2*10^5), exact MITM.
"""
import math
import random
from collections import defaultdict

import numpy as np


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


def factorize(m):
    fac, d = {}, 2
    while d * d <= m:
        while m % d == 0:
            fac[d] = fac.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    return fac


def order2(p):
    o = p - 1
    for q in factorize(p - 1):
        while o % q == 0 and pow(2, o // q, p) == 1:
            o //= q
    return o


def naf_weight(x):
    w = 0
    while x:
        if x & 1:
            w += 1
            x -= 2 - (x & 3)      # +1 if x = 1 mod 4 else -1
        x >>= 1
    return w


def census(p, n=32):
    """(asym count, dom, subset-sum arrays) at h = 1, exact."""
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    dom = np.array([pow(w, e, p) for e in range(n)], dtype=np.int64)
    lo = np.zeros(1, dtype=np.int64)
    for x in dom[:16]:
        lo = np.concatenate([lo, (lo + x) % p])
    hi = np.zeros(1, dtype=np.int64)
    for x in dom[16:]:
        hi = np.concatenate([hi, (hi + x) % p])
    tab = np.bincount(lo, minlength=p)
    N = int(tab[(p - hi) % p].sum())
    return N - 65536, w, dom, lo, hi


def main():
    rng = random.Random(20260813)
    lo_p, hi_p = 1000, 200000
    sieve = bytearray([1]) * (hi_p + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(hi_p ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    primes = [q for q in range(lo_p, hi_p) if sieve[q] and q % 32 == 1]

    print("=" * 106)
    print(f"(A) THE CENSUS: all {len(primes)} primes = 1 mod 32 in"
          f" ({lo_p:,}, {hi_p:,}), exact asym count at (n, h) = (32, 1)")
    print("=" * 106)
    rows = []
    for p in primes:
        asym, w, dom, lo, hi = census(p)
        ann = (2.0 ** 32 - 2 ** 16) / p
        o = order2(p)
        d = o // math.gcd(o, 32)
        t = (p - 1) >> ((p - 1) & -(p - 1)).bit_length() - 1
        rows.append((p, asym / ann, d, naf_weight(p), t))
    print(f"  done; ratios span"
          f" [{min(r for _, r, *_ in rows):.3f}, {max(r for _, r, *_ in rows):.3f}]")

    print("\n" + "=" * 106)
    print("(B) H1/H2: excess stratified by the registration index d(p),"
          " NAF weight, and the Proth cofactor t")
    print("=" * 106)
    def strat(key, buckets, label):
        print(f"\n  by {label}:")
        print(f"    {'bucket':>16} {'#p':>6} {'mean ratio':>11}"
              f" {'median':>8} {'max':>8}")
        for name, sel in buckets:
            v = sorted(r for row in rows if sel(key(row)) for r in [row[1]])
            if not v:
                continue
            print(f"    {name:>16} {len(v):>6} {sum(v) / len(v):>11.4f}"
                  f" {v[len(v) // 2]:>8.4f} {v[-1]:>8.4f}")
    strat(lambda r: r[2], [("d = 1-2", lambda d: d <= 2),
                           ("d = 3-8", lambda d: 3 <= d <= 8),
                           ("d = 9-64", lambda d: 9 <= d <= 64),
                           ("d = 65-512", lambda d: 65 <= d <= 512),
                           ("d > 512", lambda d: d > 512)], "d(p)")
    strat(lambda r: r[3], [("NAF w <= 3", lambda w: w <= 3),
                           ("NAF w = 4-5", lambda w: 4 <= w <= 5),
                           ("NAF w >= 6", lambda w: w >= 6)], "NAF weight")
    strat(lambda r: r[4], [("t <= 15 (Proth)", lambda t: t <= 15),
                           ("t = 17-255", lambda t: 17 <= t <= 255),
                           ("t > 255", lambda t: t > 255)],
          "odd cofactor t of p-1")
    print("\n  top 15 by excess ratio:")
    print(f"    {'p':>9} {'ratio':>7} {'d(p)':>6} {'NAF':>4} {'t':>7}")
    for p, r, d, wn, t in sorted(rows, key=lambda x: -x[1])[:15]:
        print(f"    {p:>9,} {r:>7.3f} {d:>6,} {wn:>4} {t:>7,}")
    print("  bottom 10 (most rigid):")
    for p, r, d, wn, t in sorted(rows, key=lambda x: x[1])[:10]:
        print(f"    {p:>9,} {r:>7.3f} {d:>6,} {wn:>4} {t:>7,}")

    print("\n" + "=" * 106)
    print("(C) H3: does the accident live on the <2^d> ray?  Support-shift"
          " overlap on sampled solutions")
    print("=" * 106)
    small_d = sorted([row for row in rows if row[2] <= 12], key=lambda x: -x[1])
    generic = sorted([row for row in rows if row[2] > 512],
                     key=lambda x: -x[1])
    picks = small_d[:3] + generic[:3]
    print(f"    {'p':>9} {'class':>9} {'d':>5} {'shift s':>8}"
          f" {'mean |S∩(S+s)|':>15} {'null |S|^2/32':>14} {'ratio':>7}"
          f" {'#samples':>9}")
    for p, r, d, wn, t in picks:
        asym, w, dom, lo, hi = census(p)
        # dlog of 2^d base w within mu_32 (exists by def of d)
        target = pow(2, d, p)
        s = next(e for e in range(32) if pow(w, e, p) == target)
        # sample solutions: random hi-mask -> matching lo-masks via dict
        buckets = defaultdict(list)
        for m_, v in enumerate(lo):
            if len(buckets[int(v)]) < 4:
                buckets[int(v)].append(m_)
        tot_ov, tot_null, cnt = 0.0, 0.0, 0
        order = rng.sample(range(1 << 16), 40000)
        for mh in order:
            need = (p - int(hi[mh])) % p
            for ml in buckets.get(need, ()):
                full = ml | (mh << 16)
                if full == 0:
                    continue
                S = [(full >> e) & 1 for e in range(32)]
                if sum(S) == 32 or all(S[e] == S[(e + 16) % 32]
                                       for e in range(16)):
                    continue          # skip full set and symmetric (crystal)
                ov = sum(S[e] & S[(e + s) % 32] for e in range(32))
                k = sum(S)
                tot_ov += ov
                tot_null += k * k / 32.0
                cnt += 1
            if cnt >= 600:
                break
        cls = "small-d" if d <= 12 else "generic"
        if cnt:
            print(f"    {p:>9,} {cls:>9} {d:>5} {s:>8}"
                  f" {tot_ov / cnt:>15.3f} {tot_null / cnt:>14.3f}"
                  f" {tot_ov / max(tot_null, 1e-9):>7.3f} {cnt:>9}")
        else:
            print(f"    {p:>9,} {cls:>9} {d:>5} -- no asymmetric solutions"
                  f" sampled")

    print("\n" + "=" * 106)
    print("(D) THE FAMILY DENSITY, and the prize-scale implication")
    print("=" * 106)
    for D in (2, 8, 64, 512):
        c = sum(1 for row in rows if row[2] <= D)
        print(f"    P[d(p) <= {D:>3}] = {c}/{len(rows)} = {c / len(rows):.4f}"
              f"   (heuristic ~ c*D/((p-1)/n): {D * 32 * 2 / (lo_p + hi_p):.4f})")
    print("  at prize scale (p-1)/n ~ 2^235: the small-d family has density"
          " ~ D/2^235 -- measure zero;")
    print("  its members are enumerable (divisors of 2^{nd} - lambda-type"
          " conditions), which is what the")
    print("  average-over-fields residue needs: the structured enemy is a"
          " sparse, listable family.")


if __name__ == "__main__":
    main()
