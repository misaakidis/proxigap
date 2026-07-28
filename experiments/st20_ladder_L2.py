"""Rung L = 2 of the ST20 ladder: is RS on mu_n (delta, 2)-list-decodable?

[ST20] generalized Singleton: an (delta, L)-list-decodable code has
delta <= L/(L+1) * (n-k+1)/n.  Generic RS codes attain it (BGM).  Rung L = 2
sits STRICTLY ABOVE the Johnson radius 1 - sqrt((k-1)/n) at high rate, so a
grid point in (Johnson, ST20_2] is a test the Johnson bound cannot decide.

max_f |Lambda| is computed exactly, by syndrome bucketing -- Coset.listSize_add_mem
says the list depends only on the coset, so we enumerate low-weight words and
bucket them by syndrome, never touching q^n.

Parameter choice.  The gap (ST20_2 above Johnson) needs HIGH rate, which makes
q^k huge -- but syndrome bucketing costs q^{n-k}, which high rate makes SMALL.
That is why these are rho = 3/4 rather than 1/2.

VERDICT OF THE RUN, AND WHY IT IS NOT A VERDICT ON THE RUNG.

The rung "fails" at every feasible parameter set -- but so would a random code,
because at these field sizes the AVERAGE list is already ~28.  The ST20/BGM
ladder is a statement about codes whose average list is << 1; the list being 2
rather than 28 is a large-field phenomenon.  Testing it needs

        avg = C(n,j) q^j / q^{n-k} << 1,    i.e.   C(n,j) << q^{n-k-j},

and at n = 16, k = 12, j = 3 that reads 560 << q, so q >= 577 -- whereupon
syndrome bucketing costs q^{n-k} = 577^4 = 1.1e11 buckets.  The two requirements
are in direct opposition, so **the L = 2 rung is not decidable by this brute
force at any feasible parameters**.  What the run does establish is recorded
below; the rung itself stays open.

The n = 8, k = 6 rows are a CROSS-CHECK rather than a test: there n - k = 2, so
L/(L+1)*delta_min equals the capacity radius exactly, and the measured list is
C(8,6) = 28 on the nose -- which is PerCode.capacity_admissible_iff.
"""
import numpy as np
from itertools import combinations
from fractions import Fraction as Fr
from math import comb

def find_gen(q, n):
    assert (q - 1) % n == 0
    for a in range(2, q):
        g = pow(a, (q - 1) // n, q)
        if pow(g, n, q) == 1 and all(pow(g, n // p, q) != 1
                                     for p in (2, 3, 5, 7, 11, 13) if n % p == 0):
            return g
    raise RuntimeError

def coset_max(q, n, k, jmax):
    g = find_gen(q, n); ginv = pow(g, q - 2, q)
    H = np.array([[pow(ginv, (i * j) % n, q) for i in range(n)]
                  for j in range(k, n)], dtype=np.int64)
    s = n - k
    powq = np.array([q ** t for t in range(s)], dtype=np.int64)
    counts = np.zeros((jmax + 1, q ** s), dtype=np.int64)
    counts[0][0] = 1
    for w in range(1, jmax + 1):
        for supp in combinations(range(n), w):
            vals = np.array(np.meshgrid(*[np.arange(1, q)] * w, indexing="ij"),
                            dtype=np.int64).reshape(w, -1)
            idx = ((H[:, list(supp)] @ vals).T % q * powq).sum(axis=1)
            np.add.at(counts[w], idx, 1)
    return [int(c.max()) for c in np.cumsum(counts, axis=0)]

def johnson_j(n, k):
    """least j with j/n strictly ABOVE the Johnson radius, i.e. (1-j/n)^2 <= (k-1)/n."""
    j = 0
    while (1 - Fr(j, n)) ** 2 > Fr(k - 1, n):
        j += 1
    return j

print("rung L = 2 of the ST20 ladder, exact max over all received words\n")
print(f"{'q':>4} {'n':>4} {'k':>4} {'Johnson':>8} {'ST20_2':>7} "
      f"{'j':>3} {'delta':>7} {'max|L|':>7} {'avg|L|':>8} {'max/avg':>8}  note")
for (q, n, k) in [(17, 8, 6), (41, 8, 6), (97, 8, 6), (17, 16, 12)]:
    J = 1 - float(Fr(k - 1, n)) ** 0.5
    st20 = float(Fr(2, 3) * Fr(n - k + 1, n))
    jlo = johnson_j(n, k)                       # first grid point past Johnson
    js = [j for j in range(jlo, n + 1) if Fr(j, n) <= Fr(2, 3) * Fr(n - k + 1, n)]
    if not js:
        print(f"{q:>4} {n:>4} {k:>4} {float(k)/n:>6.3f} {J:>9.4f} {st20:>8.4f}"
              f"   -- no grid point in (Johnson, ST20_2]")
        continue
    j = max(js)
    mx = coset_max(q, n, k, j)[j]
    V = sum(comb(n, i) * (q - 1) ** i for i in range(j + 1))
    avg = V / q ** (n - k)
    note = ("at capacity: cross-check, = C(n,k)" if n - k == 2
            else "avg >> 1: field too small to test the rung")
    print(f"{q:>4} {n:>4} {k:>4} {J:>8.4f} {st20:>7.4f} "
          f"{j:>3} {float(Fr(j,n)):>7.4f} {mx:>7} {avg:>8.2f} {mx/avg:>8.2f}  {note}")
