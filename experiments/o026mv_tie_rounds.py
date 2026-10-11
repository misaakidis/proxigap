"""o026mv -- rounds of tied openings: seven-point three-pair seeds are decided by one round, and every tied cube of openings lands at the sum
of its one-step increments, each at most 2S - 1 (framework section 188).

Square-wave model of o026ly: openings O(x, y) = Vand(s + P_x + P_y) for a single s and pairs P_x = {x, x + 2Q}; predict_two is the two-pair
formula of o026ly (one round of a two-way tie between openings differing in one pair).

Claims.
  (1) [T] seven points, three pairs: the lead (sum of the three two-pair openings) has order e_min + skT with
          a unique cheapest opening: its energy;  two tied cheapest openings O(u, z), O(w, z) sharing the pair z: the two-pair formula for the
          pairs u, w with singles s + {z, z + 2Q} (the shared pair an equal-closeness cancelling pair), then the third opening if shallower.
          Exact on all 245 three-pair seeds through 0 at 64 and 400 random at 128 (800 in scratch rounds7.py).
  (2) [P] the second round as a product.  For four values f00, f10, f01, f11 in characteristic 2 with f00 invertible,
          f00 + f10 + f01 + f11 = (f00 + f10)(f00 + f01) / f00 + (f10 f01 / f00)(K - 1),   K = f00 f11 / (f10 f01),
          by expanding the product.  For a square of openings {u, w} x {p1, p2}, f(x, y) = A(x) B(y) C(x, y) with C the four cross chords
          between P_x and P_y, so K = C(u,p1) C(w,p2) / (C(w,p1) C(u,p2)) is the cross-ratio of the cross chords (A and B cancel).
          The square sum is at e + f_x + f_y if ord(K - 1) > f_x + f_y, and at e + ord(K - 1) if ord(K - 1) < f_x + f_y.
          For a cube x0 + span D: write phi(x0 + eps) = phi(x0) prod_{S} K_S^{eps_S} (multiplicative Moebius, K_{s} = 1 + mu_s); if
          ord(K_S - 1) > sum_{s in S} f_s for every S in D with |S| >= 2, the cube sum is phi(x0) prod_{s in D} mu_s + deeper terms.
  (3) [T] the second-round law: on all seven nine-point four-way ties at 64 (the peer's exhaustive census: all square-shaped), the four-sum lies
          exactly at e + f_x + f_y, the sum of the two one-step increments (the brackets of either grouping tie among themselves), and the
          cross-ratio term lies 6 to 11 deeper.  The digit-serial rule then gives the skeletons 72, 72, 64, 48, 48, 48, 48 (ticks).
  (4) [T] the cube law.  One-pair openings phi_r(x) = Vand(r + P_x) (three singles r) are a function of the pair class x in Z/2Q alone, and
          pair-of-pairs openings phi_s(x, y) = Vand(s + P_x + P_y) of two classes.  On every tied subcube x0 + span{2^s : s in D} (for two
          variables, every product Cx x Cy of disjoint digit subcubes) all of whose openings have one order e, the sum lies at exactly
          e + sum_{s in D} f_s, f_s = the one-step increment ord(phi(x) + phi(x + 2^s)) - e, which is the same on all parallel edges.
          One-pair: 12 squares at 64; 1092 squares and 84 three-cubes at 128.  Pair-of-pairs: 9 product cubes at 64, 215 at 128 (up to 2 x 3).
          At 256 (scratch cubelaw1_256.py, cubelaw2_256.py, about 20 minutes): one-pair 29028 squares, 5940 three-cubes, 420 four-cubes;
          pair-of-pairs 3006 product cubes up to 3 x 4; all exact, increments uniform.
  (5) [T] the increments and the cross-ratio.  The one-step increments (T-units, move S = 2^s classes) are
          one-pair: f in {S, 2S - 2d (d = 2, ..., S/4), 2S - 1};  pair-of-pairs: f in {S, 2S - 1};
          (asserted at 64, 128; scratch fstats.py: the same at 256, one-pair {16, 24, 28, 31} at S = 16), so f_s <= 2S - 1, i.e.
          4 f_s <= 2 move - 4 in ticks.  By (2) the cube law on a square is ord(K - 1) > f_a + f_b, K = phi11 phi00 / (phi10 phi01) the
          multiplicative mixed difference; the margin ord(K - 1) - f_a - f_b is >= 1 on every tied one-pair square (12 at 64, 1092 at 128,
          and 29028 at 256 in scratch crossratio.py), with equality on 564 of 1092 at 128 and 7044 of 29028 at 256.  The triple cross-ratio of
          the three-cubes has margin >= 11 (84 at 128, 5940 at 256, scratch k3.py), so the pairwise cross-ratios are the binding condition.
Runtime: about 15 seconds.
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


def close(x, y, M2):
    return 1 << v2((x - y) % M2)


def predict_two(m, a, b, singles):
    """the two-pair formula of o026ly (skT relative to the configuration's own e_min)."""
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
        return base + 2 * S - 1
    d1, d2 = sorted([da[c1], da[c2]], reverse=True)
    return base + (2 * S - 1 if d1 == d2 else 2 * S - 2 * d1)


def emin_of(cl, M2):
    return min(sum(close(x, y, M2) for x, y in itertools.combinations(B, 2)) for B in itertools.combinations(cl, 5))


# (1) seven points, three pairs
for m, sample in ((4, None), (5, 400)):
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
        sets = random.Random(188).sample(sets, sample)
    kinds = {'unique': 0, 'two-way': 0}
    for A, pr in sets:
        s = [j for j in A if not any(j in (p, p + 2 * Q) for p in pr)]
        em = emin_of(list(A), M2)
        ops, lead = {}, 0
        for x, y in itertools.combinations(pr, 2):
            pts = s + [x, x + 2 * Q, y, y + 2 * Q]
            ops[(x, y)] = sum(close(p, q, M2) for p, q in itertools.combinations(pts, 2))
            lead ^= vand([BX[j] for j in pts])
        mn = min(ops.values())
        tied = [k for k, v in ops.items() if v == mn]
        assert len(tied) in (1, 2)
        if len(tied) == 1:
            pred = mn - em
            kinds['unique'] += 1
        else:
            (x1, y1), (x2, y2) = tied
            z = ({x1, y1} & {x2, y2}).pop()
            u, w = ({x1, y1} - {z}).pop(), ({x2, y2} - {z}).pop()
            pab = em + predict_two(m, u, w, s + [z, z + 2 * Q])
            rest = [v for k, v in ops.items() if k not in tied][0]
            assert pab != rest
            pred = min(pab, rest) - em
            kinds['two-way'] += 1
        assert val(lead) - em == pred, A
    print(f"(1) level {4 << m}: three-pair seeds decided by one round: {kinds}")

# (2), (3) nine points, four-way ties at 64
M2, Q = 16, 4
BX = [box(j) for j in range(M2)]
rows = [([1, 5, 17, 21, 25, 33, 37, 49, 53], 72), ([1, 5, 9, 21, 25, 37, 41, 53, 57], 72), ([1, 5, 9, 17, 25, 33, 41, 49, 57], 64),
        ([1, 5, 17, 25, 29, 33, 37, 49, 61], 48), ([1, 5, 21, 25, 33, 37, 53, 57, 61], 48), ([1, 5, 9, 25, 29, 37, 41, 57, 61], 48),
        ([1, 5, 9, 17, 29, 33, 37, 49, 61], 48)]
for ks, skel in rows:
    A = [(k - 1) // 4 for k in ks]
    pr = [c for c in A if c < 2 * Q and c + 2 * Q in A]
    s = [c for c in A if not any(c in (p, p + 2 * Q) for p in pr)]
    em = emin_of(A, M2)
    ops = {}
    for x, y in itertools.combinations(pr, 2):
        ops[(x, y)] = vand([BX[j] for j in s + [x, x + 2 * Q, y, y + 2 * Q]])
    en = {k: val(v) - em for k, v in ops.items()}
    mn = min(en.values())
    tied = sorted(k for k in en if en[k] == mn)
    done = False
    for u, w in itertools.combinations(pr, 2):
        p1, p2 = [p for p in pr if p not in (u, w)]
        if sorted(tuple(sorted(t)) for t in [(u, p1), (w, p1), (u, p2), (w, p2)]) != tied:
            continue
        f = lambda x, y: ops[tuple(sorted((x, y)))]  # noqa: E731
        S4 = f(u, p1) ^ f(w, p1) ^ f(u, p2) ^ f(w, p2)
        fx = val(f(u, p1) ^ f(w, p1)) - val(f(u, p1))
        fy = val(f(u, p1) ^ f(u, p2)) - val(f(u, p1))
        assert val(f(u, p2) ^ f(w, p2)) - val(f(u, p2)) == fx                 # brackets of one grouping tie
        base = f(u, p1)
        vb = val(base)
        prod = clmul(clmul(f(u, p1) ^ f(w, p1), f(u, p1) ^ f(u, p2)) >> vb, inv(base >> vb))
        cross = S4 ^ prod
        assert val(S4) - em == mn + fx + fy
        assert cross == 0 or val(cross) > val(S4)
        # digit-serial: all openings
        lead = 0
        for v in ops.values():
            lead ^= v
        assert 4 * (val(lead) - em) == skel
        done = True
        break
    assert done, ks
print("(2),(3) nine-point four-way ties at 64: four-sum at e + f_x + f_y exactly on all 7 rows, cross-ratio term deeper; skeletons 72,72,64,48x4")


# (4), (5) the cube law and the increments
def cube(x0, D):
    return [x0 ^ sum(1 << D[i] for i in range(len(D)) if mk >> i & 1) for mk in range(1 << len(D))]


for m, want1, want2, inc1, inc2 in ((4, {2: 12}, 9, {2: [3], 4: [4, 7]}, {2: [3], 4: [4, 7]}),
                                    (5, {2: 1092, 3: 84}, 215, {2: [3], 4: [4, 7], 8: [8, 12, 15]}, {2: [3], 4: [4, 7], 8: [8, 15]})):
    M2, Q = 1 << m, 1 << (m - 2)
    P, nd = 2 * Q, m - 1
    got1, f1, f2, n2, mg, nsq = {}, {}, {}, 0, 99, 0
    for r in itertools.combinations(range(M2), 3):
        if r[0] != 0:
            break
        cls = {c % P for c in r}
        if len(cls) < 3:
            continue
        phi = {x: vand([box(j) for j in list(r) + [x, x + P]]) for x in range(P) if x not in cls}
        for x in phi:
            for s in range(nd):
                y = x ^ (1 << s)
                if y in phi and x < y and val(phi[x]) == val(phi[y]):
                    f1.setdefault(1 << s, set()).add(val(phi[x] ^ phi[y]) - val(phi[x]))
        for k in range(2, nd + 1):
            for D in itertools.combinations(range(nd), k):
                for x0 in range(P):
                    C = cube(x0, D)
                    if any(x0 >> s & 1 for s in D) or any(x not in phi for x in C) or len({val(phi[x]) for x in C}) > 1:
                        continue
                    e, tot = val(phi[x0]), 0
                    for x in C:
                        tot ^= phi[x]
                    fs = [{val(phi[x] ^ phi[x ^ (1 << s)]) - e for x in C if not x >> s & 1} for s in D]
                    assert all(len(f) == 1 for f in fs) and val(tot) - e == sum(min(f) for f in fs)
                    got1[k] = got1.get(k, 0) + 1
                    if k == 2:
                        num = clmul(phi[C[3]], phi[C[0]]) ^ clmul(phi[C[1]], phi[C[2]])
                        mg = min(mg, val(num) - 2 * e - sum(min(f) for f in fs))
                        nsq += 1
    phi = {}
    for x, y in itertools.combinations(range(1, P), 2):
        phi[(x, y)] = phi[(y, x)] = vand([box(j) for j in [0, x, x + P, y, y + P]])
    for (x, y), v in phi.items():
        for s in range(nd):
            x2 = x ^ (1 << s)
            if x2 not in (0, y) and x2 > x and val(phi[(x2, y)]) == val(v):
                f2.setdefault(1 << s, set()).add(val(v ^ phi[(x2, y)]) - val(v))
    subs = [(D, cube(x0, D)) for k in range(nd + 1) for D in itertools.combinations(range(nd), k) for x0 in range(P)
            if not any(x0 >> s & 1 for s in D) and 0 not in cube(x0, D)]
    for (Dx, Cx), (Dy, Cy) in itertools.combinations(subs, 2):
        if len(Dx) + len(Dy) < 2 or set(Cx) & set(Cy) or len({val(phi[(x, y)]) for x in Cx for y in Cy}) > 1:
            continue
        e, tot = val(phi[(Cx[0], Cy[0])]), 0
        for x in Cx:
            for y in Cy:
                tot ^= phi[(x, y)]
        fs = [{val(phi[(x, y)] ^ phi[(x ^ (1 << s), y)]) - e for x in Cx for y in Cy if not x >> s & 1} for s in Dx]
        fs += [{val(phi[(x, y)] ^ phi[(x, y ^ (1 << s))]) - e for x in Cx for y in Cy if not y >> s & 1} for s in Dy]
        assert all(len(f) == 1 for f in fs) and val(tot) - e == sum(min(f) for f in fs)
        n2 += 1
    assert got1 == want1 and n2 == want2 and mg == 1 and nsq == want1[2]
    assert {S: sorted(v) for S, v in f1.items()} == inc1 and {S: sorted(v) for S, v in f2.items()} == inc2
    print(f"(4) level {4 << m}: cube law exact on {got1} one-pair tied cubes and {n2} pair-of-pairs product cubes; "
          f"(5) increments {inc1} / {inc2}, cross-ratio margin >= {mg}")
