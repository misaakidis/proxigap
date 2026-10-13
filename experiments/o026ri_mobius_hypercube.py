"""o026ri -- the Moebius transform on the hypercube: the exponential sum E of section 220 is the superset-sum (zeta) transform modulo 2 of the
configuration's indicator on the cube of exponent bits, an involution, with the folds as its low-integer part and subcubes as its sparse
functions; the certificate is not linear in it but quadratic and quartic: the two Pell coordinates are, modulo 2, e_N times the pair ratio
sum and e_N T^4 times the triple-over-one ratio sum of the cosines, whose orders are those of the second and fourth order difference
correlations of the configuration on the cube up to unit corrections, and these orders are the two Gram radii (fold calculus section XXV).

Setting.  Level 64; chiral point k = 1 + 4j, j a 5-bit string; u = 1 + T^4; on the ray x_k = x u^j and u^j = sum_(t within j) T^(4t) mod 2, so
E = sum_t c_t T^(4t), c_t = #{i : t within j_i} mod 2 = (zeta f)(t), f the indicator of S = {j_i}.  omega_i = eta_i / T^2 (units).

Claims.
  (1) [P] zeta mod 2 is an involution (superset sums both ways: mu = zeta on the Boolean lattice modulo 2); E = zeta f; c_t for t < 2^b is
          zeta of the fold to level 2^(b+2); a subcube with r fixed bits of which s are ones has zeta-weight 2^s (sparse); random 7-sets have
          zeta-weight 8..25 (mean about 16 of 32), the orbit (1, 5, 9, 17, 33, 37, 49) has 5.
  (2) [T] NEGATIVE: zeta-weight does not determine depth: on 200 random sets the depth 164 occurs at weights 11, 14, 16 and 22, and the
          mean depth is flat across weights; the certificate is not a linear function of E.
  (3) [P] q1-bar = e_N sum_(i != j) eta_i/eta_j and q2-bar = e_N T^4 sum_(a<b<c, i not in abc) omega_a omega_b omega_c / omega_i modulo 2
          (N + 1 and N - 1 even): the Pell coordinates are ratio correlations of order two and four; checked bitwise on the orbit and
          twenty random sets.
  (4) [T] their orders are those of the difference correlations on the cube, A_2 = sum_(i != j) u^(j_j - j_i) and
          A_4 = sum_(a<b<c, i) u^(j_i - j_a - j_b - j_c): ord q1-bar - 2N = ord A_2 on 20 of 21 sets (the exception (13, 49, 89, 101, 117, 121, 125):
          36 against 40, the unit corrections 1 + O(T^4) of the ratios winning), and ord q2-bar - 2N = ord A_4 + 4 on 21 of 21.  Hence the
          first Gram radius a = ord q1-bar - (2N + 4) = ord A_2 - 4 (orbit: 36 = 40 - 4) up to the same corrections: the radii are Moebius
          transforms of the difference multisets of the configuration.
  (5) [P] the order of A_2 in closed form: the coefficient of T^(4t) in A_2 is sum over pairs i < j of s_t(d_ij), d_ij = j_i - j_j, with
          s_t(d) = C(d, t) + (-1)^t C(d + t - 1, t) mod 2, a function of d modulo 2^(bits(t) + 1); the sums for t = 1, 2, 3 vanish for odd N
          (sum d = 0 and sum d^2 = (N - 1) sum j mod 2), s_4(d) = [d != 0 mod 4], so ord A_2 = 4 t* with t* = min{t : sum_(i<j) s_t(d_ij) odd} >= 4,
          and t* = 4 iff sum_c C(n_c, 2) is even over the class counts n_c of the exponents modulo 4.  [T] ord A_2 = 4 t* on all 21 sets,
          t* in {4, 6, 8, 10, 12} (always even), the class criterion exact.  Hence, up to the unit corrections of (4), the first Gram radius is
          a = 4 t* - 4: the first bit-pattern depth at which the pair-difference multiset is unbalanced.  The derivation holds for every odd N.
Runtime: about 10 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ny_fold_plane_radii import carry_free_pell_orders  # noqa: E402
from o026qz_odd_half_closed_form import MASK, clmul, inv, ord_t, xor_all, xpow  # noqa: E402
from o026ra_four_moment_form import pw  # noqa: E402

U = 1 | (1 << 4)
ORBIT = [1, 5, 9, 17, 33, 37, 49]


def zeta(js, bits=5):
    return [sum(1 for j in js if t & ~j == 0) % 2 for t in range(2 ** bits)]


def sample(rng, n=64):
    cls = list(range(1, 2 * n, 4))
    while True:
        ks = sorted(rng.sample(cls, 7))
        if all((a - b) % (2 * n) != n for a, b in itertools.combinations(ks, 2)):
            return ks


def claim_1():
    js = [(k - 1) // 4 for k in ORBIT]
    c = zeta(js)
    f = [sum(c[t] for t in range(32) if j & ~t == 0) % 2 for j in range(32)]
    assert [j for j in range(32) if f[j]] == sorted(js)
    assert sum(c) == 5 and [t for t in range(32) if c[t]] == [0, 2, 8, 9, 12]
    for b in (1, 2, 3):
        fold = [j % 2 ** b for j in js]
        assert zeta(fold, b) == c[: 2 ** b]
    for cube, s in (([0, 1, 2, 3], 0), ([0, 4, 8, 12], 0), ([8, 9, 10, 11, 12, 13, 14, 15], 1), ([24, 25, 26, 27], 2)):
        assert sum(zeta(cube)) == 2 ** s
    return True


def claim_2(count=200):
    C = Cyc(64)
    rng = random.Random(5)
    rows = []
    while len(rows) < count:
        ks = sample(rng)
        g = C.val(C.G(ks))
        if g is None:
            continue
        rows.append((sum(zeta([(k - 1) // 4 for k in ks])), g - 64))
    weights = Counter(w for w, _ in rows)
    assert min(weights) >= 8 and max(weights) <= 26 and 14 <= sum(w for w, _ in rows) / len(rows) <= 17
    deep = sorted({w for w, d in rows if d == 164})
    assert len(deep) >= 3
    return deep


def ratio_sums(ks):
    N = len(ks)
    x = [xpow(k) for k in ks]
    xi = [xpow(-k) for k in ks]
    eta = [x[i] ^ xi[i] for i in range(N)]
    om = [e >> 2 for e in eta]
    omi = [inv(o) for o in om]
    e = [1] + [0] * N
    for v in eta:
        for r in range(N, 0, -1):
            e[r] ^= clmul(v, e[r - 1])
    q1 = clmul(e[1], e[N - 1]) ^ e[N]
    q2 = clmul(e[3], e[N - 1]) ^ clmul(e[2], e[N])
    pair = xor_all(clmul(om[i], omi[j]) for i, j in itertools.permutations(range(N), 2))
    trip = xor_all(clmul(clmul(clmul(om[a], om[b]), om[c]), omi[i]) for a, b, c in itertools.combinations(range(N), 3) for i in range(N) if i not in (a, b, c))
    assert q1 == clmul(e[N], pair) and q2 == clmul(e[N], (trip << 4) & MASK)
    return q1, q2


def claims_3_4():
    rng = random.Random(12)
    sets = [ORBIT] + [sample(rng) for _ in range(20)]
    hit2 = hit4 = 0
    exc = None
    for ks in sets:
        N = len(ks)
        js = [(k - 1) // 4 for k in ks]
        ratio_sums(ks)
        o1, o2 = carry_free_pell_orders(ks)
        A2 = xor_all(pw(U, js[j] - js[i]) for i, j in itertools.permutations(range(N), 2))
        A4 = xor_all(pw(U, js[i] - js[a] - js[b] - js[c]) for a, b, c in itertools.combinations(range(N), 3) for i in range(N) if i not in (a, b, c))
        if ord_t(A2) == o1 - 2 * N:
            hit2 += 1
        else:
            exc = (ks, ord_t(A2), o1 - 2 * N)
        hit4 += ord_t(A4) + 4 == o2 - 2 * N
    assert hit2 == 20 and hit4 == 21 and exc == ([13, 49, 89, 101, 117, 121, 125], 40, 36), (hit2, hit4, exc)
    o1, _ = carry_free_pell_orders(ORBIT)
    assert o1 - (2 * 7 + 4) == 36
    return hit2, hit4


def ext_binom(d, t):
    from math import comb
    return comb(d, t) if d >= 0 else (-1) ** t * comb(-d + t - 1, t)


def s_t(d, t):
    return (ext_binom(d, t) + ext_binom(-d, t)) % 2


def claim_5():
    for t in range(1, 17):
        per = 2 ** (t.bit_length() + 1)
        assert all(s_t(d, t) == s_t(d + per, t) for d in range(-100, 100))
    assert [s_t(d, 4) for d in range(8)] == [0, 1, 1, 1, 0, 1, 1, 1]
    rng = random.Random(12)
    sets = [ORBIT] + [sample(rng) for _ in range(20)]
    pairs = [(i, j) for i in range(7) for j in range(i + 1, 7)]
    tstars = []
    for ks in sets:
        js = [(k - 1) // 4 for k in ks]
        assert all(sum(s_t(js[i] - js[j], t) for i, j in pairs) % 2 == 0 for t in (1, 2, 3))
        ts = next(t for t in range(1, 200) if sum(s_t(js[i] - js[j], t) for i, j in pairs) % 2)
        A2 = xor_all(pw(U, js[j] - js[i]) for i, j in itertools.permutations(range(7), 2))
        assert ord_t(A2) == 4 * ts
        from math import comb
        cnt = [sum(1 for j in js if j % 4 == c) for c in range(4)]
        assert (ts == 4) == (sum(comb(c, 2) for c in cnt) % 2 == 0)
        tstars.append(ts)
    assert sorted(set(tstars)) == [4, 6, 8, 10, 12] and tstars[0] == 10
    return sorted(set(tstars))


if __name__ == "__main__":
    t0 = time.time()
    claim_1()
    deep = claim_2()
    h2, h4 = claims_3_4()
    ts = claim_5()
    print(f"(5) ord A_2 = 4 t*, t* in {ts}, class criterion exact")
    print(f"(1) zeta involution, folds, subcubes; (2) depth 164 at zeta-weights {deep}: weight does not determine depth; (3) Pell = ratio correlations; (4) orders = cube correlations on {h2}/21 and {h4}/21")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
