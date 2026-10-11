"""o026mj -- openings beyond the minimal ones (link (D) of the proof chain): newborns, three pairs, and nine points (framework section 180).

Conventions of o026ly / o026me: over F_2, the point of class j is y_j = Box_(1+4j)(T); classes mod 2^m, Q = 2^(m-2), pairs {c, c + 2Q};
for an opening set I of pairs, F(I) = s_4321(singles + both points of each pair in I) (closed pairs drop out by the restriction rule); the
minimal openings have |I| = i0 = (5 - #singles)/2; lead = sum_{|I| = i0} F(I); M_I = sum_{J subset I} F(J) (inclusion-exclusion).

Claims.
  (1) [P] newborns (one pair a = {y_a, y_a + h}, five singles r5): S = Vand(r5) + G_both, G_both = sum_{|R| = 3} Vand(R + {a, a'}), for any
          seven points over F_2 (the committees with exactly one pair point cancel: Vand (M_P Lambda_r + Lambda_P M_r) = 2 M_P Lambda_P = 0).
          [T] GF(2^31).
  (2) [P] the newborn energy gap: for every committee B, e(r5) - e(B) <= max(2.25Q - 4, 2.5Q - 7) < 3Q - 1.  A single's potential over four
          other singles distinct mod 2Q is at most Q + Q/2 + Q/2 + Q/4 (dyadic count), so e(r5) - e(r5 - s + p) <= 2.25Q - 4 and
          e(r5) - e(r5 - s - s' + a + a') <= 2(2.25Q) - 1 - 2Q - 6.  [T] max gap 4 at 64 and 14 at 128 (all newborns through 0); 14 = 2.25Q - 4
          is attained.
  (3) [T] ord G_both is never equal to e(r5) (all 2352 newborns through 0 at 64): hence skT <= e(r5) - e_min <= max(2.25Q - 4, 2.5Q - 7) < 3Q - 1 for
          newborns in the square-wave model; when the cheapest both-pair committees tie e(r5) in energy they cancel among themselves.
  (4) [T] three pairs, seven points: the triple mixed term M_abc lies at least 9 deeper than the lead on all 245 seeds through 0 at 64.
  (5) [T] nine points, three pairs (three singles): a two-pair mixed term can reach the lead's order (margin 0), but then exactly two of
          them do and they cancel; the sum of everything beyond the minimal openings is always deeper.  400 random seeds at 64.
          So (D) is collective: "the sum over |I| > i0 of M_I is deeper than the lead", term by term at seven points, by pairs at nine.
Runtime: about 2 minutes.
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


def vand(ys, mul=clmul):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = mul(p, a ^ b)
    return p


def sdelta(ys, mul=clmul):
    s = 0
    for B in itertools.combinations(ys, 5):
        s ^= vand(B, mul)
    return s


def close(x, y, M2):
    return 1 << v2((x - y) % M2)


# (1) newborn identity over GF(2^31)
M31, POLY = 31, (1 << 31) | (1 << 3) | 1


def gm(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> M31:
            a ^= POLY
    return r


grng = random.Random(179)
for _ in range(4):
    r5 = [grng.randrange(1, 1 << M31) for _ in range(5)]
    ya, yb = grng.randrange(1, 1 << M31), grng.randrange(1, 1 << M31)
    Gb = 0
    for R in itertools.combinations(r5, 3):
        Gb ^= vand(list(R) + [ya, yb], gm)
    assert sdelta(r5 + [ya, yb], gm) == vand(r5, gm) ^ Gb
print("(1) S = Vand(r5) + sum_{|R|=3} Vand(R + {a, a'}) for any seven points over F_2")

# (2), (3) newborns
for m in (4, 5):
    M2, Q = 1 << m, 1 << (m - 2)
    BX = [box(j) for j in range(M2)]
    gap_max = 0
    for A in itertools.combinations(range(M2), 7):
        if A[0] != 0:
            break
        pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
        if len(pr) != 1:
            continue
        a = pr[0]
        r5 = [j for j in A if j not in (a, a + 2 * Q)]
        e5 = sum(close(x, y, M2) for x, y in itertools.combinations(r5, 2))
        em = min(sum(close(x, y, M2) for x, y in itertools.combinations(B, 2)) for B in itertools.combinations(A, 5))
        assert e5 - em <= max(2.25 * Q - 4, 2.5 * Q - 7)
        gap_max = max(gap_max, e5 - em)
        if m == 4:
            V = vand([BX[j] for j in r5])
            G = 0
            for R in itertools.combinations(r5, 3):
                G ^= vand([BX[j] for j in R] + [BX[a], BX[a + 2 * Q]])
            assert G == 0 or val(G) != val(V), A
    assert gap_max == {4: 4, 5: 14}[m], gap_max
print("(2),(3) newborn gap e(r5) - e_min: max 4 at 64, 14 at 128 (<= max(2.25Q - 4, 2.5Q - 7), attained at 128); ord G_both != e(r5) on all newborns at 64")

# (4) three pairs, seven points
M2, Q = 16, 4
BX = [box(j) for j in range(M2)]


def F(r, J):
    return sdelta([BX[j] for j in r] + [BX[x] for p in J for x in (p, p + 2 * Q)])


mn = 99
for A in itertools.combinations(range(M2), 7):
    if A[0] != 0:
        break
    pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
    if len(pr) != 3:
        continue
    r = [c for c in A if not any(c in (p, p + 2 * Q) for p in pr)]
    lead = 0
    for I in itertools.combinations(pr, 2):
        lead ^= F(r, I)
    Mabc = 0
    for k in range(4):
        for J in itertools.combinations(pr, k):
            Mabc ^= F(r, J)
    assert Mabc == 0 or val(Mabc) > val(lead)
    if Mabc:
        mn = min(mn, val(Mabc) - val(lead))
assert mn == 9
print("(4) three pairs at 64: the triple mixed term is at least 9 deeper than the lead on all 245 seeds")

# (5) nine points, three pairs
sets = [A for A in itertools.combinations(range(M2), 9) if A[0] == 0
        and sum(1 for c in A if c < 2 * Q and c + 2 * Q in A) == 3]
pair_ties = 0
for A in random.Random(1791).sample(sets, 400):
    pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
    r = [c for c in A if c not in [x for p in pr for x in (p, p + 2 * Q)]]
    S = sdelta([BX[j] for j in A])
    lead = F(r, (pr[0],)) ^ F(r, (pr[1],)) ^ F(r, (pr[2],))
    rest = S ^ lead
    assert rest == 0 or val(rest) > val(lead), A
    ties = 0
    for I in itertools.combinations(pr, 2):
        MI = F(r, ()) ^ F(r, (I[0],)) ^ F(r, (I[1],)) ^ F(r, I)
        if MI and val(MI) <= val(lead):
            assert val(MI) == val(lead)
            ties += 1
    assert ties in (0, 2), (A, ties)
    pair_ties += ties == 2
assert pair_ties > 0
print(f"(5) nine points, three pairs: rest deeper than the lead on 400/400; two-pair mixed terms tie the lead only in pairs ({pair_ties} cases)")
