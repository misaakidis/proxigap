"""NS1003 -- THE BALL TREE: the commitment tree is the 2-adic ball tree, the stabilizer chain is
the ramification filtration, and T1 is a tree distance.

Runtime approximately 20 s.  Stdlib only.

The residue field of p = (1 - zeta) is F_2, so every ball of radius p^n splits into exactly TWO
balls of radius p^{n+1}: the tree of ultrametric balls in O_K is the infinite BINARY tree, its
boundary the 2-adic Cantor set on the circle at infinity.  A p-adic digit string IS a Merkle path,
with no analogy involved -- the digits are bits because the residue field has two elements.

B2  THE STABILIZER CHAIN IS THE RAMIFICATION FILTRATION.  G = Gal(K/Q_2) = (Z/2h)^*, sigma_a sends
    zeta to zeta^a, and G acts on the tree by isometries because v is Galois-stable (p is the unique
    prime over 2).  sigma_a fixes the depth-i ball pointwise iff v(sigma_a(pi) - pi) >= i+1, and

        sigma_a(pi) - pi = zeta - zeta^a = zeta(1 - zeta^{a-1}),   v = 2^{v2(a-1)},

    so   G_i = \{ sigma_a : a = 1 mod 2^{ceil log2(i+1)} \}   and THE JUMPS ARE AT i = 2^j - 1.
    The stabilizer of a ball drops exactly at the octaves 1, 3, 7, 15, ...  This is the precise
    sense in which earlier commitments persist: the G_i are a DECREASING chain of normal subgroups,
    so anything fixing depth i fixes every shallower depth, and no later level can undo an earlier
    one.  Conjugation is sigma_{-1}, with v(sigma_{-1}(pi) - pi) = 2^{v2(-2)} = 2: it fixes digits
    0 and 1 and moves everything deeper -- which is why the leading digit is conjugation-blind
    (L11's F_2 obstruction) and the information separating beta from its conjugate starts at digit 2.

B3  T1 IS A TREE DISTANCE.  v(1 - zeta^m) = 2^{v2(m)} is the depth of the point zeta^m, so

        v(e_j(V_d)) = 2^{a+b} - 2^a = v(1 - zeta^{d(j+1)}) - v(1 - zeta^d),

    the distance in the ball tree from the wall zeta^d to the point zeta^{d(j+1)}.  THE CORNER IS
    WHERE zeta^{d(j+1)} = 1 FALLS ONTO THE ROOT: the crystal has no second point, the distance
    saturates, and the formula stops.  That is a geometric statement of T1 and of its residue.

B4  PERSISTENCE AND ROOM.  Over the local ring the Smith normal form of a Toeplitz window has
    invariant factors d_1 | d_2 | ... , i.e. valuations d_1 <= d_2 <= ... : each level REFINES the
    previous and never undoes it, and D_q = d_1 + ... + d_q is convex increasing -- more room toward
    the root.  Measured D_q = (0, 0, 0, h/2, h) on the 4 x 4 window, so by depth four the commitment
    already carries h bits against the h-2 bits of a section: the balls fit.

B5  BUT THE ROOM IS IN THE WRONG COORDINATE.  The Smith profile is SECTION-FREE.  What separates
    sections is the UNIT DEPTH t(U) = v(U/p^{v(U)} - 1) of L12 -- below the valuation, in the digits
    the profile throws away.  Measured: at h = 8, q = 1 the valuation takes ONE value over sections
    while t takes FOUR.  The tiling has room for every section; the invariant that tiles it is blind
    to them; the unit depth is not.

B6  PALINDROMY CENTRES THE DEEP COMMITMENTS.  Conjugation is an isometry, so the valuation field is
    symmetric, v(tau(q,N-w)) = v(tau(q,w)), and the deepest value is attained on a palindromic set --
    at the centre itself for odd q.  At the (TOE)-failure row the centre is the node of INFINITE
    depth: the deepest commitment the palindrome can place there is the zero.

B7  THE COUPLING IS FREE, AND THE STATE WIDTH GROWS.  tau(q,w) = (A^2 - BC)/tau(q-2,w) is exact,
    so the level-q digits are a function of ENOUGH level-(q-1,q-2) digits.  How many?  Feeding the
    automaton (v, d_1, ..., d_r) of each of A, B, C, D and asking for the first digit of tau(q,w)
    beyond its valuation: r = 1 and r = 2 CLASH, and the smallest r that closes is 3 at h = 8 and
    12 at h = 16.  So the Merkle step is NOT a bounded-state automaton -- the width grows with the
    conductor.  This is session 394's dichotomy ("linear coupling closes, free coupling leaks 8
    bits per level") landing on the free branch, and section 88's transducer (coarse state 10-12
    stable, fine state 4^level unbounded) seen from a third direction.  It is finite and modest at
    any fixed conductor, and the prize names one.

The prize is not proved.
"""
import itertools, random
random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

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

def add(A, B): return [x + y for x, y in zip(A, B)]
def neg(A): return [-x for x in A]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def one(h): return [1] + [0] * (h - 1)

def pascal(h):
    T = [[0] * (h + 1) for _ in range(h + 1)]
    for i in range(h + 1):
        T[i][0] = 1
        for j in range(1, i + 1): T[i][j] = T[i - 1][j - 1] + T[i - 1][j]
    return T

def val(D, h, PA):
    best = None
    for i in range(h):
        s = 0
        for c in range(i, h):
            if D[c]: s += D[c] * PA[c][i]
        if s:
            v = i + h * v2(abs(s)); best = v if best is None else min(best, v)
            if best <= i: break
    return best if best is not None else float("inf")

def vv(A, h, PA): return val(A, h, PA) if any(A) else float("inf")

def divp(f, h):
    F = list(f); s = sum(F)
    assert s % 2 == 0, "not divisible by p"
    H = [0] * h; run = 0
    for i in range(h - 1, 0, -1):
        run += F[i]; H[i - 1] = run
    return [-H[i] + s // 2 for i in range(h)]

def tdep(U, h, PA):
    v = vv(U, h, PA); X = list(U)
    for _ in range(v): X = divp(X, h)
    return vv([X[0] - 1] + X[1:], h, PA)

def recpoly(exps, h):
    P = [[0] * h]; P[0][0] = 1
    for e in exps:
        w = zp(e, h); Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)): Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P

def par(p):
    n = len(p); vis = [False] * n; s = 0
    for i in range(n):
        if vis[i]: continue
        j, c = i, 0
        while not vis[j]: vis[j] = True; j = p[j]; c += 1
        s += c - 1
    return s % 2

def det_ring(M, h):
    n = len(M); acc = [0] * h
    for perm in itertools.permutations(range(n)):
        t = [0] * h; t[0] = -1 if par(perm) else 1
        for r in range(n): t = mul(t, M[r][perm[r]], h)
        acc = add(acc, t)
    return acc

def tau(P, N, q, w, h):
    if q == 0: return one(h)
    M = [[(P[w + j - i] if 0 <= w + j - i <= N else [0] * h) for j in range(q)] for i in range(q)]
    return det_ring(M, h)

fails = []

# ---- B1 : the ball tree is BINARY (residue field F_2) ------------------------------------------
b1 = 0
for k in (3, 4, 5):
    h = 1 << k; PA = pascal(h)
    for _ in range(120):
        x = [random.randint(-4, 4) for _ in range(h)]
        r = sum(x) % 2                      # the residue of x mod p, as an element of F_2
        y = [x[0] - r] + x[1:]
        b1 += 1
        if any(y) and vv(y, h, PA) < 1: fails.append("B1 residue field not F_2 at h=%d" % h)
print("B1  residue field is F_2, so each ball splits in exactly two : %d samples, the tree is binary"
      % b1)

# ---- B2 : the stabilizer chain -----------------------------------------------------------------
for k in (3, 4, 5, 6, 7):
    h = 1 << k; PA = pascal(h); jumps = set(); ok = True
    for a in range(3, 2 * h, 2):
        lhs = vv(add(zp(1, h), neg(zp(a, h))), h, PA)
        rhs = 1 << v2(a - 1)
        if lhs != rhs: ok = False; fails.append("B2 h=%d a=%d" % (h, a))
        jumps.add(rhs)
    conj = vv(add(zp(1, h), neg(zp(2 * h - 1, h))), h, PA)
    print("B2  h=%-4d v(sigma_a(pi)-pi) = 2^{v2(a-1)} : %-5s   G_i jumps at i = %s   "
          "conjugation depth %d" % (h, ok, sorted(x - 1 for x in jumps), conj))
    if conj != 2: fails.append("B2 conjugation depth h=%d" % h)

# ---- B3 : T1 is a tree distance ----------------------------------------------------------------
tot = 0; bad = 0
for k in (3, 4, 5, 6):
    h = 1 << k; N = h - 2; PA = pascal(h)
    for d in range(1, h):
        P = recpoly([c for c in range(h) if c not in (0, d)], h)
        for j in range(1, N + 1):
            m = d * (j + 1)
            if m % (2 * h) == 0: continue                      # the corner: the point is the root
            far = vv(add(one(h), neg(zp(m, h))), h, PA)
            near = vv(add(one(h), neg(zp(d, h))), h, PA)
            tot += 1
            if vv(P[j], h, PA) != far - near:
                bad += 1; fails.append("B3 h=%d d=%d j=%d" % (h, d, j))
print("B3  v(e_j(V_d)) = v(1-zeta^{d(j+1)}) - v(1-zeta^d), a tree distance : %d cells, %d violations"
      % (tot, bad))

# ---- B4/B5 : persistence, room, and which coordinate carries the section ------------------------
for k in (3, 4):
    h = 1 << k; N = h - 2; PA = pascal(h); w = N // 2
    for d in (h >> 1, 3):
        V = [c for c in range(h) if c not in (0, d)]
        profs = set()
        for si in range(12):
            x = {c: (0 if si == 0 else random.randint(0, 1)) for c in V}
            P = recpoly([c + h * x[c] for c in V], h)
            M = [[(P[w + r - l] if 0 <= w + r - l <= N else [0] * h) for l in range(4)]
                 for r in range(4)]
            D = [0]
            for i in range(1, 5):
                best = None
                for rows in itertools.combinations(range(4), i):
                    for cols in itertools.combinations(range(4), i):
                        v = vv(det_ring([[M[r][c] for c in cols] for r in rows], h), h, PA)
                        if best is None or v < best: best = v
                D.append(best)
            profs.add(tuple(D))
        D = sorted(profs)[0]
        dq = [D[i] - D[i - 1] for i in range(1, 5)]
        mono = all(dq[i] <= dq[i + 1] for i in range(3))
        print("B4  h=%-3d d=%-3d  D_q=%s  d_q=%s  nondecreasing:%s  room D_4=%d vs h-2=%d section "
              "bits  |  profiles over 12 sections: %d %s"
              % (h, d, list(D), dq, mono, D[4], h - 2, len(profs),
                 "(SECTION-FREE)" if len(profs) == 1 else ""))
        if not mono: fails.append("B4 Smith chain not nondecreasing h=%d d=%d" % (h, d))
        if len(profs) != 1: fails.append("B4 profile not section-free h=%d d=%d" % (h, d))
        if D[4] < h - 2: fails.append("B4 not enough room h=%d d=%d" % (h, d))

for k in (3, 4):
    h = 1 << k; N = h - 2; PA = pascal(h); d = h >> 1; w = N // 2
    V = [c for c in range(h) if c not in (0, d)]
    for q in (1, 2):
        vs = set(); ts = set()
        for si in range(48):
            x = {c: (0 if si == 0 else random.randint(0, 1)) for c in V}
            P = recpoly([c + h * x[c] for c in V], h)
            T = tau(P, N, q, w, h)
            if not any(T): continue
            vs.add(vv(T, h, PA)); ts.add(tdep(T, h, PA))
        print("B5  h=%-3d q=%d  valuation takes %d value(s), unit depth takes %d : the section lives "
              "BELOW the valuation" % (h, q, len(vs), len(ts)))
        if len(ts) <= len(vs): fails.append("B5 unit depth no finer than valuation h=%d q=%d" % (h, q))

# ---- B6 : palindromy ---------------------------------------------------------------------------
for k in (3, 4):
    h = 1 << k; N = h - 2; PA = pascal(h); d = h >> 1
    P = recpoly([c for c in range(h) if c not in (0, d)], h)
    for q in (1, 3):
        row = [vv(tau(P, N, q, w, h), h, PA) for w in range(N + 1)]
        pal = all(row[w] == row[N - w] for w in range(N + 1))
        deepest = max(row)
        at = [w for w, x in enumerate(row) if x == deepest]
        print("B6  h=%-3d q=%d  palindromic:%-5s  deepest v=%-4s at w=%s  (centre %d) %s"
              % (h, q, pal, deepest, at, N // 2, "CENTRED" if N // 2 in at else ""))
        if not pal: fails.append("B6 not palindromic h=%d q=%d" % (h, q))
        if N // 2 not in at: fails.append("B6 odd q not centred h=%d q=%d" % (h, q))

# ---- B7 : how much state does the Merkle step need? -------------------------------------------
def digs(U, h, r, PA):
    v = vv(U, h, PA); X = list(U)
    for _ in range(v): X = divp(X, h)
    out = []
    for _ in range(r):
        b = sum(X) % 2; out.append(b)
        if b: X = [X[0] - 1] + X[1:]
        X = divp(X, h)
    return v, tuple(out)

for k in (3, 4):
    h = 1 << k; N = h - 2; PA = pascal(h); data = []
    for d in (h >> 1, 1, 3):
        V = [c for c in range(h) if c not in (0, d)]
        for si in range(24 if k == 3 else 10):
            x = {c: (0 if si == 0 else random.randint(0, 1)) for c in V}
            P = recpoly([c + h * x[c] for c in V], h)
            cache = {}
            def TT(q, w):
                if (q, w) not in cache: cache[(q, w)] = tau(P, N, q, w, h)
                return cache[(q, w)]
            for q in range(2, 5):
                for w in range(1, N):
                    Z = [TT(q - 1, w), TT(q - 1, w + 1), TT(q - 1, w - 1), TT(q - 2, w), TT(q, w)]
                    if all(any(z) for z in Z): data.append(Z)
    width = None
    for r in (1, 2, 3, 4, 6, 8, 12, 16):
        tab = {}; cl = 0
        for Z in data:
            X = tuple(digs(z, h, r, PA) for z in Z[:4]); Y = digs(Z[4], h, 1, PA)
            if X in tab and tab[X] != Y: cl += 1
            else: tab.setdefault(X, Y)
        if r == 1 and cl == 0: width = 1; break
        if cl == 0: width = r; break
    print("B7  h=%-4d %d Merkle steps : the step is NOT determined by (v, first digit); the smallest"
          " state width that closes is r = %s" % (h, len(data), width))
    if width is None or width == 1:
        fails.append("B7 unexpected state width at h=%d" % h)

print()
print("FAIL: %s" % fails[:6] if fails else "PASS  (B1 B2 B3 B4 B5 B6 B7)")
print("The prize is not proved.")
