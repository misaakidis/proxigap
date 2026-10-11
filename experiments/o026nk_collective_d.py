"""o026nk -- link (D) in the square-wave model: the singles span an affine plane, the two-pair mixed terms split into the lead times a deep
factor plus a perfect square, and every mixed term lies deeper than the lead (framework section 197).

Square-wave model (o026mv arithmetic, T-units).  Singles r = {c1, c2, c3} (points y_c), pairs P_p = {p, p' = p + 2Q} with chord
h_p = y_p + y_p'; f(t) = prod_c (t + y_c), sigma = sum_c y_c, V_r = Vand(r).  S = s_4321 of the configuration; M_I = sum_{J in I} S_J
(inclusion-exclusion over opened pairs, closed pairs dropping out by the restriction rule), so S = sum_I M_I, M_p = O_p is the opening and
the mixed terms are the M_I with |I| >= 2 (each divisible by prod_{p in I} h_p).

Claims.
  (1) [P] the affine plane.  The four roots y_c1, y_c2, y_c3, sigma of L(t) = (t + sigma) f(t) form an affine F_2-plane, so
          L(t) = t^4 + (s2 + sigma^2) t^2 + V_r t + sigma s3 = l(t) + sigma s3 with l additive, and V_r = s3 + sigma s2 is the Moore
          determinant of the plane (section 181).  The opening is exactly O_p = V_r h_p f(y_p) f(y_p').
  (2) [P] the two-pair leading term.  The X of section 175 satisfies
              (y_p + y_q) X = W(p, q) = (y_q + sigma) f(y_p) + (y_p + sigma) f(y_q),
          so M_pq = h_p h_q W(p, q)^2 + corrections.  With lambda_p = h_p (y_p + sigma)^2, Lambda = sum_p lambda_p, over F_2
              sum_{p<q} h_p h_q W(p, q)^2 = Lambda * sum_p h_p f(y_p)^2  +  ( sum_p h_p L(y_p) )^2      (exact).
          The first part is (Lambda / V_r) times the lead's leading part; ord Lambda - e(r) >= 2Q + 2 - 2Q = 2 (a pair chord is 2Q deep, a
          single triple has e(r) <= 2Q), so it lies at least 2 below the lead's landing whatever the lead's cancellations.
  (3) [T] the rest.  The square (sum_p h_p L(y_p))^2 lies >= 2 deeper than the lead's landing L; the corrections of the two-pair terms
          >= 9 deeper (64) and >= 17 (128); the terms opening three or more pairs >= 16 (64) and >= 34 (128).  Collective (D): the sum of all
          mixed terms is strictly deeper than the lead.  Exhaustive on all 2520 nine-point configurations with three singles through 0 at 64
          (asserted), 60 random at 128 (asserted); scratch weakD.py: 400 random seeds each at N = 9, 11, 13 at 64 and 300 each at 128 (one or
          three singles), all with the mixed sum strictly deeper.
  (4) [T] where single mixed terms reach the lead (section 180's pairwise cancellation): at 64, 288 of 2520 nine-point configurations; always
          exactly the two terms M_ab, M_cb with a, c the tied cheapest openings and b the dearer pair, at the lead's order, cancelling (a first
          difference along the move a -> c, as for openings).
Runtime: about 5 minutes.
"""
import itertools
import random

W = 1 << 10
TL = 8
_TS = str.maketrans({'0': '0' * TL, '1': '0' * (TL - 1) + '1'})


def clmul(a, b, w=W):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_TS), 2) * int(bin(b)[2:].translate(_TS), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % TL) + s
    return int(s[TL - 1::TL], 2) & ((1 << w) - 1)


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


def box(j):
    w = 4 * j + 1
    if w not in _B:
        s = 1
        for i in range(1, (w - 1) // 2 + 1):
            s ^= dickson(i)
        _B[w] = s
    return _B[w]


def vand(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = clmul(p, a ^ b)
    return p


def s4321(ys):
    S = 0
    for B in itertools.combinations(ys, 5):
        S ^= vand(B)
    return S


_TS12 = str.maketrans({'0': '0' * 12, '1': '0' * 11 + '1'})


def clmul_exact(a, b):
    """carry-less product with 12-bit lanes (exact for factors of up to 4095 bits; the 8-bit lanes of clmul are exact only up to 255
    orders above the factors' valuations, which is all the square-wave checks below use)."""
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_TS12), 2) * int(bin(b)[2:].translate(_TS12), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % 12) + s
    return int(s[11::12], 2)


def mul(*xs):
    p = 1
    for x in xs:
        p = clmul_exact(p, x)
    return p


# (1), (2) exact identities on random power series (generic points)
rng = random.Random(197)
for _ in range(30):
    yc = [rng.getrandbits(120) | 1 << rng.randrange(1, 9) for _ in range(3)]
    s1 = yc[0] ^ yc[1] ^ yc[2]
    s2 = mul(yc[0], yc[1]) ^ mul(yc[0], yc[2]) ^ mul(yc[1], yc[2])
    s3 = mul(*yc)
    Vr = vand(yc)
    assert Vr == s3 ^ mul(s1, s2)

    def f(t):
        return mul(t ^ yc[0], t ^ yc[1], t ^ yc[2])

    def Lp(t):
        return mul(t ^ s1, f(t))
    for t in (rng.getrandbits(120) for _ in range(3)):
        assert Lp(t) == mul(t, t, t, t) ^ mul(s2 ^ mul(s1, s1), t, t) ^ mul(Vr, t) ^ mul(s1, s3)
    a, b = rng.getrandbits(120), rng.getrandbits(120)
    l = lambda t: mul(t, t, t, t) ^ mul(s2 ^ mul(s1, s1), t, t) ^ mul(Vr, t)  # noqa: E731
    assert l(a ^ b) == l(a) ^ l(b)
    yp, yq = rng.getrandbits(120), rng.getrandbits(120)
    d = yp ^ yq
    X = Vr ^ mul(d, (mul(yp ^ yc[0], yq ^ yc[0]) ^ mul(yp ^ yc[1], yq ^ yc[1]) ^ mul(yp ^ yc[2], yq ^ yc[2])))
    assert mul(d, X) == mul(yq ^ s1, f(yp)) ^ mul(yp ^ s1, f(yq))
    ps = [rng.getrandbits(120) for _ in range(5)]
    hs = [rng.getrandbits(120) for _ in range(5)]
    lhs = 0
    for i, j in itertools.combinations(range(5), 2):
        w = mul(ps[j] ^ s1, f(ps[i])) ^ mul(ps[i] ^ s1, f(ps[j]))
        lhs ^= mul(hs[i], hs[j], w, w)
    Lam = 0
    A1 = 0
    psi = 0
    for i in range(5):
        Lam ^= mul(hs[i], ps[i] ^ s1, ps[i] ^ s1)
        A1 ^= mul(hs[i], f(ps[i]), f(ps[i]))
        psi ^= mul(hs[i], Lp(ps[i]))
    assert lhs == mul(Lam, A1) ^ mul(psi, psi)
print("(1),(2) exact: affine-plane polynomial, Moore coefficient, W identity, two-body split")


# (3), (4) the square-wave model
def run(m, k, configs, check_ties):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    worst = {'part1': 99, 'part2': 99, 'corr': 99, 'high': 99}
    ties = 0
    for A in configs:
        pr = [c for c in range(P) if c in A and c + P in A]
        r = [c for c in A if c % P not in pr]
        y = {j: box(j) for j in A}
        sig = y[r[0]] ^ y[r[1]] ^ y[r[2]]
        Vr = vand([y[c] for c in r])
        SJ = {}
        for kk in range(k + 1):
            for I in itertools.combinations(pr, kk):
                SJ[I] = s4321([y[j] for j in r] + [y[q] for p in I for q in (p, p + P)])
        Mi = {}
        for kk in range(1, k + 1):
            for I in itertools.combinations(pr, kk):
                t = 0
                for k2 in range(kk + 1):
                    for J in itertools.combinations(I, k2):
                        t ^= SJ[J]
                Mi[I] = t
        lead = 0
        for p in pr:
            lead ^= Mi[(p,)]
        Lv = val(lead)
        mixed = SJ[tuple(pr)] ^ lead
        assert mixed == 0 or val(mixed) > Lv
        two, high = 0, 0
        for I, v in Mi.items():
            if len(I) == 2:
                two ^= v
            elif len(I) >= 3:
                high ^= v
        Lam, psi = 0, 0
        for p in pr:
            h = y[p + P] ^ y[p]
            Lam ^= mul(h, y[p] ^ sig, y[p] ^ sig)
            psi ^= mul(h, y[p] ^ sig, y[p] ^ y[r[0]], y[p] ^ y[r[1]], y[p] ^ y[r[2]])
        vr = val(Vr)
        part1 = clmul(clmul(Lam, lead) >> vr, inv(Vr >> vr))
        part2 = clmul(psi, psi)
        corr = two ^ part1 ^ part2
        for name, x in (('part1', part1), ('part2', part2), ('corr', corr), ('high', high)):
            worst[name] = min(worst[name], (val(x) - Lv) if x else 99)
        if check_ties:
            at = [I for I, v in Mi.items() if len(I) >= 2 and v and val(v) == Lv]
            assert not [I for I, v in Mi.items() if len(I) >= 2 and v and val(v) < Lv]
            if at:
                ties += 1
                assert len(at) == 2 and all(len(I) == 2 for I in at)
                b = (set(at[0]) & set(at[1])).pop()
                a, c = (set(at[0]) | set(at[1])) - {b}
                ea, eb, ec = (val(Mi[(x,)]) for x in (a, b, c))
                assert ea == ec < eb == Lv
    return worst, ties


m, k = 4, 3
M2, Q = 1 << m, 1 << (m - 2)
nine = [A for A in itertools.combinations(range(M2), 9) if A[0] == 0
        and len([c for c in range(2 * Q) if c in A and c + 2 * Q in A]) == 3]
worst, ties = run(m, k, nine, True)
assert len(nine) == 2520 and ties == 288
assert worst['part1'] >= 2 and worst['part2'] >= 2 and worst['corr'] >= 9 and worst['high'] >= 16
print(f"(3),(4) level 64, all {len(nine)} nine-point seeds: margins {worst}; {ties} with single mixed terms at the lead, all paired")
m = 5
M2, Q = 1 << m, 1 << (m - 2)
rng = random.Random(1970)
cfg = []
while len(cfg) < 60:
    A = sorted(rng.sample(range(M2), 9))
    if len([c for c in range(2 * Q) if c in A and c + 2 * Q in A]) == 3:
        cfg.append(tuple(A))
worst, _ = run(m, 3, cfg, False)
assert worst['part1'] >= 2 and worst['part2'] >= 2 and worst['corr'] >= 17 and worst['high'] >= 34
print(f"(3) level 128, 60 random nine-point seeds: margins {worst}")
