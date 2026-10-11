"""o026le -- the accident replayed through the steps of the DFT, symbolically, in the square-wave model (framework section 161).

Conventions of o026kq / o026kw: over F_2, T = x + 1/x, the point of class j is y_j = Box_(1+4j)(T) (cosine model) or (1+T)^j (bare points,
the character model); S = s_4321 = sum over 5-committees of prod (y_c + y_d); skT = ord_T S - e_min; Q = 2^(m-2), top = 2^(m-1).

Claims.
  (1) [P] the stage butterflies.  Bare points: y_(j + 2^b) = y_j (1 + T^(2^b)) when bit b of j is 0 (one square wave per bit of the class).
          Cosines: y_(j+e) = y_j + D_e Box_(4j+2e+1) (the side cosine times the boxcar at the midpoint).  [T] all j, e < 64.
  (2) [P] the frequency side.  s_4321(z) = det[z_c^mu_i] / Vand(z) with mu = (10, 8, 6, 4, 2, 1, 0); for bare points z_c = q^(j_c) this is a
          ratio of two minors of the matrix [q^(j mu)] (the DFT matrix of the classes when q is a root of unity).  Decimating the columns by
          parity (one odd frequency, mu = 1, against the even ones 2 * (0..5)) gives S = Vand(z) sum_c z_c / omega'(z_c)^2: the committee sum is
          the first odd bin of the squared Lagrange weights, whose even bins sum_c z_c^(2t) / omega'(z_c)^2 vanish for t <= 5.  [T] GF(2^31).
  (3) [P] the time side: folding stages.  Over F_2, s_delta(y, t, t) = s_delta(y) (odd N), so the committee sum of a configuration with a
          coincident pair is that of the configuration without it; with two coincident pairs it is 0.  Reading the classes mod 2^(b+1) (the
          first b + 1 butterflies) a seed has two coincident pairs at every stage before the last, so its committee sum is exactly 0 there.
          [T] the octagon sets at 64 and 128, both models, every stage.
  (4) [P] the last butterfly.  With pairs P_a, P_b (classes c, c + top) and three singles r, S = Vand(r + P_a) + Vand(r + P_b) + M with M
          divisible by h k (h, k the two top chords); with three pairs and one single, S = sum_{a<b} Vand(r + P_a + P_b) + M, M divisible by
          h1 h2 h3.  (Inclusion-exclusion on the openings; closed pairs drop out by (3).)
  (5) [T] the seed reduction: on every seed at level 64 (1960 two-pair and 245 three-pair class sets through 0) and on 600 random seeds at 128
          (2313 in the scratch run seeds128.py), the minimal openings decide: ord(lead) < ord(M), so the skeleton is the cancellation of two (or
          three) committees out of twenty-one.
  (6) [T] the octagon: T_a = Vand(r + P_a) and T_b = Vand(r + P_b) each have order e_min + Q, and their sum e_min + 3Q - 1 (cosines) or
          >= e_min + 3Q (bare points); so with R = T_b/T_a the accident is ord(1 + R) = 2Q - 1.  Pair b is pair a moved by the stage-(m-2) square
          wave.  A two-pair seed whose pairs are not stage-(m-2) siblings has no tie (example (0,1,3,6,8,9,13): orders 4 and 10).
  (7) [T] the peer's framing (pi-model, octagon {X, X eps, X eps^2, X eps^3}, eps = x^(n/4)): T_b(X) = T_a(X eps), so 1 + R is the
          eighth-turn difference of one committee, sum_r delta^r d^(r) T_a / T_a.  On the named rows the Hasse terms r = 1, 2, 3 sit at 4Q, 4Q, 8Q
          (pi-units) and 1 + R at 8Q - 4; on all 280 octagon seeds at 64 the r = 1 term is at 4Q, and the r = 2 term ties it on 168 (1 + R at
          8Q - 4, skT = 11) or sits at 6Q on 112 (1 + R at 4Q, skT = 8).
Runtime: about 2 minutes.
"""
import itertools
import random

W = 1 << 10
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


_D = [0, 2]


def dickson(j):
    while len(_D) <= j:
        _D.append(clmul(2, _D[-1]) ^ _D[-2])
    return _D[j]


def boxw(width):
    s = 1
    for i in range(1, (width - 1) // 2 + 1):
        s ^= dickson(i)
    return s


def box(j):
    return boxw(4 * j + 1)


def lucas(j):
    r, s = 0, j
    while True:
        r |= 1 << s
        if s == 0:
            return r
        s = (s - 1) & j


def vand(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = clmul(p, a ^ b)
    return p


def S_full(ys):
    s = 0
    for B in itertools.combinations(ys, 5):
        s ^= vand(B)
    return s


def emin(ys):
    return min(sum(val(a ^ b) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(ys, 5))


BX = [box(j) for j in range(128)]
CH = [lucas(j) for j in range(128)]

# (1) stage butterflies
for j in range(64):
    for b in range(6):
        if not j >> b & 1:
            assert CH[j + (1 << b)] == clmul(CH[j], 1 | (1 << (1 << b)))
    for e in range(1, 64):
        assert BX[j + e] == BX[j] ^ clmul(dickson(e), boxw(4 * j + 2 * e + 1))
print("(1) stage butterflies: bare points multiply by the square wave 1 + T^(2^b); cosines add D_e Box_(4j+2e+1)")

# (2) frequency side in GF(2^31)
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


def gpow(a, e):
    r = 1
    while e:
        if e & 1:
            r = gmul(r, a)
        a, e = gmul(a, a), e >> 1
    return r


def ginv(a):
    return gpow(a, (1 << M31) - 2)


def gdet(Mx):
    Mx = [row[:] for row in Mx]
    d = 1
    for c in range(len(Mx)):
        p = next((r for r in range(c, len(Mx)) if Mx[r][c]), None)
        if p is None:
            return 0
        Mx[c], Mx[p] = Mx[p], Mx[c]
        d = gmul(d, Mx[c][c])
        iv = ginv(Mx[c][c])
        for r in range(c + 1, len(Mx)):
            if Mx[r][c]:
                f = gmul(Mx[r][c], iv)
                Mx[r] = [x ^ gmul(f, y) for x, y in zip(Mx[r], Mx[c])]
    return d


grng = random.Random(161)
mu = (10, 8, 6, 4, 2, 1, 0)
for _ in range(3):
    z = [grng.randrange(1, 1 << M31) for _ in range(7)]
    num = gdet([[gpow(zc, e) for e in mu] for zc in z])
    vd = gdet([[gpow(zc, e) for e in range(6, -1, -1)] for zc in z])
    com = 0
    for B in itertools.combinations(z, 5):
        p = 1
        for a, b in itertools.combinations(B, 2):
            p = gmul(p, a ^ b)
        com ^= p
    assert gmul(num, ginv(vd)) == com
    lam2 = []
    for c in range(7):
        w = 1
        for d in range(7):
            if d != c:
                w = gmul(w, z[c] ^ z[d])
        lam2.append(ginv(gmul(w, w)))
    odd_bin = 0
    for c in range(7):
        odd_bin ^= gmul(z[c], lam2[c])
    assert gmul(vd, odd_bin) == com
    for t in range(6):
        eb = 0
        for c in range(7):
            eb ^= gmul(gpow(z[c], 2 * t), lam2[c])
        assert eb == 0
print("(2) committee sum = det[z^mu]/Vand(z) = Vand * (odd bin of the squared Lagrange weights); even bins t <= 5 vanish")

# (3) folding stages: restriction rule and zeros before the last butterfly
for _ in range(3):
    ys = [grng.randrange(1, 1 << M31) for _ in range(5)]
    t = grng.randrange(1, 1 << M31)
    s7 = 0
    for B in itertools.combinations(ys + [t, t], 5):
        p = 1
        for a, b in itertools.combinations(B, 2):
            p = gmul(p, a ^ b)
        s7 ^= p
    p5 = 1
    for a, b in itertools.combinations(ys, 2):
        p5 = gmul(p5, a ^ b)
    assert s7 == p5
for m, A in ((4, (0, 1, 2, 3, 4, 8, 12)), (5, (0, 8, 16, 24, 28, 29, 31))):
    for pts in (BX, CH):
        for b in range(m - 1):
            assert S_full([pts[j % (1 << (b + 1))] for j in A]) == 0, (m, A, b)
        assert S_full([pts[j] for j in A]) != 0
print("(3) s(y, t, t) = s(y); the octagon seeds have committee sum exactly 0 at every folding stage before the last")


# (4)-(5) the last butterfly and the seed reduction
def lead_and_mixed(A, pairs, singles, pts):
    need = (5 - len(singles)) // 2
    lead = 0
    for I in itertools.combinations(range(len(pairs)), need):
        lead ^= vand([pts[j] for j in singles] + [pts[j] for i in I for j in pairs[i]])
    S = S_full([pts[j] for j in A])
    return S, lead, S ^ lead


def check_seed(A, top, pts):
    S_ = set(A)
    pairs = [(c, c + top) for c in A if c < top and c + top in S_]
    singles = [j for j in A if not any(j in p for p in pairs)]
    S, lead, mixed = lead_and_mixed(A, pairs, singles, pts)
    hk = sum(val(pts[a] ^ pts[b]) for a, b in pairs)
    assert mixed == 0 or val(mixed) >= hk
    assert lead and (mixed == 0 or val(lead) < val(mixed)), A
    return len(pairs)


count = {2: 0, 3: 0}
for A in itertools.combinations(range(16), 7):
    if A[0] != 0:
        break
    pr = sum(1 for c in A if c < 8 and c + 8 in A)
    if pr >= 2:
        count[check_seed(A, 8, BX)] += 1
assert count == {2: 1960, 3: 245}, count
srng = random.Random(1611)
done = 0
while done < 600:
    p = srng.choice([2, 2, 3])
    cs = srng.sample(range(16), p)
    pts_ = set(cs) | {c + 16 for c in cs}
    rest = [j for j in range(32) if j not in pts_ and j % 16 not in cs]
    sing = srng.sample(rest, 7 - 2 * p)
    if len({s % 16 for s in sing}) < len(sing):
        continue
    check_seed(tuple(sorted(pts_ | set(sing))), 16, BX)
    done += 1
print("(4)-(5) seed reduction: the minimal openings decide on all", count, "seeds through 0 at 64 and on 600 random seeds at 128")

# (6) the octagon and a non-octagon seed
for m, A, pa, pb in ((4, (0, 1, 2, 3, 4, 8, 12), (0, 8), (4, 12)), (4, (0, 1, 2, 4, 5, 8, 12), (0, 8), (4, 12)),
                     (5, (0, 8, 16, 24, 28, 29, 31), (0, 16), (8, 24)), (5, (0, 2, 4, 6, 8, 16, 24), (0, 16), (8, 24))):
    Q = 1 << (m - 2)
    r = [j for j in A if j not in pa + pb]
    for pts, expect in ((BX, 3 * Q - 1), (CH, None)):
        em = emin([pts[j] for j in A])
        Ta = vand([pts[j] for j in r] + [pts[pa[0]], pts[pa[1]]])
        Tb = vand([pts[j] for j in r] + [pts[pb[0]], pts[pb[1]]])
        assert val(Ta) - em == Q and val(Tb) - em == Q
        if expect is not None:
            assert val(Ta ^ Tb) - em == expect
        else:
            assert val(Ta ^ Tb) - em >= 3 * Q
A, pa, pb = (0, 1, 3, 6, 8, 9, 13), (0, 8), (1, 9)
r = [j for j in A if j not in pa + pb]
em = emin([BX[j] for j in A])
oa = val(vand([BX[j] for j in r] + [BX[0], BX[8]])) - em
ob = val(vand([BX[j] for j in r] + [BX[1], BX[9]])) - em
assert (oa, ob) == (4, 10)
print("(6) octagon: T_a, T_b at e_min + Q, sum at e_min + 3Q - 1 (cosines), >= 3Q (bare points); non-sibling pairs: orders 4 and 10, no tie")

# (7) the peer's framing: one committee along the octagon's eighth-turn rotation (pi-model, x = 1 + pi, eta = X + 1/X)
LP = 1 << 11


def xp(k):
    k %= LP
    r, s = 0, k
    while True:
        r |= 1 << s
        if s == 0:
            return r
        s = (s - 1) & k


def pm(a, b):
    return clmul(a, b, LP)


SD = 4


def ps_mul(p, q):
    r = [0] * SD
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            if a and b and i + j < SD:
                r[i + j] ^= pm(a, b)
    return r


def opening_terms(n, A, pa, pb):
    """orders (pi-units) of T_a - e_min, 1 + R and the Hasse terms r = 1, 2, 3 of T_a(X eps) - T_a(X) relative to T_a."""
    v2_ = lambda a: (a & -a).bit_length() - 1  # noqa: E731
    ks = [1 + 4 * j for j in A]
    em = min(sum(2 + (1 << v2_((a - b) % (2 * n))) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(ks, 5))
    sing = [1 + 4 * j for j in A if j not in (pa, pa + n // 8, pb, pb + n // 8)]
    ka, kb = 1 + 4 * pa, 1 + 4 * pb
    pts = [[xp(k) ^ xp(-k)] + [0] * (SD - 1) for k in sing]
    for k in (ka, ka + n // 2):
        X, Xi = xp(k), xp(-k)
        pts.append([X ^ Xi, X ^ Xi, Xi, Xi])   # eta(X (1 + s)) in powers of s
    Ta = [1] + [0] * (SD - 1)
    for a, b in itertools.combinations(pts, 2):
        Ta = ps_mul(Ta, [u ^ v for u, v in zip(a, b)])
    dl = val(xp(kb - ka) ^ 1)
    Tb = 1
    for a, b in itertools.combinations([xp(k) ^ xp(-k) for k in sing] + [xp(kb) ^ xp(-kb), xp(kb + n // 2) ^ xp(-kb - n // 2)], 2):
        Tb = pm(Tb, a ^ b)
    return val(Ta[0]) - em, val(Ta[0] ^ Tb) - val(Ta[0]), [val(Ta[r]) + r * dl - val(Ta[0]) if Ta[r] else None for r in (1, 2, 3)]


for n, A in ((64, (0, 1, 2, 3, 4, 8, 12)), (64, (0, 1, 2, 4, 5, 8, 12)), (128, (0, 8, 16, 24, 28, 29, 31)), (128, (0, 2, 4, 6, 8, 16, 24))):
    Q = n // 16
    lead, oneR, terms = opening_terms(n, A, 0, Q)
    assert (lead, oneR, terms) == (4 * Q, 8 * Q - 4, [4 * Q, 4 * Q, 8 * Q]), (n, A, lead, oneR, terms)
split = {}
for A in itertools.combinations(range(16), 7):
    if A[0] != 0:
        break
    ps_ = [c for c in A if c < 8 and c + 8 in A]
    if len(ps_) == 2 and ps_[1] - ps_[0] == 4:
        lead, oneR, terms = opening_terms(64, A, ps_[0], ps_[1])
        assert terms[0] == 16
        split[(oneR, terms[1])] = split.get((oneR, terms[1]), 0) + 1
assert split == {(28, 16): 168, (16, 24): 112}, split
print("(7) eighth-turn Hasse expansion of one committee: r = 1 term at 4Q always; the r = 2 term ties it on 168 octagon seeds (1 + R at 8Q - 4)"
      " and sits at 6Q on the other 112 (1 + R at 4Q); r = 3 at 8Q on the named rows")
