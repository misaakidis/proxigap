"""o026tk -- the odd Lucas lemma, proved (framework section 383): the identities the proof uses, checked exactly.
Setting of o026tj: S a set of even size u in Z/h, R = F_2[eps]/eps^h, y = 1 + eps, z_m = y^m + 1, T_k = e_k(z), p_r = sum z_m^r,
P_l = sum over m in S of y^(lm), v = v(P_1) = v(T_1) >= 1.

Claims (all [P] in the note; here checked exactly on every even subset of size 2..8 of Z/16 and on random sets at h = 32, 64).
  (1) Newton in characteristic two: T_(2i+1) = sum_{j=0}^{2i} T_j p_(2i+1-j)  (from Z'/Z = sum p_(r+1) X^r and Z' = sum_{k odd} T_k X^(k-1)).
  (2) p_(2r+1) = sum over submasks l of 2r+1 of P_l (Lucas), P_0 = 0, P_l = sigma_l(P_1) for l odd with sigma_l(P_1) = P_1 mod eps^(v+1),
          P_l for l even of valuation at least 2v; hence p_(2r+1) is in eps^(v+1) R for r >= 1 (the number of odd submasks of 2r+1 >= 3 is even).
  (3) consequence: v(T_(2i+1)) > v(T_1) for every i >= 1 -- every term of (1) lies in eps^(v+1) R.
Runtime: about 30 s.
"""
import itertools
import random
import time


def make(h):
    mask = (1 << h) - 1

    def clmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a = (a << 1) & mask
            b >>= 1
        return r

    def ypow(m):
        v = 1
        for b in range(h.bit_length()):
            if (m >> b) & 1:
                v = clmul(v, 1 | (1 << (1 << b)))
        return v

    Y = [ypow(m % h) for m in range(h)]

    def val(x):
        return h if x == 0 else (x & -x).bit_length() - 1

    def power(a, e):
        r = 1
        while e:
            if e & 1:
                r = clmul(r, a)
            a = clmul(a, a)
            e >>= 1
        return r

    def check(S):
        u = len(S)
        z = [Y[m] ^ 1 for m in S]
        T = [1] + [0] * u
        for zm in z:
            for k in range(u, 0, -1):
                T[k] ^= clmul(T[k - 1], zm)
        p = [0] + [0] * u
        for r in range(1, u + 1):
            s = 0
            for zm in z:
                s ^= power(zm, r)
            p[r] = s
        v = val(T[1])
        assert v >= 1 and p[1] == T[1]
        for i in range(1, u // 2):            # (1)
            s = 0
            for j in range(0, 2 * i + 1):
                s ^= clmul(T[j], p[2 * i + 1 - j])
            assert s == T[2 * i + 1]
        for r in range(1, (u - 1) // 2 + 1):  # (2): p_(2r+1) in eps^(v+1) R, and the Lucas expansion
            k = 2 * r + 1
            s = 0
            for l in range(k + 1):
                if (l & ~k) == 0:
                    Pl = 0
                    for m in S:
                        Pl ^= Y[(l * m) % h]
                    s ^= Pl
            assert s == p[k] and val(p[k]) >= v + 1
        for l in (3, 5, 7):                      # sigma_l(P_1) = P_1 mod eps^(v+1)
            P1 = T[1]
            Pl = 0
            for m in S:
                Pl ^= Y[(l * m) % h]
            assert val(Pl ^ P1) >= v + 1
        for i in range(1, u // 2):            # (3)
            assert val(T[2 * i + 1]) > v
        return True

    return check


def run():
    t0 = time.time()
    check16 = make(16)
    n = 0
    for u in (2, 4, 6, 8):
        for S in itertools.combinations(range(16), u):
            check16(S)
            n += 1
    assert n == 22818
    rng = random.Random(11)
    for h in (32, 64):
        chk = make(h)
        for _ in range(300):
            u = rng.choice((2, 4, 6, 8, 10, 12))
            chk(rng.sample(range(h), u))
    print("Newton identity, the odd power-sum lemma and v(T_(2i+1)) > v(T_1) hold on all 22818 even subsets of Z/16 and 600 random even sets at h = 32, 64")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
