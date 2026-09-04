"""O026 §72 -- THE 3-ADIC UNIT LAW IS FALSE: a PHASE word at h = 64 with e3 in P3.

§61(c) conjectured that every phase word (pair-free T in Z/2h with e3(T) = 0 mod 2, |T| >= 3) has
e1, e2, e3 outside the prime P3 above 3; §66(a) restated the e3 clause as "the kill target
t = e3/2 has a UNIT LEAF at 3"; its e3 clause alone would imply safety(3) (§61(a), the
prime-choice principle).  THIS IS FALSE.  The witness below is a phase word at h = 64 with
e3 in P3 -- so every leaf coordinate C_j of e3 lies in the prime of Z[zeta_8] above 3, and the
kill target has NO unit leaf.  e3 != 0, so safety(3) itself is untouched: what dies is the route.

The witness is FULL-LIKE (p2 = 0), so §71(c)'s corrected deep-branch conjecture -- "no quarter-lift
of a PHASE shadow is Teichmuller" -- is refuted too: the deep-branch 3-adic law is exhaustively
TRUE at h = 32 (§71(b)) and FALSE at h = 64.

TOOL.  With A the even half (points eps_s y^{s/2}) and B the odd half (points eps_s y^{(s-1)/2}),
both in mu_h, and y = zeta^2:   e3(T) = [e3(A) + y a e2(B)] + zeta [e2(A) b + y e3(B)],
a = e1(A), b = e1(B); {1, zeta} is an F_{3^{h/4}}-basis, so e3(T) in P3 iff BOTH brackets vanish.
That decides all 2^|S| sign words of a shadow from 2^|S_e| + 2^|S_o| half-words.

WHAT THIS HARNESS ASSERTS
 (1) [X] the h = 64 witness: pair-free, mass 62 = 2 mod 4, PHASE, e3 in P3, e3 != 0, e1, e2 not in
     P3; shadow = Z/64 minus one antipodal pair, hence p2 = 0 (full-like) and the associated
     quarter-lift is Teichmuller -- refuting §61(c), §66(a)'s unit-leaf law and §71(c).
 (2) the half-split criterion agrees with the direct P3 test, word by word, at h = 16 and 32.
 (3) EXHAUSTIVE: all 156,160 phase words at h = 16 and all 20,645,233,664 at h = 32 have
     e3 outside P3 -- so the law is true at h <= 32 and false at h = 64.
Run: python3 experiments/o026bj_three_adic_refuted.py     (~55 minutes; FAST=1 does h <= 16 only)
"""
import os, sys, itertools, time
import numpy as np
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026az_reverse_direction import negmul, mono, esym
from o026_radial_escape import phase_shadows

def e1(pts, H): return sum((mono(t, H) for t in pts), np.zeros(H, dtype=np.int64))
def p2(pts, H): return sum((mono(2 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def sig3(pts, H): return sum((mono(3 * t, H) for t in pts), np.zeros(H, dtype=np.int64))
def inP3(v, h):
    q = h // 4; Q = [np.array(v[i * q:(i + 1) * q]) for i in range(4)]
    return not ((Q[0] + Q[2] - Q[3]) % 3).any() and not ((Q[1] - Q[2] - Q[3]) % 3).any()
def leaf_in_P(v, h, j):
    """C_j = sum_{i<4} v[j+i q0] iota^i lies in the prime of Z[zeta_8] above 3?"""
    q = h // 4; c = [int(v[j + i * q]) for i in range(4)]
    return (c[0] + c[2] - c[3]) % 3 == 0 and (c[1] - c[2] - c[3]) % 3 == 0

# ------------------------------------------------------------------ (1) the witness
h = 64
U = [0, 1, 3, 5, 6, 7, 8, 11, 13, 14, 15, 16, 20, 21, 24, 25, 26, 27, 28, 29, 30, 32, 33, 34, 36,
     37, 38, 39, 40, 43, 46, 50, 51, 52, 53, 55, 56, 57, 58, 60, 62, 66, 68, 73, 74, 76, 82, 83,
     86, 87, 95, 99, 105, 106, 108, 109, 111, 112, 118, 123, 125, 127]
assert len(U) == 62 and len({u % h for u in U}) == len(U)              # pair-free
assert len(U) % 4 == 2                                                  # the mass law (§57 M1)
S = sorted({u % h for u in U}); miss = sorted(set(range(h)) - set(S))
assert miss == [17, 49] and miss[1] - miss[0] == h // 2                 # full circle minus a pair
assert not p2(U, h).any()                                               # full-like
e3 = esym(U, 3, h)
assert not (e3 % 2).any(), "not phase"
assert inP3(e3, h), "e3 not in P3"
assert e3.any(), "e3 = 0 -- that would break safety(3) itself"
assert not inP3(e1(U, h), h) and not inP3(esym(U, 2, h), h)
assert all(leaf_in_P(e3, h, j) for j in range(h // 4))                  # NO unit leaf at 3
# the quarter-lift: e1(U) = (1+i) G, and G is Teichmuller mod P3^2
Gv = negmul(e1(U, h), mono(0, h) - mono(h // 2, h), h)
assert not (Gv % 2).any(); Gv //= 2
G = sorted((u if c > 0 else u + h) for u, c in enumerate(Gv) if c)
assert np.array_equal(e1(G, h), Gv) and len({t % (h // 2) for t in G}) == len(G)
w = negmul(negmul(Gv, Gv, h), Gv, h) - sig3(G, h); assert not (w % 3).any(); w //= 3
assert np.array_equal(w, negmul(Gv, esym(G, 2, h), h) - esym(G, 3, h))
assert inP3(w, h)
print("(1) [X] h = 64: a PHASE word with e3 in P3.")
print("      U (62 points, pair-free, mass = 2 mod 4) = %s" % U)
print("      shadow = Z/64 minus the antipodal pair {17, 49}; p2 = 0 (full-like);")
print("      e3(U) in P3 and e3(U) != 0; e1, e2 not in P3; ALL 16 leaf coordinates of e3 lie in")
print("      the prime of Z[zeta_8] above 3 -- the kill target has NO unit leaf.")
print("      the quarter-lift G = %s" % G)
print("      is Teichmuller mod P3^2, so §71(c)'s phase-restricted conjecture is refuted too.")
print("(1) => §61(c) (the 3-adic unit law), §66(a)'s unit-leaf law and the prime-choice route at")
print("      the prime 3 are CLOSED.  Safety(3) is untouched: e3 != 0.")

# ------------------------------------------------------------------ a small F_{3^d}
class F3d:
    """F_{3^{n/2}} = F3[x]/(x^{n/2} + x^{n/4} - 1), zeta -> x, packed base 3."""
    def __init__(self, n):
        self.n_ = n; self.d = d = n // 2; self.q = 3 ** d; self.qh = n // 4; self.ord = self.q - 1
        self.p3 = [3 ** i for i in range(d + 1)]
        dig = lambda a: [(a // self.p3[i]) % 3 for i in range(d)]
        frm = lambda ds: sum((c % 3) * self.p3[i] for i, c in enumerate(ds))
        self.dig, self.frm = dig, frm
        def mulx(a):
            ds = dig(a); top = ds[-1]; ds = [0] + ds[:-1]
            if top: ds[0] = (ds[0] + top) % 3; ds[self.qh] = (ds[self.qh] - top) % 3
            return frm(ds)
        def smul(a, b):
            res = 0; cur = a
            for c in dig(b):
                for _ in range(c): res = frm([x + y for x, y in zip(dig(res), dig(cur))])
                cur = mulx(cur)
            return res
        self.mulx = mulx
        m = self.ord; fac = set(); p = 2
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
        g = next(c for c in range(2, self.q) if all(pw(c, self.ord // f) != 1 for f in fac))
        self.exp = [0] * (2 * self.ord); self.log = [None] * self.q; cur = 1
        for i in range(self.ord):
            self.exp[i] = cur; self.log[cur] = i; cur = smul(cur, g)
        for i in range(self.ord, 2 * self.ord): self.exp[i] = self.exp[i - self.ord]
    def add(self, a, b): return self.frm([x + y for x, y in zip(self.dig(a), self.dig(b))])
    def neg(self, a): return self.frm([-x for x in self.dig(a)])
    def mul(self, a, b): return 0 if not (a and b) else self.exp[self.log[a] + self.log[b]]
    def inv(self, a): return self.exp[(self.ord - self.log[a]) % self.ord]
    def div(self, a, b): return self.mul(a, self.inv(b))
    def powe(self, a, e): return 0 if not a else self.exp[(self.log[a] * e) % self.ord]
    def zeta(self, t):
        r = 1
        for _ in range(t % (2 * self.n_)): r = self.mulx(r)
        return r

# ------------------------------------------------------------------ (2) the split criterion
def half_triples(F, y, idx, shift, mask, key):
    e_1 = e_2 = e_3 = 0
    for s in idx:
        x = F.powe(y, (s - shift) // 2)
        if mask >> key[s] & 1: x = F.neg(x)
        e_3 = F.add(e_3, F.mul(e_2, x)); e_2 = F.add(e_2, F.mul(e_1, x)); e_1 = F.add(e_1, x)
    return e_1, e_2, e_3
for hh in (16, 32):
    F = F3d(hh // 2); y = F.zeta(1)
    assert F.powe(y, hh) == 1 and F.powe(y, hh // 2) != 1
    n = 0
    for Sh in [S for S in phase_shadows(hh) if len(S) <= 10][:6]:
        key = {s: k for k, s in enumerate(Sh)}
        Se = [s for s in Sh if s % 2 == 0]; So = [s for s in Sh if s % 2]
        for mask in range(1 << len(Sh)):
            T = [s + hh * (mask >> key[s] & 1) for s in Sh]
            a, e2a, e3a = half_triples(F, y, Se, 0, mask, key)
            b, e2b, e3b = half_triples(F, y, So, 1, mask, key)
            ok = (F.add(e3a, F.mul(y, F.mul(a, e2b))) == 0 and
                  F.add(F.mul(e2a, b), F.mul(y, e3b)) == 0)
            assert ok == inP3(esym(T, 3, hh), hh)
            n += 1
    print("(2) h = %2d: the half-split criterion agrees with the direct P3 test on %d words" % (hh, n))

# ------------------------------------------------------------------ (3) exhaustive at h <= 32
def sweep(hh, shadows):
    F = F3d(hh // 2); y = F.zeta(1); zeros = 0; words = 0; t0 = time.time()
    for Sh in shadows:
        Se = [s for s in Sh if s % 2 == 0]; So = [s for s in Sh if s % 2]
        def half(idx, shift):
            base = [F.powe(y, (s - shift) // 2) for s in idx]; out = []
            for mask in range(1 << len(idx)):
                e_1 = e_2 = e_3 = 0
                for k, v in enumerate(base):
                    x = F.neg(v) if mask >> k & 1 else v
                    e_3 = F.add(e_3, F.mul(e_2, x)); e_2 = F.add(e_2, F.mul(e_1, x)); e_1 = F.add(e_1, x)
                out.append((e_1, e_2, e_3))
            return out
        DA = half(Se, 0); DB = half(So, 1)
        byE2 = defaultdict(list); byRat = defaultdict(list)
        for (b, e2b, e3b) in DB:
            byE2[e2b].append((b, e3b))
            byRat[('z', e3b == 0) if b == 0 else ('r', F.div(e3b, b))].append((b, e2b, e3b))
        for (a, e2a, e3a) in DA:
            if a:
                for (b, e3b) in byE2.get(F.div(F.neg(e3a), F.mul(y, a)), ()):
                    if F.add(F.mul(e2a, b), F.mul(y, e3b)) == 0: zeros += 1
            elif e3a == 0:
                zeros += len(byRat.get(('z', True), ()))
                if e2a:
                    zeros += len(byRat.get(('r', F.div(F.neg(e2a), y)), ()))
                else:
                    for k, lst in byRat.items():
                        if k[0] == 'r': zeros += sum(1 for (b, e2b, e3b) in lst if e3b == 0)
        words += 1 << len(Sh)
    return words, zeros, time.time() - t0
P16 = phase_shadows(16); assert sum(2 ** len(S) for S in P16) == 156160
w16, z16, t16 = sweep(16, P16); assert z16 == 0
print("(3) h = 16 EXHAUSTIVE: %d phase words, %d with e3 in P3   [%.1fs]  (reproduces §61)" % (w16, z16, t16))
if os.environ.get("FAST"):
    print("(3) h = 32 skipped (FAST=1)")
else:
    P32 = phase_shadows(32)
    w32, z32, t32 = sweep(32, P32)
    assert w32 == 20645233664 and z32 == 0
    print("(3) h = 32 EXHAUSTIVE: %d shadows, %d phase words, %d with e3 in P3   [%.0fs]"
          % (len(P32), w32, z32, t32))
    print("(3) => the 3-adic unit law is TRUE at h <= 32 and FALSE at h = 64.")
print("Safety(3) is not proved; the prize is not proved.")
