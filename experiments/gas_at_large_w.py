#!/usr/bin/env python3
"""
gas_at_large_w.py -- measure the GAS: mod-p collisions of m-subsets of mu_n that are NOT
mu_{d_0}-coset exchanges (i.e. not the char-0 structured family), broken down by
s = |M \ M'| (= deg of the disjoint reduced parts), at w = Theta(n).

Reductions verified in notes/gas_at_large_w.md:
 (a) g=gcd(sigma_M,sigma_M')=sigma_{M cap M'}; sigma_M=g u, sigma_M'=g v, deg u=deg v=s=|M\M'|;
     deg(sigma_M-sigma_M')<k  <=>  deg(u-v)<s-w.  So WLOG disjoint s-subsets agreeing in top w.
 (b) s<=w => u,v monic of degree s agreeing in all s coefficients => u=v, contra disjoint. So s>=w+1.
 (c) char-0 collisions need mu_{d_0}-invariance of the difference => d_0 | s. With s>=w+1 and
     d_0=least 2-power>w (so d_0<=2w), char-0 collisions have s in {d_0, 2d_0, ...}.
     A gas collision has s>=w+1 and (crucially) may have s NOT a multiple of d_0.
"""
import itertools, sys
from collections import defaultdict
from math import comb


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def esym_top(M, p, w, zp):
    """top w elementary symmetric fns of {zeta^i : i in M} mod p (coeffs of prod (X - zeta^i))."""
    c = [1]
    for i in M:
        a = zp[i]
        nc = c + [0]
        for j in range(len(c) - 1, -1, -1):
            nc[j + 1] = (nc[j + 1] - a * c[j]) % p
        c = nc
    return tuple(c[1:w + 1])


def is_coset_exchange(M, Mp, n, d0):
    step = n // d0
    for T in (set(M) - set(Mp), set(Mp) - set(M)):
        for r in set(t % step for t in T):
            if not {r + step * a for a in range(d0)} <= T:
                return False
    return True


def mu_gen(p, n):
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if h != 1 and all(pow(h, n // q, p) != 1 for q in [2]):
            return h
    return None


def run(n, p, m, w, g):
    zp = [pow(g, i, p) for i in range(n)]
    d0 = d0_of(w)
    B = defaultdict(list)
    for M in itertools.combinations(range(n), m):
        B[esym_top(M, p, w, zp)].append(M)
    char0 = gas = 0
    gas_by_s = defaultdict(int)
    ch_by_s = defaultdict(int)
    for v in B.values():
        if len(v) < 2:
            continue
        for A, C in itertools.combinations(v, 2):
            s = len(set(A) - set(C))
            if is_coset_exchange(A, C, n, d0):
                char0 += 1; ch_by_s[s] += 1
            else:
                gas += 1; gas_by_s[s] += 1
    return char0, gas, dict(sorted(gas_by_s.items())), dict(sorted(ch_by_s.items())), d0


def main():
    n = 16
    primes = [17, 97, 113, 193, 241, 257, 353, 449, 577, 641, 769, 929, 1153]
    print(f"n={n}.  d0=least 2-power>w.  s=|M\\M'|; (b) forces s>=w+1; char-0 needs d0|s.")
    print(f"{'p':>5} {'m':>3} {'w':>3} {'d0':>3} | {'char0':>7} {'GAS':>7} {'C(n,m)^2/p^w':>13} | gas-by-s / char0-by-s")
    for (m, w) in [(8, 4), (8, 5), (8, 6), (6, 3), (6, 4), (10, 5), (10, 6)]:
        if w >= m:
            continue
        for p in primes:
            if (p - 1) % n:
                continue
            g = mu_gen(p, n)
            if g is None:
                continue
            c0, gs, gbs, cbs, d0 = run(n, p, m, w, g)
            print(f"{p:>5} {m:>3} {w:>3} {d0:>3} | {c0:>7} {gs:>7} {comb(n, m) ** 2 / p ** w:>13.2g} | "
                  f"gas{gbs}  char0{cbs}")
        print()


if __name__ == "__main__":
    main()
