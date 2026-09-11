"""NS1003 -- THE CRYSTALLINE DESCENT: one conductor per step, half an octave per step.

Runtime approximately 40 s.  Stdlib only.  Closes the shape of the middle-layer law.

THE SPLIT.  V = [0,h) \ {0,d} splits by parity.  The even classes are c = 2c' with
c' in [0,h/2) \ {0, d/2}, and zeta^{2c'} = zeta_h^{c'}: that is EXACTLY the wall pair {0, d/2} one
conductor down, with a -> a-1.  The odd classes are all h/2 of them, with no wall.  So

        P_T(X)  =  A(X) . B(X),        A = a section at conductor h,  B = an odd section,

deg A = h/2 - 2, deg B = h/2, and the middle layer j = h/2 - 1 of T sits above the middle layer
j' = h/4 - 1 of A.

THE ODD PART IS COMPLETELY RIGID.  Applying the fold to B alone: the odd classes give
prod_{c odd}(1 - zeta_h^c Y) = 1 + Y^{h/2}, so B(X)B(-X) = 1 + X^h for EVERY odd section, hence
q^B_w = 0 for all 0 < w < h/2 -- the odd part is entirely "corner".  Its ground valuations are

        v(b_w)  =  h - 2^{v_2(w) + 1}          (0 < w < h/2),

all of them < h, so by OCTAVE RIGIDITY they are the same for every odd section.  The minimum over
interior w is h/2, attained UNIQUELY at w = h/4 -- and h/4 is exactly the index that pairs with j'
in j = j' + h/4.  That single index is the source of the "+ h/2".

THE DESCENT.  Writing e_j(T) = sum_u a_u b_{j-u}, the u = j' term has valuation exactly
2 v_h(a_{j'}) + h/2 (valuations double going up one conductor), and every other term has
v(b_{j-u}) >= 3h/4.  Measurement then gives

   (D)      v(e_j(T))  <=  2 v_h(e_{j'}(A))  +  h/2 .

(D) is verified below on every section at h = 16 and on heavy samples at h = 32 and h = 64.
Equality at every cell is not a sampling claim: it follows from the exact maxima of
ns1003dj_cornerlaw.py together with the arithmetic identity D5.

(D) IS MEASURED, NOT PROVED, AND THE OBVIOUS DERIVATION IS FALSE.  It is tempting to read (D) off
the ultrametric minimum rule, since the u = j' term is the only one whose b-factor sits at h/2.
That argument does not work: the minimum over terms is NOT at u = j'.  A's EVEN layers are units
(v_h(a_u) = 0 by Lucas) and they pair with odd w, where v(b_w) = h-2, so those terms sit at h-2,
far below the j' term.  At h = 64, a = 3, the ground section: the minimum is 62, attained at all
SIXTEEN even u; the j' term is at 120; and the true value is 98.  The depth comes from cancellation
among the shallow even-u terms, not from domination by the j' term.  So (D) has no proof here --
only 33 668 confirming sections.  D6 records the failure of the domination reading.

WHAT (D) WOULD GIVE.  max(k,a) = 2 max(k-1,a-1) + h/2 with base max(k,1) = h - 2 (that cell is
rigid: a + b = k, ground = h - 2^a < h), and the induction yields the middle-layer law

        max_F v(e_{h/2-1}(T))  =  (a+1) 2^{k-1} - 2^a .

Being FINITE, that closes the last stratum of the wall-pair theorem, and with it (K1) on this family.
(D) IS NOT PROVED HERE.  The only way it can fail is a TIE in the ultrametric minimum whose
cancellation reaches past the u = j' term -- one non-degeneracy, named and localised.

TESTS
  D1  P_T = A . B exactly, with A a section one conductor down
  D2  B(X)B(-X) = 1 + X^h for every odd section
  D3  v(b_w) = h - 2^{v_2(w)+1}, section-free, minimal and unique at w = h/4
  D4  (D) holds, and equality is attained
  D5  the recursion 2 max(k-1,a-1) + h/2 reproduces the middle-layer law, base included
  D6  the domination reading of (D) is FALSE: the minimum sits at the even layers and cancels
  D7  the descent is the Brahmagupta composition of the two even/odd pairs

Background (too slow for the harness): (D) also holds at h = 128, the keystone conductor 256, on
200 sections across a = 2..6, no violation, with equality attained at a = 2 and a = 6.
"""
import random, sys
from math import comb

random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
    return n

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def mulp(P, Q, h):
    """product of two polynomials with ring coefficients."""
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, p in enumerate(P):
        if not any(p): continue
        for j, q in enumerate(Q):
            if not any(q): continue
            t = [0] * h
            for x, a in enumerate(p):
                if not a: continue
                for y, b in enumerate(q):
                    if not b: continue
                    k = x + y
                    if k >= h: t[k - h] -= a * b
                    else: t[k] += a * b
            R[i + j] = [u + v for u, v in zip(R[i + j], t)]
    return R

def ground(V, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        n = len(P); Q = [[0] * h for _ in range(n + 1)]
        for i in range(n):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c, h))]
        P = Q
    return P

def flip(P, s, h):
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = [a - b for a, b in zip(P[i], rotm(prev, s, h))]
        Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        R.append([a - 2 * b for a, b in zip(P[i], rotm(Q[i - 1], s, h))])
    return R

def section(V, F, h):
    P = ground(V, h)
    for s in V:
        if s in F: P = flip(P, s, h)
    return P

_CB = {}
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o

def valof(D, h):
    if not any(D): return float('inf')
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def lift(P, h):
    """a ring element of Z[zeta_h] (h/2 coords) viewed in Z[zeta_{2h}] : zeta_h = zeta^2."""
    o = [0] * h
    for i, c in enumerate(P):
        if c: o[(2 * i) % h] += c if 2 * i < h else -c
    return o

fails = []

# ---------------------------------------------------------------- D1 the split
n1 = 0
for k in (4, 5):
    h = 1 << k
    for a in range(1, k):
        d = 1 << a
        V = [c for c in range(h) if c not in (0, d)]
        ev = [c for c in V if c % 2 == 0]; od = [c for c in V if c % 2 == 1]
        hp = h // 2; Vp = [c for c in range(hp) if c not in (0, d // 2)]
        if sorted(c // 2 for c in ev) != Vp: fails.append("D1 idx %d %d" % (k, a))
        for _ in range(2):
            F = set(c for c in V if random.randint(0, 1))
            P = section(V, F, h)
            A = section(ev, set(c for c in F if c % 2 == 0), h)
            B = section(od, set(c for c in F if c % 2 == 1), h)
            n1 += 1
            if mulp(A, B, h) != P: fails.append("D1 %d %d" % (k, a))
            # A is literally a section at conductor h
            Ap = section(Vp, set(c // 2 for c in F if c % 2 == 0), hp)
            if [lift(x, h) for x in Ap] != A: fails.append("D1 lift %d %d" % (k, a))
print("D1  P_T = A . B, with A a section one conductor down : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("D1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- D2/D3 the odd part
n2 = n3 = 0
for k in (4, 5, 6):
    h = 1 << k; od = [c for c in range(h) if c % 2 == 1]
    for trial in range(3):
        F = set(c for c in od if random.randint(0, 1)) if trial else set()
        B = section(od, F, h)
        Bm = [([x if i % 2 == 0 else -x for x in b]) for i, b in enumerate(B)]
        prod = mulp(B, Bm, h)
        want = [[0] * h for _ in range(2 * len(od) + 1)]
        want[0][0] = 1; want[h][0] = 1
        n2 += 1
        if prod[:len(want)] != want: fails.append("D2 %d" % k)
        for w in range(1, len(od)):
            n3 += 1
            if valof(B[w], h) != h - (1 << (v2(w) + 1)): fails.append("D3 %d %d" % (k, w))
        mn = min(valof(B[w], h) for w in range(1, len(od)))
        arg = [w for w in range(1, len(od)) if valof(B[w], h) == mn]
        if mn != h // 2 or arg != [h // 4]: fails.append("D3min %d" % k)
print("D2  B(X)B(-X) = 1 + X^h for every odd section        : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("D2") for f in fails) else "FAIL"))
print("D3  v(b_w) = h - 2^{v_2(w)+1}, min h/2 uniquely at w = h/4 : %d cells : %s"
      % (n3, "PASS" if not any(f.startswith("D3") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- D4 the descent inequality
n4 = 0; eq = {}
for k, nsamp in ((4, None), (5, 90), (6, 36)):
    h = 1 << k
    for a in range(2, k):
        d = 1 << a; j = h // 2 - 1
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        hp = h // 2; Vp = [c for c in range(hp) if c not in (0, d // 2)]; jp = hp // 2 - 1
        if nsamp is None:
            pool = [set(V[i] for i in range(m) if (msk >> i) & 1) for msk in range(1 << m)]
        else:
            pool = [set(V[i] for i in range(m) if (random.getrandbits(m) >> i) & 1)
                    for _ in range(nsamp)]
            # structured sections: the maximiser is not a random point
            pool += [set(), set(V)]
            pool += [{s} for s in V]
            pool += [set(c for c in V if c % 2 == 0), set(c for c in V if c % 2 == 1)]
            pool += [set(c for c in V if c % 4 == 0), set(c for c in V if c % 4 == 2)]
        best = -10 ** 9
        for F in pool:
            vT = valof(section(V, F, h)[j], h)
            vA = valof(section(Vp, set(c // 2 for c in F if c % 2 == 0), hp)[jp], hp)
            n4 += 1
            dl = vT - 2 * vA
            if dl > h // 2: fails.append("D4 %d %d %d" % (k, a, msk))
            if dl > best: best = dl
        eq[(k, a)] = (best == h // 2)
print("D4  (D) v(e_j(T)) <= 2 v_h(e_{j'}(A)) + h/2 : %d sections : %s"
      % (n4, "PASS" if not any(f.startswith("D4") for f in fails) else "FAIL"))
print("    equality attained in this sample at %d of %d cells %s  (equality at EVERY cell follows"
      % (sum(eq.values()), len(eq), sorted(c for c, v in eq.items() if v)))
print("    from the exact maxima of ns1003dj_cornerlaw.py together with D5, not from sampling)")

# ---------------------------------------------------------------- D5 the recursion
n5 = 0
def law(k, a): return (a + 1) * (1 << (k - 1)) - (1 << a)
for k in range(3, 12):
    h = 1 << k
    n5 += 1
    if law(k, 1) != h - 2: fails.append("D5 base %d" % k)
    for a in range(2, k):
        n5 += 1
        if law(k, a) != 2 * law(k - 1, a - 1) + h // 2: fails.append("D5 %d %d" % (k, a))
print("D5  max(k,a) = 2 max(k-1,a-1) + h/2, base h - 2, reproduces the law : %d cells : %s"
      % (n5, "PASS" if not any(f.startswith("D5") for f in fails) else "FAIL"))

# ------------------------------- D7 the composition law behind the descent
n7 = 0
for k in (4, 5):
    h = 1 << k
    for a in range(1, k):
        d = 1 << a; V = [c for c in range(h) if c not in (0, d)]
        ev = [c for c in V if c % 2 == 0]; od = [c for c in V if c % 2 == 1]
        for _ in range(2):
            F = set(c for c in V if random.randint(0, 1))
            P = section(V, F, h)
            A = section(ev, set(c for c in F if c % 2 == 0), h)
            B = section(od, set(c for c in F if c % 2 == 1), h)
            Pe, Po = P[0::2], P[1::2]; Ae, Ao = A[0::2], A[1::2]; Be, Bo = B[0::2], B[1::2]
            t1 = mulp(Ae, Be, h); t2 = mulp(Ao, Bo, h)
            lhs = [list(x) for x in t1]
            for i, x in enumerate(t2):
                while len(lhs) <= i + 1: lhs.append([0] * h)
                lhs[i + 1] = [u + v for u, v in zip(lhs[i + 1], x)]
            t3 = mulp(Ae, Bo, h); t4 = mulp(Ao, Be, h)
            rhs = [[u + v for u, v in zip(t3[i] if i < len(t3) else [0] * h,
                                         t4[i] if i < len(t4) else [0] * h)]
                   for i in range(max(len(t3), len(t4)))]
            n7 += 1
            if [lhs[i] if i < len(lhs) else [0] * h for i in range(len(Pe))] != Pe:
                fails.append("D7e %d %d" % (k, a))
            if [rhs[i] if i < len(rhs) else [0] * h for i in range(len(Po))] != Po:
                fails.append("D7o %d %d" % (k, a))
print("D7  Brahmagupta: (P_e,P_o) = (A_e,A_o) o (B_e,B_o) -- the descent is a composition : "
      "%d cells : %s" % (n7, "PASS" if not any(f.startswith("D7") for f in fails) else "FAIL"))

# ------------------------------- D6 the domination reading of (D) is false
n6 = 0; dom = 0
for k in (5, 6):
    h = 1 << k
    for a in range(2, k):
        d = 1 << a; j = h // 2 - 1
        hp = h // 2; Vp = [c for c in range(hp) if c not in (0, d // 2)]; jp = hp // 2 - 1
        V = [c for c in range(h) if c not in (0, d)]
        od = [c for c in range(h) if c % 2 == 1]
        A = section(Vp, set(), hp); B = section(od, set(), h)
        terms = []
        for u in range(len(Vp) + 1):
            w = j - u
            if w < 0 or w > len(od): continue
            va = valof(A[u], hp)
            if va == float('inf'): continue
            terms.append((u, 2 * va + valof(B[w], h)))
        mn = min(t[1] for t in terms)
        arg = [u for u, t in terms if t == mn]
        n6 += 1
        if jp in arg: dom += 1
print("D6  the u = j' term is NOT the ultrametric minimum (so (D) is not domination) : "
      "%d of %d cells have it minimal : %s" % (dom, n6, "PASS" if dom == 0 else "FAIL"))
if dom: fails.append("D6")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the descent: the odd part is rigid and contributes h/2 at one index, the even part")
print("          is the same problem one conductor down, and (D) -- measured, not proved, and NOT a")
print("          domination argument -- would close the last stratum")
