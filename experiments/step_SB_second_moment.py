#!/usr/bin/env python3
r"""ATTACK ON S-B (the char-p descent), via the second moment.

S-B:  #{A subset mu_n : |A| = j, Ahat(i) = 0 mod p for i <= h}
      <= poly(n) * max(1, C(n,j)/p^h)   +  (the char-0 solutions).

THREE THINGS THIS SCRIPT ESTABLISHES.

(1) THE SECOND MOMENT DECOMPOSES EXACTLY.  With
        R := #{(A,A') : |A|=|A'|=j, Ahat(i) = A'hat(i) for i = 1..h}
    and D := 1_A - 1_A' in {-1,0,1}^n (necessarily balanced, u plus and u minus),
        R = sum_u W(u) * C(n-2u, j-u),      W(u) := #{such D with Dhat(i)=0, i=0..h}.
    Dhat(i) = 0 for i = 0..h says exactly that D is orthogonal to RS[degrees 0..h],
    i.e. D lies in the DUAL MDS code of minimum distance h+2, so u >= (h+2)/2.

(2) THEOREM A EXTENDS FROM INDICATORS TO BOUNDED INTEGER-VALUED FUNCTIONS.  The
    Z-basis proof never used 0/1: for any D : Z/n -> Z with Dhat(1) = 0 in C we get
    D(e) = D(e+n/2) for all e, and the descent is unchanged.  Hence in char 0 the
    second moment's summands are coset-structured too, and M | wt(D).

(3) THE REAL CONTENT OF S-B, AT h = 1, IS A SIGNED-SUBSET-SUM COUNT FOR THE SUBGROUP.
    Reducing in the Z-basis {zeta^e}_{e<n/2} of Z[zeta_{2^b}] (zeta^{n/2} = -1),
        Ahat(1) = sum_{a in A} w^a = sum_{e < n/2} eps_e w^e,   eps_e := 1_A(e) - 1_A(e+n/2),
    so eps ranges over {-1,0,1}^{n/2} and
        char-0 solutions  <=>  eps = 0,
        ACCIDENTAL solutions  <=>  eps != 0  with  sum_e eps_e w^e = 0 in F_p.
    THEREFORE:  S-B at h=1 is EXACTLY the statement that the multiplicative subgroup
    {w^e}_{e < n/2} has few nontrivial SIGNED vanishing subset sums mod p -- the same
    object [KKH26] Lemma 1 bounds from the other side ("many DISTINCT sums"), and the
    same object as [BCHKS25] Conjecture 1.12's E^{(+l)}.
"""
import itertools
from math import comb
import sys


def primitive_root(q):
    m, fac = q - 1, []
    d = 2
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


def root_of_order(p, n):
    return pow(primitive_root(p), (p - 1) // n, p)


# ---------------------------------------------------------------- (1)+(2)
def second_moment(n, p, w, j, h):
    """Exact R and its decomposition by u = |A \\ A'|."""
    half = n // 2
    # W(u): D in {-1,0,1}^n, u plus / u minus, Dhat(i) = 0 mod p for i = 1..h
    W = {}
    Wc0 = {}          # of those, how many vanish in CHAR 0 (coset-structured)
    for supp_p in itertools.combinations(range(n), 0):
        pass
    # enumerate D by choosing the plus-set and minus-set
    for u in range(0, n // 2 + 1):
        cnt = cnt0 = 0
        for P in itertools.combinations(range(n), u):
            rest = [x for x in range(n) if x not in P]
            for M_ in itertools.combinations(rest, u):
                ok = True
                for i in range(1, h + 1):
                    s = sum(pow(w, (i * a) % n, p) for a in P) \
                        - sum(pow(w, (i * a) % n, p) for a in M_)
                    if s % p:
                        ok = False
                        break
                if not ok:
                    continue
                cnt += 1
                # char-0 test in Z[zeta] = Z[x]/(x^{n/2}+1)
                z0 = True
                for i in range(1, h + 1):
                    c = [0] * half
                    for a in P:
                        e = (i * a) % n
                        c[e % half] += 1 if e < half else -1
                    for a in M_:
                        e = (i * a) % n
                        c[e % half] -= 1 if e < half else -1
                    if any(c):
                        z0 = False
                        break
                if z0:
                    cnt0 += 1
        if cnt:
            W[u], Wc0[u] = cnt, cnt0
        if u > 0 and n - 2 * u < 0:
            break
    R = sum(W[u] * comb(n - 2 * u, j - u) for u in W if 0 <= j - u <= n - 2 * u)
    R0 = sum(Wc0[u] * comb(n - 2 * u, j - u) for u in Wc0 if 0 <= j - u <= n - 2 * u)
    return R, R0, W, Wc0


# ---------------------------------------------------------------- (3)
def signed_subset_sums(n, p, w):
    """#{eps in {-1,0,1}^{n/2} : sum_e eps_e w^e = 0 in F_p}, and the nonzero ones."""
    half = n // 2
    pw = [pow(w, e, p) for e in range(half)]
    tot = 0
    for eps in itertools.product((-1, 0, 1), repeat=half):
        if sum(e * v for e, v in zip(eps, pw)) % p == 0:
            tot += 1
    return tot, tot - 1          # (all, nontrivial)


def count_h1(n, p, w, j):
    """Exact #{A : |A|=j, Ahat(1)=0 mod p} and the char-0 subcount."""
    tot = tot0 = 0
    half = n // 2
    for A in itertools.combinations(range(n), j):
        s = sum(pow(w, a, p) for a in A) % p
        if s:
            continue
        tot += 1
        S = set(A)
        if all(((a + half) % n) in S for a in A):
            tot0 += 1
    return tot, tot0


def main():
    n = 16
    print("=" * 78)
    print("(3)  S-B AT h = 1  IS A SIGNED-SUBSET-SUM COUNT FOR THE SUBGROUP")
    print("=" * 78)
    print("  eps_e := 1_A(e) - 1_A(e+n/2) in {-1,0,1}^{n/2};  Ahat(1) = sum_e eps_e w^e.")
    print("  char-0 solutions <=> eps = 0.   ACCIDENTAL <=> eps != 0 and the sum vanishes.\n")
    print(f"  {'p':>6} {'#eps!=0 with sum=0':>19} {'annealed 3^(n/2)/p':>19}"
          f" {'j':>3} {'N':>5} {'N_0':>5} {'N_acc':>6}")
    for p in (17, 97, 193, 641, 1153, 3169):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        allsum, nz = signed_subset_sums(n, p, w)
        ann = 3 ** (n // 2) / p
        for j in (6, 8):
            N, N0 = count_h1(n, p, w, j)
            print(f"  {p:>6} {nz:>19} {ann:>19.2f} {j:>3} {N:>5} {N0:>5} {N-N0:>6}")
    print("\n  ==> N_acc > 0  IFF  the subgroup has a nontrivial signed vanishing subset")
    print("      sum mod p.  This is [KKH26] Lemma 1's object, counted instead of")
    print("      separated:  KKH need MANY DISTINCT sums (attack); S-B needs FEW")
    print("      COINCIDENCES (bound).  Same additive-combinatorics question.")

    print("\n" + "=" * 78)
    print("(1)+(2)  THE SECOND MOMENT, EXACTLY, AND ITS CHAR-0 PART")
    print("=" * 78)
    for p in (97, 1153):
        w = root_of_order(p, n)
        for (j, h) in ((8, 1), (8, 2)):
            R, R0, W, Wc0 = second_moment(n, p, w, j, h)
            diag = comb(n, j)
            ann_off = (comb(n, j) ** 2 - comb(n, j)) / p ** h
            print(f"\n  p={p} j={j} h={h}:")
            print(f"     R (exact)                = {R}")
            print(f"     diagonal C(n,j)          = {diag}")
            print(f"     annealed off-diag        = {ann_off:.1f}")
            print(f"     char-0 part of R         = {R0}")
            print(f"     R - diag - char0 excess  = {R - diag - (R0 - diag)}")
            print(f"     weights u -> (W, W_char0): "
                  f"{ {u: (W[u], Wc0[u]) for u in sorted(W)} }")
            print(f"     MDS floor: nonzero D needs u >= (h+2)/2 = {(h+2)/2}"
                  f"  -> observed min u>0: {min([u for u in W if u>0], default=None)}")


if __name__ == "__main__":
    main()
