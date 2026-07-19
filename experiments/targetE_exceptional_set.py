"""Idea 3: is the exceptional-prime set actually SPARSE enough to certify?

The proposed endgame: an explicitly enumerable exceptional set (primes dividing a
listed poly-size family of resonance invariants), with delta* computed by census
ON the exceptions and an asymptotic theorem OFF them.  That architecture needs the
exceptional set to be thin -- if a constant fraction of primes in the prize window
are exceptional, "finite certification on the list" is not finite in any useful
sense.

Two candidate definitions of "exceptional", which differ enormously:

  (a) excess > 0                 -- ANY collision beyond characteristic zero.
  (b) excess > k * N_3           -- excess exceeds the typical (annealed) scale
                                    N_3 = s^6/p^2 by a factor k.

(a) is the naive reading and is measured here to be a CONSTANT FRACTION -- so the
architecture cannot use it.  (b) is the reading the architecture needs, since the
theorem only requires excess = o(s^3) and the typical excess ~ N_3 ~ s^2 is
already fine.  This measures the tail fraction for k = 1, 3, 10, 30 to see whether
(b) is sparse and how fast it thins.
"""

from experiments.targetE_growth import excess_and_types, primes_window


def profile(s, lo=0.5, hi=2.0, cap=40):
    ps = primes_window(s, lo, hi)[:cap]
    rows = []
    for p in ps:
        e, _ = excess_and_types(p, s)
        rows.append((p, e, s ** 6 / p ** 2))
    return rows


if __name__ == "__main__":
    ks = [0, 1, 3, 10, 30]
    print("fraction of primes in the prize window that are EXCEPTIONAL")
    print("  (a) excess > 0   vs   (b) excess > k * N_3")
    print(f"{'s':>5}{'#p':>5}" + "".join(f"{'k=' + str(k):>9}" for k in ks)
          + f"{'max/N_3':>10}")
    for s in [16, 24, 32, 40, 48, 56, 64]:
        rows = profile(s)
        n = len(rows)
        if not n:
            continue
        cells = []
        for k in ks:
            frac = sum(1 for _, e, N in rows if e > k * N) / n
            cells.append(f"{frac:>9.2f}")
        mx = max((e / N) for _, e, N in rows)
        print(f"{s:>5}{n:>5}" + "".join(cells) + f"{mx:>10.1f}", flush=True)

    print("\n  k=0 column is definition (a): 'any excess at all'.")
    print("  Sparsity for the architecture must come from a k>0 column.")
