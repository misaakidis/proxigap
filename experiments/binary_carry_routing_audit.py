#!/usr/bin/env python3
"""Exact audit for section 25 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.

Routing expansion of a Fourier minor M(T,B) = det(zeta^(t b)) through one
butterfly stage of the fast Fourier transform, applied recursively.  Rows in
the same class modulo N/2 form a pair and feed both halves; a single row
chooses the even or the odd half.  A routing is LIVE if every factor it
produces has a live routing in turn.

Claims checked, rows and columns normalised to contain 0, exact arithmetic:

  1. No live routing implies M = 0; a nonzero minor has a live routing.
  2. Exactly one live routing implies the norm of M is a power of 2.
  3. Counts.  (zeros, of which no live routing, of which cancelling routings,
     nonzero minors with a unique live routing):
       N=8:  size 2 (5, 5, 0, 12); size 3 (45, 45, 0, 108);
             size 4 (149, 117, 32, 532).
       N=16: size 2 (17, 17, 0, 32); size 3 (945, 945, 0, 864).
  4. Class-size condition (necessary for M != 0): for every r, each class of
     T modulo N/2^r has at most #(B mod 2^r) elements, and each class of B
     modulo 2^r has at most #(T mod N/2^r) elements.  No nonzero minor
     violates it, and the zeros it explains are exactly those with no live
     routing in the ranges above.

Stdlib only; a few seconds; run from experiments/.  Finite evidence.
"""
from functools import lru_cache
from itertools import combinations

from binary_carry_chebotarev_audit import minor, norm


@lru_cache(maxsize=None)
def live(T, B, N):
    n = len(T)
    if n != len(B):
        return 0
    if n == 0:
        return 1
    if N == 1:
        return 1 if n == 1 else 0
    d = N // 2
    Be = tuple(sorted(b // 2 for b in B if b % 2 == 0))
    Bo = tuple(sorted(b // 2 for b in B if b % 2))
    cls = {}
    for t in T:
        cls.setdefault(t % d, []).append(t)
    pairs = [c for c, v in cls.items() if len(v) == 2]
    singles = [c for c, v in cls.items() if len(v) == 1]
    need = len(Be) - len(pairs)
    if need < 0 or need > len(singles):
        return 0
    total = 0
    for choice in combinations(singles, need):
        Ue = tuple(sorted(pairs + list(choice)))
        Uo = tuple(sorted(pairs + [s for s in singles if s not in choice]))
        total += live(Ue, Be, d) * live(Uo, Bo, d)
    return total


def class_sizes_ok(T, B, N):
    m = N.bit_length() - 1
    for r in range(m + 1):
        ct, cb = {}, {}
        for t in T:
            ct[t % (1 << (m - r))] = ct.get(t % (1 << (m - r)), 0) + 1
        for b in B:
            cb[b % (1 << r)] = cb.get(b % (1 << r), 0) + 1
        if max(ct.values()) > len(cb) or max(cb.values()) > len(ct):
            return False
    return True


def main():
    expect = {(8, 2): (5, 5, 0, 12), (8, 3): (45, 45, 0, 108),
              (8, 4): (149, 117, 32, 532), (16, 2): (17, 17, 0, 32),
              (16, 3): (945, 945, 0, 864)}
    for (N, n), want in expect.items():
        subs = [T for T in combinations(range(N), n) if T[0] == 0]
        zeros = dead = cancel = unique = 0
        for T in subs:
            for B in subs:
                m = minor(T, B, N)
                r = live(T, B, N)
                ok = class_sizes_ok(T, B, N)
                if any(m):
                    assert r > 0 and ok, (T, B)
                    if r == 1:
                        x = norm(m)
                        assert x & (x - 1) == 0, (T, B)
                        unique += 1
                else:
                    zeros += 1
                    dead += r == 0
                    cancel += r > 0
                    assert (r == 0) == (not ok), (T, B)
        assert (zeros, dead, cancel, unique) == want, (N, n, zeros, dead,
                                                        cancel, unique)
        print(f"N={N} size {n}: {zeros} zeros = {dead} with no live routing "
              f"+ {cancel} cancelling; {unique} nonzero with a unique routing")
    print("routing audit: all assertions passed")


if __name__ == '__main__':
    main()
