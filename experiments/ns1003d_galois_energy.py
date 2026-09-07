#!/usr/bin/env python3
"""NS1003 §32 — the archimedean face: the Galois energy of a record, safety(2) in five
lines, and the quadratic fold identity.

(a) Galois energy identity.  For T a multiset in Z/n (n = 2^m) and N_j(v) the number of
    j-subsets of T with sum v,

        sum_{u in (Z/n)^*} |sigma_u(e_j(T))|^2 = (n/4) sum_v (N_j(v) - N_j(v+n/2))^2
                                               = (n/2) (R_j - R'_j),

    R_j  = #{(A,B) : |A|=|B|=j, sum A = sum B},
    R'_j = #{(A,B) : |A|=|B|=j, sum B - sum A = n/2}.
    So the Galois MEAN of |e_j|^2 is exactly R_j - R'_j, and O026 §99 says precisely
    R_j > R'_j for fold-injective T.  Computed exactly via
    sum_u |sigma_u(x)|^2 = Tr(x conj x) = (n/2) c_0(x conj x).

(b) Galois closure.  e_j(T) = 0  =>  e_j(T^u) = 0 for every odd u: vanishing is a property
    of the whole dilation orbit.

(c) safety(2), archimedean, uniform in n, no enumeration:
        e_2(T) = 0  <=>  p_2 = e_1^2  <=>  e_1(T)^2 = e_1(2T).
    For pair-free T the fold 2T is a SET of k >= 2 distinct roots of unity, so
    |sigma_u(e_1(2T))| < k at EVERY place, whence |sigma_u(e_1(T))|^2 < k for all u and the
    Galois mean of |e_1(T)|^2 is < k.  But (a) with j = 1 gives that mean EXACTLY k for
    pair-free T (Ramanujan sums: c_n(d) = 0 unless d in {0, n/2}).  Contradiction.
    This settles exactly the case (k,j) = (4,2) that §29's ramified ladder leaves undecided
    at n = 16 -- the two faces are complementary.

(d) The quadratic fold identity.  E_T(X)E_T(-X) = F(X^2), F(Y) = prod_s (1 - zeta^{2s}Y),
    i.e.   sum_{i=0}^{2j} (-1)^i e_i(T) e_{2j-i}(T) = (-1)^j e_j(2T).
    Consequence: a gap e_{g+1} = ... = e_{g+L} = 0 makes the product vanish in degrees
    2g+1 .. g+L (because e_0 = 1), so the FOLD 2T has a gap in Y-degrees
    ceil((2g+1)/2) .. floor((g+L)/2) -- a conductor descent that preserves |T|.

Runtime: about 4 minutes.
"""
from itertools import combinations
import random


def ring(n):
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < e:
                            r[k] += ai * bj
                        else:
                            r[k - e] -= ai * bj
        return r

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def zeta(s):
        s %= n
        r = [0] * e
        if s < e:
            r[s] = 1
        else:
            r[s - e] = -1
        return r

    def conj(a):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                j = (-i) % n
                if j < e:
                    r[j] += ai
                else:
                    r[j - e] -= ai
        return r

    one = [0] * e
    one[0] = 1
    return e, mul, add, zeta, conj, one


def esym(T, n, R):
    e, mul, add, zeta, conj, one = R
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E


def gaps(E, e):
    z = [x == [0] * e for x in E]
    out = []
    i = 0
    while i < len(z):
        if z[i]:
            j = i
            while j < len(z) and z[j]:
                j += 1
            out.append((i - 1, j - i))
            i = j
        else:
            i += 1
    return out


def main():
    for n in (8, 16):
        R = ring(n)
        e, mul, add, zeta, conj, one = R
        zero = [0] * e
        bad_energy = bad_fold = bad_gal = bad_mean = 0
        checks = 0
        pf = e2zero = 0
        foldgap_checked = foldgap_bad = 0
        for mask in range(1, 1 << n):
            T = [i for i in range(n) if mask >> i & 1]
            k = len(T)
            E = esym(T, n, R)

            # (a)
            for j in range(k + 1):
                lhs = (n // 2) * mul(E[j], conj(E[j]))[0]
                N = {}
                for A in combinations(T, j):
                    N[sum(A) % n] = N.get(sum(A) % n, 0) + 1
                rhs = (n // 4) * sum((N.get(v, 0) - N.get((v + n // 2) % n, 0)) ** 2
                                     for v in range(n))
                Rj = sum(c * c for c in N.values())
                Rpj = sum(N.get(v, 0) * N.get((v + n // 2) % n, 0) for v in range(n))
                if lhs != rhs or lhs != (n // 2) * (Rj - Rpj):
                    bad_energy += 1
                checks += 1

            # (b)
            for u in range(1, n, 2):
                Eu = esym([(u * s) % n for s in T], n, R)
                for j in range(k + 1):
                    if (E[j] == zero) != (Eu[j] == zero):
                        bad_gal += 1

            # (d) identity, and its gap consequence
            E2 = esym([(2 * s) % n for s in T], n, R)
            for j in range(k + 1):
                acc = [0] * e
                for i in range(0, 2 * j + 1):
                    if i <= k and 0 <= 2 * j - i <= k:
                        t = mul(E[i], E[2 * j - i])
                        acc = add(acc, [-x for x in t] if i % 2 else t)
                tgt = E2[j] if j % 2 == 0 else [-x for x in E2[j]]
                if acc != tgt:
                    bad_fold += 1
            g2 = gaps(E2, e)
            for (g, L) in gaps(E, e):
                lo, hi = 2 * g + 1, g + L
                ylo, yhi = (lo + 1) // 2, hi // 2
                if yhi < ylo:
                    continue
                foldgap_checked += 1
                if not any(gg + 1 <= ylo and gg + LL >= yhi for (gg, LL) in g2):
                    foldgap_bad += 1

            # (c)
            if k >= 2 and not any(((s + n // 2) % n) in T for s in T):
                pf += 1
                if E[1] != zero:
                    mean = mul(E[1], conj(E[1]))[0]      # = (1/(n/2)) sum_u |sigma_u e_1|^2
                    if mean != k:
                        bad_mean += 1
                if E[2] == zero:
                    e2zero += 1

        print(f"n={n:2d}: (a) {checks} energy checks, failures={bad_energy}; "
              f"(b) Galois-closure failures={bad_gal}; "
              f"(d) fold-identity failures={bad_fold}, fold-gap predictions "
              f"{foldgap_checked} checked / {foldgap_bad} failed")
        print(f"      (c) {pf} pair-free sets with k>=2: Galois mean of |e_1|^2 differs "
              f"from k in {bad_mean} cases; sets with e_2 = 0: {e2zero}")
        assert (bad_energy, bad_gal, bad_fold, foldgap_bad, bad_mean, e2zero) == (0,) * 6

    # (c) at larger conductors, on samples
    for n in (32, 64):
        R = ring(n)
        e, mul, add, zeta, conj, one = R
        random.seed(13 if n == 32 else 17)
        bad = 0
        cnt = 0
        for _ in range(3000 if n == 32 else 600):
            k = random.randint(2, 12)
            T = random.sample(range(n), k)
            if any(((s + n // 2) % n) in T for s in T):
                continue
            cnt += 1
            E = esym(T, n, R)
            if mul(E[1], conj(E[1]))[0] != k:
                bad += 1
            if E[2] == [0] * e:
                bad += 1
        print(f"n={n:2d}: {cnt} random pair-free sets: mean|e_1|^2 = k and e_2 != 0 "
              f"failures={bad}")
        assert bad == 0

    print("\nPASS — NS1003 §32 (a),(b),(c),(d).  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
