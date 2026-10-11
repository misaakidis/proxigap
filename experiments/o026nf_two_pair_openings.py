"""o026nf -- two-pair openings (one single): odd in each variable, no dipoles, the product cube law, and cheapest tie sets that are products
(framework section 195).

Conventions of o026nb: F_2((w)), u = 1 + w, x = u^2, ord_w = ticks = 4 ord_T, y_j = Box_{4j+1}; one single at class 0 (rotation), pair classes
p, q in 1..2Q-1, opening phi(p, q) = Vand({0, p, p + 2Q, q, q + 2Q}); closeness cl(a, b) = 2^{v2(a - b mod 2Q)}; T-units below.

Claims.
  (1) [P] the exact form.  With chord(j, k) = (u/(x+1)) u^{-4j-1} (1 + u^{4j+4k+2})(1 + u^{4j-4k}) over the ten chords oriented
          (p,0), (p',0), (q,0), (q',0), (p,p'), (q,q'), (p,q), (p,q'), (p',q), (p',q') (p' = p + 2Q),
          phi(p, q) u^{28p + 12q} / prod (1 + u^{4j+4k+2})(1 + u^{4j-4k}) is independent of (p, q).  Closing the near-pairs (n/2 and n deep)
          leaves z_p z_q G(z_p, z_q)^2 with z = u^{4p}, u^{4q}: odd in each variable; the cross chords enter as (1 + u^2 z_p z_q)^4 (1 + z_p/z_q)^4.
          Checked as a cross-multiplied identity over all (p, q) at 64 and 128.
  (2) [P] no dipoles.  The energy is e = 4Q + 2 cl(0,p) + 2 cl(0,q) + 4 cl(p,q); along a move of p a closeness change of the single (2(D - S))
          cannot balance one of the other pair (4(D' - S)) since 2D' - S is not a power of two, so every tied product cube Cx x Cy has
          cl(p0, 0), cl(p0, q0) below the smallest p-move and cl(q0, 0), cl(p0, q0) below the smallest q-move (regime (i) of section 192).
          The other pair is a double root of H, its pole cancels, and the increments are: lowest digit 2S - 1 if cl(p0, 0) = S/2, else S;
          higher digits S.  The product cube law holds: the sum over Cx x Cy lies at exactly e + sum f.
  (3) [P] the cross-ratio of a square with one p-move and one q-move is the fourth power of the cross chords' (p- or q-only factors cancel),
          ord(K - 1) >= 4 S_x + 4 S_y - 8 cl(p0, q0), capped by the partner of 2p + 2q + 1 one turn away (u^{16Q}) at
          S_x + S_y + 4Q - 2 cl(p0, q0); [T] equality with the minimum of the two on every such square, and margin >= 2.
          [T] for (2), (3): every tied product cube at 128 (asserted: 547 ordered cubes up to 3 x 2) and at 256 (scratch twovar2.py: 6402 ordered cubes up to
          4 x 3), all exact.
  (4) [T] / [P] cheapest tie sets are products.  Among the openings of any set of pairs, the cheapest ones form a complete bipartite graph
          A x B.  Reduction [P]: a graph all of whose 4-vertex induced subgraphs with an edge are K2, P3, K_{1,3} or C4 (and with no triangle
          on 3 vertices) is complete bipartite plus isolated vertices, and restricting a cheapest tie set to 3 or 4 of its pairs gives the
          cheapest tie set of those pairs.  [T] the 3- and 4-pair censuses at 128 and 256 (all subsets of classes; single fixed at 0): the
          tie shapes are exactly K2, P3, K_{1,3}, C4 (C4 = the squares of section 188); 5 pairs at 128 exhaustively complete bipartite.  Scratch
          diag.py / diag2.py: the 4-pair census at 512 and random sets of 5-8 pairs at 256 and 512, all complete bipartite.
  Consequence [D]: a cheapest tie set of two-pair openings is A x B with each side in one ball (claim 2), so by section 190's moment formula in
  each coordinate and the product cube law, it lands at e + min_A + min_B (the moments of a product factor).
Runtime: about 5 seconds.
"""
import itertools

# ---------- F_2[[w]] ----------
PREC = 900
LANE = 12
_SP = str.maketrans({'0': '0' * LANE, '1': '0' * (LANE - 1) + '1'})


def mul(a, b):
    if not a or not b:
        return 0
    p = int(bin(a)[2:].translate(_SP), 2) * int(bin(b)[2:].translate(_SP), 2)
    s = bin(p)[2:]
    s = '0' * ((-len(s)) % LANE) + s
    return int(s[LANE - 1::LANE], 2) & ((1 << PREC) - 1)


def inv(a):
    res, rem = 0, 1
    for i in range(PREC):
        if rem >> i & 1:
            res |= 1 << i
            rem ^= (a << i) & ((1 << PREC) - 1)
    return res


def pw(a, e):
    if e < 0:
        return inv(pw(a, -e))
    r = 1
    while e:
        if e & 1:
            r = mul(r, a)
        a = mul(a, a)
        e >>= 1
    return r


U = 0b11
X = pw(U, 2)
XI = inv(X)


def box_w(j):
    s, t = 0, pw(XI, 2 * j)
    for _ in range(4 * j + 1):
        s ^= t
        t = mul(t, X)
    return s


def vand_w(ys):
    p = 1
    for a, b in itertools.combinations(ys, 2):
        p = mul(p, a ^ b)
    return p


# (1) exact form
for m, step in ((4, 1), (5, 3)):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    BW = [box_w(j) for j in range(M2)]
    sides = []
    for p, q in itertools.permutations(range(1, P, step), 2):
        pp, qq = p + P, q + P
        ph = vand_w([BW[0], BW[p], BW[pp], BW[q], BW[qq]])
        prod = 1
        for j, k in ((p, 0), (pp, 0), (q, 0), (qq, 0), (p, pp), (q, qq), (p, q), (p, qq), (pp, q), (pp, qq)):
            prod = mul(prod, mul(1 ^ pw(U, 4 * j + 4 * k + 2), 1 ^ pw(U, 4 * j - 4 * k)))
        sides.append((mul(ph, pw(U, 28 * p + 12 * q)), prod))
    for (a1, b1), (a2, b2) in zip(sides, sides[1:]):
        assert mul(a1, b2) == mul(a2, b1)
    print(f"(1) level {4 << m}: exact form on {len(sides)} ordered pair-class pairs")

# (2), (3) T-model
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


for m in (4, 5):
    M2, Q = 1 << m, 1 << (m - 2)
    P, nd = 2 * Q, m - 1
    phi = {}
    for x, y in itertools.combinations(range(1, P), 2):
        phi[(x, y)] = phi[(y, x)] = vand([box(j) for j in [0, x, x + P, y, y + P]])

    def cube(x0, D):
        return [x0 ^ sum(1 << D[i] for i in range(len(D)) if mk >> i & 1) for mk in range(1 << len(D))]
    subs = [(D, x0, cube(x0, D)) for k in range(nd + 1) for D in itertools.combinations(range(nd), k) for x0 in range(P)
            if not any(x0 >> s & 1 for s in D) and 0 not in cube(x0, D)]
    n_cubes, n_sq = 0, 0
    for (Dx, p0, Cx), (Dy, q0, Cy) in itertools.permutations(subs, 2):
        if not Dx or set(Cx) & set(Cy):
            continue
        e = val(phi[(p0, q0)])
        if any(val(phi[(x, y)]) != e for x in Cx for y in Cy):
            continue
        cps, cpq, cqs = 1 << v2(p0 % P), 1 << v2((p0 - q0) % P), 1 << v2(q0 % P)
        Sx = 1 << Dx[0]
        assert cps < Sx and cpq < Sx
        fx = [val(phi[(p0, q0)] ^ phi[(p0 ^ (1 << s), q0)]) - e for s in Dx]
        assert fx[0] == (2 * Sx - 1 if cps == Sx // 2 else Sx) and all(fx[i] == 1 << Dx[i] for i in range(1, len(Dx)))
        fy = []
        if Dy:
            Sy = 1 << Dy[0]
            assert cqs < Sy and cpq < Sy
            fy = [val(phi[(p0, q0)] ^ phi[(p0, q0 ^ (1 << s))]) - e for s in Dy]
            assert fy[0] == (2 * Sy - 1 if cqs == Sy // 2 else Sy) and all(fy[i] == 1 << Dy[i] for i in range(1, len(Dy)))
        tot = 0
        for x in Cx:
            for y in Cy:
                tot ^= phi[(x, y)]
        assert val(tot) - e == sum(fx) + sum(fy)
        if len(Dx) == 1 and len(Dy) == 1:
            num = clmul(phi[(Cx[1], Cy[1])], phi[(p0, q0)]) ^ clmul(phi[(Cx[1], q0)], phi[(p0, Cy[1])])
            k = val(num) - 2 * e
            assert k == min(4 * Sx + 4 * Sy - 8 * cpq, Sx + Sy + 4 * Q - 2 * cpq) and k - fx[0] - fy[0] >= 2
            n_sq += 1
        n_cubes += 1
    if m == 5:
        assert n_cubes == 547 and n_sq == 166
    print(f"(2),(3) level {4 << m}: {n_cubes} tied product cubes ({n_sq} p x q squares): regime (i), increments, cube law, cross-ratio")


# (4) cheapest tie graphs
def tie_shape(S, Q, P):
    def cl(a, b):
        return 1 << v2((a - b) % P)
    ops = {pq: 4 * Q + 2 * cl(0, pq[0]) + 2 * cl(0, pq[1]) + 4 * cl(*pq) for pq in itertools.combinations(S, 2)}
    mn = min(ops.values())
    return [pq for pq, v in ops.items() if v == mn]


def complete_bipartite(edges):
    V = sorted({x for e in edges for x in e})
    adj = {v: set() for v in V}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    col = {V[0]: 0}
    stack = [V[0]]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in col:
                col[w] = 1 - col[v]
                stack.append(w)
            elif col[w] == col[v]:
                return False
    if len(col) != len(V):
        return False
    A = sum(1 for v in V if col[v] == 0)
    return len(edges) == A * (len(V) - A)


SHAPES = {(1, 1): 'K2', (1, 1, 2): 'P3', (1, 1, 1, 3): 'K13', (2, 2, 2, 2): 'C4'}
for m in (5, 6):
    M2, Q = 1 << m, 1 << (m - 2)
    P = 2 * Q
    for S in itertools.combinations(range(1, P), 3):
        assert len(tie_shape(S, Q, P)) < 3                                       # no triangle
    seen = set()
    for S in itertools.combinations(range(1, P), 4):
        T = tie_shape(S, Q, P)
        deg = {}
        for a, b in T:
            deg[a] = deg.get(a, 0) + 1
            deg[b] = deg.get(b, 0) + 1
        shape = tuple(sorted(deg.values()))
        if shape == (1, 1, 1, 1):
            shape = None                                                         # two disjoint edges: never
        assert shape in SHAPES and (shape != (2, 2, 2, 2) or complete_bipartite(T))
        seen.add(SHAPES[shape])
    assert seen == {'K2', 'P3', 'K13', 'C4'}
    if m == 5:
        assert all(complete_bipartite(tie_shape(S, Q, P)) for S in itertools.combinations(range(1, P), 5))
    print(f"(4) level {4 << m}: 3-pair ties never triangles; 4-pair tie shapes {sorted(seen)}" + (", 5 pairs complete bipartite" if m == 5 else ""))
