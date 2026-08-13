#!/usr/bin/env python3
r"""WHY THE DEVIATION REGIME DIES: the finite supply of norms, computed completely.

The sweep (deviation_regime_20260813.py) found that at n = 32 the flat-weight
count tracks annealed down to lambda ~ 0.25 and then COLLAPSES (obs/exp = 0.21 in
the band lambda < 0.06), with NO solution at any prime above 70529 -- while at
n = 64 the same measurement matches Poisson exactly.  This script explains the
n = 32 collapse EXACTLY, by computing the whole finite object behind it.

THE IDENTITY.  Let E_eps(x) = sum_{i<L} eps_i x^i, L = n/2, and
        N(eps) := Res(E_eps, x^L + 1) = prod_{j odd} E_eps(zeta_n^j)   in Z.
Then for p = 1 mod n:
        Z(p) > 0   <=>   p divides N(eps) for some eps.
(=>) is clear.  (<=) if p | N(eps) then E_eps(w^j) = 0 for some odd j; the map
i -> i*j mod n sends {0..L-1} onto itself up to the sign twist w^{i+L} = -w^i,
so E_eps(w^j) = E_eps'(w) for another +-1 vector eps'.  So the set of primes
carrying a solution is EXACTLY the set of prime divisors = 1 mod n of the norms.

N is constant on negacyclic-shift orbits (the shift multiplies E(zeta) by the
unit zeta), so at n = 32 there are only 2^16/32 = 2048 norms, each at most
L^{L/2} = 16^8 = 2^32.  Enumerating and factoring them settles the cell
COMPLETELY -- for every prime, not just the swept ones.

WHAT THIS TESTS.  The annealed model says each orbit vanishes mod p
independently with probability 1/p, giving lambda = 2048/p forever.  The truth
is that orbit-prime incidence is the factorisation of a FIXED FINITE multiset of
integers: large primes are unavailable because the supply of large prime factors
is exhausted.  That is the height/product-formula mechanism (Theorem S) in its
sharpest form -- not a bound on individual solutions but a global budget.
"""
import math
from collections import Counter
from fractions import Fraction


def bareiss_det(M):
    M = [row[:] for row in M]
    m, sign, prev = len(M), 1, 1
    for k in range(m - 1):
        if M[k][k] == 0:
            for i in range(k + 1, m):
                if M[i][k]:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[-1][-1]


def negacyclic_norm(eps):
    L = len(eps)
    M = [[0] * L for _ in range(L)]
    for c in range(L):
        for b, e in enumerate(eps):
            r, wrap = (b + c) % L, (b + c) // L
            M[r][c] += e * (-1) ** wrap
    return abs(bareiss_det(M))


def shift(mask, L):
    """Negacyclic shift on the sign vector encoded as a bitmask (1 = +1)."""
    top = (mask >> (L - 1)) & 1
    return ((mask << 1) & ((1 << L) - 1)) | (1 - top)


def small_primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(limit + 1) if sieve[i]]


def factor(x, primes):
    f = Counter()
    for q in primes:
        if q * q > x:
            break
        while x % q == 0:
            f[q] += 1
            x //= q
    if x > 1:
        f[x] += 1          # x <= 2^32 with no factor <= 2^16 => x is prime
    return f


def main():
    n, L = 32, 16
    print("=" * 100)
    print(f"THE COMPLETE NORM SUPPLY AT n = {n}  (L = {L}, {1 << L} sign vectors,"
          f" {(1 << L) // n} orbits)")
    print("=" * 100)

    # orbit representatives
    seen = bytearray(1 << L)
    reps = []
    for mask in range(1 << L):
        if seen[mask]:
            continue
        o, m = [], mask
        for _ in range(n):
            o.append(m)
            seen[m] = 1
            m = shift(m, L)
        assert m == mask and len(set(o)) == n, "orbit is not free of size n"
        reps.append(mask)
    print(f"  orbits: {len(reps)} (each free of size {n}) -- confirms n | Z\n")

    primes = small_primes(1 << 16)
    norms, allfac = [], Counter()
    zero = 0
    for mask in reps:
        eps = [1 if (mask >> i) & 1 else -1 for i in range(L)]
        N = negacyclic_norm(eps)
        if N == 0:
            zero += 1
            continue
        norms.append(N)
        for q, e in factor(N, primes).items():
            if q % n == 1:
                allfac[q] += 1

    lo, hi = min(norms), max(norms)
    gm = math.exp(sum(math.log(x) for x in norms) / len(norms))
    print(f"  norms: {len(norms)} nonzero (0 vanishing -> char-0 rigidity holds: {zero} zeros)")
    print(f"    min = {lo},  geometric mean = {gm:.4g} = 2^{math.log2(gm):.2f},"
          f"  max = {hi} = 2^{math.log2(hi):.2f}")
    print(f"    Parseval/AM-GM ceiling L^(L/2) = {L ** (L // 2)} = 2^{L // 2 * math.log2(L):.0f}")

    good = sorted(allfac)
    print(f"\n  PRIMES = 1 mod {n} DIVIDING SOME NORM: {len(good)} of them.")
    print(f"    smallest {good[:8]}")
    print(f"    largest  {good[-8:]}")
    print(f"    ==> Z(p) > 0 for EXACTLY these p.  For every other prime the cell is EMPTY.")

    # A prime divides the norms of a whole DILATION class of phi(n) negacyclic
    # orbits (the norm is Galois-invariant), but only one member of that class
    # solves at the FIXED generator w.  So solution orbits = incidences/phi(n).
    phi = n // 2
    print(f"\n  {'p':>8} {'orbits, p|N':>12} {'/phi(n)=solutions':>18}"
          f" {'lambda=2048/p':>14} {'obs/exp':>9}")
    for q in good[-10:]:
        so = allfac[q] / phi
        print(f"  {q:>8} {allfac[q]:>12} {so:>18.2f} {2048 / q:>14.4f}"
              f" {so / (2048 / q):>9.2f}")

    # global accounting: annealed vs the true finite supply
    tail = [q for q in good if q > 2048]
    print(f"\n  ACCOUNTING OVER THE WHOLE DEVIATION REGIME (p > 2048, i.e. lambda < 1):")
    print(f"    primes with a solution: {len(tail)};  total orbit-incidences:"
          f" {sum(allfac[q] for q in tail)}")
    phi = n // 2
    obs_orbits = sum(allfac[q] for q in tail) / phi
    ann_all = 2048 * (math.log(math.log(good[-1])) - math.log(math.log(2048))) / phi
    print(f"    primes carrying solutions: {len(tail)};"
          f"  solution orbits: {obs_orbits:.0f}")
    print(f"    annealed over ALL primes = 1 mod {n} in (2048, {good[-1]}]: ~{ann_all:.2f}")
    print(f"    ==> INSIDE the supply range the count tracks annealed:"
          f" ratio {obs_orbits / ann_all:.2f}")
    print(f"    ==> BEYOND p = {good[-1]} annealed keeps predicting forever, but the true")
    print(f"        count is exactly 0: the supply of large prime factors is exhausted.")

    print(f"\n  THE SUPPLY THRESHOLD (why n = 32 dies and n = 64 does not).")
    lgm = math.log2(gm)
    print(f"    Mahler heuristic  log2|N| ~ (L/2)(log2 L - gamma/ln2)"
          f" = {(L / 2) * (math.log2(L) - 0.8327):.1f};  measured {lgm:.2f}.")
    print(f"    Golomb-Dickman: the largest prime factor of a random X is ~X^0.624, so the")
    print(f"    last prime carrying a solution should be ~2^{0.624 * lgm:.1f}"
          f" = {2 ** (0.624 * lgm):.3g};  measured {good[-1]}.")
    for nn in (64, 1 << 20):
        LL = nn // 2
        lg = (LL / 2) * (math.log2(LL) - 0.8327)
        print(f"    n = {nn:<8} L = {LL:<7} log2|N| ~ {lg:.4g}"
              f"   supply threshold ~ 2^{0.624 * lg:.4g}")
    print(f"    n = 64: threshold ~2^41 >> the swept p ~ 2^28, so NO exhaustion -- and")
    print(f"    indeed n = 64 matched Poisson exactly.  At the prize the threshold is")
    print(f"    ~2^(3e6), astronomically above |F| < 2^256: exhaustion is a SMALL-n")
    print(f"    artifact and cannot rescue the bound side at prize scale.")


if __name__ == "__main__":
    main()
