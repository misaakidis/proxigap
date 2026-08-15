#!/usr/bin/env python3
"""ROUND 88 -- the conditioned second moment, and a falsification attempt on R87.

PART 1 (the naive second moment).  For the max-class problem
M(n,s,q) = max_lambda |c_lambda|, the collision count

    E := sum_lambda |c_lambda|^2 = #{(S,S') : p_r(S) = p_r(S'), r = 1..q}

gives the free bound M <= sqrt(E).  The brainstorm's k-SAT analogy predicts this
must FAIL by a wide margin, and for a specific reason: E is dominated by
CORRELATED pairs -- here, pairs sharing the same ternary vector d(S).  Measured.

PART 2 (the conditioning).  Conditioning on d is exactly R85/R87's recursion:
within a fixed d the surviving freedom is a subset T of mu_{n/2} carrying the
floor(q/2) remaining conditions.  So the CONDITIONED second moment collapses to
the level-1 problem -- i.e. **P-M1's route (i) is already taken by R87**, and the
whole weight now sits on the ternary criterion.  Checked by comparing E against
its predicted same-d part  sum_z C(n/2,z) 2^z C(n/2-z, (s-z)/2)^2  at q = 1.

PART 3 (falsification).  Sphere packing says crystal-optimality can FAIL (best
known packings in dim 10, 11, 13 are non-lattice).  So widen R87's search: larger
q, larger n, more s, and look for any case where the max class is not the crystal.
"""
import itertools
from math import comb, log2, sqrt


def isprime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def nth_root(p, n):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) == p - 1:
            return z
    raise RuntimeError(f"no primitive {n}-th root mod {p}")


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def class_stats(n, s, q, p):
    """exact: (max, argmax, E = sum |c|^2, #nonempty classes)."""
    z = nth_root(p, n)
    pw = [[pow(z, (r + 1) * i, p) for i in range(n)] for r in range(q)]
    counts = {}
    for S in itertools.combinations(range(n), s):
        key = tuple(sum(pw[r][i] for i in S) % p for r in range(q))
        counts[key] = counts.get(key, 0) + 1
    mx = max(counts.values())
    arg = max(counts, key=counts.get)
    E = sum(v * v for v in counts.values())
    return mx, arg, E, len(counts)


def same_d_pairs(n, s):
    """sum_z C(n/2,z) 2^z C(n/2-z, (s-z)/2)^2 -- pairs sharing a ternary vector."""
    h, tot = n // 2, 0
    for z in range(0, h + 1):
        if (s - z) % 2 or s < z or (s - z) // 2 > h - z:
            continue
        tot += comb(h, z) * (2 ** z) * comb(h - z, (s - z) // 2) ** 2
    return tot


def part1_2():
    print("=" * 104)
    print("PART 1+2 -- the naive second moment fails, and the failure is the "
          "same-d (clustered) pairs")
    print("=" * 104)
    print(f"  {'n':>3} {'s':>3} {'q':>3} {'p':>7} {'C(n,s)':>10} {'max M':>8} "
          f"{'E=sum|c|^2':>13} {'sqrt(E)':>10} {'sqrt(E)/M':>10} "
          f"{'same-d pairs':>13} {'same-d/E':>9}")
    for n, p in ((16, 65537), (16, 257)):
        for s in (6, 8, 10):
            for q in (1, 2):
                mx, arg, E, ncl = class_stats(n, s, q, p)
                sd = same_d_pairs(n, s) if q == 1 else 0
                print(f"  {n:>3} {s:>3} {q:>3} {p:>7} {comb(n,s):>10,} "
                      f"{mx:>8,} {E:>13,} {sqrt(E):>10.1f} "
                      f"{sqrt(E)/mx:>10.2f} "
                      f"{(f'{sd:,}' if sd else '-'):>13} "
                      f"{(f'{sd/E:.4f}' if sd else '-'):>9}")
    print("\n  -> sqrt(E)/M is the factor by which the free second-moment bound "
          "overshoots the truth.")
    print("     At q=1 the same-d pairs alone account for essentially all of E: "
          "that is the clustering,")
    print("     and conditioning on d is precisely R85/R87's recursion.")


def part3():
    print("\n" + "=" * 104)
    print("PART 3 -- falsification attempt on R87's law "
          "M(n,s,q) = C(n/d0, s/d0)")
    print("=" * 104)
    # the criterion needs p >> 3^{n/2}; running below that tests nothing.
    def prime_above(n, lo):
        p = lo - (lo % n) + 1
        while not isprime(p):
            p += n
        return p

    plans = []
    for n, ss, qs in ((16, range(2, 16), range(1, 8)),
                      (32, (4, 6), range(1, 7)),
                      (64, (4,), range(1, 7))):
        thr = 3 ** (n // 2)
        plans.append((n, prime_above(n, 100 * thr), ss, qs))
    tested = failed = gaps = 0
    for n, p, ss, qs in plans:
        print(f"  n={n}: p={p:,}  (ternary first moment 3^{n//2}/p = "
              f"{3.0**(n//2)/p:.3g} -- must be << 1 for the test to be valid)")
        for s in ss:
            if comb(n, s) > 1_200_000:
                continue
            for q in qs:
                d = d0(q)
                if d > n:
                    continue
                if n % d or s % d:
                    gaps += 1
                    continue
                mx, arg, E, ncl = class_stats(n, s, q, p)
                pred = comb(n // d, s // d)
                tested += 1
                if mx != pred or any(a for a in arg):
                    failed += 1
                    print(f"  ** COUNTEREXAMPLE n={n} s={s} q={q} p={p}: "
                          f"max={mx:,} crystal={pred:,} argmax={arg}")
    print(f"\n  -> {tested} divisible cases tested, {failed} counterexamples, "
          f"{gaps} rounding-gap cases skipped.")
    print(f"     R87 tested 31; this adds {tested - 31} more if none failed.")


def part4():
    """where does R87's law start holding?  sweep p across the threshold."""
    print("\n" + "=" * 104)
    print("PART 4 -- the validity transition: max class vs crystal, as p crosses "
          "the ternary threshold 3^{n/2}")
    print("=" * 104)

    def prime_above(n, lo):
        p = max(lo - (lo % n) + 1, n + 1)
        while not isprime(p):
            p += n
        return p

    for n, s, q in ((16, 8, 1), (32, 4, 1), (32, 6, 1)):
        thr = 3 ** (n // 2)
        cry = comb(n // d0(q), s // d0(q))
        print(f"\n  n={n} s={s} q={q}: crystal C({n//d0(q)},{s//d0(q)}) = "
              f"{cry:,};  ternary threshold 3^{n//2} = {thr:,}")
        print(f"  {'p':>18} {'3^(n/2)/p':>12} {'max class':>11} {'crystal':>9} "
              f"{'max/crystal':>12} {'argmax=0?':>10}")
        for mult in (0.001, 0.01, 0.1, 0.5, 1, 2, 10, 100, 1000):
            p = prime_above(n, int(thr * mult))
            mx, arg, E, ncl = class_stats(n, s, q, p)
            print(f"  {p:>18,} {thr/p:>12.4g} {mx:>11,} {cry:>9,} "
                  f"{mx/cry:>12.4f} {str(all(a == 0 for a in arg)):>10}")


if __name__ == "__main__":
    part1_2()
    part3()
    part4()
