#!/usr/bin/env python3
"""Sum_{xi != 0} Z(xi) is pure cancellation: the constants, derived first, then measured.

THE SETUP (PTE.PARTITION.FUNCTION).  T = p^-w sum_xi Z(xi) counts disjoint ordered matching pairs,
Z(xi) = prod_{x in mu_n} (1 + 2 cos(2 pi Q_xi(x)/p)),  Z(0) = 3^n.

THREE CONSTANTS, ALL EXACT, DERIVED BEFORE LOOKING AT ANY DATA.  Model the phases theta_x as iid
uniform (the "no arithmetic" null).  Then Z is a product of iid copies of V = 1 + 2 cos(theta) and:

 (1) MEAN.   E[V] = 1 + 2 E[cos] = 1,  so  E[Z] = 1  EXACTLY.
     Prediction:  p^-w sum_{xi != 0} Z(xi) ~ 1,  i.e.  T ~ 1 + 3^n/p^w.
     The 1 is not a fudge -- it is the trivial pair (empty, empty), which always matches.
     So the null says: T = trivial solution + uniform-syndrome term, and NOTHING else.

 (2) LOG-MEAN.   1 + 2cos(theta) = |1 + z + z^2| with z = e^{i theta}, and 1 + x + x^2 has both
     roots ON the unit circle (primitive cube roots), so its Mahler measure is 1 and by Jensen
          E[log|V|] = log M(1 + x + x^2) = 0   EXACTLY.
     So log|Z| has mean 0: a typical Z is e^{o(n)}, neither exponentially large nor small.  There is
     no energetic bias to fight -- the whole problem is cancellation.

 (3) ABSOLUTE MEAN.   1 + 2cos t vanishes at t = 2 pi/3, so
          E|V| = (1/2 pi) [ int_{-2pi/3}^{2pi/3} (1+2cos) - int_{2pi/3}^{4pi/3} (1+2cos) ]
               = (1/2 pi) [ (4 pi/3 + 2 sqrt 3) - (2 pi/3 - 2 sqrt 3) ]
               = 1/3 + 2 sqrt(3)/pi  =  1.43599...
     Prediction:  sum_{xi != 0} |Z(xi)| ~ p^w c^n  with c = 1/3 + 2 sqrt 3 / pi, so the
     CANCELLATION FACTOR |sum Z| / sum |Z| is ~ c^-n -- exponential, with rate log c = 0.3620,
     against log 3 = 1.0986 for the main term.  (Jensen forces c > 1 strictly since E log|V| = 0.)

WHAT IS MEASURED.  All of the above against the exact xi-sum, plus the distribution of log|Z| and
max_{xi != 0} |Z(xi)| -- the last being the quantity a union bound would need, and the one that says
whether some xi != 0 nearly resonates (|Z| near 3^n) or not.

Usage:  python3 experiments/partition_cancellation.py [--w 2] [--n 8 12 16 20 24 32]
"""

import argparse
import math
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


C_ABS = 1 / 3 + 2 * math.sqrt(3) / math.pi          # E|1 + 2cos| , derived above


def sweep(n, w, p, chunk=1 << 17):
    """Exact statistics of Z over the whole xi-grid."""
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    mus = [pow(h, t, p) for t in range(n)]
    pw = np.array([[pow(x, r, p) for x in mus] for r in range(1, w + 1)], dtype=np.int64)
    grid = p ** w
    sZ = 0.0            # sum over ALL xi
    sAbs = 0.0
    sLog = 0.0
    sLog2 = 0.0
    mx = 0.0
    mx_at = None
    for start in range(0, grid, chunk):
        stop = min(grid, start + chunk)
        idx = np.arange(start, stop, dtype=np.int64)
        xi = np.empty((w, stop - start), dtype=np.int64)
        t = idx.copy()
        for r in range(w - 1, -1, -1):
            xi[r] = t % p
            t //= p
        Q = (xi.T @ pw) % p                              # (chunk, n)
        V = 1 + 2 * np.cos(2 * np.pi * Q / p)
        Z = np.prod(V, axis=1)
        A = np.abs(Z)
        sZ += float(Z.sum())
        sAbs += float(A.sum())
        with np.errstate(divide="ignore"):
            L = np.log(np.maximum(A, 1e-300))
        sLog += float(L.sum())
        sLog2 += float((L * L).sum())
        # exclude xi = 0 from the max
        if start == 0:
            A0 = A.copy()
            A0[0] = -1.0
        else:
            A0 = A
        j = int(np.argmax(A0))
        if A0[j] > mx:
            mx = float(A0[j])
            mx_at = tuple(int(v) for v in xi[:, j])
    Z0 = 3.0 ** n
    return dict(sumZ=sZ, sumZ_nz=sZ - Z0, sumAbs=sAbs, sumAbs_nz=sAbs - Z0,
                meanLog=(sLog - n * math.log(3)) / (grid - 1),
                varLog=(sLog2 - (n * math.log(3)) ** 2) / (grid - 1)
                - ((sLog - n * math.log(3)) / (grid - 1)) ** 2,
                mx=mx, mx_at=mx_at, grid=grid)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--n", type=int, nargs="+", default=[8, 12, 16, 20, 24, 32])
    args = ap.parse_args()
    w = args.w

    print("=" * 108)
    print("DERIVED CONSTANTS (iid-uniform-phase null), all exact and fixed before the measurement:")
    print(f"   E[Z]      = 1                      -> p^-w sum_{{xi != 0}} Z ~ 1, i.e. T ~ 1 + 3^n/p^w")
    print(f"   E[log|V|] = 0   (Mahler measure of 1+x+x^2 is 1)")
    print(f"   E|V|      = 1/3 + 2 sqrt(3)/pi = {C_ABS:.6f}   -> cancellation factor ~ c^-n, "
          f"log c = {math.log(C_ABS):.4f}")
    print("=" * 108)
    hdr = (f"{'n':>4} {'p':>7} {'T (true)':>10} {'1+3^n/p^w':>11} "
           f"{'p^-w S_nz':>11} {'S|Z|/(p^w c^n)':>15} {'cancel |S|/S|.|':>16} "
           f"{'c^-n':>10} {'max|Z|':>11} {'3^n':>11}")
    print(hdr)
    for n in args.n:
        p = next(q for q in range(n * n, 6 * n * n) if isprime(q) and (q - 1) % n == 0)
        if p ** w > 4e7:
            print(f"{n:>4} {p:>7}   [skipped: grid p^w = {p**w:.3g} too large]")
            continue
        r = sweep(n, w, p)
        T = r["sumZ"] / p ** w
        pred_T = 1 + 3.0 ** n / p ** w
        cn = C_ABS ** n
        cancel = abs(r["sumZ_nz"]) / r["sumAbs_nz"] if r["sumAbs_nz"] else float("nan")
        print(f"{n:>4} {p:>7} {T:>10.4f} {pred_T:>11.4f} "
              f"{r['sumZ_nz']/p**w:>11.4f} {r['sumAbs_nz']/(p**w*cn):>15.4f} "
              f"{cancel:>16.3e} {1/cn:>10.3e} {r['mx']:>11.4g} {3.0**n:>11.4g}")
        sys.stdout.flush()
    print()
    print("READ:")
    print("  col 'p^-w S_nz'      should be ~ 1 if the iid null holds for the SIGNED sum.")
    print("  col 'S|Z|/(p^w c^n)' should be ~ 1 if it holds for the ABSOLUTE sum.")
    print("  'cancel' vs 'c^-n'   is the measured cancellation against the predicted one.")
    print("  'max|Z|' vs '3^n'    says whether some xi != 0 nearly resonates.  If max|Z| is a")
    print("                       constant power of 3^n the union bound is hopeless at that rate;")
    print("                       if it is e^{O(sqrt(n log n))} the tail is subexponential.")


if __name__ == "__main__":
    main()
