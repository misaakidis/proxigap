"""o026qn -- the bridge from the skeleton to the excess, measured (Kummer note section 27.8; framework sections 94, 113, 115, 166, 173, 178).

Conventions of o026gi / o026lz.  Level n, chiral points k = 1 mod 4 (class j = (k - 1)/4 mod n/4, lift bit = k div n), certificate
G = Cyc(n).G(ks).  Units: 1 tick = v(zeta_2n - 1); n ticks = v(2) = one turn = one binary digit; 8 ticks = one byte; 4 ticks = one T-unit.
  excess   := v(G) - (4N + n + E_min)                                  (o026lz)
  skeleton := v(S1) - 20 - E_min,   S1 = sum_{|S|=5} Vand(eta_S),   eta_k = x^k + x^-k at the lifted exponents
              (framework section 115: v(S1) - 20 - E_min = det excess / 2, the skeleton of section 94)
  u        := excess - skeleton                                         (framework section 94), so excess = skeleton + u in ticks.
  B        := 4 [(e_C - e_min) + W_even - 1]  (the proved uniform law, skeleton <= B; maximum 2n - 36 over shapes at 64 and 128).
A seed has >= 2 quarter-turn pairs (j, j + n/8).  Every level-n configuration is the fold of a pair-free level-2n one (k read mod 4n), so a
level-n seed is a seed at its birth level (checked on the named rows).

Claims.
  (1) [T] Named rows (all CORE2 hypotheses: N odd, k = 1 mod 4, no two points equal or opposite; G != 0):
          (64, 7)   (1,9,17,49,69,97,101)                       excess 112, skeleton 44,  u 68,  B 60,  3 pairs
          (64, 11)  (65,5,73,13,17,85,25,37,113,117,57)         excess 184, skeleton 44,  u 140, B 60,  4 pairs
          (64, 13)  (1,5,9,77,17,21,25,33,37,105,109,49,57)     excess 176, skeleton 68,  u 108, B 92 = 2n - 36, 6 pairs
          (128, 27) (129,5,9,13,145,25,29,33,165,41,173,49,185,61,193,69,201,205,81,89,225,229,105,237,241,249,253)
                                                                 excess 344, skeleton 196, u 148, B 220 = 2n - 36, 13 pairs.
  (2) [T] The alignment law of framework section 113 across N, on a seeded sample of 416 configurations (level 64: N = 7, 9, 11, 13;
          level 128: N = 9, 11; 395 aligned, 21 half-byte):
          excess = 0 mod 8; skeleton = 0 or 4 mod 8; skeleton = 0 mod 8 => u = 0; skeleton = 4 mod 8 => u = 4 mod 8, u >= 4; and
          skeleton <= B, with skeleton <= B - 16 when skeleton = 4 mod 8 (the complement lemma: u lives only where the proved bound has slack 16).
  (3) [T] Near-cubes (a digit cube c + <2^d1, ..., 2^dm> plus or minus one point, N odd) have u = 0 and skeleton = 0 mod 8: all Galois
          orbits at 64 for N = 7, 9 (15 each) and N = 15 (1), a seeded sample at 128 (N = 9, 17, 31; 46 class sets in all), with the maxima
          72 (nine points, 64) and 152 (nine points, 128; framework section 94's nine-point maximum), 200 (N = 17) and 208 (N = 31).
  (4) [T] The lift flag law: over all lifts of a class set, the superlevel sets {L in F_2^N : excess >= e} are a chain of affine
          subspaces.  Seven-point class set of (1,9,17,49,69,97,101): excess 48 -> 80 -> 96 -> 104 -> 112 on dimensions 7 -> 6 -> 5 -> 4 -> 3.
          Eleven-point class set of (1): 48 -> 72 -> 80 -> 96 -> 104 -> 112 -> 120 -> 128 -> 136 -> 144 -> 184 on dimensions 11 -> ... -> 1.
  (5) [X] The Euler / characteristic-0 hypothesis "excess = v(characteristic-0 lift of sigma_5 on the cosine points) - (20 + E_min)".
          The three characteristic-0 lifts S1 (signed Vandermondes), P1 = sum_S prod_{i<j in S} (eta_i + eta_j) and the characteristic-0
          Schur polynomial s_{4321}(eta) (Jacobi-Trudi) have depth exactly 20 + E_min + skeleton on every lift (44 on all 128 lifts of the
          seven-point class set, 44 on one lift per excess level of the eleven-point one), while the excess runs 48..112 and 48..184.
          u is not a carry of sigma_5; it lives in the certificate's committee weights and in the lift bits (claim 4).
  (6) [X] "excess <= 2n - 16 for every N" (the seven-point value carried forward as the target of framework sections 166, 178 and the [D]
          reading of its depth target) and "u <= n + 4 at every level" (link (U) of section 178) fail for seeds with N >= 11:
          (64, 11) excess 184 > 112 and u 140 > 68; (64, 13) excess 176 > 112, u 108 > 68; (128, 27) excess 344 > 240, u 148 > 132.
          At (64, 11) the skeleton half (S) still holds (44 = n - 20): the failure is entirely in u.
  (7) [T] / [C] The seed birth bound of CORE2 (framework section 166): B(64) >= 184 = 2n + 56 and B(128) >= 344 = 2n + 88.  With the
          scratch runs below, the level-64 maxima over odd N are 112 (N = 7), 72 (9), 184 (11), 176 (13), 80 (15), so B(64) = 184 over odd N
          (N = 15 on sampled lifts).  The skeleton half of a linear B(n) is the proved uniform law (skeleton <= 2n - 36); the u half is
          [C] (U_lin): on odd-offset seeds at their birth level, u <= c n for a constant c.  With (U_lin), L4 gives
          excess < (5/2)n + (2n - 52) + c n.  (O) and the nonvanishing of the cancelling seeds are untouched.

  (8) The alignment law read through the quarter turn sigma: x -> x^(1 + n/2) (the twist).
      (a) [P] Channel lemma.  S1 is fixed by x -> -x (ten factors per Vandermonde) and by conjugation, so it lies in L+, the real subfield
          of Q(zeta_n), on which sigma is an involution with fixed field F, [L+ : F] = 2, totally ramified.  Valuations in ticks: F-elements
          are 0 mod 8; sigma-odd elements are theta F with theta = x^2k + x^-2k (sigma-odd, depth 4), so they are 4 mod 8.  Hence
          S1 = A + B (A sigma-even, B sigma-odd) with v(A) = 0, v(B) = 4 mod 8 and v(S1) = min(v(A), v(B)): the skeleton is aligned exactly
          when the sigma-odd channel leads.  One Vandermonde is aligned (depth 20 + E = 4 mod 8, its odd channel leads); a half-byte skeleton
          is a sum of aligned terms whose odd channel cancels past the even one.
      (b) [P] u = skeleton mod 8.  v(G) = 4 mod 8 (framework section 66, conjugation), energies are 0 mod 8 (k = 1 mod 4: chords >= 4, and
          the chords of exactly 4 come in a(5 - a) in {0, 4, 6} pairs), n and 4(N - 5) are 0 mod 8, so u = 4 - v(S1) = skeleton mod 8.
          So skeleton = 4 mod 8 forces u = 4 mod 8 and u != 0, and an aligned skeleton forces u = 0 mod 8.
      (c) [T] The rest of the law: u >= 0 (the lower squeeze, framework section 87) and u = 0 on aligned skeletons (152 seeded checks here;
          10,801 aligned and 596 half-byte random configurations at 64 in scratch, all of them).
  (9) [T] The first flag step is the odd channel: on a half-byte skeleton u = 4 exactly when v(B) = v(S1) + 4, and u >= 12 exactly when
      v(B) >= v(S1) + 12 (596 of 596 in scratch).  Over the lifts of the named seven- and eleven-point class sets the first flag condition is
      this one; beyond it the channel gap stays 28 resp. 12 while u climbs to 68 resp. 140, so the later steps are not read from S1 (they
      live in the units, framework section 94).
  (10) [X] The lift function is not a quadratic form (the Gauss-sum / Arf reading): third differences of the excess over F_2^N do not vanish,
      and the F_2-degree of the byte bit (excess / 8 mod 2) is 4 and 10, the number of flag steps; a quadratic form gives degree <= 2, and a
      linearly twisted Gauss sum has constant modulus, not a staircase.  [P] given the flag law of (4): steps <= N - 1, since the all-ones
      lift (x -> -x on every point) fixes G (G is even, framework section 67); [T] the stabiliser of the excess has dimension 3 and 1, the
      dimension of the deepest flag set, so steps = N - dim(stabiliser) there.
Scratch runs (jetL; not repeated here): cubeorb.py (level 64, one class set per Galois orbit k -> a k, a = 1 mod 4, every lift: N = 11, 273
orbits, maximum 184, two orbits above 112; N = 13, 35 orbits, maximum 176, one orbit above 112; no vanishing; the alignment law on every
orbit and lift), cubes.py (near-cubes: at 64 every orbit with every lift for N = 7, 9; at 128 N = 7 (81 orbits, every lift), 9 (243), 15 (31),
17 (31), 31 (1) on sampled lifts), umeasure.py / umeasure128.py (all odd-N shapes at 64, all nine- and eleven-point shapes and the 232 shapes
with B >= 212 at 128, sampled), dlib.py (affine descent over the lift cube using claim 4: reproduces 112 / 184 / 176 at 64 and finds 344 at 128).
Runtime: about 60 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time
from math import comb

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026lz_nine_points_and_seed_step import excess, v2  # noqa: E402

_C = {}


def cyc(n):
    if n not in _C:
        _C[n] = Cyc(n)
    return _C[n]


def emin(n, ks):
    return min(sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(T, 2)) for T in itertools.combinations(ks, 5))


def rot(n, a, e):
    """a * x^e in Z[x]/(x^n + 1), x = zeta_2n"""
    e %= 2 * n
    s = 1
    if e >= n:
        e, s = e - n, -1
    return [-s * a[i - e + n] for i in range(e)] + [s * a[i - e] for i in range(e, n)]


def smul(n, a, terms):
    r = [0] * n
    for c, e in terms:
        r = [p + c * q for p, q in zip(r, rot(n, a, e))]
    return r


def S1(n, ks):
    """sum over 5-subsets (index order) of det[eta_b^c], c = 0..4, = Vand(eta_S): column DP, the sign counts inversions"""
    F = {0: cyc(n).mono(0)}
    for k in ks:
        G = dict(F)
        for S, val in F.items():
            for c in range(5):
                if S >> c & 1:
                    continue
                sign = -1 if bin(S >> (c + 1)).count("1") % 2 else 1
                p = smul(n, val, [(sign * comb(c, m), k * (c - 2 * m)) for m in range(c + 1)])
                T = S | 1 << c
                G[T] = [a + b for a, b in zip(G[T], p)] if T in G else p
        F = G
    return F[31]


def P1(n, ks):
    r = [0] * n
    for B in itertools.combinations(ks, 5):
        t = cyc(n).mono(0)
        for a, b in itertools.combinations(B, 2):
            t = smul(n, t, [(1, a), (1, -a), (1, b), (1, -b)])
        r = [p + q for p, q in zip(r, t)]
    return r


def schur4321(n, ks):
    C = cyc(n)
    h = [C.mono(0)] + [[0] * n for _ in range(7)]
    for k in ks:
        for d in range(1, 8):
            h[d] = [p + q for p, q in zip(h[d], smul(n, h[d - 1], [(1, k), (1, -k)]))]
    lam = (4, 3, 2, 1)
    H = lambda m: h[m] if 0 <= m <= 7 else [0] * n
    M = [[H(lam[i] - i + j) for j in range(4)] for i in range(4)]
    r = [0] * n
    for p in itertools.permutations(range(4)):
        sg = (-1) ** sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b])
        t = C.mono(0)
        for i in range(4):
            t = C.mul(t, M[i][p[i]])
        r = [a + sg * b for a, b in zip(r, t)]
    return r


def depth(n, el, E):
    return cyc(n).val(el) - 20 - E


def skeleton(n, ks):
    return depth(n, S1(n, ks), emin(n, ks))


# ---- the proved bound B (j-coordinates, T-units times 4) ----
def jchord(a, b):
    return 1 << v2(abs(a - b))


def trie(J):
    def rec(S, pos):
        if len(S) == 1:
            return ("L",)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1:
            d += 1
        return (d, rec([j for j in S if not (j >> d) & 1], d + 1), rec([j for j in S if (j >> d) & 1], d + 1))
    return rec(sorted(J), 0)


def W_even(J):
    def rec(t):
        if t[0] == "L":
            return set()
        EA, EB = rec(t[1]), rec(t[2])
        return EA | EB | {1 << t[0]} | {w + (1 << t[0]) for w in EA & EB}
    return max(rec(trie(J)))


def Bbound(js):
    part = {}
    for p in js:
        best = max(jchord(p, z) for z in js if z != p)
        near = [z for z in js if z != p and jchord(p, z) == best]
        if len(near) == 1:
            q = near[0]
            b2 = max(jchord(q, z) for z in js if z != q)
            if b2 == best and [z for z in js if z != q and jchord(q, z) == b2] == [p]:
                part[p] = q
    e_min = e_C = 10 ** 9
    for B in itertools.combinations(js, 5):
        e = sum(jchord(a, c) for a, c in itertools.combinations(B, 2))
        e_min = min(e_min, e)
        if not [x for x in B if x in part and part[x] not in B]:
            e_C = min(e_C, e)
    return 4 * (e_C - e_min + W_even(js) - 1)


def classes(n, ks):
    return tuple(sorted(((k % n) - 1) // 4 for k in ks))


def pairs(n, js):
    return sum(1 for j in js if j < n // 8 and j + n // 8 in js)


def core2(n, ks):
    assert len(ks) % 2 == 1 and all(k % 4 == 1 for k in ks) and len({k % n for k in ks}) == len(ks), ks


def lifted(n, cls, L):
    return [c + n * ((L >> i) & 1) for i, c in enumerate(cls)]


def affine(S):
    S = sorted(S)
    a, basis = S[0], []
    for s in S[1:]:
        r = s ^ a
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(S) == 2 ** len(basis), len(basis)


ROWS = [
    (64, [1, 9, 17, 49, 69, 97, 101], 112, 44, 60, 3),
    (64, [65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], 184, 44, 60, 4),
    (64, [1, 5, 9, 77, 17, 21, 25, 33, 37, 105, 109, 49, 57], 176, 68, 92, 6),
    (128, [129, 5, 9, 13, 145, 25, 29, 33, 165, 41, 173, 49, 185, 61, 193, 69, 201, 205, 81, 89, 225, 229, 105, 237, 241, 249, 253], 344, 196, 220, 13),
]

if __name__ == "__main__":
    t0 = time.time()

    # (1) named rows
    for n, ks, ex, sk, B, pr in ROWS:
        core2(n, ks)
        js = classes(n, ks)
        assert excess(cyc(n), ks) == ex and skeleton(n, ks) == sk and Bbound(js) == B and pairs(n, js) == pr, (n, ks)
        assert sk <= B
        pre = [k % (2 * n) for k in ks]  # the level-2n preimage (k read mod 4n) is pair-free: the row is a seed at its birth level
        assert pairs(2 * n, classes(2 * n, pre)) == 0 and len({k % (2 * n) for k in pre}) == len(ks)
    assert ROWS[2][4] == 2 * 64 - 36 and ROWS[3][4] == 2 * 128 - 36
    print(f"(1) named rows: excess 112 / 184 / 176 at 64 and 344 at 128; skeleton 44 / 44 / 68 / 196; u 68 / 140 / 108 / 148 [{time.time() - t0:.0f} s]")

    # (2) the alignment law across N, and the complement lemma
    rnd = random.Random(26)
    seen = {0: 0, 4: 0}
    upos = 0
    for n, N, ncls, nl in ((64, 7, 40, 3), (64, 9, 30, 3), (64, 11, 30, 3), (64, 13, 20, 3), (128, 9, 16, 2), (128, 11, 12, 2)):
        for _ in range(ncls):
            js = sorted(rnd.sample(range(n // 4), N))
            cls = [1 + 4 * j for j in js]
            B = Bbound(tuple(js))
            for _ in range(nl):
                ks = lifted(n, cls, rnd.randrange(1 << N))
                ex, sk = excess(cyc(n), ks), skeleton(n, ks)
                u = ex - sk
                assert ex is not None and ex % 8 == 0 and sk % 8 in (0, 4) and u >= 0 and sk <= B, (ks, ex, sk, B)
                seen[sk % 8] += 1
                if sk % 8 == 0:
                    assert u == 0, (ks, ex, sk)
                else:
                    assert u % 8 == 4 and sk <= B - 16, (ks, ex, sk, B)
                    upos += 1
    assert seen[0] > 100 and seen[4] >= 10 and upos == seen[4], seen
    print(f"(2) alignment law: {seen[0]} aligned (u = 0), {seen[4]} half-byte (u = 4 mod 8, skeleton <= B - 16) [{time.time() - t0:.0f} s]")

    # (3) near-cubes: u = 0
    def canon(n, js):
        return min(tuple(sorted(((a * (1 + 4 * j)) % n - 1) // 4 for j in js)) for a in range(1, n, 4))

    def near_cubes(n, m, plus):
        D = (n // 4).bit_length() - 1
        out = set()
        for dims in itertools.combinations(range(D), m):
            fixed = [d for d in range(D) if d not in dims]
            for fv in range(1 << len(fixed)):
                c = sum(((fv >> i) & 1) << d for i, d in enumerate(fixed))
                cube = {c + sum(((e >> i) & 1) << d for i, d in enumerate(dims)) for e in range(1 << m)}
                for p in range(n // 4):
                    if plus and p not in cube:
                        out.add(canon(n, cube | {p}))
                    if not plus and p in cube:
                        out.add(canon(n, cube - {p}))
        return sorted(out)

    rnd = random.Random(3)
    tests = [(64, js, 4) for js in near_cubes(64, 3, False) + near_cubes(64, 3, True) + near_cubes(64, 4, False)]
    assert len(tests) == 31
    tests += [(128, js, 1) for js in rnd.sample(near_cubes(128, 3, True), 12)]
    tests += [(128, (0, 1, 4, 8, 9, 16, 17, 24, 25), 2), (128, (0, 1, 2, 4, 5, 8, 9, 12, 13, 16, 17, 20, 21, 24, 25, 28, 29), 1),
              (128, tuple(range(31)), 1)]
    best = {}
    for n, js, nl in tests:
        cls = [1 + 4 * j for j in js]
        for t in range(nl):
            ks = lifted(n, cls, rnd.randrange(1 << len(js)) if t else 0)
            ex, sk = excess(cyc(n), ks), skeleton(n, ks)
            assert sk % 8 == 0 and ex == sk, (n, js, ex, sk)
            best[(n, len(js))] = max(best.get((n, len(js)), 0), sk)
    assert best[(64, 9)] == 72 and best[(128, 9)] == 152 and best[(128, 17)] == 200 and best[(128, 31)] == 208
    print(f"(3) near-cubes: u = 0 on {len(tests)} class sets; nine-point maxima 72 (64) and 152 (128) are cubes plus a point [{time.time() - t0:.0f} s]")

    # (4) the lift flag law
    for ks, vals, dims in (([1, 9, 17, 49, 69, 97, 101], [48, 80, 96, 104, 112], [7, 6, 5, 4, 3]),
                           ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184],
                            [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1])):
        n = 64
        cls = [k % n for k in ks]
        E = {L: excess(cyc(n), lifted(n, cls, L)) for L in range(1 << len(cls))}
        got_v = sorted(set(E.values()))
        got_d = []
        for e in got_v:
            ok, d = affine([L for L in E if E[L] >= e])
            assert ok, (ks, e)
            got_d.append(d)
        assert got_v == vals and got_d == dims, (got_v, got_d)
    print(f"(4) flag law: superlevel sets affine, 48..112 on dims 7..3 and 48..184 on dims 11..1 [{time.time() - t0:.0f} s]")

    # (5) [X] the characteristic-0 lifts of sigma_5 do not see u
    n = 64
    cls = [1, 9, 17, 49, 5, 33, 37]
    exs = set()
    for L in range(1 << 7):
        ks = lifted(n, cls, L)
        E = emin(n, ks)
        exs.add(excess(cyc(n), ks))
        assert depth(n, S1(n, ks), E) == 44 and depth(n, schur4321(n, ks), E) == 44, ks
        if L % 16 == 0:
            assert depth(n, P1(n, ks), E) == 44, ks
    assert exs == {48, 80, 96, 104, 112}
    cls = [1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57]
    lev = {}
    for L in range(1 << 11):
        lev.setdefault(excess(cyc(n), lifted(n, cls, L)), L)
    for ex, L in lev.items():
        ks = lifted(n, cls, L)
        E = emin(n, ks)
        assert depth(n, S1(n, ks), E) == 44 and depth(n, schur4321(n, ks), E) == 44 and depth(n, P1(n, ks), E) == 44, (ks, ex)
    assert sorted(lev) == [48, 72, 80, 96, 104, 112, 120, 128, 136, 144, 184]
    print(f"(5) [X] Euler: S1, P1, s4321 at depth floor + 44 on every lift; excess 48..112 and 48..184 [{time.time() - t0:.0f} s]")

    # (6) [X] the 2n - 16 target and u <= n + 4 for N >= 11
    for n, ks, ex, sk, B, pr in ROWS[1:]:
        assert ex > 2 * n - 16 and ex - sk > n + 4
    assert ROWS[1][3] <= 64 - 20  # (S) holds at (64, 11); the failure is in u
    print(f"(6) [X] excess <= 2n - 16 and u <= n + 4 fail at (64, 11), (64, 13), (128, 27) [{time.time() - t0:.0f} s]")

    # (7) the birth bound data
    assert ROWS[1][2] == 2 * 64 + 56 and ROWS[3][2] == 2 * 128 + 88 and all(r[5] >= 2 for r in ROWS)
    print(f"(7) seeds at birth level: B(64) >= 184 = 2n + 56, B(128) >= 344 = 2n + 88; (U_lin) is [C] [{time.time() - t0:.0f} s]")

    # ---- (8)-(10): the quarter-turn channels of S1, the alignment law mod 8, the first flag step, and the lift function ----
    def galois(n, el, a):
        """x -> x^a on Z[x]/(x^n + 1)"""
        r = [0] * n
        for i, c in enumerate(el):
            if c:
                r = [p + c * q for p, q in zip(r, cyc(n).mono(i * a))]
        return r

    def channels(n, ks):
        """(v(S1), v(G), E_min, v(A), v(B)): S1 = A + B, A fixed and B negated by the quarter turn sigma: x -> x^(1 + n/2)"""
        C = cyc(n)
        s = S1(n, ks)
        sg = galois(n, s, 1 + n // 2)
        return (C.val(s), C.val(C.G(ks)), emin(n, ks), C.val([p + q for p, q in zip(s, sg)]) - n,
                C.val([p - q for p, q in zip(s, sg)]) - n)

    # (8a) [P] the channel lemma.  S1 is fixed by x -> -x and by conjugation, so it lies in L+ (the real subfield of Q(zeta_n)), on which
    # sigma is an involution; L+ is totally ramified of degree 8 over the fixed field F of sigma, so sigma-even elements have v = 0 mod 8,
    # and sigma-odd ones v = 4 mod 8 (their ratios lie in F, and theta = x^2k + x^-2k is sigma-odd of depth 4).
    for n in (32, 64, 128):
        C = cyc(n)
        for k in (1, 5, 9, 13):
            th = C.add(C.mono(2 * k), C.mono(-2 * k))
            assert galois(n, th, 1 + n // 2) == C.scal(-1, th) and C.val(th) == 4
    rnd = random.Random(8)
    stat = {"aligned": 0, "half": 0}
    for n, N, reps in ((32, 5, 20), (64, 5, 20), (64, 7, 60), (64, 9, 40), (128, 7, 12)):
        for _ in range(reps):
            js = sorted(rnd.sample(range(n // 4), N))
            ks = [1 + 4 * j + n * rnd.randrange(2) for j in js]
            s = S1(n, ks)
            assert galois(n, s, 1 + n) == s and galois(n, s, -1) == s, ks       # x -> -x and conjugation fix S1
            vS, vG, E, vA, vB = channels(n, ks)
            assert vA % 8 == 0 and vB % 8 == 4 and vS == min(vA, vB), (ks, vA, vB, vS)   # (8a) [P] channels on two rungs, no cancellation
            sk, u = vS - 20 - E, vG - (4 * N + n + E) - (vS - 20 - E)
            assert E % 8 == 0 and vG % 8 == 4                                    # [P] energies 0 mod 8; v(G) = 4 mod 8 (framework section 66)
            assert (u - sk) % 8 == 0                                              # (8b) [P] u = skeleton mod 8
            if N == 5:
                assert sk == 0 and vB == vS and u == 0                            # (8a) one Vandermonde: depth 20 + E = 4 mod 8, odd channel leads
            aligned = vB < vA
            assert aligned == (sk % 8 == 0)                                       # (8b) [P] aligned <=> the sigma-odd channel leads
            assert (u == 0) if aligned else (u % 8 == 4 and u >= 4)              # (8c) [T] the rest of the alignment law
            if not aligned:
                assert (u == 4) == (vB == vS + 4) and (u >= 12) == (vB >= vS + 12), (ks, u, vB - vS)   # (9) [T] the first flag step
            stat["aligned" if aligned else "half"] += 1
    assert stat["aligned"] >= 100 and stat["half"] >= 5, stat
    print(f"(8) channels: {stat['aligned']} aligned, {stat['half']} half-byte; v(A) = 0, v(B) = 4 mod 8, u = skeleton mod 8 [{time.time() - t0:.0f} s]")

    # (9) [T] the first flag step over the lifts of the named class sets: u = 4 exactly where S1's sigma-odd channel is half a byte below
    # S1; beyond it the channel gap is fixed (28 and 12) while u keeps climbing, so later steps are not read from S1.
    n = 64
    for cls, gap in (([1, 9, 17, 49, 5, 33, 37], 28), ([1, 5, 9, 13, 17, 21, 25, 37, 49, 53, 57], 12)):
        seen = set()
        for L in range(0, 1 << len(cls), 1 if len(cls) == 7 else 9):
            ks = lifted(n, cls, L)
            vS, vG, E, vA, vB = channels(n, ks)
            u = vG - (4 * len(cls) + n + E) - (vS - 20 - E)
            assert vS - 20 - E == 44 and ((u == 4) == (vB - vS == 4)) and (u == 4 or vB - vS == gap), (L, u, vB - vS)
            seen.add(u)
        assert 4 in seen and max(seen) >= 60, seen
    print(f"(9) first flag step = the sigma-odd channel of S1 on both named class sets [{time.time() - t0:.0f} s]")

    # (10) [X] the lift function is not quadratic: over all lifts the excess is a staircase of nested linear conditions, whose byte bit
    # has F2-degree equal to the number of steps, and third differences do not vanish.  [P] given the flag law, steps <= N - 1: the all-ones
    # lift (x -> -x on every point) fixes G, since G is even (framework section 67).
    rnd = random.Random(10)
    for ks, steps, top in (([1, 9, 17, 49, 69, 97, 101], 4, 3), ([65, 5, 73, 13, 17, 85, 25, 37, 113, 117, 57], 10, 1)):
        cls = [k % n for k in ks]
        N = len(cls)
        Ex = [excess(cyc(n), lifted(n, cls, L)) for L in range(1 << N)]
        full = (1 << N) - 1
        stab = [a for a in range(1 << N) if all(Ex[L ^ a] == Ex[L] for L in range(1 << N))]
        assert full in stab and len(stab) == 1 << top and len(set(Ex)) - 1 == steps == N - top, (len(stab), len(set(Ex)))
        g = [(e // 8) % 2 for e in Ex]
        for i in range(N):
            for L in range(1 << N):
                if L >> i & 1:
                    g[L] ^= g[L ^ (1 << i)]
        assert max(bin(L).count("1") for L in range(1 << N) if g[L]) == steps
        nz = 0
        for _ in range(400):
            L, a, b, c = (rnd.randrange(1 << N) for _ in range(4))
            nz += sum((-1) ** bin(m).count("1") * Ex[L ^ (a if m & 1 else 0) ^ (b if m & 2 else 0) ^ (c if m & 4 else 0)] for m in range(8)) != 0
        assert nz > 150, nz
    print(f"(10) [X] not a quadratic form: byte-bit degree 4 and 10 = number of steps; stabiliser dims 3 and 1, all-ones lift inside [{time.time() - t0:.0f} s]")
    print("all claims pass.  The prize is not proved.")
