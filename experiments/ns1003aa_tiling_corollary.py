#!/usr/bin/env python3
"""
NS1003 -- the Coven-Meyerowitz (T1) bookkeeping applied to subset-sum masks.

Frame (see notes/LITREVIEW_20260908_smooth_domain_broad.md section 1).  For a set
T subset of Z/n, n = 2^m, the j-subset-sum mask is

    A_j(x) = sum over S subset of T, |S| = j  of  x^{sum S},      A_j(1) = C(|T|, j),

a NON-NEGATIVE (not 0-1) mask.  Evaluating at a primitive 2^a-th root of unity gives the
record of the a-th fold of T:  A_j(zeta_{2^a}) = e_j(T mod 2^a) as a multiset.  Hence

    e_j(T mod 2^a) = 0   <=>   Phi_{2^a}(x) divides A_j(x),

which is "2^a is in S_{A_j}" in the notation of Coven-Meyerowitz (arXiv:math/9802122),
whose Lemma 1.1(4) gives Phi_{2^a}(1) = 2 for every a >= 1.  Distinct Phi_{2^a} are
distinct monic irreducibles, so their product divides A_j in Z[x] and evaluation at 1 gives

    COROLLARY.  If e_j(T mod 2^a) = 0 for r distinct levels a, then 2^r divides C(|T|, j).

r = 1 is NS1003 section 28(b) ("e_j(T) = 0 implies C(k,j) even").  This harness asserts the
corollary and reports the multiplicity histogram, showing r >= 2 and r = 3 actually occur
(so the statement has content beyond section 28(b)).  Validation only: the corollary is a
two-line consequence of unique factorisation in Z[x], proved in the note.
"""
import itertools, random, sys
from math import comb

def masks(T, n):
    """All j-subset-sum masks of T at once: masks[j][u] = #{S : |S| = j, sum S = u mod n}."""
    k = len(T)
    M = [[0] * n for _ in range(k + 1)]
    M[0][0] = 1
    for i, t in enumerate(T):
        for j in range(min(i + 1, k - 1), -1, -1):     # descend so each element is used once
            row, dst = M[j], M[j + 1]
            if any(row):
                for u, c in enumerate(row):
                    if c:
                        dst[(u + t) % n] += c
    return M

def vanishes(mask, n, a):
    """Is A_j(zeta_{2^a}) = 0 ?  Reduce exponents mod 2^a, then mod Phi_{2^a} = x^{2^{a-1}}+1."""
    p, L = 1 << a, 1 << (a - 1)
    v = [0] * L
    for u, c in enumerate(mask):
        if c:
            e = u % p
            if e < L: v[e] += c
            else:     v[e - L] -= c
    return not any(v)

def run(m, sets, label):
    n, viol, hist, checked = 1 << m, 0, {}, 0
    for T in sets:
        k = len(T)
        if k < 2: continue
        M = masks(T, n)
        for j in range(1, k):
            E = [a for a in range(1, m + 1) if vanishes(M[j], n, a)]
            checked += 1
            if E:
                r = len(E)
                hist[r] = hist.get(r, 0) + 1
                if comb(k, j) % (1 << r) != 0:
                    viol += 1
                    print(f"  VIOLATION n=2^{m} T={T} j={j} levels={E} C={comb(k,j)}")
    print(f"  {label}: {checked} (T,j) pairs, vanishing at r levels: "
          f"{dict(sorted(hist.items()))}, violations: {viol}")
    return viol, hist

def main():
    rng = random.Random(20260908)
    total_viol, all_hist = 0, {}

    # n = 8: exhaustive over all subsets
    subsets8 = [list(S) for r in range(2, 9) for S in itertools.combinations(range(8), r)]
    v, h = run(3, subsets8, "n=8 exhaustive")
    total_viol += v
    for r, c in h.items(): all_hist[r] = all_hist.get(r, 0) + c

    # n = 16, n = 32: samples
    for m, count in ((4, 3000), (5, 400)):
        n = 1 << m
        sets = []
        for _ in range(count):
            k = rng.randrange(2, n)
            sets.append(sorted(rng.sample(range(n), k)))
        v, h = run(m, sets, f"n={n} sample of {count}")
        total_viol += v
        for r, c in h.items(): all_hist[r] = all_hist.get(r, 0) + c

    assert total_viol == 0, "the (T1) corollary FAILED"
    assert max(all_hist) >= 3, "expected r >= 3 to occur (content beyond section 28(b))"
    assert all_hist.get(1, 0) > 0
    print(f"\ncombined multiplicity histogram: {dict(sorted(all_hist.items()))}")
    print("PASS")

if __name__ == "__main__":
    main()
