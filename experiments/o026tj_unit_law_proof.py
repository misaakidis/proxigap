"""o026tj -- the proof of the first-turn unit law modulo the odd Lucas lemma (framework section 382).
Setting of o026ti: a set S of even size u in Z/h, first-turn ring R = F_2[eps]/eps^h, y = 1 + eps, A(X) = prod (1 + y^m X) its locator,
z_m = y^m + 1 the shifted points, T_k = e_k(z) the Lucas coefficients (T_1 = e_1(S) for u even), A = A_0(X^2) + X A_1(X^2).

Claims.
  (1) [P] derivative identity: A'(X) = A_1(X^2) = sum over odd k of T_k X^(k-1) (1+X)^(u-1-k)  (from A = sum_k T_k X^k (1+X)^(u-k)
          and the characteristic-two derivative); checked on 200 random even sets at h = 16.
  (2) [T] odd Lucas lemma: v(T_k) > v(T_1) for every odd k >= 3 and every set S of even size 2..8 in Z/16 (22818 sets); hence
          A_1(W) = T_1 U(W) with U = (1+W)^((u-2)/2) mod eps -- the universal quotient, checked directly: U mod eps equals
          (C((u-2)/2, i))_i for every even set and every valuation of T_1.
  (3) [P] the unit: with L_M = A B^2 (B the doubles' locator), D = [Y^nu W^(nu-1)] (Y+W) A_0(Y) A_1(W) B2(Y) B2(W) (B2 = Frobenius image
          of B, nu = n/2), so D = T_1 * Xi with Xi = [Y^nu W^(nu-1)] (Y+W) A_0 U B2 B2 and, modulo eps (y -> 1),
          Xi = C(t/2, nu-1) C(t/2-1, nu-1) + C(t/2, nu) C(t/2-1, nu-2) = C(2nu-1, nu)^2 = 1 for t = h - 2, n = h/2 (2nu - 1 = h/2 - 1
          is all ones in binary, Lucas): checked for h = 8, 16, 32, 64, 128, 256.  Therefore v(D) = v(T_1) = v(e_1(M)) wherever (2) holds,
          which is o026ti's unit law, and the pairing lemma of section 381 follows.
Runtime: about 1 min.
"""
import itertools
import random
import time
from math import comb

H = 16
MASK = (1 << H) - 1


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = (a << 1) & MASK
        b >>= 1
    return r


def ypow(m):
    v = 1
    for b in range(H.bit_length()):
        if (m >> b) & 1:
            v = clmul(v, 1 | (1 << (1 << b)))
    return v


Y = [ypow(m) for m in range(H)]


def val(x):
    return H if x == 0 else (x & -x).bit_length() - 1


def records(S):
    e = [1] + [0] * len(S)
    for m in S:
        for j in range(len(S), 0, -1):
            e[j] ^= clmul(e[j - 1], Y[m])
    return e


def lucas_T(S):
    T = [1] + [0] * len(S)
    for m in S:
        zm = Y[m] ^ 1
        for k in range(len(S), 0, -1):
            T[k] ^= clmul(T[k - 1], zm)
    return T


def inv_unit(u):
    x, acc = 0, 0
    for k in range(H):
        if ((acc >> k) & 1) != (1 if k == 0 else 0):
            x |= 1 << k
            acc ^= (u << k) & MASK
    return x


def polymul(P, Q):
    R = [0] * (len(P) + len(Q) - 1)
    for i, p in enumerate(P):
        for j, q in enumerate(Q):
            R[i + j] ^= clmul(p, q)
    return R


def binom_poly(nn):
    P = [1]
    for _ in range(nn):
        P = polymul(P, [1, 1])
    return P


def run():
    t0 = time.time()
    rng = random.Random(4)
    # (1)
    for _ in range(200):
        u = rng.choice((2, 4, 6, 8))
        S = rng.sample(range(H), u)
        e, T = records(S), lucas_T(S)
        lhs = [e[j + 1] if j % 2 == 0 else 0 for j in range(u)]
        rhs = [0] * u
        for k in range(1, u, 2):
            for j, c in enumerate(binom_poly(u - 1 - k)):
                rhs[k - 1 + j] ^= clmul(T[k], c)
        assert lhs == rhs
    # (2)
    checked = 0
    for u in (2, 4, 6, 8):
        for S in itertools.combinations(range(H), u):
            T = lucas_T(S)
            v1 = val(T[1])
            assert all(val(T[k]) > v1 for k in range(3, u, 2)), (S, [val(x) for x in T])
            if v1 < H:
                e = records(S)
                unit = e[1] >> v1
                uinv = inv_unit(unit)
                U0 = [clmul(e[2 * i + 1] >> v1, uinv) & 1 for i in range(u // 2)]
                assert U0 == [comb((u - 2) // 2, i) % 2 for i in range(u // 2)], (S, U0)
            checked += 1
    assert checked == 22818
    # (3)
    for h in (8, 16, 32, 64, 128, 256):
        t, n = h - 2, h // 2
        nu = n // 2
        xi0 = (comb(t // 2, nu - 1) * comb(t // 2 - 1, nu - 1) + comb(t // 2, nu) * comb(t // 2 - 1, nu - 2)) % 2
        assert xi0 == 1 and comb(2 * nu - 1, nu) % 2 == 1, h
    print("derivative identity exact (200 sets); odd Lucas lemma and the universal quotient on all 22818 even subsets of Z/16; "
          "Xi = C(2nu-1, nu)^2 = 1 mod 2 at h = 8..256: the first-turn minor is e_1 times a unit")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
