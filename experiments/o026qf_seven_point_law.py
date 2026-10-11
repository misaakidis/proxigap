"""o026qf -- the seven-point square-wave law (Theorem U), characteristic-2 model; note KUMMER_TRACE_POINT_FORM_20261011.md, section 25.

Model.  x = 1 + pi over F_2[[pi]], T = x + 1/x (ord_pi T = 2; all orders below are T-orders).  A configuration is a set J of 7 distinct
classes (integers >= 0), y(j) = Box_(1+4j)(x), S(J) = sum_(|B|=5) prod_(a<b in B)(y_a + y_b) = s_4321(y), c(u,v) = 2^v2(u-v),
e_min = least committee energy, W = largest order of a 2- or 4-sum (one deepest pair at depth b: W = 2^b; two or three deepest pairs:
W = 2^b + 2^a*, a* the largest crossing depth among them), skeleton = ord_T S - e_min.

THEOREM U [P, computer-assisted].  For every 7-set J of classes:  ord_T S(J) <= e_min(J) + W(J) - 1.

Claims (each asserted below; the proofs are in the note).
 (a) [T] Exact F_2[[pi]] engine: Kronecker multiplication in 16-bit slots, guarded by P <= 60000 < 65536 (no slot overflows), checked
     against schoolbook products; chord rule theta log(y_u + y_v) = phi(2(u+v)+1) + phi(1) and chord order 2^v2(u-v) on 40 pairs.
 (b) [P] Three certificates, valid for EVERY digit filling of a 2-adic trie:
       C1  twin-product identity, odd number of Psi-maximisers: exact ord S;
       C*r the same identity normalised by any reference term z1, odd T-half: the half of term z starts at n_z + c(x,y) + c(z1,z) - 1
           if x+y+z1+z is even (the trie fixes this parity) and at >= n_z + c(x,y) + c(z1,z) otherwise: an upper bound;
       Z4  Lagrange expansion with |Z| = 4 and the exact 5-point law: exact ord S.
     [T] Engine, deep fillings WITH a random orientation at every node (seeded): 600 seven-point fillings (law 600/600, C1 exact
     514/514, Z4 exact 571/571, C*r bound 590/590, tree formula for W = code W 600/600) and 1,500 five-point sets (5-point law exact).
 (c) [T] All 361,725 seven-leaf 2-adic tries with node depths < 14.  First certificate: C1 328,658, C*r 28,226, Z4 3,442, none 1,399,
     and the 1,399 are Theorem-A shape O 935, X2 364, R1 45, R2 55 (depths < 10: 37,374 = 32,039 + 4,284 + 713 + 338, the 338 being
     182 + 120 + 15 + 21).  On the 7,756 tries with depths < 8 the certificates are consistent: exact values agree, lie below every C*r
     bound and never exceed W - 1.
 (d) [P] Stabilisation lemma: a comparison sum_r m_r 2^{D_r} + c over the distinct node depths D_0 < D_1 < ... keeps its sign when the
     gap before rank i (or the root depth, i = 0) is stretched, provided the part over ranks >= i is nonzero and the low mass
     sum_{r<i}|m_r| + |c| < 2^gap.  [T] Over the 163 packed order types and every C1 / C*r / Z4 / target comparison, in BOTH parity
     cases (root depth 0; root depth >= 1, all classes of one parity): largest low mass 20 in each, so G = 5.  Theorem A's
     inequalities (E), (R) on the 17 shape-O order types: largest low mass 12, so G_A = 4.
 (e) The four leftover classes, for every depth:
     Theorem A, shape O [P]: (N) nine-committee identity and (G) closed form of the four cross committees, verified symbolically over
         GF(2) here; (D) theta log(V_b/V_a) of order exactly 2^(a+1) - 1 (by hand; 24 engine fillings); (E), (R) on all 14,080
         shape-O instances of C_4, hence for every depth by (d).
     X2 [P]: energies and the X4 bound in closed form for all 1,330 parameter sets with b <= 20; face-law congruence on 70 fillings;
         midpoint residue lemma on 150 random quads (non-parallelogram ones included); engine skeleton 2^b <= W - 1 for b <= 6 (70
         fillings, half of them flipped).
     R1, R2 [P]: every numbered step of the hand proof (energies, kappa maxima, block valuations via forced valuations, X4 and grouped-pair
         bounds) for all d0, g <= 16 (544 parameter sets); engine skeletons for b <= 10 (49 cases): R1 2^b - 2^d1 - 1 (g = 1) and
         7*2^b/8 (g >= 2); R2 2^b - 1 - 2^d1 + 2^(d0+1) (g >= 2) and 2^b - 2^(d0+1) (g = 1).  Scratch FFT runs fam_0.log, fam_1.log,
         fam_big_0.log, fam_big_1.log found the same closed forms for all d0 + g <= 12 and six cases with b = 17, 18.
 (f) [T] The compressed set C_5 (root depth <= 5, every depth gap <= 5): all 1,450,650 tries.  First certificate: C1 1,404,630,
     C*r 42,380, Z4 2,560, none 1,080 = Theorem-A shape O 870 + X2 150 + R1 30 + R2 30.  Every trie stretches from one in C_5 with the
     same C1 / C*r / Z4 verdicts and Theorem-A status (d), and the leftover classes are closed under stretching and proved for every
     depth (e).  This proves Theorem U.
 (g) Guard: this file contains no model identifiers (AGENTS.md rule).
Runtime: 4 to 6 minutes on one core (247 s idle, 330 s under load).  The prize is not proved.
"""
import itertools
import random
import collections
import time
import sys
import numpy as np

N7, N5 = 600, 1500
B_COUNTS = {'law': 600, 'C1': 514, 'Z4': 571, 'Cr': 590}
N_PATS_A = 17
T0 = time.time()
PASS = collections.Counter()
def ok(name, cond):
    assert cond, name
    PASS[name] += 1

# ===================================================================== (a) engine
P = 6000
MASK = (1 << P) - 1
_BOX = {}
def setP(p):
    global P, MASK
    assert 16 <= p <= 60000, "Kronecker slots are 16-bit: precision must stay well below 65536"
    P = p; MASK = (1 << p) - 1; _BOX.clear()
def _spread(a):
    by = np.frombuffer(a.to_bytes((P + 7) // 8, 'little'), dtype=np.uint8)
    return int.from_bytes(np.unpackbits(by, bitorder='little')[:P].astype(np.uint16).tobytes(), 'little')
def _unspread(c):
    L = max(2 * P, (c.bit_length() + 7) // 8); L += L & 1
    arr = np.frombuffer(c.to_bytes(L, 'little'), dtype=np.uint16)[:P] & 1
    return int.from_bytes(np.packbits(arr.astype(np.uint8), bitorder='little').tobytes(), 'little')
def mul(a, b):
    a &= MASK; b &= MASK
    if a == 0 or b == 0: return 0
    if a == 1: return b
    if b == 1: return a
    assert P <= 60000
    return _unspread(_spread(a) * _spread(b)) & MASK
def ordp(a):
    a &= MASK
    return (a & -a).bit_length() - 1 if a else None
def inv(a):
    assert a & 1
    r, prec = 1, 1
    while prec < P:
        prec = min(2 * prec, P); r = mul(mul(r, r), a) & ((1 << prec) - 1)
    return r
def luc(k):  # x^k = prod over the bits of k of (1 + pi^(2^bit)), k >= 0
    r, bit = 1, 0
    while k:
        if k & 1 and (1 << bit) < P: r ^= (r << (1 << bit)) & MASK
        k >>= 1; bit += 1
    return r
def boxk(k):  # Box_k = x^(-h) (x^k + 1)/(1 + x), h = (k - 1)/2
    return mul(inv(luc((k - 1) // 2)), (luc(k) ^ 1) >> 1)
def y(j):
    if j not in _BOX: _BOX[j] = boxk(1 + 4 * j)
    return _BOX[j]
def vand(ys):
    r = 1
    for a, b in itertools.combinations(ys, 2): r = mul(r, a ^ b)
    return r
def ssum(J, size=5):
    s = 0
    for B in itertools.combinations(J, size): s ^= vand([y(j) for j in B])
    return s
_OM = {}
def theta(f):  # x d/dx = the odd-in-T part (theta T^k = k T^k)
    if P not in _OM:
        _OM[P] = int('10' * (P // 2 + 1), 2) & MASK   # bits at odd positions
    d = (f & _OM[P]) >> 1
    return (d ^ (d << 1)) & MASK
def tord(f):
    o = ordp(f); return None if o is None else o // 2
def ratio(num, den):
    """num/den as a power series when ord num >= ord den (both in pi)"""
    k = ordp(den)
    return mul(num >> k, inv(den >> k))

def sec_a():
    rnd = random.Random(1)
    setP(2000)
    for _ in range(20):   # Kronecker product equals the schoolbook product
        a, b = rnd.getrandbits(P), rnd.getrandbits(P); r = 0; bb = b; aa = a
        while bb:
            if bb & 1: r ^= aa
            aa = (aa << 1) & MASK; bb >>= 1
        ok('(a) Kronecker multiply = schoolbook', mul(a, b) == r)
    Tser = luc(1) ^ inv(luc(1))
    ok('(a) theta T = T, theta T^2 = 0', theta(Tser) == Tser and theta(mul(Tser, Tser)) == 0)
    for _ in range(40):
        u, v = rnd.sample(range(0, 300), 2)
        ch = y(u) ^ y(v); m = 2 * (u + v) + 1
        lhs = mul(theta(ch), mul(luc(m) ^ 1, luc(1) ^ 1))
        rhs = mul(ch, mul(luc(m), luc(1) ^ 1) ^ mul(luc(1), luc(m) ^ 1))
        ok('(a) chord rule: theta log(y_u+y_v) = phi(2(u+v)+1) + phi(1)', lhs == rhs)
        ok('(a) chord order = 2^v2(u-v)', tord(ch) == chord(u, v))
    setP(6000)
    ok('(a) known value: skeleton of (0,64,1,33,17,49,9) is 57',
       tord(ssum([0, 64, 1, 33, 17, 49, 9])) - emin_of(cmat([0, 64, 1, 33, 17, 49, 9])) == 57)

# ===================================================================== tries and tree data
def v2(d):
    d = abs(d); return (d & -d).bit_length() - 1 if d else 10 ** 6
def chord(u, v): return 1 << v2(u - v)
IDX = range(7)
def cmat(J):
    return [[chord(J[a], J[b]) if a != b else 0 for b in range(len(J))] for a in range(len(J))]
def emin_of(c, n=7):
    return min(sum(c[a][b] for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(range(n), 5))
def shapes(n, dmin, K):
    """unordered 2-adic tries on n leaves with root depth >= dmin, node depths < K: ('L',) or (d, left, right)"""
    if n == 1:
        yield ('L',); return
    for d in range(dmin, K):
        for n0 in range(1, n // 2 + 1):
            n1 = n - n0
            L0 = list(shapes(n0, d + 1, K))
            if n1 != n0:
                for a in L0:
                    for b in shapes(n1, d + 1, K): yield (d, a, b)
            else:
                for i in range(len(L0)):
                    for j in range(i, len(L0)): yield (d, L0[i], L0[j])
def realize(t, base=0):
    if t[0] == 'L': return [base]
    d, a, b = t
    return realize(a, base) + realize(b, base | (1 << d))
def depths(t): return set() if t[0] == 'L' else {t[0]} | depths(t[1]) | depths(t[2])
def remap(t, f): return t if t[0] == 'L' else (f[t[0]], remap(t[1], f), remap(t[2], f))
def trie_of(J):
    def rec(S, pos):
        if len(S) == 1: return ('L',)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1: d += 1
        return (d, rec([j for j in S if not (j >> d) & 1], d + 1), rec([j for j in S if (j >> d) & 1], d + 1))
    return rec(list(J), 0)
def fill(t, rnd, extra=4):
    """random digit filling of a trie: random shared bits, random tails, and a random ORIENTATION at every node"""
    top = max(depths(t)) + extra; out = []
    def rec(t, val, pos):
        if t[0] == 'L':
            out.append(val + (rnd.randrange(0, 1 << max(0, top - pos)) << pos)); return
        d, A, B = t
        val2 = val + ((rnd.randrange(0, 1 << (d - pos)) << pos) if d > pos else 0)
        if rnd.random() < 0.5: A, B = B, A
        rec(A, val2, d + 1); rec(B, val2 + (1 << d), d + 1)
    rec(t, 0, 0)
    return out
def rand_conf(rnd, M, N=7):
    pts = {0}
    while len(pts) < N:
        b = rnd.choice(sorted(pts)); d = rnd.randrange(0, M)
        pts.add((b + (1 << d) * (2 * rnd.randrange(0, 1 << max(0, M - d - 1)) + 1)) % (1 << M))
    return sorted(pts)

def W_of(c, n=7):
    W = max(c[a][b] for a, b in itertools.combinations(range(n), 2))
    for Q in itertools.combinations(range(n), 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            if c[p][q] == c[r][s] and c[p][r] < c[p][q]: W = max(W, c[p][q] + c[p][r])
    return W

# ---------------------------------------------------------------- the 5-point law (twins Theorem 2), tree data only
def lg(c): return c.bit_length() - 1
def phi5(c, K): return min(c[a][b] + c[a][d] + c[b][d] for a, b, d in itertools.combinations(K, 3))
def sk5(c, K):
    pairs = list(itertools.combinations(K, 2)); cm = max(c[a][b] for a, b in pairs)
    top = [(a, b) for a, b in pairs if c[a][b] == cm]
    if len(top) == 1:
        R = [k for k in K if k not in top[0]]
        return c[R[0]][R[1]] + c[R[0]][R[2]] + c[R[1]][R[2]] - phi5(c, K)
    (p, pp), (q, qq) = top; b = lg(cm); a = lg(c[p][q])
    r = [k for k in K if k not in (p, pp, q, qq)][0]; s = max(lg(c[r][z]) for z in (p, pp, q, qq))
    if s <= a - 2: return 1 << b
    if s == a - 1: return (1 << a) + (1 << b) - 1
    return (1 << b) - (1 << s)

# ---------------------------------------------------------------- certificates C1, C*r, Z4 (pure tree arithmetic)
def analyze(c, par):
    deg = [sum(c[a][b] for b in IDX if b != a) for a in IDX]
    E = sum(c[a][b] for a, b in itertools.combinations(IDX, 2))
    kap = [[deg[a] + deg[b] - c[a][b] if a != b else None for b in IDX] for a in IDX]
    kmax = max(kap[a][b] for a, b in itertools.combinations(IDX, 2)); emin = E - kmax; W = W_of(c)
    c1 = set()
    for x, yy in itertools.combinations(IDX, 2):
        psi = [kap[x][z] + kap[yy][z] for z in IDX if z not in (x, yy)]; M = max(psi)
        if psi.count(M) % 2: c1.add(kmax + kap[x][yy] - M)
    cr = None
    for x, yy in itertools.combinations(IDX, 2):
        for z1 in IDX:
            if z1 in (x, yy): continue
            ex, lb = [], []; p1 = kap[x][z1] + kap[yy][z1]
            for z in IDX:
                if z in (x, yy, z1): continue
                bz = p1 - kap[x][z] - kap[yy][z] + c[x][yy] + c[z][z1]
                if (par[x] + par[yy] + par[z] + par[z1]) % 2 == 0: ex.append(bz - 1)   # exact odd-half order
                else: lb.append(bz)                                                    # lower bound
            if not ex: continue
            m = min(ex)
            if ex.count(m) % 2 == 0 or any(v <= m for v in lb): continue
            val = m + kmax + kap[x][yy] - p1
            cr = val if cr is None else min(cr, val)
    z4 = set()
    for Z in itertools.combinations(IDX, 4):
        Wc = [w for w in IDX if w not in Z]; eZ = sum(c[a][b] for a, b in itertools.combinations(Z, 2)); ts = []
        for w in Wc:
            K = list(Z) + [w]
            ts.append(phi5(c, K) + sk5(c, K) - sum(c[w][z] for z in Z) - 2 * sum(c[w][u] for u in Wc if u != w))
        m = min(ts)
        if ts.count(m) % 2: z4.add(E - eZ + m - emin)
    return dict(emin=emin, W=W, C1=c1, Cr=cr, Z4=z4)
def first_cert(res):
    lim = res['W'] - 1
    if res['C1'] and min(res['C1']) <= lim: return 'C1'
    if res['Cr'] is not None and res['Cr'] <= lim: return 'Cr'
    if res['Z4'] and min(res['Z4']) <= lim: return 'Z4'
    return None
def fast_cert(c, par):
    """same verdict as first_cert(analyze(c, par)), evaluated lazily"""
    deg = [sum(c[a][b] for b in IDX if b != a) for a in IDX]
    E = sum(c[a][b] for a, b in itertools.combinations(IDX, 2))
    kap = [[deg[a] + deg[b] - c[a][b] if a != b else None for b in IDX] for a in IDX]
    kmax = max(kap[a][b] for a, b in itertools.combinations(IDX, 2)); lim = W_of(c) - 1
    for x, yy in itertools.combinations(IDX, 2):
        psi = [kap[x][z] + kap[yy][z] for z in IDX if z not in (x, yy)]; M = max(psi)
        if psi.count(M) % 2 and kmax + kap[x][yy] - M <= lim: return 'C1'
    for x, yy in itertools.combinations(IDX, 2):
        for z1 in IDX:
            if z1 in (x, yy): continue
            ex, lb = [], []; p1 = kap[x][z1] + kap[yy][z1]
            for z in IDX:
                if z in (x, yy, z1): continue
                bz = p1 - kap[x][z] - kap[yy][z] + c[x][yy] + c[z][z1]
                if (par[x] + par[yy] + par[z] + par[z1]) % 2 == 0: ex.append(bz - 1)
                else: lb.append(bz)
            if not ex: continue
            m = min(ex)
            if ex.count(m) % 2 == 0 or any(v <= m for v in lb): continue
            if m + kmax + kap[x][yy] - p1 <= lim: return 'Cr'
    emin = E - kmax
    for Z in itertools.combinations(IDX, 4):
        Wc = [w for w in IDX if w not in Z]; eZ = sum(c[a][b] for a, b in itertools.combinations(Z, 2)); ts = []
        for w in Wc:
            K = list(Z) + [w]
            ts.append(phi5(c, K) + sk5(c, K) - sum(c[w][z] for z in Z) - 2 * sum(c[w][u] for u in Wc if u != w))
        m = min(ts)
        if ts.count(m) % 2 and E - eZ + m - emin <= lim: return 'Z4'
    return None

# ---------------------------------------------------------------- detectors of the four leftover classes (tree data only)
def e_of(B): return sum(chord(u, v) for u, v in itertools.combinations(B, 2))
def thmA_O(J):
    """quads (a, b, P_a, P_b, singles) satisfying Theorem A shape O: P_a, P_b deepest pairs at depth b crossing at depth a >= 1,
    no chord deeper than b, three singles outside (depth <= a-1 from the quad), sub-case X excluded"""
    out = []; bmax = max(v2(u - w) for u, w in itertools.combinations(J, 2))
    for A in itertools.combinations(J, 4):
        for (x1, x2), (z1, z2) in (((A[0], A[1]), (A[2], A[3])), ((A[0], A[2]), (A[1], A[3])), ((A[0], A[3]), (A[1], A[2]))):
            if v2(x2 - x1) != bmax or v2(z2 - z1) != bmax: continue
            a = v2(z1 - x1)
            if not (1 <= a < bmax) or any(v2(x - z) != a for x in (x1, x2) for z in (z1, z2)): continue
            sing = [s for s in J if s not in A]
            if not all(v2(s - x1) <= a - 1 for s in sing): continue
            if len(set(v2(s - x1) for s in sing)) == 1 and any(
                    v2(u - w) == bmax and v2([s for s in sing if s not in (u, w)][0] - u) >= a for u, w in itertools.combinations(sing, 2)):
                continue                                              # sub-case X
            out.append((a, bmax, (x1, x2), (z1, z2), sing))
    return out
def is_X2(J):
    """((r a P1) d0 (P2 a P3)): three deepest pairs at depth b; P2, P3 cross at a; the single r meets P1 at depth a; d0 < a"""
    b = max(v2(u - w) for u, w in itertools.combinations(J, 2))
    P_ = [(u, w) for u, w in itertools.combinations(J, 2) if v2(u - w) == b]
    if len(P_) != 3: return False
    for P1 in P_:
        Q2, Q3 = [p for p in P_ if p != P1]
        a = v2(Q2[0] - Q3[0]); r = [s for s in J if all(s not in p for p in P_)][0]
        if any(v2(x - z) != a for x in Q2 for z in Q3) or v2(r - P1[0]) != a or v2(r - P1[1]) != a: continue
        d0s = {v2(s - q) for s in (r,) + P1 for q in Q2 + Q3}
        if len(d0s) == 1 and d0s.pop() < a: return True
    return False
def residue_family(J):
    b = max(v2(u - w) for u, w in itertools.combinations(J, 2))
    P_ = [(u, w) for u, w in itertools.combinations(J, 2) if v2(u - w) == b]
    if len(P_) != 1: return None
    p, pp = P_[0]; rest = [j for j in J if j not in (p, pp)]
    for r in rest:
        Q = [j for j in rest if j != r]
        prs = [(u, w) for u, w in itertools.combinations(Q, 2) if v2(u - w) == b - 1]
        if len(prs) != 2 or set(prs[0]) & set(prs[1]): continue
        if any(v2(u - w) != b - 2 for u in prs[0] for w in prs[1]): continue
        dPQ = {v2(x - q) for x in (p, pp) for q in Q}; drQ = {v2(r - q) for q in Q}; drP = {v2(r - x) for x in (p, pp)}
        if len(dPQ) != 1 or len(drQ) != 1 or len(drP) != 1: continue
        dPQ, drQ, drP = dPQ.pop(), drQ.pop(), drP.pop()
        if drQ == drP and dPQ == b - 4 and drQ < dPQ: return 'R1'
        if dPQ == drP and drQ == b - 3 and dPQ < drQ: return 'R2'
    return None
def leftover_class(J):
    if thmA_O(J): return 'O'
    if is_X2(J): return 'X2'
    return residue_family(J) or 'OTHER'

# ---------------------------------------------------------------- lb_X4: termwise lower bound of the closed form (G), base point p
def lb_X4(J, Pa, Pb):
    p, pp = Pa; q, qq = Pb
    R3 = [w for w in J if w not in (p, pp, q, qq)]
    ch, ck, cC, cCk = chord(p, pp), chord(q, qq), chord(p, q), chord(p, qq)
    if ch != ck: lbE = min(ch, ck)
    elif v2(p - q) < v2(p - pp): lbE = ch + cC
    else: lbE = ch + 1
    ds = [chord(s, p) for s in R3]
    lb1 = min(ds); lb2 = min(ds[i] + ds[k] for i, k in itertools.combinations(range(3), 2)); e3 = sum(ds)
    VR3 = e_of(R3)
    lFa = min(2 * ch, ch + lb1, lb2)
    lFb = min(2 * cC, cC + ck, 2 * ck, ck + lb1, lb2)
    t1 = cC + cCk + VR3; t2 = cC + cCk + ck + lFa; t3 = cC + cCk + lb1 + ch + min(ch, lb1)
    t4 = lbE + lFa + lFb; t5 = lbE + e3 + min(lbE, lb1)
    return VR3 + ch + ck + min(t1, t2, t3, t4, t5)

# ---------------------------------------------------------------- forced valuations (lemma L4) on the trie of a zero-free-bit class set
def make_fval(J):
    """J must have all free bits zero (every class = sum of its split bits).  Free terms: shared bits below the root, the orientation
    bit of every node (+1 on one child, -1 on the other), shared bits along every edge, the first private bit of every leaf."""
    n = len(J); terms = []; base = [0] * n
    def rec(idx, pos):
        if len(idx) == 1:
            v = [0] * n; v[idx[0]] = 1; terms.append((pos, v)); return
        d = pos
        while len(set((J[i] >> d) & 1 for i in idx)) == 1:
            assert all(not (J[i] >> d) & 1 for i in idx), 'free bits must be zero'
            d += 1
        if d > pos:
            v = [0] * n
            for i in idx: v[i] = 1
            terms.append((pos, v))
        A = [i for i in idx if not (J[i] >> d) & 1]; B = [i for i in idx if (J[i] >> d) & 1]
        v = [0] * n
        for i in A: v[i] = 1
        for i in B: v[i] = -1; base[i] += 1 << d
        terms.append((d, v)); rec(A, d + 1); rec(B, d + 1)
    rec(list(range(n)), 0)
    assert base == list(J)
    pos_ = {j: i for i, j in enumerate(J)}
    def fval(coeffs, const=0):
        cv = [0] * n
        for j, a in coeffs.items(): cv[pos_[j]] += a
        K = sum(a * b for a, b in zip(cv, J)) + const
        dfree = 10 ** 6
        for d, v in terms:
            C = sum(a * b for a, b in zip(cv, v))
            if C: dfree = min(dfree, d + v2(C))
        if K != 0 and v2(K) < dfree: return v2(K), True
        return dfree, False
    return fval
def sig(fv, *chs):
    """v2 of sum_i s_i (u_i + w_i) for signed chords [(s, (u, w)), ...] via forced valuations"""
    co = {}
    for s, (u, w) in chs:
        for j in (u, w): co[j] = co.get(j, 0) + s
    return fv({j: a for j, a in co.items() if a})
def pair_order(fv, ch1, ch2):
    v, ex = sig(fv, (1, ch1), (-1, ch2)); return (1 << v) - 1, ex
def para_order(fv, A, Bc, Cc):
    """exact parallelogram block sigma_A + sigma_D = sigma_B + sigma_C: order 2^v2(sB - sA) + 2^v2(sC - sA) + 2^v2(sB + sC + 1) - 2"""
    v1, e1 = sig(fv, (1, Bc), (-1, A)); v2_, e2 = sig(fv, (1, Cc), (-1, A))
    co = {}
    for (u, w) in (Bc, Cc):
        for j in (u, w): co[j] = co.get(j, 0) + 1
    v3, e3 = fv(co, 1)
    return (1 << v1) + (1 << v2_) + (1 << v3) - 2, e1 and e2 and e3

def w_code(A):
    i = 0
    while True:
        if sum(1 for j in A if (i & j) == i) % 2: return i
        i += 1

# ===================================================================== (b) engine checks on deep fillings with orientation flips
def sec_b():
    rnd = random.Random(2026); st = collections.Counter()
    for it in range(N7):
        M = (6, 7, 8, 9)[it % 4]
        J = fill(trie_of(rand_conf(rnd, M)), rnd)
        assert len(set(J)) == 7
        c = cmat(J); res = analyze(c, [j & 1 for j in J])
        ok('(b) W tree formula = max code order over 2- and 4-sums',
           res['W'] == max(w_code(A) for k in (2, 4) for A in itertools.combinations(J, k)))
        setP(2 * (res['emin'] + res['W']) + 16)
        o = tord(ssum(J))
        ok('(b) law ord S <= e_min + W - 1', o is not None and o - res['emin'] <= res['W'] - 1)
        sk = o - res['emin']; st['law'] += 1
        if res['C1']: st['C1'] += 1; ok('(b) C1 exact', res['C1'] == {sk})
        if res['Z4']: st['Z4'] += 1; ok('(b) Z4 exact', res['Z4'] == {sk})
        if res['Cr'] is not None: st['Cr'] += 1; ok('(b) C*r upper bound', sk <= res['Cr'])
    print('  (b) seven-point fillings:', dict(st))
    ok('(b) counts', dict(st) == B_COUNTS)
    n5 = 0
    for it in range(N5):
        if it % 2 == 0:
            K = fill(trie_of(rand_conf(rnd, (5, 6, 7, 8, 9)[it % 5], N=5)), rnd)
        else:   # planted complete quad (pairs at b, crossing a, possibly non-parallelogram) plus a single at depth s
            while True:
                b = rnd.randrange(2, 9); a = rnd.randrange(0, b); p = rnd.randrange(0, 1 << 9)
                e = (1 << b) * (2 * rnd.randrange(0, 8) + 1); eps = (1 << a) * (2 * rnd.randrange(0, 8) + 1)
                f = (1 << (b + 1)) * rnd.randrange(0, 4)
                Q = [p, p + e, p + eps, p + eps + e + f]
                s = rnd.choice([a - 1, a - 1, a - 2, a + 1, rnd.randrange(0, b)])
                if s < 0 or s == a: continue
                K = sorted(set(Q + [rnd.choice(Q) + (1 << s) * (2 * rnd.randrange(0, 64) + 1)]))
                if len(K) == 5: break
        c = cmat(K); ph = phi5(c, range(5)); pred = sk5(c, list(range(5)))
        W5 = W_of(c, 5)
        setP(2 * (ph + W5) + 16)
        o = tord(ssum(K, size=3))
        ok('(b) 5-point law: ord sigma_3 = phi + sk5 (exact)', o == ph + pred)
        ok('(b) 5-point law: sk5 <= W - 1', pred <= W5 - 1)
        n5 += 1
    print('  (b) five-point sets:', n5)

# ===================================================================== (c) exhaustive tries, depths < 10
def sec_c():
    st = {10: collections.Counter(), 14: collections.Counter()}; left = {10: collections.Counter(), 14: collections.Counter()}
    n = {10: 0, 14: 0}
    for t in shapes(7, 0, 14):
        J = realize(t); v = fast_cert(cmat(J), [j & 1 for j in J]); lc = leftover_class(sorted(J)) if v is None else None
        for K in (10, 14):
            if max(depths(t)) < K:
                n[K] += 1; st[K][v] += 1
                if v is None: left[K][lc] += 1
    for K in (10, 14): print(f'  (c) depths < {K}:', n[K], dict(st[K]), 'leftover', dict(left[K]))
    ok('(c) 37,374 tries with depths < 10 and 361,725 with depths < 14', n == {10: 37374, 14: 361725})
    ok('(c) first certificates, depths < 10', st[10] == {'C1': 32039, 'Cr': 4284, 'Z4': 713, None: 338})
    ok('(c) leftover, depths < 10 = O + X2 + R1 + R2', left[10] == {'O': 182, 'X2': 120, 'R1': 15, 'R2': 21})
    ok('(c) first certificates, depths < 14', st[14] == {'C1': 328658, 'Cr': 28226, 'Z4': 3442, None: 1399})
    ok('(c) leftover, depths < 14 = O + X2 + R1 + R2', left[14] == {'O': 935, 'X2': 364, 'R1': 45, 'R2': 55})
    m = 0
    for t in shapes(7, 0, 8):
        J = realize(t); res = analyze(cmat(J), [j & 1 for j in J]); m += 1
        ex = res['C1'] | res['Z4']
        ok('(c) exact certificates agree', len(ex) <= 1)
        if ex:
            ok('(c) exact value <= W - 1', min(ex) <= res['W'] - 1)
            if res['Cr'] is not None: ok('(c) C*r bound >= exact value', res['Cr'] >= min(ex))
        ok('(c) fast verdict = full verdict', fast_cert(cmat(J), [j & 1 for j in J]) == first_cert(res))
    ok('(c) 7,756 tries with depths < 8', m == 7756)

# ===================================================================== (d) stabilisation audit
PACKED = [t for t in shapes(7, 0, 6) if depths(t) == set(range(len(depths(t))))]
class Acc:
    def __init__(self, k): self.k = k; self.worst = 0
    def add(self, D):
        D = np.asarray(D, dtype=np.int64)
        if len(D) == 0: return
        k = self.k; A = np.abs(D)
        for i in range(k + 1):
            high = np.any(D[:, i:k] != 0, axis=1)
            if high.any(): self.worst = max(self.worst, int((A[:, :i].sum(axis=1) + A[:, k])[high].max()))
def audit_pattern(t, regime):
    """low masses of every C1 / C*r / Z4 / target comparison; regime 0: root depth 0 (parities of the root split); 1: all even"""
    J = realize(t); n = 7; k = len(depths(t))
    par = [j & 1 for j in J] if regime == 0 else [0] * 7
    def unit(r): v = np.zeros(k + 1, dtype=np.int64); v[r] = 1; return v
    def const(c_): v = np.zeros(k + 1, dtype=np.int64); v[k] = c_; return v
    rk = [[v2(J[a] - J[b]) if a != b else None for b in range(n)] for a in range(n)]
    ch = [[unit(rk[a][b]) if a != b else None for b in range(n)] for a in range(n)]
    deg = [sum(ch[a][b] for b in range(n) if b != a) for a in range(n)]
    E = sum(ch[a][b] for a, b in itertools.combinations(range(n), 2))
    kap = {(a, b): deg[a] + deg[b] - ch[a][b] for a in range(n) for b in range(n) if a != b}
    comms = [sum(ch[a][b] for a, b in itertools.combinations(B, 2)) for B in itertools.combinations(range(n), 5)]
    bm = max(rk[a][b] for a, b in itertools.combinations(range(n), 2))
    Pd = [(a, b) for a, b in itertools.combinations(range(n), 2) if rk[a][b] == bm]
    W = unit(bm) if len(Pd) == 1 else unit(bm) + unit(max(rk[p[0]][q[0]] for p, q in itertools.combinations(Pd, 2)))
    T = np.array([B + W - const(1) for B in comms]); acc = Acc(k)
    def pairs(V):
        V = np.array(V)
        if len(V) > 1:
            I, Jx = np.triu_indices(len(V), 1); acc.add(V[I] - V[Jx])
    def vs_target(V):
        V = np.array(V); acc.add((V[:, None, :] - T[None, :, :]).reshape(-1, k + 1))
    pairs(comms)
    for x, yy in itertools.combinations(range(n), 2):
        Z = [z for z in range(n) if z not in (x, yy)]
        psi = {z: kap[(x, z)] + kap[(yy, z)] for z in Z}
        pairs([psi[z] for z in Z]); vs_target([E + kap[(x, yy)] - psi[z] for z in Z])
        for z1 in Z:
            ent = []
            for z in Z:
                if z == z1: continue
                bz = psi[z1] - psi[z] + ch[x][yy] + ch[z][z1]
                ent.append(bz - const(1) if (par[x] + par[yy] + par[z] + par[z1]) % 2 == 0 else bz)
            pairs(ent); vs_target([e + E + kap[(x, yy)] - psi[z1] for e in ent])
    for Zs in itertools.combinations(range(n), 4):
        rest = [w for w in range(n) if w not in Zs]
        eZ = sum(ch[a][b] for a, b in itertools.combinations(Zs, 2)); vals = []
        for w in rest:
            K = list(Zs) + [w]
            e3 = [sum(ch[a][b] for a, b in itertools.combinations(Tr, 2)) for Tr in itertools.combinations(K, 3)]
            pairs(e3)
            bk = max(rk[a][b] for a, b in itertools.combinations(K, 2))
            PP = [(a, b) for a, b in itertools.combinations(K, 2) if rk[a][b] == bk]
            if len(PP) == 1:
                R = [j for j in K if j not in PP[0]]; cands = [sum(ch[a][b] for a, b in itertools.combinations(R, 2))]
            else:
                (p, pp), (q, qq) = PP; a = rk[p][q]
                r = [j for j in K if j not in (p, pp, q, qq)][0]; s = max(rk[r][z] for z in (p, pp, q, qq)); cands = []
                for ph in e3:
                    if s > a: cands.append(ph + unit(bk) - unit(s))
                    else:
                        cands.append(ph + unit(bk))
                        if s == a - 1: cands.append(ph + unit(a) + unit(bk) - const(1))
            dR = sum(ch[w][u] for u in rest if u != w); dZ = sum(ch[w][z] for z in Zs)
            vals += [c5 - dZ - 2 * dR for c5 in cands]
        pairs(vals); vs_target([E - eZ + v for v in vals])
    return acc.worst
def audit_thmA_pattern(t):
    """low masses of Theorem A's (E), (R) inequalities, shape O (every hypothesis is an order relation)"""
    J = realize(t); n = 7; k = len(depths(t))
    def unit(r): v = np.zeros(k + 1, dtype=np.int64); v[r] = 1; return v
    def const(c_): v = np.zeros(k + 1, dtype=np.int64); v[k] = c_; return v
    rk = lambda a, b: v2(J[a] - J[b])
    ch = lambda a, b: unit(rk(a, b))
    def e(B): return sum((ch(a, b) for a, b in itertools.combinations(B, 2)), const(0))
    acc = Acc(k); found = 0
    bm = max(rk(a, b) for a, b in itertools.combinations(range(n), 2))
    for A in itertools.combinations(range(n), 4):
        for (x1, x2), (z1, z2) in (((A[0], A[1]), (A[2], A[3])), ((A[0], A[2]), (A[1], A[3])), ((A[0], A[3]), (A[1], A[2]))):
            if rk(x1, x2) != bm or rk(z1, z2) != bm: continue
            a = rk(z1, x1)
            if not a < bm or any(rk(x, z) != a for x in (x1, x2) for z in (z1, z2)): continue
            sing = [s for s in range(n) if s not in A]
            if not all(rk(s, x1) < a for s in sing): continue
            if len(set(rk(s, x1) for s in sing)) == 1 and any(
                    rk(u, w) == bm and rk([s for s in sing if s not in (u, w)][0], u) >= a for u, w in itertools.combinations(sing, 2)):
                continue
            found += 1
            Va = e(sing + [x1, x2]); cross = e(sing + [x1, z1])
            acc.add([cross - e(B) for B in itertools.combinations(range(n), 5)])
            acc.add([Va - cross - unit(bm) + unit(a)])
            tgt = Va + 2 * unit(a)
            acc.add([e(list(A) + [s]) - tgt for s in sing])
            p, pp, q, qq = x1, x2, z1, z2
            chv, ckv, cC, cCk = ch(p, pp), ch(q, qq), ch(p, q), ch(p, qq)
            lbE = [chv + cC]; ds = [ch(s, p) for s in sing]
            lb2 = [ds[i] + ds[j] for i, j in itertools.combinations(range(3), 2)]; e3 = sum(ds, const(0)); VR3 = e(sing)
            lFa = [2 * chv] + [chv + l for l in ds] + lb2
            lFb = [2 * cC, cC + ckv, 2 * ckv] + [ckv + l for l in ds] + lb2
            Ts = [cC + cCk + VR3] + [cC + cCk + ckv + f for f in lFa] + [cC + cCk + l + chv + m for l in ds for m in [chv] + ds]
            Ts += [E_ + fa + fb for E_ in lbE for fa in lFa for fb in lFb] + [E_ + e3 + m for E_ in lbE for m in lbE + ds]
            acc.add([VR3 + chv + ckv + tt - tgt for tt in Ts])
    return acc.worst, found
def sec_d():
    worst = {}
    for regime in (0, 1):
        worst[regime] = max(audit_pattern(t, regime) for t in PACKED)
    print('  (d) packed order types', len(PACKED), 'largest low mass by parity case', worst)
    ok('(d) 163 packed order types', len(PACKED) == 163)
    ok('(d) largest low mass 20 in both parity cases, so G = 5', worst == {0: 20, 1: 20} and (1 << 5) > 20 >= (1 << 4))
    wA = 0; nq = 0; pats = []
    for t in PACKED:
        w_, f_ = audit_thmA_pattern(t); wA = max(wA, w_); nq += f_
        if f_: pats.append(t)
    print('  (d) Theorem A shape O: patterns', len(pats), 'quads', nq, 'largest low mass', wA)
    ok('(d) Theorem A (E), (R): largest low mass 12, so G_A = 4', wA == 12 and nq == 17 and len(pats) == N_PATS_A)
    return pats

# ===================================================================== (e) the four leftover classes
class GF2Poly:
    """polynomials over GF(2) in a fixed number of variables: a set of exponent tuples"""
    def __init__(self, terms, nv): self.t = set(terms); self.nv = nv
    @staticmethod
    def var(i, nv): e = [0] * nv; e[i] = 1; return GF2Poly([tuple(e)], nv)
    @staticmethod
    def const(c_, nv): return GF2Poly([tuple([0] * nv)] if c_ % 2 else [], nv)
    def __add__(s, o): return GF2Poly(s.t ^ o.t, s.nv)
    def __mul__(s, o):
        out = collections.Counter()
        for a in s.t:
            for b in o.t: out[tuple(x + z for x, z in zip(a, b))] ^= 1
        return GF2Poly([m for m, v in out.items() if v], s.nv)
def gvand(pts):
    r = GF2Poly.const(1, pts[0].nv)
    for a, b in itertools.combinations(pts, 2): r = r * (a + b)
    return r
def sec_e1():
    # (N): S = V_a + V_b + X4 + sum_s V(Q+s) for 7 indeterminates
    nv = 7; Y = [GF2Poly.var(i, nv) for i in range(7)]
    S = GF2Poly.const(0, nv)
    for B in itertools.combinations(range(7), 5): S = S + gvand([Y[i] for i in B])
    Pa, Pb, R = (0, 1), (2, 3), (4, 5, 6)
    rhs = gvand([Y[i] for i in R + Pa]) + gvand([Y[i] for i in R + Pb])
    for x_ in Pa:
        for z in Pb: rhs = rhs + gvand([Y[i] for i in R] + [Y[x_], Y[z]])
    for s in R: rhs = rhs + gvand([Y[i] for i in Pa + Pb] + [Y[s]])
    ok('(e) (N) nine-committee identity over GF(2) (symbolic)', not (S + rhs).t)
    # (G): X4 = V(R3) h k Gamma with y_p = 0, y_p' = h, y_q = C, y_q' = C + k, singles s1, s2, s3
    nv = 6; h, C, k, s1, s2, s3 = [GF2Poly.var(i, nv) for i in range(6)]; zero = GF2Poly.const(0, nv)
    R3 = [s1, s2, s3]
    X4 = zero
    for x_ in (zero, h):
        for z in (C, C + k): X4 = X4 + gvand(R3 + [x_, z])
    e1 = s1 + s2 + s3; e2 = s1 * s2 + s1 * s3 + s2 * s3; e3 = s1 * s2 * s3; Eq = h + k
    F0h = h * h + e1 * h + e2; FCk = C * C + C * k + k * k + e1 * k + e2; VR3 = gvand(R3)
    Gam = C * (C + k) * (VR3 + k * F0h + e1 * h * (h + e1)) + Eq * (F0h * FCk + e3 * (Eq + e1))
    ok('(e) (G) X4 = V(R3) h k Gamma over GF(2) (symbolic)', not (X4 + VR3 * h * k * Gam).t)

def lb_Qpair(Q, s, s2):
    css = chord(s, s2); best = None
    for k in range(1, 5):
        mn = min(sum(chord(s, x_) for x_ in A) for A in itertools.combinations(Q, 4 - k)) if 4 - k > 0 else 0
        best = (k - 1) * css + mn if best is None else min(best, (k - 1) * css + mn)
    return e_of(Q) + css + best

def odd_half_ratio_order(num, den):
    """T-order of theta(num/den) for num, den power series with equal pi-orders (so num/den is a unit series)"""
    r = ratio(num, den); o = ordp(theta(r))
    return None if o is None else o // 2
def even_half_order(f):
    o = ordp(f ^ theta(f)); return None if o is None else o // 2

def sec_e2(pats):
    # Theorem A shape O: (E), (R) on every shape-O instance of C_4
    G = 4; n_inst = 0
    for t in pats:
        k = len(depths(t))
        for d0 in range(0, G + 1):
            for gv in itertools.product(range(1, G + 1), repeat=k - 1):
                vals = [d0] + [d0 + s for s in itertools.accumulate(gv)]
                J = sorted(realize(remap(t, dict(enumerate(vals)))))
                qs = thmA_O(J)
                ok('(e) every realisation of a shape-O order type in C_4 has a shape-O quad', bool(qs))
                em = emin_of(cmat(J))
                for a, b, Pa, Pb, sing in qs:
                    Va = e_of(sing + list(Pa))
                    cross = [e_of(sing + [x_, z]) for x_ in Pa for z in Pb]
                    ok('(e) Theorem A (E): cross committees cheapest, e(V_a) = e(V_b) = e_min + 2^b - 2^a',
                       min(cross) == em == max(cross) and Va == e_of(sing + list(Pb)) == em + (1 << b) - (1 << a))
                    ok('(e) Theorem A (R): e(Q+s) and lb_X4 at least e(V_a) + 2^(a+1)',
                       all(e_of(list(Pa) + list(Pb) + [s]) - Va >= (1 << (a + 1)) for s in sing) and lb_X4(J, Pa, Pb) - Va >= (1 << (a + 1)))
                    n_inst += 1
    print('  (e) Theorem A shape O instances in C_4:', n_inst)
    ok('(e) 14,080 shape-O instances in C_4', n_inst == 14080)
    # (D) on fillings of shape-O tries with depths < 8, with flips
    rnd = random.Random(7); nD = 0
    cands = [t for t in shapes(7, 0, 8) if thmA_O(sorted(realize(t)))]
    for t in rnd.sample(cands, 24):
        J = sorted(fill(t, rnd, extra=3)); a, b, Pa, Pb, sing = thmA_O(J)[0]
        em = emin_of(cmat(J)); setP(2 * (em + (1 << b) + (1 << a)) + 16)
        Va = vand([y(j) for j in sing + list(Pa)]); Vb = vand([y(j) for j in sing + list(Pb)])
        ok('(e) Theorem A (D): theta log(V_b/V_a) has order exactly 2^(a+1) - 1', odd_half_ratio_order(Vb, Va) == (1 << (a + 1)) - 1)
        o = tord(ssum(J))
        ok('(e) Theorem A: ord S <= e_min + 2^a + 2^b - 1', o <= em + (1 << a) + (1 << b) - 1)
        nD += 1
    ok('(e) (D) fillings', nD == 24)

def X2conf(d0, a, b):
    base = 1 << d0
    return sorted([1 << a, 0, 1 << b, base, base + (1 << b), base + (1 << a), base + (1 << a) + (1 << b)])
def sec_e3():
    # X2 closed forms, all 0 <= d0 < a < b <= 20
    n = 0
    for b in range(2, 21):
        for a in range(1, b):
            for d0 in range(0, a):
                J = X2conf(d0, a, b); base = 1 << d0
                ok('(e) X2 detector', is_X2(J))
                P1, P2, P3, r = (0, 1 << b), (base, base + (1 << b)), (base + (1 << a), base + (1 << a) + (1 << b)), 1 << a
                R3 = [P1[0], P1[1], r]; em = emin_of(cmat(J)); Va = e_of(R3 + list(P2))
                ok('(e) X2 e_min = 2^b + 3 2^a + 6 2^d0', em == (1 << b) + 3 * (1 << a) + 6 * base)
                ok('(e) X2 e(V_a) - e_min = 2^b - 2^a and e(V_b) = e(V_a)', Va - em == (1 << b) - (1 << a) and e_of(R3 + list(P3)) == Va)
                ok('(e) X2 e(Q+s) - e(V_a) = 2^(a+1) - 2^(d0+1)',
                   all(e_of(list(P2) + list(P3) + [s]) - Va == (1 << (a + 1)) - 2 * base for s in R3))
                ok('(e) X2 lb_X4 - e(V_a) = 2^(b+1) + 2^a - 2^(d0+1)', lb_X4(J, P2, P3) - Va == (1 << (b + 1)) + (1 << a) - 2 * base)
                ok('(e) X2 W = 2^a + 2^b', W_of(cmat(J)) == (1 << a) + (1 << b))
                n += 1
    ok('(e) X2 parameter sets with b <= 20', n == 1330)
    # engine, b <= 6, canonical and flipped fillings: skeleton = 2^b; face law and residue checks on the same configurations
    rnd = random.Random(11); m = 0; nf = 0
    for b in range(2, 7):
        for a in range(1, b):
            for d0 in range(0, a):
                J0 = X2conf(d0, a, b)
                for J in (J0, sorted(fill(trie_of(J0), rnd, extra=2))):
                    c = cmat(J); em = emin_of(c); W = W_of(c)
                    setP(2 * (em + W) + 16)
                    ok('(e) X2 engine: skeleton = 2^b <= W - 1', tord(ssum(J)) - em == (1 << b))
                    m += 1
                    if face_law_check(J): nf += 1
    ok('(e) X2 engine fillings', m == 70)
    print('  (e) X2: closed forms', n, 'engine fillings', m, 'face-law congruences', nf)
def face_law_check(J):
    """for a complete quad (pairs at b, crossing a >= 1) whose three other points lie outside (depth <= a-1):
       Even(1 + V_b/V_a) = Even(E/h) + sum_s (C/sigma_s)^2  mod T^(2^(a+1))   (face law, char 2 so (eta + sum zeta)^2 = eta^2 + sum zeta^2)"""
    bm = max(v2(u - w) for u, w in itertools.combinations(J, 2))
    for A in itertools.combinations(J, 4):
        for (p, pp), (q, qq) in (((A[0], A[1]), (A[2], A[3])), ((A[0], A[2]), (A[1], A[3])), ((A[0], A[3]), (A[1], A[2]))):
            if v2(pp - p) != bm or v2(qq - q) != bm: continue
            a = v2(q - p)
            if not 1 <= a < bm or any(v2(x_ - z) != a for x_ in (p, pp) for z in (q, qq)): continue
            sing = [s for s in J if s not in A]
            if not all(v2(s - p) <= a - 1 for s in sing): continue
            Va = vand([y(j) for j in sing + [p, pp]]); Vb = vand([y(j) for j in sing + [q, qq]])
            F = 1 ^ ratio(Vb, Va); lhs = F ^ theta(F)
            E = y(p) ^ y(pp) ^ y(q) ^ y(qq); h = y(p) ^ y(pp); Cc = y(q) ^ y(p)
            g = ratio(E, h); rhs = g ^ theta(g)
            for s in sing:
                z = ratio(Cc, y(s) ^ y(p)); rhs ^= mul(z, z)
            d = lhs ^ rhs
            ok('(e) face law congruence mod T^(2^(a+1))', d == 0 or ordp(d) >= 2 * (1 << (a + 1)))
            return True
    return False
def sec_e4():
    # midpoint residue lemma on random complete quads (including non-parallelogram ones) with a single at depth a-1
    rnd = random.Random(5); setP(12000); n = 0
    for _ in range(150):
        b = rnd.randrange(2, 9); a = rnd.randrange(1, b); p = rnd.randrange(0, 512)
        e1 = (1 << a) * (2 * rnd.randrange(0, 16) + 1); e2 = (1 << b) * (2 * rnd.randrange(0, 4) + 1); f = (1 << (b + 1)) * rnd.randrange(0, 4)
        r = p + (1 << (a - 1)) * (2 * rnd.randrange(0, 64) + 1)
        E = y(p) ^ y(p + e2) ^ y(p + e1) ^ y(p + e1 + e2 + f); h = y(p) ^ y(p + e2); Cc = y(p + e1) ^ y(p); sg = y(r) ^ y(p)
        g = ratio(E, h); z = ratio(Cc, sg); d = g ^ theta(g) ^ mul(z, z)
        ok('(e) midpoint residue: Even(E/h) + (C/sigma)^2 = 0 mod T^(2^(a+1))', d == 0 or ordp(d) >= 2 * (1 << (a + 1)))
        n += 1
    ok('(e) midpoint residue cases', n == 150)

def R1conf(d0, g):
    d1 = d0 + g; b = d1 + 4; base = 1 << d0; x_ = base + (1 << d1)
    lab = dict(r=0, p=base, pp=base + (1 << b), q=x_, qb=x_ + (1 << (b - 1)), t=x_ + (1 << (b - 2)), tb=x_ + (1 << (b - 2)) + (1 << (b - 1)))
    return lab, b
def R2conf(d0, g):
    d1 = d0 + g; b = d1 + 3; base = 1 << d0
    lab = dict(p=0, pp=1 << b, r=base + (1 << d1), q=base, qb=base + (1 << (b - 1)), t=base + (1 << (b - 2)), tb=base + (1 << (b - 2)) + (1 << (b - 1)))
    return lab, b
def chords_of(B): return {tuple(sorted(pq)) for pq in itertools.combinations(B, 2)}
def kappa_info(J):
    c = cmat(J); deg = [sum(c[a][b] for b in IDX if b != a) for a in IDX]
    kap = {(J[a], J[b]): deg[a] + deg[b] - c[a][b] for a, b in itertools.combinations(IDX, 2)}
    km = max(kap.values()); return km, {pq for pq, v in kap.items() if v == km}
def zblock(fv, z, q, qb, t, tb):
    """near-parallelogram block {(z,q),(z,qb) | (z,t),(z,tb)}: exact parallelogram (z,q),(z,qb),(z,t) plus a correction pair"""
    o, ex = para_order(fv, (z, q), (z, qb), (z, t))
    vd, _ = fv({q: 1, tb: 1, qb: -1, t: -1})
    return o, ex, (1 << vd) - 1
def sec_e5():
    nR1 = nR2 = 0
    for d0 in range(0, 17):
        for g in range(1, 17):
            # ---------------- R1
            L, b = R1conf(d0, g); J = sorted(L.values()); D, A, B = 1 << d0, 1 << (d0 + g), 1 << b
            r, p, pp, q, qb, t, tb = (L[k] for k in ('r', 'p', 'pp', 'q', 'qb', 't', 'tb'))
            ok('(e) R1 detector', residue_family(J) == 'R1' and W_of(cmat(J)) == B)
            em = emin_of(cmat(J)); km, kset = kappa_info(J)
            ok('(e) R1.3 kappa_max on P x Q\' only, e_min = 4D + B + 3A',
               km == 2 * D + 2 * B + 5 * A and kset == {tuple(sorted((u, w))) for u in (p, pp) for w in (q, qb, t, tb)} and em == 4 * D + B + 3 * A)
            Va = e_of([r, t, tb, p, pp])
            ok('(e) R1.6 energies', Va == em + B // 2 + A and e_of([r, t, tb, q, qb]) == Va + B // 4 and e_of([p, pp, q, qb, r]) == Va
               and e_of([p, pp, q, qb, t]) == e_of([p, pp, q, qb, tb]) == Va + B // 2 + 2 * A - 4 * D)
            fv = make_fval(J)
            ok('(e) R1.7 symmetric difference = 14 chords', len(chords_of([r, t, tb, p, pp]) ^ chords_of([r, t, tb, q, qb])) == 14)
            b1 = pair_order(fv, (p, pp), (q, qb)); b2 = pair_order(fv, (q, r), (qb, r)); b3 = pair_order(fv, (p, r), (pp, r))
            b4 = para_order(fv, (t, q), (t, qb), (tb, q)); b5 = para_order(fv, (t, p), (t, pp), (tb, p))
            ok('(e) R1.7 blocks of V_b/V_a', b1 == (2 * A - 1, True) and b2 == (B // 2 - 1, True) and b3 == (B - 1, True)
               and b4 == (B - 1, True) and b5[0] >= 3 * B // 2 - 1)
            blk = pair_order(fv, (q, qb), (t, tb)); zs = [zblock(fv, z, q, qb, t, tb) for z in (r, p, pp)]
            ok('(e) R1.8 V(Q+r)/V_a: pair B/2 - 1 exact, z-blocks >= 3B/4 - 1 (correction >= B - 1)',
               blk == (B // 2 - 1, True) and all(o == 3 * B // 4 - 1 and ex and cor >= B - 1 for o, ex, cor in zs))
            ok('(e) R1.10 lb_X4 = e(V_a) + 7B/8', lb_X4(J, (p, pp), (q, qb)) == Va + 7 * B // 8)
            vals = [B // 4 + 2 * A - 1, B // 2 - 1, B // 2 + 2 * A - 4 * D, 7 * B // 8]
            ok('(e) R1.11 unique odd-half minimum 3B/8 - 1, skeleton <= B - A - 1',
               vals[0] == 3 * B // 8 - 1 and min(vals[1:]) > vals[0] and Va + vals[0] - em == B - A - 1)
            nR1 += 1
            # ---------------- R2
            L, b = R2conf(d0, g); J = sorted(L.values()); D, A, B = 1 << d0, 1 << (d0 + g), 1 << b
            r, p, pp, q, qb, t, tb = (L[k] for k in ('r', 'p', 'pp', 'q', 'qb', 't', 'tb'))
            ok('(e) R2 detector', residue_family(J) == 'R2' and W_of(cmat(J)) == B)
            em = emin_of(cmat(J)); km, kset = kappa_info(J)
            ok('(e) R2.3 kappa_max on P x Q\' only, e_min = B + 4D + 3A',
               km == 2 * B + 6 * D + A and kset == {tuple(sorted((u, w))) for u in (p, pp) for w in (q, qb, t, tb)} and em == B + 4 * D + 3 * A)
            fv = make_fval(J)
            if g >= 2:
                Va = e_of([r, t, tb, p, pp])
                ok('(e) R2.6 energies', Va == em + B // 2 - A + 2 * D and e_of([r, t, tb, q, qb]) == Va + B // 2 + 2 * A - 6 * D
                   and e_of([p, pp, q, qb, r]) == Va and e_of([p, pp, q, qb, t]) == e_of([p, pp, q, qb, tb]) == Va + B // 4)
                blk = pair_order(fv, (q, qb), (t, tb)); zs = [zblock(fv, z, q, qb, t, tb) for z in (r, p, pp)]
                ok('(e) R2.7 V(Q+r)/V_a odd half exactly B/2 - 1',
                   blk == (B // 2 - 1, True) and all(o == 3 * B // 4 - 1 and ex and cor >= B - 1 for o, ex, cor in zs))
                for tt, ttb in ((t, tb), (tb, t)):
                    prs = [((p, r), (pp, r)), ((p, ttb), (pp, ttb)), ((p, q), (pp, q)), ((p, qb), (pp, qb)),
                           ((r, tt), (r, ttb)), ((q, tt), (qb, tt)), ((q, qb), (tt, ttb))]
                    ok('(e) R2.9 the 14 chords of V(Q+t)/V_a pair up',
                       {tuple(sorted(c_)) for c_ in itertools.chain(*prs)} == chords_of([p, pp, q, qb, tt]) ^ chords_of([r, tt, ttb, p, pp]))
                    ok('(e) R2.9 blocks >= B/2 - 1', min(pair_order(fv, c1, c2)[0] for c1, c2 in prs) >= B // 2 - 1)
                ok('(e) R2.10 lb_X4 >= e(V_a) + B - 2D', lb_X4(J, (p, pp), (q, qb)) >= Va + B - 2 * D)
                ok('(e) R2.11 unique odd-half minimum B/2 - 1, skeleton <= B - 1 - A + 2D',
                   B // 2 + 2 * A - 6 * D > B // 2 - 1 and 3 * B // 4 - 1 > B // 2 - 1 and B - 2 * D > B // 2 - 1
                   and Va + B // 2 - 1 - em == B - 1 - A + 2 * D)
            else:
                Va = e_of([p, pp, r, q, qb])
                ok('(e) R2(g=1).6 energies', Va == e_of([p, pp, r, t, tb]) == em + B // 2 and e_of([q, qb, t, tb, r]) == Va + 3 * B // 8)
                a_ = b - 2
                ok('(e) R2(g=1).7 face-law hypotheses: r at depth a-1, p, pp at depth a-2 from Q\'',
                   all(v2(r - z) == a_ - 1 for z in (q, qb, t, tb)) and all(v2(s - z) == a_ - 2 for s in (p, pp) for z in (q, qb, t, tb)))
                ok('(e) R2(g=1).8 grouped pair >= e(V_a) + B + D', lb_Qpair([q, qb, t, tb], p, pp) >= Va + B + D)
                ok('(e) R2(g=1).9 lb_X4 >= e(V_a) + B', lb_X4(J, (q, qb), (t, tb)) >= Va + B)
                ok('(e) R2(g=1).10 skeleton <= B - 2D', Va + 3 * B // 8 - em == B - 2 * D)
            nR2 += 1
    ok('(e) R1, R2 parameter sets d0, g <= 16', nR1 == nR2 == 272)
    # engine: skeletons for b <= 10
    ne = 0
    for d0 in range(0, 8):
        for g in range(1, 8):
            for fam, cf, off in (('R1', R1conf, 4), ('R2', R2conf, 3)):
                b = d0 + g + off
                if b > 10: continue
                L, b = cf(d0, g); J = sorted(L.values()); c = cmat(J); em = emin_of(c); W = W_of(c); d1 = d0 + g
                setP(2 * (em + W) + 16); sk = tord(ssum(J)) - em
                if fam == 'R1': pred = (1 << b) - (1 << d1) - 1 if g == 1 else 7 * (1 << b) // 8
                else: pred = (1 << b) - 1 - (1 << d1) + (1 << (d0 + 1)) if g >= 2 else (1 << b) - (1 << (d0 + 1))
                ok('(e) R1/R2 engine skeleton closed form (b <= 10)', sk == pred and sk <= W - 1)
                if fam == 'R2' and g == 1:
                    Va = vand([y(j) for j in (L['p'], L['pp'], L['r'], L['q'], L['qb'])]); Vb = vand([y(j) for j in (L['p'], L['pp'], L['r'], L['t'], L['tb'])])
                    F = 1 ^ ratio(Vb, Va)
                    ok('(e) R2(g=1) face law: Even(1 + V_b/V_a) >= B/2', even_half_order(F) is None or even_half_order(F) >= (1 << b) // 2)
                ne += 1
    print('  (e) R1/R2: step checks', nR1 + nR2, 'engine configurations', ne)
    ok('(e) R1/R2 engine configurations', ne == 49)

# ===================================================================== (f) compressed set C_5
def C_G(G):
    for t in PACKED:
        k = len(depths(t))
        for d0 in range(0, G + 1):
            for gv in itertools.product(range(1, G + 1), repeat=k - 1):
                vals = [d0] + [d0 + s for s in itertools.accumulate(gv)]
                yield remap(t, dict(enumerate(vals)))
def sec_f():
    n = 0; st = collections.Counter(); left = collections.Counter()
    for t in C_G(5):
        J = realize(t); v = fast_cert(cmat(J), [j & 1 for j in J]); st[v] += 1; n += 1
        if v is None: left[leftover_class(sorted(J))] += 1
    print('  (f) C_5:', n, dict(st), 'leftover', dict(left))
    ok('(f) |C_5| = 1,450,650', n == 1450650)
    ok('(f) first certificates on C_5', st == {'C1': 1404630, 'Cr': 42380, 'Z4': 2560, None: 1080})
    ok('(f) leftover on C_5 = Theorem-A shape O + X2 + R1 + R2', left == {'O': 870, 'X2': 150, 'R1': 30, 'R2': 30})

# ===================================================================== (g) guard
def sec_g():
    src = open(__file__, encoding='utf-8').read().lower()
    bad = ['cl' + 'aude', 'op' + 'us', 'son' + 'net', 'hai' + 'ku', 'g' + 'pt', 'gem' + 'ini', 'lla' + 'ma']
    ok('(g) no model identifiers in this file', not any(w in src for w in bad))

if __name__ == "__main__":
    for name, f in (('a', sec_a), ('b', sec_b), ('c', sec_c)):
        t0 = time.time(); f(); print(f'  section ({name}) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); pats = sec_d(); print(f'  section (d) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); sec_e1(); sec_e2(pats); sec_e3(); sec_e4(); sec_e5(); print(f'  section (e) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); sec_f(); print(f'  section (f) {time.time() - t0:.0f} s', flush=True)
    sec_g()
    for k in sorted(PASS): print(f'{k:100s} {PASS[k]}')
    print('ALL ASSERTS PASSED', round(time.time() - T0), 's')
