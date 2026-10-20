#!/usr/bin/env python3
"""o026uj -- the list follows MCA one rung later after all: product words attack the list through rung a*_MCA - 1.

Round note: notes/PRIZE_PROOF_O026_20260902.md section 175 (retracts section 174(d)'s inference and 174(e)).
Runtime: about 2 s, stdlib only.

Setting.  RS[F, mu_n, k], L = n - k, parity rows x^i (i = 1..L).  A word with syndrome s has a codeword at agreement
>= k + a (rung a) iff s = sum_{x in T} c_x (x, x^2, ..., x^L) for some T with |T| <= t = L - a; codewords for distinct
exact supports are distinct.  Equivalently Lambda_T(E) annihilates s (the a window rows).

The product word [P].  Let B = 2^j with B <= a < 2B, B | L, N' = n/B.  Put delta = (-a) mod B (defects: delta points,
a disjoint union of cosets of mu_{2^i} inside one mu_B-coset, Q = their locator), h = (L - a - delta)/B.  Choose s so
that Q(E)s is zero off one residue class mod B of length h + 1 and equals (1, 0, ..., 0, -(-1)^h w^m) on it
(w = zeta^B of order N').  Then for every h-subset A of the mu_B-cosets not touched by the defects with
sum(A) = m mod N' (the product condition), T = defects + union of the cosets in A is in the list, and distinct A give
distinct codewords (the coefficients on the A-part are first-column entries of an inverse Vandermonde, never zero).
So some word has a list of at least C(N' - b, h)/N' (b = 1 if delta > 0), for EVERY field containing mu_n.

Checks [T]:
  (a) exhaustive over all t-subsets at n = 16 (rungs 2, 3): the product word's whole list is the family;
      the scratch C run notes/o026_scripts/list_exhaustive.c at n = 32 gave (rung 2) 715 = family = exhaustive and
      (rung 3, four words) 315, 315, 311, 310 = family = exhaustive, against 35 for the zero-condition family.
  (b) family membership by the window rows at n = 64 (rates 1/2, 1/4) and n = 128: the list counts equal the exact
      subset-sum counts #{A : sum A = m}.
  (c) prize, n = 2^20: the family attacks every rung <= 8191 at rates 1/2, 1/4, 1/8 (lists >= 2^242.65, 2^196.71,
      2^129.98 for B < a < 2B with B = 4096) and every rung <= 4095 at rate 1/16 (>= 2^163.68, B = 2048); it stops at
      the next bracket (2^117.15, 2^94.76, 2^62.06, 2^78.88 at a = 8192, 8192, 8192, 4096), under both budgets
      (BLS12-381 2^126.857, BN254 2^125.597).  So the list is attacked through a*_MCA - 1 at every rate.

Consequence [D]: with section 174(b)(ii) (list safety at rung a <= CA safety of RS[n/2 - 1] at a + 1), the list answer
rung is a*_MCA - 1 = 8192 (4096 at rate 1/16) given CA safety of the neighbouring code at a*_MCA.  Section 174(e)'s
[C] "the list answer is the counting threshold 4114" is [X]; R536's "the list follows one rung later" stands.
The prize is not proved.
"""
import itertools
import random
from math import comb, log2

P = 998244353


def mu(n):
    w = pow(3, (P - 1) // n, P)
    return [pow(w, i, P) for i in range(n)]


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P
    return r


def locator(points):
    q = [1]
    for x in points:
        q = polymul(q, [(-x) % P, 1])
    return q


def annihilates(lam, s, rows):
    """window rows sum_j lam_j s_{i+j} = 0, i = 1..rows (s is 1-indexed as s[0] = s_1)."""
    for i in range(rows):
        if sum(l * s[i + j] for j, l in enumerate(lam)) % P:
            return False
    return True


def product_word(n, k, a, m, rnd):
    L = n - k
    t = L - a
    B = 1 << (a.bit_length() - 1)              # B <= a < 2B
    assert L % B == 0
    pts = mu(n)
    NB = n // B
    delta = (-a) % B
    h = (t - delta) // B
    base = [i * NB for i in range(B)]          # indices of mu_B
    defects, used = [], set()
    for j in reversed(range(B.bit_length())):
        if delta >> j & 1:
            for r in base:
                cos = {(r + l * (n >> j)) % n for l in range(1 << j)}
                if not cos & used and cos <= set(base):
                    used |= cos
                    defects += sorted(cos)
                    break
    assert len(defects) == delta
    Q = locator([pts[i] for i in defects])
    LQ = L - delta
    cls = {r: [i for i in range(1, LQ + 1) if i % B == r] for r in range(B)}
    r = next(r for r in range(B) if len(cls[r]) == h + 1)
    w = pow(pts[1], B, P)                       # order N'
    sQ = [0] * (LQ + 1)
    sQ[cls[r][0]] = 1
    sQ[cls[r][-1]] = (-(-1) ** h * pow(w, m, P)) % P
    s = [0] * (L + 1)
    for i in range(1, delta + 1):
        s[i] = rnd.randrange(P)
    for i in range(1, LQ + 1):
        s[i + delta] = (sQ[i] - sum(Q[q] * s[i + q] for q in range(delta))) % P
    return s[1:], defects, B, h


def family(n, k, a, s, defects, B, h):
    """all h-subsets A of the free mu_B-cosets whose T = defects + cosets(A) is in the list."""
    pts = mu(n)
    NB = n // B
    L = n - k
    blocked = {i % NB for i in defects}
    free = [c for c in range(NB) if c not in blocked]
    Qd = locator([pts[i] for i in defects])
    w = pow(pts[1], B, P)
    out = []
    for A in itertools.combinations(free, h):
        # Lambda_T(X) = Q(X) * prod_{c in A} (X^B - w^c)
        PB = locator([pow(w, c, P) for c in A])
        lamB = [0] * (B * h + 1)
        for d, coef in enumerate(PB):
            lamB[d * B] = coef
        lam = polymul(Qd, lamB)
        if annihilates(lam, s, a):
            out.append(A)
    return out, free


def subset_sum_count(free, h, N, m):
    dp = [[0] * N for _ in range(h + 1)]
    dp[0][0] = 1
    for x in free:
        for z in range(h, 0, -1):
            prev, cur = dp[z - 1], dp[z]
            for v in range(N):
                if prev[v]:
                    cur[(v + x) % N] += prev[v]
    return dp[h][m % N]


def exhaustive_list(n, k, a, s):
    pts = mu(n)
    L = n - k
    t = L - a
    found = 0
    for T in itertools.combinations(pts, t):
        if annihilates(locator(T), s, a):
            found += 1
    return found


def check_exhaustive_small():
    rnd = random.Random(11)
    res = []
    for a in (2, 3):
        for m in range(3):
            s, d, B, h = product_word(16, 8, a, m, rnd)
            fam, _ = family(16, 8, a, s, d, B, h)
            ex = exhaustive_list(16, 8, a, s)
            assert ex == len(fam), (a, m, ex, len(fam))
            res.append(ex)
    return res


def check_family_counts():
    rnd = random.Random(12)
    res = []
    for n, k, a in [(64, 32, 5), (64, 32, 7), (64, 16, 5), (128, 64, 9), (128, 64, 13)]:
        m = rnd.randrange(64)
        s, d, B, h = product_word(n, k, a, m, rnd)
        fam, free = family(n, k, a, s, d, B, h)
        NB = n // B
        expect = subset_sum_count(free, h, NB, m)
        assert len(fam) == expect, (n, k, a, len(fam), expect)
        best = max(subset_sum_count(free, h, NB, mm) for mm in range(NB))
        assert best * NB >= comb(len(free), h)          # pigeonhole: some target reaches the average
        res.append((n, k, a, len(fam), best))
    return res


def check_prize():
    n = 2 ** 20
    budgets = (126.8571, 125.5967)
    frontier = {}
    for den, a_mca in ((2, 8193), (4, 8193), (8, 8193), (16, 4097)):
        L = n - n // den
        Btop = (a_mca - 1) // 2                  # the bracket just below a_mca - 1 = 2 * Btop
        NB = n // Btop
        inside = log2(comb(NB - 1, L // Btop - 2)) - log2(NB)          # B < a < 2B, one blocked coset
        at_B = log2(comb(NB, L // Btop - 1)) - log2(NB)                # a = B
        nxt = 2 * Btop
        NB2 = n // nxt
        stop = log2(comb(NB2, L // nxt - 1)) - log2(NB2)              # a = 2B = a_mca - 1
        assert min(inside, at_B) > max(budgets) + 3, (den, inside)
        assert stop < min(budgets) - 8, (den, stop)
        frontier[den] = (a_mca - 2, round(inside, 2), a_mca - 1, round(stop, 2))
    assert frontier[2] == (8191, 242.65, 8192, 117.15)
    assert frontier[4] == (8191, 196.71, 8192, 94.76)
    assert frontier[8] == (8191, 129.98, 8192, 62.06)
    assert frontier[16] == (4095, 163.68, 4096, 78.88)
    return frontier


if __name__ == "__main__":
    print("(a) n = 16 product words, exhaustive list = family:", check_exhaustive_small())
    print("(b) family counts = exact subset-sum counts:", check_family_counts())
    f = check_prize()
    for den, (a_att, lg, a_stop, lg2) in f.items():
        print(f"(c) rate 1/{den}: attacked through rung {a_att} (list >= 2^{lg}); at rung {a_stop} the family gives 2^{lg2}")
    print("all assertions passed; the prize is not proved")
