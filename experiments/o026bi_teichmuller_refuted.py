"""O026 §71 -- TEICHMULLER AVOIDANCE IS FALSE, and what replaces it: the F9 leaf collapse,
the normal form of the Frobenius carry at 3, the halving criterion, and an exhaustive h = 32.

THE REFUTED STATEMENT (§70(d)).  "A sum G of n >= 2 roots of unity of mu_{2h} with pairwise
distinct residues mod h/2 (a QUARTER-LIFT) is never Teichmuller mod P3^2", equivalently
w(G) = e1 e2 - e3 not in P3.  FALSE: the first counterexamples appear at h = 32.

OBJECTS.  q0 = h/4, iota = zeta^{q0} (order 8), F9 = F3(iota), iota^2 + iota - 1 = 0;
{zeta^j}_{j<q0} is an F9-basis of F_{3^{h/2}}.  The LEAF of t is t mod q0; a quarter-lift meets
each leaf in at most 2 points, whose exponents differ by an ODD multiple of q0.
COLLAPSE LEMMA: 1 + iota^b is again in mu_8 for every odd b (1+iota = iota^7, 1+iota^3 = iota^5,
1+iota^5 = iota^2, 1+iota^7 = iota^6), so mod 3 a two-point leaf SUMS TO A ROOT OF UNITY.

WHAT THIS HARNESS ASSERTS
 (1) [X] the two orbit representatives at h = 32 are Teichmuller: w(G) in P3, G^q = G mod P3^2,
     e3(G) = e1(G)e2(G) mod P3, and the full-like word U (pair-free, p2 = 0, e1(U) = (1+i)G)
     has e3(U) in P3 but e3(U) != 0 -- and U is NOT PHASE.
 (2) the collapse lemma and the COLLAPSE IDENTITY  w(T) = w(T*) + sum_{2-point leaves} eps_j g_j^3
     (mod P3), T* the one-point-per-leaf "thin" lift, eps_j in {iota, iota^3} -- h = 16, 32, 64.
 (3) the halving law (exact over Z) and the criterion: w(T) in P3 iff both
     w(T_e) = -y a_e a_o^2  and  w(T_o) = -y^{-1} a_e^2 a_o  in F_{3^{h/4}}, y = zeta^2.
 (4) the finite input of the TWO-LEAF THEOREM: no 2-power root of unity outside mu_8 is a root of
     kappa2 X^3 + X^2 + X + kappa1 over F9, kappa_i in {0, iota, iota^3}.
 (5) EXHAUSTIVE at h = 32 (meet-in-the-middle over the halves): exactly 2048 Teichmuller
     quarter-lifts, two FREE orbits of 1024 = 64 * 16 under rotation x <3>, of sizes 16 and 13,
     and NONE of them is phase -- the deep-branch 3-adic law holds exhaustively at h = 32.
 (6) h = 64: recorded counterexamples verified exactly; none is phase.
Run: python3 experiments/o026bi_teichmuller_refuted.py     (~25 seconds)
"""
import os, sys, itertools, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026az_reverse_direction import negmul, mono, esym
rng = random.Random(71)

# ------------------------------------------------------------------ the ring Z[x]/(x^h+1)
def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def inP3(v, h):
    q = h // 4; Q = [np.array(v[i * q:(i + 1) * q]) for i in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
def inP3sq(v, h):
    gb = np.zeros(h, dtype=np.int64); gb[h // 2] += 1; gb[h // 4] -= 1; gb[0] -= 1
    y = negmul(v, gb, h)
    return (not (y % 3).any()) and inP3((y // 3) % 9, h)
def powmod9(F, e, h):
    r = np.zeros(h, dtype=np.int64); r[0] = 1; b = F % 9
    while e:
        if e & 1: r = negmul(r, b, h) % 9
        b = negmul(b, b, h) % 9; e >>= 1
    return r
def wcarry(pts, H):
    G = e1(pts, H); v = negmul(negmul(G, G, H), G, H) - sig3(pts, H)
    assert not (v % 3).any(); return v // 3
def wring(z, h):
    """w(z) = (z^3 - sigma3 z)/3 for a ring element z (sigma3 = x -> x^3)."""
    s3 = np.zeros(h, dtype=np.int64)
    for u, c in enumerate(z):
        if c: s3 = s3 + c * mono(3 * u, h)
    v = negmul(negmul(z, z, h), z, h) - s3
    assert not (v % 3).any(); return v // 3

# ------------------------------------------------------------------ (1) the counterexamples
REP32 = {16: [0, 1, 2, 3, 4, 6, 7, 8, 26, 30, 31, 41, 45, 53, 59, 60],
         13: [0, 1, 2, 3, 6, 8, 27, 37, 42, 45, 46, 57, 60]}
# quarter-lifts G at h = 64 found by randomized meet-in-the-middle (§71(b))
REP64 = [[11, 14, 19, 30, 33, 39, 40, 41, 47, 54, 58, 60, 61, 69, 81, 95, 100, 109, 112, 114, 121],
         [4, 6, 8, 9, 32, 39, 43, 46, 50, 52, 57, 61, 69, 76, 80, 87, 95, 97, 99, 111, 115, 118, 122, 124, 126],
         [2, 6, 18, 19, 21, 27, 30, 33, 44, 57, 63, 72, 77, 84, 92, 93, 96, 99, 100, 101, 105, 107, 111, 112, 113, 120, 122]]
def fulllike(G, h):
    """the full-like word U in Z/2h with p2(U) = 0 and e1(U) = (1+i) e1(G)."""
    U = []
    for t in G:
        s = t % (h // 2); k = ((t - s) // (h // 2)) % 4
        eps, epsp = {0: (1, 1), 1: (-1, 1), 2: (-1, -1), 3: (1, -1)}[k]
        U.append(s if eps > 0 else s + h)
        U.append((s + h // 2) if epsp > 0 else (s + h // 2) + h)
    return sorted(U)
def check_counterexample(G, h, tag):
    q = 3 ** (h // 2)
    assert len({t % (h // 2) for t in G}) == len(G), "not a quarter-lift"
    Gv = e1(G, h); w = wcarry(G, h)
    assert np.array_equal(w, negmul(Gv, esym(G, 2, h), h) - esym(G, 3, h))     # w = e1 e2 - e3
    assert inP3(w, h), (tag, "w not in P3")
    assert inP3sq((powmod9(Gv, q, h) - Gv) % 9, h), (tag, "G^q != G mod P3^2")
    assert inP3(esym(G, 3, h) - negmul(Gv, esym(G, 2, h), h), h)
    U = fulllike(G, h)
    assert len({u % h for u in U}) == len(U), "U not pair-free"
    assert not p2(U, h).any(), "U not full-like"
    assert np.array_equal(e1(U, h), negmul(mono(0, h) + mono(h // 2, h), Gv, h))
    e3U = esym(U, 3, h)
    assert inP3(e3U, h), (tag, "e3(U) not in P3")
    assert e3U.any(), (tag, "e3(U) = 0 -- that would break safety(3) itself")
    phase = not (e3U % 2).any()
    return phase, U
for n, G in sorted(REP32.items()):
    phase, U = check_counterexample(G, 32, "h=32 n=%d" % n)
    assert not phase
    print("(1) h = 32, n = %2d: G = %s is TEICHMULLER; |U| = %d, e3(U) in P3, e3(U) != 0, PHASE = %s"
          % (n, G, len(U), phase))
for G in REP64:
    phase, U = check_counterexample(G, 64, "h=64")
    assert not phase
print("(1) h = 64: %d recorded quarter-lifts are Teichmuller (n = %s); none is phase"
      % (len(REP64), [len(g) for g in REP64]))
print("(1) [X] SECTION 70(d) IS REFUTED: quarter-lifts CAN be Teichmuller mod P3^2.")

# ------------------------------------------------------------------ (2) the F9 leaf collapse
# 1 + iota^b = iota^{C[b]} for b odd;  a 2-point leaf {j+a q0, j+(a+b) q0} collapses mod 3 to the
# root of unity zeta^{tau}, tau = j + (a + C[b]) q0, and contributes w = eps * zeta^{3 tau},
# eps = iota^{E[b]}, E[b] = b - 2 C[b] in {1, 3}.
C = {1: 7, 3: 5, 5: 2, 7: 6}
E = {b: (b - 2 * C[b]) % 8 for b in C}
assert E == {1: 3, 3: 1, 5: 1, 7: 3}
def collapse(T, h):
    """(T*, [(j, eps exponent, tau)]) for the leaves of the quarter-lift T."""
    q0 = h // 4; leaves = {}
    for t in T: leaves.setdefault(t % q0, []).append(t % (2 * h))
    Tstar = []; extra = []
    for j, L in sorted(leaves.items()):
        assert len(L) <= 2
        if len(L) == 1:
            Tstar.append(L[0])
        else:
            t, tp = L; a = (t // q0) % 8; b = ((tp - t) // q0) % 8
            assert b % 2 == 1
            tau = (j + (a + C[b]) * q0) % (2 * h)
            Tstar.append(tau); extra.append((j, E[b], tau))
    return Tstar, extra
def rand_lift(h):
    q0 = h // 4; T = []
    for j in range(q0):
        r = rng.random()
        if r < .25: continue
        a = rng.randrange(8)
        if r < .6: T.append(j + a * q0)
        else:
            b = rng.choice([1, 3, 5, 7]); T += [j + a * q0, j + ((a + b) % 8) * q0]
    return sorted(T) if len(T) >= 2 else None
for h in (16, 32, 64):
    q0 = h // 4
    # the collapse lemma itself, inside the ring: (1 + zeta^{b q0}) = zeta^{C[b] q0} mod P3
    for b in (1, 3, 5, 7):
        assert inP3(mono(0, h) + mono(b * q0, h) - mono(C[b] * q0, h), h)
    n = 0
    for _ in range(120):
        T = rand_lift(h)
        if T is None: continue
        Tstar, extra = collapse(T, h)
        assert len({t % q0 for t in Tstar}) == len(Tstar)
        v = wcarry(T, h) - wcarry(Tstar, h) if len(Tstar) >= 2 else wcarry(T, h)
        for j, e, tau in extra: v = v - mono(e * q0 + 3 * tau, h)
        assert inP3(v, h), (h, T)
        n += 1
    print("(2) h = %2d: collapse lemma 1 + iota^b = iota^%s, and the collapse identity "
          "w(T) = w(T*) + sum eps_j zeta^{3 tau_j} (mod P3) on %d random quarter-lifts" % (h, C, n))

# ------------------------------------------------------------------ (3) the halving law
def halves(T, h):
    Ge = sum((mono(t, h) for t in T if t % 2 == 0), np.zeros(h, dtype=np.int64))
    Go = sum((mono(t - 1, h) for t in T if t % 2), np.zeros(h, dtype=np.int64))
    return Ge, Go
for h in (16, 32, 64):
    n = 0; both = 0
    for _ in range(80):
        T = rand_lift(h)
        if T is None: continue
        Ge, Go = halves(T, h); z, z2, z3 = mono(1, h), mono(2, h), mono(3, h)
        rhs = (wring(Ge, h) + negmul(z3, wring(Go, h), h)
               + negmul(z, negmul(negmul(Ge, Ge, h), Go, h), h)
               + negmul(z2, negmul(Ge, negmul(Go, Go, h), h), h))
        assert np.array_equal(wcarry(T, h), rhs)                     # EXACT over Z
        A = wring(Ge, h) + negmul(z2, negmul(Ge, negmul(Go, Go, h), h), h)
        B = negmul(z2, wring(Go, h), h) + negmul(negmul(Ge, Ge, h), Go, h)
        assert inP3(wcarry(T, h), h) == (inP3(A, h) and inP3(B, h))
        n += 1
    print("(3) h = %2d: the halving law is exact over Z, and w(T) in P3 iff both halves' "
          "equations hold, on %d random quarter-lifts" % (h, n))

# ------------------------------------------------------------------ a small F_{3^d} (d = h/2)
class F3d:
    """F_{3^{h/2}} = F3[x]/(x^{h/2} + x^{h/4} - 1), zeta -> x; elements are base-3 packed ints."""
    def __init__(self, h):
        self.h = h; self.d = d = h // 2; self.q = 3 ** d; self.qh = h // 4; self.n = self.q - 1
        self.p3 = [3 ** i for i in range(d + 1)]
        def dig(a): return [(a // self.p3[i]) % 3 for i in range(d)]
        def frm(ds): return sum((c % 3) * self.p3[i] for i, c in enumerate(ds))
        self.dig, self.frm = dig, frm
        def mulx(a):
            ds = dig(a); top = ds[-1]; ds = [0] + ds[:-1]
            if top: ds[0] = (ds[0] + top) % 3; ds[self.qh] = (ds[self.qh] - top) % 3
            return frm(ds)
        def smul(a, b):
            res = 0; cur = a
            for c in dig(b):
                for _ in range(c): res = frm([(x + y) for x, y in zip(dig(res), dig(cur))])
                cur = mulx(cur)
            return res
        self.mulx = mulx
        m = self.n; fac = set(); p = 2
        while p * p <= m:
            while m % p == 0: fac.add(p); m //= p
            p += 1
        if m > 1: fac.add(m)
        def pw(a, e):
            r = 1; b = a
            while e:
                if e & 1: r = smul(r, b)
                b = smul(b, b); e >>= 1
            return r
        g = next(c for c in range(2, self.q) if all(pw(c, self.n // f) != 1 for f in fac))
        self.exp = [0] * (2 * self.n); self.log = [None] * self.q; cur = 1
        for i in range(self.n):
            self.exp[i] = cur; self.log[cur] = i; cur = smul(cur, g)
        assert cur == 1
        for i in range(self.n, 2 * self.n): self.exp[i] = self.exp[i - self.n]
        self._tables()
    def _tables(self):
        d = self.d; k = (d + 1) // 2; self.M = M = 3 ** k
        def blk(m):
            T = [[0] * m for _ in range(m)]
            for a in range(m):
                for b in range(m):
                    s_ = 0; p = 1; x, y = a, b
                    while x or y:
                        s_ += ((x % 3 + y % 3) % 3) * p; x //= 3; y //= 3; p *= 3
                    T[a][b] = s_
            return T
        self.A0 = blk(M); self.A1 = blk(3 ** (d - k))
        self.NEG = [self.frm([-x for x in self.dig(a)]) for a in range(self.q)]
    def add(self, a, b):
        M = self.M
        return self.A0[a % M][b % M] + M * self.A1[a // M][b // M]
    def neg(self, a): return self.NEG[a]
    def mul(self, a, b): return 0 if not (a and b) else self.exp[self.log[a] + self.log[b]]
    def inv(self, a): return self.exp[(self.n - self.log[a]) % self.n]
    def div(self, a, b): return self.mul(a, self.inv(b))
    def powe(self, a, e): return 0 if not a else self.exp[(self.log[a] * e) % self.n]
    def chi(self, a): return 0 if not a else (1 if self.log[a] % 2 == 0 else -1)
    def zeta(self, t):
        r = 1
        for _ in range(t % (2 * self.h)): r = self.mulx(r)
        return r

# ------------------------------------------------------------------ (4) the two-leaf theorem
# A quarter-lift meeting at most TWO leaves has, after the collapse, Omega/v1^3 =
# kappa2 s^3 + s^2 + s + kappa1 with s = v2/v1 in mu_{2h} \ mu_8 and kappa_i in {0, iota, iota^3}.
# Roots of a cubic over F9 lie in F9, F81 or F729; the 2-power roots of unity there are
# mu_8, mu_16, mu_8 (v2(3^2-1) = 3, v2(3^4-1) = 4, v2(3^6-1) = 3).  So it is enough to rule out
# the eight PRIMITIVE 16th roots of unity, which live in F81.
for e, v in ((2, 3), (4, 4), (6, 3)):
    n = 3 ** e - 1; assert (n & -n).bit_length() - 1 == v
F81 = F3d(8); iot81 = F81.zeta(2)
assert F81.powe(iot81, 8) == 1 and F81.powe(iot81, 4) != 1
KAP = [0, F81.powe(iot81, 1), F81.powe(iot81, 3)]
bad = 0
for k1 in KAP:
    for k2 in KAP:
        for d in range(1, 16, 2):                       # s = zeta_16^d, primitive
            s = F81.zeta(d)
            v = F81.add(F81.add(F81.mul(k2, F81.powe(s, 3)), F81.powe(s, 2)), F81.add(s, k1))
            bad += (v == 0)
assert bad == 0
print("(4) two-leaf theorem: 0 of the 8 primitive 16th roots of unity is a root of "
      "kappa2 X^3 + X^2 + X + kappa1 over F9 (9 coefficient pairs) -- so a quarter-lift meeting "
      "at most 2 leaves is never Teichmuller, at EVERY conductor")
for h in (16, 32, 64):
    q0 = h // 4; n = 0
    for _ in range(300):
        j1, j2 = rng.sample(range(q0), 2); T = []
        for j in (j1, j2):
            a = rng.randrange(8)
            if rng.random() < .5: T.append(j + a * q0)
            else:
                b = rng.choice([1, 3, 5, 7]); T += [j + a * q0, j + ((a + b) % 8) * q0]
        assert not inP3(wcarry(sorted(T), h), h)
        n += 1
    print("(4) h = %2d: %d random two-leaf quarter-lifts, none Teichmuller" % (h, n))
# the THREE-leaf theorem (induction on h through the halving criterion, base = the two-leaf case)
for h in (16, 32, 64):
    q0 = h // 4; n = 0
    for _ in range(300):
        T = []
        for j in rng.sample(range(q0), 3):
            a = rng.randrange(8)
            if rng.random() < .5: T.append(j + a * q0)
            else:
                b = rng.choice([1, 3, 5, 7]); T += [j + a * q0, j + ((a + b) % 8) * q0]
        assert not inP3(wcarry(sorted(T), h), h)
        n += 1
    print("(4) h = %2d: %d random three-leaf quarter-lifts, none Teichmuller" % (h, n))

# ------------------------------------------------------------------ (5) EXHAUSTIVE at h = 32
# The halving criterion (3) turns the level-q0 search into a MEET-IN-THE-MIDDLE over level-Q
# instances, Q = q0/2.  A level-Q instance is (alpha, kappa): alpha in F_{3^{2Q}}^* arbitrary
# (its F9-coordinates in the basis {y^j} are the gamma_j, and supp(alpha) is the leaf set), and
# kappa_j in {0, iota, iota^3} on the support.  Omega(alpha, kappa) = Omega_0(alpha) +
# iota * sum_j c_j [phi(alpha)]_{3j} y^{3j}, c_j in {0, 1, i}; and w(T) in P3 iff
# Omega_e = -y alpha_e alpha_o^2  and  Omega_o = -y^{-1} alpha_e^2 alpha_o.
def mitm_exhaustive(Q):
    F = F3d(4 * Q); y = F.zeta(1); iot = F.zeta(Q); I = F.powe(iot, 2)
    def co(z):
        d = F.dig(z); return [d[j] + 3 * d[Q + j] for j in range(Q)]
    def fr(cs):
        ds = [0] * (2 * Q)
        for j, c in enumerate(cs): ds[j] = c % 3; ds[Q + j] = c // 3
        return F.frm(ds)
    def f9(c): return fr([c] + [0] * (Q - 1))
    OM0 = {}; SUP = {}; PHI = {}
    for a in range(1, F.q):
        cs = co(a); J = [j for j in range(Q) if cs[j]]
        e_1 = e_2 = e_3 = 0
        for j in J:
            v = F.mul(f9(cs[j]), F.powe(y, j))
            e_3 = F.add(e_3, F.mul(e_2, v)); e_2 = F.add(e_2, F.mul(e_1, v)); e_1 = F.add(e_1, v)
        assert e_1 == a
        OM0[a] = F.add(F.mul(e_1, e_2), F.neg(e_3)); SUP[a] = J; PHI[a] = co(F.powe(a, 3))
    def kap_for(a, Om):
        d = F.add(Om, F.neg(OM0[a])); d = F.div(d, iot) if d else 0
        dc = co(d); pc = PHI[a]; res = {}; idx = {(3 * j) % Q: j for j in SUP[a]}
        for c in range(Q):
            if dc[c] == 0:
                if c in idx: res[idx[c]] = None
                continue
            if c not in idx: return None
            r = F.div(f9(dc[c]), f9(pc[c]))
            if r == 1: res[idx[c]] = 1
            elif r == I: res[idx[c]] = 3
            else: return None
        for j in SUP[a]: res.setdefault(j, None)
        return res
    def pts(q0, leaf, g, k):
        if k is None: return [leaf + (g % 8) * q0]
        b = {3: 1, 1: 3}[k]; a = (g - C[b]) % 8
        return [leaf + a * q0, leaf + ((a + b) % 8) * q0]
    gexp = {F.powe(iot, k): k for k in range(8)}
    nyi = F.neg(F.inv(y)); h = 8 * Q; q0 = 2 * Q; hits = set()
    for ae in range(1, F.q):
        J = SUP[ae]; pc = PHI[ae]
        for cs in itertools.product([None, 1, I], repeat=len(J)):
            Om = OM0[ae]; ke = {}
            for j, c in zip(J, cs):
                ke[j] = None if c is None else (1 if c == 1 else 3)
                if c is None: continue
                cc = (3 * j) % Q
                Om = F.add(Om, F.mul(iot, F.mul(c, F.mul(f9(pc[cc]), F.powe(y, cc)))))
            if Om == 0: continue
            t = F.div(F.neg(Om), F.mul(y, ae))
            if F.chi(t) != 1: continue
            ao0 = F.exp[F.log[t] // 2]
            for ao in (ao0, F.neg(ao0)):
                ko = kap_for(ao, F.mul(nyi, F.mul(F.powe(ae, 2), ao)))
                if ko is None: continue
                ce = co(ae); cb = co(ao); T = []
                for j in range(Q):
                    if ce[j]: T += pts(q0, 2 * j, gexp[f9(ce[j])], ke.get(j))
                    if cb[j]: T += pts(q0, 2 * j + 1, gexp[f9(cb[j])], ko.get(j))
                hits.add(frozenset(x % (2 * h) for x in T))
    return h, hits
def ek2(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
h32, hits = mitm_exhaustive(4)
assert h32 == 32 and len(hits) == 2048, len(hits)
GRP = [(u, c) for u in [pow(3, k, 64) for k in range(16)] for c in range(64)]
orbits = []; seen = set()
for T in sorted(hits, key=sorted):
    if T in seen: continue
    orb = {frozenset((u * t + c) % 64 for t in T) for u, c in GRP}
    assert orb <= hits
    seen |= orb; orbits.append((sorted(T), len(orb)))
assert len(orbits) == 2 and all(sz == 1024 for _, sz in orbits)
assert sorted(len(r) for r, _ in orbits) == [13, 16]
assert min(len({t % 8 for t in T}) for T in hits) == 7          # every counterexample uses >= 7 leaves
phase = 0
for T in hits:
    Sbar = sorted({t % 16 for t in T}); S = sorted(Sbar + [s + 16 for s in Sbar])   # pi^{-1} in Z/h
    if ek2(S, 3, 32) == 0: phase += 1
assert phase == 0
for T in list(hits)[:12]:                       # cross-check the mod-2 test against e3(U) itself
    U = fulllike(sorted(T), 32); Sb = sorted({t % 16 for t in T})
    assert (ek2(sorted(Sb + [s + 16 for s in Sb]), 3, 32) == 0) == (not (esym(U, 3, 32) % 2).any())
for rep, sz in orbits:
    assert frozenset(rep) in hits and sorted(REP32[len(rep)]) in ([sorted(r) for r, _ in orbits])
# THE SIEVE.  For a full-like word U with quarter-lift G:  p2(U) = 0 gives e2 = e1^2/2, so Newton
# reads 3 e3(U) = sigma3(e1 U) + e1(U)^3 / 2, and with e1(U) = (1+i)G, (1+i)^3 = -2(1-i):
#        e3(U) = 0   <=>   sigma3(G) = G^3   <=>   w(G) = 0 OVER Z.
# So safety(3) on the deep branch is "w(G) != 0", and w(G) = 0 forces w(G) in P3: the 2048
# Teichmuller quarter-lifts are the ONLY candidates at h = 32.
for T in list(hits)[:60]:
    G = sorted(T); U = fulllike(G, 32)
    F = e1(U, 32); F3 = negmul(negmul(F, F, 32), F, 32)
    assert not (F3 % 2).any()
    assert np.array_equal(3 * esym(U, 3, 32), sig3(U, 32) + F3 // 2)      # the Newton identity
    assert (not esym(U, 3, 32).any()) == (not wcarry(G, 32).any())        # e3(U) = 0 <=> w(G) = 0
nz = sum(1 for T in hits if wcarry(sorted(T), 32).any())
assert nz == len(hits)
print("(5)   the SIEVE: e3(full-like U) = 0 iff w(G) = 0 over Z, so only Teichmuller quarter-lifts")
print("(5)   can be unsafe -- and all %d of them have w(G) != 0.  Independent exhaustive proof of" % nz)
print("(5)   SAFETY(3) ON THE DEEP BRANCH AT h = 32; and with the two-/three-leaf theorems (4),")
print("(5)   safety(3) holds on every deep-branch word whose quarter-lift uses <= 3 leaves, at")
print("(5)   EVERY conductor.")
print("(5) h = 32 EXHAUSTIVE: exactly %d Teichmuller quarter-lifts = 2 FREE orbits of 1024 = 64*16 "
      "(rotation x <3>), of sizes 13 and 16, all with >= 7 leaves, and NONE is phase." % len(hits))
print("(5)   => the DEEP-BRANCH 3-ADIC LAW holds exhaustively at h = 32: no full-like phase word "
      "has e3 in P3.  (Section 70 had it exhaustively only at h <= 16.)")
print("Safety(3) is not proved; the prize is not proved.")
