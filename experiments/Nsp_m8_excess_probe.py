#!/usr/bin/env python3
"""
Nsp_m8_excess_probe.py -- two anomalies found by Nsp_m56_density.py, probed.

(1) NON-INTEGRAL N_sp.  At (n,m) = (64,6) p=193,257,449 and (32,8) p=97 the
    count G(0,0) - Lambda_0 is NOT divisible by n (e.g. 2144/64 = 33.5).
    THE_RESIDUE.md 3 states "G(0) = Lambda_0 + n*N_sp, sporadics arriving in
    complete mu_n-orbits" as an exact identity.  Test: do some sporadic orbits
    have a nontrivial dilation stabiliser (orbit size n/2)?

(2) m=8 EXCESS.  At n=32, m=8, N_sp = 1 occurs at ~40% of primes up to 6000,
    against a density prediction rho = C(32,8)/(32 p^2) ~ 0.01 at the large end.
    That is ~100x.  Extract the extra orbits and look for structure.

Usage: python3 experiments/Nsp_m8_excess_probe.py
"""
import sys, itertools, math
from collections import Counter

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from Nsp_prime_dependence import mu_list, lambda0


def solutions(p, n, m):
    """ALL m-subsets of mu_n with p1 = p2 = 0 (brute force; small n,m only)."""
    S = mu_list(p, n)
    out = []
    for M in itertools.combinations(S, m):
        if sum(M) % p:
            continue
        if sum(x * x for x in M) % p:
            continue
        out.append(frozenset(M))
    return S, out


def orbits(sets, S, p):
    """Partition a set of solutions into mu_n-dilation orbits; return orbit sizes."""
    rem = set(sets)
    orbs = []
    while rem:
        M = next(iter(rem))
        orb = {frozenset((l * x) % p for x in M) for l in S}
        orbs.append((sorted(orb, key=sorted)[0], len(orb)))
        rem -= orb
    return orbs


def stabiliser(M, S, p):
    return [l for l in S if frozenset((l * x) % p for x in M) == M]


def is_char0_family(M, S, p, n):
    """Is M a union of mu_4-cosets?  (the Lambda_0 condensate)"""
    i = next(l for l in S if (l * l) % p == p - 1)      # a square root of -1 in mu_n
    return all(frozenset(((i ** k) * x) % p for x in M) == M for k in (1,))


def describe(M, S, p, n):
    L = sorted(M)
    st = stabiliser(M, S, p)
    # antipodal pair structure
    pairs = sum(1 for x in M if (p - x) % p in M) // 2
    # discrete logs base the generator of mu_n
    g = None
    for cand in S:
        seen = set()
        x = 1
        for k in range(n):
            seen.add(x)
            x = x * cand % p
        if len(seen) == n:
            g = cand
            break
    dl = {}
    x = 1
    for k in range(n):
        dl[x] = k
        x = x * g % p
    logs = sorted(dl[y] for y in M)
    diffs = sorted(Counter((b - a) % n for a in logs for b in logs if a != b).items())
    return {"stab": len(st), "antipodal_pairs": pairs, "logs": logs,
            "log_diff_spectrum": diffs[:6]}


def part1():
    print("=" * 90)
    print("(1) NON-INTEGRAL N_sp -- do sporadic orbits have nontrivial stabilisers?")
    print("=" * 90)
    for n, m, p in [(64, 6, 193), (64, 6, 257), (32, 8, 97), (64, 6, 577)]:
        S, sols = solutions(p, n, m)
        orbs = orbits(sols, S, p)
        l0 = lambda0(n, m)
        sizes = Counter(sz for _, sz in orbs)
        print(f"\n  n={n} m={m} p={p}:  G(0,0)={len(sols)}  Lambda_0={l0}  "
              f"#orbits={len(orbs)}")
        print(f"    orbit-size histogram: {dict(sorted(sizes.items()))}   (n = {n})")
        print(f"    => G(0,0) = sum of orbit sizes = {sum(sz for _, sz in orbs)}; "
              f"(G-L0)/n = {(len(sols)-l0)/n}")
        for M, sz in orbs:
            if sz < n:
                d = describe(M, S, p, n)
                print(f"    SHORT ORBIT size {sz}: stab order {d['stab']}, "
                      f"{d['antipodal_pairs']} antipodal pairs, mu_n-logs {d['logs']}")


def part2():
    print("\n" + "=" * 90)
    print("(2) m=8, n=32 EXCESS -- structure of the extra orbit")
    print("=" * 90)
    n, m = 32, 8
    for p in (5857, 4129, 4001, 3457, 2689, 2113, 1409, 1249, 1217, 1153, 929):
        S, sols = solutions(p, n, m)
        orbs = orbits(sols, S, p)
        l0 = lambda0(n, m)
        # split: char-0 sets are unions of two mu_4 cosets
        i = next(l for l in S if (l * l) % p == p - 1)
        char0 = [M for M in sols if frozenset((i * x) % p for x in M) == M]
        extra = [M for M in sols if frozenset((i * x) % p for x in M) != M]
        print(f"\n  p={p}: G={len(sols)}  mu_4-invariant (char-0) = {len(char0)} "
              f"(Lambda_0={l0})  extra = {len(extra)}")
        if extra:
            eo = orbits(set(extra), S, p)
            print(f"    extra orbits: sizes {[sz for _, sz in eo]}")
            for M, sz in eo:
                d = describe(M, S, p, n)
                print(f"      rep logs {d['logs']}  stab={d['stab']}  "
                      f"antipodal pairs={d['antipodal_pairs']}")
                # does it split as two 4-sets each with p1=p2=0?
                L = sorted(M)
                split = None
                for A in itertools.combinations(L, 4):
                    B = [x for x in L if x not in A]
                    if sum(A) % p == 0 and sum(x*x for x in A) % p == 0 \
                       and sum(B) % p == 0 and sum(x*x for x in B) % p == 0:
                        split = (A, tuple(B))
                        break
                print(f"      splits into two (p1=p2=0) 4-sets? "
                      f"{'YES ' + str(split) if split else 'no'}")


if __name__ == "__main__":
    part1()
    part2()
