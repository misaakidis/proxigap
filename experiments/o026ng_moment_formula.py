"""o026ng -- the moment formula as a theorem for one- and two-pair openings: level sets are one ball or two dipole balls, cheapest two-pair
tie sets are explicit products, and the digit costs are injective on subsets, so every tie set lands at its unique cheapest odd moment
(framework section 196).

Square-wave model (o026mv arithmetic, T-units).  One-pair openings phi_r(x) (three singles r, pair class x mod 2Q); two-pair openings
phi(p, q) (single at 0).  cl(a, b) = 2^{v2(a - b mod 2Q)}.

Claims.
  (1) [P] one-pair level sets.  Let c1, c2 be the closest singles (closeness alpha) and c3 the third (closeness beta < alpha to both; a binary
          tree has no equidistant triple).  A position x lies in exactly one region, with sum of closenesses
            R4 (off the root, cl = delta < beta to all):         3 delta
            R3 (near c3, cl(x, c3) = gamma > beta):               2 beta + gamma
            R2 (cl(x, c3) = beta, cl(x, c1) = cl(x, c2) = eps < alpha):  beta + 2 eps
            R1 (near c1 or near c2 at zeta > alpha):               beta + alpha + zeta
          and no two regions (or parameters) share a value: R3 = R2 needs gamma = 2eps - beta, R2 = R1 needs zeta = 2eps - alpha <= 0, R3 = R1
          needs beta + gamma = alpha + zeta (two distinct powers of two have one binary sum), R4 < 1.5 beta < the rest.  So every level set is
          one ball (R2, R3, R4) or two balls swapped by the dipole c1 <-> c2 (R1),
          the dipole move having valuation log alpha below the ball digits.  [T] all triples through 0 at 128, 256, 512 (scratch shapes.py:
          also 1024, 85464 level sets).
  (2) [P] two-pair cheapest tie sets.  With c(x) = cl(0, x), e(x, y) = 2c(x) + 2c(y) + 4cl(x, y), cl(x, y) = min(c(x), c(y)) if c(x) != c(y)
          and >= 2c otherwise.  Among the openings of a pair set V with closeness classes c_min < c' < ..., the cheapest set is exactly
            (a) V_{c'} x V_{c_min}, value 2c' + 6c_min, or
            (b) the class V_{c_min} split at its first differing bit (closeness cl_min), value 4c_min + 4cl_min,
          and (a), (b) never tie (c' = 2cl_min - c_min is not a power of two); every other opening is strictly dearer.  Both are complete
          bipartite with each side a ball.  [T] all pair sets of 2-6 pairs at 128 and 5000 random sets per size 2-8 at 256.
  (3) [P] injective costs.  In a ball the digit costs are f_low in {S, 2S - 1, 2S - 2cl} (cl < S/2) and S above it (sections 192, 195); with a
          dipole they are f_d in {S_d, 2S_d - 1}, f_1 in {S_1, 2S_1 - 2S_d} (S_1 >= 4S_d) and S above (section 193).  Distinct digit subsets have
          distinct costs (residues mod 2S_1, then binary), so the cheapest odd moment is unique and the moment formula of section 190 is exact:
          sum_{y in T} phi(y) has order e + min{cost(S) : m_S(T) odd}, deviations from multiplicativity lying deeper than the cost of the
          moment they carry.
  (4) [T] the formula on actual openings at 128.  One-pair: every subset T of every level set of every triple through 0 (balls in the digits
          above the region's closeness, two balls joined by the dipole translate), with the increments measured; the minimum is unique and the
          order matches (34548 subsets).  Two-pair: 3000 random pair sets, cheapest set A x B, order e + min_A + min_B.
Runtime: about 10 seconds.
"""
import itertools
import random

W = 1 << 9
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


def regions(r, P):
    def cl(a, b):
        return 1 << v2((a - b) % P)
    c1, c2 = max(itertools.combinations(r, 2), key=lambda pr: cl(*pr))
    c3 = [c for c in r if c not in (c1, c2)][0]
    al, be = cl(c1, c2), cl(c3, c1)
    assert cl(c3, c2) == be < al
    reg = {}
    for x in range(P):
        if x in {c % P for c in r}:
            continue
        a, b, g = cl(x, c1), cl(x, c2), cl(x, c3)
        if g > be:
            key, value, rad = ('R3', g), 2 * be + g, g
        elif a < be:
            assert a == b == g
            key, value, rad = ('R4', a), 3 * a, a
        elif a == b < al:
            assert g == be
            key, value, rad = ('R2', a), be + 2 * a, a
        else:
            z = max(a, b)
            assert min(a, b) == al and g == be
            key, value, rad = ('R1', z), be + al + z, z
        assert value == a + b + g
        reg.setdefault(key, (value, rad, []))[2].append(x)
    return reg, (c1, c2, c3, al, be)


def min_cost(T_coords, costs):
    """unique min over digit subsets S with odd moment m_S(T); returns (cost, unique?)."""
    keys = list(costs)
    best, cnt = None, 0
    for k in range(len(keys) + 1):
        for S in itertools.combinations(keys, k):
            m = sum(1 for cd in T_coords if all(cd[s] for s in S)) % 2
            if not m:
                continue
            c = sum(costs[s] for s in S)
            if best is None or c < best:
                best, cnt = c, 1
            elif c == best:
                cnt += 1
    return best, cnt == 1


# (1) one-pair level sets: one region per value
for m in (5, 6, 7):
    P = 1 << (m - 1)
    nsets = 0
    for r in itertools.combinations(range(P), 3):
        if r[0] != 0:
            break
        if len({c % P for c in r}) < 3:
            continue
        reg, _ = regions(r, P)
        values = [v for v, _, _ in reg.values()]
        assert len(values) == len(set(values))
        nsets += len(values)
    print(f"(1) level {4 << m}: every level set of every triple is one region ({nsets} level sets)")


# (2) two-pair cheapest tie sets
def cheapest(S, P):
    def cl(a, b):
        return 1 << v2((a - b) % P)
    ops = {pq: 2 * cl(0, pq[0]) + 2 * cl(0, pq[1]) + 4 * cl(*pq) for pq in itertools.combinations(S, 2)}
    mn = min(ops.values())
    return {frozenset(pq) for pq, v in ops.items() if v == mn}


def predicted_two(S, P):
    c = {x: 1 << v2(x) for x in S}
    vals = sorted(set(c.values()))
    cmin = vals[0]
    B = [x for x in S if c[x] == cmin]
    cands = []
    if len(vals) >= 2:
        A = [x for x in S if c[x] == vals[1]]
        cands.append((2 * vals[1] + 6 * cmin, A, B))
    if len(B) >= 2:
        clmin = min(1 << v2((a - b) % P) for a, b in itertools.combinations(B, 2))
        A1 = [x for x in B if (x - B[0]) % (2 * clmin) == 0]
        cands.append((4 * cmin + 4 * clmin, A1, [x for x in B if x not in A1]))
    cands.sort(key=lambda t: t[0])
    assert len(cands) == 1 or cands[0][0] != cands[1][0]
    return cands[0][1], cands[0][2]


for m in (5, 6):
    Q = 1 << (m - 2)
    P = 2 * Q
    rng = random.Random(196 + m)
    cnt = 0
    for k in range(2, 9):
        if m == 5 and k <= 6:
            sets = itertools.combinations(range(1, P), k)
        else:
            sets = (tuple(sorted(rng.sample(range(1, P), k))) for _ in range(5000))
        for S in sets:
            A, B = predicted_two(S, P)
            assert cheapest(S, P) == {frozenset((a, b)) for a in A for b in B}
            cnt += 1
    print(f"(2) level {4 << m}: cheapest two-pair tie set = (a) or (b) on {cnt} pair sets")

# (3) injective costs (all admissible parameter values through S_1 = 64)
for s0 in range(1, 7):
    S = 1 << s0
    highs = [1 << t for t in range(s0 + 1, s0 + 4)]
    for flow in [S, 2 * S - 1] + [2 * S - 2 * c for c in (1 << i for i in range(s0 - 1)) if c < S // 2]:
        costs = [flow] + highs
        sums = [sum(c for c, b in zip(costs, mask) if b) for mask in itertools.product((0, 1), repeat=len(costs))]
        assert len(sums) == len(set(sums))
for sd in range(0, 5):
    Sd = 1 << sd
    for s1 in range(sd + 2, sd + 4):
        S1 = 1 << s1
        for fd in (Sd, 2 * Sd - 1):
            for f1 in (S1, 2 * S1 - 2 * Sd):
                costs = [fd, f1] + [1 << t for t in range(s1 + 1, s1 + 3)]
                sums = [sum(c for c, b in zip(costs, mask) if b) for mask in itertools.product((0, 1), repeat=len(costs))]
                assert len(sums) == len(set(sums))
print("(3) digit costs injective on subsets (ball and dipole systems)")

# (4) the formula on actual openings at 128
m = 5
M2, Q = 1 << m, 1 << (m - 2)
P = 2 * Q
n_T = 0
for r in itertools.combinations(range(M2), 3):
    if r[0] != 0:
        break
    if len({c % P for c in r}) < 3:
        continue
    phi = {x: vand([box(j) for j in list(r) + [x, x + P]]) for x in range(P) if x not in {c % P for c in r}}
    reg, (c1, c2, c3, al, be) = regions(r, P)
    for key, (value, rad, xs) in reg.items():
        k = 2 * rad                                      # ball modulus: digits s with 2^s >= k
        digits = [1 << s for s in range(m - 1) if (1 << s) >= k]
        if key[0] == 'R1':
            y1, y2 = (c1 % P + rad) % k, (c2 % P + rad) % k
            base = [x for x in xs if x % k == y1]
            other = [x for x in xs if x % k == y2]
            assert len(base) == len(other) == len(xs) // 2
            d = y2 - y1
            coords = {}
            for x in xs:
                yb = y1 if x % k == y1 else y2
                cd = {('d',): int(yb == y2)}
                for s in digits:
                    cd[s] = int(bool((x - yb) & s))
                coords[x] = cd
            x0 = y1
        else:
            y0 = xs[0] % k
            assert all(x % k == y0 for x in xs)
            coords = {x: {s: int(bool((x - y0) & s)) for s in digits} for x in xs}
            x0 = y0
        assert x0 in phi
        e = val(phi[x0])
        assert all(val(phi[x]) == e for x in xs)
        costs = {s: val(phi[x0] ^ phi[x0 + s]) - e for s in digits}
        if key[0] == 'R1':
            costs[('d',)] = val(phi[x0] ^ phi[x0 + d]) - e
        for size in range(1, len(xs) + 1):
            for T in itertools.combinations(xs, size):
                tot = 0
                for x in T:
                    tot ^= phi[x]
                best, unique = min_cost([coords[x] for x in T], costs)
                assert unique and val(tot) - e == best, (r, key, T)
                n_T += 1
print(f"(4) level 128, one-pair: moment formula exact with a unique minimum on all {n_T} subsets of all level sets")

phi2 = {}
for x, y in itertools.combinations(range(1, P), 2):
    phi2[(x, y)] = phi2[(y, x)] = vand([box(j) for j in [0, x, x + P, y, y + P]])
rng = random.Random(1962)
n_two = 0
for _ in range(3000):
    S = tuple(sorted(rng.sample(range(1, P), rng.randrange(2, 9))))
    A, B = predicted_two(S, P)
    lead = 0
    for a in A:
        for b in B:
            lead ^= phi2[(a, b)]
    e = val(phi2[(A[0], B[0])])
    mins = []
    for side, other0 in ((A, B[0]), (B, A[0])):
        if len(side) == 1:
            mins.append(0)
            continue
        lowest = min(1 << v2((x - y) % P) for x, y in itertools.combinations(side, 2))
        digits = [1 << s for s in range(m - 1) if (1 << s) >= lowest]
        y0 = side[0] % lowest
        assert all(x % lowest == y0 for x in side)
        coords = [{s: int(bool((x - y0) & s)) for s in digits} for x in side]
        pb = y0                                          # ball base (a phantom position is allowed: it lies in the ball)
        assert pb != 0 and pb != other0
        e0 = val(phi2[(pb, other0)])
        assert e0 == e
        costs = {s: val(phi2[(pb, other0)] ^ phi2[(pb + s, other0)]) - e for s in digits}
        best, unique = min_cost(coords, costs)
        assert unique
        mins.append(best)
    assert val(lead) - e == sum(mins), (S, A, B)
    n_two += 1
print(f"(4) level 128, two-pair: lead of the cheapest set A x B at e + min_A + min_B on {n_two} random pair sets")
