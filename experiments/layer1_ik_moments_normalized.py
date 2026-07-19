"""Is the (2,3) "G_geom ⊊ SL₃" reading a NORMALIZATION artifact?

`notes/layer1_ik_sheaf_invariants.md` reads the moment table as evidence that big
monodromy fails off `i = 1`:

    (2,3): rank is 3, but m₆ = 4.98 / 4.79 -- the SU(2) value, BELOW the SU(3)
    value 6, and DECREASING in p.

But that row also has `m₂ = 0.934 / 0.954`, while `(1,3)` -- the row read as
SL₃ -- has `m₂ ≈ 0.999`.  The two are not comparable at face value: if the
measured trace is a scaled copy of the true one, every moment is depressed.

THE TEST THAT DOES NOT ASSUME THE ANSWER.  `E|K|⁴/(E|K|²)² = 2` for *every*
`SU(r)`, `r ≥ 2` -- it is rank-independent.  So it tests the normalization
without knowing the rank.  Raw `m₄ = 1.76` at (2,3) fails it; `m₄/m₂² = 2.02`
passes.  That is the evidence that the ratios, not the raw moments, are the
quantity to read.

Targets (equidistributed SU(r)):

    m₄/m₂² = 2      all r ≥ 2
    m₆/m₂³ = 5      r = 2        6     r ≥ 3
    m₈/m₂⁴ = 14     r = 2        23    r = 3        24    r ≥ 4

DISCIPLINE.  Chunked over `t` so memory is O(chunk·p) not O(p²) -- the original
`p×p` matrix is 4 GB by p ≈ 16000, and this box OOMs at 15 GB.  Bootstrap CIs on
the ratios, because the whole question is whether a gap of 5 vs 6 is real.  Both
"all t" and "t ≠ 0" reported, since including t = 0 is an O(1/p) contamination
that costs one line to rule out.
"""

import numpy as np


def proot(p):
    def pf(n):
        f, d = set(), 2
        while d * d <= n:
            while n % d == 0:
                f.add(d)
                n //= d
            d += 1
        if n > 1:
            f.add(n)
        return f
    return next(g for g in range(2, p)
                if all(pow(g, (p - 1) // q, p) != 1 for q in pf(p - 1)))


def traces(p, d, j, i, k, chunk=256):
    """|K(t)| for every t, computed in chunks of t."""
    g = proot(p)
    log = np.zeros(p, dtype=np.int64)
    x = 1
    for e in range(p - 1):
        log[x] = e
        x = x * g % p
    a = np.arange(1, p)
    rho = np.exp(2j * np.pi * ((j * log[a]) % d) / d)
    ai = np.array([pow(int(v), i, p) for v in a], dtype=np.int64)
    ak = np.array([pow(int(v), k, p) for v in a], dtype=np.int64)
    w = rho * np.exp(2j * np.pi * ai / p)          # weight, independent of t
    out = np.empty(p)
    for lo in range(0, p, chunk):
        hi = min(lo + chunk, p)
        ph = np.exp(2j * np.pi * np.outer(ak, np.arange(lo, hi)) / p)
        out[lo:hi] = np.abs(w @ ph)
    return out / np.sqrt(p)


def ratios(K):
    m = [np.mean(K ** (2 * r)) for r in (1, 2, 3, 4)]
    return m, (m[1] / m[0] ** 2, m[2] / m[0] ** 3, m[3] / m[0] ** 4)


def boot(K, reps=400, seed=0):
    """Bootstrap CI for the three scale-invariant ratios."""
    rng = np.random.default_rng(seed)
    n = len(K)
    acc = []
    for _ in range(reps):
        s = K[rng.integers(0, n, n)]
        acc.append(ratios(s)[1])
    acc = np.array(acc)
    return np.percentile(acc, 2.5, axis=0), np.percentile(acc, 97.5, axis=0)


if __name__ == "__main__" and __import__("sys").argv[-1] != "rank":
    CASES = [
        ("(1,2) CALIB SU(2)", 1, 2, [1009, 2017, 4093, 8089]),
        ("(1,3) CALIB SU(3)", 1, 3, [1009, 2017, 4093, 8089]),
        ("(2,3) THE QUESTION", 2, 3, [1009, 2017, 4093, 8089, 12277]),
        ("(3,4)", 3, 4, [1009, 2017, 4093]),
    ]
    print("targets:  m4/m2^2 = 2 (any r)   m6/m2^3 = 5 [r=2] / 6 [r>=3]"
          "   m8/m2^4 = 14 [r=2] / 23 [r=3] / 24 [r>=4]\n")
    for name, i, k, primes in CASES:
        print(f"=== {name} ===")
        print(f"{'p':>7}{'m2':>8}{'m4':>7}{'m6':>7}{'m8':>8}   ||"
              f"{'m4/m2^2':>9}{'m6/m2^3':>9}{'m8/m2^4':>9}   95% CI on m6/m2^3")
        for p in primes:
            if (p - 1) % 4:
                continue
            K = traces(p, 4, 1, i, k)
            m, r = ratios(K)
            lo, hi = boot(K)
            print(f"{p:>7}{m[0]:>8.3f}{m[1]:>7.3f}{m[2]:>7.3f}{m[3]:>8.2f}   ||"
                  f"{r[0]:>9.3f}{r[1]:>9.3f}{r[2]:>9.2f}   "
                  f"[{lo[1]:.2f}, {hi[1]:.2f}]", flush=True)
            Kz = K[1:]
            _, rz = ratios(Kz)
            if abs(rz[1] - r[1]) > 0.01:
                print(f"{'  (t≠0)':>7}{'':>23}   ||{rz[0]:>9.3f}{rz[1]:>9.3f}{rz[2]:>9.2f}")
        print()


# ---------------------------------------------------------------------------
# Rank at k >= 4 -- the ledger's remaining open item in this table.
#
# `rank = k` is derived for i < k and confirmed only at k = 2,3; the note's
# (1,4) row is flagged "inconsistent" from two primes (m8 = 27.6 / 21.1).
# m8 separates rank 3 (22.9) from rank >=4 (24.0) by only 4%.  m10 separates
# them by 17% -- 102.1 vs 119.6 -- so it is the statistic to use.  Targets from
# Haar simulation, not from the note.
# ---------------------------------------------------------------------------

def ratios10(K):
    m = [np.mean(K ** (2 * r)) for r in (1, 2, 3, 4, 5)]
    return m, (m[1] / m[0] ** 2, m[2] / m[0] ** 3, m[3] / m[0] ** 4, m[4] / m[0] ** 5)


def boot10(K, reps=300, seed=0):
    rng = np.random.default_rng(seed)
    n = len(K)
    acc = [ratios10(K[rng.integers(0, n, n)])[1] for _ in range(reps)]
    acc = np.array(acc)
    return np.percentile(acc, 2.5, axis=0), np.percentile(acc, 97.5, axis=0)


def isprime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def rank_run():
    print("\nRANK at k >= 4.  targets (Haar):  m8/m2^4 = 22.9 [r=3] / 24.0 [r>=4]")
    print("                                 m10/m2^5 = 102.1 [r=3] / 119.6 [r>=4]\n")
    PRIMES = [p for p in (1009, 2017, 4093, 8089, 12277, 16381) if isprime(p) and p % 4 == 1]
    for (i, k, tag) in [(1, 2, "rank 2 CALIB"), (1, 3, "rank 3 CALIB"),
                        (1, 4, "rank 4?  THE OPEN ITEM"), (1, 5, "rank 5?")]:
        print(f"=== (i,k) = ({i},{k})   {tag} ===")
        print(f"{'p':>7}{'m2':>8}{'m8/m2^4':>10}{'m10/m2^5':>11}   95% CI on m10/m2^5")
        for p in PRIMES:
            K = traces(p, 4, 1, i, k)
            m, r = ratios10(K)
            lo, hi = boot10(K)
            print(f"{p:>7}{m[0]:>8.3f}{r[2]:>10.2f}{r[3]:>11.1f}   [{lo[3]:.0f}, {hi[3]:.0f}]",
                  flush=True)
        print()


if __name__ == "__main__" and __import__("sys").argv[-1] == "rank":
    rank_run()
