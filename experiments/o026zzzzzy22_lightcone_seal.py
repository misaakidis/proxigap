"""Round note §386: the light-cone geometry of r and the seal of 3-swap coincidences up to level 128 (about twenty seconds).

Claims.
 (a) [P] Light cone.  r = 1 mod 4, so i is in F_r and u = x+iy, v = x-iy turn x^2+y^2 = 1 into the hyperbola uv = 1
     (split torus, order r-1).  A label is (y, 1/y); the isotropic lines u = 0, v = 0 are the group-law poles {0, inf};
     the mirror is u <-> v; the fold is u -> u^2.  A swap's orthocentre difference has u(D) = sum_A y - sum_B y and
     v(D) = sum_A 1/y - sum_B 1/y, and the 3-swap pole is beta = v(D)/u(D) (Laguerre slope; §385).
 (b) [P] Self-inversive swaps.  For |A| = |B| = s with prod A = prod B, V_A - V_B = X Q(X) with deg Q = s-2 and Q
     self-inversive; the Cayley image of Q is a real polynomial up to one scalar (checked for s = 3..6).  2-swaps
     have only the poles 0 and infinity.
 (c) [P] The seal.  Two 3-swaps on mu_n meet mod r iff y = u(D0)v(D') - v(D0)u(D') lies in the prime p over r; over C
     they meet iff y = 0.  For y != 0 in p, log2 r <= sum_sigma log2|sigma y| <= phi(n) (1 + m(D0) + m(D')), where
     m(D) = mean log2|sigma D| <= (1/2) log2 ||c_D||^2 (Parseval + AM-GM) and ||c_D||^2 <= 8 (at most one
     cross-antipodal pair: two would force a shared third label).  So 16^phi(n) < r seals: n <= 64.
 (d) [P]+[T] Level 128.  Jensen deficit: with X = |sigma D|^2/8 in (0, 4.5], ln X <= (X-1) - 0.1629 (X-1)^2, so
     m(D) <= 1.5 - 0.0018364 * sum_{k!=0} R_k^2, R the negacyclic autocorrelation of c_D.  Exhaustively (exact
     integers, 461,280 stacked D at n = 128) sum R_k^2 >= 8, so m(D) <= 1.4853 and m(y) <= 3.9706 < log2 r / 64
     = 3.9822.  Hence at r, 3-swaps on mu_n with n <= 128 meet iff they meet in characteristic 0.
 (e) [P] Unsmoothness.  r-1 = 2^32 * (primes < 2^28); r+1 = 2 * 2437 * 242243 * 1984995656740465093 * P with P prime
     of 163.94 bits.  The Euclidean circle (order r+1) has 2-adic depth 1.
Open: level 256 (threshold 1.99 bits against the bound 3.97), and swaps of size >= 4 (resultant in place of y).
"""
import itertools, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from o026zzzzzy19_fibre_recursion_and_chirality import isprime

r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
LOG2R = math.log2(r)


def unsmooth():
    fm = {2: 32, 3: 1, 11: 1, 19: 1, 10177: 1, 125527: 1, 859267: 1, 906349: 2, 2508409: 1, 2529403: 1, 52437899: 1, 254760293: 2}
    fp = {2: 1, 2437: 1, 242243: 1, 1984995656740465093: 1, 22373410911237213578226880503618900378439652157539: 1}
    for N, f in ((r - 1, fm), (r + 1, fp)):
        assert math.prod(p ** e for p, e in f.items()) == N and all(isprime(p) for p in f)
    assert r % 4 == 1 and pow(pow(5, (r - 1) // 4, r), 2, r) == r - 1    # i in F_r
    return round(math.log2(max(fp)), 2)


def lightcone_and_cayley():
    rng = np.random.default_rng(5)
    from numpy.polynomial import polynomial as P
    for n, s in ((32, 2), (32, 3), (32, 4), (32, 5), (64, 6)):
        for _ in range(100):
            while True:
                A = list(rng.choice(n, s - 1, replace=False)); A.append(-sum(A) % n)
                B = list(rng.choice(n, s - 1, replace=False)); B.append(-sum(B) % n)
                if len(set(A)) == s and len(set(B)) == s and not set(A) & set(B): break
            z = np.exp(2j * np.pi * np.array(A + B) / n); f = lambda w: P.polyfromroots(w)
            D = f(z[:s]) - f(z[s:]); assert abs(D[0]) < 1e-9 and abs(D[s]) < 1e-9
            if s == 2: continue
            Q = D[1:s]; d = len(Q) - 1; q = np.zeros(d + 1, complex)
            for k, c in enumerate(Q): q = P.polyadd(q, c * P.polymul(P.polypow([1j, -1], k), P.polypow([1j, 1], d - k)))[:d + 1]
            q = q / q[np.argmax(abs(q))]; assert abs(q.imag).max() < 1e-9
            if s == 3:
                u = z[:3].sum() - z[3:].sum(); v = (1 / z[:3]).sum() - (1 / z[3:]).sum()
                if abs(u) > 1e-9: assert abs(-Q[0] / Q[1] - v / u) < 1e-9          # beta = v/u


def stacked_min_R(n):
    h = n // 2; seen = set(); mn = 10 ** 9; cmax = 0
    for a1 in range(n):
        s = (a1 + h) % n
        for a2 in range(n):
            a3 = (-a1 - a2) % n
            if len({a1, a2, a3}) < 3: continue
            for b2 in range(n):
                b3 = (-s - b2) % n
                if len({s, b2, b3}) < 3 or {a1, a2, a3} & {s, b2, b3}: continue
                c = {}
                for x, sg in ((a1, 1), (a2, 1), (a3, 1), (s, -1), (b2, -1), (b3, -1)):
                    k = x % h; c[k] = c.get(k, 0) + (sg if x < h else -sg)
                c = {k: w for k, w in c.items() if w}
                nn = sum(w * w for w in c.values()); cmax = max(cmax, nn)
                if nn != 8: continue
                key = frozenset(c.items())
                if key in seen: continue
                seen.add(key); R = {}
                for i, ci in c.items():
                    for j, cj in c.items():
                        if i == j: continue
                        k, sg = j - i, 1
                        if k < 0: k, sg = k + h, -1
                        R[k] = R.get(k, 0) + sg * ci * cj
                mn = min(mn, sum(w * w for w in R.values()))
    return len(seen), mn, cmax


if __name__ == "__main__":
    print("(e) largest prime of r+1: 2^%s bits" % unsmooth())
    lightcone_and_cayley(); print("(a)(b) light-cone pole and Cayley realness: ok")
    assert 4 * 32 < LOG2R and 4 * 64 > LOG2R                              # (c): plain seal reaches 64, not 128
    cst = min((x - 1 - math.log(x)) / (x - 1) ** 2 for x in np.linspace(1 + 1e-6, 4.5, 200001))
    assert cst > 0.1629
    for n in (16, 32, 64, 128):
        cnt, mn, cmax = stacked_min_R(n)
        assert mn >= 8 and cmax <= 8
        print(f"(d) n={n}: stacked D {cnt}, min sum R_k^2 = {mn}")
    assert cnt == 461280
    mD = 1.5 - 0.1629 / (2 * math.log(2)) * 8 / 64
    my = 1 + 2 * mD
    assert my < LOG2R / 64 and 1 + 1.5 + 0.5 * math.log2(6) < LOG2R / 64
    print(f"(d) m(y) <= {my:.4f} < {LOG2R/64:.4f}: level 128 sealed.  All asserts pass.  The prize is not proved.")
