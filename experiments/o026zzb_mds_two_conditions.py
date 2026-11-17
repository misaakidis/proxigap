"""Higher-order MDS on mu_32: one and two conditions at the chance rate (scroll note, section 29).

k = 4; five pairwise disjoint 3-subsets of the domain span five hyperplanes; a common point is the two conditions
det(r1 r2 r3 r4) = det(r1 r2 r3 r5) = 0 on the locator coefficient rows.  3000000 samples; structural cases (zero
modulo two primes near 32000) removed.  Chance: 1/p for one condition, 2/p^2 for both (1/p^2 for two independent
conditions plus 1/p^2 for rank(r1 r2 r3) <= 2).
Claims asserted:
  [T] one condition: 0.99 to 1.02 of 1/p on mu_32 and on 32 random points, p = 97, 193, 257;
  [T] both conditions: 629 samples at p = 97 on mu_32 (1.97 of 1/p^2), 161 at p = 193 (2.00), 88 at p = 257 (1.94);
      random points 629, 148, 60.
Runtime: about 2 minutes.
"""
import numpy as np, sys
N = 32; n = 3_000_000; rng = np.random.default_rng(1)
T = np.argsort(rng.random((n, N)), axis=1)[:, :15].reshape(n, 5, 3)   # five pairwise disjoint 3-subsets
def root(p):
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); return pow(g, (p - 1) // N, p)
def conds(X, p):
    x = np.array(X, dtype=np.int64)[T]; a, b, c = x[..., 0], x[..., 1], x[..., 2]
    R = np.stack([np.ones_like(a), (a + b + c) % p, (a * b + a * c % p + b * c) % p, a * b % p * c % p], axis=-1)   # n x 5 x 4
    def det3(m): return (m[:, 0, 0] * ((m[:, 1, 1] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 1]) % p) - m[:, 0, 1] * ((m[:, 1, 0] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 0]) % p) + m[:, 0, 2] * ((m[:, 1, 0] * m[:, 2, 1] - m[:, 1, 1] * m[:, 2, 0]) % p)) % p
    cof = [(-1) ** j * det3(np.delete(R[:, :3, :], j, axis=2)) % p for j in range(4)]       # normal vector of rows 1..3
    d4 = sum(cof[j] * R[:, 3, j] for j in range(4)) % p; d5 = sum(cof[j] * R[:, 4, j] for j in range(4)) % p
    return d4 == 0, d5 == 0
P0 = [q for q in range(32003, 20000, -2) if q % N == 1 and all(q % r for r in range(3, 180, 2))][:2]
s0 = [np.ones(n, bool), np.ones(n, bool)]; r0 = [np.ones(n, bool), np.ones(n, bool)]
for q in P0:
    a, b = conds([pow(root(q), i, q) for i in range(N)], q); s0[0] &= a; s0[1] &= b
    a, b = conds([int(v) for v in np.random.default_rng(9).choice(np.arange(1, q), N, replace=False)], q); r0[0] &= a; r0[1] &= b
print(f"N={N}: structural (either condition) smooth {(s0[0] | s0[1]).mean():.4f}, random {(r0[0] | r0[1]).mean():.4f}")
res = {}
for p in (97, 193, 257):
    out = []
    for name, base, X in (("smooth", s0, [pow(root(p), i, p) for i in range(N)]), ("random", r0, [int(v) for v in np.random.default_rng(9 + p).choice(np.arange(1, p), N, replace=False)])):
        a, b = conds(X, p); clean = ~(base[0] | base[1]); m = int(clean.sum())
        one = int((a & clean).sum()); both = int((a & b & clean).sum())
        res[(p, name)] = (one / (m / p), both)
        out.append(f"{name}: one cond {one / (m / p):.3f} of 1/p, both {both} = {both / (m / p / p):.3f} of 1/p^2")
    print(f"  p={p:<4} " + " | ".join(out), flush=True)
assert all(0.98 < res[key][0] < 1.03 for key in res)
assert [res[(p, "smooth")][1] for p in (97, 193, 257)] == [629, 161, 88] and [res[(p, "random")][1] for p in (97, 193, 257)] == [629, 148, 60]
print("PASS")
