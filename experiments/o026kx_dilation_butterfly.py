"""o026kx -- the dilation law as a radix-2 butterfly in the carry-free model: Frobenius plus one T-half, two halves that cannot cancel,
two Hasse derivatives that decide which half leads, and the "+4" as the persistence of equality in the square-wave law (framework section 158).

Model.  F_2[[pi]], x = 1 + pi, T = x + 1/x (ord_pi T = 2), Box_k = sum_(|i| <= (k-1)/2) x^i (so x^k + x^-k = T Box_k^2), D_j = x^j + x^-j.
For a seven-point configuration k_c = 1 + 4 j_c the committee sum is S1 = T^10 s(Box)^2 with s = s_4321 (section 154), so the skeleton is
4 s_T with s_T = ord_T s(Box) - e_min, e_min = E_min/4.  The chiral dilation k -> 2k - 1 sends j -> 2j.

Claims.
  (1) [P] (the peer's identity, section 159) Box_(1+8j) = Box_(1+4j)^2 + D_j^4/T: the even samples of the doubled pulse are the old pulse squared
          (Frobenius), the odd ones are the class cosine.  Checked for j < 200.
  (2) [P] the butterfly.  With y = Box_(1+4j), b = D_j^2/T and H_r the r-th Hasse derivative of s at y in the direction b, Taylor and Frobenius
          give s(Y) = sum_r T^r H_r^2 = Q_0^2 + T Q_1^2, Q_0 = H_0 + T H_2 + ..., Q_1 = H_1 + T H_3 + ..., and since the two halves have T-orders of
          opposite parity, ord s(Y) = min(2 ord Q_0, 2 ord Q_1 + 1): no cancellation between them.  Checked against the directly computed dilated
          sum on all 715 Galois orbits at level 64.
  (3) [T] which half leads (715 orbits at 64).  s_T even: ord H_1 > ord H_0, ord H_2 >= ord H_0, so ord Q_0 = ord H_0 and the dilated s_T is
          2 s_T (skeleton doubles).  s_T odd (only 9 and 11): ord H_1 = ord H_0, ord H_2 = ord H_0 - 1, so T H_2 cancels H_0 inside Q_0 and Q_1
          leads: dilated s_T = 2 s_T + 1 (skeleton -> 2 skeleton + 4).  This is the dilation law of sections 103, 107, 148 at 64 -> 128.
  (4) [T] the +4 is the square-wave law's -4.  s_T odd <=> skeleton = 4 mod 8 <=> skeleton = W - 4 (equality in the square-wave law of section
          156, on the top quads), on all 715 orbits at 64 and on 600 configurations at 128.  Dilation doubles W (every 2-adic depth gains one
          bit), and 2 (W - 4) + 4 = 2W - 4: equality is carried up.  The law also holds from 128 to 256 on 120 configurations (40 with a planted
          top quad), in the carry-free model, which is exact below 3n/4.
Runtime: about 10 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026ic_cauchy_binet import energy  # noqa: E402

M = 600
MASK = (1 << M) - 1
TDEG = 6


def clmul(a, b):
    r = 0
    while b:
        lb = b & -b
        r ^= a << (lb.bit_length() - 1)
        b ^= lb
    return r & MASK


def xpow(k):
    if k >= 0:
        return sum(1 << s for s in range(min(M, k + 1)) if s & k == s)
    return sum(1 << s for s in range(M) if s & (-k - 1) == 0)


def order(a):
    return (a & -a).bit_length() - 1 if a else None


def v2(x):
    return (x & -x).bit_length() - 1


TT = xpow(1) ^ xpow(-1)


def box(k):
    h = (k - 1) // 2
    r = 0
    for i in range(-h, h + 1):
        r ^= xpow(i)
    return r


def dsum(j):
    return xpow(j) ^ xpow(-j)


def bdir(j):
    r = 0
    for e in range(-(2 * j - 1), 2 * j, 2):
        r ^= xpow(e)
    return r


def claim_1():
    for j in range(200):
        y, b = box(1 + 4 * j), bdir(j)
        b2 = clmul(b, b)
        assert box(1 + 8 * j) == clmul(y, y) ^ clmul(TT, b2)
        d = dsum(j)
        assert clmul(b2, clmul(TT, TT)) == clmul(clmul(d, d), clmul(d, d))


def pmul(P, Q):
    R = [0] * min(len(P) + len(Q) - 1, TDEG + 1)
    for i, a in enumerate(P):
        if a:
            for k, b in enumerate(Q):
                if b and i + k <= TDEG:
                    R[i + k] ^= clmul(a, b)
    return R


def s_t(y, b):
    tot = [0] * (TDEG + 1)
    for B in itertools.combinations(range(len(y)), 5):
        P = [1]
        for i, j in itertools.combinations(B, 2):
            P = pmul(P, [y[i] ^ y[j], b[i] ^ b[j]])
        for r in range(len(P)):
            tot[r] ^= P[r]
    return tot


def S1flat(ks):
    eta = [xpow(k) ^ xpow(-k) for k in ks]
    tot = 0
    for B in itertools.combinations(range(len(ks)), 5):
        p = 1
        for i, j in itertools.combinations(B, 2):
            p = clmul(p, eta[i] ^ eta[j])
        tot ^= p
    return tot


def skel(ks, n):
    Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
    return order(S1flat(ks)) - 20 - Emin, Emin


def W_tree(ks, n):
    def d(a, b):
        return v2((a - b) % n)
    best = max(2 ** d(a, b) for a, b in itertools.combinations(ks, 2))
    for Q in itertools.combinations(ks, 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            bb = d(p, q)
            if d(r, s) != bb:
                continue
            cross = {d(p, r), d(p, s), d(q, r), d(q, s)}
            if len(cross) == 1 and min(cross) < bb:
                best = max(best, 2 ** min(cross) + 2 ** bb)
    return best


def claims_2_3_4():
    n = 64
    reps = set()
    for cls in itertools.combinations(range(1, n, 4), 7):
        reps.add(min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4)))
    assert len(reps) == 715
    odd_seen = set()
    for ks in sorted(reps):
        ks = list(ks)
        js = [(k - 1) // 4 for k in ks]
        H = s_t([box(k) for k in ks], [bdir(j) for j in js])
        sk, Emin = skel(ks, n)
        assert Emin % 4 == 0
        emin = Emin // 4
        oH = [None if order(h) is None else order(h) // 2 for h in H]
        s = oH[0] - emin
        assert 4 * s == sk
        Q0 = Q1 = 0
        Tp = 1
        for r in range(0, TDEG + 1, 2):
            Q0 ^= clmul(Tp, H[r])
            if r + 1 <= TDEG:
                Q1 ^= clmul(Tp, H[r + 1])
            Tp = clmul(Tp, TT)
        q0, q1 = order(Q0) // 2, order(Q1) // 2
        ks2 = [2 * k - 1 for k in ks]
        sk2, Emin2 = skel(ks2, 2 * n)
        assert Emin2 == 2 * Emin
        assert sk2 + 20 + Emin2 == 20 + 4 * min(2 * q0, 2 * q1 + 1), (ks, sk2, q0, q1)
        w = W_tree(ks, n)
        if s % 2 == 0:
            assert oH[1] > oH[0] and oH[2] >= oH[0] and q0 == oH[0] and sk2 == 2 * sk and sk % 8 == 0 and sk != w - 4, ks
        else:
            assert oH[1] == oH[0] and oH[2] == oH[0] - 1 and q0 > oH[0] and q1 == oH[0] and sk2 == 2 * sk + 4, ks
            assert sk % 8 == 4 and sk == w - 4 and W_tree(ks2, 2 * n) == 2 * w
            odd_seen.add(s)
    assert odd_seen == {9, 11}
    rng = random.Random(158)
    n = 128
    for _ in range(600):
        ks = sorted(rng.sample(range(1, n, 4), 7))
        sk, _ = skel(ks, n)
        w = W_tree(ks, n)
        assert (sk % 8 == 4) == (sk == w - 4), (ks, sk, w)
    cases = [sorted(rng.sample(range(1, n, 4), 7)) for _ in range(80)]
    for _ in range(40):
        a = rng.choice([3, 4, 5])
        c = rng.randrange(1, n, 4)
        sub = {(c + e1 * (1 << a) + e2 * 64) % n for e1 in (0, 1) for e2 in (0, 1)}
        cases.append(sorted(sub | set(rng.sample([k for k in range(1, n, 4) if k not in sub], 3))))
    fours = 0
    for ks in cases:
        sk, _ = skel(ks, n)
        sk2, _ = skel([2 * k - 1 for k in ks], 2 * n)
        assert sk2 == (2 * sk + 4 if sk % 8 == 4 else 2 * sk), (ks, sk, sk2)
        fours += sk % 8 == 4
    return sorted(odd_seen), fours


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) Box_(1+8j) = Box_(1+4j)^2 + D_j^4/T for j < 200")
    odd, fours = claims_2_3_4()
    print(f"(2)-(3) butterfly exact and the leading half decided by H_1, H_2 on all 715 orbits at 64 (odd s_T only {odd}); "
          f"(4) odd <=> skeleton = 4 mod 8 <=> skeleton = W - 4 (64 exhaustive, 600 at 128); law 128 -> 256 on 120 ({fours} with +4)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
