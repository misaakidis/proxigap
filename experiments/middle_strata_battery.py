#!/usr/bin/env python3
"""Battery: is Lambda_max a symmetry phenomenon, and how does max/mean scale?

Exhaustive over ALL q^{n-k} cosets, several (n,k,q). Reports, per radius t:
  annealed = Vol/q^{n-k}, Lambda_max, max/mean, the stabilizer orders at the
  argmax (cyclic shift AND the full crystal group shift x multiplier), and the
  max restricted to the fully generic stratum.
"""
import numpy as np
from itertools import combinations
from math import comb, gcd


def syn_weights(q, n, k, g, t):
    r = n - k
    js = np.arange(k, n, dtype=np.int64)
    xinv = [pow(pow(g, i, q), q - 2, q) for i in range(n)]
    W = np.array([[pow(xinv[i], int(j), q) for j in js] for i in range(n)],
                 dtype=np.int64)
    base = q ** np.arange(r, dtype=np.int64)
    hist = np.zeros(q ** r, dtype=np.int64)
    hist[0] += 1
    for wt in range(1, t + 1):
        for supp in combinations(range(n), wt):
            grids = np.meshgrid(*[np.arange(1, q)] * wt, indexing="ij")
            vals = np.stack([gg.ravel() for gg in grids], axis=1)
            syn = np.zeros((vals.shape[0], r), dtype=np.int64)
            for a, i in enumerate(supp):
                syn = (syn + vals[:, a:a + 1] * W[i][None, :]) % q
            np.add.at(hist, (syn * base[None, :]).sum(axis=1), 1)
    return hist, W, js, base


def stabs(q, n, k, g, js, base, full=False):
    r = n - k
    idx = np.arange(q ** r, dtype=np.int64)
    dig = (idx[:, None] // base[None, :]) % q
    st = np.zeros(q ** r, dtype=np.int64)
    mults = [b for b in range(1, n) if gcd(b, n) == 1] if full else [1]
    for a in range(n):
        for b in mults:
            # shift^a composed with multiplier b : s_j -> g^{-j a} s_{b^{-1} j}
            binv = pow(b, -1, n)
            perm = [(int(j) * binv) % n for j in js]
            if any(pj < k for pj in perm):
                continue                       # not a symmetry of the syndrome block
            cols = [list(js).index(pj) for pj in perm]
            mult = np.array([pow(pow(g, int(js[c]) * a, q), q - 2, q)
                             for c in range(r)], dtype=np.int64)
            img = (dig[:, cols] * mult[None, :]) % q
            st += (img == dig).all(axis=1).astype(np.int64)
    return st


def run(q, n, k, g, label):
    assert pow(g, n, q) == 1 and all(pow(g, d, q) != 1 for d in range(1, n))
    rho = k / n
    jt = int(n * (1 - rho ** 0.5))
    print(f"\n=== {label}: RS[F_{q}, mu_{n}, {k}]  rho={rho:.3f}  "
          f"Johnson t={jt}  capacity t={n-k}  cosets={q**(n-k)}")
    hist_full, W, js, base = None, None, None, None
    hist_full, W, js, base = syn_weights(q, n, k, g, n - k)
    st_cyc = stabs(q, n, k, g, js, base, full=False)
    st_all = stabs(q, n, k, g, js, base, full=True)
    print(f"{'t':>3} {'annealed':>10} {'Lam_max':>8} {'max/mean':>9} "
          f"{'cyc-stab@max':>13} {'grp-stab@max':>13} {'max|generic':>12}")
    for t in range(max(1, jt), n - k + 1):
        h, _, _, _ = syn_weights(q, n, k, g, t)
        vol = sum(comb(n, i) * (q - 1) ** i for i in range(t + 1))
        assert h.sum() == vol
        mean, mx = vol / q ** (n - k), h.max()
        arg = np.flatnonzero(h == mx)
        gen = h[(st_cyc == 1) & (st_all == 1)]
        print(f"{t:>3} {mean:>10.3f} {mx:>8d} {mx/mean:>9.3f} "
              f"{str(sorted(set(st_cyc[arg].tolist()))):>13} "
              f"{str(sorted(set(st_all[arg].tolist()))):>13} "
              f"{(gen.max() if gen.size else -1):>12d}")


def main():
    run(13, 6, 3, 4, "A")     # 4 has order 6 mod 13
    run(19, 6, 3, 8, "B")
    run(31, 6, 3, 6, "B2")
    run(17, 8, 4, 2, "C")
    run(17, 8, 5, 2, "D")
    run(17, 8, 6, 2, "E")
    print("\nVERDICT KEY: if 'max|generic' equals Lam_max, symmetry is NOT the")
    print("mechanism -- the generic stratum already attains the maximum.")


if __name__ == "__main__":
    main()
