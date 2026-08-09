#!/usr/bin/env python3
"""DISPROOF PROBE: does the multiplicative (non-class) exceedance survive q >= 2,
characteristic-free?

The L2 census found: at q = 1 an exact char-free family Lambda = C(n,j)/n (the
product condition, same count at p = 17 and 97) BEATS the class construction;
at q = 2 it measured exceedances (11 vs class 4; 5 vs 4) but ONLY AT p = 17,
where sporadics are abundant.  The disproof-side fork:

  - if max_w Lambda(w,j) at q = 2 cells is CONSTANT across p (char-free), a
    non-class mechanism survives extra conditions and extrapolation threatens
    the prize (which needs only 28.4x over the class family);
  - if it DECAYS to the class value as p grows, the q >= 2 excess was small-p
    sporadics, the q = 1 magic is isolated, and the disproof path narrows back
    to sporadics.

Method: exact max over all received words = max over syndrome buckets of the
count of error patterns with weight <= j (dict-based; feasible at n = 8).
Cells: n = 8, k = 4 (rho = 1/2), j = 2 -> q = 2;  and the q = 1 control
n = 8, k = 5, j = 2 (multiplicative law predicts ~C(8,2)/8 = 3.5).
Primes p = 1 mod 8, from 17 to 761.
"""

import itertools
from collections import Counter
from math import comb


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def order_elem(p, order):
    for g in range(2, 300):
        x = pow(g, (p - 1) // order, p)
        # exact order check
        o, y = 1, x
        while y != 1:
            y = y * x % p
            o += 1
        if o == order:
            return x
    raise RuntimeError


def max_list(n, p, k, j):
    """Exact max over received words of the list size at radius j."""
    x = order_elem(p, n)
    dom = [pow(x, i, p) for i in range(n)]
    nk = n - k
    # syndrome rows: dom^1 .. dom^{nk}  (parity check for RS on mu_n)
    H = [[pow(d, r, p) for d in dom] for r in range(1, nk + 1)]
    buckets = Counter()
    # weight 0
    buckets[tuple([0] * nk)] += 1
    for wt in range(1, j + 1):
        for supp in itertools.combinations(range(n), wt):
            cols = [[H[r][i] for r in range(nk)] for i in supp]
            for vals in itertools.product(range(1, p), repeat=wt):
                s = tuple(sum(v * c[r] for v, c in zip(vals, cols)) % p
                          for r in range(nk))
                buckets[s] += 1
    return max(buckets.values())


def cell(n, k, j, primes, label):
    q = n - k - j
    D = 1
    while D <= q:
        D *= 2
    B = n // D
    A = n - j
    t = A // D
    pure = comb(B, t) if A % D == 0 else 0
    imp = comb(B - 1, t) if B - 1 >= t else 0
    mult_pred = comb(n, j) / n
    print(f"--- {label}: n={n} k={k} j={j}  q={q} D={D} B={B} A={A} "
          f"class pure={pure} impure={imp}  mult-law C(n,j)/n={mult_pred:.1f}")
    print(f"  {'p':>6} {'max':>5} {'annealed E':>11} {'max/class':>10}")
    res = []
    for p in primes:
        mx = max_list(n, p, k, j)
        # annealed: words of weight <= j / p^{n-k}
        tot = sum(comb(n, i) * (p - 1) ** i for i in range(j + 1))
        E = tot / p ** (n - k)
        cl = max(pure, imp, 1)
        print(f"  {p:>6} {mx:>5} {E:>11.3f} {mx/cl:>10.2f}", flush=True)
        res.append((p, mx))
    return res


if __name__ == "__main__":
    primes = [p for p in range(17, 460) if p % 8 == 1 and is_prime(p)]
    print(f"primes = 1 mod 8 up to 800: {primes}\n")
    print("=" * 70)
    print("CONTROL: q = 1 (the census's multiplicative family should replicate)")
    print("=" * 70)
    r1 = cell(8, 5, 2, primes, "q=1 control")
    print()
    print("=" * 70)
    print("THE PROBE: q = 2 — does non-class exceedance survive, char-free?")
    print("=" * 70)
    r2 = cell(8, 4, 2, primes, "q=2 probe")
    print()
    print("=" * 70)
    print("DEEPER: q = 3 at j = 1 is inside unique decoding; instead q = 2")
    print("with j = 3 at k = 3 (rho = 3/8) — heavier, fewer primes")
    print("=" * 70)
    r3 = cell(8, 3, 3, [17, 41, 73, 89], "q=2, j=3")
    print()
    print("VERDICT KEY: constant max across p = characteristic-free mechanism;")
    print("decaying to the class value = small-p sporadics, prize-side relief.")
