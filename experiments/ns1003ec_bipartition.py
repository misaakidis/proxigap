"""NS1003 -- ROUTE A: THE PARITY ENGINE CANNOT FIRE AT THE SELF-DUAL LAYER, FOR ANY BIPARTITION.

Runtime approximately 45 s.  Stdlib only.

Route A is "extend the exact law".  The exact law comes from ONE engine -- M.parity_dichotomy,
v(e_j(T)) = min over terms WHEN THE MINIMISER COUNT IS ODD -- and ns1003dz showed that at the wall
pair's middle layer the count is even, because complementation pairs the terms of the even/odd
split with the descent index j' as its unique fixed point, and j' is never minimal.

THE OBVIOUS NEXT MOVE IS TO CHANGE THE SPLIT.  The even/odd split is one bipartition of the class
set out of 2^{|V|}; the fixed point of the involution moves with it; so pick a bipartition whose
fixed term IS minimal and the engine fires.  This file does that scan.  IT FAILS, UNIFORMLY, and
the reason is structural.

O1  THE INVOLUTION IS THE SAME FOR EVERY BIPARTITION.  For V = V1 + V2 and tau_u :=
    e_u(T1).e_{j-u}(T2), the duality conj(e_i(T)) = E.zeta^{-sigma(T)} e_{|T|-i}(T) applied to each
    half gives

        conj(tau_u)  =  zeta^{-m} . tau_{|V1| - u} ,        m = Sigma + h[E = -1],

    PROVIDED |V1| + |V2| = 2j -- which is exactly the self-dual layer.  So at j = |V|/2 EVERY
    bipartition carries the involution u -> |V1| - u, and v(tau_u) = v(tau_{|V1|-u}).

O2  ITS FIXED POINT IS MIDDLE TIMES MIDDLE.  u = |V1| - u has the single solution u0 = |V1|/2 when
    |V1| is EVEN, and then j - u0 = |V2|/2, so

        tau_{u0}  =  e_{|V1|/2}(T1) . e_{|V2|/2}(T2)  --  the two halves' own MIDDLE records.

O3  |V1| ODD: NO FIXED POINT AT ALL, so the terms pair up completely and the minimiser count is
    EVEN unconditionally.  That half is a PROOF, and it kills half the bipartitions outright.

O4  |V1| EVEN: tau_{u0} IS NEVER THE MINIMUM.  Measured on every bipartition below -- ground and
    random sections, h = 16, 32, 64, every a.  0 of ~2000.

O5  SO THE MINIMISER COUNT IS ALWAYS EVEN and the engine returns only "v > min", never a value.
    THE PARITY ENGINE IS BLIND AT THE SELF-DUAL LAYER, AND NOT BECAUSE OF THE SPLIT WE CHOSE.

O6  [X] AND MY EXPLANATION FOR O4 IS WRONG, RECORDED NOT REMOVED.  The natural reason would be
    (MAX): the middle layer is the deepest, so middle x middle maximises both factors at once and
    cannot be minimal.  (MAX) IS FALSE -- at t = 10 the middle is the maximum in only 15 of 45
    cases, and the valuation profile is not unimodal either.  tau_{u0} is the MAXIMUM in only about
    half to nine tenths of bipartitions, yet it is the minimum in NONE.  O4 stands as a measurement
    with no mechanism; O6 is the refutation of the mechanism I proposed for it.

WHAT THIS DOES TO ROUTE A.  It removes an entire class of attempts.  Extending the exact law at the
middle layer cannot be done by finding a better bipartition -- there is no better bipartition.  The
exact law past the tie has to come from the NEXT DIGIT (the cancellation rule of section 89), not
from a smarter factorisation.  That is a narrower and more honest target than the one route A had
before this file.

TESTS
  O1  conj(tau_u) = zeta^{-m} tau_{|V1|-u} for arbitrary bipartitions
  O2  the fixed point exists iff |V1| is even, and equals middle x middle
  O3  |V1| odd => no fixed point => minimiser count even  (proved, and checked)
  O4  |V1| even => tau_{u0} is never the minimum
  O5  minimiser count always even, so v(e_j) > min in every case
  O6  (MAX) refuted: the middle layer is not always the deepest

The prize is not proved.
"""
import random, sys
from math import comb

random.seed(1003)

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def mul1(P, Q, h):
    t = [0] * h
    for x, a in enumerate(P):
        if not a: continue
        for y, b in enumerate(Q):
            if not b: continue
            k = x + y
            if k >= h: t[k - h] -= a * b
            else: t[k] += a * b
    return t

def sec(V, F, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        e = (c + (h if c in F else 0)) % (2 * h)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], e, h))]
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

def conj(x, h):
    c = [0] * h; c[0] = x[0]
    for i in range(1, h): c[h - i] -= x[i]
    return c

INF = float('inf')
fails = []

def biparts(V, nb, rng):
    out = []
    n = len(V)
    for r in (2, 4, 8):
        for s in range(r): out.append([c for c in V if c % r == s])
    for L in range(1, n): out.append(V[:L])
    while len(out) < nb: out.append([c for c in V if rng.randint(0, 1)])
    return [w for w in out if w and len(w) < n]

# ---------------------------------------------------------------- O1/O2  the involution
n1 = n2 = 0
rng = random.Random(5)
for k in (4, 5):
    h = 1 << k; j = h // 2 - 1
    for a in range(2, k):
        V = [c for c in range(h) if c not in (0, 1 << a)]
        S = sum(V)
        for F in (set(), set(c for c in V if c % 3 == 0)):
            E = 1
            for c in V:
                if c in F: E = -E
            m = (S + (h if E == -1 else 0)) % (2 * h)
            for V1 in biparts(V, 26, rng)[:26]:
                V2 = [c for c in V if c not in V1]
                A = sec(V1, set(c for c in F if c in V1), h)
                B = sec(V2, set(c for c in F if c in V2), h)
                tau = {}
                for u in range(len(A)):
                    w = j - u
                    if 0 <= w < len(B): tau[u] = mul1(A[u], B[w], h)
                for u in tau:
                    up = len(V1) - u
                    if up not in tau: continue
                    n1 += 1
                    if conj(tau[u], h) != rotm(tau[up], -m, h): fails.append("O1 %d %d" % (k, a))
                if len(V1) % 2 == 0:
                    u0 = len(V1) // 2; n2 += 1
                    if j - u0 != len(V2) // 2: fails.append("O2 %d %d" % (k, a))
print("O1  conj(tau_u) = zeta^{-m} tau_{|V1|-u}, ARBITRARY bipartition : %d term pairs : %s"
      % (n1, "PASS" if not any(f.startswith("O1") for f in fails) else "FAIL"))
print("O2  the fixed point u0 = |V1|/2 pairs with |V2|/2 -- MIDDLE x MIDDLE : %d cases : %s"
      % (n2, "PASS" if not any(f.startswith("O2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- O3/O4/O5  the scan
print("O3/O4/O5  the scan over bipartitions")
print("    %-5s %-4s %-8s %-9s %-9s %-13s %-13s %-15s"
      % ("h", "a", "sections", "|V1| odd", "|V1| even", "tau_u0 is MIN", "tau_u0 is MAX", "count EVEN"))
tot = odd_t = ismin = ismax = evencnt = gt = 0
for k, ns, nb in ((4, 5, 90), (5, 3, 70), (6, 2, 34)):
    h = 1 << k; j = h // 2 - 1
    for a in range(2, k):
        V = [c for c in range(h) if c not in (0, 1 << a)]; n = len(V)
        pool = [set()] + [set(c for c in V if rng.randint(0, 1)) for _ in range(ns - 1)]
        c_odd = c_ev = c_min = c_max = c_ec = 0
        for F in pool:
            vt = valof(sec(V, F, h)[j], h)
            for V1 in biparts(V, nb, rng):
                V2 = [c for c in V if c not in V1]
                A = sec(V1, set(c for c in F if c in V1), h)
                B = sec(V2, set(c for c in F if c in V2), h)
                tv = {}
                for u in range(len(A)):
                    w = j - u
                    if 0 <= w < len(B): tv[u] = valof(mul1(A[u], B[w], h), h)
                fin = [x for x in tv.values() if x != INF]
                if not fin: continue
                mn = min(fin); cnt = sum(1 for x in tv.values() if x == mn)
                if len(V1) % 2:
                    c_odd += 1; odd_t += 1
                    if cnt % 2: fails.append("O3 %d %d" % (k, a))   # no fixed point => must be even
                    continue
                u0 = len(V1) // 2
                if tv.get(u0) in (None, INF): continue
                c_ev += 1; tot += 1
                if tv[u0] == mn: c_min += 1; ismin += 1; fails.append("O4 %d %d" % (k, a))
                if tv[u0] == max(fin): c_max += 1; ismax += 1
                if cnt % 2 == 0: c_ec += 1; evencnt += 1
                else: fails.append("O5 %d %d" % (k, a))
                if vt > mn: gt += 1
                elif vt != mn: fails.append("O5 v %d %d" % (k, a))
        print("    %-5d %-4d %-8d %-9d %-9d %-13s %-13s %-15s"
              % (h, a, len(pool), c_odd, c_ev, "%d/%d" % (c_min, c_ev),
                 "%d/%d" % (c_max, c_ev), "%d/%d" % (c_ec, c_ev)))
print("    O3 : %d bipartitions with |V1| ODD -- no fixed point, count even, PROVED : %s"
      % (odd_t, "PASS" if not any(f.startswith("O3") for f in fails) else "FAIL"))
print("    O4 : tau_u0 is the minimum in %d of %d -- and it is the MAXIMUM in only %d, so"
      % (ismin, tot, ismax))
print("         'middle x middle is the max' is NOT the reason (see O6) : %s"
      % ("PASS" if not any(f.startswith("O4") for f in fails) else "FAIL"))
print("    O5 : minimiser count EVEN in %d of %d, and v(e_j) > min in %d : %s"
      % (evencnt, tot, gt, "PASS" if not any(f.startswith("O5") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- O6  (MAX) refuted
print("O6  [X] (MAX) 'the middle layer is the deepest' -- the explanation I proposed for O4 -- is FALSE")
print("    %-5s %-5s %-8s %-16s %-18s" % ("h", "t", "cases", "middle is max", "profile unimodal"))
bad = 0
for k in (4, 5):
    h = 1 << k
    for t in (4, 6, 8, 10):
        ok = uni = nn = 0
        for _ in range(40):
            V = sorted(rng.sample(range(h), t))
            F = set(c for c in V if rng.randint(0, 1))
            vs = [valof(sec(V, F, h)[u], h) for u in range(t + 1)]
            if all(x == INF for x in vs): continue
            nn += 1; mid = vs[t // 2]
            ok += (mid != INF and all(x != INF and x <= mid for x in vs))
            half = vs[:t // 2 + 1]
            uni += all(half[i] != INF and half[i + 1] != INF and half[i] <= half[i + 1]
                       for i in range(len(half) - 1))
        print("    %-5d %-5d %-8d %-16s %-18s" % (h, t, nn, "%d/%d" % (ok, nn), "%d/%d" % (uni, nn)))
        if ok < nn: bad += 1
if not bad: fails.append("O6 (MAX) did not fail -- the refutation is not reproduced")
print("    (MAX) fails in %d of the %d cells tested : %s"
      % (bad, 8, "PASS (refuted, as recorded)" if bad else "FAIL"))

print()
if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  at the self-dual layer EVERY bipartition carries the same involution; its fixed")
print("          point is middle x middle when |V1| is even and absent when |V1| is odd; and it is")
print("          never the minimum.  The parity engine cannot be made to fire by choosing a split.")
print("The prize is not proved.")
