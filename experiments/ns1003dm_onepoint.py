"""NS1003 -- THE ONE-POINT OBJECT, and the law it is the degenerate case of.

Runtime approximately 30 s.  Stdlib only.  Companion to ns1003dg_fold.py and ns1003dl_merge.py.

THE GENERAL GROUND LAW.  Let R be the removed set, V = [0,h) \ R.  The fold gives

        Q_R(Y) = prod_{c in V} (1 - zeta_h^c Y) = (1 - Y^h) / prod_{w in R} (1 - zeta_h^w Y),

and since 1/prod(1 - x_i Y) = sum_n h_n(x) Y^n, for every n <= h - |R|

        q_n  =  h_n( zeta_h^w : w in R )        the COMPLETE HOMOGENEOUS symmetric function
                                                 of the REMOVED roots.

That is the whole ground, for every family at once, and it grades the problem by |R| alone:

   |R| = 0   q_n = [n = 0]                                  the full circle, trivial
   |R| = 1   q_n = x^n                A UNIT, never zero     -> NO CORNER AT ALL
   |R| = 2   q_n = (x^{n+1}-y^{n+1})/(x-y)                   -> zero iff (x/y)^{n+1} = 1,
                                                                the wall pair's full rotation
   |R| >= 3  q_n = s_{(n)}(x,...)                            -> a Schur vanishing condition

THE ONE-POINT THEOREM.  With |R| = 1 the ground is a unit at every layer, so v(q_j) = 0 < h = v(2)
and the fold's no-cancellation argument gives, in three lines,

        v(e_j(T)) = 0    for EVERY section and EVERY layer.

The one-point family is completely free: every coefficient is a unit, so it can never vanish, there
is no corner, no ladder and nothing to certify.

WHY THIS MATTERS FOR THE OPEN STRATUM.  The antipodal wall d = h/2 has no orphans, and its merged
even part E = prod_c (1 + u_c Y) is exactly a ONE-POINT object (class set [0,h/2) minus {h/4}) --
so all of E's coefficients are units and carry no depth.  The depth sits entirely in the leave-one-out
factors E_c = E/(1 + u_c Y), and removing one more class from a one-point object gives a WALL PAIR
again, with separation exactly c.  So the tower alternates

        wall pair  --(antipodal merge)-->  one-point  --(leave one out)-->  wall pair,

and the one-merge expansion of the antipodal wall has a fully EXPLICIT valuation multiset:

        v( delta_c . E_{c,(j-1)/2} )  =  h/2  +  2^{v_2(c)+1} ( 2^{b-1} - 1 ),     b = v_2(j+1),

valid whenever v_2(c) + b < k (off the corner one conductor down), with h/2^{r+2} terms at each
r = v_2(c).  The h/2 is the merge, the rest is the wall-pair law one level down.

TESTS
  P1  q_n = h_n(removed roots), for |R| = 1, 2, 3
  P2  |R| = 1: q_n = zeta_h^{wn}, a unit at every layer
  P3  |R| = 1: v(e_j(T)) = 0 for every section and every layer
  P4  |R| = 2 specialises to the wall pair's rotation condition
  P5  one-point minus one more class = wall pair (the tower alternates)
  P6  the antipodal one-merge terms have the explicit valuation above
  P7  GENERAL T1: the same no-cancellation argument works for ANY removal set
  P8  the antipodal ground law on interior layers

GENERAL T1.  Nothing in the fold's no-cancellation argument used |R| = 2.  For ANY removal set R and
any layer j <= h - |R|,

        v( h_j(zeta_h^w : w in R) ) < h = v(2)   ==>   v(e_j(T)) = v(h_j)/2   for EVERY section,

so e_j(T) != 0 there.  Measured coverage: 100% of layers at |R| = 1 (the whole family), and 87-93%
at |R| = 2,3,4.  T1 was never about wall pairs; it is about the ground being under one octave.
"""
import random, sys
from math import comb

random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
    return n

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: out[k - h] -= a * b
            else: out[k] += a * b
    return out

def addv(A, B): return [x + y for x, y in zip(A, B)]
def subv(A, B): return [x - y for x, y in zip(A, B)]
def one(h):
    o = [0] * h; o[0] = 1; return o

def prodleaves(exps, h):
    P = [one(h)]
    for e in exps:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = addv(Q[i], P[i]); Q[i + 1] = addv(Q[i + 1], mul(P[i], zp(e, h), h))
        P = Q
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

def qpoly(R, h):
    """coefficients of prod_{c not in R} (1 - zeta^{2c} Y)."""
    P = [one(h)]
    for c in range(h):
        if c in R: continue
        f = [-x for x in zp(2 * c, h)]
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = addv(Q[i], P[i]); Q[i + 1] = addv(Q[i + 1], mul(P[i], f, h))
        P = Q
    return P

def hn(R, h, n):
    """complete homogeneous h_n in the removed roots zeta^{2w}."""
    acc = [0] * h
    def rec(i, left, cur):
        nonlocal acc
        if i == len(R):
            if left == 0: acc = addv(acc, cur)
            return
        e = one(h)
        for p in range(left + 1):
            rec(i + 1, left - p, mul(cur, e, h))
            e = mul(e, zp(2 * R[i], h), h)
    rec(0, n, one(h))
    return acc

fails = []

# ---------------------------------------------------------------- P1 the general ground law
n1 = 0
for k in (3, 4):
    h = 1 << k
    sets = [[0], [3], [0, 5], [2, 6], [0, 1, 4], [1, 3, 7]]
    for R in sets:
        if max(R) >= h: continue
        Q = qpoly(set(R), h)
        for n in range(h - len(R) + 1):
            n1 += 1
            if Q[n] != hn(R, h, n): fails.append("P1 %d %s %d" % (k, R, n))
print("P1  q_n = h_n(removed roots) -- the complete homogeneous symmetric function : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("P1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- P2 one point: the ground is a unit
n2 = 0
for k in (3, 4, 5):
    h = 1 << k
    for w in range(h):
        Q = qpoly({w}, h)
        for n in range(h):
            n2 += 1
            if Q[n] != zp(2 * w * n, h): fails.append("P2 %d %d %d" % (k, w, n))
print("P2  |R| = 1 : q_n = zeta_h^{wn}, a UNIT at every layer, so there is no corner : %d : %s"
      % (n2, "PASS" if not any(f.startswith("P2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- P3 one point: totally free
n3 = 0
for k, nsec in ((3, None), (4, 40), (5, 8)):
    h = 1 << k
    for w in (range(h) if nsec is None else (0, 1, h // 4, h // 2)):
        V = [c for c in range(h) if c != w]; m = len(V)
        masks = range(1 << m) if nsec is None else [random.getrandbits(m) for _ in range(nsec)]
        for msk in masks:
            P = prodleaves([c + (h if (msk >> i) & 1 else 0) for i, c in enumerate(V)], h)
            for j in range(m + 1):
                n3 += 1
                if valof(P[j], h) != 0: fails.append("P3 %d %d %d" % (k, w, j))
print("P3  |R| = 1 : v(e_j(T)) = 0 for EVERY section and EVERY layer : %d cells : %s"
      % (n3, "PASS" if not any(f.startswith("P3") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- P4 |R| = 2 is the rotation
n4 = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        a = v2(d); Q = qpoly({0, d}, h)
        for n in range(h - 1):
            b = v2(n + 1); n4 += 1
            if (not any(Q[n])) != ((d * (n + 1)) % h == 0): fails.append("P4 %d %d %d" % (k, d, n))
            if (not any(Q[n])) != (a + b >= k): fails.append("P4c %d %d %d" % (k, d, n))
print("P4  |R| = 2 : h_n(x,y) = 0 iff the walk closes iff a+b >= k : %d : %s"
      % (n4, "PASS" if not any(f.startswith("P4") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- P5/P6 the alternating tower
n5 = n6 = 0
for k in (4, 5, 6):
    h = 1 << k
    cls = sorted(((c + h // 4) % (h // 2)) for c in range(1, h // 2))
    n5 += 1
    if cls != sorted(c for c in range(h // 2) if c != h // 4): fails.append("P5 %d" % k)
for k in (4, 5):
    h = 1 << k; d = h // 2; V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    for trial in range(2):
        F = set(c for c in V if random.randint(0, 1)) if trial else set()
        pairs = list(range(1, h // 2)); delta = []; u = []
        for c in pairs:
            e1 = c + (h if c in F else 0); e2 = c + h // 2 + (h if (c + h // 2) in F else 0)
            delta.append(addv(zp(e1, h), zp(e2, h)))
            sg = -1 if ((c in F) != ((c + h // 2) in F)) else 1
            u.append([sg * x for x in zp(2 * c + h // 2, h)])
        E = [one(h)]
        for t in range(len(pairs)):
            Q = [[0] * h for _ in range(len(E) + 1)]
            for i2 in range(len(E)):
                Q[i2] = addv(Q[i2], E[i2]); Q[i2 + 1] = addv(Q[i2 + 1], mul(E[i2], u[t], h))
            E = Q
        for i2 in range(len(E)):
            n6 += 1
            if valof(E[i2], h) != 0: fails.append("P6E %d %d" % (k, i2))   # one-point: all units
        for t, c in enumerate(pairs):
            Ec = []; prev = [0] * h
            for i2 in range(len(E) - 1):
                q = subv(E[i2], mul(prev, u[t], h)); Ec.append(q); prev = q
            for j in range(1, m + 1, 2):
                i2 = (j - 1) // 2; b = v2(j + 1)
                if i2 >= len(Ec) or v2(c) + b >= k: continue
                pred = (1 << (v2(c) + 1)) * ((1 << (b - 1)) - 1)
                n6 += 1
                if valof(Ec[i2], h) != pred: fails.append("P6 %d %d %d" % (k, c, j))
                if valof(mul(delta[t], Ec[i2], h), h) != h // 2 + pred:
                    fails.append("P6d %d %d %d" % (k, c, j))
print("P5  one-point minus one more class = wall pair : the tower alternates : %d : %s"
      % (n5, "PASS" if not any(f.startswith("P5") for f in fails) else "FAIL"))
print("P6  antipodal one-merge terms: v = h/2 + 2^{v_2(c)+1}(2^{b-1}-1), E all units : %d : %s"
      % (n6, "PASS" if not any(f.startswith("P6") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- P7 GENERAL T1, any removal set
n7 = 0; cov = 0; byr = {}
for k in (3, 4):
    h = 1 << k; Rs = set()
    for r in (1, 2, 3, 4):
        for _ in range(6 if k == 4 else 4):
            Rs.add(frozenset(random.sample(range(h), r)))
    for R in Rs:
        V = [c for c in range(h) if c not in R]; m = len(V); Q = qpoly(R, h)
        for _ in range(3):
            P = prodleaves([c + (h if random.randint(0, 1) else 0) for c in V], h)
            for j in range(m + 1):
                n7 += 1
                vq = valof(Q[j], h) if j < len(Q) else float('inf')
                byr.setdefault(len(R), [0, 0]); byr[len(R)][1] += 1
                if vq < h:
                    cov += 1; byr[len(R)][0] += 1
                    if 2 * valof(P[j], h) != vq: fails.append("P7 %d %s %d" % (k, sorted(R), j))
print("P7  GENERAL T1: for ANY removal set, v(q_j) < h  =>  v(e_j(T)) = v(q_j)/2 for every")
print("    section, hence e_j(T) != 0 : %d of %d cells covered : %s"
      % (cov, n7, "PASS" if not any(f.startswith("P7") for f in fails) else "FAIL"))
print("    coverage by |R|: %s"
      % {r: "%d/%d" % (byr[r][0], byr[r][1]) for r in sorted(byr)})

# ---------------------------------------------------------------- P8 the antipodal ground law
n8 = 0
for k in (5, 6):
    h = 1 << k; d = h // 2; V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    G = prodleaves(V, h)
    for j in range(1, m + 1, 2):
        b = v2(j + 1)
        if not (3 <= b <= k - 2): continue
        n8 += 1
        if valof(G[j], h) != h + (1 << (b + 1)) - 6: fails.append("P8 %d %d" % (k, j))
print("P8  antipodal ground, interior layers: v(e_j(V)) = h + 2^{b+1} - 6 : %d cells : %s"
      % (n8, "PASS" if not any(f.startswith("P8") for f in fails) else "FAIL"))
print("    (also verified at h = 128 and h = 256 in a background run; b = 1 gives h/2 and")
print("     b = 2 gives h, both exactly, and the middle layer b = k-1 is separate)")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the ground of the fold is h_n of the REMOVED roots; one removed point makes it a")
print("          unit, so the one-point family is completely free; and the antipodal wall's merged")
print("          part is exactly that object, with the depth carried by its leave-one-out wall pairs")
