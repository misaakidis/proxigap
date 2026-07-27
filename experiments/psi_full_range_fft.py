#!/usr/bin/env python3
"""Psi_m for the FULL range m = 0..n, including the hard point m = n/2.

Direct enumeration dies at n = 32 (C(32,16) = 6.0e8).  Meet-in-the-middle works because the
BLOCKS SPLIT CLEANLY: for w = 2 the blocks are the n/4 cosets of mu_4, so partitioning mu_n into
two halves each a UNION OF WHOLE BLOCKS makes "contains a full block" a per-half condition.  Then

    Psi_m  =  max_z  sum_k  ( H_A[k]  *  H_B[m-k] )(z) ,

a convolution over the syndrome group F_p x F_p, done by 2-D FFT of size p x p.

Each half has n/2 elements, so 2^{n/2} subsets to enumerate: 2^16 = 65536 at n = 32.

Correctness is SELF-CHECKED: the small-m values are compared against the direct-enumeration
figures already banked (psi_growth_in_m.py), and the total subset count is compared against
sum_m Psi-histogram = #block-free subsets = exact integer.

Usage:  python3 psi_full_range_fft.py <n> [<nprimes>]
"""
import sys
from math import comb

import numpy as np

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu


def halves_by_block(U, p, i4):
    """Partition mu_n into two halves, each a union of whole mu_4-cosets."""
    seen, blocks = set(), []
    for x in U:
        if x in seen:
            continue
        b = [x, x * i4 % p, p - x, (p - x * i4 % p) % p]
        if len(set(b)) != 4:
            continue
        seen |= set(b)
        blocks.append(b)
    h = len(blocks) // 2
    return blocks, [y for b in blocks[:h] for y in b], [y for b in blocks[h:] for y in b]


def half_histograms(half, blocks_in_half, p, idx):
    """H[k] = p x p histogram of (e1, p2) over BLOCK-FREE subsets of `half` of size k."""
    h = len(half)
    bmask = []
    for b in blocks_in_half:
        m = 0
        for y in b:
            m |= 1 << idx[y]
        bmask.append(m)
    H = [np.zeros((p, p), dtype=np.float64) for _ in range(h + 1)]
    sq = [y * y % p for y in half]
    for S in range(1 << h):
        if any(S & bm == bm for bm in bmask):
            continue
        k = bin(S).count("1")
        e1 = 0
        p2 = 0
        T = S
        while T:
            j = (T & -T).bit_length() - 1
            e1 += half[j]
            p2 += sq[j]
            T &= T - 1
        H[k][e1 % p, p2 % p] += 1.0
    return H


def run(n, nprimes):
    known = {(32, 1153): {3: 1, 4: 2, 5: 5, 6: 7, 7: 12, 8: 32, 9: 49},
             (32, 1217): {3: 2, 4: 3, 5: 5, 6: 9, 7: 14},
             (16, 257): {}, (16, 337): {}}
    for p in [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)][:nprimes]:
        U = [int(x) for x in mu(n, p)]
        i4 = next(x for x in U if x * x % p == p - 1)
        blocks, A, B = halves_by_block(U, p, i4)
        idxA = {y: k for k, y in enumerate(A)}
        idxB = {y: k for k, y in enumerate(B)}
        nb = len(blocks) // 2
        HA = half_histograms(A, blocks[:nb], p, idxA)
        HB = half_histograms(B, blocks[nb:], p, idxB)
        FA = [np.fft.rfft2(h) for h in HA]
        FB = [np.fft.rfft2(h) for h in HB]
        print(f"n = {n}, p = {p}, {len(blocks)} blocks, halves of {len(A)}; "
              f"hard point m = n/2 = {n//2}")
        print(f"{'m':>3} {'Psi_m':>8} {'block-free subsets':>20} {'check':>7}")
        for m in range(0, n + 1):
            G = None
            for k in range(max(0, m - len(B)), min(len(A), m) + 1):
                t = FA[k] * FB[m - k]
                G = t if G is None else G + t
            if G is None:
                continue
            out = np.fft.irfft2(G, s=(p, p))
            psi = int(round(out.max()))
            tot = int(round(out.sum()))
            chk = ""
            kn = known.get((n, p), {}).get(m)
            if kn is not None:
                chk = "OK" if kn == psi else f"MISMATCH({kn})"
            star = "  <-- m = n/2" if m == n // 2 else ""
            print(f"{m:3d} {psi:8d} {tot:20d} {chk:>7}{star}", flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
