#!/usr/bin/env python3
"""ROUND 111 part H -- the class count is a lattice Gaussian, and Banaszczyk
bounds every class by the zero class.

Setup.  h = n/2, alpha of order n in F_p, L = {r in Z^h : sum r_i alpha^i = 0}.
For ternary u, k(u) = #nonzeros(u) = ||u||^2.  Part G gave

    N(lambda) = sum_{u in (L + t_lambda) cap {-1,0,1}^h, k = s mod 2} W(k(u)),
    W(k) = C(h-k, (s-k)/2),   W(0) = crystal.

If W(k)/W(0) <= q^k then, with rho_sigma(x) = exp(-pi||x||^2/sigma^2) = q^{||x||^2}
(sigma^2 = pi / (ln(1/q))):

    N(lambda) <= W(0) * sum_{x in L+t} rho_sigma(x)
              <= W(0) * rho_sigma(L)              [Banaszczyk: rho(L+t) <= rho(L)]

so  max_lambda N(lambda) <= crystal * rho_sigma(L),  unconditionally.

This script: (a) computes q and sigma at the prize and at test cells,
(b) verifies the chain class by class at n=16, (c) verifies Banaszczyk
numerically, (d) measures lambda_1(L) against the cyclotomic norm certificate
p^{2/phi(n)}, and (e) measures lambda_1(L*), whose size is the smoothing
sufficient condition.
"""
import sys
import itertools
from math import comb, log2, pi, sqrt, log, exp
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup  # noqa: E402
from prize_round111_weighted_ternary_20260816 import (  # noqa: E402
    ternary_syndromes, weighted_classes)


def Wvec(h, s):
    W = {}
    for k in range(h + 1):
        if (k % 2) == (s % 2) and 0 <= (s - k) // 2 <= h - k:
            W[k] = comb(h - k, (s - k) // 2)
    return W


def q_and_A(h, s):
    """smallest q with W(k) <= W(0) q^k, and the sharp geometric constant."""
    W = Wvec(h, s)
    W0 = W[0]
    q = max((W[k] / W0) ** (1.0 / k) for k in W if k > 0)
    return q, W


def part_constants():
    print("=" * 92)
    print("H0. THE GAUSSIAN CONSTANT  q  (smallest q with W(k) <= W(0) q^k)")
    print("=" * 92)
    print(f"{'n':>5} {'s':>5} {'h':>5} {'q':>10} {'log2 q':>9} {'sigma':>8}"
          f" {'sigma^2':>9} {'crystal bits':>13}")
    for n, s in ((16, 8), (32, 16), (64, 32), (128, 64), (256, 130),
                 (256, 128), (512, 258)):
        h = n // 2
        q, W = q_and_A(h, s)
        sig2 = pi / log(1 / q)
        print(f"{n:5d} {s:5d} {h:5d} {q:10.6f} {log2(q):9.4f} {sqrt(sig2):8.4f}"
              f" {sig2:9.4f} {log2(W[0]):13.2f}")
    print()
    print("  Note s = n/2 (the exact half) is the degenerate case: W(k) ends")
    print("  ...,2,1 and the last ratio 1/2 forces q = 2^{-1/2}.  The prize's")
    print("  s = 130 > n/2 avoids it and gives q = 2^{-0.951}.")


def lattice_short_vectors(h, p, alpha, R):
    """all r in {-R..R}^h with sum r_i alpha^i = 0 mod p; returns ||r||^2 list."""
    pw = np.array([pow(alpha, i, p) for i in range(h)], dtype=np.int64)
    syn = np.zeros(1, dtype=np.int64)
    nsq = np.zeros(1, dtype=np.int64)
    for i in range(h):
        parts_s, parts_n = [], []
        for c in range(-R, R + 1):
            parts_s.append((syn + c * pw[i]) % p)
            parts_n.append(nsq + c * c)
        syn = np.concatenate(parts_s)
        nsq = np.concatenate(parts_n)
    m = syn == 0
    return np.sort(nsq[m])


def dual_lambda1(h, p, alpha, jmax=None):
    """min_{j != 0} sum_i ||j alpha^i / p||^2 -- squared lambda_1(L*) if < 1."""
    pw = np.array([pow(alpha, i, p) for i in range(h)], dtype=np.int64)
    js = np.arange(1, p, dtype=np.int64)
    if jmax and len(js) > jmax:
        js = js[:jmax]
    best = 1e9
    bestj = 0
    for c in range(0, len(js), 200000):
        blk = js[c:c + 200000]
        r = (blk[:, None] * pw[None, :]) % p
        r = np.minimum(r, p - r).astype(np.float64) / p
        v = (r ** 2).sum(axis=1)
        i = int(v.argmin())
        if v[i] < best:
            best = float(v[i])
            bestj = int(blk[i])
    return best, bestj


def main():
    part_constants()

    n = 16
    h = s = n // 2
    q, W = q_and_A(h, s)
    sig2 = pi / log(1 / q)
    W0 = W[0]
    print()
    print("=" * 92)
    print(f"H1. THE CHAIN, CLASS BY CLASS, at n={n} s={s} "
          f"(q={q:.4f}, sigma={sqrt(sig2):.4f})")
    print("=" * 92)
    print(f"{'p':>7} {'maxN':>7} {'maxN/W0':>9} {'rho_s(L) trunc':>15}"
          f" {'chain ok':>9} {'l1(L)^2':>9} {'cert p^(2/phi)':>15}"
          f" {'l1(L*)^2':>10} {'smooth need':>12}")
    # Banaszczyk sufficient condition: lambda_1(L*) >= sqrt(ln(2h(1+1/eps))/pi)/sigma
    for p in [q_ for q_ in range(17, 1300, 16) if is_prime(q_)]:
        alpha, _ = setup(n, p)
        syn, wt = ternary_syndromes(h, p, alpha)
        acc = weighted_classes(h, s, p, syn, wt)
        maxN = int(acc.max())
        nsq = lattice_short_vectors(h, p, alpha, R=3)
        rho = float(np.sum(q ** nsq.astype(np.float64)))
        l1 = int(nsq[1]) if len(nsq) > 1 else -1
        cert = p ** (2.0 / (n // 2))
        d1, _ = dual_lambda1(h, p, alpha)
        eps = max(maxN / W0 - 1.0, 1e-9)
        need = (log(2 * h * (1 + 1 / eps)) / pi) ** 0.5 / sqrt(sig2)
        ok = maxN <= W0 * rho + 1e-9
        print(f"{p:7d} {maxN:7d} {maxN/W0:9.4f} {rho:15.6f} {str(ok):>9}"
              f" {l1:9d} {cert:15.3f} {d1:10.5f} {need**2:12.5f}")

    print()
    print("=" * 92)
    print("H2. BANASZCZYK numerically:  rho_sigma(L+t) <= rho_sigma(L)")
    print("=" * 92)
    rng = np.random.default_rng(7)
    worst = 0.0
    tests = 0
    for p in (257, 401, 433, 577, 641, 769):
        alpha, _ = setup(n, p)
        pw = [pow(alpha, i, p) for i in range(h)]
        nsq0 = lattice_short_vectors(h, p, alpha, R=3)
        rho0 = float(np.sum(q ** nsq0.astype(np.float64)))
        # cosets: enumerate {-3..3}^h by syndrome, take rho of each class
        grid = np.array(list(itertools.product(range(-3, 4), repeat=h)),
                        dtype=np.int64)
        syn = (grid @ np.array(pw)) % p
        nsq = (grid ** 2).sum(axis=1)
        wts = q ** nsq.astype(np.float64)
        tot = np.zeros(p)
        np.add.at(tot, syn, wts)
        worst = max(worst, float(tot.max() / rho0))
        tests += p
    print(f"  classes tested: {tests};  max_t rho(L+t) / rho(L) = {worst:.6f}")
    print(f"  (<= 1 confirms Banaszczyk on the truncated box)")


if __name__ == "__main__":
    main()
