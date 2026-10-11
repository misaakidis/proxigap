"""o026lq -- two-adic epicycles: in the square-wave model each point is a sum of circles whose radii shrink exactly with their speed, and
the accident is decided by the slowest circles plus the beat circles of the configuration's quads (framework section 167).

Conventions of o026kq / o026lm: over F_2, T = x + 1/x, the point of class j is y_j = Box_(1+4j)(T) (cosine model) or (1+T)^j (bare points).
Mahler / Lucas expansion: y_j = sum_{i subset j} a_i, so circle i enters point j through the product of the square waves r_b(j) = bit b of j
over the bits b of i; its 2-adic radius is ord_T a_i.  Weight of a circle = number of bits of i (1 = a square wave, 2 = a beat of two).

Claims.
  (1) [P] the radius law: ord_T a_i = i exactly (bare points: a_i = T^i; cosines: o026kq claim 3), so a faster circle (larger i) is smaller,
          with exactly geometric decay; circle i is the product of the square waves of the bits of i.  [T] i < 64.
  (2) [T] the octagon accident is created by one circle.  Adding the circles in order of speed to the square waves, the depth above the
          floor (skT) of the deep octagon set (0,1,2,3,4,8,12) stays 8 until the beat circle a_12 = a_(3Q) of the two top square waves, which
          moves it to 12 (bare) / 11 (cosine); every other circle, slower or faster, changes nothing.  At 128 (0,8,16,24,28,29,31): 16 until a_24,
          then 28 / 23.  On the shallow octagon (0,1,2,4,5,9,13) the same circle moves the depth the other way, 10 -> 8: the square waves alone
          have a spurious deeper accident and the beat breaks it.
  (3) [T] the hierarchy at 64 (all 5005 class sets through class 0, cosine model): square waves alone give the exact skeleton on 3892; one
          beat circle more on 965, and in every one of them that beat is the bit pattern of one of the configuration's own quads; weight three
          is needed on 120 and weight four on 28 (example (0,1,2,3,7,11,15): an octagon anchored at class 3, whose beat spreads over a_12..a_15
          in the frame anchored at 0).
  (4) [P] a quad's beat is one circle in its own frame: Box_(1+4p) + Box_(1+4(p+e1)) + Box_(1+4(p+e2)) + Box_(1+4(p+e1+e2)) =
          D_e1 D_e2 Box_(4p+2e1+2e2+1) (o026kw claim 2), and for p = 0, e1 = 2^a, e2 = 2^b it is the single circle a_(2^a + 2^b).
Runtime: about 1 minute.
"""
import functools
import itertools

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
    if S == 0:
        return None
    em = min(sum(val(a ^ b) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(ys, 5))
    return val(S) - em


def circles(M2, model):
    if model == 'bare':
        return [1 << i for i in range(M2)]
    BX = [box(j) for j in range(M2)]
    out = []
    for i in range(M2):
        s = 0
        for j in range(i + 1):
            if j & i == j:
                s ^= BX[j]
        out.append(s)
    return out


def points(a, keep, M2):
    return [functools.reduce(lambda u, i: u ^ (a[i] if i & j == i else 0), keep, 0) for j in range(M2)]


# (1) radius law
for model in ('bare', 'cosine'):
    a = circles(64, model)
    for i in range(64):
        assert val(a[i]) == i
print("(1) radius law: ord_T a_i = i exactly for i < 64 (bare points and cosines)")


# (2) the octagon accident is created by one circle
def trace(m, A, model):
    M2 = 1 << m
    a = circles(M2, model)
    keep = [0] + [1 << b for b in range(m)]
    out = [skT([points(a, keep, M2)[j] for j in A])]
    for i in sorted(i for i in range(1, M2) if bin(i).count('1') >= 2):
        keep.append(i)
        out.append((i, skT([points(a, keep, M2)[j] for j in A])))
    return out


for m, A, base, beat, after in ((4, (0, 1, 2, 3, 4, 8, 12), 8, 12, {'bare': 12, 'cosine': 11}),
                                (4, (0, 1, 2, 4, 5, 9, 13), 10, 12, {'bare': 8, 'cosine': 8}),
                                (5, (0, 8, 16, 24, 28, 29, 31), 16, 24, {'bare': 28, 'cosine': 23})):
    for model in ('bare', 'cosine'):
        tr = trace(m, A, model)
        assert tr[0] == base
        for i, d in tr[1:]:
            assert d == (after[model] if i >= beat else base), (m, A, model, i, d)
print("(2) only the beat circle a_(3Q) changes the depth: 8 -> 12/11 at 64, 16 -> 28/23 at 128; shallow octagon 10 -> 8")

# (3) the hierarchy at 64
M2 = 16
a = circles(M2, 'cosine')
full = points(a, range(M2), M2)
Wk = {k: points(a, [i for i in range(M2) if bin(i).count('1') <= k], M2) for k in (1, 2, 3)}
base1 = [i for i in range(M2) if bin(i).count('1') <= 1]
single = {i: points(a, base1 + [i], M2) for i in range(M2) if bin(i).count('1') == 2}


def quad_patterns(A):
    S, out = set(A), set()
    for p, q, r in itertools.permutations(A, 3):
        s = (q + r - p) % M2
        if q < r and s in S and s not in (p, q, r):
            out.add((1 << v2((q - p) % M2)) | (1 << v2((r - p) % M2)))
    return out


hier = {1: 0, 2: 0, 3: 0, 4: 0}
for A in itertools.combinations(range(M2), 7):
    if A[0] != 0:
        break
    f = skT([full[j] for j in A])
    lev = next((k for k in (1, 2, 3) if skT([Wk[k][j] for j in A]) == f), 4)
    hier[lev] += 1
    if lev == 2:
        good = [i for i in single if skT([single[i][j] for j in A]) == f]
        assert good and set(good) & quad_patterns(A), A
assert hier == {1: 3892, 2: 965, 3: 120, 4: 28}, hier
print("(3) hierarchy at 64:", hier, "(weight-2 cases: a single beat circle suffices and it is a quad of the configuration)")

# (4) a quad's beat is one circle in its own frame
for p, e1, e2 in ((0, 1, 2), (0, 4, 8), (3, 4, 8), (5, 2, 8), (0, 8, 16)):
    cross = box(p) ^ box(p + e1) ^ box(p + e2) ^ box(p + e1 + e2)
    assert cross == clmul(clmul(dickson(e1), dickson(e2)), boxw(4 * p + 2 * e1 + 2 * e2 + 1))
a64 = circles(64, 'cosine')
for b1, b2 in itertools.combinations(range(6), 2):
    e1, e2 = 1 << b1, 1 << b2
    assert box(0) ^ box(e1) ^ box(e2) ^ box(e1 + e2) == a64[e1 + e2]
print("(4) a quad's beat = D_e1 D_e2 Box_(4p+2e1+2e2+1); anchored at 0 with power-of-two sides it is the single circle a_(2^a + 2^b)")
