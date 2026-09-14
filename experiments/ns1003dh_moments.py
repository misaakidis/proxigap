"""NS1003 -- the product form, the two moment identities, and the full-circle ground.

Runtime approximately 35 s.  Stdlib only.  Companion to ns1003dg_fold.py.

(P) THE PRODUCT FORM.  Flipping the lift of class c multiplies P by (1-zeta^cX)/(1+zeta^cX), and

        (1 - zeta^c X)/(1 + zeta^c X)  =  1 - 2 w_c ,      w_c = zeta^c X/(1 + zeta^c X),

so for every section with flip set F

        P_T(X)  =  P_V(X) . prod_{c in F} (1 - 2 w_c) .

Every factor is 1 mod 2: octave rigidity is now visible on the page.  Expanding the product,
level r of the digit ladder is the r-th elementary symmetric function e_r({w_c}_{c in F}) -- the
divided-power (Witt) structure.  In particular level 1 is linear in F, which is S1'.

(M) THE MOMENTS.  Summing over ALL 2^m sections costs nothing, because each class contributes
(1 + zeta^cX)(1 + zeta^cY) + (1 - zeta^cX)(1 - zeta^cY) = 2(1 + zeta^{2c}XY):

        sum_T e_j(T)^2            =  2^m (-1)^j q_j            (zero in the corner!)
        sum_T e_j(T) conj(e_j(T)) =  2^m C(m,j)                (a Parseval identity)

The first says the corner is exactly where the second moment vanishes -- the same dividing line the
fold gives, reached a different way.  The second is positive, so SOME section is non-degenerate at
every layer; it says nothing about the minimum, which is why (K1) is not a soft consequence.

(B) THE FULL CIRCLE.  prod_{c=0}^{h-1}(1+zeta^cX) = sum_j zeta^{j(j-1)/2} binom(h,j)_zeta X^j, and
the q-binomial at a 2h-th root of unity has the closed valuation

        v( binom(h,j)_zeta )  =  h - 2^{v_2(j)}          (1 <= j <= h-1),

because in prod_{i=1}^{j} (1-q^{h-j+i})/(1-q^i) every factor's numerator valuation 2^{v_2(i-j)}
cancels against a denominator 2^{v_2(i)} except the single term i = j, which contributes v(2) = h.
Dividing by the two wall factors gives the ground as an explicit convolution, and off the corner its
u = 0 term strictly dominates -- T1 for the ground, a third time.

TESTS
  M1  the product form, exactly
  M2  sum_T e_j(T)^2 = 2^m (-1)^j q_j
  M3  sum_T e_j(T) conj(e_j(T)) = 2^m C(m,j)
  M4  v(binom(h,j)_zeta) = h - 2^{v_2(j)}
  M5  off the corner the ground convolution is dominated by its u = 0 term
"""
import sys
from math import comb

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

def add(A, B): return [x + y for x, y in zip(A, B)]
def sub(A, B): return [x - y for x, y in zip(A, B)]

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

def conj(A, h):
    o = [0] * h; o[0] = A[0]
    for i in range(1, h): o[h - i] = -A[i]
    return o

def ground(V, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        n = len(P); Q = [[0] * h for _ in range(n + 1)]
        for i in range(n):
            Q[i] = add(Q[i], P[i]); Q[i + 1] = add(Q[i + 1], rotm(P[i], c, h))
        P = Q
    return P

def flip(P, s, h):
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = sub(P[i], rotm(prev, s, h)); Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        R.append([a - 2 * b for a, b in zip(P[i], rotm(Q[i - 1], s, h))])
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

def qcoeff(d, n, h):
    q = [0] * h
    for i in range(n + 1):
        e = (2 * d * i) % (2 * h)
        if e >= h: q[e - h] -= 1
        else: q[e] += 1
    return q

def lowbit(x): return (x & -x).bit_length() - 1

fails = []

# ------------------------------------------------------------------ M1 the product form
n1 = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        G = ground(V, h)
        for msk in (0, 1, 5, (1 << m) - 1, 0b101010 & ((1 << m) - 1)):
            F = [V[i] for i in range(m) if (msk >> i) & 1]
            P = G
            for s in F: P = flip(P, s, h)
            # direct: prod over V of (1 +- zeta^c X)
            D = [[0] * h]; D[0][0] = 1
            for c in V:
                e = c + (h if c in F else 0)
                n = len(D); Q = [[0] * h for _ in range(n + 1)]
                for i in range(n):
                    Q[i] = add(Q[i], D[i]); Q[i + 1] = add(Q[i + 1], rotm(D[i], e, h))
                D = Q
            n1 += 1
            if P != D: fails.append("M1 %d %d %d" % (k, d, msk))
print("M1  P_T = P_V . prod_{c in F}(1 - 2 w_c)  (flip = exact division-multiplication) : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("M1") for f in fails) else "FAIL"))

# ------------------------------------------------------------- M2/M3 the moment identities
n2 = n3 = 0
for k, walls in ((3, None), (4, (4, 8))):
    h = 1 << k
    for d in (range(1, h) if walls is None else walls):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        S2 = [[0] * h for _ in range(m + 1)]
        S3 = [[0] * h for _ in range(m + 1)]
        P = ground(V, h); prev = 0
        for g in range(1 << m):
            gc = g ^ (g >> 1)
            if g:
                bit = lowbit(gc ^ prev)
                P = toggle(P, V[bit], (gc >> bit) & 1, h); prev = gc
            for j in range(m + 1):
                S2[j] = add(S2[j], mul(P[j], P[j], h))
                S3[j] = add(S3[j], mul(P[j], conj(P[j], h), h))
        for j in range(m + 1):
            q = qcoeff(d, j, h)
            want2 = [((1 << m) * (-1 if j % 2 else 1)) * x for x in q]
            want3 = [0] * h; want3[0] = (1 << m) * comb(m, j)
            n2 += 1; n3 += 1
            if S2[j] != want2: fails.append("M2 %d %d %d" % (k, d, j))
            if S3[j] != want3: fails.append("M3 %d %d %d" % (k, d, j))
print("M2  sum_T e_j(T)^2 = 2^m (-1)^j q_j            : %d layers : %s"
      % (n2, "PASS" if not any(f.startswith("M2") for f in fails) else "FAIL"))
print("M3  sum_T e_j(T) conj(e_j(T)) = 2^m C(m,j)      : %d layers : %s"
      % (n3, "PASS" if not any(f.startswith("M3") for f in fails) else "FAIL"))

# ------------------------------------------------------------------ M4 the q-binomial
n4 = 0
for k in (3, 4, 5, 6):
    h = 1 << k
    A = ground(list(range(h)), h)
    for j in range(1, h):
        n4 += 1
        if valof(A[j], h) != h - (1 << v2(j)): fails.append("M4 %d %d" % (k, j))
    if valof(A[0], h) != 0 or valof(A[h], h) != 0: fails.append("M4 ends %d" % k)
print("M4  v(binom(h,j)_zeta) = h - 2^{v_2(j)}         : %d layers : %s"
      % (n4, "PASS" if not any(f.startswith("M4") for f in fails) else "FAIL"))

# --------------------------------------------- M5 off-corner domination of the ground convolution
n5 = 0
for k in (3, 4, 5):
    h = 1 << k
    A = ground(list(range(h)), h)
    for d in range(1, h):
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        G = ground(V, h)
        for j in range(1, m + 1):
            b = v2(j + 1)
            if a + b >= k: continue
            # e_j(V) = sum_{u+n=j} a_u c_n ; the u = 0 term is c_j
            vu0 = (1 << a) * ((1 << b) - 1)
            others = []
            for u in range(1, j + 1):
                n = j - u; be = v2(n + 1)
                if a + be > k: continue
                va = h - (1 << v2(u)) if u < h else 0
                vc = (1 << min(a + be, k)) - (1 << a)
                others.append(va + vc)
            n5 += 1
            if others and min(others) <= vu0: fails.append("M5 dom %d %d %d" % (k, d, j))
            if valof(G[j], h) != vu0: fails.append("M5 val %d %d %d" % (k, d, j))
print("M5  off the corner the u = 0 term strictly dominates, and the ground is 2^a(2^b-1) : %d : %s"
      % (n5, "PASS" if not any(f.startswith("M5") for f in fails) else "FAIL"))

# ------------------------------------------------- M6 no layer of any section vanishes
n6 = 0; van = 0
for k, walls in ((3, None), (4, (4, 8))):
    h = 1 << k
    for d in (range(1, h) if walls is None else walls):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        P = ground(V, h); prev = 0
        for g in range(1 << m):
            gc = g ^ (g >> 1)
            if g:
                bit = lowbit(gc ^ prev)
                P = toggle(P, V[bit], (gc >> bit) & 1, h); prev = gc
            for j in range(m + 1):
                n6 += 1
                if not any(P[j]): van += 1
print("M6  e_j(T) != 0 for every section and every layer : %d pairs, %d vanishings : %s"
      % (n6, van, "PASS" if van == 0 else "FAIL"))
if van: fails.append("M6")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the product form, both moment identities, the q-binomial valuation law,")
print("          off-corner domination of the ground convolution, and (K1) on this family")
