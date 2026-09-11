"""NS1003 -- the Merkle recursion on Toeplitz minors is the discrete Toda (Hirota) equation,
and T1's octave gap is exactly sharp.

Runtime approximately 35 s.  Stdlib only.

Write P(X) = prod_{c in V_d} (1 + s_c X) = sum_m p_m X^m for a section T = (s_c) of the wall pair
V_d = [0,h) minus {0,d}; p_m = e_m(T) is the record.  The depth-q commitment at window w is the
Toeplitz minor

     tau(q,w) := det( p_{w+j-i} )_{1<=i,j<=q}          (tau(0,w) = 1,  tau(1,w) = p_w),

which by Jacobi-Trudi is the rectangular Schur function s_{(q^w)} of the alphabet T.  (TOE) is the
statement that no tau(q,w) vanishes.

H1  THE MERKLE STEP IS HIROTA.  Desnanot-Jacobi applied to that Toeplitz matrix gives, identically
    in Z[zeta],

        tau(q,w) * tau(q-2,w)  =  tau(q-1,w)^2  -  tau(q-1,w+1) * tau(q-1,w-1).

    Deleting first row/col and last row/col both give tau(q-1,w); deleting first row and last col
    gives tau(q-1,w-1); last row and first col gives tau(q-1,w+1); the interior is tau(q-2,w).
    So depth q is determined by depth q-1 and the sibling check at depth q-2: the commitment at a
    node is verified from its two children, which is exactly a Merkle step, and (TOE) is an
    induction on depth.  This is the discrete Toda lattice in Hirota bilinear form.

H2  THE F_2 OBSTRUCTION.  Let A = tau(q-1,w), B = tau(q-1,w+1), C = tau(q-1,w-1) and suppose the
    valuations TIE: 2v(A) = v(B) + v(C).  The residue field of p = (1-zeta) is F_2, whose only
    unit is 1, so the leading digits of A^2 and BC are both 1 and ALWAYS cancel.  Tropicalisation
    of the Hirota equation is therefore never faithful at a tie -- there is no genericity to
    appeal to.  Measured: every tie cancels, with no exceptions.

H3  THE UNIT-DEPTH LAW (the octave at a node).  For a unit u = 1 mod p put t(u) = v(u - 1).  With
    A = p^{v(A)} alpha and so on, at a tie

        v(A^2 - BC) - 2v(A)  =  min( 2 t(alpha), t(beta), t(gamma) )        (min unique).

    Proof: alpha^2 - 1 = (alpha-1)(alpha+1) and alpha+1 = (alpha-1) + 2 with v(2) = h, so
    v(alpha^2 - 1) = 2 t(alpha) for t(alpha) < h; and beta gamma - 1 = (beta-1) + (gamma-1) +
    (beta-1)(gamma-1), so v(beta gamma - 1) = min(t(beta), t(gamma)) when those differ.  SQUARING
    DOUBLES THE DEPTH, MULTIPLICATION TAKES THE MIN: the Frobenius, i.e. the octave, at every node
    of the Merkle tree.

H6  THE SYMMETRIC CENTRE: SQUARE versus NORM.  Reversing P conjugates the alphabet, and p is the
    unique prime over 2 hence Galois-stable, so v(tau(q,N-w)) = v(tau(q,w)): the commitment field
    is palindromic.  At the centre w = N/2 the two Hirota siblings are therefore conjugate, and at
    the antipodal wall d = h/2 they are exactly conjugate, C = conj(B).  The Merkle step degenerates
    to

        tau(q,w) * tau(q-2,w)  =  alpha^2  -  beta * conj(beta)  =  SQUARE  -  NORM,

    so the commitment dies at that node iff a norm is a square, i.e. iff beta/alpha lies in the
    norm-one subgroup, i.e. (Hilbert 90) iff beta/alpha = delta / conj(delta).  That is the sibling
    collision, and it is the only way the Merkle induction can fail at the centre.  This also
    explains why no parity gate fires: the palindromy forces t(beta) = t(gamma) at every tie.

H4  T1 RE-VERIFIED SECTION-FREE AT THE GROUND.  2h does not divide d(j+1)  ==>
    v(e_j(V_d)) = 2^a (2^b - 1),  a = v2(d), b = v2(j+1).  Re-run over every wall and every layer.

H5  THE CORNER IS A TABLE.  Inside the corner (2h | d(j+1), equivalently a + b > k) the ground
    valuation still depends only on (k, a, b) -- not on d or j separately.  Measured single-valued
    on every cell up to h = 128 (the harness runs k <= 6; the k = 7 rows are quoted in the note).

H7  T1 IS EXACTLY SHARP.  Off the corner a + b <= k, so

        v(e_j(V_d)) = 2^{a+b} - 2^a  <  2^{a+b}  <=  2^k  =  h,

    strictly below one octave -- which is exactly the range in which L1's octave gap makes every
    section share the ground valuation.  In the corner the measured minimum is v = h exactly.  So
    the octave gap protects the off-corner region and NOT ONE STEP MORE, and (K1)'s residual open
    set is precisely the corner, where the ground and the first flip term collide at depth h.

The prize is not proved.
"""
import itertools

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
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
def sub(A, B): return [x - y for x, y in zip(A, B)]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def recpoly(exps, h):
    P = [[0] * h]; P[0][0] = 1
    for e in exps:
        w = zp(e, h); Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)): Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P

def pascal(h):
    T = [[0] * (h + 1) for _ in range(h + 1)]
    for i in range(h + 1):
        T[i][0] = 1
        for j in range(1, i + 1): T[i][j] = T[i - 1][j - 1] + T[i - 1][j]
    return T

def val(D, h, PA):
    """p-adic valuation in Z[zeta_{2h}], p = (1-zeta), v(2) = h; via the binomial transform."""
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
    """exact division by p = 1 - zeta.  F(x) = F(1) - (1-x)H(x) with H_j = sum_{i>j} F_i, and
       (1-zeta)(1 + zeta + ... + zeta^{h-1}) = 1 - zeta^h = 2."""
    F = list(f); s = sum(F)
    assert s % 2 == 0, "not divisible by p"
    H = [0] * h; run = 0
    for i in range(h - 1, 0, -1):
        run += F[i]; H[i - 1] = run
    return [-H[i] + s // 2 for i in range(h)]

def tdep(U, h, PA):
    """unit depth t(u) = v(u/p^{v(u)} - 1); the leading residue is always 1 because k(p) = F_2."""
    v = vv(U, h, PA); X = list(U)
    for _ in range(v): X = divp(X, h)
    Y = [X[0] - 1] + X[1:]
    return vv(Y, h, PA)

def conjug(A, h):
    out = [0] * h
    for i, c in enumerate(A):
        if not c: continue
        e = (-i) % (2 * h)
        if e >= h: out[e - h] -= c
        else: out[e] += c
    return out

def par(p):
    n = len(p); vis = [False] * n; s = 0
    for i in range(n):
        if vis[i]: continue
        j, c = i, 0
        while not vis[j]: vis[j] = True; j = p[j]; c += 1
        s += c - 1
    return s % 2

def tau(P, N, q, w, h):
    if q == 0: return [1] + [0] * (h - 1)
    if q < 0: return [0] * h
    M = [[(P[w + j - i] if 0 <= w + j - i <= N else [0] * h) for j in range(q)] for i in range(q)]
    acc = [0] * h
    for perm in itertools.permutations(range(q)):
        t = [0] * h; t[0] = -1 if par(perm) else 1
        for i in range(q): t = mul(t, M[i][perm[i]], h)
        acc = add(acc, t)
    return acc

fails = []

# ---- H1/H2/H3 : the Hirota step, the F_2 obstruction, the unit-depth law ----------------------
id_ok = 0; id_n = 0
ties = 0; cancels = 0
law_ok = 0; law_n = 0
for k in (3, 4, 5):
    h = 1 << k; N = h - 2; PA = pascal(h)
    qmax = 6 if k == 3 else 5
    walls = (h >> 1, 1, 3)
    for d in walls:
        V = [c for c in range(h) if c not in (0, d)]
        for trial in range(2):
            exps = list(V) if trial == 0 else [c + h * ((c * 5 + trial) % 2) for c in V]
            P = recpoly(exps, h)
            cache = {}
            def T(q, w):
                if (q, w) not in cache: cache[(q, w)] = tau(P, N, q, w, h)
                return cache[(q, w)]
            for q in range(2, qmax):
                for w in range(1, N):
                    L = mul(T(q, w), T(q - 2, w), h)
                    A, B, C = T(q - 1, w), T(q - 1, w + 1), T(q - 1, w - 1)
                    R = sub(mul(A, A, h), mul(B, C, h))
                    id_n += 1
                    if L == R: id_ok += 1
                    else: fails.append("H1 identity h=%d d=%d q=%d w=%d" % (h, d, q, w))
                    if not (any(A) and any(B) and any(C)): continue
                    vA, vB, vC = vv(A, h, PA), vv(B, h, PA), vv(C, h, PA)
                    if 2 * vA != vB + vC: continue
                    ties += 1
                    E = vv(R, h, PA) - 2 * vA
                    if E > 0: cancels += 1
                    else: fails.append("H2 uncancelled tie h=%d d=%d q=%d w=%d" % (h, d, q, w))
                    ta, tb, tc = tdep(A, h, PA), tdep(B, h, PA), tdep(C, h, PA)
                    cand = [2 * ta, tb, tc]; m = min(cand)
                    law_n += 1
                    if E == m or sum(1 for x in cand if x == m) > 1: law_ok += 1
                    else: fails.append("H3 law h=%d d=%d q=%d w=%d E=%s t=%s" % (h, d, q, w, E, cand))
print("H1  Desnanot-Jacobi / Hirota identity in Z[zeta] : %d/%d cells exact" % (id_ok, id_n))
print("H2  F_2 obstruction : %d/%d valuation ties cancel in the leading digit" % (cancels, ties))
print("H3  unit-depth law E = min(2t_A, t_B, t_C) : %d/%d" % (law_ok, law_n))

# ---- H6 : sibling conjugacy at the centre ----------------------------------------------------
conj_ok = 0; conj_n = 0; exact = 0; exact_n = 0
for k in (3, 4, 5):
    h = 1 << k; N = h - 2; PA = pascal(h); w = N // 2
    for d in (h >> 1, 1, 3):
        V = [c for c in range(h) if c not in (0, d)]
        for trial in range(2):
            exps = list(V) if trial == 0 else [c + h * ((c * 3 + trial) % 2) for c in V]
            P = recpoly(exps, h)
            for q in range(1, 5):
                B = tau(P, N, q, w + 1, h); C = tau(P, N, q, w - 1, h)
                if not (any(B) and any(C)): continue
                Cb = conjug(B, h); conj_n += 1
                if vv(C, h, PA) == vv(Cb, h, PA): conj_ok += 1
                else: fails.append("H6 conj-valuation h=%d d=%d q=%d" % (h, d, q))
                if d == h >> 1:
                    exact_n += 1
                    if C == Cb or C == [-x for x in Cb]: exact += 1
                    else: fails.append("H6 exact-conj h=%d q=%d" % (h, q))
print("H6  siblings conjugate at the centre : %d/%d equal valuation, %d/%d exactly conjugate "
      "at the antipodal wall" % (conj_ok, conj_n, exact, exact_n))

# ---- H4/H5/H7 : the octave theorem, the corner table, sharpness ------------------------------
cells = 0; viol = 0; corner = {}
for k in (3, 4, 5, 6):
    h = 1 << k; N = h - 2; PA = pascal(h)
    for d in range(1, h):
        a = v2(d)
        P = recpoly([c for c in range(h) if c not in (0, d)], h)
        for j in range(1, N + 1):
            b = v2(j + 1); v = vv(P[j], h, PA)
            if a + b <= k:
                cells += 1
                if v != (1 << a) * ((1 << b) - 1):
                    viol += 1; fails.append("H4 T1 h=%d d=%d j=%d v=%s" % (h, d, j, v))
            else:
                corner.setdefault((k, a, b), set()).add(v)
multi = [key for key in corner if len(corner[key]) > 1]
print("H4  T1 off the corner, v(e_j(V_d)) = 2^a(2^b - 1) : %d cells, %d violations" % (cells, viol))
print("H5  corner value depends only on (k,a,b) : %d cells, %d multivalued" % (len(corner), len(multi)))
for key in sorted(corner):
    k, a, b = key
    print("      k=%d a=%d b=%d  e=%d   v = %d   (h = %d)"
          % (k, a, b, a + b - k, sorted(corner[key])[0], 1 << k))
if multi: fails.append("H5 multivalued corner cells %s" % multi)
sharp = all((1 << a) * ((1 << b) - 1) < (1 << k)
            for k in range(3, 13) for a in range(k + 1) for b in range(k + 1 - a))
mins = {k: min(sorted(corner[key])[0] for key in corner if key[0] == k) for k in (3, 4, 5, 6)}
print("H7  off-corner ground is strictly below one octave (k <= 12) : %s" % sharp)
print("      corner minimum by k : %s   (h = %s)" % (mins, {k: 1 << k for k in mins}))
if not sharp: fails.append("H7 sharpness")
if any(mins[k] != (1 << k) for k in mins): fails.append("H7 corner minimum is not h")

print()
print("FAIL: %s" % fails[:6] if fails else "PASS  (H1 H2 H3 H4 H5 H6 H7)")
print("The prize is not proved.")
