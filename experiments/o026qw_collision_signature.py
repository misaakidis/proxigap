"""o026qw -- the polygon in Pascal's triangle, the collision signature, and the Witt window of the orbit (framework section 216).

Setting (sections 210, 215).  g = g_k(T) = Psi((1 + T)^k) in Z[[T]]; modulo 4, g = g_0 + 2 g_1 with g_0 the Lucas skeleton (= T^j0 U_0) and
g_1 the second Witt coordinate; Q = g_1 / U_0 mod (2, T^j0) is the sum of the slope factors' mod-4 layers A_i shifted to T^(j0 - L_i).  The
sampling polynomial of level n is Psi_2n(T) = (1 + T)^n + 1, and the window W = Q T^(n - j0) mod T^(n/2 + 1) is the horizon factor's A on the
half turn below the first-turn position (section 215, claim 6).

Claims.
  (1) [P] the polygon in Pascal.  For n = 2^m and 0 <= h <= m: C(n, j) = 0 mod 2^(h+1) unless n/2^h divides j, and
          C(n, i n/2^h) = C(2^h, i) mod 2^(h+1); hence (1 + T)^n + 1 = (1 + Y)^(2^h) + 1 mod 2^(h+1) with Y = T^(n/2^h): read modulo 2^(h+1),
          the row of the level is the sampling polynomial of the level 2^h, the polygon folded m - h times.  Modulo 4 it is the 2-gon
          2 + 2 T^(n/2) + T^n = x^n + 1, the certificate of an antipodal pair (section 116): the forbidden pattern of (W*) is the signature of
          an antipodal collision.  Checked for m <= 10.
  (2) [P] chain invariance of a horizon factor's mod-4 layer.  g_2k(T) = g_k(2T + T^2) = g_k(T^2) + 2 T g_k'(T^2) mod 4; a slope factor whose
          skeleton is T^(2^a) has even derivative, so its mod-4 layer moves by Frobenius alone, A -> A(T^2), and the accident doubles with the
          level units.  [T] on the orbit pattern (1, 5, 9, 17, 33, 37, 113): at 128 the doubled vector has j0 = 392, a horizon cluster of 128
          zeros, acc = 32 = 2 x 16, and its window is the level-64 window in T^2 with every odd position zero.
  (3) [T] the Witt window against the collision signature, all sixty-four edge choices of the orbit's three squares at 64: whenever a horizon
          cluster exists (sixteen edges), acc = ord_T(W + 1 + T^(n/2)) on [0, n/2], the T-order at which the second Witt coordinate departs
          from the antipodal signature (16 on eight edges, 24 on four, 32 on four, the last being the saturated case with no T^(n/2) term);
          on the other forty-eight edges Q has no term at T^(j0 - n) (no cluster on the shell).  (W*) upward on this orbit is W != 1 + T^(n/2).
Runtime: about 2 min.
"""
import itertools
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026nl_one_power_series import formula, polygon, series, true_depth  # noqa: E402
from o026qt_horizon_distance import clmul, inv_f2, ord_t  # noqa: E402


def v2(x):
    return (x & -x).bit_length() - 1


def claim_1():
    for m in range(1, 11):
        n = 2 ** m
        for h in range(m + 1):
            q, step = 2 ** (h + 1), n >> h
            assert all((comb(n, j) % q == 0) == (j % step != 0) for j in range(1, n))
            assert all(comb(n, i * step) % q == comb(2 ** h, i) % q for i in range(2 ** h + 1))
    return True


def witt_window(c, j0, n):
    """Q = g_1/U_0 mod (2, T^j0); returns (ord Q, window W = Q T^(n-j0) mod T^(n/2+1) or None)."""
    M = len(c)
    g0 = sum((c[j] & 1) << j for j in range(M))
    g1 = sum(((c[j] >> 1) & 1) << j for j in range(M))
    Q = clmul(g1, inv_f2(g0 >> j0, j0), j0)
    oq = ord_t(Q)
    if j0 < n or oq is None or oq < j0 - n or not (Q >> (j0 - n)) & 1:
        return oq, None
    return oq, (Q >> (j0 - n)) & ((1 << (n // 2 + 1)) - 1)


def claim_3(n=64):
    paired, rest = [1, 5, 17, 33, 37, 49], [9]
    hist = {}
    for bits in itertools.product((0, 1), repeat=6):
        ks = sorted(rest + [p + n * b for p, b in zip(paired, bits)])
        c = series(ks, 360)
        jmin, j0, segs = polygon(c)
        trop, tie = formula(n, jmin, segs)
        acc = true_depth(n, ks) - trop
        oq, W = witt_window(c, j0, n)
        if W is None:
            assert acc == 0 and not tie, (ks, acc)
            hist["no cluster"] = hist.get("no cluster", 0) + 1
        else:
            dep = ord_t(W ^ 1 ^ (1 << (n // 2)))
            assert tie and dep is not None and dep == acc, (ks, acc, dep, bin(W))
            hist[acc] = hist.get(acc, 0) + 1
    assert hist == {"no cluster": 48, 16: 8, 24: 4, 32: 4}, hist
    return hist


def claim_2(n=64):
    ks = [1, 5, 9, 17, 33, 37, 113]
    c = series(ks, 500)
    jmin, j0, segs = polygon(c)
    oq, W = witt_window(c, j0, n)
    assert j0 == 196 and ord_t(W ^ 1) == 16
    c2 = series([2 * k for k in ks], 1000)
    jmin2, j02, segs2 = polygon(c2)
    trop2, tie2 = formula(2 * n, jmin2, segs2)
    acc2 = 2 * true_depth(n, ks) - trop2  # g_2k at pi_128 is g_k at pi_64: the level-64 reading in level-128 units
    assert j02 == 2 * j0 == 392 and tie2 and acc2 == 32, (j02, acc2)
    assert any(L == 128 and 128 * s == 1 for L, s in segs2)
    oq2, W2 = witt_window(c2, j02, 2 * n)
    assert W2 is not None and ord_t(W2 ^ 1) == 32
    frob = sum(((W >> i) & 1) << (2 * i) for i in range(n // 2 + 1)) & ((1 << (n + 1)) - 1)
    assert W2 == frob, (bin(W2), bin(frob))
    # the Taylor identity g_2k = g_k(T^2) + 2 T g_k'(T^2) mod 4, on the first 500 coefficients
    for j in range(500):
        even = c[j // 2] if j % 2 == 0 else 0
        odd = 2 * ((j + 1) // 2) * c[(j + 1) // 2] if j % 2 == 1 else 0
        assert (c2[j] - even - odd) % 4 == 0, j
    return acc2


if __name__ == "__main__":
    t0 = time.time()
    claim_1()
    print("(1) Pascal row n mod 2^(h+1) = row 2^h in T^(n/2^h): the polygon folded; mod 4 the 2-gon, the antipodal collision signature")
    print("(2) chain invariance: level-128 accident of the doubled vector", claim_2(), "= 2 x 16, window = Frobenius of the level-64 window")
    print("(3) sixty-four edges at 64: acc = departure order of the Witt window from 1 + T^(n/2):", claim_3())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
