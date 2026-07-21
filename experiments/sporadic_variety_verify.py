#!/usr/bin/env python3
"""
JOB (1) verification + JOB (4) measurement.

(A) VERIFY: for m = 4,5,6 enumerate ALL m-subsets M of mu_n with p_1(M)=p_2(M)=0
    by brute force, and check the count equals m! * (#mu_n-orbits) and equals the
    grid-point count on the quadric
        Q_m(x_2..x_{m-1}) = sum x_i^2 + sum_{i<j} x_i x_j + sum x_i + 1 = 0
    intersected with mu_n^{m-2} AND the side condition x_m := -(1+sum x_i) in mu_n,
    all coordinates distinct and != 1.

(B) MEASURE: N_sp(n,m,p) for m=5,6 across n and many primes; also the raw grid
    count on the quadric (dropping the side condition), which is what the
    Weil/Lang-Weil technology actually bounds.
"""
import itertools, sys
from sympy import isprime


def mun(n, p):
    """The subgroup of order n in F_p^x (n | p-1), as a sorted list."""
    assert (p - 1) % n == 0
    g = 2
    while pow(g, (p - 1) // 2, p) == 1 or pow(g, (p - 1) // 3, p) == 1 and (p-1) % 3 == 0:
        g += 1
    # find a true generator
    def is_gen(a):
        m = p - 1
        f, d = set(), m
        dd = 2
        while dd * dd <= d:
            while d % dd == 0:
                f.add(dd); d //= dd
            dd += 1
        if d > 1: f.add(d)
        return all(pow(a, m // q, p) != 1 for q in f)
    g = 2
    while not is_gen(g):
        g += 1
    h = pow(g, (p - 1) // n, p)
    S = [pow(h, i, p) for i in range(n)]
    assert len(set(S)) == n
    return S


def brute_subsets(n, p, m):
    """All m-subsets of mu_n with p1 = p2 = 0 mod p.  Returns list of tuples."""
    S = mun(n, p)
    out = []
    for c in itertools.combinations(S, m):
        if sum(c) % p == 0 and sum(x * x for x in c) % p == 0:
            out.append(c)
    return out


def grid_on_quadric(n, p, m, with_side=True):
    """
    Count ordered tuples (x_2..x_{m-1}) in mu_n^{m-2} with Q_m = 0, and (if
    with_side) x_m = -(1+sum) in mu_n, all of 1,x_2..x_m distinct.
    Returns (count_with_all_conditions, count_quadric_only_on_grid).
    """
    S = mun(n, p)
    Sset = set(S)
    r = m - 2
    tot_full, tot_q = 0, 0
    for x in itertools.product(S, repeat=r):
        s1 = sum(x) % p
        s2 = sum(v * v for v in x) % p
        # sum_{i<j} x_i x_j = (s1^2 - s2)/2
        e2 = (s1 * s1 - s2) * pow(2, p - 2, p) % p
        q = (s2 + e2 + s1 + 1) % p
        if q:
            continue
        tot_q += 1
        if not with_side:
            continue
        xm = (-(1 + s1)) % p
        if xm not in Sset:
            continue
        full = (1,) + x + (xm,)
        if len(set(full)) == m:
            tot_full += 1
    return tot_full, tot_q


def char0_count(n, p, m):
    """
    Number of m-subsets of mu_n with p1=p2=0 that ARE char-0 solutions.
    For n = 2^v, Conway-Jones/Lam-Leung: the only vanishing sums of roots of unity
    are built from 2-term antipodal relations x + (-x).  p1 = 0 in char 0 therefore
    forces M to be a union of m/2 antipodal pairs; p2 = 0 then forces the SQUARES
    to also pair up antipodally, i.e. M is a union of mu_4-cosets.  So the char-0
    solutions are exactly the unions of m/4 cosets of mu_4 -> C(n/4, m/4).
    """
    from math import comb
    if m % 4:
        return 0
    return comb(n // 4, m // 4)


def factorial(k):
    r = 1
    for i in range(2, k + 1): r *= i
    return r


def primes_for(n, count, lo=None):
    """primes p = 1 mod n."""
    out = []
    k = 1 if lo is None else max(1, lo // n)
    while len(out) < count:
        p = k * n + 1
        if p > 3 and isprime(p):
            out.append(p)
        k += 1
    return out


def part_A():
    print("=" * 88)
    print("PART A -- VERIFY the variety reproduces brute-force sporadics exactly")
    print("=" * 88)
    print(f"{'n':>4} {'m':>3} {'p':>7} | {'#M brute':>9} {'m!*orb':>8} {'grid(full)':>10} "
          f"{'char0':>6} {'N_sp':>5} | {'quadric-only grid':>17}")
    rows = []
    for m in (4, 5, 6):
        for n in (8, 16, 32):
            if n < m:
                continue
            for p in primes_for(n, 4, lo=8 * n):
                B = brute_subsets(n, p, m)
                nb = len(B)
                # orbits under mu_n dilation
                S = mun(n, p)
                seen, orbits = set(), 0
                for c in B:
                    key = frozenset(c)
                    if key in seen:
                        continue
                    orbits += 1
                    for lam in S:
                        seen.add(frozenset((lam * x) % p for x in c))
                full, qonly = grid_on_quadric(n, p, m)
                c0 = char0_count(n, p, m)
                nsp = orbits - c0 // 1 if False else None
                # char-0 orbit count: unions of m/4 mu_4-cosets, /n dilation
                c0_orbits = c0 * m // n if c0 else 0
                # exact: each such set has stabiliser mu_4 -> orbit size n/4,
                # so #orbits = c0 / (n/4)
                c0_orbits = (c0 * 4) // n if c0 else 0
                N_sp = orbits - c0_orbits
                ok = (full == nb * factorial(m) // m)  # sets containing 1, ordered
                # #ordered (m-1)-tuples = (#sets containing 1) * (m-1)!
                sets_with_1 = sum(1 for c in B if 1 in c)
                ok2 = (full == sets_with_1 * factorial(m - 1))
                rows.append((n, m, p, nb, orbits, full, c0, N_sp, qonly, ok2))
                print(f"{n:>4} {m:>3} {p:>7} | {nb:>9} {orbits*factorial(m)//1 if False else sets_with_1*factorial(m-1):>8} "
                      f"{full:>10} {c0:>6} {N_sp:>5} | {qonly:>17}   match={ok2}")
    bad = [r for r in rows if not r[-1]]
    print()
    print(f"  ALL MATCH: {len(bad) == 0}   ({len(rows)} cases)")
    return len(bad) == 0


def part_B():
    print()
    print("=" * 88)
    print("PART B -- N_sp and raw grid count on the quadric, m = 4,5,6")
    print("=" * 88)
    print("  N_sp = #(mu_n-orbits of sporadic m-subsets);  T = #(mu_n^{m-2} points on Q_m)")
    print("  crossover p* ~ (n^{m-1}/m!)^{1/2}  (where A = C(n,m)/(n p^2) ~ 1)")
    from math import comb, isqrt
    print(f"\n{'m':>3} {'n':>5} {'p':>9} {'p/p*':>6} | {'T (grid on Q)':>14} {'T/n^(m-3)':>10} "
          f"{'N_sp':>6} | trivial n^(m-3)")
    for m in (4, 5, 6):
        for n in (8, 16, 32, 64):
            if n < m:
                continue
            pstar = isqrt(comb(n, m) * factorial(1) // n) or 1
            ps = primes_for(n, 6, lo=max(2 * n, pstar // 2))
            for p in ps:
                if p < 4 * m:
                    continue
                try:
                    full, qonly = grid_on_quadric(n, p, m)
                except KeyboardInterrupt:
                    raise
                triv = n ** (m - 3)
                print(f"{m:>3} {n:>5} {p:>9} {p/max(pstar,1):>6.2f} | {qonly:>14} "
                      f"{qonly/triv:>10.4f} {'-':>6} | {triv}")
            print()


if __name__ == '__main__':
    part_A()
    if '--full' in sys.argv:
        part_B()
