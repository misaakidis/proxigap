#!/usr/bin/env python3
"""NS1003 §30 — the gap-size bound and the defect count.

(G)  Gap-size theorem.  If E_T(X) = prod_{s in T}(1 + zeta^s X) has L consecutive
     vanishing coefficients, then L consecutive integers in [0, |T|] are non-submasks
     of k = |T|; equivalently

         L <= maxrun(k) := max{ 2^p - (k mod 2^p) - 1 : p a set bit of k }.

     Proof: NS1002 §28(b) (e_j = 0 => C(k,j) even) plus Lucas.  Verified here over ALL
     subsets of mu_8 and mu_16 and on 60000 random subsets of mu_32, with the tight
     cases enumerated.

(G1) The recursion   maxrun(Mc + q) = max( maxrun(q), M*(maxrun(c)+1) - q - 1 )
     for M = 2^mu and 0 <= q < M, c >= 1.

(G2) Defect corollary.  For every 2-power M, writing |T| = Mc + q with 0 <= q < M,
         q + L <= M * (maxrun(c) + 1) - 1.
     In particular if c is a Mersenne number 2^t - 1 (c = 1, 3, 7, 15, ... : T a single
     mu_M-coset plus fewer than M further points, or t such cosets)

         q + L <= M - 1,

     which is exactly the sharp shape  |defect| + gap = period - 1  that NS1002 §27(c)
     measured exhaustively.  The extremal families match on the nose: at n = 16 the
     tight cases are (k, L) = (9,6), (10,5), (11,4), (12,3) with multiplicities
     16, 56, 112, 140 = 2*C(8,d), d = 1,2,3,4 -- a mu_8-coset plus d free points.

     This is the UPPER bound on the defect that O026 §126(d)'s (S1-rec) has been
     missing; it is the third of the three pieces of (O2Z) named in NS1002 §27(d).

Runtime: about 2 minutes.
"""
import random
from math import comb


def maxrun(k):
    """Longest run of consecutive non-submasks of k inside [0, k]."""
    best, p, kk = 0, 0, k
    while kk:
        if kk & 1:
            best = max(best, (1 << p) - (k % (1 << p)) - 1)
        kk >>= 1
        p += 1
    return best


def ring(n):
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        t = i + j
                        if t < e:
                            r[t] += ai * bj
                        else:
                            r[t - e] -= ai * bj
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

    one = [0] * e
    one[0] = 1
    return e, mul, add, zeta, one


def records(T, n):
    e, mul, add, zeta, one = ring(n)
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E, e


def max_gap(T, n):
    E, e = records(T, n)
    zero = [0] * e
    best = cur = 0
    for x in E:
        cur = cur + 1 if x == zero else 0
        best = max(best, cur)
    return best


def main():
    # ---- (G) exhaustive / sampled
    from collections import Counter
    for n, exp_tight in ((8, {(6, 1): 12, (5, 2): 8, (2, 1): 4, (4, 3): 2, (8, 7): 1}),
                         (16, None)):
        viol = 0
        tight = Counter()
        for mask in range(1, 1 << n):
            T = [i for i in range(n) if mask >> i & 1]
            k = len(T)
            L = max_gap(T, n)
            if L > maxrun(k):
                viol += 1
            if L > 0 and L == maxrun(k):
                tight[(k, L)] += 1
        print(f"n={n:2d}  all {(1<<n)-1:5d} subsets: violations of L <= maxrun(|T|) = {viol}, "
              f"tight cases = {sum(tight.values())}")
        assert viol == 0
        if exp_tight is not None:
            assert dict(tight) == exp_tight, dict(tight)
        else:
            for kl, c in ((12, 3), 140), ((11, 4), 112), ((10, 5), 56), ((9, 6), 16):
                assert tight[kl] == c, (kl, tight[kl], c)
            print("      extremal families at n=16 (a mu_8-coset plus d free points, "
                  "d = 4,3,2,1):",
                  [(kl, tight[kl]) for kl in ((12, 3), (11, 4), (10, 5), (9, 6))])

    n = 32
    random.seed(2)
    viol = 0
    for _ in range(60000):
        mask = random.getrandbits(n)
        if not mask:
            continue
        T = [i for i in range(n) if mask >> i & 1]
        if max_gap(T, n) > maxrun(len(T)):
            viol += 1
    print(f"n=32  60000 random subsets: violations = {viol}")
    assert viol == 0

    # ---- (G1) the recursion
    bad = 0
    for mu in range(0, 10):
        M = 1 << mu
        for k in range(1, 6000):
            c, q = divmod(k, M)
            rhs = max(maxrun(q), M * (maxrun(c) + 1) - q - 1) if c else maxrun(q)
            if maxrun(k) != rhs:
                bad += 1
    print(f"(G1) maxrun(Mc+q) = max(maxrun(q), M(maxrun(c)+1)-q-1): failures = {bad}")
    assert bad == 0

    # ---- (G2) the defect corollary
    bad = bad_m = 0
    for mu in range(1, 10):
        M = 1 << mu
        for k in range(1, 6000):
            c, q = divmod(k, M)
            if not c:
                continue
            if q + maxrun(k) > M * (maxrun(c) + 1) - 1:
                bad += 1
            if (c & (c + 1)) == 0 and q + maxrun(k) > M - 1:      # c = 2^t - 1
                bad_m += 1
    print(f"(G2) q + L <= M(maxrun(c)+1) - 1: failures = {bad};   "
          f"Mersenne c: q + L <= M - 1: failures = {bad_m}")
    assert (bad, bad_m) == (0, 0)

    # ---- the prize instance
    a = 8193
    L = a - 1
    assert maxrun(1 << 13) == (1 << 13) - 1 == 8191 < L
    print(f"prize rung a = {a} (gap L = {L}):  no T with |T| = M*c + q, M = 2^13, c "
          f"Mersenne, can have this gap (q + L <= 8191 < L);  the smallest admissible "
          f"period is M = 2^14, where the defect obeys q <= M - 1 - L = "
          f"{(1<<14) - 1 - L}")
    assert (1 << 14) - 1 - L == 8191

    print("\nPASS — NS1003 §30 (G), (G1), (G2).  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
