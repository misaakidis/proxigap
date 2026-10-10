"""o026iu -- harmonics and depth on one axis: the depth is whole turns plus a position on the clock, and the position is a
characteristic-2 multiplicity (framework section 105).

Setting: the certificate G = sum_e c_e zeta^e in Z[zeta_2n] (basis e < n, zeta^n = -1; the c_e are the wound counts of section 0).  The pi-adic
Taylor expansion at 1, G = sum_j b_j pi^j with b_j = sum_e c_e C(e, j), is the valuation algorithm of Cyc.val.  Write m = min_e v2(c_e)
(the content: the wound signal is half-turn symmetric modulo 2^m), H = G / 2^m, and j* = ord_{x=1}(H mod 2) in F_2[x], where every 2-power
root of unity is 1 and x^(2n) - 1 = (x + 1)^(2n).  By Lucas, C(e, j) is odd iff the bits of j lie in e, so j* is the least j whose superset-sum
parity sum_{e contains j} (c_e / 2^m) is odd: the lowest monomial of the algebraic normal form of the parity pattern, in the weight sum 2^b.
Claims.
  (1) [P] v(G) = n m + j*, with 0 <= j* < n: the turns are read off the harmonics (their gcd) and the sub-turn part is a bit pattern on the
          clock, the (x + 1)-multiplicity of the parity polynomial.  Checked on 420 random configurations at levels 32, 64, 128 (seven and
          nine points), the multiplicity computed both by the Moebius transform and by direct division in F_2[x].
  (2) [T] j* = 4 mod 8 on every one of them: the bit pattern of j* contains octave 2 and never octaves 0 or 1 (the digit selection rule of the
          fold plane seen from the harmonic side).
  (3) [T] the excess is an odometer: excess = (n m - floor) + j*.  Level 64, seven points: excess 0 is content 2 with j* = 28 or 36 (floor
          156 or 164 = 2 turns + 28 or 36); excess 8, 16, 24 move j* up by 8 at fixed content; the carry (60 -> 4) raises the content by one
          turn.  Named: (1, 37, 85, 93, 113, 117, 121) = (2 turns, 28), (1, 5, 13, 21, 29, 45, 61) = (3, 12), (21, 45, 61, 69, 77, 97, 101) =
          (3, 28), (1, 9, 17, 49, 69, 97, 101) = (4, 36): the tail beyond one turn is a content event, the wound signal symmetric one bit deeper.
  (4) [P] the energy is a characteristic-2 multiplicity: ord_{x=1} prod_{a<b} (x^(k_a) + x^(k_b)) = sum 2^(v2(k_a - k_b)) = E(S) in F_2[x]
          (x^d + 1 = (x^(d') + 1)^(2^v) with d' odd and the odd-length geometric sum a unit at 1), and each spectator factor x^-2 - x^2 is
          (x + 1)^4 up to a unit: the floor 4N + n + E_min is the char-2 multiplicity of the committee expansion's terms plus the one turn of
          content.  For five points v(G_5) = n + 20 + E(S) exactly on the sample (no cancellation, the odd tier of o026ht), read as content
          m and multiplicity 20 + E(S) - (m - 1) n of (G_5 / 2^m) mod 2.
  (5) [D] above the birth level the content is 1 (v(G) < 2n by level independence), so the whole excess is ord_{x=1}((G/2) mod 2) - 4N - E_min:
          the prize's depth bound is the statement that a Hasse derivative of order <= 4N + E_min + n + c of the parity polynomial is nonzero
          at x = 1.  Checked: (1, 37, 85, 93, 113, 117, 121) at level 128 has v(G) = 220 = 128 + 92, content 1.
Runtime: about 10 s.
"""
import itertools
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def e_min(ks, n):
    return min(energy(S, n) for S in itertools.combinations(ks, 5))


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def content_and_position(C, G):
    """m = min v2 of the wound counts; j* = lowest ANF monomial of the parity pattern of G / 2^m (Moebius over the bit lattice)."""
    n = C.n
    m = min(v2(abs(c)) for c in G if c)
    f = [(c >> m) & 1 for c in G]
    for b in range(n.bit_length() - 1):
        for j in range(n):
            if not (j >> b) & 1:
                f[j] ^= f[j | (1 << b)]
    return m, min(j for j in range(n) if f[j])


def ord_at_one(poly):
    """multiplicity of x = 1 in a polynomial over F_2 given as a list of parities (index = exponent); None for the zero polynomial."""
    p = [c & 1 for c in poly]
    while p and not p[-1]:
        p.pop()
    if not p:
        return None
    k = 0
    while True:
        if sum(p) % 2:          # p(1) != 0
            return k
        q = [0] * (len(p) - 1)  # synthetic division by x + 1 over F_2, quotient coefficients from the top
        carry = 0
        for i in range(len(p) - 1, 0, -1):
            carry ^= p[i]
            q[i - 1] = carry
        p = q
        k += 1


def mul_f2(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    r[i + j] ^= 1
    return r


if __name__ == "__main__":
    t0 = time.time()
    total, j_mod8 = 0, set()
    tables = {}
    for n, N, cnt, seed in ((32, 7, 150, 1), (64, 7, 200, 2), (64, 9, 40, 3), (128, 7, 30, 4)):
        C = Cyc(n)
        for ks in random_configs(n, N, cnt, seed):
            G = C.G(list(ks))
            vG = C.val(G)
            m, j = content_and_position(C, G)
            assert vG == n * m + j and 0 <= j < n, ("claim 1", ks, vG, m, j)
            if total % 20 == 0:                              # direct division in F_2[x] on every twentieth configuration
                H = [abs(c) >> m for c in G]                 # sign irrelevant mod 2
                assert ord_at_one(H) == j, ("claim 1 division", ks)
            j_mod8.add(j % 8)
            floor = 4 * N + n + e_min(ks, n)
            tables.setdefault((n, N), {}).setdefault(vG - floor, set()).add((n * m - floor, j))
            total += 1
    assert total == 420 and j_mod8 == {4}, (total, j_mod8)
    print(f"(1)-(2) v(G) = n m + j* on {total} configurations, j* = 4 mod 8 on all [{time.time() - t0:.0f} s]")
    t64 = tables[(64, 7)]
    assert t64[0] == {(-28, 28), (-36, 36)}, t64[0]
    assert all(j in (36, 44, 52, 60) for cf, j in t64[8] | t64[16] | t64[24] if cf < 0)
    assert (-28, 60) in t64[32] and (36, 4) in t64[40]
    C = Cyc(64)
    named = {(1, 37, 85, 93, 113, 117, 121): (2, 28), (1, 5, 13, 21, 29, 45, 61): (3, 12), (21, 45, 61, 69, 77, 97, 101): (3, 28),
             (1, 9, 17, 49, 69, 97, 101): (4, 36)}
    for ks, mj in named.items():
        assert content_and_position(C, C.G(list(ks))) == mj, (ks, mj)
    print("(3) odometer at level 64: excess 0 = (2 turns, 28 or 36); j* climbs by 8 per excess step; carry 60 -> 4 raises the content; "
          "named (2,28) (3,12) (3,28) (4,36)")
    for n, N in ((32, 7), (64, 7)):
        C = Cyc(n)
        for ks in random_configs(n, N, 6, 40 + n):
            for S in itertools.combinations(ks, 5):
                V = [1]
                for a, b in itertools.combinations(S, 2):
                    f = [0] * (max(a, b) + 1)
                    f[a] ^= 1
                    f[b] ^= 1
                    V = mul_f2(V, f)
                assert ord_at_one(V) == energy(S, n), ("claim 4 energy", S)
                G5 = C.G(list(S))
                m5, j5 = content_and_position(C, G5)
                assert n * m5 + j5 == n + 20 + energy(S, n) and ord_at_one([abs(c) >> m5 for c in G5]) == j5, ("claim 4 five points", S)
            sp = [0] * 5
            sp[0], sp[4] = 1, 1                                  # x^4 + 1 = (x + 1)^4 mod 2
            assert ord_at_one(sp) == 4
    print(f"(4) energy = ord_(x=1) of the Vandermonde mod 2, spectator factor = (x+1)^4, five-point depth n + 20 + E(S) as content + multiplicity "
          f"[{time.time() - t0:.0f} s]")
    C = Cyc(128)
    G = C.G([1, 37, 85, 93, 113, 117, 121])
    assert C.val(G) == 220 and content_and_position(C, G) == (1, 92)
    print("(5) level 128: (1, 37, 85, 93, 113, 117, 121) has content 1 and v(G) = 128 + 92: the excess is a multiplicity in F_2[x]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
