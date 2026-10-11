"""o026qg -- the hand proof of the seven-point square-wave law (Theorem U) by square-root jets on the 2-adic trie,
characteristic-2 model; note KUMMER_TRACE_POINT_FORM_20261011.md, section 26; companion of o026qf_seven_point_law.py (the
computer-assisted proof, section 25).

Model.  x = 1 + pi over F_2[[pi]], T = x + 1/x (T-orders throughout), t = sqrt(T).  A configuration is a set J of 7 distinct
classes, y(j) = Box_(1+4j)(x), S(J) = s_4321(y) = sum of the 21 committee Vandermondes, c(u,v) = 2^v2(u-v),
E_x = sum_k c(x,k), kappa(x,y) = E_x + E_y - c(x,y), e_min = e(J) - kappa_max, skeleton = ord_T S - e_min, W = largest order of
a 2- or 4-sum.  A cherry u = {x,x'} is a pair of sibling leaves of the trie at depth s: kappa(u) = 2E_x - 2^s; kappa_c = max over
cherries.  lambda_j = 1/omega'(y_j), Lambda(R) = sum_{j in R} lambda_j, D_m = x^m + x^-m.

THEOREM U [P, by hand].  For every 7-set J of classes, skeleton(J) <= W(J) - 1.

Claims (each asserted below).  Engine elements a + t*b (a, b in F_2((T))) are stored as pairs, scaled by V(J); by Lemma B
sqrt(y_j) = y(parent j) + t*D_j/T.  Deep configurations: random trees and planted T1/T2/T3 shapes, M = 6..9, every one refilled
with a random orientation at each node (and random digits); precision chosen per configuration.
 (a) [T] Engine: Kronecker multiplication in 16-bit slots, guarded by P <= 60000, equals the schoolbook product; theta T = T;
     Lemma B: T y_j = T y(parent j)^2 + D_j^2 (60 classes).
 (b) [P] L0  S = V(J) Delta^2, Delta = sum_j sqrt(y_j) lambda_j, so skeleton = kappa_max + ord_t Delta.
     [T] skeleton from the committee sum = kappa_max + ord_t Delta on 100 configurations (M = 6, 7, 8, half flipped).
 (c) [P] L1  Delta = sum over the 6 internal nodes of tau_v = sqrt(c_R - c_L) Lambda(R_v), for ANY choice of centre children.
     [P] L2  (a) a cherry jet has t-order exactly -kappa(u); (b) ord_t tau_v >= 2^d - 2E_ext(R) - (|R|-1) 2^(d+1).
     [P] L3  every non-cherry jet lies strictly above some cherry jet of its own subtree.
     [T] on all 1,200 deep configurations, random centres: L1 identity (1,200), L2(b) on every jet (7,200), L2(a) on every
         cherry jet (3,015), L3 on every non-cherry jet (4,185).
 (d) [P] Theorem A: an odd number of max-kappa cherries gives skeleton = kappa_max - kappa_c <= 2^s* - 1 <= W - 1.
     [P] Lemma T: otherwise exactly two tie, in shape T1 (Q = u1 + u2 a 4-point subtree; R0 above it: S1 three singletons,
         S2a/S2b a cherry and a singleton, S3 a 3-subtree), T2 (((u1,r1)_d,(u2,r2)_d)_a + z) or T3 (b2 = b1+1, b1 >= a+3).
     [P] L7-L10 give: T1 skeleton = kappa_max - kappa_c + min(L_Q, T) (a bound in the sub-family T = 2^a of S2a),
         T2 skeleton <= 2^b + 2^a - 1, T3 skeleton <= 2^b1 + 2^(b1-1) + 2^a - 1.
     [T] The predictor (exact value or bound) against the engine skeleton on 1,200 deep configurations: A1 596 (Theorem A,
         exact), T1 S1 47, S2a 33, S2b 42, S3 80 (exact, or the S2a bound), T2 202, T3 200 (bounds); every predicted value
         <= W - 1, and the tree formula for W equals the code W.
 (e) [P] L4 frame lemma: for v2(k - j) >= 1, sqrt((y_k - y_j)/y_c) = Ev + t Od with Ev = D_((k-j)/2) Box_(k+j+2c+1)/y_c,
         Od = D_((k-j)/2) D_((k+j)/2-c)/(T y_c): the odd half lies 2^v2(k+j-2c) - 1 deeper (the angle defect).  Identities
         (iii) Box_(2u+1)D_w + Box_(2w+1)D_u = D_(u-w), (iv) Box_(2u+1)Box_(2w+1) + D_uD_w/T = Box_(2(u+w)+1),
         (v) y(0)+y(e1)+y(e2)+y(e1+e2) = D_e1 D_e2 Box_(2e1+2e2+1).  [T] 200 random triples (negative classes included).
 (f) [P] L6: in a tie, in the frame p, the odd parts of the two tied cherry jets are at -kappa_c + 2^b1 - 1 and
         -kappa_c + 2^v2(q+q'-2p) - 1, and exactly one equals -kappa_c + 2^(a+1) - 1.
     [P] L7: Phi_Q = sum_{j in Q} sqrt(y_j - y_p) lambda_j has relative order L_Q (2^a if mu is even; 2^(a+1) - 1 or
         2^(a+1) + 2 ord eps if mu is odd); its odd part in the frame p is at exactly 2^(a+1) - 1.
     [P] L8 piece table (S1, S2a, S2b, S3), L9 (T2 jets), L10 (T3 jets), all relative to -kappa_c.
     [T] every tie configuration among the deep ones (604): L6 604, L7 202, L8 S1 47 / S2a 33 / S2b 42 / S3 80, L9 202,
         L10 200, all exact against the engine.
 (g) [T] Formula level, every 7-leaf 2-adic trie with node depths < 10 (37,374): the number of max-kappa cherries is 1, 2 or 3;
     every 2-tie is T1/T2/T3 (Lemma T exhaustive); kappa_c = 2^b + 2^(a+2) + 2X in T1 and the kappa_max - kappa_c formulas of
     L8, L9, L10 hold (4,480 ties); every predicted value is <= W - 1.  Max-kappa cherry counts {1: 32,873, 2: 4,480, 3: 21};
     census A1 32,873, A3 21, T1 S1 252, T1 S2a 944 + 15 (bound), T1 S2b 1,462, T1 S3 1,562, T2 210, T3 35; the predicted value
     reaches W - 1 only in T1 S2b (504), T1 S3 (210) and T2 (210).
 (h) Guard: this file contains no model identifiers (AGENTS.md rule).
Runtime: about 2 minutes on one core (120 s).  The prize is not proved.
"""
import itertools
import random
import collections
import time
import numpy as np

T0 = time.time()
PASS = collections.Counter()
def ok(name, cond):
    assert cond, name
    PASS[name] += 1

# ===================================================================== (a) engine
P = 4000
MASK = (1 << P) - 1
_CACHE = {}
def setP(p):
    global P, MASK
    p = max(64, p)
    assert p <= 60000, "Kronecker slots are 16-bit: precision must stay well below 65536"
    if p != P:
        P = p; MASK = (1 << p) - 1; _CACHE.clear()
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
def cached(key, f):
    if key not in _CACHE: _CACHE[key] = f()
    return _CACHE[key]
def boxk(k):  # Box_k, k odd (Box_-k = Box_k)
    k = abs(k); return cached(('box', k), lambda: mul(inv(luc((k - 1) // 2)), (luc(k) ^ 1) >> 1))
def y(j): return boxk(1 + 4 * j)
def Dm(m):
    m = abs(m); return cached(('D', m), lambda: (luc(m) ^ inv(luc(m))) if m else 0)
def Tser(): return cached('T', lambda: luc(1) ^ inv(luc(1)))
def Xser(): return cached('X', lambda: luc(1))
_OM = {}
def theta(f):
    if P not in _OM: _OM[P] = int('10' * (P // 2 + 1), 2) & MASK
    d = (f & _OM[P]) >> 1
    return (d ^ (d << 1)) & MASK
INF = 10 ** 9
def ordT(f): return INF if f == 0 else ordp(f) // 2
def ordt(E, O): return min(2 * ordT(E), 1 + 2 * ordT(O) if O else INF)

def v2(d):
    d = abs(d); return (d & -d).bit_length() - 1 if d else 10 ** 6
def chord(u, v): return 1 << v2(u - v)
def degs(J): return {a: sum(chord(a, w) for w in J if w != a) for a in J}
def e_of(B): return sum(chord(a, b) for a, b in itertools.combinations(B, 2))
def kappa_max(J, dg=None):
    dg = dg or degs(J); return max(dg[a] + dg[b] - chord(a, b) for a, b in itertools.combinations(J, 2))
def W_of(J):
    W = max(chord(a, b) for a, b in itertools.combinations(J, 2))
    for Q in itertools.combinations(J, 4):
        for (p, q), (r, s) in (((Q[0], Q[1]), (Q[2], Q[3])), ((Q[0], Q[2]), (Q[1], Q[3])), ((Q[0], Q[3]), (Q[1], Q[2]))):
            if chord(p, q) == chord(r, s) and chord(p, r) < chord(p, q): W = max(W, chord(p, q) + chord(p, r))
    return W
def w_code(A):
    i = 0
    while True:
        if sum(1 for j in A if (i & j) == i) % 2: return i
        i += 1

# square roots (Lemma B): sqrt(y_j) = y(parent j) + t * D_j / T
def parent(j): return j // 2 if j % 2 == 0 else (-1 - j) // 2
def SQ(j):
    def f():
        d = mul(Dm(j), Xser()); assert d & 3 == 0          # D_j / T = D_j * x / pi^2
        return y(parent(j)), d >> 2
    return cached(('sq', j), f)
def sqdiff(j, k):
    a, b = SQ(j), SQ(k); return a[0] ^ b[0], a[1] ^ b[1]
def vand(B):
    r = 1
    for a, b in itertools.combinations(B, 2): r = mul(r, y(a) ^ y(b))
    return r
def mulp(pr, f): return mul(pr[0], f), mul(pr[1], f)
def addp(a, b): return a[0] ^ b[0], a[1] ^ b[1]
class Conf:
    """per-configuration scaled quantities: V(J - j), V*Delta"""
    def __init__(self, J):
        self.J = sorted(J); self.e = e_of(self.J)
        self.Vm = {j: vand([w for w in self.J if w != j]) for j in self.J}
        acc = (0, 0)
        for j in self.J: acc = addp(acc, mulp(SQ(j), self.Vm[j]))
        self.VD = acc
    def VLam(self, R):
        s = 0
        for j in R: s ^= self.Vm[j]
        return s
    def tord(self, pr): return ordt(*pr) - 2 * self.e                  # t-order of the element whose V-scaled pair is pr
    def odd_frame(self, pr, c):
        """t-order of the odd part of (element)/sqrt(y_c): (E + tO)(C_c + t b_c)/y_c has odd part t (E b_c + O C_c)/y_c"""
        Cc, bc = SQ(c); f = mul(pr[0], bc) ^ mul(pr[1], Cc)
        return INF if f == 0 else 1 + 2 * ordT(f) - 2 * self.e
    def skeleton(self): return kappa_max(self.J) + self.tord(self.VD)

def sec_a():
    rnd = random.Random(1); setP(2000)
    for _ in range(20):
        a, b = rnd.getrandbits(P), rnd.getrandbits(P); r = 0; bb = b; aa = a
        while bb:
            if bb & 1: r ^= aa
            aa = (aa << 1) & MASK; bb >>= 1
        ok('(a) Kronecker multiply = schoolbook', mul(a, b) == r)
    T = Tser(); ok('(a) theta T = T, theta T^2 = 0', theta(T) == T and theta(mul(T, T)) == 0)
    for j in rnd.sample(range(-200, 400), 60):
        ok('(a) Lemma B: T y_j = T y(parent)^2 + D_j^2', mul(T, y(j)) == mul(T, mul(y(parent(j)), y(parent(j)))) ^ mul(Dm(j), Dm(j)))

# ===================================================================== tries
def trie(J, d=0):
    """('L', j) or (depth, left leaves, right leaves, left node, right node)"""
    if len(J) == 1: return ('L', J[0])
    while len(set((j >> d) & 1 for j in J)) == 1: d += 1
    A = [j for j in J if not (j >> d) & 1]; B = [j for j in J if (j >> d) & 1]
    return (d, A, B, trie(A, d + 1), trie(B, d + 1))
def nodes(t): return [] if t[0] == 'L' else [t] + nodes(t[3]) + nodes(t[4])
def cherry_list(J):
    return [(n[1][0], n[2][0], n[0]) for n in nodes(trie(sorted(J))) if len(n[1]) == 1 and len(n[2]) == 1]
def shape_of(J):
    def rec(S, pos):
        if len(S) == 1: return ('L',)
        d = pos
        while len(set((j >> d) & 1 for j in S)) == 1: d += 1
        return (d, rec([j for j in S if not (j >> d) & 1], d + 1), rec([j for j in S if (j >> d) & 1], d + 1))
    return rec(list(J), 0)
def shape_depths(t): return set() if t[0] == 'L' else {t[0]} | shape_depths(t[1]) | shape_depths(t[2])
def fill(t, rnd, extra=4):
    """random digit filling of a trie: random shared bits, random tails, random ORIENTATION at every node"""
    top = max(shape_depths(t)) + extra; out = []
    def rec(t, val, pos):
        if t[0] == 'L':
            out.append(val + (rnd.randrange(0, 1 << max(0, top - pos)) << pos)); return
        d, A, B = t
        val2 = val + ((rnd.randrange(0, 1 << (d - pos)) << pos) if d > pos else 0)
        if rnd.random() < 0.5: A, B = B, A
        rec(A, val2, d + 1); rec(B, val2 + (1 << d), d + 1)
    rec(t, 0, 0)
    return sorted(out)
def shapes(n, dmin, K):
    if n == 1:
        yield ('L',); return
    for d in range(dmin, K):
        for n0 in range(1, n // 2 + 1):
            n1 = n - n0; L0 = list(shapes(n0, d + 1, K))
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

# ===================================================================== the predictor (Theorem A, Lemma T, L7-L10), tree data only
def classify_tie(J, u1, u2):
    (p, pp, b1), (q, qq, b2) = u1, u2
    if b1 > b2: (p, pp, b1), (q, qq, b2) = (q, qq, b2), (p, pp, b1)
    a = v2(p - q)
    inside = [w for w in J if w not in (p, pp, q, qq) and v2(w - p) >= a]
    info = dict(p=p, pp=pp, q=q, qq=qq, a=a, b1=b1, b2=b2)
    if b1 == b2:
        if not inside: return 'T1', info
        if len(inside) == 2:
            r1 = [r for r in inside if v2(r - p) > a]; r2 = [r for r in inside if v2(r - q) > a]
            if len(r1) == 1 and len(r2) == 1 and v2(r1[0] - p) == v2(r2[0] - q) and a < v2(r1[0] - p) < b1:
                info.update(d=v2(r1[0] - p), r1=r1[0], r2=r2[0]); return 'T2', info
        return 'T?', info
    if b2 == b1 + 1 and b1 >= a + 3 and len(inside) == 2:
        r = sorted(inside, key=lambda w: v2(w - p))
        if all(v2(w - p) > a for w in r) and [v2(w - p) for w in r] == [a + 1, b1 - 1]:
            info.update(r1=r[0], r2=r[1]); return 'T3', info
    return 'T?', info

def predict(J):
    J = sorted(J); dg = degs(J); km = kappa_max(J, dg)
    ch = cherry_list(J); kap = {u: dg[u[0]] + dg[u[1]] - (1 << u[2]) for u in ch}
    kc = max(kap.values()); ties = [u for u in ch if kap[u] == kc]
    if len(ties) % 2: return dict(kind='exact', value=km - kc, case='A%d' % len(ties), kc=kc)
    if len(ties) != 2: return dict(kind='FAIL', value=None, case='ties%d' % len(ties), kc=kc)
    shape, info = classify_tie(J, ties[0], ties[1])
    a = info['a']; res = dict(case=shape, info=info, kc=kc, exc=km - kc)
    if shape == 'T?': res.update(kind='FAIL', value=None); return res
    if shape == 'T2':
        b, d = info['b1'], info['d']; z = [w for w in J if v2(w - info['p']) < a][0]
        res.update(kind='bound', value=(1 << b) + (1 << a) - 1, exc_pred=(1 << b) - (1 << a),
                   kc_pred=2 * ((1 << b) + (1 << d) + 3 * (1 << a) + (1 << v2(z - info['p']))) - (1 << b)); return res
    if shape == 'T3':
        b1 = info['b1']; z = [w for w in J if v2(w - info['p']) < a][0]
        res.update(kind='bound', value=(1 << b1) + (1 << (b1 - 1)) + (1 << a) - 1,
                   exc_pred=(1 << b1) + (1 << (b1 - 1)) - (1 << a),
                   kc_pred=(1 << (b1 + 1)) + (1 << (a + 3)) + (1 << (v2(z - info['p']) + 1))); return res
    p, b = info['p'], info['b1']; Q = [info['p'], info['pp'], info['q'], info['qq']]
    R0 = [r for r in J if r not in Q]; d = {r: v2(r - p) for r in R0}
    X = sum(1 << d[r] for r in R0); B2, A4 = 1 << b, 1 << (a + 2)
    mu = sum(1 for r in R0 if d[r] == a - 1)
    if mu % 2 == 0: LQ = 1 << a
    else:
        NM = [r for r in R0 if d[r] <= a - 2]
        if not NM: oe = 0
        elif len(NM) == 1: oe = -(1 << d[NM[0]])
        else:
            r1, r2 = NM
            oe = (chord(r1, r2) - (1 << (d[r1] + 1))) if d[r1] == d[r2] else -(1 << max(d[r1], d[r2]))
        LQ = (1 << (a + 1)) - 1 if oe >= 0 else (1 << (a + 1)) + 2 * oe
    dv = sorted(set(d.values())); T = INF
    if len(dv) == 3:
        sub = 'S1'; kexc = B2 - (1 << a); geo = dict(ds=sorted(d.values(), reverse=True), rr={d[r]: r for r in R0})
    elif len(dv) == 2:
        dc = [x for x in dv if list(d.values()).count(x) == 2][0]; ds = [x for x in dv if x != dc][0]
        H = [r for r in R0 if d[r] == dc]; s = v2(H[0] - H[1]); rs = [r for r in R0 if d[r] == ds][0]
        geo = dict(dc=dc, ds=ds, H=H, s=s, rs=rs)
        if ds < dc:
            sub = 'S2a'; T = B2 + A4 - (1 << s) - (1 << (dc + 2))
            kexc = max(B2 - (1 << a), (1 << s) + (1 << dc) - (1 << (a + 1)), (1 << s) + (1 << (ds + 2)) - B2 - A4)
        else:
            sub = 'S2b'; T = B2 + A4 + (1 << (ds + 1)) - (1 << s) - 6 * (1 << dc)
            kexc = max(B2 - (1 << a), (1 << s) + (1 << (dc + 1)) - (1 << (a + 1)) - (1 << ds),
                       (1 << s) + (1 << (dc + 1)) + (1 << (ds + 1)) - B2 - A4)
    else:
        sub = 'S3'; dd = dv[0]
        prs = sorted(((v2(x1 - x2), x1, x2) for x1, x2 in itertools.combinations(R0, 2)), reverse=True)
        s, x1, x2 = prs[0]; x3 = [r for r in R0 if r not in (x1, x2)][0]; e = v2(x3 - x1)
        geo = dict(dd=dd, s=s, e=e, x1=x1, x2=x2, x3=x3)
        T = B2 + A4 - (1 << s) - (1 << (e + 1)) - (1 << (dd + 1))
        kexc = max(B2 - (1 << a), (1 << s) + (1 << e) - (1 << (a + 1)), (1 << (e + 1)) - (1 << (a + 1)),
                   (1 << s) + (1 << (e + 1)) + (1 << (dd + 1)) - B2 - A4)
    res.update(case='T1' + sub, LQ=LQ, T=T, mu=mu, exc_pred=kexc, kc_pred=B2 + A4 + 2 * X, geo=geo, Q=Q, R0=R0)
    if sub == 'S2a' and mu % 2 == 0 and T == (1 << a):
        res.update(kind='bound', value=km - kc + 3 * (1 << (a - 1)) - 1); return res
    if LQ == T: res.update(kind='FAIL', value=None); return res
    res.update(kind='exact', value=km - kc + min(LQ, T)); return res

# ===================================================================== deep configurations
def rand_conf(rnd, M):
    pts = {0}
    while len(pts) < 7:
        b = rnd.choice(sorted(pts)); d = rnd.randrange(0, M)
        pts.add((b + (1 << d) * (2 * rnd.randrange(0, 1 << max(0, M - d - 1)) + 1)) % (1 << M))
    return sorted(pts)
def gen_T1(rnd, M):
    b = rnd.randrange(3, M); a = rnd.randrange(1, b - 1)
    p = rnd.randrange(0, 8); q = p + (1 << a) * (2 * rnd.randrange(0, 4) + 1)
    J = [p, p + (1 << b) * (2 * rnd.randrange(0, 2) + 1), q, q + (1 << b) * (2 * rnd.randrange(0, 2) + 1)]
    def at(dd): return p + (1 << dd) * (2 * rnd.randrange(0, 16) + 1)
    sh = rnd.choice(['S1', 'S2', 'S3'])
    if sh == 'S1' and a >= 3: J += [at(dd) for dd in rnd.sample(range(0, a), 3)]
    elif sh == 'S2' and a >= 2:
        dc, ds = rnd.sample(range(0, a), 2); r = at(dc); s = rnd.randrange(dc + 1, M + 1)
        J += [r, r + (1 << s) * (2 * rnd.randrange(0, 2) + 1), at(ds)]
    else:
        dd = rnd.randrange(0, a); r = at(dd); e = rnd.randrange(dd + 1, M); s = rnd.randrange(e + 1, M + 1)
        J += [r, r + (1 << s) * (2 * rnd.randrange(0, 2) + 1), r + (1 << e) * (2 * rnd.randrange(0, 2) + 1)]
    return sorted(J) if len(set(J)) == 7 else None
def gen_T2(rnd, M):
    b = rnd.randrange(4, M + 1); a = rnd.randrange(1, b - 2); d = rnd.randrange(a + 1, b)
    p = rnd.randrange(0, 8); q = p + (1 << a) * (2 * rnd.randrange(0, 4) + 1)
    J = [p, p + (1 << b), q, q + (1 << b), p + (1 << d) * (2 * rnd.randrange(0, 2) + 1), q + (1 << d) * (2 * rnd.randrange(0, 2) + 1),
         p + (1 << rnd.randrange(0, a)) * (2 * rnd.randrange(0, 8) + 1)]
    return sorted(J) if len(set(J)) == 7 else None
def gen_T3(rnd, M):
    a = rnd.randrange(1, M - 4); b1 = rnd.randrange(a + 3, M - 1)
    p = rnd.randrange(0, 8); q = p + (1 << a) * (2 * rnd.randrange(0, 4) + 1)
    J = [p, p + (1 << b1), q, q + (1 << (b1 + 1)), p + (1 << (a + 1)) * (2 * rnd.randrange(0, 4) + 1), p + (1 << (b1 - 1)),
         p + (1 << rnd.randrange(0, a)) * (2 * rnd.randrange(0, 8) + 1)]
    return sorted(J) if len(set(J)) == 7 else None

def precision_for(J):
    # V-scaled T-orders inspected are <= e(J) + kappa_max/2 + 2^(b+1) (b = deepest chord; the angle defects are < 2^(b+2)),
    # so 2 (e(J) + kappa_max + 2^(b+2) + 64) pi-digits suffice
    b = max(v2(u - w) for u, w in itertools.combinations(J, 2))
    return min(60000, 2 * (e_of(J) + kappa_max(J) + (1 << (b + 2)) + 64))

def jets(C, rnd):
    """random centres; returns [(node, R leaves, centre_L, centre_R, V*tau)]"""
    t = trie(C.J); pick = {}; centre = {}
    def key(n): return (n[0], tuple(n[1]), tuple(n[2]))
    def k_(n):
        if key(n) not in pick: pick[key(n)] = rnd.randrange(2)
        return pick[key(n)]
    def cen(n):
        if n[0] == 'L': return n[1]
        if key(n) not in centre: centre[key(n)] = cen(n[3 + k_(n)])
        return centre[key(n)]
    out = []
    for n in nodes(t):
        k = k_(n); R = n[2 - k]
        cL, cR = cen(n[3 + k]), cen(n[4 - k])
        out.append((n, R, cL, cR, mulp(sqdiff(cL, cR), C.VLam(R))))
    return out

DEEP_N = 1200
def sec_b():
    rnd = random.Random(7); n = 0
    for it in range(100):
        M = (6, 7, 8)[it % 3]
        J = rand_conf(rnd, M)
        if it % 2: J = fill(shape_of(J), rnd)
        setP(2 * (e_of(J) + 64))
        S = 0
        for B in itertools.combinations(J, 5): S ^= vand(B)
        sk_committee = ordT(S) - (e_of(J) - kappa_max(J))
        ok('(b) L0: skeleton (committee sum) = kappa_max + ord_t Delta', sk_committee == Conf(J).skeleton())
        n += 1
    print('  (b) L0 configurations:', n)
    ok('(b) 100 L0 configurations', n == 100)

def sec_cdf():
    rnd = random.Random(2027); st = collections.Counter(); seen = 0
    gens = [rand_conf, gen_T1, gen_T1, gen_T1, gen_T2, gen_T3]
    while seen < DEEP_N:
        it = seen
        M = (6, 7, 8, 9)[it % 4]; g = gens[(it // 4) % 6]
        J = g(rnd, M)
        if J is None or len(set(J)) != 7: continue
        J = fill(shape_of(J), rnd)
        if len(set(J)) != 7: continue
        seen += 1
        setP(precision_for(J))
        C = Conf(J); dg = degs(C.J); km = kappa_max(C.J, dg)
        W = W_of(C.J)
        ok('(d) W formula = max code order', W == max(w_code(A) for k in (2, 4) for A in itertools.combinations(C.J, k)))
        sk = C.skeleton()
        r = predict(C.J)
        st[r['case']] += 1
        # (c) L1, L2, L3 with random centres
        js = jets(C, rnd); acc = (0, 0)
        for _, _, _, _, tau in js: acc = addp(acc, tau)
        ok('(c) L1: Delta = sum of the six jets (random centres)', acc == C.VD)
        ch = cherry_list(C.J)
        for nd, R, cL, cR, tau in js:
            o = C.tord(tau); d = nd[0]
            Eext = sum(chord(R[0], k) for k in C.J if k not in R)
            ok('(c) L2(b): jet order >= 2^d - 2E_ext - (|R|-1) 2^(d+1)', o >= (1 << d) - 2 * Eext - (len(R) - 1) * (1 << (d + 1)))
            leaves = nd[1] + nd[2]
            if len(leaves) == 2:
                ok('(c) L2(a): cherry jet order = -kappa(u) exactly', o == -(dg[leaves[0]] + dg[leaves[1]] - (1 << d)))
            else:
                sub = [dg[x1] + dg[x2] - (1 << s) for x1, x2, s in ch if x1 in leaves and x2 in leaves]
                ok('(c) L3: non-cherry jet strictly above a cherry jet of its subtree', any(o > -k for k in sub))
        # (d) prediction
        ok('(d) predictor never fails (Lemma T shapes)', r['kind'] in ('exact', 'bound'))
        if r['kind'] == 'exact': ok('(d) exact prediction = engine skeleton', sk == r['value'])
        else: ok('(d) bound prediction >= engine skeleton', sk <= r['value'])
        ok('(d) predicted value <= W - 1', r['value'] <= W - 1)
        if r['case'].startswith('A'): ok('(d) Theorem A: skeleton = kappa_max - kappa_c', sk == km - r['kc'])
        # (f) ties
        if r['case'].startswith('T'):
            sec_f(C, r, st)
    print('  (c,d,f) deep configurations:', dict(st))
    return dict(st)

def rel(C, pr, kc): return C.tord(pr) + kc
def leafjet(C, cen, j): return mulp(sqdiff(cen, j), C.Vm[j])
def subjet(C, cen, cR, R): return mulp(sqdiff(cen, cR), C.VLam(R))

def sec_f(C, r, st):
    info = r['info']; kc = r['kc']; a = info['a']
    p, pp, q, qq, b1 = info['p'], info['pp'], info['q'], info['qq'], info['b1']
    # L6: frame p; u1 centred at p, u2 at q
    o1 = C.odd_frame(leafjet(C, p, pp), p); o2 = C.odd_frame(leafjet(C, q, qq), p)
    o1 += kc; o2 += kc
    if q + qq == 2 * p: good2 = o2 >= INF        # v2(0) = infinity: u2's odd part vanishes identically (D_0 = 0)
    else: good2 = o2 == (1 << v2(q + qq - 2 * p)) - 1
    ok('(f) L6: odd parts at 2^b1 - 1 and 2^v2(q+q\'-2p) - 1', o1 == (1 << b1) - 1 and good2)
    ok('(f) L6: exactly one at 2^(a+1) - 1, the other higher', min(o1, o2) == (1 << (a + 1)) - 1 and max(o1, o2) > (1 << (a + 1)) - 1)
    st['L6'] += 1
    J = C.J
    if r['case'].startswith('T1'):
        Q = r['Q']; phi = (0, 0)
        for j in Q:
            if j != p: phi = addp(phi, mulp(sqdiff(p, j), C.Vm[j]))
        ok('(f) L7: Phi_Q relative order = L_Q', rel(C, phi, kc) == r['LQ'])
        ok('(f) L7: odd part of Phi_Q in the frame p = 2^(a+1) - 1', C.odd_frame(phi, p) + kc == (1 << (a + 1)) - 1)
        st['L7'] += 1
        g = r['geo']; b = b1; B2, A4 = 1 << b, 1 << (a + 2); sub = r['case'][2:]
        if sub == 'S1':
            d1, d2, d3 = g['ds']; rr = g['rr']
            ok('(f) L8 S1 leaf jets', [rel(C, leafjet(C, p, rr[d1]), kc), rel(C, leafjet(C, p, rr[d2]), kc), rel(C, leafjet(C, p, rr[d3]), kc)] ==
               [B2 + A4 - 5 * (1 << d1), B2 + A4 + (1 << (d1 + 1)) - 7 * (1 << d2), B2 + A4 + (1 << (d1 + 1)) + (1 << (d2 + 1)) - 9 * (1 << d3)])
        elif sub in ('S2a', 'S2b'):
            dc, ds, H, s, rs = g['dc'], g['ds'], g['H'], g['s'], g['rs']
            Tv = rel(C, leafjet(C, H[0], H[1]), kc); AH = rel(C, subjet(C, p, H[0], H), kc); Ar = rel(C, leafjet(C, p, rs), kc)
            if sub == 'S2a':
                ok('(f) L8 S2a: T, A_H, A_r', [Tv, AH, Ar] == [B2 + A4 - (1 << s) - (1 << (dc + 2)), B2 + A4 - 3 * (1 << dc) - (1 << (ds + 1)),
                                                             B2 + A4 + (1 << (dc + 2)) - 9 * (1 << ds)])
            else:
                ok('(f) L8 S2b: T, A_H, A_r', [Tv, AH, Ar] == [B2 + A4 + (1 << (ds + 1)) - (1 << s) - 6 * (1 << dc),
                                                             B2 + A4 + (1 << (ds + 1)) - 7 * (1 << dc), B2 + A4 - 5 * (1 << ds)])
            ok('(f) L8: A pieces > 2^(a+1)', min(AH, Ar) > (1 << (a + 1)))
        else:
            dd, s, e, x1, x2, x3 = g['dd'], g['s'], g['e'], g['x1'], g['x2'], g['x3']
            ok('(f) L8 S3: T, N_e, A_H bound',
               rel(C, leafjet(C, x1, x2), kc) == B2 + A4 - (1 << s) - (1 << (e + 1)) - (1 << (dd + 1))
               and rel(C, leafjet(C, x1, x3), kc) == B2 + A4 - 3 * (1 << e) - (1 << (dd + 1))
               and rel(C, subjet(C, p, x1, r['R0']), kc) >= B2 + A4 - 5 * (1 << dd))
        st['L8 ' + sub] += 1
    elif r['case'] == 'T2':
        b, d, r1, r2 = b1, info['d'], info['r1'], info['r2']; z = [w for w in J if v2(w - p) < a][0]; dl = v2(z - p)
        got = [rel(C, leafjet(C, p, pp), kc), rel(C, leafjet(C, q, qq), kc), rel(C, leafjet(C, p, r1), kc), rel(C, leafjet(C, q, r2), kc),
               rel(C, leafjet(C, p, z), kc)]
        ok('(f) L9: jets u1, u2, v1, v2, root', got == [0, 0, (1 << b) - (1 << d), (1 << b) - (1 << d), (1 << b) + (1 << (d + 1)) + 6 * (1 << a) - 9 * (1 << dl)])
        ok('(f) L9: jet w >= 2^b + 2^(d+1) - 3*2^a', rel(C, subjet(C, p, q, [q, qq, r2]), kc) >= (1 << b) + (1 << (d + 1)) - 3 * (1 << a))
        st['L9'] += 1
    else:
        r1, r2 = info['r1'], info['r2']; z = [w for w in J if v2(w - p) < a][0]; dl = v2(z - p)
        got = [rel(C, leafjet(C, p, r2), kc), rel(C, leafjet(C, p, r1), kc), rel(C, leafjet(C, p, z), kc)]
        ok('(f) L10: jets (u1,r2), ((u1,r2),r1), root', got == [1 << (b1 - 1), (1 << (b1 + 1)) - (1 << (a + 3)) + (1 << (a + 1)),
                                                              (1 << (b1 + 1)) + (1 << (a + 3)) - 9 * (1 << dl)])
        ok('(f) L10: jet w >= 2^(b1+1) - 2^a', rel(C, subjet(C, p, q, [q, qq]), kc) >= (1 << (b1 + 1)) - (1 << a))
        st['L10'] += 1

def sec_e():
    rnd = random.Random(3); setP(4000); n = 0
    MSK = (1 << (P - 8)) - 1          # dividing by T costs two pi-digits at the top of the precision
    T = Tser()
    while n < 200:
        j = rnd.randrange(-300, 300); e = rnd.randrange(1, 7); k = j + (1 << e) * rnd.choice([-3, -1, 1, 3, 5])
        c = rnd.randrange(-300, 300)
        if k == j or (k + j) // 2 == c: continue
        n += 1
        dC, dB = sqdiff(j, k); Cc, bc = SQ(c)
        Eyc = mul(dC, Cc) ^ mul(T, mul(dB, bc)); Oyc = mul(dC, bc) ^ mul(dB, Cc)       # Ev y_c, Od y_c
        h = (k - j) // 2
        ok('(e) L4: Ev = D_((k-j)/2) Box_(k+j+2c+1) / y_c', Eyc == mul(Dm(h), boxk(k + j + 2 * c + 1)))
        ok('(e) L4: Od = D_((k-j)/2) D_((k+j)/2-c) / (T y_c)', (mul(Oyc, T) ^ mul(Dm(h), Dm((k + j) // 2 - c))) & MSK == 0)
        ok('(e) L4: angle defect 2^v2(k+j-2c) - 1', (1 + 2 * ordT(Oyc)) - 2 * ordT(Eyc) == (1 << v2(k + j - 2 * c)) - 1)
        u, w = rnd.randrange(1, 200), rnd.randrange(1, 200)
        if u != w:
            ok('(e) identity (iii)', mul(boxk(2 * u + 1), Dm(w)) ^ mul(boxk(2 * w + 1), Dm(u)) == Dm(u - w))
            dd = mul(Dm(u), Dm(w))
            ok('(e) identity (iv)', (mul(boxk(2 * u + 1), boxk(2 * w + 1)) ^ mul(dd >> 2, Xser()) ^ boxk(2 * (u + w) + 1)) & MSK == 0)
        e1, e2 = rnd.randrange(1, 100), rnd.randrange(1, 100)
        ok('(e) identity (v)', y(0) ^ y(e1) ^ y(e2) ^ y(e1 + e2) == mul(mul(Dm(e1), Dm(e2)), boxk(2 * e1 + 2 * e2 + 1)))
    print('  (e) triples:', n)

FORMULA_CENSUS = {'A1': 32873, 'A3': 21, 'T1S1': 252, 'T1S2a': 944, 'T1S2a (bound)': 15, 'T1S2b': 1462, 'T1S3': 1562,
                  'T2 (bound)': 210, 'T3 (bound)': 35}
EQUALITY_CENSUS = {'T1S2b': 504, 'T1S3': 210, 'T2': 210}
TIE_COUNTS = {1: 32873, 2: 4480, 3: 21}
def sec_g():
    st = collections.Counter(); eq = collections.Counter(); n = 0; nties = collections.Counter()
    for t in shapes(7, 0, 10):
        J = sorted(realize(t)); n += 1
        r = predict(J)
        ch = cherry_list(J); dg = degs(J)
        kap = [dg[x1] + dg[x2] - (1 << s) for x1, x2, s in ch]
        nties[kap.count(max(kap))] += 1
        ok('(g) predictor never fails: 1 or 3 max cherries, or a T1/T2/T3 tie', r['kind'] in ('exact', 'bound'))
        W = W_of(J)
        ok('(g) predicted value <= W - 1', r['value'] <= W - 1)
        if 'exc_pred' in r:
            ok('(g) kappa_max - kappa_c formula (L8, L9, L10)', r['exc_pred'] == r['exc'])
            ok('(g) kappa_c formula', r['kc_pred'] == r['kc'])
        st[r['case'] + ('' if r['kind'] == 'exact' else ' (bound)')] += 1
        if r['value'] == W - 1: eq[r['case']] += 1
    print('  (g) tries:', n, dict(st), 'max-cherry counts', dict(nties), 'equality', dict(eq))
    ok('(g) 37,374 tries with depths < 10', n == 37374)
    ok('(g) number of max-kappa cherries is 1, 2 or 3', set(nties) <= {1, 2, 3})
    ok('(g) census', dict(st) == FORMULA_CENSUS)
    ok('(g) max-kappa cherry counts', dict(nties) == TIE_COUNTS)
    ok('(g) equality only in T1 S2b, T1 S3, T2', set(eq) <= {'T1S2b', 'T1S3', 'T2'})
    ok('(g) equality census', dict(eq) == EQUALITY_CENSUS)

DEEP_CASES = {'A1': 596, 'T1S1': 47, 'T1S2a': 33, 'T1S2b': 42, 'T1S3': 80, 'T2': 202, 'T3': 200,
              'L6': 604, 'L7': 202, 'L8 S1': 47, 'L8 S2a': 33, 'L8 S2b': 42, 'L8 S3': 80, 'L9': 202, 'L10': 200}
def sec_h():
    src = open(__file__, encoding='utf-8').read().lower()
    bad = ['cl' + 'aude', 'op' + 'us', 'son' + 'net', 'hai' + 'ku', 'g' + 'pt', 'gem' + 'ini', 'lla' + 'ma']
    ok('(h) no model identifiers in this file', not any(w in src for w in bad))

if __name__ == "__main__":
    t0 = time.time(); sec_a(); print(f'  section (a) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); sec_b(); print(f'  section (b) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); deep = sec_cdf(); print(f'  sections (c, d, f) {time.time() - t0:.0f} s', flush=True)
    ok('(d) deep case counts', deep == DEEP_CASES)
    ok('(c) jet counts: 3,015 cherry jets, 4,185 non-cherry jets',
       PASS['(c) L2(a): cherry jet order = -kappa(u) exactly'] == 3015 and PASS['(c) L3: non-cherry jet strictly above a cherry jet of its subtree'] == 4185)
    t0 = time.time(); sec_e(); print(f'  section (e) {time.time() - t0:.0f} s', flush=True)
    t0 = time.time(); sec_g(); print(f'  section (g) {time.time() - t0:.0f} s', flush=True)
    sec_h()
    for k in sorted(PASS): print(f'{k:100s} {PASS[k]}')
    print('ALL ASSERTS PASSED', round(time.time() - T0), 's')
