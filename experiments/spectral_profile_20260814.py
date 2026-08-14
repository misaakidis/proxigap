#!/usr/bin/env python3
r"""THE POSITIVITY FLOOR + THE DIFFRACTION PROFILE S(t) -- the deep round's
measurement.

DERIVATION (proved in notes/DEEP_ROUND_POSITIVITY_20260814.md).  The exact
Fourier identity at D = 1 factors over antipodal pairs:

    W(M,1,p) = (1/p) * sum_t S(t),   S(t) := prod_{c < M/2} 4 cos^2(2 pi t x_c / p)

with every term S(t) >= 0 and S(0) = 2^M.  Immediate consequences:

  (i)   POSITIVITY FLOOR: W >= 2^M / p.  Hence EVERY split prime
        p < 2^M / char0(M) = 2^{M/2} is an accident, with
        A(p) >= 2^M/p - 2^{M/2}, by analysis alone -- no arithmetic.
        The spectrum splits: FORCED sector (all p < 2^{M/2}) + SPORADIC
        sector (the finitely many p > 2^{M/2}, Liouville-bounded).
  (ii)  S is constant on mu_M-orbits of t (multiplying t by a domain
        element permutes the factors), so resonances come in packs of M.
  (iii) At p = 17, M = 16: F_17^* is a single mu_16-orbit, so S is CONSTANT
        off zero; the sum rule then forces S(t) = 1 for every t != 0 and
        W(17) = (2^16 + 16)/17 = 3856 EXACTLY -- the perfectly flat case,
        sitting exactly on the floor.  Predicts A(17) = 3600 with equality.
  (iv)  S(t) = the Fourier transform of the signed-sum value distribution
        N(v) = #{eta : sum eta_c x_c = v} -- the DIFFRACTION PATTERN of the
        value cloud.  Sporadic excess p*A(p) must appear in the t != 0
        spectrum; this script measures WHERE (localized resonances in
        mu_16-orbit packs, or bulk shift).

MEASUREMENT at M = 16: forced primes {17, 97, 241}, sporadic {337, 433,
577, 881}, clean {257, 449, 641, 929}.  Reports: exact W and A, the sum
rule residual, max_{t!=0} S with its orbit degeneracy, and the number of
top-S values needed to cover the exact excess p*A.
"""
import math

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def W1(p, M=16):
    w = pow(primitive_root(p), (p - 1) // M, p)
    x = np.array([pow(w, c, p) for c in range(M)], dtype=np.int64)

    def half(rows):
        S = np.zeros(1, dtype=np.int64)
        for r in rows:
            S = np.concatenate([(S + r) % p, (S - r) % p])
        return S

    lo = np.sort(half(x[:M // 2]))
    hi = (p - half(x[M // 2:])) % p
    return int((np.searchsorted(lo, hi, "right")
                - np.searchsorted(lo, hi, "left")).sum())


def profile(p, M=16):
    w = pow(primitive_root(p), (p - 1) // M, p)
    xs = np.array([pow(w, c, p) for c in range(M // 2)], dtype=np.int64)
    t = np.arange(1, p, dtype=np.int64)
    ang = 2 * np.pi * (t[:, None] * xs[None, :] % p) / p
    S = np.prod(4 * np.cos(ang) ** 2, axis=1)          # (p-1,)
    return S


def main():
    M = 16
    comb = 1 << (M // 2)
    floor_edge = (1 << M) // comb                       # 2^{M/2} = 256
    print("=" * 108)
    print(f"POSITIVITY FLOOR + DIFFRACTION PROFILE, M = {M}"
          f" (floor edge 2^(M/2) = {floor_edge}: every split prime below"
          f" it MUST be an accident)")
    print("=" * 108)
    hdr = (f"    {'p':>5} {'sector':>9} {'W':>6} {'A':>6}"
           f" {'floor 2^M/p':>12} {'W=ceil?':>8} {'sumrule res':>12}"
           f" {'max S(t!=0)':>12} {'degeneracy':>11} {'#t for p*A':>11}")
    print(hdr)
    cases = [(17, "forced"), (97, "forced"), (241, "forced"),
             (337, "sporadic"), (433, "sporadic"), (577, "sporadic"),
             (881, "sporadic"),
             (257, "clean"), (449, "clean"), (641, "clean"), (929, "clean")]
    for p, sector in cases:
        W = W1(p, M)
        A = W - comb
        S = profile(p, M)
        Wfour = ((1 << M) + S.sum()) / p
        res = abs(Wfour - W) / W
        floor = (1 << M) / p
        on_floor = (W == math.ceil(floor))
        Ssort = np.sort(S)[::-1]
        mx = Ssort[0]
        deg = int(np.isclose(S, mx, rtol=1e-9).sum())
        # how many top-S terms cover the exact excess p*A?
        excess = p * A
        if excess > 0:
            csum = np.cumsum(Ssort)
            k = int(np.searchsorted(csum, excess) + 1)
        else:
            k = 0
        print(f"    {p:>5} {sector:>9} {W:>6,} {A:>6,} {floor:>12.1f}"
              f" {str(on_floor):>8} {res:>12.2e} {mx:>12.1f} {deg:>11}"
              f" {k:>11}")
    print()
    print("  checks: (iii) p=17 flat -- S(t) must be 1 for all t != 0:")
    S17 = profile(17, M)
    print(f"    S values at p=17: min {S17.min():.6f}, max {S17.max():.6f}"
          f"  (both must be 1.000000)")
    print("  (ii) orbit degeneracy: top-S plateaus should come in packs"
          " whose size divides 16.")
    print("  (iv) FORK-LOC: sporadic primes needing few top-t (one or two"
          " orbit packs) to cover p*A => localized resonances")
    print("       (the operator picture gains concrete eigen-defects);"
          " #t comparable to p => bulk shift, resonance picture dies.")


if __name__ == "__main__":
    main()
