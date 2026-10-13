"""o026rm -- the radix law and the octave-chord basis: the depth of the certificate is the first nonzero digit of its expansion in a basis
adapted to the valuation, with no ties; in the full polygon the law is a parity tree on the antipodal count differences with exactly one
tick at every tie, in the real tower c_(2n)^2 = c_n + 2 it is a tie-free recursion, the depth equals the Lucas order whenever the Lucas
order is below the level, and on every live reading tested the depth completes the same number of turns as the Lucas order
(framework section 226).

Setting.  Psi = sum_(a < n) L(a) zeta^a in the power basis of Z[zeta_(2n)] (zeta^(a+n) = -zeta^a), L(a) = C(a) - C(a + n) with C the counts
of the ray polynomial of o026ns reduced modulo 2n; depth in level-n units (v(2) = n); j0 = Lucas order = ord_(x+1) of Psi mod 2 = 12 + 8 j'
with j' = ord_c of P~ mod 2 (section 205: Psi = t^-6 (t^4 - 1)^3 P~(c), c = t^4 + t^-4).  Real tower: c_n = 2 cos(4 pi / n), level n = 8 2^k,
v(c_n) = 1, v(2) = 2^k; phi(c) = c^2 - 2 is the Frobenius lift and the inclusion of levels: P(c_n) = phi(P)(c_(2n)).

Claims.
  (1) [P] parity split in the polygon: Psi = E + zeta O with E, O on the half polygon; if the depths differ the parent is twice the smaller
          (ultrametric, strict); if they are equal the parent is exactly one side deeper: E + zeta O = pi^d (2 - pi)^d (eps_E + (1 - pi) eps_O)
          and eps_E + eps_O = 2 mod pi^2 while 2 is at least two sides deep on every polygon with four or more vertices.  Leaves are the
          integers L(a).  [T] the evaluation equals the true depth on the sixteen lift patterns of the orbit at 256, 128, 64 and on thirty
          random live sets; unrolled, depth = n mu + sum over the tie nodes of n / (node size): depth / n = mu . t_1 t_2 ... in binary, mu the
          2-content of Psi mod (x^n + 1) and the t_j the tie bits; the orbit at 256 ties at the nodes 2, 8, 64: 128 + 32 + 4 = 164 = j0.
  (2) [P] real tower: P = phi(A) + c phi(B) with A = E_P(c + 2), B = O_P(c + 2) (even and odd parts shifted by two), and
          d_(2n)(P) = min(2 d_n(A), 1 + 2 d_n(B)), even against odd, never a tie; d_8(P) = v2(P(0)).  Unrolled: Psi = t^-6 (t^4-1)^3 sum_w
          beta_w a_w with beta_w = prod_i phi^i(c)^(w_i) the products of the chords of the octaves in the bits of w, valuations 0 .. 2^k - 1
          all distinct, a_w integers, and depth = 12 + 8 min_w (w + 2^k v2(a_w)): the first nonzero digit, turns = v2 of the least divisible
          coordinate, position = its address.  [T] exact on every live reading of thirty-six sets at 5, 7, 9 points.
  (3) [P] one-turn lemma: if j0 < n then depth = j0 (Psi = (x+1)^j0 U + 2 V and 2 V is a full turn deep).  [T] on every reading with j0 < n.
  (4) [M] turn conservation: floor(depth / n) = floor(j0 / n), i.e. mu = floor(j0 / n), on all live readings (16 lifts x 3 levels and the
          random sets at 256, 128, 64; 192 of 192 in the longer scratch run radix_turns.py with 96 sets).  Consequence: depth <= j0 + n - 1 -
          (j0 mod n) < j0 + n, the bound of section 223 as an invariant.  Not proved.
  (5) [T] the orbit family: the sixteen lifts have Lucas orders 164 (eight), 196 (four), 212 (two), 220, 228; at 256 and 128 every lift reads
          its Lucas order (the reading 196 of the lift 113 at 128 is its Lucas order, not a fold accident); the fold 128 -> 64 is where the
          events are: the four lifts with j0 = 196 read 212, 212, 228, 220 (gains 16, 16, 32, 24, tie lemma cap n/2 = 32 attained) and the
          lifts with j0 = 212, 220, 228 read 196 (losses), all inside turn 3 = [192, 256).
Runtime: about 6 min.
"""
import itertools
import random
import sys
import time
from collections import Counter
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026ns_chebyshev_line as ns  # noqa: E402
from o026gi_coset_law import Cyc  # noqa: E402

CYC = {}


def v2(x):
    return (x & -x).bit_length() - 1


def ray(ks):
    coeffs, off = ns.psi_poly(ks)
    return [int(c) for c in coeffs], off


def Lvec(coeffs, off, n):
    C = [0] * (2 * n)
    for i, c in enumerate(coeffs):
        C[(i - off) % (2 * n)] += c
    return [C[a] - C[a + n] for a in range(n)]


def lucas(coeffs):
    """ord_(x+1) of the ray polynomial mod 2 (synthetic division by x + 1 is the prefix xor)."""
    bits = [c & 1 for c in coeffs]
    j = 0
    while any(bits):
        if sum(bits) % 2:
            return j
        q, r = [], 0
        for b in bits:
            r ^= b
            q.append(r)
        bits, j = q[:-1], j + 1
    return None


def radix(L):
    """(depth of sum_a L(a) zeta^a in units v(2) = len(L), sizes of the tie nodes on the first-digit path); None for zero."""
    n = len(L)
    if n == 1:
        return (None if L[0] == 0 else v2(abs(L[0]))), []
    vE, tE = radix(L[0::2])
    vO, tO = radix(L[1::2])
    if vE is None and vO is None:
        return None, []
    if vE is None:
        return 2 * vO, tO
    if vO is None:
        return 2 * vE, tE
    if vE != vO:
        return 2 * min(vE, vO), (tE if vE < vO else tO)
    return 2 * vE + 1, tE + [n]


def ptilde(ks):
    coeffs, off = ns.psi_poly(ks)
    q = ns.divide(coeffs, ns.poly_pow([-1, 0, 0, 0, 1], 3))
    R = ns.to_chebyshev(q, off - 6, 0)
    return [R.get(e, 0) for e in range(max(R) + 1)]


def shift2(P):
    out = [0] * len(P)
    for e, a in enumerate(P):
        if a:
            for f in range(e + 1):
                out[f] += a * comb(e, f) * 2 ** (e - f)
    return out


def d_tower(P, k):
    """valuation of P(c_n), n = 8 2^k, in units v(c_n) = 1; None for zero; asserts that no tie ever occurs."""
    if not any(P):
        return None
    if k == 0:
        return None if P[0] == 0 else v2(abs(P[0]))
    vE, vO = d_tower(shift2(P[0::2]), k - 1), d_tower(shift2(P[1::2]), k - 1)
    if vE is None and vO is None:
        return None
    if vE is None:
        return 1 + 2 * vO
    if vO is None:
        return 2 * vE
    assert 2 * vE != 1 + 2 * vO
    return min(2 * vE, 1 + 2 * vO)


def ordc(P):
    return next((e for e, a in enumerate(P) if a % 2), None)


def true_depth(ks, n):
    C = CYC.setdefault(n, Cyc(n))
    v = C.val(C.G([k % (2 * n) for k in ks]))
    return None if v is None else v - n


def live(ks, L):
    return all((a - b) % (2 * L) not in (0, L) for a, b in itertools.combinations(ks, 2))


def readings(ks, levels):
    coeffs, off = ray(ks)
    j0 = lucas(coeffs)
    P = ptilde(ks)
    assert j0 == 12 + 8 * ordc(P)
    out = []
    for n in levels:
        if not live(ks, n):
            continue
        L = Lvec(coeffs, off, n)
        r, ties = radix(L)
        d = true_depth(ks, n)
        assert r == d, (ks, n, r, d)
        if d is None:
            continue
        mu = min(v2(abs(x)) for x in L if x)
        assert n * mu <= d < n * (mu + 1) and d == n * mu + sum(n // m for m in ties)  # (1)
        dt = d_tower(P, (n // 8).bit_length() - 1)
        assert dt is not None and 12 + 8 * dt == d  # (2)
        if j0 < n:
            assert d == j0  # (3)
        assert mu == j0 // n, (ks, n, d, j0)  # (4)
        out.append((n, d, ties))
    return j0, out


def run():
    base = [1, 5, 9, 17, 33, 37, 49]
    lifts = [base[:3] + [k + 64 * b for k, b in zip(base[3:], bits)] for bits in itertools.product((0, 1), repeat=4)]
    j0s, at64, count = Counter(), [], 0
    for ks in lifts:
        j0, out = readings(ks, (256, 128, 64))
        j0s[j0] += 1
        count += len(out)
        for n, d, ties in out:
            if n == 256 and ks == base:
                assert ties == [2, 8, 64] and d == 164
            if n > 64:
                assert d == j0
            else:
                at64.append((j0, d))
    assert dict(j0s) == {164: 8, 196: 4, 212: 2, 220: 1, 228: 1}, dict(j0s)
    assert sorted(d - j0 for j0, d in at64 if j0 == 196) == [16, 16, 24, 32]
    assert all(d == 196 for j0, d in at64 if j0 > 196) and all(d == 164 for j0, d in at64 if j0 == 164)
    assert all(192 <= d < 256 for j0, d in at64 if j0 >= 192)
    rng = random.Random(226)
    for N, bound, want in ((7, 512, 10), (5, 512, 6), (9, 512, 4)):
        got = 0
        while got < want:
            ks = sorted(rng.sample(range(1, bound, 4), N))
            if not live(ks, 256):
                continue
            _, out = readings(ks, (256, 128, 64))
            count += len(out)
            got += 1
    return count


if __name__ == "__main__":
    t0 = time.time()
    k = run()
    print(f"(1)-(4) radix law, tower recursion (no ties), one-turn lemma and turn conservation exact on {k} live readings; (5) orbit family: Lucas orders 164x8, 196x4, 212x2, 220, 228; fold 128 -> 64 gains 16, 16, 24, 32 and losses to 196, all inside turn 3")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
