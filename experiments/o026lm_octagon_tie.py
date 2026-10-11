"""o026lm -- the octagon accident as a 2-adic electrostatic tie, with a closed formula (framework section 164).

Square-wave model of o026kq / o026le: over F_2, T = x + 1/x, the point of class j is y_j = Box_(1+4j)(T), D_e the Dickson polynomial
(D_(2^k) = T^(2^k), D_o = T Box_o^2 for o odd), stage butterfly y_(j+e) = y_j + D_e Box_(4j+2e+1).  An octagon seed: the octagon
{c0, c0+Q, c0+2Q, c0+3Q} (Q = 2^(m-2), classes mod 2^m) with pairs a = {c0, c0+2Q}, b = {c0+Q, c0+3Q}, plus three unpaired singles r at
closeness d(s) = 2^v2(s - c0) <= Q/2.  T_a = Vand(r + a), T_b = Vand(r + b), R = T_b/T_a, u = T^Q, P(z) = prod_{c in r} (z + y_c),
p1 = P'(y_a)/P(y_a) = sum_c 1/(y_a + y_c) (the field of the singles at the pair), skT = ord_T S - e_min, S the committee sum.

Claims.
  (1) [P] the cheapest tier: e_min = e(r) + 2 sum_c d(c) + Q, attained by the four committees r + {one point of each pair}; T_a and T_b both
          sit at e_min + Q.  [T] all octagon seeds with unpaired singles at m = 4, 5.
  (2) [P] the expansion: with beta = Box_(4a+4Q+1), beta' = Box_(4a+8Q+1), gamma = Box_(4a+2Q+1) (y_a' = y_a + u^2 beta, y_b = y_a + u gamma,
          y_b' = y_b + u^2 beta'), xi = Box_(4a+6Q+1)/Box_(4a+4Q+1) (beta + beta' = u xi beta),
          R - 1 = u xi + u^2 gamma^2 p1^2 + O(T^(2Q)):  the first-order field term 2 u gamma p1 vanishes (both pair points move by u gamma).
          [T] ord(R - 1 - u xi - u^2 gamma^2 p1^2) >= 2Q on all octagon seeds at m = 4, 5 and 300 at m = 6.
  (3) [P] a single c* at closeness Q/2 (class c0 + oQ/2, o odd): u/(y_a + y_c*)^2 = Box_o^(-2Q) Box_mid^(-2) = Box_mid^(-2) mod T^(2Q), with
          mid = 4a + oQ + 1; and in characteristic 2, u p1^2 = u/(y_a + y_c*)^2 + u q^2, q the field of the other two singles (no cross term).
  (4) [P] the parallelogram identity: with A = 4a+6Q+1, B = 8a+2Q+2, C = 4a+4Q+1, D = 8a+4Q+2 (A + B = C + D),
          (x^A + 1)(x^B + 1) + (x^C + 1)(x^D + 1) = (x^(2Q) + 1) x^min(B,C) (x^|C-B| + 1) over F_2, |C - B| odd; hence
          ord_T(xi + gamma^2 Box_mid^(-2)) = Q - 1 exactly (pi-orders 2Q + 1 over 1 + 2).  [T] identity for a < 64, m = 4..7; the T-order for
          a < 2^m and o in {1, 3, 5, 7}, m = 4..7.
  (5) [P] the other singles: at equal closeness d their fields cancel, ord q >= 0, so u gamma^2 q^2 sits at >= Q; at closeness d1 > d2,
          ord q = -d1 and u gamma^2 q^2 sits at Q - 2 d1.
  (6) [T] the formula.  #(singles at Q/2) even: skT = 2Q.  Exactly one, the other two at d1 >= d2: skT = 3Q - 1 if d1 = d2, else 3Q - 2 d1.
          Exact on all 160 octagon seeds at 64, all 2912 at 128 and 500 random at 256 (octagon {0, Q, 2Q, 3Q}).  The maximum 3Q - 1, i.e.
          skeleton 3n/4 - 4, needs a single at an edge midpoint of the octagon (the 16-gon point) and the other two in a cancelling pair.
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
    """inverse of a unit (constant term 1) mod T^w."""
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


def S_full(ys):
    s = 0
    for B in itertools.combinations(ys, 5):
        s ^= vand(B)
    return s


def emin(ys):
    return min(sum(val(a ^ b) for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(ys, 5))


def unit(f):
    return f >> val(f)


def seeds(m):
    M2, Q = 1 << m, 1 << (m - 2)
    oc = {t * Q for t in range(4)}
    for tri in itertools.combinations([j for j in range(M2) if j not in oc], 3):
        if not any((s + 2 * Q) % M2 in set(tri) | oc for s in tri):
            yield tri


def predict(m, singles, c0=0):
    Q = 1 << (m - 2)
    d = sorted([1 << v2((s - c0) % (1 << m)) for s in singles], reverse=True)
    if sum(1 for x in d if x == Q // 2) % 2 == 0:
        return 2 * Q
    d1, d2 = [x for x in d if x != Q // 2]
    return 3 * Q - 1 if d1 == d2 else 3 * Q - 2 * d1


def analyse(m, tri, check_formula=True):
    Q = 1 << (m - 2)
    a, a2, b, b2 = 0, 2 * Q, Q, 3 * Q
    ys = {j: box(j) for j in (a, a2, b, b2) + tri}
    r = [ys[c] for c in tri]
    allys = [ys[j] for j in (a, a2, b, b2) + tri]
    em = emin(allys)
    # (1) cheapest tier
    d = [1 << v2(c) for c in tri]
    er = sum(val(x ^ y) for x, y in itertools.combinations(r, 2))
    assert em == er + 2 * sum(d) + Q
    Ta, Tb = vand(r + [ys[a], ys[a2]]), vand(r + [ys[b], ys[b2]])
    assert val(Ta) == val(Tb) == em + Q
    # (2) expansion
    Wp = 3 * Q + 8
    R = clmul(unit(Tb), inv(unit(Ta), Wp), Wp)
    beta, gamma = boxw(4 * a + 4 * Q + 1), boxw(4 * a + 2 * Q + 1)
    xi = clmul(boxw(4 * a + 6 * Q + 1), inv(beta, Wp), Wp)
    up1 = 0                      # u p1 = sum T^Q / (y_a + y_c), a power series since closeness <= Q/2
    for c in tri:
        ch = ys[a] ^ ys[c]
        up1 ^= clmul(1 << (Q - val(ch)), inv(unit(ch), Wp), Wp)
    main = (xi << Q) ^ clmul(clmul(gamma, gamma, Wp), clmul(up1, up1, Wp), Wp)
    rem = (R ^ 1) ^ main
    rem &= (1 << Wp) - 1
    assert rem == 0 or val(rem) >= 2 * Q, (tri, val(rem))
    if check_formula:
        sk = val(S_full(allys)) - em
        assert sk == predict(m, tri), (m, tri, sk, predict(m, tri))
    return True


# (1), (2), (6) on all octagon seeds at m = 4, 5 and 500 at m = 6 (expansion on 300 of them)
counts = {}
for m in (4, 5):
    k = 0
    for tri in seeds(m):
        analyse(m, tri)
        k += 1
    counts[m] = k
rng = random.Random(164)
s6 = rng.sample(list(seeds(6)), 500)
for i, tri in enumerate(s6):
    if i < 300:
        analyse(6, tri)
    else:
        allys = [box(j) for j in (0, 16, 32, 48) + tri]
        assert val(S_full(allys)) - emin(allys) == predict(6, tri)
assert counts == {4: 160, 5: 2912}, counts
print("(1),(2),(6) cheapest tier e(r) + 2 sum d + Q, T_a, T_b at e_min + Q; R - 1 = u xi + u^2 gamma^2 p1^2 + O(T^2Q); formula exact on",
      counts, "seeds and 500 at m = 6")

# (3) the midpoint single
for m in (4, 5, 6, 7):
    Q = 1 << (m - 2)
    Wp = 3 * Q + 8
    for a in range(0, 1 << m, 3):
        for o in (1, 3, 5, 7):
            c = a + o * Q // 2
            ch = box(a) ^ box(c)
            assert val(ch) == Q // 2
            lhs = clmul(1 << (Q - 2 * val(ch)), inv(clmul(unit(ch), unit(ch), Wp), Wp), Wp)
            bm = boxw(4 * a + o * Q + 1)
            rhs = inv(clmul(bm, bm, Wp), Wp)
            assert val(lhs ^ rhs) is None or val(lhs ^ rhs) >= 2 * Q
print("(3) u/(y_a + y_c*)^2 = Box_mid^(-2) mod T^(2Q) for a single at closeness Q/2 (m = 4..7)")


# (4) the parallelogram identity
def xpoly(*terms):
    r = 0
    for t in terms:
        r ^= 1 << t
    return r


def pm(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


for m in (4, 5, 6, 7):
    Q = 1 << (m - 2)
    Wp = 3 * Q + 8
    for a in range(64):
        A, B, C, D = 4 * a + 6 * Q + 1, 8 * a + 2 * Q + 2, 4 * a + 4 * Q + 1, 8 * a + 4 * Q + 2
        assert A + B == C + D and (C - B) % 2 == 1
        lhs = pm(xpoly(A, 0), xpoly(B, 0)) ^ pm(xpoly(C, 0), xpoly(D, 0))
        rhs = pm(pm(xpoly(2 * Q, 0), 1 << min(B, C)), xpoly(abs(C - B), 0))
        assert lhs == rhs
    for a in range(1 << m):
        for o in (1, 3, 5, 7):
            beta, gamma = boxw(4 * a + 4 * Q + 1), boxw(4 * a + 2 * Q + 1)
            xi = clmul(boxw(4 * a + 6 * Q + 1), inv(beta, Wp), Wp)
            bm = boxw(4 * a + o * Q + 1)
            t = xi ^ clmul(clmul(gamma, gamma, Wp), inv(clmul(bm, bm, Wp), Wp), Wp)
            assert val(t) == Q - 1, (m, a, o, val(t))
print("(4) (x^A+1)(x^B+1) + (x^C+1)(x^D+1) = (x^2Q+1) x^min(B,C) (x^|C-B|+1); ord_T(xi + gamma^2 Box_mid^-2) = Q - 1 (m = 4..7, all a, o)")

# (5) the other singles' field
for m in (4, 5, 6):
    Q = 1 << (m - 2)
    for c, c2 in itertools.combinations(range(1, 1 << m), 2):
        dc, dc2 = 1 << v2(c), 1 << v2(c2)
        if dc >= Q // 2 or dc2 >= Q // 2:
            continue
        ch1, ch2 = box(0) ^ box(c), box(0) ^ box(c2)
        num = clmul(ch2, 1) ^ clmul(ch1, 1)          # q = (ch1 + ch2)/(ch1 ch2)
        ordq = val(num) - val(ch1) - val(ch2)
        if dc == dc2:
            assert ordq >= 0
        else:
            assert ordq == -max(dc, dc2)
print("(5) two singles at equal closeness: field order >= 0; at d1 > d2: field order -d1")
