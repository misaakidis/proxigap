"""o026qe -- the fold in Frobenius halves: the lemmas behind the square-wave law (note KUMMER_TRACE_POINT_FORM_20261011.md, addendum 4,
sections 18-23).

Model as in o026qc/o026qd: x = 1 + pi over F_2[[pi]], T = x + 1/x (ord_pi T = 2; all orders below are T-orders), class j has the point
y(j) = Box_(1+4j)(x), S(J) = sum_(|B|=5) prod_(a<b in B) (y_a + y_b) = s_4321(y), chord order c(a,b) = 2^v2(a-b), e(B) = sum of chord orders,
e_min = min over committees, skeleton = ord S - e_min, W = max over 2- and 4-subsets of the valuated code w(A).
Write C_m = Box_(2m+1) (C_(-1-m) = C_m), D_m = x^m + x^-m, S_m = D_m / T, parent(j) = j/2 (j even) or (-1-j)/2 (j odd),
phi(m) = x^m / (1 + x^m), theta = x d/dx (theta f = the odd-in-T half of f), def(f) = ord theta f.

Claims (all [P] unless marked; each is asserted below).
  (1) Fold identities.  y(j) = C_j^2 + T S_j^2 and C_j = y(parent j)  (one fold: the square root of a point is its parent point plus
      sqrt(T) times a sine);  chord law y_a + y_b = D_(a-b) y(parent(a+b));  product law y(j1) y(j2) = C_(j1+j2)^2 + T S_(j1-j2)^2
      (even half = boxcar at the SUM, odd half = sine of the DIFFERENCE); addition laws C1 D2 + C2 D1 = D_(j1-j2),
      C1 C2 + D1 D2 / T = C_(j1+j2).
  (2) Theta calculus.  theta log(y_a + y_b) = phi(2(a+b)+1) + phi(1); pair rule ord(phi(m) + phi(m')) = 2^k - 1, k = v2((m - m')/2), so
      o(k+1) = 2 o(k) + 1 (the cascade); parallelogram rule: for x, y, z1, z the four-angle sum
      phi(2(x+z1)+1) + phi(2(y+z1)+1) + phi(2(x+z)+1) + phi(2(y+z)+1) has order c(x,y) + c(z1,z) + 2^v2(x+y+z1+z+1) - 2;
      fold cascade Box_(B+2f) = Box_B + D_(f/2) Box_(B+f) (B odd, v2 f = a >= 1) and def(Box_(B+2f)/Box_B) = 2^a - 1.
  (3) Quad lemma.  For a complete quad p, p' = p+e, q = p+eps, q' = p+eps+e+f (v2 e = b > v2 eps = a >= 1, v2 f >= b+1),
      Omega = V(y_p', y_q, y_q') / sigma_Q (sigma_Q the quad sum) has order 2^a and its odd half starts exactly at 2^(a+1) - 1.
  (4) Five-point facet law, exact.  For 5 classes K, sk_5 = ord sigma_3(K) - min over triples of e:  unique deepest pair (W = 2^b):
      sk_5 = e(K - P) - phi <= 2^b - 2;  complete quad (a, b) plus a single at depth s:  2^b (s <= a-2),  W - 1 (s = a-1),
      2^b - 2^s (a+1 <= s <= b-1).  So sk_5 <= W - 1, with equality iff quad + single at depth a - 1.
  (5) Twin products (N = 7).  S V(J-{x,y}) = sum_(z != x,y) V(J-{x,z}) V(J-{y,z}).  The z term has order 2e(J) - kappa(x,z) - kappa(y,z),
      kappa(a,b) = deg a + deg b - c(a,b);  certificate C1: if Psi(z) = 2 deg z + c(x,y) - c(x,z) - c(y,z) has an odd number of maximisers,
      ord S = e(J) - Psi_max exactly;  certificate C*r: normalising by a maximiser z1, the ratio of term z to term z1 is a square times the
      four-chord ratio of (2), so the odd half of term z starts at n_z + c(x,y) + c(z1,z) - 1 exactly when x+y+z1+z is even (and at
      >= n_z + c(x,y) + c(z1,z) otherwise); an odd number of minimal exact odd halves strictly below every other bound bounds ord S.
  (6) Generic order (Moore).  In an orthogonal (valuation) basis u_i (orders t_i) of the F_2-span of the differences, S = P_M(u) with one
      polynomial P_M over F_2; g = min <alpha, t> over supp P_M; ord S >= g with equality iff the minimal face has odd size (GP); collapsing a
      pair {p,q} gives g <= B_pq = sum over pairs ab of J-{p,q} of max(w(ab), w(abpq)); for the cherry u of a leaf of maximal degree,
      B_u <= e_min + W - 1.  So skeleton <= W - 1 on every GP configuration.  ([P]; checked on the samples and, for the tree part,
      exhaustively over all 7-leaf tries with node depths < 7.)
  (7) Fold-native halves.  S V(J) = H0^2 + T H1^2 with H0 = sum_a C_(j_a) V(J-a) (the parent points) and H1 = sum_a S_(j_a) V(J-a) (the
      sines), so ord S = min(2 ord H0, 1 + 2 ord H1) - e(J).  [M] On the samples: sk0 = 2 ord H0 - e(J) - e_min is even, sk1 = sk0's odd
      partner; every equality case (skeleton = W - 1) has sk0 >= W and sk1 = W - 1.
Runtime: about 3 minutes.  The prize is not proved.
"""
import itertools
import random
import time
import collections
import numpy as np

P = 2400
MASK = (1 << P) - 1


def _spread(a):
    by = np.frombuffer(a.to_bytes((P + 7) // 8, 'little'), dtype=np.uint8)
    bits = np.unpackbits(by, bitorder='little')[:P].astype(np.uint16)
    return int.from_bytes(bits.tobytes(), 'little')


def _unspread(c):
    L = max(2 * P, (c.bit_length() + 7) // 8)
    L += L & 1
    arr = np.frombuffer(c.to_bytes(L, 'little'), dtype=np.uint16)[:P] & 1
    return int.from_bytes(np.packbits(arr.astype(np.uint8), bitorder='little').tobytes(), 'little')


def mul(a, b):
    """carry-less product in F_2[[pi]] (Kronecker substitution, 16-bit lanes; P < 65536)"""
    a &= MASK; b &= MASK
    if a == 0 or b == 0: return 0
    if a == 1: return b
    if b == 1: return a
    return _unspread(_spread(a) * _spread(b)) & MASK


GUARD = (1 << (P - 256)) - 1
def same(a, b):
    """equality in F_2[[pi]] / pi^(P - 256): shifts and divisions by T spoil the top digits of a truncated series"""
    return (a ^ b) & GUARD == 0


def ordp(a):
    a &= MASK
    return (a & -a).bit_length() - 1 if a else None


def inv(a):
    assert a & 1
    r = 1; prec = 1
    while prec < P:
        prec = min(2 * prec, P)
        r = mul(mul(r, r), a) & ((1 << prec) - 1)
    return r


def luc(k):
    """x^k = sum_(s subset k) pi^s, k >= 0 (Lucas)"""
    r = 0; s = k
    while True:
        if s < P: r |= 1 << s
        if s == 0: break
        s = (s - 1) & k
    return r


def xpow(e):
    return luc(e) if e >= 0 else inv(luc(-e))


def tord(a):
    o = ordp(a)
    return None if o is None else (o // 2 if o % 2 == 0 else o / 2)


_box = {}
def boxk(k):
    """Box_k = sum_(|i| <= (k-1)/2) x^i for odd k > 0;  Box_(-k) := Box_k"""
    k = abs(k)
    if k not in _box:
        h = (k - 1) // 2
        _box[k] = mul(inv(luc(h)), (luc(k) ^ 1) >> 1)
    return _box[k]


def y(j): return boxk(1 + 4 * j)
def C(m): return boxk(2 * m + 1)
def D(m): return xpow(m) ^ xpow(-m)
TT = D(1)
TINV = inv(TT >> 2)
def divT(f):
    assert f & 3 == 0
    return mul(f >> 2, TINV)
def Sn(m): return divT(D(m))
def mulT(f): return mul(f, TT)
def parent(j): return j // 2 if j % 2 == 0 else (-1 - j) // 2


def theta(f):
    """x d/dx on F_2[[pi]]: the odd-in-T half of a series in T"""
    g = f >> 1
    d = g & int('01' * (P // 2 + 1), 2) & MASK
    return (d ^ (d << 1)) & MASK


def phi(m):
    """x^m/(1+x^m) for odd m > 0 (pi-adic Laurent with a simple pole); returned as a pair (series, shift) with value = series / pi"""
    den = luc(m) ^ 1          # pi * unit
    return mul(luc(m), inv(den >> 1))   # value * pi


def phisum(ms):
    """sum of phi(m) for odd m > 0, as a T-order (the 1/pi poles cancel in pairs)"""
    s = 0
    for m in ms: s ^= phi(m)
    o = ordp(s)
    return None if o is None else (o - 1) / 2


def v2(d):
    d = abs(d)
    return (d & -d).bit_length() - 1 if d else 10 ** 6


def c(a, b): return 1 << v2(a - b)
def e_of(B): return sum(c(a, b) for a, b in itertools.combinations(B, 2))
def e_min(J, k=5): return min(e_of(B) for B in itertools.combinations(J, k))
def prod(lst):
    r = 1
    for t in lst: r = mul(r, t)
    return r
def V(ys): return prod([a ^ b for a, b in itertools.combinations(ys, 2)])
def VJ(B): return V([y(j) for j in B])
def S_of(J):
    s = 0
    for B in itertools.combinations(J, 5): s ^= VJ(B)
    return s


def w_code(A):
    i = 0
    while True:
        if sum(1 for j in A if (i & j) == i) % 2: return i
        i += 1


def W_of(J): return max(w_code(A) for k in (2, 4) for A in itertools.combinations(J, k))


def tree_config(rnd, M, N=7):
    pts = {0}
    while len(pts) < N:
        base = rnd.choice(sorted(pts)); d = rnd.randrange(0, M)
        pts.add((base + (1 << d) * (2 * rnd.randrange(0, 1 << max(0, M - d - 1)) + 1)) % (1 << M))
    return sorted(pts)


COUNT = collections.Counter()
def check(name, cond, info=None):
    assert cond, (name, info)
    COUNT[name] += 1


# ---------------------------------------------------------------- (1) fold identities
def part1(rnd):
    for j in list(range(0, 40)) + [rnd.randrange(40, 300) for _ in range(20)]:
        check("(1) y(j) = C_j^2 + T S_j^2", same(y(j), mul(C(j), C(j)) ^ mulT(mul(Sn(j), Sn(j)))))
        check("(1) C_j = y(parent j)", same(C(j), y(parent(j))))
    for _ in range(80):
        a, b = rnd.sample(range(0, 200), 2)
        check("(1) chord law y_a + y_b = D_(a-b) y(parent(a+b))", same(y(a) ^ y(b), mul(D(a - b), y(parent(a + b)))))
        j1, j2 = rnd.randrange(-150, 150), rnd.randrange(-150, 150)
        if j1 >= 0 and j2 >= 0 and j1 != j2:
            prodp = mul(y(j1), y(j2))
            rhs = mul(C(j1 + j2), C(j1 + j2)) ^ mulT(mul(Sn(j1 - j2), Sn(j1 - j2)))
            check("(1) product law y(j1) y(j2) = C_(j1+j2)^2 + T S_(j1-j2)^2", same(prodp, rhs))
        check("(1) addition law C1 D2 + C2 D1 = D_(j1-j2)", same(mul(C(j1), D(j2)) ^ mul(C(j2), D(j1)), D(j1 - j2)))
        check("(1) addition law C1 C2 + D1 D2 / T = C_(j1+j2)", same(mul(C(j1), C(j2)) ^ divT(mul(D(j1), D(j2))), C(j1 + j2)))


# ---------------------------------------------------------------- (2) theta calculus
def part2(rnd):
    for _ in range(60):
        a, b = rnd.sample(range(0, 120), 2)
        ch = y(a) ^ y(b)
        o = ordp(ch)
        lhs = mul(theta(ch), inv(ch >> o))      # theta(ch)/ch * pi^o  -> compare with (phi(2(a+b)+1) + phi(1)) * pi^o
        rhs = (phi(2 * (a + b) + 1) ^ phi(1))   # value * pi
        # theta log ch = theta(ch)/ch;  lhs = theta(ch)/unit = pi^o * theta log ch;  rhs = pi * theta log ch
        check("(2) theta log(y_a + y_b) = phi(2(a+b)+1) + phi(1)", same(lhs << 1, rhs << o))
        m, m2 = 2 * rnd.randrange(0, 150) + 1, 2 * rnd.randrange(0, 150) + 1
        if m != m2:
            check("(2) pair rule ord(phi(m) + phi(m')) = 2^v2((m-m')/2) - 1", phisum([m, m2]) == (1 << v2((m - m2) // 2)) - 1)
        x_, y_, z1, z = rnd.sample(range(0, 100), 4)
        o4 = phisum([2 * (x_ + z1) + 1, 2 * (y_ + z1) + 1, 2 * (x_ + z) + 1, 2 * (y_ + z) + 1])
        check("(2) parallelogram rule", o4 == c(x_, y_) + c(z1, z) + (1 << v2(x_ + y_ + z1 + z + 1)) - 2, (x_, y_, z1, z, o4))
    for _ in range(40):
        B = 2 * rnd.randrange(0, 100) + 1; a = rnd.randrange(1, 6); f = (1 << a) * (2 * rnd.randrange(0, 6) + 1)
        check("(2) fold cascade Box_(B+2f) = Box_B + D_(f/2) Box_(B+f)", same(boxk(B + 2 * f), boxk(B) ^ mul(D(f // 2), boxk(B + f))))
        R = mul(boxk(B + 2 * f), inv(boxk(B)))
        check("(2) def(Box_(B+2f)/Box_B) = 2^a - 1", tord(theta(R)) == (1 << a) - 1)


# ---------------------------------------------------------------- (3) quad lemma
def part3(rnd):
    for _ in range(80):
        a = rnd.randrange(1, 5); b = rnd.randrange(a + 1, 7)
        p = rnd.randrange(0, 64); e = (1 << b) * (2 * rnd.randrange(0, 3) + 1); eps = (1 << a) * (2 * rnd.randrange(0, 3) + 1)
        f = rnd.choice([0, (1 << (b + 1)) * rnd.randrange(1, 3)])
        pp, q, qq = p + e, p + eps, p + eps + e + f
        sig = y(p) ^ y(pp) ^ y(q) ^ y(qq)
        num = V([y(pp), y(q), y(qq)])
        os_ = ordp(sig)
        Om = mul(num >> os_, inv(sig >> os_))
        check("(3) ord Omega = 2^a", tord(Om) == (1 << a))
        check("(3) odd half of Omega starts at 2^(a+1) - 1", tord(theta(Om)) == (1 << (a + 1)) - 1)


# ---------------------------------------------------------------- (4) five-point facet law
def sigma3(K):
    s = 0
    for B in itertools.combinations(K, 3): s ^= VJ(B)
    return s


def five_point_prediction(K):
    bm = max(v2(u - w) for u, w in itertools.combinations(K, 2))
    Pp = [(u, w) for u, w in itertools.combinations(K, 2) if v2(u - w) == bm]
    ph = e_min(K, 3)
    if len(Pp) == 1:
        R = [j for j in K if j not in Pp[0]]
        return ('P', e_of(R) - ph)
    (p, pp), (q, qq) = Pp
    a = v2(p - q); b = bm
    r = [j for j in K if j not in (p, pp, q, qq)][0]
    s = max(v2(r - z) for z in (p, pp, q, qq))
    if s <= a - 2: return ('far', 1 << b)
    if s == a - 1: return ('mid', (1 << a) + (1 << b) - 1)
    return ('inside', (1 << b) - (1 << s))


def part4(rnd):
    n = 0
    while n < 400:
        M = rnd.choice([4, 5, 6, 7])
        K = tree_config(rnd, M, 5)
        kind, pred = five_point_prediction(K)
        sk = tord(sigma3(K)) - e_min(K, 3)
        W = W_of(K)
        check("(4) five-point law exact (%s)" % kind, sk == pred, (K, sk, pred))
        check("(4) sk_5 <= W - 1", sk <= W - 1)
        if kind == 'P': check("(4) unique deepest pair: sk_5 <= 2^b - 2", sk <= W - 2)
        n += 1


# ---------------------------------------------------------------- (5) twin products and certificates C1, C*r
def part5(rnd, configs):
    for J in configs:
        S = S_of(J); oS = tord(S); eJ = e_of(J)
        deg = {a: sum(c(a, w) for w in J if w != a) for a in J}
        kap = lambda a, b: deg[a] + deg[b] - c(a, b)
        for x_, y_ in rnd.sample(list(itertools.combinations(J, 2)), 3):
            R = [j for j in J if j not in (x_, y_)]
            lhs = mul(S, VJ(R)); rhs = 0
            for z in R:
                rhs ^= mul(VJ([j for j in J if j not in (x_, z)]), VJ([j for j in J if j not in (y_, z)]))
            check("(5) twin-product identity", same(lhs, rhs))
        for x_, y_ in itertools.combinations(J, 2):
            Z = [z for z in J if z not in (x_, y_)]
            ps = {z: 2 * deg[z] + c(x_, y_) - c(x_, z) - c(y_, z) for z in Z}
            m = max(ps.values()); ties = [z for z in Z if ps[z] == m]
            if len(ties) % 2 == 1:
                check("(5) C1 exact: ord S = e(J) - Psi_max", oS == eJ - m)
                continue
            for z1 in ties:
                # n_z = relative order of term z to term z1 = Psi_max - Psi(z) (even); odd-half start of the ratio
                best = {}
                for z in Z:
                    if z == z1: continue
                    nz = m - ps[z]
                    check("(5) relative orders n_z are even", nz % 2 == 0)
                    if (x_ + y_ + z1 + z) % 2 == 0:
                        best[z] = (nz + c(x_, y_) + c(z1, z) - 1, True)
                    else:
                        best[z] = (nz + c(x_, y_) + c(z1, z), False)
                lo = min(v for v, ex in best.values())
                exact = [z for z, (v, ex) in best.items() if v == lo and ex]
                if len(exact) == len([z for z, (v, ex) in best.items() if v == lo]) and len(exact) % 2 == 1:
                    bound = eJ - m + lo
                    check("(5) C*r upper bound ord S <= e(J) - Psi_max + delta", oS <= bound, (J, x_, y_, z1, bound, oS))


# ---------------------------------------------------------------- (6) generic order (Moore)
def submask_vec(j):
    v = 0; s = j
    while True:
        v |= 1 << s
        if s == 0: break
        s = (s - 1) & j
    return v


def ortho(J):
    vecs = [submask_vec(j) ^ submask_vec(J[0]) for j in J[1:]]
    piv = {}
    for v in vecs:
        while v:
            lb = (v & -v).bit_length() - 1
            if lb in piv: v ^= piv[lb]
            else:
                piv[lb] = v; break
        assert v
    keys = sorted(piv); U = [piv[k] for k in keys]
    Mx = []
    for v in vecs:
        co = 0; w = v
        while w:
            i = keys.index((w & -w).bit_length() - 1)
            co |= 1 << i; w ^= U[i]
        Mx.append(co)
    return Mx, keys


def P_poly(Mx):
    pts = [0] + Mx
    lins = {(a, b): [i for i in range(6) if ((pts[a] ^ pts[b]) >> i) & 1] for a, b in itertools.combinations(range(7), 2)}
    total = collections.Counter()
    for B in itertools.combinations(range(7), 5):
        poly = {(0,) * 6: 1}
        for a, b in itertools.combinations(B, 2):
            out = collections.Counter()
            for mono in poly:
                for i in lins[(a, b)]:
                    mm = list(mono); mm[i] += 1; out[tuple(mm)] ^= 1
            poly = {k: 1 for k, v in out.items() if v}
        for mono in poly: total[mono] ^= 1
    return [k for k, v in total.items() if v]


def wbar(J, a, b, p, q):
    w2 = w_code([a, b]); w4 = w_code([a, b, p, q])
    return max(w2, w4)


def part6(rnd, configs):
    for J in configs:
        Mx, t = ortho(J)
        PP = P_poly(Mx)
        vals = [sum(al * ti for al, ti in zip(mono, t)) for mono in PP]
        g = min(vals); face = vals.count(g)
        oS = tord(S_of(J)); em = e_min(J); W = W_of(J)
        check("(6) ord S >= g", oS >= g)
        check("(6) ord S == g iff the minimal face is odd", (oS == g) == (face % 2 == 1))
        for p, q in itertools.combinations(J, 2):
            R = [j for j in J if j not in (p, q)]
            B = sum(wbar(J, a, b, p, q) for a, b in itertools.combinations(R, 2))
            check("(6) collapse bound g <= B_pq", g <= B)
        deg = {a: sum(c(a, w) for w in J if w != a) for a in J}
        Mdeg = max(deg.values())
        for xl in J:
            if deg[xl] != Mdeg: continue
            sib = max((w for w in J if w != xl), key=lambda w: v2(w - xl))
            R = [j for j in J if j not in (xl, sib)]
            B = sum(wbar(J, a, b, xl, sib) for a, b in itertools.combinations(R, 2))
            check("(6) cherry bound B_u <= e_min + W - 1", B <= em + W - 1)
        if face % 2 == 1: check("(6) GP => skeleton <= W - 1", oS - em <= W - 1)


def tries(depth_bound, N=7):
    """all 2-adic tries with N leaves and internal node depths < depth_bound, as class sets (digits below a split set to 0)"""
    out = set()
    def rec(n, d0):
        # trees with n leaves whose root split is at depth >= d0; returns list of sets of classes relative to prefix 0
        if n == 1: return [frozenset([0])]
        res = []
        for d in range(d0, depth_bound):
            for k in range(1, n // 2 + 1):
                for A in rec(k, d + 1):
                    for B in rec(n - k, d + 1):
                        res.append(frozenset(A | {b + (1 << d) for b in B}))
                        if k != n - k: res.append(frozenset(B | {a + (1 << d) for a in A}))
        return res
    for T_ in rec(N, 0): out.add(tuple(sorted(T_)))
    return sorted(out)


def part6_trees(depth_bound):
    """Moore tree lemmas: a max-degree leaf sits in a cherry, and its cherry bound B_u <= e_min + W - 1 (B_u from the trie)"""
    for J in tries(depth_bound):
        deg = {a: sum(c(a, w) for w in J if w != a) for a in J}
        Mdeg = max(deg.values()); em = e_min(J); W = W_of(J)
        for xl in J:
            if deg[xl] != Mdeg: continue
            dsib = max(v2(w - xl) for w in J if w != xl)
            sibs = [w for w in J if w != xl and v2(w - xl) == dsib]
            check("(6) tries: a max-degree leaf sits in a cherry", len(sibs) == 1)
            R = [j for j in J if j not in (xl, sibs[0])]
            B = sum(wbar(J, a, b, xl, sibs[0]) for a, b in itertools.combinations(R, 2))
            check("(6) tries: cherry bound B_u <= e_min + W - 1", B <= em + W - 1)


# ---------------------------------------------------------------- (7) fold-native halves
def part7(configs):
    for J in configs:
        ys = [y(j) for j in J]
        H0 = H1 = 0
        for k, j in enumerate(J):
            Vk = V(ys[:k] + ys[k + 1:])
            H0 ^= mul(C(j), Vk); H1 ^= mul(Sn(j), Vk)
        S = S_of(J)
        check("(7) S V(J) = H0^2 + T H1^2", same(mul(S, V(ys)), mul(H0, H0) ^ mulT(mul(H1, H1))))
        eJ = e_of(J); em = e_min(J); W = W_of(J)
        o0, o1 = tord(H0), tord(H1)
        sk0 = 2 * o0 - eJ - em; sk1 = 2 * o1 + 1 - eJ - em
        sk = tord(S) - em
        check("(7) skeleton = min(sk0, sk1)", sk == min(sk0, sk1))
        check("(7) [M] sk0 even", sk0 % 2 == 0)
        check("(7) law on the samples", sk <= W - 1)
        if sk == W - 1:
            check("(7) [M] equality: sk0 >= W and sk1 = W - 1", sk0 >= W and sk1 == W - 1)


if __name__ == "__main__":
    t0 = time.time()
    rnd = random.Random(20261011)
    part1(rnd); part2(rnd); part3(rnd); part4(rnd)
    configs = [tree_config(rnd, M) for M in (5, 6) for _ in range(30)]
    eqs = [[0, 1, 2, 4, 8, 11, 28], [0, 2, 3, 16, 18, 24, 26], [0, 8, 9, 16, 20, 24, 27], [0, 1, 2, 3, 5, 6, 7]]
    part5(rnd, configs + eqs)
    part6(rnd, configs[:30] + eqs)
    part6_trees(7)
    part7(configs + eqs)
    for k in sorted(COUNT): print("%-80s %6d" % (k, COUNT[k]))
    print("ALL ASSERTS PASSED  %.0f s" % (time.time() - t0))
