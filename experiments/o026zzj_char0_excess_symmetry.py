"""Characteristic-0 singular configurations are mostly unsymmetric (scroll note, section 44).

k = 4, five pairwise disjoint 3-subsets of mu_N, 3000000 samples.  Excess 1: the first four hyperplanes have a common
point; excess 2: all five do.  Characteristic 0 = zero modulo two primes near 32000.  Symmetric = some non-trivial
element of the dihedral group (i -> i + j, i -> j - i) permutes the supports involved.
Claims asserted:
  [T] N = 16: excess 1 in 1664 samples, 27 symmetric; excess 2 in 121, 24 symmetric.
  [T] N = 32: excess 1 in 115 samples, none symmetric; excess 2 in 2, none symmetric.
Runtime: about 2 minutes.
"""
import numpy as np
out = {}
def main(N):
    n = 3_000_000; rng = np.random.default_rng(1)
    T = np.argsort(rng.random((n, N)), axis=1)[:, :15].reshape(n, 5, 3)
    def root(p):
        g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1); return pow(g, (p - 1) // N, p)
    def conds(p):
        x = np.array([pow(root(p), i, p) for i in range(N)], dtype=np.int64)[T]; a, b, c = x[..., 0], x[..., 1], x[..., 2]
        R = np.stack([np.ones_like(a), (a + b + c) % p, (a * b + a * c % p + b * c) % p, a * b % p * c % p], axis=-1)
        def det3(m): return (m[:, 0, 0] * ((m[:, 1, 1] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 1]) % p) - m[:, 0, 1] * ((m[:, 1, 0] * m[:, 2, 2] - m[:, 1, 2] * m[:, 2, 0]) % p) + m[:, 0, 2] * ((m[:, 1, 0] * m[:, 2, 1] - m[:, 1, 1] * m[:, 2, 0]) % p)) % p
        cof = [(-1) ** j * det3(np.delete(R[:, :3, :], j, axis=2)) % p for j in range(4)]
        return sum(cof[j] * R[:, 3, j] for j in range(4)) % p == 0, sum(cof[j] * R[:, 4, j] for j in range(4)) % p == 0
    P0 = [q for q in range(32003, 20000, -2) if q % N == 1 and all(q % r for r in range(3, 180, 2))][:2]
    d4 = np.ones(n, bool); d5 = np.ones(n, bool)
    for q in P0:
        a, b = conds(q); d4 &= a; d5 &= b
    maps = [lambda i, j=j: (i + j) % N for j in range(1, N)] + [lambda i, j=j: (j - i) % N for j in range(N)]
    def symmetric(sets):
        S = {frozenset(int(v) for v in s) for s in sets}
        return any({frozenset(f(v) for v in s) for s in S} == S for f in maps)
    def report(name, mask, rows):
        idx = np.nonzero(mask)[0]; sym = sum(symmetric(T[i, :rows]) for i in idx)
        out[(N, rows)] = (len(idx), sym)
        print(f"N={N} {name}: {len(idx)} of {n} in characteristic 0; symmetric {sym}, unsymmetric {len(idx) - sym}", flush=True)
    base = sum(symmetric(T[i, :4]) for i in range(20000)) / 20000; base5 = sum(symmetric(T[i]) for i in range(20000)) / 20000
    print(f"N={N} baseline: symmetric fraction among all configurations: four supports {base:.4f}, five supports {base5:.4f}")
    report("excess 1 (four hyperplanes)", d4, 4); report("excess 2 (five hyperplanes)", d4 & d5, 5)
main(16); main(32)
assert out == {(16, 4): (1664, 27), (16, 5): (121, 24), (32, 4): (115, 0), (32, 5): (2, 0)}, out
print("PASS")
