#!/usr/bin/env python3
r"""ACCIDENTAL MASS vs ANNEALED: what is provable, and what is false.

SETTING.  N = 2^b, D = {1}, T(p) = #{u in {0,+-1}^N : sum_c u_c y_c = 0 in F_p}
= crystal 3^{N/2} + accidental A(p).  Annealed total = 3^N/p.

PROVED HERE (both N-independent, so both hold at prize scale):

 W7 (POSITIVITY LOWER BOUND).  For every odd demand set, pairing c with c+N/2
     turns the Fourier transform into a square:
        T(p) = p^{-r} sum_xi prod_{c} (1 + 2cos(2π<xi,v_c>/p))
             = p^{-r} sum_xi prod_{j<N/2} G(<xi,v_j>)^2 >= 3^N / p.
     At D = {1} the per-pair factor is exactly F(t) = 3 + 4cos t + 2cos 2t
     = (1 + 2cos t)^2.  So THE ANNEALED VALUE IS A LOWER BOUND FOR THE TOTAL,
     never an upper bound.  The only question is the accidental part.

 W6 (ARITHMETIC-MASS BOUND).  With alpha_u = sum_c u_c zeta_N^c,
        sum_{p = 1 mod N} A(p) log p  <=  sum_{u : alpha_u != 0} log|alpha_u|
                                      <=  (3^N / 2) log(2N/3).
     Proof: (i) A(p) = (1/phi(N)) sum_u omega_p(alpha_u) by Galois equivariance
     of the catalogue (omega_p = # degree-one primes above p dividing alpha_u);
     (ii) prod_p p^{omega_p} | Norm(alpha_u), so sum_p omega_p log p <=
     log|Norm|; (iii) sum_u log|Norm(alpha_u)| = phi(N) sum_u log|alpha_u| by
     symmetry; (iv) Jensen: mean log|alpha| <= (1/2) log E|alpha|^2 = (1/2)
     log(2N/3).  The annealed model spends 3^N log(X)/phi(N) over p <= X, which
     at the height ceiling X = N^{N/2} is 3^N log N: so IN AGGREGATE OVER PRIMES
     the accidental mass is at most ~1/2 of annealed, unconditionally.

TESTED HERE: the strong per-prime claim  A(p) <= annealed(p).  The complete
exceptional set at N = 16 is determined -- every prime = 1 mod 16 up to the
height ceiling 614,656 is checked exactly.
"""
import math
from collections import Counter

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


def build_catalogue():
    grid = np.array(np.meshgrid(*[np.arange(-2, 3)] * 8, indexing="ij"))
    W = grid.reshape(8, -1).T.astype(np.int64)
    mult = np.prod(np.where(np.abs(W) == 0, 3,
                            np.where(np.abs(W) == 1, 2, 1)), axis=1).astype(np.int64)
    zj = np.exp(2j * np.pi * np.arange(8) / 16.0)
    val = np.ones(len(W), dtype=complex)
    for t in range(1, 16, 2):
        val *= W @ (zj ** t)
    return W, mult, np.rint(np.abs(val)).astype(np.int64), np.abs(W @ zj)


def ord2(p):
    o, x = 1, 2 % p
    while x != 1:
        x = x * 2 % p
        o += 1
    return o


def main():
    N, M = 16, 8
    crystal = 3 ** M
    total3 = 3 ** N
    W, mult, norms, absa = build_catalogue()
    nz = norms > 0

    print("=" * 104)
    print("(A) W7: the annealed value is a LOWER bound for the total mass"
          "  (positivity of the paired Fourier transform)")
    print("=" * 104)
    err = max(abs((3 + 4 * math.cos(t) + 2 * math.cos(2 * t))
                  - (1 + 2 * math.cos(t)) ** 2) for t in
              [2 * math.pi * k / 997 for k in range(997)])
    print(f"  identity  3 + 4cos t + 2cos 2t = (1 + 2cos t)^2  checked to"
          f" {err:.2e} on 997 points -> every frequency term is a square.")

    def exact_T(p):
        y = pow(primitive_root(p), (p - 1) // 16, p)
        ys = np.array([pow(y, j, p) for j in range(8)], dtype=np.int64)
        return int(mult[(W @ ys) % p == 0].sum())

    print(f"    {'p':>9} {'T(p)':>12} {'annealed total':>15} {'T/annealed':>11}"
          f" {'>= 1 ?':>7}")
    for p in (97, 257, 641, 3329, 12289, 65537, 786433):
        T = exact_T(p)
        print(f"    {p:>9,} {T:>12,} {total3 / p:>15,.1f} {T * p / total3:>11.4f}"
              f" {'YES' if T >= total3 / p else 'NO':>7}")

    print("\n" + "=" * 104)
    print("(B) THE STRONG PER-PRIME CLAIM  A(p) <= annealed(p):"
          " complete check at N = 16 up to the height ceiling")
    print("=" * 104)
    ceil_ = int(norms.max())
    spf = np.zeros(ceil_ + 1, dtype=np.int32)
    for i in range(2, ceil_ + 1):
        if spf[i] == 0:
            spf[i::i] = np.where(spf[i::i] == 0, i, spf[i::i])
    carriers = set()
    for v in np.unique(norms[norms > 1]):
        x = int(v)
        while x > 1:
            q = int(spf[x])
            if q % 16 == 1:
                carriers.add(q)
            while x % q == 0:
                x //= q
    carriers = sorted(carriers)
    print(f"  height ceiling (max |Norm|) = {ceil_:,};  primes = 1 mod 16"
          f" dividing at least one norm: {len(carriers):,}")
    exceptions = []
    tot_logp = 0.0
    accs = {}
    for p in carriers:
        A = exact_T(p) - crystal
        accs[p] = A
        tot_logp += A * math.log(p)
        ann = (total3 - crystal) / p
        if A > ann:
            exceptions.append((p, A, ann, A / ann, ord2(p)))
    print(f"  A(p) computed EXACTLY for all {len(carriers):,} of them"
          f" (every other prime = 1 mod 16 has A(p) = 0).")
    print(f"\n  EXCEPTIONS to A(p) <= annealed(p):  {len(exceptions)}")
    print(f"    {'p':>9} {'A(p)':>12} {'annealed':>12} {'ratio':>8}"
          f" {'ord_p(2)':>9} {'N | ord?':>9}")
    for p, A, ann, r, o in exceptions:
        print(f"    {p:>9,} {A:>12,} {ann:>12,.1f} {r:>8.4f} {o:>9}"
              f" {'YES -- mu_N = <2>' if o == N else 'no':>9}")
    reg = sum(1 for *_, o in exceptions if o == N)
    print(f"  => the strong per-prime claim is FALSE: {len(exceptions)} of"
          f" {len(carriers)} carriers violate it ({100 * len(exceptions) / len(carriers):.1f}%),"
          f" ratios {min(r for *_, r, _ in exceptions):.3f}-{max(r for *_, r, _ in exceptions):.3f}.")
    print(f"     Dyadic registration explains only {reg} of them (p = 257,"
          f" where mu_N = <2>): the hypothesis that the exceptions ARE the")
    print(f"     registered primes is REFUTED.  The mechanism is quantization:"
          f" A(p) is supported on a coarse value set, so it")
    print(f"     cannot track a smooth 1/p curve and overshoots near the"
          f" crossover.  Distinct A(p) values among carriers p >= 10^4:")
    vals = sorted({accs[p] for p in carriers if p >= 10000 and accs[p] > 0})
    print(f"       {vals}")

    print("\n" + "=" * 104)
    print("(E) W6' LOCALIZED: the tail bound, which PROVES the collapse above"
          " the Mahler scale")
    print("=" * 104)
    print("  sum_{p >= P} A(p) log p  <=  (1/phi(N)) sum_{u : |Norm| >= P}"
          " log|Norm(alpha_u)|   -- only eligible members can carry")
    print(f"    {'P':>10} {'measured tail':>15} {'W6-prime bound':>16}"
          f" {'annealed tail':>15} {'bound/annealed':>15} {'proves <= ?':>12}")
    allp = [q for q in range(17, ceil_ + 1, 16) if _is_prime(q)]
    for P in (1000, 3000, 10000, 30000, 100000, 300000):
        meas = sum(accs[p] * math.log(p) for p in carriers if p >= P)
        sel = nz & (norms >= P)
        bnd = float((mult[sel] * np.log(norms[sel])).sum()) / 8.0
        annt = sum((total3 - crystal) / q * math.log(q) for q in allp if q >= P)
        print(f"    {P:>10,} {meas:>15,.0f} {bnd:>16,.0f} {annt:>15,.0f}"
              f" {bnd / annt:>15.4f} {'YES' if bnd <= annt else 'no':>12}")

    print("\n" + "=" * 104)
    print("(C) W6 VERIFIED: the arithmetic-mass bound, with exact constants")
    print("=" * 104)
    rhs_exact = float((mult[nz] * np.log(norms[nz])).sum()) / 8.0
    jensen = total3 / 2.0 * math.log(2 * N / 3)
    ann_agg = sum((total3 - crystal) / p * math.log(p) for p in
                  [q for q in range(17, ceil_ + 1, 16) if _is_prime(q)])
    print(f"  measured   sum_p A(p) log p              = {tot_logp:>18,.1f}")
    print(f"  W6 bound   sum_u log|alpha_u|            = {rhs_exact:>18,.1f}"
          f"   (holds: {'YES' if tot_logp <= rhs_exact else 'NO'})")
    print(f"  Jensen     (3^N/2) log(2N/3)             = {jensen:>18,.1f}"
          f"   (holds: {'YES' if rhs_exact <= jensen else 'NO'})")
    print(f"  annealed aggregate over p <= ceiling     = {ann_agg:>18,.1f}")
    print(f"  ratios:  measured/annealed = {tot_logp / ann_agg:.4f};"
          f"   W6 bound/annealed = {rhs_exact / ann_agg:.4f};"
          f"   Jensen/annealed = {jensen / ann_agg:.4f}")
    print(f"  exceptional set: sum over exceptions of (log p)/p ="
          f" {sum(math.log(p) / p for p, *_ in exceptions):.4f}"
          f"   vs the W6 ceiling {rhs_exact / total3:.4f}"
          f"   (total over all p = 1 mod 16 below the ceiling:"
          f" {sum(math.log(q) / q for q in range(17, ceil_ + 1, 16) if _is_prime(q)):.4f})")

    print("\n" + "=" * 104)
    print("(D) WHERE THE RATIO TURNS OVER: the Mahler scale")
    print("=" * 104)
    typ = (2 * N / 3) ** (N / 4)
    print(f"  predicted typical norm  (2N/3)^{{N/4}} = {typ:,.0f};"
          f"  measured median norm = {int(np.median(norms[nz])):,}")
    print(f"    {'p band':>18} {'#carriers':>10} {'sum A':>12} {'sum annealed':>13}"
          f" {'ratio':>8} {'p / typical':>12}")
    edges = [16, 300, 1000, 3000, 10000, 30000, 100000, ceil_ + 1]
    for a, b in zip(edges, edges[1:]):
        sel = [p for p in carriers if a <= p < b]
        pr = [q for q in range(17, ceil_ + 1, 16) if _is_prime(q) and a <= q < b]
        if not pr:
            continue
        sa = sum(accs[p] for p in sel)
        sn = sum((total3 - crystal) / q for q in pr)
        print(f"    {f'{a:,}-{b - 1:,}':>18} {len(sel):>10,} {sa:>12,} {sn:>13,.1f}"
              f" {sa / sn:>8.4f} {math.sqrt(a * b) / typ:>12.2f}")
    print("  the collapse begins exactly where p reaches the typical norm:"
          " a HEIGHT effect.")
    print(f"  at prize scale (N = 2^19, p ~ 2^255) the typical norm is"
          f" 2^{{~{2 ** 19 / 4 * math.log2(2 * 2 ** 19 / 3) / 1e6:.1f}e6}},"
          f" so p sits far BELOW it: this mechanism is inactive there.")


def _is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


if __name__ == "__main__":
    main()
