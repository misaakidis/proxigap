#!/usr/bin/env python3
"""
JOB (4): measure, for w = 2 and m = 4,5,6, at and around the crossover p*:

  Nsets  = #{ m-subsets M of mu_n : p_1(M) = p_2(M) = 0 }   (exact, meet-in-middle)
  N_sp   = #(mu_n-orbits of SPORADIC such M)  = (Nsets - Nsets_char0)/n
  T_full = #{ x in mu_n^{m-1} : p_1(1,x) = p_2(1,x) = 0 }   ORDERED, distinctness NOT
           imposed  -- this is the honest "variety on the grid" count that the
           Weil / Lang-Weil technology bounds.
  T_quad = #{ x in mu_n^{m-2} : Q_m(x) = 0 }                the "eliminate x_m" proxy.

char-0 solutions (n = 2^v): unions of m/4 cosets of mu_4  => C(n/4, m/4) sets.
"""
import itertools, sys
from math import comb, isqrt
from collections import defaultdict
import numpy as np
from sympy import isprime


def mun(n, p):
    def is_gen(a):
        d, f = p - 1, set()
        dd = 2
        while dd * dd <= d:
            while d % dd == 0:
                f.add(dd); d //= dd
            dd += 1
        if d > 1: f.add(d)
        return all(pow(a, (p - 1) // q, p) != 1 for q in f)
    g = 2
    while not is_gen(g):
        g += 1
    h = pow(g, (p - 1) // n, p)
    S = [pow(h, i, p) for i in range(n)]
    assert len(set(S)) == n and all(pow(x, n, p) == 1 for x in S)
    return np.array(S, dtype=np.int64)


def _tuple_sums(S, p, k):
    """All (s1, s2) mod p over ORDERED k-tuples from S, as a flat int64 key array."""
    n = len(S)
    s1 = np.zeros(1, dtype=np.int64); s2 = np.zeros(1, dtype=np.int64)
    for _ in range(k):
        s1 = ((s1[:, None] + S[None, :]) % p).ravel()
        s2 = ((s2[:, None] + (S * S) % p) % p).ravel()
    return s1, s2


def T_full(n, p, m):
    k = m - 1
    k1, k2 = k // 2, k - k // 2
    a1, a2 = _tuple_sums(S_CACHE[(n, p)], p, k1)
    b1, b2 = _tuple_sums(S_CACHE[(n, p)], p, k2)
    kb = b1 * p + b2
    kb.sort()
    need = ((-1 - a1) % p) * p + ((-1 - a2) % p)
    lo = np.searchsorted(kb, need, 'left'); hi = np.searchsorted(kb, need, 'right')
    return int((hi - lo).sum())


def T_quad(n, p, m):
    r = m - 2
    k1, k2 = r // 2, r - r // 2
    S = S_CACHE[(n, p)]
    a1, a2 = _tuple_sums(S, p, k1)
    b1, b2 = _tuple_sums(S, p, k2)
    inv2 = pow(2, p - 2, p)
    tot = 0
    CH = 1 << 14
    for i in range(0, len(a1), CH):
        s1 = (a1[i:i+CH, None] + b1[None, :]) % p
        s2 = (a2[i:i+CH, None] + b2[None, :]) % p
        q = (s2 + (s1 * s1 % p - s2) % p * inv2 + s1 + 1) % p
        tot += int((q == 0).sum())
    return tot


def count_sets(n, p, m):
    """Exact # of m-SUBSETS of mu_n with p1=p2=0, by meet-in-the-middle."""
    S = S_CACHE[(n, p)]
    k1, k2 = m // 2, m - m // 2
    B = defaultdict(list)
    for c in itertools.combinations(range(n), k2):
        s1 = s2 = 0
        for i in c:
            s1 += int(S[i]); s2 += int(S[i]) ** 2
        B[(s1 % p, s2 % p)].append(frozenset(c))
    tot = 0
    for c in itertools.combinations(range(n), k1):
        s1 = s2 = 0
        for i in c:
            s1 += int(S[i]); s2 += int(S[i]) ** 2
        key = ((-s1) % p, (-s2) % p)
        if key not in B:
            continue
        cs = frozenset(c)
        for d in B[key]:
            if cs.isdisjoint(d):
                tot += 1
    return tot // comb(m, k1)


def primes_near(target, n, count):
    out, k = [], max(1, (target - 1) // n - count // 2)
    while len(out) < count:
        p = k * n + 1
        if p > 4 * n and isprime(p):
            out.append(p)
        k += 1
    return out


S_CACHE = {}

def main():
    print("=" * 112)
    print("w = 2.  crossover p* = sqrt(C(n,m)/n) ~ n^((m-1)/2).  triv = 2 n^(m-3).")
    print("=" * 112)
    hdr = (f"{'m':>2} {'n':>4} {'p':>9} {'p/p*':>5} | {'#sets':>7} {'c0':>4} {'N_sp':>5} | "
           f"{'T_full':>9} {'triv':>9} {'T/triv':>8} {'n^(m-1)/p^2':>11} | "
           f"{'T_quad':>10} {'Tq/Tf':>7}")
    print(hdr)
    for m in (4, 5, 6):
        for n in (16, 32, 64):
            if n < 2 * m:
                continue
            pstar = max(5, isqrt(comb(n, m) // n))
            for p in primes_near(pstar, n, 5):
                S_CACHE[(n, p)] = mun(n, p)
                ns = count_sets(n, p, m)
                c0sets = comb(n // 4, m // 4) if m % 4 == 0 else 0
                c0orb = c0sets * 4 // n if c0sets else 0
                nsp = (ns - c0sets) // n if (ns - c0sets) % n == 0 else float('nan')
                tf = T_full(n, p, m)
                tq = T_quad(n, p, m) if m - 2 <= 4 else -1
                triv = 2 * n ** (m - 3)
                main_t = n ** (m - 1) / p ** 2
                print(f"{m:>2} {n:>4} {p:>9} {p/pstar:>5.2f} | {ns:>7} {c0sets:>4} {nsp:>5} | "
                      f"{tf:>9} {triv:>9} {tf/triv:>8.4f} {main_t:>11.1f} | "
                      f"{tq:>10} {tq/tf if tf else float('nan'):>7.2f}")
                del S_CACHE[(n, p)]
            print()
            sys.stdout.flush()


if __name__ == '__main__':
    main()
