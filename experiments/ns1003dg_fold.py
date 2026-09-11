"""NS1003 -- THE FOLD.  One identity that replaces the wall calculus.

Runtime approximately 45 s.  Stdlib only.

Setting: h = 2^k, zeta = zeta_{2h}, v(2) = h.  V_d = [0,h) \ {0,d}, m = h-2.  A SECTION T picks one
lift s_c = eps_c zeta^c (eps_c = +-1) of each class c in V, and e_j(T) is its j-th elementary
symmetric function.  a = v2(d), b = v2(j+1).

THE FOLD.  Let P_T(X) = prod_{c in V} (1 + eps_c zeta^c X) = sum_j e_j(T) X^j.  Since the two lifts
of a class are +-zeta^c,

        P_T(X) . P_T(-X)  =  prod_{c in V} (1 - zeta^{2c} X^2)  =  Q(X^2)

and the right-hand side DOES NOT DEPEND ON THE SECTION.  Comparing coefficients,

        (F)      sum_{u+w=2n} (-1)^u e_u(T) e_w(T)  =  q_n ,   Q(Y) = sum_n q_n Y^n

with, writing eta = zeta^{2d} (an h/2^a-th root of unity),

        (G)      q_n  =  1 + eta + ... + eta^n  =  (1 - eta^{n+1})/(1 - eta) .

So q_n = 0 exactly when ord(eta) | n+1, i.e. exactly when a + b >= k, and otherwise
v(q_n) = v(1-zeta^{2d(n+1)}) - v(1-zeta^{2d}) = 2^{a+1}(2^b - 1).

WHAT (F) BUYS, in three lines.  Put n = j in (F) and split off the diagonal:

        (*)      (-1)^j e_j(T)^2  +  2 Sigma_j(T)  =  q_j ,
                 Sigma_j(T) = sum_{u<j} (-1)^u e_u(T) e_{2j-u}(T) .

1. OFF THE CORNER (a+b < k).  Then v(q_j) = 2^{a+1}(2^b-1) < 2^{a+b+1} <= 2^k = h = v(2), so the
   term 2 Sigma_j can never cancel q_j, and 2 v(e_j(T)) = v(q_j) EXACTLY, for EVERY section:

        v(e_j(T)) = 2^a (2^b - 1)          <-- T1, with no case analysis and no wall calculus.

2. IN THE CORNER (a+b >= k).  Then q_j = 0 on the nose and (*) collapses to e_j(T)^2 = -+2 Sigma_j:

        (C)      2 v(e_j(T))  =  h + v(Sigma_j(T)) .

   The octave h in (C) is literally v(2).  That is the whole content of "the octave gap".

3. OCTAVE RIGIDITY.  -1 = 1 mod 2, so e_j(T) = e_j(V) mod 2 for every section (S1).  Hence if
   v(e_j(V)) < h then v(e_j(T)) = v(e_j(V)) for every section: below one octave the section is
   invisible.  Combined with 1, EVERY layer whose ground valuation is under an octave is rigid.

4. THE LADDER.  What is left is the corner with v(e_j(V)) >= h.  By the flip expansion
   e_j(T) = sum_{G subset F} (-2)^{|G|} zeta^{sigma(G)} e_{j-|G|}(V\G), the class of e_j(T) mod
   2^{r+1} is a polynomial of degree <= r in the flip indicator f in F_2^V.  So

        level 0 : e_j(T) mod 2 is CONSTANT   (S1)            -> rigidity
        level 1 : e_j(T)/2  mod 2 is F_2-AFFINE in f         -> max = h + i*, i* a greedy
                  namely  e_j/2 = e_j(V)/2 - sum_{s in F} zeta^s e_{j-1}(V\s)   mod 2      distance
        level 2 : quadratic (the carry of the level-1 form), and this is where the old census came
                  from.  Not closed here.

Even layers are free with no computation: m = 2^k - 2 = 11...10 in binary, so by Lucas C(m,j) is odd
exactly for even j, and e_j(T) = C(m,j) mod 2 gives v(e_j(T)) = 0 for every even j and every section.

TESTS
  F1  the fold identity, exactly, in Z[zeta_{2h}]
  F2  q_n = 0 iff a+b >= k ; otherwise v(q_n) = 2^{a+1}(2^b-1)
  F3  off-corner: v(e_j(T)) = 2^a(2^b-1) for EVERY section          (T1 re-derived)
  F4  corner: 2 v(e_j(T)) = h + v(Sigma_j(T)) for EVERY section
  F5  octave rigidity: ground < h  =>  every section equals the ground
  F6  level-1 affinity, and the level-1 max law against exhaustive maxima
  F7  even layers free (Lucas), and no e_j(T) vanishes in the exhaustive range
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
    """multiply a ring element by zeta^e  (negacyclic rotation)."""
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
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

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def ground(V, h):
    """coefficients of prod_{c in V} (1 + zeta^c X)."""
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        n = len(P); Q = [[0] * h for _ in range(n + 1)]
        for i in range(n):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            t = rotm(P[i], c, h)
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], t)]
        P = Q
    return P

def flip(P, s, h):
    """P -> P * (1 - zeta^s X)/(1 + zeta^s X), exact:  R = P - 2 zeta^s X (P/(1+zeta^s X))."""
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = [a - b for a, b in zip(P[i], rotm(prev, s, h))]
        Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        t = rotm(Q[i - 1], s, h)
        R.append([a - 2 * b for a, b in zip(P[i], t)])
    return R

def unflip(P, s, h):
    """inverse of flip:  P -> P * (1 + zeta^s X)/(1 - zeta^s X) = P + 2 zeta^s X (P/(1-zeta^s X))."""
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = [a + b for a, b in zip(P[i], rotm(prev, s, h))]
        Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        R.append([a + 2 * b for a, b in zip(P[i], rotm(Q[i - 1], s, h))])
    return R

def toggle(P, s, on, h):
    return flip(P, s, h) if on else unflip(P, s, h)

def section(V, F, h):
    P = ground(V, h)
    for s in V:
        if s in F: P = flip(P, s, h)
    return P

_CB = {}
def tbits(D, h):
    """image in R/2 = F_2[t]/(t^h) as a bit vector; bit i = the t-adic digit i."""
    T = _CB.get(h)
    if T is None:
        T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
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
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def lowbit(x): return (x & -x).bit_length() - 1

def qcoeff(d, n, h):
    q = [0] * h
    for i in range(n + 1):
        q = [x + y for x, y in zip(q, zp(2 * d * i, h))]
    return q

def Sig(E, h, j, m):
    S = [0] * h
    for u in range(max(0, 2 * j - m), j):
        t = mul(E[u], E[2 * j - u], h)
        S = [x - y for x, y in zip(S, t)] if u % 2 else [x + y for x, y in zip(S, t)]
    return S

fails = []

# ---------------------------------------------------------------- F1 the fold identity
n1 = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for _ in range(2 if k == 3 else 1):
            F = set(c for c in V if random.randint(0, 1))
            E = [P for P in section(V, F, h)]
            for n in range(m + 1):
                if Sig(E, h, n, m) != [0] * h or True:
                    lhs = [0] * h
                    for u in range(0, 2 * n + 1):
                        w = 2 * n - u
                        if u > m or w > m: continue
                        t = mul(E[u], E[w], h)
                        lhs = [x - y for x, y in zip(lhs, t)] if u % 2 else [x + y for x, y in zip(lhs, t)]
                    if lhs != qcoeff(d, n, h): fails.append("F1 %d %d %d" % (k, d, n))
                    n1 += 1
print("F1  P_T(X) P_T(-X) = Q(X^2) : coefficient identity (F) on %d (section, n) cells : %s"
      % (n1, "PASS" if not any(f.startswith("F1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- F2 the ground dichotomy
n2 = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        for n in range(h - 1):
            b = v2(n + 1); q = qcoeff(d, n, h); n2 += 1
            if a + b >= k:
                if any(q): fails.append("F2z %d %d %d" % (k, d, n))
            else:
                if valof(q, h) != (1 << (a + 1)) * ((1 << b) - 1): fails.append("F2v %d %d %d" % (k, d, n))
print("F2  q_n = 0 iff a+b >= k, else v(q_n) = 2^{a+1}(2^b-1) : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("F2") for f in fails) else "FAIL"))

# ------------------------------------------------- F3/F4/F5 the two branches and rigidity
n3 = n4 = n5 = 0
for k, nsec in ((3, None), (4, 24)):
    h = 1 << k
    for d in range(1, h):
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        G = ground(V, h); grd = [valof(G[j], h) for j in range(m + 1)]
        masks = range(1 << m) if nsec is None else [random.getrandbits(m) for _ in range(nsec)]
        for msk in masks:
            F = set(V[i] for i in range(m) if (msk >> i) & 1)
            E = section(V, F, h)
            for j in range(1, m):
                b = v2(j + 1); vj = valof(E[j], h)
                if a + b < k:
                    n3 += 1
                    if vj != (1 << a) * ((1 << b) - 1): fails.append("F3 %d %d %d" % (k, d, j))
                else:
                    n4 += 1
                    if 2 * vj != h + valof(Sig(E, h, j, m), h): fails.append("F4 %d %d %d" % (k, d, j))
            for j in range(m + 1):
                if grd[j] < h:
                    n5 += 1
                    if valof(E[j], h) != grd[j]: fails.append("F5 %d %d %d" % (k, d, j))
print("F3  off-corner v(e_j(T)) = 2^a(2^b-1) for every section : %d cells : %s"
      % (n3, "PASS" if not any(f.startswith("F3") for f in fails) else "FAIL"))
print("F4  corner 2 v(e_j(T)) = h + v(Sigma_j(T))              : %d cells : %s"
      % (n4, "PASS" if not any(f.startswith("F4") for f in fails) else "FAIL"))
print("F5  rigidity: ground < h => section = ground             : %d cells : %s"
      % (n5, "PASS" if not any(f.startswith("F5") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- F6 level-1 affinity + max law
def level1(V, h, j, G):
    """max_F v(e_j(T)) when the level-1 residue survives; else None."""
    m = len(V)
    E0 = G[j]
    if not any(E0) or any(c % 2 for c in E0): return valof(E0, h), None
    half = [c // 2 for c in E0]; vb = tbits(half, h)
    cols = []
    for s in V:
        D = section(V, {s}, h)[j]
        cols.append(tbits([c // 2 for c in D], h) ^ vb)
    B = {}
    for w in cols:
        while w:
            p = lowbit(w)
            if p in B: w ^= B[p]
            else: B[p] = w; break
    res = vb
    while res:
        p = lowbit(res)
        if p in B: res ^= B[p]
        else: break
    return (None if res == 0 else h + lowbit(res)), cols

naff = 0; n6 = 0
for k in (3, 4):
    h = 1 << k
    walls = range(1, h) if k == 3 else (2, 4, 6, 8)
    for d in walls:
        V = [c for c in range(h) if c not in (0, d)]; m = len(V); G = ground(V, h)
        # exhaustive maxima, Gray code
        mx = [0] * (m + 1); P = G; prev = 0
        for g in range(1 << m):
            gc = g ^ (g >> 1)
            if g:
                bit = lowbit(gc ^ prev)
                P = toggle(P, V[bit], (gc >> bit) & 1, h); prev = gc
            for j in range(m + 1):
                x = valof(P[j], h)
                if x > mx[j]: mx[j] = x
        for j in range(1, m):
            pred, cols = level1(V, h, j, G)
            if cols is not None and pred is not None:
                n6 += 1
                if pred != mx[j]: fails.append("F6 %d %d %d pred %s true %s" % (k, d, j, pred, mx[j]))
        # affinity of level 1, directly
        for j in range(1, m):
            E0 = G[j]
            if not any(E0) or any(c % 2 for c in E0): continue
            vb = tbits([c // 2 for c in E0], h)
            cols = [tbits([c // 2 for c in section(V, {s}, h)[j]], h) ^ vb for s in V]
            for _ in range(4):
                msk = random.getrandbits(m)
                F = set(V[i] for i in range(m) if (msk >> i) & 1)
                got = tbits([c // 2 for c in section(V, F, h)[j]], h)
                pr = vb
                for i in range(m):
                    if (msk >> i) & 1: pr ^= cols[i]
                naff += 1
                if got != pr: fails.append("F6a %d %d %d" % (k, d, j))
print("F6  level-1 map e_j/2 mod 2 is F_2-affine : %d instances : %s"
      % (naff, "PASS" if not any(f.startswith("F6a") for f in fails) else "FAIL"))
print("    level-1 max law h + i* vs exhaustive max : %d cells : %s"
      % (n6, "PASS" if not any(f.startswith("F6 ") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- F7 even layers, no vanishing
n7 = 0; van = 0
for k in (3, 4, 5, 6):
    m = (1 << k) - 2
    for j in range(m + 1):
        n7 += 1
        if (comb(m, j) % 2 == 1) != (j % 2 == 0): fails.append("F7 %d %d" % (k, j))
for k in (3,):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for msk in range(1 << m):
            F = set(V[i] for i in range(m) if (msk >> i) & 1)
            E = section(V, F, h)
            for j in range(m + 1):
                if not any(E[j]): van += 1
print("F7  Lucas: C(m,j) odd iff j even, m = 2^k-2 : %d layers : %s"
      % (n7, "PASS" if not any(f.startswith("F7") for f in fails) else "FAIL"))
print("    e_j(T) = 0 over every section at h = 8 : %d vanishings" % van)

print()
if fails:
    print("FAILURES:", fails[:12]); sys.exit(1)
print("PASS  --  the fold identity, the ground dichotomy, T1 with no case analysis, the corner")
print("          recursion 2v = h + v(Sigma), octave rigidity, and the level-1 affine max law")
