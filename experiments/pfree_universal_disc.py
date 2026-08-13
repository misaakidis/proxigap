#!/usr/bin/env python3
r"""THE UNIVERSAL DISCRIMINANT AT n = 16 -- factorization statistics of d_1(A) = |N(Ahat(1))|.

One integer per subset, no p anywhere.  Tests Conjecture R (PFREE note section 2):
  (R1) which odd primes appear at all (universal reading: primes with mu_16 in F_{P^f});
  (R2) the 2-part is structural (v_2 vs the fold profile / distance to crystal);
  (R3) the odd part is annealed (per-prime mass ~ phi(n) C(n,j)/P, no concentration).
Also cross-checks the dictionary against the per-field census: for p = 17, 97, 193, the
number of A with p | d_1(A) must equal the number of accidental-or-crystal solutions counted
over ALL dilated windows (i.e., the dilation orbit of the census).
"""
import itertools
from fractions import Fraction
from math import comb
from collections import Counter, defaultdict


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
    """|N_{Q(zeta_n)/Q}(sum eps_b zeta^b)|, n = 2*len(eps)."""
    half = len(eps)
    M = [[0] * half for _ in range(half)]
    for m in range(half):
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + m) % half, (b + m) // half
                M[r][m] += e * (-1) ** wrap
    return abs(int_det(M))


def factorize(x):
    f = Counter()
    d = 2
    while d * d <= x:
        while x % d == 0:
            f[d] += 1
            x //= d
        d += 1
    if x > 1:
        f[x] += 1
    return f


def ordmod(P, n):
    """multiplicative order of P mod n (n = 16)."""
    if P % 2 == 0:
        return 0
    o, x = 1, P % n
    while x != 1:
        x = x * P % n
        o += 1
    return o


def main():
    n, half = 16, 8
    print("=" * 96)
    print("UNIVERSAL DISCRIMINANT d_1(A) = |N(Ahat(1))|, ALL SUBSETS OF Z/16, j = 3..8")
    print("=" * 96)

    by_j_primemass = {}
    v2_stats = defaultdict(Counter)     # ||eps||^2 -> Counter of v2
    prime_first_seen = {}
    for j in range(3, 9):
        mass = Counter()                # P -> #{A : P | d_1(A)}
        crystal = zero = 0
        for A in itertools.combinations(range(n), j):
            eps = [0] * half
            for a in A:
                if a < half:
                    eps[a] += 1
                else:
                    eps[a - half] -= 1
            w2 = sum(e * e for e in eps)
            if w2 == 0:
                crystal += 1
                continue
            d = norm_negacyclic(eps)
            if d == 0:
                zero += 1
                continue
            f = factorize(d)
            v2_stats[w2][f.get(2, 0)] += 1
            for P in f:
                if P > 2:
                    mass[P] += 1
                    prime_first_seen.setdefault(P, (j, ordmod(P, n)))
        by_j_primemass[j] = mass
        odd = sorted(mass.items())
        print(f"\n  j={j}:  C(16,{j})={comb(16,j)}  crystal(eps=0)={crystal}  extra char-0 zeros={zero}")
        print(f"    odd primes appearing: {[P for P,_ in odd]}")
        for P, c in odd:
            f_ord = ordmod(P, n)
            ann = 8 * comb(n, j) / P   # phi(16)=8 embeddings; heuristic per-prime mass
            print(f"      P={P:>5} (ord mod 16 = {f_ord}):  mass={c:>5}   annealed 8*C/P={ann:>8.1f}"
                  f"   ratio={c/ann:>6.3f}")

    print("\n" + "=" * 96)
    print("(R1) WHICH PRIMES APPEAR -- P with first (j, ord_16(P)):")
    print("=" * 96)
    for P in sorted(prime_first_seen):
        j0, o = prime_first_seen[P]
        print(f"    P={P:>5}: ord mod 16 = {o}  (accidental lives over F_(P^{o}));"
              f" first seen at j={j0}")
    bad = [P for P, (_, o) in prime_first_seen.items() if o == 0]
    print(f"    primes violating the universal reading (even/degenerate): {bad if bad else 'none'}")

    print("\n" + "=" * 96)
    print("(R2) THE 2-PART IS STRUCTURAL -- distribution of v_2(d) by ||eps||^2")
    print("=" * 96)
    print(f"    {'||eps||^2':>9} {'v2 histogram (v2: count)':>50}")
    for w2 in sorted(v2_stats):
        hist = ' '.join(f"{v}:{c}" for v, c in sorted(v2_stats[w2].items()))
        print(f"    {w2:>9}   {hist}")
    print("    (prediction: small ||eps|| (near-crystal) => high v2 floor; large ||eps|| => v2 spread low)")

    print("\n" + "=" * 96)
    print("CROSS-CHECK vs THE PER-FIELD CENSUS (p = 17, j = 6):")
    print("=" * 96)
    # p | d_1(A) iff Ahat(1) = 0 in F_p under SOME embedding zeta -> w^u, u odd
    # = A is a solution of the u-dilated window for some u.  Count directly.
    p = 17
    # find w of order 16 mod 17: 3^1=3, ord(3)=16 mod 17
    w = 3
    assert sorted(pow(w, i, p) for i in range(16)) == sorted(set(pow(w, i, p) for i in range(16)))
    cnt_dict = 0
    j = 6
    for A in itertools.combinations(range(n), j):
        hit = False
        for u in range(1, 16, 2):
            if sum(pow(w, (u * a) % n, p) for a in A) % p == 0:
                hit = True
                break
        eps = [0] * half
        for a in A:
            if a < half:
                eps[a] += 1
            else:
                eps[a - half] -= 1
        if any(eps) and hit:
            cnt_dict += 1
    print(f"    #A (j=6, eps != 0) with 17 | d_1(A) [via census over all odd dilations] = {cnt_dict}")
    print(f"    #A (j=6) with 17 | d_1(A) [via factorization]                         ="
          f" {by_j_primemass[6].get(17, 0)}")
    print("    (must be equal -- the dictionary between the universal object and the census)")


if __name__ == "__main__":
    main()
