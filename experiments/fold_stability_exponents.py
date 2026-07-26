#!/usr/bin/env python3
"""K3: which exponent sets survive the FRI fold with the rate preserved?

Write f(X) = f_e(X^2) + X f_o(X^2).  An exponent 2j goes to f_e with exponent j; an
exponent 2j+1 goes to f_o with exponent j.  The fold f' = f_e + beta f_o therefore has

        T'  =  { floor(t/2) : t in T }        as a subset of Z/(n/2).

Since floor(./2) is 2-to-1,  |T'| >= ceil(|T|/2), with EQUALITY iff T is a union of
dyadic blocks {2j, 2j+1}.  So:

    rate preserved  <=>  T is block-aligned;  otherwise the rate strictly INCREASES.

Iterating: to preserve the rate for r rounds, T must be a union of aligned dyadic
intervals of length 2^r.  An interval of length divisible by 2^r is the canonical case.

Usage: python3 experiments/fold_stability_exponents.py
"""

def fold(T):
    return sorted({t // 2 for t in T})

def trajectory(T, n, rounds):
    out = [(n, sorted(T))]
    for _ in range(rounds):
        T = fold(T); n //= 2
        out.append((n, T))
    return out

def rate_track(T, n, rounds):
    """(dim, n, rate) per round."""
    r = []
    for (nn, TT) in trajectory(T, n, rounds):
        r.append((nn, len(TT), len(TT)/nn))
    return r

if __name__ == "__main__":
    n = 64
    print("Rate under folding, dim/n per round  (rate PRESERVED iff the set is block-aligned)\n")
    cases = [
        ("RS interval {0..15}   (k=16, block-aligned)", list(range(16))),
        ("RS interval {0..15} shifted {1..16}", list(range(1, 17))),
        ("deployed syndrome window {1,2}", [1, 2]),
        ("twisted window {1,6}   (u=3)", [1, 6]),
        ("twisted window {1,14}  (u=7)", [1, 14]),
        ("block-aligned pair {0,1}", [0, 1]),
        ("block-aligned quad {0,1,2,3}", [0, 1, 2, 3]),
        ("non-aligned pair {0,2}", [0, 2]),
    ]
    for name, T in cases:
        tr = rate_track(T, n, 4)
        print(f"{name:44s} " + "  ".join(f"{d}/{nn}={rr:.3f}" for nn, d, rr in tr))
    print()
    print("|T'| vs ceil(|T|/2) over ALL subsets of Z/16 of size 2,3,4  (equality = block-aligned):")
    from itertools import combinations
    import math
    for sz in (2, 3, 4):
        eq = tot = 0
        for T in combinations(range(16), sz):
            tot += 1
            if len(fold(T)) == math.ceil(sz/2): eq += 1
        print(f"  |T|={sz}: {eq}/{tot} sets halve the dimension ({100*eq/tot:.1f}%)")
