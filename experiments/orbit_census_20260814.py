#!/usr/bin/env python3
r"""ORBIT THEOREM census: the exact symmetry accounting of the accident sector.

THEOREM (proved in notes/MECHANISMS_NOT_PIGEONHOLE_20260814.md Sec 2).
Let M = 2^a and let G = Z/M x {+-1} (order 2M) act on sign patterns by
(t,s).eta_c = s * eta_{c+t}.  The accident set at p (eta with w != 0 and
value == 0 mod p) is G-stable, and by the aperiodicity theorem every
stabilizer is contained in {id, (M/2, -1)}.  The fixed points of (M/2,-1)
are exactly the ANTISYMMETRIC patterns eta_{c+M/2} = -eta_c, i.e. the
accidents whose pairing vector w has FULL SUPPORT.  Hence, with
  b(p) := # antisymmetric accidents  = # full-support witnesses w,
  t(p) := b(p)/M                      (antisym orbits, size M each),
  f(p) := (A(p) - b(p)) / (2M)        (free orbits, size 2M each),
we get the exact decomposition  A(p) = 2M f(p) + M t(p),  so:
  (i)   M | A(p) ALWAYS;
  (ii)  2M | A(p)  <=>  t(p) even;
  (iii) M | b(p), and both divisions above are exact integers.
This EXPLAINS the measured "A = 32 * orbits" quantization at the six large
(16,1) accident primes (t even or zero there) AND the anomaly A(17) = 3600
= 16 * 225 which is NOT divisible by 32 (predicts t(17) odd).  The census
below verifies every clause at every named accident prime, M = 16 and 32.
"""
import sys

import numpy as np

sys.path.insert(0, "experiments")
from accident_periodicity_20260814 import witnesses_at_prime, primitive_root


def W1(p, M):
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


def census(p, M):
    ws = witnesses_at_prime(p, M)
    A = sum(1 << sum(1 for x in w if x == 0) for w in ws)
    b = sum(1 for w in ws if all(x != 0 for x in w))
    return A, b, len(ws)


def run(M, primes, direct=True):
    print("=" * 100)
    print(f"M = {M}: A(p) = 2M f + M t decomposition"
          f" (2M = {2 * M}; antisym orbits t = b/M)")
    print("=" * 100)
    hdr = (f"    {'p':>12} {'A (census)':>12} {'A (direct)':>12} {'b':>7}"
           f" {'t=b/M':>6} {'f':>9} {'M|A':>4} {'2M|A':>5} {'t even':>7}"
           f" {'all exact':>10}")
    print(hdr)
    for p in primes:
        A, b, nw = census(p, M)
        Adir = (W1(p, M) - (1 << (M // 2))) if direct else None
        ok_dir = (Adir is None) or (A == Adir)
        okM = A % M == 0
        okb = b % M == 0
        t = b // M if okb else -1
        okf = (A - b) % (2 * M) == 0
        f = (A - b) // (2 * M) if okf else -1
        ok2M = (A % (2 * M) == 0)
        pred = (t % 2 == 0)
        exact = ok_dir and okM and okb and okf and (ok2M == pred)
        print(f"    {p:>12,} {A:>12,} {(Adir if direct else '-'):>12}"
              f" {b:>7,} {t:>6} {f:>9,} {str(okM):>4} {str(ok2M):>5}"
              f" {str(pred):>7} {str(exact):>10}")


def main():
    run(16, [17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881])
    run(32, [262337, 1568247649])


if __name__ == "__main__":
    main()
