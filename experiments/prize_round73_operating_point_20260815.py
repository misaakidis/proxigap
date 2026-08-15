#!/usr/bin/env python3
"""
ROUND 73 -- the operating point, composed.  Four checks, all reproduced here.

 §1  the crystal is STRUCTURALLY absent at the prize's own size m = k+q, at all four rates:
     q is a power of two so d0 = 2q, k is a multiple of d0, hence m/d0 = k/d0 + 1/2.
 §2  so Lambda_max = C(B-1, k/d0) = C(127,64) = 2^123.17 against a budget 2^128 -- the 4.829-bit
     sliver, derived from the operating point rather than quoted as a Stirling defect.
 §3  fold^j(S) is EXACTLY the set of full mu_{2^j}-cosets contained in S, so block-freeness is the
     fold-survival condition tau(S) < log2 d0.
 §4  two block-free seeds share a syndrome IFF their difference is a band-vanishing PTE pair; in
     characteristic zero those are block swaps (PTE.TWOPOWER.RIGIDITY), which block-freeness
     forbids.  Every collision found at seven small cells is witnessed by a NON-block PTE pair.
"""
import itertools, math
from collections import defaultdict


def lb(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a+1) - math.lgamma(b+1) - math.lgamma(a-b+1)) / math.log(2)


def prim(p):
    m, d, f = p-1, 2, []
    while d*d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in f):
            return g


def fold(S, N):
    h = N // 2
    return {y for y in range(h) if y in S and (y + h) in S}, h


def tau(S, n):
    cur, N, t = set(S), n, 0
    while True:
        cur, N = fold(cur, N)
        if not cur or N == 0:
            return t
        t += 1


def section1_2():
    print("="*100); print("§1-2  the operating point"); print("="*100)
    n, logp, q = 1 << 20, 255, 4096
    d0 = 2*q; B = n//d0
    print(f"  {'rho':>6} {'k':>9} {'m=k+q':>9} {'m/d0':>7} {'crystal?':>10} "
          f"{'Lambda_max = C(B-1,k/d0)':>26} {'budget':>8} {'shortfall':>10}")
    for den in (2, 4, 8, 16):
        k = n//den; m = k+q
        v = lb(B-1, k//d0)
        print(f"  1/{den:<4} {k:>9} {m:>9} {m/d0:>7.2f} "
              f"{('NO' if m % d0 else 'yes'):>10} {'2^'+format(v,'.2f'):>26} "
              f"{'2^128':>8} {128-v:>10.3f}")
    print("\n  m/d0 = k/d0 + 1/2 always, because q is a 2-power (so d0 = 2q) and d0 | k.")


def section3():
    import random
    print(); print("="*100)
    print("§3  fold^j(S) == { full mu_{2^j}-cosets contained in S }"); print("="*100)
    rng = random.Random(0); ok = tot = 0
    for n in (16, 32, 64, 128):
        for _ in range(200):
            dens = rng.choice([0.3, 0.5, 0.7, 0.9])
            S = {i for i in range(n) if rng.random() < dens}
            for j in range(1, 4):
                d = 1 << j; step = n//d
                direct = {r for r in range(step)
                          if all((r + t*step) % n in S for t in range(d))}
                cur, N = set(S), n
                for _ in range(j):
                    cur, N = fold(cur, N)
                tot += 1; ok += (cur == direct)
    print(f"  agreement: {ok}/{tot}")
    print("  => block-free w.r.t. d0 = 2^b  <=>  tau(S) < b.")


def section4():
    print(); print("="*100)
    print("§4  every block-free syndrome collision is a NON-block PTE pair"); print("="*100)
    print(f"  {'p':>6} {'n':>4} {'w':>2} {'|S|':>4} | {'block-free':>11} {'collisions':>11} | witness")
    for (p, n, w, size) in [(97,16,2,3),(193,16,2,3),(97,16,2,5),(193,16,2,5),
                            (257,16,2,5),(97,16,3,5),(769,16,2,5)]:
        d0 = 1
        while d0 <= w:
            d0 <<= 1
        b = d0.bit_length()-1
        z = pow(prim(p), (p-1)//n, p); mu = [pow(z, i, p) for i in range(n)]
        bf = [S for S in itertools.combinations(range(n), size) if tau(S, n) < b]
        fib = defaultdict(list)
        for S in bf:
            fib[tuple(sum(pow(mu[i], r, p) for i in S) % p
                      for r in range(1, w+1))].append(S)
        colls = [(v[0], v[1]) for v in fib.values() if len(v) > 1]

        def blocky(T):
            T = set(T)
            step = n//d0
            return all(not (cos & T) or cos <= T
                       for cos in ({(r+t*step) % n for t in range(d0)} for r in range(step)))
        nb = sum(1 for (S, Sp) in colls
                 if not (blocky(set(S)-set(Sp)) and blocky(set(Sp)-set(S))))
        tag = ("ALL non-block (sporadic)" if colls and nb == len(colls)
               else "none" if not colls else f"{nb}/{len(colls)} non-block")
        print(f"  {p:>6} {n:>4} {w:>2} {size:>4} | {len(bf):>11} {len(colls):>11} | {tag}")


if __name__ == "__main__":
    section1_2(); section3(); section4()
