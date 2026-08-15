#!/usr/bin/env python3
"""ROUND 87 -- the max-class recursion: R85's theorem is the base case of a
q-level recursion, and it reproduces R83 section 4's whole ladder.

SETUP.  For S subset mu_n with |S| = s, the band data is (p_1,...,p_q),
p_r(S) = sum_{a in S} a^r.  R80's E10/E11 split it by parity:

    r ODD  : p_r(S) = sum_{i < n/2} d_i zeta^{r i},   d_i = 1_S(i) - 1_S(i+n/2)
    r EVEN : p_{2r'}(S) = sum_{i < n/2} m_i (zeta^2)^{r' i}, m_i = 1_S(i) + 1_S(i+n/2)

so the ODD conditions see only the ternary vector d (R85), and the EVEN ones are
the band conditions of the FOLDED multiset m.  On the crystal branch d = 0 we have
m_i in {0,2}, i.e. m = 2 * 1_T for a subset T of mu_{n/2} with |T| = s/2, and the
remaining q-1 conditions on S become the q-1 conditions on T.  Hence

  THEOREM 87.1 (the recursion).  If at each level the lattice
  L_p = {d : sum d_i zeta^i = 0 mod p} has no nonzero ternary vector, then

      M(n,s,q) := max_lambda #{S : |S|=s, p_r(S)=lambda_r, r=1..q}
                = M(n/2, s/2, q-1)      whenever s is even,

  bottoming at M(n,s,0) = C(n,s).  So when 2^q | s,

      ** M(n,s,q) = C(n/2^q, s/2^q) -- the mu_{2^q} CRYSTAL. **

  R85's Theorem 85.1 is exactly the case q = 1.

This script measures M(n,s,q) exactly, by enumeration, and compares.
"""
import itertools
from math import comb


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


def max_class(n, s, q, p):
    """exact max_lambda over all (p_1..p_q) targets."""
    z = nth_root(p, n)
    pw = [[pow(z, (r + 1) * i, p) for i in range(n)] for r in range(q)]
    counts = {}
    for S in itertools.combinations(range(n), s):
        key = tuple(sum(pw[r][i] for i in S) % p for r in range(q))
        counts[key] = counts.get(key, 0) + 1
    best = max(counts.values())
    arg = max(counts, key=counts.get)
    return best, arg, len(counts)


def d0(q):
    """least power of two EXCEEDING q -- R66/R82's ground state.  A union of
    mu_d cosets has p_r = 0 unless d | r, so it kills r = 1..q iff d > q."""
    d = 1
    while d <= q:
        d *= 2
    return d


def predicted(n, s, q):
    """the crystal prediction C(n/d0, s/d0); None when d0 does not divide s
    (that is exactly R66's ROUNDING GAP)."""
    d = d0(q)
    if n % d or s % d:
        return None, d
    return comb(n // d, s // d), d


def main():
    print("=" * 100)
    print("ROUND 87 -- M(n,s,q) = max_lambda #{S : |S|=s, p_1..p_q pinned}")
    print("=" * 100)
    for n, p in ((8, 65537), (16, 65537), (16, 257)):
        print(f"\n  ---- n={n}, p={p} "
              f"(ternary first moment 3^{n//2}/p = {3.0**(n//2)/p:.3g}) ----")
        print(f"  {'s':>3} {'q':>3} {'C(n,s)':>9} {'measured M':>11} "
              f"{'crystal C(n/d0,s/d0)':>23} {'argmax=0?':>10} {'verdict':>22}")
        for s in range(2, n):
            for q in (1, 2, 3):
                if comb(n, s) > 400000 or 2 ** q > n:
                    continue
                m, arg, ncls = max_class(n, s, q, p)
                pred, failat = predicted(n, s, q)
                at0 = all(a == 0 for a in arg)
                if pred is not None:
                    v = "CRYSTAL exactly" if m == pred else f"DIFFERS ({m} vs {pred})"
                    ps = f"{pred:,} (d0={failat})"
                else:
                    v = f"ROUNDING GAP (d0={failat} nmid s)"
                    ps = "-"
                print(f"  {s:>3} {q:>3} {comb(n,s):>9,} {m:>11,} {ps:>23} "
                      f"{str(at0):>10} {v:>22}")


if __name__ == "__main__":
    main()
