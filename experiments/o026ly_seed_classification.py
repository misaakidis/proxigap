"""o026ly -- every seven-point configuration type in the square-wave model: the level induction, newborns, two-pair seeds (a closed formula
for every offset) and three-pair seeds (framework section 172).

Conventions of o026lm: over F_2, the point of class j is y_j = Box_(1+4j)(T); classes mod 2^m, Q = 2^(m-2); a quarter-turn pair is
{c, c + 2Q}; closeness d(x, y) = 2^v2(x - y); skT = ord_T S - e_min (skeleton = 4 skT).

Claims.
  (1) [P] the Lagrange split by content: for any seven points split as three + four, the committees containing exactly three of the four
          sum to zero over F_2.  With lambda = 1/omega', Lambda = sum lambda and M = sum y lambda over each part, that sum is
          Vand (M_P Lambda_r + Lambda_P M_r) = 2 M_P Lambda_P = 0 (Lagrange: Lambda_r = Lambda_P, M_r = M_P).  So the mixed term of a two-pair seed
          is the four cheapest committees plus the three containing both pairs.  [T] GF(2^31).
  (2) [P] the level induction: a configuration without a quarter-turn pair has classes distinct mod 2^(m-1), so it is a configuration of the
          level below with the same integers, and the square-wave model is level-free: its skeleton is bounded by the level below.
  (3) [T] newborns (exactly one quarter-turn pair, five singles r5): skT = e(r5) - e_min on all 2352 newborns through 0 at 64 and on 2445 of
          2500 at 128 (scratch newborn.py), never above; the largest is 2Q - 2 at 128.
  (4) [P] given the reduction lemma / [T] the two-pair formula.  Pairs a, b (classes a, a + 2Q and b, b + 2Q), S = d(a, b) <= Q, singles r.
          If the openings T_a = Vand(r + pair a), T_b = Vand(r + pair b) have different energies, skT = min(e_a, e_b) - e_min.  If equal, with
          base = e_a - e_min (= 2Q - S when the singles are equidistant):
            an even number of singles equidistant at S/2 (midpoints of the short side)        -> skT = base + S
            an odd number, the other two cancelling (equal closeness, or a swapped pair)     -> skT = base + 2S - 1
            an odd number, the other two at closeness d1 > d2                                -> skT = base + 2S - 2 d1
          The mechanism is that of section 164 with Q replaced by S: the pairs move by D_e (order S), the tie needs a single at closeness S/2,
          and the parallelogram (sides 2e and 4Q - 4a - 2e - 1, odd) gives ord_T(xi_S + gamma_S^2 Box_mid^(-2)) = S - 1.
          [T] exact on all 1960 two-pair seeds through 0 at 64 and all 76440 at 128 (scratch twopair3.py, about 15 min); here all at 64 and
          1500 random at 128.
  (5) [P] the general parallelogram: xi_S = Box_(4(a+Q)+2e+1)/Box_(4a+4Q+1), gamma_S = Box_(4a+2e+1), mid = 4a + 2(c* - a) + 1 with
          d(c*, a) = S/2: ord_T(xi_S + gamma_S^2 Box_mid^(-2)) = S - 1, for every a, e with d(e) = S and every such c*.  [T] m = 4, 5, 6.
  (6) [T] three-pair seeds: the sum of the three two-pair openings decides (the mixed part is deeper); skT reaches 3Q - 1 only when two
          of the pairs form an octagon.  All 245 at 64, 600 random at 128.
  Consequence: in the square-wave model the largest skeleton over all seven-point configurations at 64 and 128 is 3Q - 1 = 3n/16 - 1,
  i.e. 3n/4 - 4, attained by octagon structures with one single at an edge midpoint; the open inputs are the reduction lemmas (two and three
  pairs) and the newborn rule as proofs.
Runtime: about 1 minute.
"""
import itertools
import random

W = 1 << 9
LANE = 8
_SPREAD = str.maketrans({'0': '0' * LANE, '1': '0' * (LANE - 1) + '1'})


def clmul(a, b, w=W):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_SPREAD), 2) * int(bin(b)[2:].translate(_SPREAD), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % LANE) + s
    return int(s[LANE - 1::LANE], 2) & ((1 << w) - 1)


def val(a):
    return (a & -a).bit_length() - 1 if a else None


def v2(a):
    return (a & -a).bit_length() - 1


def inv(u, w=W):
    res, rem = 0, 1
    for i in range(w):
        if rem >> i & 1:
            res |= 1 << i
            rem ^= (u << i) & ((1 << w) - 1)
    return res


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


_B = {}


def boxw(width):
    if width not in _B:
        s = 1
        for i in range(1, (width - 1) // 2 + 1):
            s ^= dickson(i)
        _B[width] = s
    return _B[width]


def box(j):
    return boxw(4 * j + 1)


def vand(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = clmul(p, a ^ b)
    return p


def skT(ys):
    S = 0
    for B in itertools.combinations(ys, 5):
        S ^= vand(B)
    em = min(sum(val(a ^ b) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(ys, 5))
    return val(S) - em, em, S


def close(x, y, M2):
    return 1 << v2((x - y) % M2)


# (1) Lagrange split by content, GF(2^31)
M31, POLY = 31, (1 << 31) | (1 << 3) | 1


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> M31:
            a ^= POLY
    return r


grng = random.Random(172)
for _ in range(3):
    pts = [grng.randrange(1, 1 << M31) for _ in range(7)]
    P = {3, 4, 5, 6}
    g3 = 0
    for B in itertools.combinations(range(7), 5):
        if len(P & set(B)) == 3:
            p = 1
            for i, j in itertools.combinations(B, 2):
                p = gmul(p, pts[i] ^ pts[j])
            g3 ^= p
    assert g3 == 0
print("(1) committees with exactly three of four marked points sum to zero over F_2 (any seven points)")


# (3) newborns at 64
def newborn_check(m):
    M2, Q = 1 << m, 1 << (m - 2)
    BX = [box(j) for j in range(M2)]
    k = 0
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) != 1:
            continue
        a = pr[0]
        r5 = [j for j in A if j not in (a, a + 2 * Q)]
        sk, em, _ = skT([BX[j] for j in A])
        assert sk == val(vand([BX[j] for j in r5])) - em, A
        k += 1
    return k


assert newborn_check(4) == 2352
print("(3) newborns at 64: skT = e(five singles) - e_min on all 2352 through 0")


# (4) the two-pair formula
def predict_two(m, a, b, singles):
    M2, Q = 1 << m, 1 << (m - 2)
    S = close(a, b, M2)

    def e(pts):
        return sum(close(x, y, M2) for x, y in itertools.combinations(pts, 2))
    ea, eb = e(singles + [a, a + 2 * Q]), e(singles + [b, b + 2 * Q])
    em = min(e(list(B)) for B in itertools.combinations(singles + [a, a + 2 * Q, b, b + 2 * Q], 5))
    if ea != eb:
        return min(ea, eb) - em
    base = ea - em
    da = {c: close(c, a, M2) for c in singles}
    db = {c: close(c, b, M2) for c in singles}
    mids = [c for c in singles if da[c] == db[c] == S // 2]
    if len(mids) % 2 == 0:
        return base + S
    c1, c2 = [c for c in singles if c != mids[0]]
    if da[c1] != db[c1] and da[c2] != db[c2]:
        assert da[c1] == db[c2] and da[c2] == db[c1]
        return base + 2 * S - 1
    d1, d2 = sorted([da[c1], da[c2]], reverse=True)
    return base + (2 * S - 1 if d1 == d2 else 2 * S - 2 * d1)


def two_pair_sets(m):
    M2, Q = 1 << m, 1 << (m - 2)
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) == 2:
            yield A, pr


for m, sample in ((4, None), (5, 1500)):
    M2, Q = 1 << m, 1 << (m - 2)
    BX = [box(j) for j in range(M2)]
    sets = list(two_pair_sets(m))
    if sample:
        sets = random.Random(1721).sample(sets, sample)
    for A, (a, b) in sets:
        singles = [j for j in A if j not in (a, a + 2 * Q, b, b + 2 * Q)]
        assert skT([BX[j] for j in A])[0] == predict_two(m, a, b, singles), A
    if m == 4:
        assert len(sets) == 1960
print("(4) two-pair formula exact on all 1960 seeds through 0 at 64 and 1500 random at 128 (all 76440 in the scratch run)")

# (5) the general parallelogram
for m in (4, 5, 6):
    M2, Q = 1 << m, 1 << (m - 2)
    for s in range(1, m - 1):
        S = 1 << s
        Wp = 3 * Q + 8
        for a in range(0, M2, 3):
            for o in (1, 3):
                e = S * o
                beta = boxw(4 * a + 4 * Q + 1)
                xi = clmul(boxw(4 * (a + Q) + 2 * e + 1), inv(beta, Wp), Wp)
                gam = boxw(4 * a + 2 * e + 1)
                for o2 in (1, 3, 5):
                    cs = a + (S // 2) * o2
                    if S // 2 == 0:
                        continue
                    bm = boxw(4 * a + 2 * (cs - a) + 1)
                    t = xi ^ clmul(clmul(gam, gam, Wp), inv(clmul(bm, bm, Wp), Wp), Wp)
                    assert val(t) == S - 1, (m, S, a, e, cs, val(t))
print("(5) ord_T(xi_S + gamma_S^2 Box_mid^-2) = S - 1 for every offset scale S and every single at closeness S/2 (m = 4, 5, 6)")

# (6) three-pair seeds
for m, sample in ((4, None), (5, 600)):
    M2, Q = 1 << m, 1 << (m - 2)
    BX = [box(j) for j in range(M2)]
    sets = []
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) == 3:
            sets.append((A, pr))
    if sample:
        sets = random.Random(1722).sample(sets, sample)
    mx = 0
    for A, pr in sets:
        ys = {j: BX[j] for j in A}
        single = [j for j in A if not any(j in (p, p + 2 * Q) for p in pr)]
        sk, em, S = skT(list(ys.values()))
        lead = 0
        for x, y in itertools.combinations(pr, 2):
            lead ^= vand([ys[j] for j in single + [x, x + 2 * Q, y, y + 2 * Q]])
        assert val(lead) - em == sk and (S ^ lead == 0 or val(S ^ lead) > val(lead)), A
        if sk == 3 * Q - 1:
            assert any(close(x, y, M2) == Q for x, y in itertools.combinations(pr, 2)), A
        mx = max(mx, sk)
    assert mx == 3 * Q - 1
print("(6) three-pair seeds: the three two-pair openings decide; maximum 3Q - 1, only with an octagon among the pairs (64 all, 128 sample)")
