#!/usr/bin/env python3
"""Audit for section 13 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.

Guruswami-Wang linear-algebraic interpolation on the smooth domain, with
the shifts x -> gamma x that the domain provides (gamma in mu_N of order M).
Exact arithmetic over split primes F_p (p = 97, N = 16; p = 193, N = 32).

Claims asserted:

  1. Eigenvalue lemma.  For polynomials A_1..A_s over F_p, not all zero,
     the space of h with deg h < k and sum_i A_i(X) h(gamma^(i-1) X) = 0
     has dimension at most (s-1) * ceil(k/M).  Checked on random and on
     extremal choices; the bound is attained (equality cases listed).
  2. Shift cost.  For any agreement set A of size a and any gamma,
     |A_s| >= s*a - (s-1)*N where A_s = {x : gamma^i x in A, 0 <= i < s},
     with equality attained; and |A_s| = a when A is a union of cosets of
     <gamma>.
  3. Periodic reduction.  Writing f(X) = sum_{r<M} X^r f_r(X^M), the values
     of f on a coset x*mu_M determine (f_r(x^M))_r by an invertible M-point
     transform; so agreement of f and g on a union of c cosets of mu_M is
     agreement of all M components at c points of mu_(N/M).
  4. Interpolation dimension count.  With D = floor((N - k - s)/(s+1)) + 1
     a nonzero interpolant (A_0,...,A_s), deg A_0 <= D+k-1, deg A_i <= D,
     vanishing on all of mu_N exists for every received word tried.

Runtime: a few seconds.  Stdlib only.
"""
import random

PRIMES = {16: 97, 32: 193}


def root(N, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // N, p)
        if pow(z, N // 2, p) == p - 1:
            return z
    raise ValueError


def rank_mod(rows, p):
    rows = [r[:] for r in rows]
    rk, col, ncol = 0, 0, len(rows[0]) if rows else 0
    while rk < len(rows) and col < ncol:
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % p), None)
        if piv is None:
            col += 1
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
        col += 1
    return rk


def kernel_dim_shift_map(A, gamma, k, p):
    """dim of {h : deg h < k, sum_i A_i(X) h(gamma^(i-1) X) = 0}."""
    s = len(A)
    deg = max(len(a) for a in A) + k
    cols = []
    for j in range(k):                       # h = X^j
        v = [0] * deg
        for i, a in enumerate(A):
            c = pow(gamma, i * j, p)
            for t, at in enumerate(a):
                v[t + j] = (v[t + j] + at * c) % p
        cols.append(v)
    rows = [list(r) for r in zip(*cols)]     # deg x k
    return k - rank_mod(rows, p)


def check_eigenvalue_lemma(rng):
    worst_ratio, attained = 0, []
    for N, p in PRIMES.items():
        zeta = root(N, p)
        for M in [m for m in (2, 4, 8, 16, 32) if m <= N]:
            gamma = pow(zeta, N // M, p)
            for s in (2, 3, 4):
                for k in (N // 4, N // 2):
                    bound = (s - 1) * -(-k // M)
                    best = 0
                    for trial in range(40):
                        D = rng.randint(0, 3)
                        if trial < 10:
                            # extremal: constant A_i chosen so that
                            # B(y) = sum a_i y^(i-1) has s-1 roots among mu_M
                            roots = rng.sample(range(M), min(s - 1, M))
                            B = [1]
                            for r in roots:
                                y = pow(gamma, r, p)
                                B = [((B[i] if i < len(B) else 0)
                                      - y * (B[i - 1] if i > 0 else 0)) % p
                                     for i in range(len(B) + 1)]
                            A = [[B[i] if i < len(B) else 0] for i in range(s)]
                        else:
                            A = [[rng.randrange(p) for _ in range(D + 1)]
                                 for _ in range(s)]
                        if all(not any(a) for a in A):
                            continue
                        dim = kernel_dim_shift_map(A, gamma, k, p)
                        assert dim <= bound, (N, M, s, k, A, dim, bound)
                        best = max(best, dim)
                    if best == bound:
                        attained.append((N, M, s, k))
                    worst_ratio = max(worst_ratio, best / bound if bound else 0)
    return attained


def check_shift_cost(rng):
    for N in (16, 32):
        for _ in range(500):
            a = rng.randint(1, N)
            A = set(rng.sample(range(N), a))
            c = rng.randrange(1, N)              # gamma = zeta^c (exponents)
            for s in (2, 3, 4):
                As = [x for x in range(N)
                      if all((x + i * c) % N in A for i in range(s))]
                assert len(As) >= s * a - (s - 1) * N
        # equality: A = complement of an arithmetic progression with step c
        c, s = 1, 3
        A = set(range(N)) - set(range(0, N, 4))
        As = [x for x in range(N) if all((x + i * c) % N in A for i in range(s))]
        assert len(As) == s * len(A) - (s - 1) * N
        # invariance: union of cosets of <gamma> loses nothing
        M = 4
        c = N // M
        A = {x for x in range(N) if x % c in (0, 1)}
        As = [x for x in range(N) if all((x + i * c) % N in A for i in range(M))]
        assert len(As) == len(A)


def check_periodic_reduction(rng):
    for N, p in PRIMES.items():
        zeta = root(N, p)
        for M in (2, 4, 8):
            w = pow(zeta, N // M, p)
            for _ in range(30):
                k = N // 2
                f = [rng.randrange(p) for _ in range(k)]
                x = pow(zeta, rng.randrange(N), p)
                vals = [sum(c * pow(x * pow(w, l, p), t, p) for t, c in enumerate(f)) % p
                        for l in range(M)]
                comps = [sum(f[t] * pow(pow(x, M, p), (t - r) // M, p)
                             for t in range(r, k, M)) % p for r in range(M)]
                # vals_l = sum_r (x w^l)^r comps_r : invertible Vandermonde in w^l
                for l in range(M):
                    xl = x * pow(w, l, p) % p
                    assert vals[l] == sum(pow(xl, r, p) * comps[r]
                                          for r in range(M)) % p


def check_interpolation(rng):
    for N, p in PRIMES.items():
        zeta = root(N, p)
        dom = [pow(zeta, i, p) for i in range(N)]
        for s in (1, 2, 3):
            for gexp in (1, N // 4):
                gamma = pow(zeta, gexp, p)
                k = N // 4
                D = (N - k - s) // (s + 1) + 1
                u = {x: rng.randrange(p) for x in dom}
                rows = []
                for x in dom:
                    r = [pow(x, t, p) for t in range(D + k)]
                    for i in range(s):
                        ux = u[x * pow(gamma, i, p) % p]
                        r += [ux * pow(x, t, p) % p for t in range(D + 1)]
                    rows.append(r)
                unknowns = (D + k) + s * (D + 1)
                assert unknowns > N
                assert rank_mod(rows, p) < unknowns


def main():
    rng = random.Random(13)
    attained = check_eigenvalue_lemma(rng)
    assert attained
    print(f"1. kernel of h -> sum A_i(X) h(gamma^(i-1)X) has dim <= "
          f"(s-1)ceil(k/M) in every trial; equality attained in "
          f"{len(attained)} (N,M,s,k) settings, e.g. {attained[:3]}")
    check_shift_cost(rng)
    print("2. |A_s| >= s a - (s-1) N, with equality; no loss on unions of "
          "cosets of <gamma>")
    check_periodic_reduction(rng)
    print("3. values on a coset of mu_M = invertible transform of the M "
          "folded components")
    check_interpolation(rng)
    print("4. a nonzero interpolant exists at the stated degrees")
    print("PASS")


if __name__ == "__main__":
    main()
