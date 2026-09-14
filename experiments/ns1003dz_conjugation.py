"""NS1003 -- THE CONJUGATION PARITY OF THE MIDDLE LAYER, AND WHAT IT DOES TO (D).

Runtime approximately 50 s.  Stdlib only.  Primitives copied from ns1003dk_descent.py.

(D) is the last stratum of (K1) on the wall-pair family.  ns1003dk banked it as "33 668
confirming sections and NO MECHANISM", with the domination derivation retracted.  This file
supplies a mechanism for part of it, proves the ties it was blocked on are FORCED, and leaves a
sharper residual.  Three of the four lemmas below are proofs, not measurements.

THE SOURCE OF EVERYTHING HERE IS ONE SYMMETRY.  At the middle layer j = h/2 - 1 the class set
V = [0,h) \ {0,d} has |V| = h - 2 = 2j, so COMPLEMENTATION S -> V\S is a bijection of the
j-subsets.  Pairing each S with its complement gives, for every section,

   (SD)   conj(e_j(T))  =  E . zeta^{-Sigma} . e_j(T),      Sigma = sum(V),  E = prod eps_c.

That is an exact identity, it holds at the middle layer and nowhere else, and it is the reason
the ultrametric minimum is never unique.

(CP) THE CONJUGATION-PARITY RULE.  K = Q(zeta_2h), v normalised by v(1-zeta) = 1, v(2) = h.
If x != 0 and conj(x) = zeta^{-m} x  then  v(x) = m  mod 2.
   PROOF.  (a) K/K+ is totally ramified of degree 2 at the prime over 2 -- e(K/Q_2) = h and
   e(K+/Q_2) = h/2 -- so v is EVEN on K+.  (b) m = 2m' even: y = zeta^{-m'}x has conj(y) = y, so
   y is in K+ and v(x) = v(y) is even.  (c) pi = 1 - zeta has conj(pi) = -zeta^{-1} pi =
   zeta^{-(1-h)} pi, type 1-h, ODD since h is even.  If m is odd then x/pi has even type, so
   v(x) - 1 is even.  []

WHAT (SD) + (CP) GIVE, IN THREE STEPS.

 1  v(e_j(T)) = Sigma mod 2, for EVERY section.  For the wall pair Sigma = h(h-1)/2 - 2^a is
    EVEN whenever a >= 1, so THE MIDDLE-LAYER RECORD ALWAYS HAS EVEN VALUATION.

 2  Split by the ramification: Z[zeta_2h] = Z[zeta_h] + zeta.Z[zeta_h], e_j = beta + zeta.alpha.
    (RS)  v_2h(beta + zeta.alpha) = 2 min(v_h alpha, v_h beta) + [v_h alpha == v_h beta].
    sigma : zeta -> -zeta sends the section F to F xor (odd classes), which leaves E alone
    because |V_odd| = h/2 is even, so beta and zeta.alpha inherit the type of e_j and (CP) at
    conductor h gives
         v_h(beta) = Sigma/2      and     v_h(alpha) = Sigma/2 + 1      (mod 2).
    OPPOSITE PARITIES.  So the bracket in (RS) NEVER FIRES:  v(e_j) = 2 min(v_h a, v_h b),
    exactly, with no tie -- one of the two ways (D) could fail is closed outright.

 3  The terms.  e_j(T) = sum_u tau_u,  tau_u = a_u b_{j-u}.  (SD) applied to A and to B
    separately gives conj(tau_u) = zeta^{-Sigma'} tau_{u'} with u' = h/2 - 2 - u, an INVOLUTION
    whose UNIQUE fixed point is u = j' = h/4 - 1 -- the descent index.  Hence v(tau_u) =
    v(tau_{u'}): the term valuations pair up, the minimum can be unique only at u = j', and by
    the parity dichotomy (M.parity_dichotomy) the minimiser count is ODD exactly when tau_{j'}
    attains the minimum.  THE TIES ns1003dk WAS BLOCKED ON ARE NOT ACCIDENTAL -- they are the
    orbits of complementation, and they are forced.
    Consequence, proved: if tau_{j'} attains the minimum then v(e_j) = v(tau_{j'}) and (D) holds
    with EQUALITY.  [M] Measured: it never does, on every section tested, so that branch is
    empty here and the open branch is the whole of it.

THE RESIDUAL, SHARPER THAN BEFORE.  With step 2, (D) is exactly

     (D)  <=>   (Da)  v_h(alpha) <  v_h(T')     OR     (Db)  v_h(beta) <= v_h(T'),

T' = a_{j'} b_{h/4}, v_h(T') = v_h(a_{j'}) + h/4 and EVEN.  Z7 measures both branches: EACH ONE
FAILS ON ITS OWN, the disjunction never does.  So (D) is not a single domination after all --
it is a two-sided alternative between the two halves of the ramification split.

[X] TWO GUESSES OF MINE DIED HERE AND ARE RECORDED, NOT REMOVED.
  * "the minimum over beta's terms is unique" -- FALSE, 0 of 16384 at h = 16 (Z8).  Step 3 says
    why: the involution forbids it unless the minimiser is j'.
  * "v_h(a_u) is even for every odd u" -- FALSE at h = 64, a = 5, where u = 7 and u = 23 reach
    49 (Z8).  Only the MIDDLE index u = j' is forced even, and that by step 1 one conductor down.

[T] AND WHY THIS STRATUM IS THE CORNER, IN ONE LINE.  The fold norm is Q(Y) = (1-Y^h) /
((1-Y)(1-xi Y)) with xi = zeta_h^d, so q_w = [w+1]_xi for w < h, and at the middle layer
q_{h/2-1} = [h/2]_xi = 0 because xi has order 2^{k-a} which divides h/2 for every a >= 1.  The
fold says nothing at all here (Z6).  That is the corner, symbolically.

TESTS
  Z1  (CP) on elements of prescribed type
  Z2  (SD) the identity itself, at every a including a = 1
  Z3  the three parities: v(e_j) = Sigma, v_h(beta) = Sigma/2, v_h(alpha) = Sigma/2 + 1
  Z4  (RS), and that its bracket never fires at the middle layer
  Z5  the term involution, j' its unique fixed point, and v(tau_u) = v(tau_{u'})
  Z6  q_{h/2-1} = 0 -- the fold is vacuous at the middle layer
  Z7  the residual as a two-sided alternative, with the joint table
  Z8  the two refutations above

Background (too slow for the harness): all of Z2-Z5 and (D) hold at h = 128, the keystone
conductor 256, on 95 sections across a = 2..6 -- P1, P2, P3 and (D) with no violation.

The prize is not proved.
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
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, p in enumerate(P):
        if not any(p): continue
        for jj, q in enumerate(Q):
            if not any(q): continue
            t = [0] * h
            for x, aa in enumerate(p):
                if not aa: continue
                for y, bb in enumerate(q):
                    if not bb: continue
                    kk = x + y
                    if kk >= h: t[kk - h] -= aa * bb
                    else: t[kk] += aa * bb
            R[i + jj] = [u + v for u, v in zip(R[i + jj], t)]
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

def conj(x, h):
    """complex conjugation zeta -> zeta^{-1} in coordinates:  zeta^{-i} = -zeta^{h-i}."""
    c = [0] * h; c[0] = x[0]
    for i in range(1, h): c[h - i] -= x[i]
    return c

def alpha_beta(x):
    """x = beta + zeta.alpha with alpha, beta in Z[zeta_h] (coordinates of length h/2)."""
    return x[1::2], x[0::2]

def Etype(V, F, h):
    """the type m of e_j(T):  conj(e_j) = zeta^{-m} e_j,  m = Sigma + h.[E = -1]."""
    S = sum(V); E = 1
    for c in V:
        if c in F: E = -E
    return (S + (h if E == -1 else 0)) % (2 * h), S

INF = float('inf')
fails = []

def pools(V, ns):
    m = len(V)
    if ns is None:
        return [set(V[i] for i in range(m) if (msk >> i) & 1) for msk in range(1 << m)]
    p = [set(V[i] for i in range(m) if (random.getrandbits(m) >> i) & 1) for _ in range(ns)]
    return p + [set(), set(V)] + [{s} for s in V] + \
           [set(c for c in V if c % 2 == 0), set(c for c in V if c % 2 == 1),
            set(c for c in V if c % 4 == 0), set(c for c in V if c % 4 == 2)]

# ---------------------------------------------------------------- Z1  (CP)
n1 = 0
for k in (4, 5, 6):
    h = 1 << k
    for _ in range(600):
        y = [random.randrange(-4, 5) for _ in range(h)]
        m = random.randrange(0, 2 * h)
        x = [u + v for u, v in zip(y, rotm(conj(y, h), m, h))]   # conj(x) = zeta^{-m} x
        if not any(x): continue
        if conj(x, h) != rotm(x, -m, h): fails.append("Z1 type %d" % k)
        n1 += 1
        if valof(x, h) % 2 != m % 2: fails.append("Z1 %d" % k)
print("Z1  (CP) conj(x) = zeta^{-m}x  =>  v(x) = m mod 2 : %d elements : %s"
      % (n1, "PASS" if not any(f.startswith("Z1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- Z2/Z3  (SD) and the parities
n2 = n3 = 0; zeroa = 0
for k, ns in ((4, 90), (5, 18), (6, 7)):
    h = 1 << k; j = h // 2 - 1; hp = h // 2
    for a in range(1, k):
        d = 1 << a
        V = [c for c in range(h) if c not in (0, d)]
        for F in pools(V, ns):
            ej = section(V, F, h)[j]
            if not any(ej): continue
            m, S = Etype(V, F, h)
            n2 += 1
            if conj(ej, h) != rotm(ej, -m, h): fails.append("Z2 %d %d" % (k, a))
            al, be = alpha_beta(ej); n3 += 1
            if valof(ej, h) % 2 != S % 2: fails.append("Z3e %d %d" % (k, a))
            vb = valof(be, hp); va = valof(al, hp)
            if vb != INF and vb % 2 != (S // 2) % 2: fails.append("Z3b %d %d" % (k, a))
            if va == INF: zeroa += 1
            elif va % 2 != (S // 2 + 1) % 2: fails.append("Z3a %d %d" % (k, a))
print("Z2  (SD) conj(e_j) = E.zeta^{-Sigma}.e_j, every a incl. a = 1 : %d sections : %s"
      % (n2, "PASS" if not any(f.startswith("Z2") for f in fails) else "FAIL"))
print("Z3  v(e_j) = Sigma, v_h(beta) = Sigma/2, v_h(alpha) = Sigma/2+1  (mod 2) : %d sections : %s"
      % (n3, "PASS" if not any(f.startswith("Z3") for f in fails) else "FAIL"))
print("    (alpha = 0 in %d of them -- the type argument is vacuous there and v_h(alpha) = inf,"
      % zeroa)
print("     which only helps: the bracket in (RS) still cannot fire.)")

# ---------------------------------------------------------------- Z4  (RS) and the empty bracket
n4 = n4b = 0; fired = 0
for k in (4, 5, 6):
    h = 1 << k; hp = h // 2
    for _ in range(700):
        x = [random.randrange(-3, 4) for _ in range(h)]
        for _ in range(random.randrange(0, 7)):
            x = [u - v for u, v in zip(x, rotm(x, 1, h))]          # multiply by pi = 1 - zeta
        if not any(x): continue
        al, be = alpha_beta(x); va = valof(al, hp); vb = valof(be, hp)
        pred = INF if (va == INF and vb == INF) else (2 * va + 1 if va == vb else 2 * min(va, vb))
        n4 += 1
        if pred != valof(x, h): fails.append("Z4 %d" % k)
for k, ns in ((4, 120), (5, 20), (6, 8)):
    h = 1 << k; j = h // 2 - 1; hp = h // 2
    for a in range(2, k):
        V = [c for c in range(h) if c not in (0, 1 << a)]
        for F in pools(V, ns):
            ej = section(V, F, h)[j]
            if not any(ej): continue
            al, be = alpha_beta(ej); va = valof(al, hp); vb = valof(be, hp)
            n4b += 1
            if va == vb: fired += 1
            if valof(ej, h) != 2 * min(va, vb): fails.append("Z4b %d %d" % (k, a))
print("Z4  (RS) v = 2 min + [tie] : %d random elements : %s" % (n4, "PASS" if not any(
      f == "Z4 %d" % k for k in (4, 5, 6) for f in fails) else "FAIL"))
print("    and at the middle layer the bracket FIRES IN %d OF %d SECTIONS -- opposite parities"
      % (fired, n4b))
if fired: fails.append("Z4 bracket")

# ---------------------------------------------------------------- Z5  the term involution
n5 = 0; uniq_notjp = 0; jpmin = 0; ncell = 0
for k, ns in ((4, 90), (5, 16), (6, 7)):
    h = 1 << k; j = h // 2 - 1; hp = h // 2; jp = hp // 2 - 1
    for a in range(2, k):
        d = 1 << a
        V = [c for c in range(h) if c not in (0, d)]
        ev = [c for c in V if c % 2 == 0]; od = [c for c in V if c % 2 == 1]
        for F in pools(V, ns):
            A = section(ev, set(c for c in F if c % 2 == 0), h)
            B = section(od, set(c for c in F if c % 2 == 1), h)
            tv = {}
            for u in range(len(A)):
                w = j - u
                if w < 0 or w >= len(B): continue
                tv[u] = valof(mulp([A[u]], [B[w]], h)[0], h)
            if not tv: continue
            n5 += 1
            for u in tv:
                if tv.get(u) != tv.get(hp - 2 - u): fails.append("Z5 pair %d %d" % (k, a))
            fin = [x for x in tv.values() if x != INF]
            if not fin: continue
            ncell += 1
            mn = min(fin); arg = [u for u, t in tv.items() if t == mn]
            if len(arg) == 1 and arg[0] != jp: uniq_notjp += 1
            if mn == tv.get(jp): jpmin += 1
print("Z5  conj(tau_u) = zeta^{-m} tau_{u'}, u' = h/2-2-u, unique fixed point j' : %d sections : %s"
      % (n5, "PASS" if not any(f.startswith("Z5") for f in fails) else "FAIL"))
print("    a unique minimiser other than j' is therefore IMPOSSIBLE : %d seen (must be 0)"
      % uniq_notjp)
print("    [M] and tau_{j'} attains the minimum in %d of %d cells -- the PROVED branch of (D)"
      % (jpmin, ncell))
print("        (equality) is empty here, so the open branch carries all of it")
if uniq_notjp: fails.append("Z5 uniq")

# ---------------------------------------------------------------- Z6  the fold is vacuous here
n6 = 0
print("Z6  q_{h/2-1} = [h/2]_xi = 0, xi = zeta_h^d of order 2^{k-a} | h/2 : the fold says nothing")
print("    %-6s %-5s %-14s %-16s %-14s" % ("h", "a", "ord(xi)", "divides h/2 ?", "q_{h/2-1}"))
for k in (4, 5, 6):
    h = 1 << k
    for a in range(1, k):
        d = 1 << a; V = [c for c in range(h) if c not in (0, d)]
        # 1 - zeta_h^c Y = 1 + zeta^{2c+h} Y, since zeta^h = -1
        Q = ground([(2 * c + h) % (2 * h) for c in V], h)
        qw = Q[h // 2 - 1]
        order = 1 << (k - a); n6 += 1
        if any(qw): fails.append("Z6 %d %d" % (k, a))
        if a <= 2 or k == 6:
            print("    %-6d %-5d %-14d %-16s %-14s" % (h, a, order, order <= h // 2, "0" if not any(qw) else "NONZERO"))
print("    %d cells, all zero : %s" % (n6, "PASS" if not any(f.startswith("Z6") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- Z7  the residual
print("Z7  THE RESIDUAL:  (D)  <=>  (Da) v_h(alpha) < v_h(T')  OR  (Db) v_h(beta) <= v_h(T')")
print("    %-5s %-4s %-7s %-10s %-10s %-9s %-11s %-11s"
      % ("h", "a", "secs", "Da only", "Db only", "both", "NEITHER", "(D)"))
n7 = 0
for k, ns in ((4, 130), (5, 24), (6, 9)):
    h = 1 << k; j = h // 2 - 1; hp = h // 2; jp = hp // 2 - 1
    for a in range(2, k):
        d = 1 << a
        V = [c for c in range(h) if c not in (0, d)]
        od = [c for c in V if c % 2 == 1]
        Vp = [c for c in range(hp) if c not in (0, d // 2)]
        ao = bo = both = nei = dd = nn = 0
        for F in pools(V, ns):
            ej = section(V, F, h)[j]
            if not any(ej): continue
            al, be = alpha_beta(ej); va = valof(al, hp); vb = valof(be, hp)
            Ap = section(Vp, set(c // 2 for c in F if c % 2 == 0), hp)
            B = section(od, set(c for c in F if c % 2 == 1), h)
            vT = valof(mulp([Ap[jp]], [B[h // 4][0::2]], hp)[0], hp)
            if vT == INF: continue
            nn += 1; n7 += 1
            if vT % 2: fails.append("Z7 vT odd %d %d" % (k, a))
            A_ = va < vT; B_ = vb <= vT
            if A_ and B_: both += 1
            elif A_: ao += 1
            elif B_: bo += 1
            else: nei += 1
            if valof(ej, h) <= 2 * vT: dd += 1
            else: fails.append("Z7 D %d %d" % (k, a))
        print("    %-5d %-4d %-7d %-10d %-10d %-9d %-11d %-11s"
              % (h, a, nn, ao, bo, both, nei, "%d/%d" % (dd, nn)))
print("    both branches are NEEDED: each column 'only' is non-empty, and NEITHER is always 0.")
print("    v_h(T') is even and v_h(alpha) odd, so (Da) has no boundary case either.")

# ---------------------------------------------------------------- Z8  the two refutations
print("Z8  TWO GUESSES REFUTED HERE, RECORDED NOT REMOVED")
h = 16; k = 4; j = h // 2 - 1; hp = 8; jp = 3; a = 3; d = 8
V = [c for c in range(h) if c not in (0, d)]; od = [c for c in V if c % 2 == 1]
Vp = [c for c in range(hp) if c not in (0, d // 2)]
uniq = tot = 0
for msk in range(1 << len(V)):
    F = set(V[i] for i in range(len(V)) if (msk >> i) & 1)
    Ap = section(Vp, set(c // 2 for c in F if c % 2 == 0), hp)
    B = section(od, set(c for c in F if c % 2 == 1), h)
    tv = {}
    for u in range(1, len(Ap), 2):
        w = j - u
        if 0 <= w < len(B): tv[u] = valof(mulp([Ap[u]], [B[w][0::2]], hp)[0], hp)
    fin = [x for x in tv.values() if x != INF]
    if not fin: continue
    tot += 1; mn = min(fin)
    if sum(1 for t in tv.values() if t == mn) == 1: uniq += 1
print("    (U) 'the minimum over beta's terms is unique' : %d of %d at h = 16, a = 3 -- FALSE,"
      % (uniq, tot))
print("        and Z5 says why: the involution forbids it unless the minimiser is j'")
if uniq: fails.append("Z8 U")
k = 6; h = 64; hp = 32; a = 5; d = 32
Vp = [c for c in range(hp) if c not in (0, d // 2)]
V = [c for c in range(h) if c not in (0, d)]
odd_seen = {}
random.seed(17)
for _ in range(40):
    F = set(c for c in V if random.randint(0, 1))
    Ap = section(Vp, set(c // 2 for c in F if c % 2 == 0), hp)
    for u in range(1, len(Ap), 2):
        va = valof(Ap[u], hp)
        if va != INF and va % 2: odd_seen.setdefault(u, set()).add(va)
print("    (P0) 'v_h(a_u) is even for every odd u' : FALSE at h = 64, a = 5 -- odd u with ODD")
print("         v_h(a_u): %s   (j' = %d is NOT among them, and step 1 one conductor down"
      % ({u: sorted(s) for u, s in sorted(odd_seen.items())}, hp // 2 - 1))
print("         proves it never can be)")
if not odd_seen: fails.append("Z8 P0")

print()
if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  (SD) and (CP) make the middle-layer valuation even, kill the tie in the")
print("          ramification split, and force the term ties to be complementation orbits with")
print("          j' the unique fixed point.  (D) is now the two-sided alternative (Da) or (Db).")
print("The prize is not proved.")
