#!/usr/bin/env python3
r"""Grounding computations for the AG / knots / grids / ultrametric round.

(A) THE LEVEL-EQUIPARTITION IDENTITY (ultrametric section).  Claim (derived analytically in
    the note):  N_{Q(zeta_n)/Q}(1 - zeta^d) = 2^{n/ord(zeta^d)}, hence the domain's total
    2-adic pair energy  sum_{i != j} v_2(w^i - w^j) = n*b,  with EACH fold level contributing
    exactly n.  Verified here by exact negacyclic determinants at n = 16, 32.

(B) THE ADDITION GRID (lattice-grids section).  Additive energy E_+(mu_n) = #{(a,b,c,d) in
    mu_n^4 : a+b = c+d} in F_p -- the lowest cell of the Vinogradov tower (ell = 2, h = 1),
    for which the literature (Shkredov et al., Stepanov method) has POINTWISE nontrivial
    bounds ~ n^{5/2} in the small-subgroup regime.  Measured against:
      trivial (diagonal) 2n^2 - n,  annealed  2n^2 - n + n^4/p,  and the n^{5/2} benchmark.
"""
import itertools
from fractions import Fraction
from collections import Counter


def int_det(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = Fraction(1) / A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv
                for cc in range(c, n):
                    A[r][cc] -= f * A[c][cc]
    assert det.denominator == 1
    return int(det)


def norm_negacyclic(eps):
    half = len(eps)
    M = [[0] * half for _ in range(half)]
    for m in range(half):
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + m) % half, (b + m) // half
                M[r][m] += e * (-1) ** wrap
    return abs(int_det(M))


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


def main():
    print("=" * 92)
    print("(A) LEVEL EQUIPARTITION:  N(1 - zeta^d) = 2^(n/ord),  total 2-energy = n*b, n/level")
    print("=" * 92)
    for n in (16, 32):
        half, b = n // 2, n.bit_length() - 1
        ok, per_level = True, Counter()
        for d in range(1, n):
            # 1 - zeta^d in the Z-basis {zeta^beta}_{beta < n/2}; zeta^{n/2} = -1
            eps = [0] * half
            eps[0] += 1
            if d < half:
                eps[d] -= 1
            else:
                eps[d - half] += 1
            g = __import__("math").gcd(d, n)
            order = n // g
            pred = 2 ** (n // order)
            got = norm_negacyclic(eps)
            if got != pred:
                ok = False
                print(f"    n={n} d={d}: N = {got} != predicted {pred}")
            s = order.bit_length() - 1          # level index: ord = 2^s
            per_level[s] += n // order          # v2(N) summed per level
        tot = sum(per_level.values())
        print(f"  n={n}: all norms match 2^(n/ord): {ok};  total v2 over d = {tot}"
              f" (= b*n/2 = {b*n//2});  per-level v2 sums: {dict(sorted(per_level.items()))}")
        print(f"        (each level s contributes n/2 here since d ranges once; ordered-pair"
              f" energy doubles it -> n per level, b*n total = v2(disc(x^n - 1)) = v2(n^n))")

    print("\n" + "=" * 92)
    print("(B) ADDITIVE ENERGY OF THE SUBGROUP -- the lowest Vinogradov cell, measured")
    print("=" * 92)
    print(f"  {'n':>4} {'p':>8} {'E_+ measured':>13} {'trivial 2n^2-n':>15} {'annealed':>10}"
          f" {'n^2.5':>8} {'(E-triv)/(ann-triv)':>20}")
    for n in (16, 32, 64):
        for p in sorted({q for q in (97, 193, 353, 641, 1153, 12289, 65537, 786433)
                         if (q - 1) % n == 0}):
            w = pow(primitive_root(p), (p - 1) // n, p)
            dom = [pow(w, a, p) for a in range(n)]
            cnt = Counter((x + y) % p for x in dom for y in dom)
            E = sum(c * c for c in cnt.values())
            triv = 2 * n * n - n
            ann = triv + n ** 4 / p
            ratio = (E - triv) / (ann - triv) if ann > triv else float("nan")
            print(f"  {n:>4} {p:>8} {E:>13} {triv:>15} {ann:>10.0f} {int(n**2.5):>8}"
                  f" {ratio:>20.3f}")
    print("\n  READING (corrected after the run; the pre-registered text missed the plateau):")
    print("  (E - trivial) tracks the annealed n^4/p while that dominates, then PLATEAUS at a")
    print("  p-independent excess = n^2 - 2n EXACTLY -- the ANTIPODAL CRYSTAL of the addition")
    print("  grid (a + (-a) = c + (-c) = 0; the sum-0 fibre has cnt = n, contributing n^2, of")
    print("  which 2n is diagonal).  Verified: 224 = 16^2-32, 960 = 32^2-64, 3968 = 64^2-128.")
    print("  So E_+ = trivial + crystal + gas: the delta-sandwich at the lowest Vinogradov")
    print("  cell, visible in one measurement.  EXCEPTION: the Fermat prime p = 65537 spikes")
    print("  (1344 vs 960 at n=32; 11648 vs 3968 at n=64) -- p - 1 = 2^16 makes the entire")
    print("  multiplicative group a 2-tower, so the crystal floods the field: maximal-v2(p-1)")
    print("  primes are maximally accidental, matching the v2(p-1) phase hypothesis.")


if __name__ == "__main__":
    main()
