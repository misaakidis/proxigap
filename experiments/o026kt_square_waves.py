"""o026kt -- is the configuration a square wave, and what are the accidents: the binary (carry-free) model and the square-wave law of
the skeleton (framework section 156).

Model.  F_2[[pi]] with x = 1 + pi (series as Python ints, bit i = coefficient of pi^i).  Below the first carry of the quarter-turn chord the
skeleton of the committee sum S1 is that of the same sum over F_2 (the peer's tilt comparison, section 154).

Claims.
  (1) [P] a point is a binary word.  x^k = prod_(b in bits k) (1 + pi^(2^b)) = sum_(s subset of k) pi^s (Lucas), and x^-k = sum over s with
          s & (k - 1) = 0: the pi-expansion of a point is the submask (Sierpinski) pattern of its exponent, and the indicator of a configuration in
          the pi-basis is the Boolean-lattice Moebius (Reed-Muller / ANF) transform of the set.  Checked against repeated multiplication.
  (2) [P] a chord is a dilated square wave.  For k_i - k_j = 2^v a with a odd, x^(k_i) + x^(k_j) = x^(k_j) pi^(2^v) Gamma_a(pi)^(2^v), where
          Gamma_a(z) = ((1 + z)^a + 1)/z = sum over nonzero s subset of a of z^(s - 1): the pattern of the odd part, dilated by Frobenius to the
          chord's 2-adic scale.  A committee term is a product of twenty of them.  Checked on random pairs.
  (3) [P] a square wave is a subcube.  For S = c + {sum_(b in F) e_b 2^b}, sum_(s in S) x^s = x^c prod_(b in F) (1 + x^(2^b)) = x^c pi^(sum_F 2^b): the
          indicator of a subcube is a pure power of pi, of order W(S) = sum_(b in F) 2^b.
  (4) [T] the carry-free model is exact at level 64: its skeleton equals the true one (from D5) on all 715 Galois orbits of the 11 440
          seven-point class sets.
  (5) [T] the square-wave law.  Let W(A) be the largest order of a square wave inside the configuration, read on the 2-adic tree (which the
          Galois group and the lifts preserve): 2^b for a pair at 2-adic depth b, 2^a + 2^b for a complete quad (two pairs at depth b crossing at
          depth a < b).  Then  skeleton <= W(A) - 4,  exhaustively at level 64 and on 2000 configurations at level 128 (500 of them with a planted
          quad), with equality exactly on the top quads {a, top} for a >= 3 (36, 44 at 64; 68, 76, 92 at 128); without a quarter-turn pair the
          skeleton is at most 16.  Seven points hold at most the top quad (the octagon), so W <= n/2 + n/4 and skeleton <= 3n/4 - 4: the
          observed maxima 44 and 92.
Runtime: about 3 min.
"""
import itertools
import random
import sys
from collections import Counter, defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import D5, energy  # noqa: E402

M = 520
MASK = (1 << M) - 1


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


def dilate(a, v):
    out, i = 0, 0
    while a:
        if a & 1 and (i << v) < M:
            out |= 1 << (i << v)
        a >>= 1
        i += 1
    return out


def v2(x):
    return (x & -x).bit_length() - 1


def claims_1_2_3():
    rng = random.Random(1)
    x, xinv = 0b11, MASK
    for _ in range(30):
        k = rng.randrange(1, 300)
        p = 1
        for _ in range(k):
            p = clmul(p, x)
        assert p == xpow(k) and clmul(xpow(k), xpow(-k)) == 1
    assert clmul(x, xinv) == 1
    for _ in range(40):
        ki, kj = rng.randrange(1, 400, 4), rng.randrange(1, 400, 4)
        if ki == kj:
            continue
        d = ki - kj
        v, a = v2(abs(d)), abs(d) >> v2(abs(d))
        gamma = (xpow(a) ^ 1) >> 1
        rhs = clmul(xpow(min(ki, kj)), dilate(gamma, v) << (1 << v))
        assert xpow(ki) ^ xpow(kj) == rhs
    for _ in range(40):
        F = sorted(rng.sample(range(2, 8), rng.randint(1, 3)))
        c = rng.randrange(1, 200, 4)
        ind = 0
        for mask in range(1 << len(F)):
            ind ^= xpow(c + sum(1 << b for i, b in enumerate(F) if mask >> i & 1))
        assert order(ind) == sum(1 << b for b in F)


def S1flat(ks):
    eta = [xpow(k) ^ xpow(-k) for k in ks]
    tot = 0
    for B in itertools.combinations(range(len(ks)), 5):
        p = 1
        for i, j in itertools.combinations(B, 2):
            p = clmul(p, eta[i] ^ eta[j])
        tot ^= p
    return tot


def W_tree(ks, n):
    def d(a, b):
        return v2((a - b) % n)
    best = max(2 ** d(a, b) for a, b in itertools.combinations(ks, 2))
    for Q in itertools.combinations(ks, 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            b = d(p, q)
            if d(r, s) != b:
                continue
            cross = {d(p, r), d(p, s), d(q, r), d(q, s)}
            if len(cross) == 1 and min(cross) < b:
                best = max(best, 2 ** min(cross) + 2 ** b)
    return best


def claims_4_5():
    n, C = 64, Cyc(64)
    reps = {}
    for cls in itertools.combinations(range(1, n, 4), 7):
        key = min(tuple(sorted((a * k) % n for k in cls)) for a in range(1, n, 4))
        reps[key] = reps.get(key, 0) + 1
    assert len(reps) == 715 and set(reps.values()) == {16}
    tab64 = defaultdict(Counter)
    for ks in reps:
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        sk = (C.val(D5(C, ks)) - 40 - 2 * Emin) // 2
        assert order(S1flat(list(ks))) - 20 - Emin == sk, ks
        w = W_tree(list(ks), n)
        assert sk <= w - 4
        tab64[w][sk] += 16
    assert {w: dict(c) for w, c in tab64.items()} == {
        24: {16: 1024}, 32: {0: 3584, 8: 1280, 16: 512}, 36: {8: 256, 16: 1024, 24: 1280},
        40: {16: 896, 24: 64, 32: 128, 36: 512}, 48: {32: 432, 44: 448}}, dict(tab64)
    n = 128
    rng = random.Random(77)
    cases = [sorted(rng.sample(range(1, n, 4), 7)) for _ in range(1500)]
    for _ in range(500):
        a = rng.choice([2, 3, 4, 5])
        c = rng.randrange(1, n, 4)
        sub = {(c + e1 * (1 << a) + e2 * 64) % n for e1 in (0, 1) for e2 in (0, 1)}
        rest = rng.sample([k for k in range(1, n, 4) if k not in sub], 3)
        cases.append(sorted(sub | set(rest)))
    mx = defaultdict(int)
    for ks in cases:
        Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
        sk = order(S1flat(ks)) - 20 - Emin
        w = W_tree(ks, n)
        assert sk <= w - 4, (ks, sk, w)
        mx[w] = max(mx[w], sk)
    assert dict(mx) == {24: 16, 32: 16, 36: 24, 40: 36, 48: 44, 64: 56, 68: 56, 72: 68, 80: 76, 96: 92}, dict(mx)
    return {w: max(c) for w, c in tab64.items()}, dict(mx)


if __name__ == "__main__":
    import time

    t0 = time.time()
    claims_1_2_3()
    print("(1)-(3) points are submask patterns, chords are dilated square waves, subcube indicators are pure powers of pi")
    m64, m128 = claims_4_5()
    print(f"(4) carry-free skeleton exact on all 715 orbits at 64; (5) skeleton <= W - 4 everywhere; max skeleton by W: 64: {m64}, 128: {m128}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
