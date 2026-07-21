#!/usr/bin/env python3
"""
Master simultaneous-divisibility conjecture: test across rungs w.

FAMILY at level w (the full Vinogradov system on the subgroup):
    F_{w,kappa}(n) = { (a,b) in mu_n^kappa x mu_n^kappa }              (|F| = n^{2 kappa})
    alpha_l(a,b) := sum_i a_i^l - sum_i b_i^l   in Z[zeta_n],   l = 1..w
    Sol_w(n,kappa;p) := # { (a,b) : 3P | alpha_l(a,b) for all l=1..w }
    Exc_w(n,kappa;p) := Sol_w - D_w,   D_w := #{(a,b) : alpha_l = 0 in Z[zeta_n] for all l}
Expected (annealed) count: E := n^{2 kappa} / p^w.

ADMISSIBLE REGIME.  Newton triviality (fold_moment_recursion 11.1): if w >= kappa then
Sol_w = D_w exactly (no excess).  And E >= 1 at p ~ n^2 needs kappa >= w.  Hence the minimal
admissible choice is kappa = w+1, for which E = n^{2(kappa-w)} = n^2 at p = n^2 -- the SAME
expected size at every rung, which is what makes the cross-w comparison meaningful.

D_w: by characteristic-zero rigidity (CharZeroVacuity / Theorem L) the char-0 solutions are exactly
the permutation (equal-multiset) pairs, so D_w = sum_M (class size)^2.  We compute that directly and
CHECK the rigidity by verifying min_p Exc_w(p) = 0 (a non-permutation char-0 solution would force
Exc > 0 for every p).

Prime coverage: ALL admissible p = 1 mod n in [n^2, 4n^2] (full coverage -- no sampling artifact).
"""
import sys, math, time
import numpy as np


def isp(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if m % q == 0: return m == q
    d = 53
    while d*d <= m:
        if m % d == 0: return False
        d += 2
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = {1}; x = 1
        for _ in range(n-1):
            x = x*z % p; S.add(x)
        if len(S) == n:
            return np.array([pow(z, i, p) for i in range(n)], dtype=np.int64)
    raise RuntimeError("no generator")


def _sumsq_counts(keys):
    keys.sort()
    edges = np.flatnonzero(np.concatenate(([1], np.diff(keys) != 0, [1])))
    counts = np.diff(edges).astype(np.int64)
    return int((counts*counts).sum())


def simdiv(w, kappa, n, p, chunk=4_000_000):
    """Return dict with Sol, D, Exc, expected."""
    if p**w >= 2**62:
        raise ValueError("packing overflow: p^w too large")
    if n**kappa >= 2**62:
        raise ValueError("packing overflow: n^kappa too large")
    mu = subgroup(n, p)
    T = np.array([[int(mu[(l*e) % n]) for e in range(n)] for l in range(1, w+1)], dtype=np.int64)
    N = n**kappa
    powp = np.array([p**i for i in range(w)], dtype=np.int64)
    pown = np.array([n**i for i in range(kappa)], dtype=np.int64)
    keys = np.empty(N, dtype=np.int64)
    keysD = np.empty(N, dtype=np.int64)
    for s in range(0, N, chunk):
        e = min(s+chunk, N)
        t = np.arange(s, e, dtype=np.int64)
        E = np.empty((e-s, kappa), dtype=np.int64)
        for i in range(kappa):
            E[:, i] = t % n
            t //= n
        acc = np.zeros(e-s, dtype=np.int64)
        for l in range(w):
            acc += (T[l][E].sum(axis=1) % p) * powp[l]
        keys[s:e] = acc
        keysD[s:e] = (np.sort(E, axis=1)*pown).sum(axis=1)
    Sol = _sumsq_counts(keys)
    D = _sumsq_counts(keysD)
    return dict(Sol=Sol, D=D, Exc=Sol-D, expected=(n**(2*kappa))/float(p**w))


def primes_all(n, lo_mult=1, hi_mult=4):
    out = []
    p = lo_mult*n*n
    p += (1 - p) % n
    while p <= hi_mult*n*n:
        if p > 1 and isp(p):
            out.append(p)
        p += n
    return out


def run(w, kappa, n, verbose=True):
    ps = primes_all(n)
    ps = [p for p in ps if p**w < 2**62]
    rows = []
    for p in ps:
        d = simdiv(w, kappa, n, p)
        rows.append((p, d['Exc'], d['expected'], d['Exc']/d['expected']))
    ex = np.array([r[1] for r in rows], float)
    ra = np.array([r[3] for r in rows], float)
    out = dict(w=w, kappa=kappa, n=n, nP=len(ps),
               mean_exc=ex.mean(), max_exc=ex.max(), min_exc=ex.min(),
               mean_ratio=ra.mean(), max_ratio=ra.max(),
               expected0=rows[0][2])
    if verbose:
        print(f"  w={w} k={kappa} n={n:>3} | #p={len(ps):>3} (full cov) | "
              f"E[Exc]={ex.mean():>12.1f} max={ex.max():>12.0f} min={ex.min():>7.0f} | "
              f"mean(Exc/exp)={ra.mean():>8.3f} max(Exc/exp)={ra.max():>8.3f} | "
              f"rigidity(min Exc==0): {'OK' if ex.min() == 0 else 'VIOLATED'}")
        sys.stdout.flush()
    return out


def main():
    print("="*118)
    print("MASTER SIMULTANEOUS-DIVISIBILITY TEST across rungs  (kappa = w+1, full prime coverage)")
    print("  Exc_w / expected,  expected = n^{2 kappa}/p^w.  Conjecture: bounded (n^{o(1)}) uniformly in w.")
    print("="*118)
    plan = [(2, 3, [8, 16, 32, 64]),
            (4, 5, [8, 16]),
            (6, 7, [8])]
    res = []
    for (w, k, ns) in plan:
        for n in ns:
            t0 = time.time()
            try:
                r = run(w, k, n)
                r['t'] = time.time()-t0
                res.append(r)
            except Exception as ex:
                print(f"  w={w} k={k} n={n}: SKIPPED ({ex})")
        print()
    print("SHAPE ACROSS RUNGS (the decisive comparison):")
    print(f"  {'w':>2} {'kappa':>5} {'n':>4} {'mean(Exc/exp)':>14} {'max(Exc/exp)':>13}")
    for r in res:
        print(f"  {r['w']:>2} {r['kappa']:>5} {r['n']:>4} {r['mean_ratio']:>14.3f} {r['max_ratio']:>13.3f}")


if __name__ == "__main__":
    main()
