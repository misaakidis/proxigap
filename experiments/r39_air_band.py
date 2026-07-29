#!/usr/bin/env python3
"""r39_air_band.py -- R39 (task #78): pricing the AIR/(G,R,H) contacts.

Four exact checks, all stdlib, exact arithmetic (Fraction / integer / finite field):

  (1) VANISHING-ON-SUBDOMAIN vs BAND.  For G = Z/n and the subgroup H <= G of order T
      (T | n), the space  V_H = { f : G -> C | f|_H = 0 }  is characterised in the
      character basis as the KERNEL OF THE PUSHFORWARD  Z/n -> Z/T  (reduction mod T)
      applied to fhat.  Verified over a prime field F_ell with mu_n <= F_ell^*, by
      brute-force linear algebra.  Also verified: V_H is a COORDINATE subspace of the
      character basis (i.e. a band condition in R33's sense) IFF T = n.

  (2) LINEAR AIR = ONE CHARACTER.  A one-register uniform linear AIR  f(g x) = lam f(x)
      imposed on ALL of the trace domain <g> (order T) forces lam^T = 1 and f = f(1)*chi
      for the character chi : g -> lam.  Verified by enumeration for small T.
      With the LAST ROW EXCLUDED (the deployed divisor (X^T-1)/(X-g^{T-1})) the solution
      space is 1-dimensional for EVERY lam in F^*, and band-limited only for the T values
      with lam^T = 1 -- so the deployed AIR imposes no spectral condition, and the
      fraction of transition rules whose solution is band-limited is exactly T/(ell-1).

  (3) BLOWUP-2 SPECIALISATION.  At n = 2T (rate 1/2 = the prize's rate) the pushforward
      is the two-term fold transfer and its kernel is exactly the ANTI-SYMMETRIC sector
      under j -> j + T.  Verified.

  (4) THE SOUNDNESS PRICE of escaping R29's circularity: per-query soundness exponent
      log2(1/(1-delta)) at the proven (Johnson) radius delta = 1 - sqrt(rho) vs at the
      conjectured (capacity) radius delta = 1 - rho.  Ratio computed at many rates.
"""

from fractions import Fraction
import math
import itertools

# ----------------------------------------------------------------- utilities

def is_prime(m):
    if m < 2: return False
    for d in range(2, int(m**0.5) + 1):
        if m % d == 0: return False
    return True

def find_prime_with_root_of_unity(n, lo=3):
    """smallest prime ell > lo with n | ell - 1"""
    ell = n + 1
    while True:
        if ell > lo and is_prime(ell) and (ell - 1) % n == 0:
            return ell
        ell += n

def primitive_root_of_order(n, ell):
    for g in range(2, ell):
        if pow(g, n, ell) == 1 and all(pow(g, n // d, ell) != 1
                                       for d in range(2, n + 1) if n % d == 0 and d != n):
            # check exact order n
            if all(pow(g, k, ell) != 1 for k in range(1, n)):
                return g
    raise RuntimeError("no element of order %d mod %d" % (n, ell))

def rref_mod(rows, ell):
    """row reduce a list of rows (lists) over F_ell; return (rref rows, rank)."""
    rows = [r[:] for r in rows]
    m = len(rows); ncol = len(rows[0]) if rows else 0
    piv = 0; pivots = []
    for c in range(ncol):
        r = None
        for i in range(piv, m):
            if rows[i][c] % ell: r = i; break
        if r is None: continue
        rows[piv], rows[r] = rows[r], rows[piv]
        inv = pow(rows[piv][c], ell - 2, ell)
        rows[piv] = [(x * inv) % ell for x in rows[piv]]
        for i in range(m):
            if i != piv and rows[i][c] % ell:
                f = rows[i][c]
                rows[i] = [(a - f * b) % ell for a, b in zip(rows[i], rows[piv])]
        pivots.append(c); piv += 1
        if piv == m: break
    return rows[:piv], piv, pivots


# ------------------------------------------------- (1) vanishing vs band

def check_vanishing_is_pushforward_kernel(n, T):
    """Over F_ell with mu_n <= F_ell^*: the space of f : mu_n -> F_ell vanishing on
    mu_T has, in the character basis (f = sum_j a_j x^j), exactly the description
    'sum_{j = a mod T} a_j = 0 for every a in Z/T'."""
    assert n % T == 0
    ell = find_prime_with_root_of_unity(n, lo=n + 1)
    z = primitive_root_of_order(n, ell)
    B = n // T
    # domain points, subgroup points
    pts = [pow(z, i, ell) for i in range(n)]
    sub = [pow(z, i * B, ell) for i in range(T)]        # mu_T = <z^B>
    # constraint matrix A: rows indexed by subgroup points, columns by degrees j
    A = [[pow(s, j, ell) for j in range(n)] for s in sub]
    _, rankA, _ = rref_mod(A, ell)
    # candidate matrix P: rows indexed by a in Z/T, entry 1 in columns j = a mod T
    P = [[1 if (j % T) == a else 0 for j in range(n)] for a in range(T)]
    _, rankP, _ = rref_mod(P, ell)
    # equal row spaces?  compare rrefs of stacked systems
    _, rankAP, _ = rref_mod(A + P, ell)
    same = (rankA == rankP == rankAP)
    # is the solution space a COORDINATE subspace of the character basis?
    # equivalently: does the row space of A contain a standard basis vector e_j? and
    # more strongly, is the row space spanned by standard basis vectors?
    coord = all(sum(1 for x in row if x % ell) == 1 for row in rref_mod(P, ell)[0])
    return dict(n=n, T=T, blowup=B, ell=ell, rank_vanish=rankA, rank_pushforward=rankP,
                same_space=same, is_coordinate_subspace=coord)


# ------------------------------------------------- (2) linear AIR

def check_linear_air(T):
    """f(g x) = lam f(x) on ALL of <g> (order T) over F_ell.
    cyclic:  solution space = span of one character, and only lam in mu_T admit f != 0.
    last row excluded: solution space is T-dimensional (f freely chosen, then propagated
    backwards -- no closure condition), for EVERY lam != 0."""
    ell = find_prime_with_root_of_unity(T, lo=T + 1)
    z = primitive_root_of_order(T, ell)
    out = []
    for lam in range(1, ell):
        # f as a vector indexed by t (f(g^t)); constraint f(t+1) = lam f(t)
        # cyclic version: t = 0..T-1, indices mod T
        rows_cyc = []
        for t in range(T):
            r = [0] * T
            r[(t + 1) % T] = 1
            r[t] = (r[t] - lam) % ell
            rows_cyc.append(r)
        _, rk_cyc, _ = rref_mod(rows_cyc, ell)
        dim_cyc = T - rk_cyc
        # deployed version: constraint only for t = 0..T-2 (last row excluded)
        rows_open = []
        for t in range(T - 1):
            r = [0] * T
            r[t + 1] = 1
            r[t] = (r[t] - lam) % ell
            rows_open.append(r)
        _, rk_open, _ = rref_mod(rows_open, ell)
        dim_open = T - rk_open
        out.append((lam, pow(lam, T, ell) == 1, dim_cyc, dim_open))
    closed = [o for o in out if o[1]]
    notclosed = [o for o in out if not o[1]]
    return dict(T=T, ell=ell,
                dim_cyc_when_lamT_eq_1=sorted(set(o[2] for o in closed)),
                dim_cyc_otherwise=sorted(set(o[2] for o in notclosed)),
                dim_open_all=sorted(set(o[3] for o in out)),
                n_lam_with_lamT1=len(closed))


# ------------------------------------------------- (3) blowup 2

def check_blowup_two(T):
    """At n = 2T the pushforward kernel is exactly {a : a_j = -a_{j+T}}."""
    n = 2 * T
    ell = find_prime_with_root_of_unity(n, lo=n + 1)
    # kernel of pushforward P (rows a in Z/T, entry 1 at j = a, j = a+T)
    P = [[1 if (j % T) == a else 0 for j in range(n)] for a in range(T)]
    # antisymmetric sector basis: e_j - e_{j+T}, j = 0..T-1
    basis = []
    for j in range(T):
        v = [0] * n; v[j] = 1; v[j + T] = ell - 1
        basis.append(v)
    # every basis vector is killed by P?
    ok = all(all(sum(P[a][j] * v[j] for j in range(n)) % ell == 0 for a in range(T))
             for v in basis)
    _, rkP, _ = rref_mod(P, ell)
    return dict(n=n, T=T, ell=ell, kernel_dim=n - rkP, antisym_dim=T,
                antisym_in_kernel=ok, equal=(n - rkP == T and ok))


# ------------------------------------------------- (4) the soundness price

def soundness_price(rho):
    """per-query soundness exponent (bits/query) at the two radii."""
    d_john = 1 - math.sqrt(rho)      # proven proximity-gap radius (Johnson)
    d_cap = 1 - rho                  # conjectured radius (capacity)
    bits_john = -math.log2(1 - d_john)   # = -log2(sqrt(rho)) = 0.5*log2(1/rho)
    bits_cap = -math.log2(1 - d_cap)     # = log2(1/rho)
    return d_john, d_cap, bits_john, bits_cap, bits_cap / bits_john


if __name__ == "__main__":
    print("=" * 78)
    print("(1) vanishing on the trace subdomain  vs  band condition")
    print("=" * 78)
    for (n, T) in [(8, 4), (8, 2), (12, 4), (12, 6), (16, 8), (16, 4), (16, 2), (16, 16),
                   (18, 9), (20, 10), (24, 8)]:
        r = check_vanishing_is_pushforward_kernel(n, T)
        print("n=%3d T=%3d blowup=%2d | rank(vanish)=%3d rank(pushfwd)=%3d same=%s "
              "| coordinate-subspace(band)=%s"
              % (r["n"], r["T"], r["blowup"], r["rank_vanish"], r["rank_pushforward"],
                 r["same_space"], r["is_coordinate_subspace"]))
    print()
    print("VERDICT (1): 'f vanishes on the trace domain' == 'fhat is in the kernel of the")
    print("  pushforward Zhat/n -> Zhat/T' at every cell.  It is a COORDINATE subspace of")
    print("  the character basis -- i.e. a band condition in R33's sense -- exactly when")
    print("  blowup = 1 (T = n).  For blowup > 1 it is a kernel-of-mode-SUMS condition,")
    print("  a different species of linear condition.")
    print()

    print("=" * 78)
    print("(2) uniform linear AIR: cyclic closure vs the deployed last-row exclusion")
    print("=" * 78)
    for T in [4, 6, 8, 12]:
        r = check_linear_air(T)
        print("T=%2d ell=%4d | #lam with lam^T=1: %2d | dim(cyclic, lam^T=1)=%s  "
              "dim(cyclic, else)=%s | dim(last row excluded, ALL lam)=%s"
              % (r["T"], r["ell"], r["n_lam_with_lamT1"],
                 r["dim_cyc_when_lamT_eq_1"], r["dim_cyc_otherwise"], r["dim_open_all"]))
    print()
    print("VERDICT (2): imposed on ALL of <g>, the uniform linear AIR has a 1-dimensional")
    print("  solution space and only for lam^T = 1 -- the solutions are EXACTLY the")
    print("  characters of the trace domain, so the constraint IS a spectral (band)")
    print("  selection.  With the last row excluded -- the deployed divisor -- the")
    print("  solution space is 1-dimensional for EVERY lam (the trace is free at t=0 and")
    print("  propagated), so no lam is excluded and no spectral condition survives.")
    print()

    print("=" * 78)
    print("(3) blowup 2 (the prize's rate 1/2): the constraint sector IS the odd sector")
    print("=" * 78)
    for T in [2, 4, 8, 16]:
        r = check_blowup_two(T)
        print("n=%3d T=%3d | ker(pushforward) dim=%3d  antisym dim=%3d  antisym<=ker=%s  equal=%s"
              % (r["n"], r["T"], r["kernel_dim"], r["antisym_dim"],
                 r["antisym_in_kernel"], r["equal"]))
    print()
    print("VERDICT (3): at blowup 2 the pushforward is the two-term fold transfer and its")
    print("  kernel is exactly the anti-symmetric sector under j -> j + T -- the sector")
    print("  R35's fold DISCARDS (T*T = 2 P_even, ker T = odd).")
    print()

    print("=" * 78)
    print("(4) the price of escaping R29's vicious circularity (proven-mode instantiation)")
    print("=" * 78)
    print("%8s %10s %10s %14s %14s %8s" % ("rho", "d_Johnson", "d_capacity",
                                           "bits/query(J)", "bits/query(cap)", "ratio"))
    for rho in [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 16),
                Fraction(127, 256)]:
        dj, dc, bj, bc, rat = soundness_price(float(rho))
        print("%8s %10.4f %10.4f %14.4f %14.4f %8.4f"
              % (rho, dj, dc, bj, bc, rat))
    print()
    print("VERDICT (4): the ratio is EXACTLY 2 at every rate, because")
    print("  1 - d_Johnson = sqrt(rho)  and  1 - d_capacity = rho,")
    print("  so the per-query exponent halves.  Escaping the circularity by")
    print("  instantiating the certifying STARK in proven (Johnson) mode costs exactly")
    print("  a factor 2 in queries, at every rate, for any target soundness.")
    print("  At 128 bits and rho = 1/2: 128 queries (conjectured) vs 256 (proven).")
