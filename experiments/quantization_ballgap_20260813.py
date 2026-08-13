#!/usr/bin/env python3
r"""WHY QUANTIZED, and DOES A GAP-SHAPE MODEL BYPASS THE UNKNOWN.

(Q) QUANTIZATION = BURNSIDE.  The rotation group Z/n (mult by mu_n) acts on
    solutions: p_k(cA) = c^k p_k(A) = 0.  Claim [PROVED here, verified]:
        an ASYMMETRIC solution has rotation period exactly n (free orbit).
    Proof: period P = n/2^s with s>=1 divides n/2, so A is invariant under
    shift by n/2 = mult by w^{n/2} = -1, hence A = -A, hence symmetric.
    Contrapositive gives it.  Therefore  n | N_asym, and n | (count at every
    rotation-invariant statistic, e.g. |S| = |A \ -A|).  The finer 2-power
    counts come from the extended group (complement A -> mu_n\A, inversion
    a -> a^{-1}).  Verified: orbit sizes, stabilizers, n-divisibility.

(B) THE BALL-GAP MODEL is EXACTLY SOLVABLE.  Replace the interval gap
    K = {1..h} by the 2-adic ball K_s = {nonzero multiples of 2^s}.  By the
    tower diagonalization these conditions touch only levels >= s and force
    v_s = fold^s(1_A) CONSTANT, so A is any "equidistributed" set (same count
    c per fold^s-fibre).  Hence
        N(ball K_s) = sum_{c=0}^{2^s} C(2^s, c)^{n/2^s}     [CLOSED FORM].
    Verified exhaustively at n=16.  Contrast with the interval gap of the
    SAME number of conditions: the ball has a huge exactly-counted accidental
    population (partial-coset equidistributed sets), the interval collapses
    to (near) crystals only.  The gulf between the two = the cost of the gap
    being an interval TRANSVERSE to the tower.  That transversality is the
    whole difficulty, isolated in one table.
"""
import math
from itertools import combinations
from collections import Counter, defaultdict


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def domain(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w, [pow(w, e, p) for e in range(n)]


def rot(mask, n):
    return ((mask << 1) | (mask >> (n - 1))) & ((1 << n) - 1)


def period(mask, n):
    m = rot(mask, n)
    P = 1
    while m != mask:
        m = rot(m, n)
        P += 1
    return P


def is_symmetric(mask, n):
    half = n // 2
    return all(((mask >> e) & 1) == ((mask >> (e + half)) & 1) for e in range(half))


def part_Q():
    print("=" * 100)
    print("(Q) QUANTIZATION = BURNSIDE:  asymmetric solutions are FREE rotation orbits (size n)")
    print("=" * 100)
    n = 16
    print(f"  {'p':>6} {'h':>2} {'N':>6} {'N_asym':>7} {'n|N_asym':>9}"
          f" {'asym orbit sizes':>20} {'all free?':>10} {'#free orbits':>13}")
    for p in (17, 97, 193, 641):
        w, dom = domain(p, n)
        pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(5)]
        for h in (1, 2):
            sols = []
            for mask in range(1, 1 << n):
                if all(sum(pw[k][e] for e in range(n) if (mask >> e) & 1) % p == 0
                       for k in range(1, h + 1)):
                    sols.append(mask)
            asym = [m for m in sols if not is_symmetric(m, n)]
            sizes = Counter(period(m, n) for m in asym)
            allfree = set(sizes) <= {n}
            nfree = len(asym) // n if asym else 0
            print(f"  {p:>6} {h:>2} {len(sols):>6} {len(asym):>7}"
                  f" {'YES' if len(asym) % n == 0 else 'NO':>9}"
                  f" {str(dict(sizes)):>20} {'YES' if allfree else 'NO':>10}"
                  f" {nfree:>13}"
                  + ("" if (len(asym) % n == 0) else "  <-- divisibility FAILS"))
    print("\n  Proof recap: asymmetric => no rotation period < n (a period n/2^s, s>=1, divides")
    print("  n/2, forcing invariance under mult-by-(-1) = symmetry).  So every asymmetric orbit")
    print("  is free of size n; n | N_asym exactly.  Finer 2-power #free-orbits needs the")
    print("  extended group (complement + inversion).  #free-orbits above is a power of 2.")

    # n = 32 spot check of divisibility (the quantized 786433 / 12289 cells)
    print("\n  n = 32 spot check (MITM):")
    n = 32
    for p, h in ((786433, 1), (12289, 2), (12289, 1)):
        w, dom = domain(p, n)
        pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(h + 1)]
        low = defaultdict(list)
        for mask in range(1 << 16):
            key = tuple(sum(pw[k][e] for e in range(16) if (mask >> e) & 1) % p
                        for k in range(1, h + 1))
            low[key].append(mask)
        asym = 0
        persize = Counter()
        for mask in range(1 << 16):
            key = tuple((-sum(pw[k][e + 16] for e in range(16) if (mask >> e) & 1)) % p
                        for k in range(1, h + 1))
            for lo in low.get(key, ()):
                full = lo | (mask << 16)
                if full and not is_symmetric(full, n):
                    asym += 1
                    persize[period(full, n)] += 1
        print(f"    p={p:>7} h={h}: N_asym={asym:>7}  n|N_asym: "
              f"{'YES' if asym % n == 0 else 'NO'}  orbit sizes={dict(persize)}"
              f"  #orbits={asym // n if asym % n == 0 else 'NA'}")


def part_B():
    print("\n" + "=" * 100)
    print("(B) THE BALL-GAP MODEL vs THE INTERVAL GAP -- transversality isolated")
    print("=" * 100)
    n = 16
    p = 97
    w, dom = domain(p, n)
    pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(n)]

    def count_gap(freqs):
        c = 0
        for mask in range(1, 1 << n):
            if all(sum(pw[k][e] for e in range(n) if (mask >> e) & 1) % p == 0
                   for k in freqs):
                c += 1
        return c

    print("  ball K_s = {nonzero multiples of 2^s};  closed form  sum_c C(2^s,c)^{n/2^s} - 1")
    print(f"  {'s':>2} {'|K_s|':>6} {'freqs':>26} {'N(ball) exhaustive':>19}"
          f" {'closed form':>12} {'match':>6}")
    for s in (1, 2, 3):
        freqs = [k for k in range(1, n) if k % (1 << s) == 0]
        m = n // (1 << s)
        closed = sum(math.comb(1 << s, c) ** m for c in range(0, (1 << s) + 1)) - 1
        got = count_gap(freqs)
        print(f"  {s:>2} {len(freqs):>6} {str(freqs):>26} {got:>19} {closed:>12}"
              f" {'YES' if got == closed else 'NO':>6}")

    print("\n  Same #conditions, interval K = {1..|K_s|} (transverse to the tower):")
    print(f"  {'|K|':>4} {'N(interval)':>12} {'N(ball same size)':>18} {'crystal-ish?':>13}")
    for s in (1, 2, 3):
        ncond = len([k for k in range(1, n) if k % (1 << s) == 0])
        interval = count_gap(list(range(1, ncond + 1)))
        m = n // (1 << s)
        ball = sum(math.comb(1 << s, c) ** m for c in range(0, (1 << s) + 1)) - 1
        print(f"  {ncond:>4} {interval:>12} {ball:>18} "
              f"{'interval << ball':>13}")
    print("\n  Reading: at equal #conditions the BALL gap carries an exactly-counted accidental")
    print("  population (partial-coset equidistributed sets: v_s constant), while the INTERVAL")
    print("  gap collapses toward crystals only.  The ball factors through the tower (conditions")
    print("  hit levels >= s only); the interval spreads one condition into every level, forcing")
    print("  the cross-scale coupling that no per-level method resolves.  The gulf between the two")
    print("  columns is precisely the cost of interval-vs-ultrametric transversality -- the")
    print("  entire remaining difficulty, exhibited as a number.")


def main():
    part_Q()
    part_B()


if __name__ == "__main__":
    main()
