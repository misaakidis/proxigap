#!/usr/bin/env python3
"""
conic_grid.py -- the conic-grid intersection count
    T(c,delta) = #{(x,y) in mu_n x mu_n : (x-y)(x+y+c) = delta},   delta != 0.

Full coverage: for each coset representative c (T depends on c only through its coset --
(x,y)->(lam x, lam y), lam in mu_n, gives T(c,delta)=T(c/lam, delta/lam^2)), the whole
delta-histogram is obtained at once from the n^2 products, so we get max_delta and the full
distribution for every c exhaustively.

Structure (job 1):
  * c = 0 degenerates:  (x-y)(x+y) = x^2-y^2 = delta, and x^2 ranges over mu_{n/2} 2-to-1, so
        T(0,delta) = 4 * |mu_{n/2} cap (mu_{n/2} + delta)|
    -- EXACTLY the classical shifted-subgroup intersection (Heath-Brown-Konyagin /
    Garcia-Voloch / Vyugin-Shkredov give << |H|^{2/3} there).  Verified below.
  * c != 0: in (u,v) = (x-y, x+y+c) the conic is the modular hyperbola uv = delta, but the
    grid mu_n x mu_n becomes a SHEARED (affine-image) grid with no multiplicative structure --
    which is why Cilleruelo-Garaev (hyperbola in a BOX) does not apply.  Genuinely new.

Usage: python3 experiments/conic_grid.py
"""
import numpy as np, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from uline_energy import subgroup, find_crit_prime


def T_hist_for_c(p, n, S, c):
    """Full delta-histogram of (x-y)(x+y+c) over the n^2 grid points."""
    d = (S[:, None] - S[None, :]) % p
    s = (S[:, None] + S[None, :] + c) % p
    prod = (d.astype(np.int64) * s.astype(np.int64)) % p
    return np.bincount(prod.ravel(), minlength=p)


def scan(p, n, ncoset=None):
    """max_{delta != 0} T(c,delta) over all cosets c (full coverage), plus the distribution."""
    S = np.array(subgroup(p, n)[0], dtype=np.int64)
    g = subgroup(p, n)[1]
    D = (p - 1) // n
    reps = [pow(g, k, p) for k in range(D)] if ncoset is None else \
           [pow(g, k, p) for k in range(0, D, max(1, D // ncoset))]
    best = 0
    best_c = None
    tail = {}
    for c in reps:
        h = T_hist_for_c(p, n, S, c)
        h[0] = 0                      # delta != 0
        m = int(h.max())
        if m > best:
            best, best_c = m, c
        for t in (2, 3, 4, 6, 8):
            tail[t] = tail.get(t, 0) + int((h >= t).sum())
    return best, best_c, len(reps), tail


def verify_c0(p, n):
    """T(0,delta) = 4 * |mu_{n/2} cap (mu_{n/2}+delta)|  (the classical line case)."""
    S = np.array(subgroup(p, n)[0], dtype=np.int64)
    h = T_hist_for_c(p, n, S, 0)
    H = set(int(x) for x in subgroup(p, n // 2)[0])
    ok = True
    for delta in range(1, min(p, 400)):
        lhs = int(h[delta])
        rhs = 4 * len([z for z in H if (z - delta) % p in H])
        if lhs != rhs:
            ok = False
            break
    return ok


def main():
    print("T(c,delta) = #{(x,y) in mu_n^2 : (x-y)(x+y+c)=delta}, delta != 0 -- FULL coverage over cosets")
    print(f"{'p':>7} {'n':>5} {'#cosets':>8} {'max T':>7} {'max/sqrt n':>11} {'max/n^{2/3}':>12} {'trivial n':>10}")
    print("-" * 76)
    rows = []
    for v in [4, 5, 6, 7]:
        p, n, _ = find_crit_prime(v)
        best, bc, nc, tail = scan(p, n)
        rows.append((n, best))
        print(f"{p:>7} {n:>5} {nc:>8} {best:>7} {best / math.sqrt(n):>11.3f} "
              f"{best / n ** (2 / 3):>12.3f} {n:>10}")
    ls = np.array([math.log(n) for n, _ in rows])
    ly = np.array([math.log(m) for _, m in rows])
    A = np.vstack([ls, np.ones_like(ls)]).T
    slope = np.linalg.lstsq(A, ly, rcond=None)[0][0]
    print(f"\nfit: max_delta T ~ n^{slope:.3f}   (line-case exponent 2/3=0.667; trivial 1.0)")
    print("\nc=0 degeneration check  T(0,delta) = 4|mu_{n/2} cap (mu_{n/2}+delta)|:")
    for v in [4, 5, 6]:
        p, n, _ = find_crit_prime(v)
        print(f"  p={p} n={n}: {verify_c0(p, n)}")


if __name__ == "__main__":
    main()
