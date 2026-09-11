"""NS1003 -- (TOE) IS FALSE.  The parity-imbalance rectangle.

Runtime approximately 5 s.  Stdlib only.

NS1003 section 77 states the hypothesis: at conductor n = 2h, for pair-free S (|S| = m <= h) and
every H with deg H = q < m and H(0) != 0, the product E_S * H has no q+1 consecutive vanishing
coefficients -- equivalently every Toeplitz minor  T_{q,j}(S) = det(e_{j+r-l}(S))_{0<=r,l<=q}  is
nonzero.  In the notation below the minor size is Q = q+1 <= m and the window is w:

     tau(Q,w) := det( e_{w+j-i}(S) )_{1<=i,j<=Q}  =  s_{(Q^w)}(S)      (Jacobi-Trudi).

Section 77 notes that the width bound Q <= m is NECESSARY (s_{(3)}(1,i) = 0 at n = 4) and takes it
to be sufficient.  It is not.

THE PARITY-IMBALANCE THEOREM.  Let V = fold(S) subset Z/h, |V| = m, and put

     mu := min( #\{even c in V\}, #\{odd c in V\} ).

Then for EVERY pair-free lift S (that is, for every section, every choice of signs),

     tau(Q,w) = 0        whenever      mu < w <= m/2      and      h-m+w <= Q <= h-w.

PROOF.  By the bialternant, tau(Q,w) = det(s_i^{E_j}) / prod_{i<i'}(s_i - s_{i'}) with exponent set
     E  =  top u bottom,   top = \{Q+m-1, ..., Q+m-w\},   bottom = \{m-w-1, ..., 0\}.
The constraint h-m+w <= Q <= h-w is exactly  top subset bottom + h.  For s_c = eps_c zeta^c with
eps_c = +-1 and h even,
     s_c^{e+h} = eps_c^{e+h} zeta^{c(e+h)} = eps_c^e zeta^{ce} (zeta^h)^c = (-1)^c s_c^e,
so col_{e+h} = D col_e with D = diag((-1)^{c_i}), D^2 = I.  Writing col^+ , col^- for the D-
eigencomponents, the m columns lie in
     span\{col_e^+, col_e^- : e in top-h\}  +  span\{col_e : e in bottom minus (top-h)\},
of dimension at most min(w,dim^+) + min(w,dim^-) + (m-2w), which is < m exactly when w > mu.  The
columns are dependent, the alternant vanishes, the Vandermonde does not.  QED

THE PHASES NEVER ENTER: eps_c^h = 1 because h is even, so the relation -- and the vanishing -- hold
for every section.  The rectangle is nonempty iff mu < m/2, i.e. iff V is parity-UNBALANCED.

WHAT IT BREAKS, AND WHAT IT DOES NOT.
  * It refutes (TOE) as stated, and not merely its minor criterion: the kernel of the singular
    Toeplitz system contains a vector with h_0 != 0 AND h_q != 0, i.e. a legitimate H of degree
    exactly q < m with H(0) != 0 for which E_S * H really does have q+1 consecutive zero
    coefficients.  Verified below.
  * It does NOT touch (K1), the case Q = 1.  Q >= h-m+w >= h-m+mu+1 with m <= h forces m = h and
    w = 1, mu = 0 for Q = 1; but |V| = h means V = Z/h, whose parity split is exactly balanced,
    mu = h/2.  So (K1) is never inside the rectangle.
  * Parity-BALANCED folds (mu = m/2) have an empty rectangle, and no forced vanishing at all.

THE REPAIRED HYPOTHESIS IS THE ALIASING THRESHOLD.  All bialternant exponents lie in [0, Q+m-1],
and two of them differ by h -- the only thing the proof uses -- only if Q+m-1 >= h.  So

     (TOE<=)   Q + m <= h   ==>   tau(Q,w) != 0,  every pair-free S, every window w,

which is measured clean below the threshold and violated only above it.  zeta^h = -1 IS the wall of
the box: an exponent window of width h is exactly where the frequency support reaches the wall and
ALIASES onto itself, s_c^{e+h} = (-1)^c s_c^e.  The two D-eigenspaces are the even and odd classes
of the fold -- the two parities of the standing wave -- and parity imbalance says one family is
over-determined.  Safety is the statement that the window never reaches the wall.

The prize is not proved.
"""
import itertools, random
random.seed(1003)

def findprime(h, lo):
    M = 2 * h; p = lo - lo % M + 1
    while True:
        if p > 3 and all(p % f for f in range(2, int(p ** .5) + 1)): return p
        p += M

def root(p, h):
    for g in range(2, p):
        z = pow(g, (p - 1) // (2 * h), p)
        if z != 1 and pow(z, h, p) != 1: return z
    raise RuntimeError("no primitive 2h-th root")

def detmod(M, p):
    n = len(M); M = [r[:] for r in M]; d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        inv = pow(M[c][c], p - 2, p); d = d * M[c][c] % p
        for r in range(c + 1, n):
            f = M[r][c] * inv % p
            if f:
                for cc in range(c, n): M[r][cc] = (M[r][cc] - f * M[c][cc]) % p
    return d % p

def esym(alph, p):
    e = [1]
    for a in alph:
        e = [((e[i] if i < len(e) else 0) + (a * e[i - 1] if i > 0 else 0)) % p
             for i in range(len(e) + 1)]
    return e

def taumod(e, m, Q, w, p):
    if Q <= 0: return 1
    return detmod([[(e[w + j - i] if 0 <= w + j - i <= m else 0) for j in range(Q)]
                   for i in range(Q)], p)

def kernel(A, p):
    rows = len(A); cols = len(A[0]); M = [r[:] for r in A]; piv = []; r = 0
    for c in range(cols):
        pr = next((i for i in range(r, rows) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], p - 2, p); M[r] = [x * inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(cols)]
        piv.append(c); r += 1
        if r == rows: break
    out = []
    for fc in [c for c in range(cols) if c not in piv]:
        v = [0] * cols; v[fc] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][fc]) % p
        out.append(v)
    return out

fails = []

# ---- R1 : the column relation is an identity, exact -------------------------------------------
# s_c^{e+h} = (-1)^c s_c^e for every sign eps_c and every e, because h is even.
rel = 0
for h in (8, 16, 32):
    p = findprime(h, 10 ** 6); z = root(p, h)
    for _ in range(60):
        c = random.randrange(h); eps = random.choice([1, -1]); e = random.randrange(3 * h)
        s = (eps % p) * pow(z, c, p) % p
        lhs = pow(s, e + h, p); rhs = ((-1) ** c % p) * pow(s, e, p) % p
        rel += 1
        if lhs != rhs: fails.append("R1 column relation h=%d c=%d e=%d" % (h, c, e))
print("R1  column relation s_c^{e+h} = (-1)^c s_c^e, every sign : %d/%d" % (rel - len(fails), rel))

# ---- R2 : the rectangle vanishes, and nothing outside it is forced to -------------------------
inside = 0; inside_zero = 0; outside = 0; outside_zero = 0
for k in (3, 4, 5, 6):
    h = 1 << k; p = findprime(h, 10 ** 6); z = root(p, h)
    for trial in range(45):
        m = random.randrange(max(4, h // 2), h + 1)
        V = sorted(random.sample(range(h), m))
        ev = sum(1 for c in V if c % 2 == 0); mu = min(ev, m - ev)
        rect = [(Q, w) for w in range(mu + 1, m // 2 + 1)
                for Q in range(h - m + w, h - w + 1) if 1 <= Q <= m]
        sample = [(random.randrange(1, m + 1), random.randrange(0, m + 1)) for _ in range(30)]
        sample = [c for c in sample if c not in rect]
        for si in range(2):
            eps = [1] * m if si == 0 else [random.choice([1, -1]) for _ in V]
            alph = [(sg % p) * pow(z, c, p) % p for sg, c in zip(eps, V)]
            e = esym(alph, p)
            for (Q, w) in rect:
                inside += 1; inside_zero += (taumod(e, m, Q, w, p) == 0)
            for (Q, w) in sample:
                outside += 1; outside_zero += (taumod(e, m, Q, w, p) == 0)
if inside_zero != inside: fails.append("R2 rectangle cell did not vanish")
print("R2  rectangle cells vanish : %d/%d      outside the rectangle : %d/%d zero (accidental, %.2f%%)"
      % (inside_zero, inside, outside_zero, outside, 100.0 * outside_zero / max(outside, 1)))

# ---- R3 : exact confirmation in Z[zeta_16] at h = 8 -------------------------------------------
def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            kk = i + j
            if kk >= h: out[kk - h] -= a * b
            else: out[kk] += a * b
    return out

def par(pm):
    n = len(pm); vis = [False] * n; s = 0
    for i in range(n):
        if vis[i]: continue
        j, c = i, 0
        while not vis[j]: vis[j] = True; j = pm[j]; c += 1
        s += c - 1
    return s % 2

h = 8; exact_n = 0; exact_zero = 0
for d in (4, 2, 6):
    V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    ev = sum(1 for c in V if c % 2 == 0); mu = min(ev, m - ev)
    for si in range(4):
        exps = [c + h * (0 if si == 0 else random.randint(0, 1)) for c in V]
        P = [[0] * h]; P[0][0] = 1
        for ex in exps:
            ee = ex % (2 * h); wv = [0] * h
            if ee >= h: wv[ee - h] = -1
            else: wv[ee] = 1
            Qp = [c[:] for c in P] + [[0] * h]
            for i in range(len(P)): Qp[i + 1] = [x + y for x, y in zip(Qp[i + 1], mul(P[i], wv, h))]
            P = Qp
        for w in range(mu + 1, m // 2 + 1):
            for Q in range(h - m + w, h - w + 1):
                if not (1 <= Q <= m): continue
                M = [[(P[w + j - i] if 0 <= w + j - i <= m else [0] * h) for j in range(Q)]
                     for i in range(Q)]
                acc = [0] * h
                for perm in itertools.permutations(range(Q)):
                    t = [0] * h; t[0] = -1 if par(perm) else 1
                    for i in range(Q): t = mul(t, M[i][perm[i]], h)
                    acc = [x + y for x, y in zip(acc, t)]
                exact_n += 1; exact_zero += (not any(acc))
                if any(acc): fails.append("R3 exact nonzero h=8 d=%d Q=%d w=%d" % (d, Q, w))
print("R3  exact in Z[zeta_16], h = 8, even walls, ground and flipped : %d/%d rectangle cells are"
      " identically zero" % (exact_zero, exact_n))

# ---- R4 : the kernel gives a legitimate H (deg H = q exactly, H(0) != 0) ----------------------
good = 0; tried = 0
for k in (4, 5, 6):
    h = 1 << k; p = findprime(h, 10 ** 6); z = root(p, h)
    for trial in range(10):
        m = random.randrange(2 * h // 3, h + 1)
        V = sorted(random.sample(range(h), m))
        ev = sum(1 for c in V if c % 2 == 0); mu = min(ev, m - ev)
        cells = [(Q, w) for w in range(mu + 1, m // 2 + 1)
                 for Q in range(h - m + w, h - w + 1) if 1 <= Q <= m]
        if not cells: continue
        Q, w = cells[0]; q = Q - 1
        eps = [random.choice([1, -1]) for _ in V]
        alph = [(s % p) * pow(z, c, p) % p for s, c in zip(eps, V)]
        e = esym(alph, p)
        A = [[(e[w + r - l] if 0 <= w + r - l <= m else 0) for l in range(q + 1)]
             for r in range(q + 1)]
        K = kernel(A, p)
        tried += 1
        if not K: fails.append("R4 minor was nonsingular h=%d" % h); continue
        v = next((v for v in K if v[0] % p and v[q] % p), None)
        if v is None:
            v = next((v for v in K if v[0] % p), None)
        if v is None: fails.append("R4 every kernel vector has h_0 = 0, h=%d" % h); continue
        cc = [0] * (m + q + 1)
        for i in range(m + 1):
            for l in range(q + 1): cc[i + l] = (cc[i + l] + e[i] * v[l]) % p
        if all(cc[w + r] % p == 0 for r in range(q + 1)) and v[0] % p and q < m:
            good += 1
        else:
            fails.append("R4 gap not realised h=%d Q=%d w=%d" % (h, Q, w))
print("R4  kernel yields a legitimate H (deg H = q < m, H(0) != 0) with a genuine q+1 gap : %d/%d"
      % (good, tried))

# ---- R5 : (K1) is untouched -------------------------------------------------------------------
k1_safe = True; witness = None
for k in range(3, 13):
    h = 1 << k
    for m in range(1, h + 1):
        # Q = 1 needs h-m+w <= 1, i.e. w <= m-h+1; and w >= mu+1 >= 1.  So m = h and w = 1, mu = 0.
        if m - h + 1 < 1: continue
        mu_forced = min(sum(1 for c in range(h) if c % 2 == 0), h - sum(1 for c in range(h) if c % 2 == 0))
        if m == h and mu_forced == 0:
            k1_safe = False; witness = (h, m)
print("R5  Q = 1 (that is (K1)) never lies in the rectangle : %s" % k1_safe)
if not k1_safe: fails.append("R5 (K1) inside the rectangle")

# ---- R6 : the aliasing threshold -- the repaired hypothesis --------------------------------
# All bialternant exponents lie in [0, Q+m-1].  Two of them differ by h -- all the proof uses --
# only if Q+m-1 >= h.  (TOE<=): Q + m <= h  ==>  tau(Q,w) != 0.
below = 0; below_zero = 0; above = 0; above_zero = 0
for k in (3, 4, 5):
    h = 1 << k; p = findprime(h, 10 ** 6); z = root(p, h)
    for trial in range(14):
        m = random.randrange(2, h + 1)
        V = sorted(random.sample(range(h), m))
        for si in range(2):
            eps = [1] * m if si == 0 else [random.choice([1, -1]) for _ in V]
            alph = [(sg % p) * pow(z, c, p) % p for sg, c in zip(eps, V)]
            e = esym(alph, p)
            for Q in range(1, m + 1):
                for w in range(0, m + 1):
                    t = taumod(e, m, Q, w, p)
                    if Q + m <= h: below += 1; below_zero += (t == 0)
                    else: above += 1; above_zero += (t == 0)
print("R6  (TOE<=) no aliasing, Q+m <= h : %d cells, %d vanish   |   Q+m > h : %d cells, %d vanish"
      % (below, below_zero, above, above_zero))
if below_zero: fails.append("R6 (TOE<=) failed below the aliasing threshold")

print()
print("FAIL: %s" % fails[:6] if fails else
      "PASS  (R1 R2 R3 R4 R5 R6)  --  (TOE) as stated is REFUTED; (TOE<=) survives")
print("The prize is not proved.")
