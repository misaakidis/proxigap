#!/usr/bin/env python3
"""Lean window test at n=32 (see notes/gas_at_large_w.md): gas = DISJOINT non-coset
collisions of s-subsets agreeing in top-w power sums mod p, for s in the accident window
w < s < d_0.  One critical prime per case (n=16 already gives the full per-p sweep)."""
import itertools, math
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


def main():
    n = 32
    for (w, s, p) in [(5, 6, 1153), (5, 7, 1153), (6, 7, 1153), (5, 6, 2113), (6, 7, 2113)]:
        if (p - 1) % n:
            continue
        g = mu_gen(p, n)
        gp = [pow(g, i, p) for i in range(n)]
        pw = [[pow(gp[i], j, p) for j in range(1, w + 1)] for i in range(n)]
        d0 = d0_of(w)
        B = defaultdict(list)
        cnt = 0
        for M in itertools.combinations(range(n), s):
            key = tuple(sum(pw[i][j] for i in M) % p for j in range(w))
            B[key].append(M)
            cnt += 1
        gas = 0
        for v in B.values():
            if len(v) < 2:
                continue
            for A, C in itertools.combinations(v, 2):
                if set(A) & set(C):
                    continue
                if not coset_exchange(A, C, n, d0):
                    gas += 1
        print(f"n={n} w={w} d0={d0} s={s} p={p} rho={n / math.sqrt(p):.3f}  "
              f"#s-subsets={cnt}  GAS={gas}", flush=True)


if __name__ == "__main__":
    main()
