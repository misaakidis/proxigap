"""o026ml -- the reduction lemma for non-equidistant two-pair seeds: swapped seeds by the Moore determinant, unequal opening energies by a
closeness inequality (framework section 181).

Conventions of o026me: two-pair seed with singles r, pairs a = {y_a, y_a + h}, b = {y_b, y_b + k}, S = d(a, b), delta = y_a + y_b,
X = V_r + delta sum_c (y_a + y_c)(y_b + y_c); the mixed term is hk delta^2 X^2 + corrections (o026me claim 1).

Claims.
  (1) [P] the types of singles: by the ultrametric inequality a single c has either d(c, a) = d(c, b) = d < S (equidistant, E) or
          {d(c, a), d(c, b)} = {S, D} with D > S (type A if closer to a, B if closer to b).  Equal opening energies with a non-equidistant
          single force exactly one E, one A and one B with the same D (a sum of two powers of two minus S is not a power of two otherwise).
          [T] every two-pair seed at 64 and 128.
  (2) [P] the swapped case (one E, one A, one B).  Shift y_E = 0.  With the Moore determinant Delta(u, v) = uv(u + v), exactly
          V_r = Delta(y_A, y_B) and delta y_a y_b = Delta(y_a, y_b).  Delta is additive in each argument over F_2, and y_A = y_a + eps_A,
          y_B = y_b + eps_B (eps of order D), so
          X = Delta(eps_A, y_b) + Delta(y_a, eps_B) + Delta(eps_A, eps_B) + delta [eps_A (delta + eps_A) + eps_B (delta + eps_B)],
          of order >= D + 2d.  With ord(T_a + T_b) <= e(T_a) + 2S - 1 and e(T_a) = (2d + S) + 2(d + D + S) + 2Q, the square term is at least
          2Q - 3S + 1 >= Q/2 + 1 deeper (S <= Q/2 since D > S).  [T] all 112 swapped seeds through 0 at 64 and all 2576 at 128: the Moore
          identities hold exactly, ord X - (D + 2d) >= 3, margins >= 9 and >= 16.
  (3) [P] given the closeness inequality / [T] unequal opening energies.  Then ord(T_a + T_b) = min(e_a, e_b) exactly, and with
          m = min(pi_a, pi_b) (pi = sum of closenesses of the singles to a pair), sigma0 = min_c (d(c, a) + d(c, b)),
          margin of the square term >= Phi := 2Q + 2S - 2m + min(e(r), 2S + 2 sigma0 - e(r)),
          a function of the closeness tree of the five anchors only.  [T] min Phi = 2 on every unequal-energy two-pair seed through 0 at
          64, 128 and 256 (all 1,051,680 two-pair seeds with pair a at class 0; scratch phi.py), with the same scale-free worst pattern.
  (4) [T] the corrections (all terms of M other than the square) lie strictly deeper than T_a + T_b on all non-equidistant two-pair seeds
          at 64 (minimum margin 10).
  (5) [P] Phi >= 1 by nine type patterns (section 181 addendum); [T] the per-pattern minima at 64 and 128 (AAB, ABB: 2; AAA: 4).
  Consequence: the two-pair reduction lemma holds for equidistant (section 175) and swapped seeds as a theorem, and for unequal energies
  given Phi >= 1, a finite statement about five-point closeness trees.
Runtime: about 3 minutes.
"""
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


def close(x, y, M2):
    return 1 << v2((x - y) % M2)


def moore(u, w):
    return clmul(clmul(u, w), u ^ w)


def phi(m, b, r):
    M2, Q = 1 << m, 1 << (m - 2)
    S = close(0, b, M2)
    da = [close(c, 0, M2) for c in r]
    db = [close(c, b, M2) for c in r]
    er = sum(close(x, y, M2) for x, y in itertools.combinations(r, 2))
    s0 = min(x + y for x, y in zip(da, db))
    return 2 * Q + 2 * S - 2 * min(sum(da), sum(db)) + min(er, 2 * S + 2 * s0 - er)


for m in (4, 5):
    M2, Q = 1 << m, 1 << (m - 2)
    kinds = {'swapped': 0, 'unequal': 0}
    marg_sw, corr_min = 99, 99
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) != 2:
            continue
        a, b = pr
        r = [j for j in A if j not in (a, a + 2 * Q, b, b + 2 * Q)]
        S = close(a, b, M2)
        da = [close(c, a, M2) for c in r]
        db = [close(c, b, M2) for c in r]
        for x, y in zip(da, db):                                   # (1) types
            assert (x == y and x < S) or (min(x, y) == S and max(x, y) > S)
        if da == db:
            continue
        ya, yb = box(a), box(b)
        h, k = box(a + 2 * Q) ^ ya, box(b + 2 * Q) ^ yb
        yc = [box(c) for c in r]
        Ta, Tb = vand(yc + [ya, ya ^ h]), vand(yc + [yb, yb ^ k])
        lead = val(Ta ^ Tb)
        dl = ya ^ yb
        sp = 0
        for y in yc:
            sp ^= clmul(ya ^ y, yb ^ y)
        X = vand(yc) ^ clmul(dl, sp)
        main = clmul(clmul(h, k), clmul(clmul(dl, dl), clmul(X, X)))
        if sum(da) == sum(db):                                     # swapped
            iE = [i for i in range(3) if da[i] == db[i]]
            iA = [i for i in range(3) if da[i] > db[i]]
            iB = [i for i in range(3) if da[i] < db[i]]
            assert len(iE) == len(iA) == len(iB) == 1 and da[iA[0]] == db[iB[0]]
            d, Dd = da[iE[0]], da[iA[0]]
            yE = yc[iE[0]]
            uA, uB, ua, ub = yc[iA[0]] ^ yE, yc[iB[0]] ^ yE, ya ^ yE, yb ^ yE
            assert vand(yc) == moore(uA, uB) and clmul(dl, clmul(ua, ub)) == moore(ua, ub)
            assert val(X) >= Dd + 2 * d
            assert val(main) - lead >= 2 * Q - 3 * S + 1
            marg_sw = min(marg_sw, val(main) - lead)
            kinds['swapped'] += 1
        else:                                                      # unequal energies
            assert lead == min(val(Ta), val(Tb))
            assert val(main) - lead >= phi(m, (b - a) % M2, [(c - a) % M2 for c in r]) >= 2
            kinds['unequal'] += 1
        if m == 4:
            M = Ta ^ Tb
            pts = yc + [ya, ya ^ h, yb, yb ^ k]
            for B in itertools.combinations(range(7), 5):
                M ^= vand([pts[i] for i in B])
            corr = M ^ main
            assert corr == 0 or val(corr) > lead
            if corr:
                corr_min = min(corr_min, val(corr) - lead)
    print(f"(1)-(3) level {4 << m}: {kinds}; swapped margins >= {marg_sw}; unequal margins >= Phi >= 2")
    if m == 4:
        assert corr_min >= 10
        print(f"(4) corrections deeper than T_a + T_b on all non-equidistant seeds at 64 (minimum margin {corr_min})")


# (5) the nine-pattern proof of Phi >= 1 (unequal opening energies): per type pattern, inequalities (I), (II) >= 1 with the stated minima
def check_phi_patterns(m):
    M2, Q = 1 << m, 1 << (m - 2)

    def cl(x, y):
        return 1 << v2((x - y) % M2)
    mins = {}
    for b in range(1, 2 * Q):
        S = cl(0, b)
        others = [c for c in range(M2) if c % (2 * Q) not in (0, b % (2 * Q))]
        for r in itertools.combinations(others, 3):
            if len({c % (2 * Q) for c in r}) < 3:
                continue
            da = [cl(c, 0) for c in r]
            db = [cl(c, b) for c in r]
            if da == db or sum(da) == sum(db):
                continue
            types = ''.join(sorted('E' if x == y else ('A' if x > y else 'B') for x, y in zip(da, db)))
            assert S <= Q // 2
            er = sum(cl(x, y) for x, y in itertools.combinations(r, 2))
            assert er <= 2 * Q
            s0 = min(x + y for x, y in zip(da, db))
            mm = min(sum(da), sum(db))
            low = min(2 * Q + 2 * S + er - 2 * mm, 2 * Q + 4 * S + 2 * s0 - 2 * mm - er)
            assert low >= 1
            mins[types] = min(mins.get(types, 10 ** 9), low)
    return mins


for m in (4, 5):
    mins = check_phi_patterns(m)
    assert mins['AAB'] == mins['ABB'] == 2 and mins['AAA'] == 4
    print(f"(5) level {4 << m}: Phi >= 1 on every unequal-energy pattern; minima {mins}")
