#!/usr/bin/env python3
"""
gas_window_badprimes.py -- the exact set of primes at which the WINDOW gas is nonzero, n=16.

Window gas element: delta = 1_A - 1_B, A,B disjoint s-subsets of mu_n, w < s < d_0, with
equal top-w power sums mod p (equivalently prod_{j=0}^w (X-g^j) | sum delta_i X^i in F_p[X]),
and NOT a mu_{d_0}-coset exchange.  Char-0 forbids these; we scan p to find the finite bad set.

If the bad primes are all < critical (~ n^2 = 256), then gas = 0 at critical density is a
theorem-with-finite-check for n=16.  We also report the largest bad prime to see how the crude
norm bound (2s)^{phi(n)} compares to the truth.
"""
import itertools, sys
from collections import defaultdict


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def mu_gen(p, n):
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if h != 1 and all(pow(h, n // q, p) != 1 for q in [2]):
            return h


def coset_exchange(A, B, n, d0):
    step = n // d0
    for T in (set(A) - set(B), set(B) - set(A)):
        for r in set(t % step for t in T):
            if not {r + step * a for a in range(d0)} <= T:
                return False
    return True


def window_gas_at(n, p, w, ss):
    g = mu_gen(p, n)
    if g is None:
        return None
    gp = [pow(g, i, p) for i in range(n)]
    pw = [[pow(gp[i], j, p) for j in range(1, w + 1)] for i in range(n)]
    d0 = d0_of(w)
    total = 0
    detail = {}
    for s in ss:
        B = defaultdict(list)
        for M in itertools.combinations(range(n), s):
            key = tuple(sum(pw[i][j] for i in M) % p for j in range(w))
            B[key].append(M)
        gs = 0
        for v in B.values():
            if len(v) < 2:
                continue
            for A, C in itertools.combinations(v, 2):
                if set(A) & set(C):
                    continue
                if not coset_exchange(A, C, n, d0):
                    gs += 1
        detail[s] = gs
        total += gs
    return total, detail


def sieve(hi):
    is_p = [True] * (hi + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(hi ** .5) + 1):
        if is_p[i]:
            for j in range(i * i, hi + 1, i):
                is_p[j] = False
    return [i for i in range(2, hi + 1) if is_p[i]]


def main():
    n = 16
    HI = 20000
    primes = [p for p in sieve(HI) if (p - 1) % n == 0]
    print(f"n={n}, critical p ~ n^2 = {n * n}.  Scanning p = 1 mod {n} up to {HI}.")
    for w in [4, 5, 6]:
        d0 = d0_of(w)
        ss = list(range(w + 1, d0))       # the window
        if not ss:
            print(f"  w={w}: window (w,d0)=({w},{d0}) is EMPTY (no integer s).")
            continue
        bad = []
        for p in primes:
            r = window_gas_at(n, p, w, ss)
            if r and r[0] > 0:
                bad.append((p, r[1]))
        maxbad = bad[-1][0] if bad else None
        print(f"  w={w} d0={d0} window s in {ss}: bad primes = "
              f"{[b[0] for b in bad]}  (max bad = {maxbad}; critical = {n*n})")
        for p, det in bad:
            print(f"      p={p}: gas by s = {det}")


if __name__ == "__main__":
    main()
