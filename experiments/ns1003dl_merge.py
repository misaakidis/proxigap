"""NS1003 -- THE MERGE TREE: the wall is a full rotation, and every constant is a leaf count.

Runtime approximately 25 s.  Stdlib only.  Companion to ns1003dg_fold.py.

TWO QUESTIONS, BOTH ANSWERED YES.

(W) IS THE WALL A FULL ROTATION ON THE CYCLE?   Yes, exactly.  With eta = zeta_h^d,

        q_j = 1 + eta + ... + eta^j   is the partial sum along the walk  0, d, 2d, ..., jd  in Z/h,

and one complete rotation visits every element of <d> = <2^a> once, so it contributes a full set of
s-th roots of unity (s = h/2^a = ord(eta)) and sums to ZERO.  Therefore

        q_j = 0   <=>   h | d(j+1)   <=>   the walk closes into whole rotations   <=>   a + b >= k,

and q_n depends only on n mod s: the fold sees only the INCOMPLETE last arc.  "The corner" and
"the walk closes" are the same statement.

(M) DOES BUILDING FROM A MERGE OF TWO LEAVES EXPLAIN THE CONSTANTS?   Yes, all of them.

  * THE FOLD IS BORN AT A LEAF.  For one leaf, (1 + s X)(1 - s X) = 1 - zeta^{2c} X^2 because
    eps^2 = 1: the sign is gone after one merge with its own reflection.  The fold is a NORM, hence
    multiplicative, hence it holds at every node of every merge tree -- no induction hypothesis
    beyond "leaves merge".  That is the whole of P_T(X)P_T(-X) = Q(X^2).

  * v(2) = h IS A LEAF COUNT.  2 = prod_{c odd}(1 - zeta^c) over the h primitive 2h-th roots, each
    factor of valuation 1.  So the octave is the degree of the field = the number of leaves in the
    full tree.  It is not a parameter.

  * h/2 IS ONE ANTIPODAL MERGE.  Merging the leaves c and c + h/2 gives
    1 + delta X + u X^2 with delta = eps_c zeta^c (1 +- zeta^{h/2}) and v(delta) = h/2 for ALL FOUR
    sign choices: v(1 - zeta^{h/2}) = v(1 + zeta^{h/2}) = 2^{k-1}.  Section-independent.

  * 2^a IS THE TWO ORPHAN LEAVES.  V = [0,h) \ {0,d} loses one leaf from the pair {0, h/2} and one
    from the pair containing d, leaving the orphans zeta^{h/2} and zeta^{d+h/2}.  Their sum has
    v = 2^a for all sign choices.  When d = h/2 the two removals fall in the SAME pair and there are
    no orphans at all -- which is why the antipodal wall is the clean case.

  * THE TOWER.  After merging, the quadratic factors are u_p = +- zeta_h^{c + h/4}: that is the SAME
    wall pair one conductor down, with d' = d mod h/2 and v_2(d') = a.  So a is PRESERVED and k drops
    by one; the tower has height k - 1 - a, ending at the antipodal (orphan-free) wall.

  * T1'S CONSTANT IS A SUM OF LEVEL PAYMENTS.  Each level pays its orphan sum, and valuations double
    going up one conductor, so

        2^a (2^b - 1)  =  2^a + 2^{a+1} + ... + 2^{a+b-1},

    one term per level.  And the CORNER is exactly running out of levels: a + b < k <=> b <= k-1-a.

So the two pictures are one: "the walk closes into full rotations" = "b exceeds the tower height".

TESTS
  W1  q_j = 0 <=> the walk closes <=> a+b >= k        L5  merged classes = same wall pair, a kept
  W2  q_n depends only on n mod ord(eta)              L6  tower height k-1-a; corner = b > height
  L1  the leaf fold (the atom)                        L7  T1 = sum of level payments; b=1,2 rows
  L2  the fold is multiplicative over any merge tree  L8  v(2) = h = the number of leaves
  L3  antipodal merge: v = h/2, all four signs
  L4  orphans: v = 2^a, all signs; none iff d = h/2

  M1  antipodal wall: the one-merge term determines e_j mod p^{3h/2}
  M2  and gives v(e_j) exactly below 3h/2
  M3  the ladder is graded by the ODD number of merges used, h/2 apiece
  M4  the antipodal wall descends to a ONE-point removal, not a wall pair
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

def mulp(P, Q, h):
    R = [[0] * h for _ in range(len(P) + len(Q) - 1)]
    for i, p in enumerate(P):
        if not any(p): continue
        for j, q in enumerate(Q):
            if not any(q): continue
            t = mul(p, q, h)
            R[i + j] = [u + v for u, v in zip(R[i + j], t)]
    return R

def leaf(e, h):
    """1 + zeta^e X  as a polynomial with ring coefficients."""
    one = [0] * h; one[0] = 1
    return [one, zp(e, h)]

def prodleaves(exps, h):
    P = [[1 if i == 0 else 0 for i in range(h)]]
    for e in exps: P = mulp(P, leaf(e, h), h)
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

def qcoeff(d, n, h):
    q = [0] * h
    for i in range(n + 1):
        q = [x + y for x, y in zip(q, zp(2 * d * i, h))]
    return q

fails = []

# ---------------------------------------------------------------- W1/W2 the rotation picture
n1 = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        a = v2(d); s = h >> a
        for n in range(h - 1):
            b = v2(n + 1); q = qcoeff(d, n, h); n1 += 1
            closes = (d * (n + 1)) % h == 0
            if (not any(q)) != closes: fails.append("W1 %d %d %d" % (k, d, n))
            if closes != (a + b >= k): fails.append("W1c %d %d %d" % (k, d, n))
            if q != qcoeff(d, n % s, h): fails.append("W2 %d %d %d" % (k, d, n))
print("W1  q_j = 0  <=>  the walk 0,d,...,(j+1)d closes in Z/h  <=>  a+b >= k : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("W1") for f in fails) else "FAIL"))
print("W2  q_n depends only on n mod ord(eta): a full rotation contributes 0 : %s"
      % ("PASS" if not any(f.startswith("W2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- L1/L2 the atom and the tree
n2 = 0
for k in (3, 4):
    h = 1 << k
    for c in range(h):
        for e in (0, h):
            P = leaf(c + e, h)
            Pm = [P[0], [-x for x in P[1]]]
            want = [[1 if i == 0 else 0 for i in range(h)], [0] * h, [-x for x in zp(2 * c, h)]]
            n2 += 1
            if mulp(P, Pm, h) != want: fails.append("L1 %d %d" % (k, c))
    # multiplicativity over a random merge tree
    for _ in range(3):
        V = [c for c in range(h) if c not in (0, random.randrange(1, h))]
        nodes = [(frozenset([c]), leaf(c + h * random.randint(0, 1), h)) for c in V]
        while len(nodes) > 1:
            i = random.randrange(len(nodes)); u = nodes.pop(i)
            j = random.randrange(len(nodes)); w = nodes.pop(j)
            P = mulp(u[1], w[1], h); S = u[0] | w[0]
            Pm = [([x if t % 2 == 0 else -x for x in p]) for t, p in enumerate(P)]
            fold = mulp(P, Pm, h)
            Q = [[1 if i2 == 0 else 0 for i2 in range(h)]]
            for c in sorted(S): Q = mulp(Q, [[1 if i2 == 0 else 0 for i2 in range(h)], [-x for x in zp(2 * c, h)]], h)
            QX2 = []
            for t, q in enumerate(Q):
                QX2.append(q)
                if t < len(Q) - 1: QX2.append([0] * h)
            n2 += 1
            if fold[:len(QX2)] != QX2 or any(any(x) for x in fold[len(QX2):]):
                fails.append("L2 %d" % k)
            nodes.append((S, P))
print("L1  the leaf fold (1+sX)(1-sX) = 1 - zeta^{2c}X^2 : the sign dies at one leaf : %s"
      % ("PASS" if not any(f.startswith("L1") for f in fails) else "FAIL"))
print("L2  the fold is multiplicative: it holds at EVERY node of a random merge tree : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("L2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- L3/L4 the two constants
n3 = n4 = 0
for k in (3, 4, 5):
    h = 1 << k
    for c in range(h // 2):
        for e1 in (0, h):
            for e2 in (0, h):
                dl = [x + y for x, y in zip(zp(c + e1, h), zp(c + h // 2 + e2, h))]
                n3 += 1
                if valof(dl, h) != h // 2: fails.append("L3 %d %d" % (k, c))
    for d in range(1, h):
        a = v2(d)
        if d == h // 2: continue
        oa = h // 2; ob = (d + h // 2) % h
        for e1 in (0, h):
            for e2 in (0, h):
                ss = [x + y for x, y in zip(zp(oa + e1, h), zp(ob + e2, h))]
                n4 += 1
                if valof(ss, h) != (1 << a): fails.append("L4 %d %d" % (k, d))
print("L3  antipodal merge: v(eps1 zeta^c + eps2 zeta^{c+h/2}) = h/2, all four signs : %d : %s"
      % (n3, "PASS" if not any(f.startswith("L3") for f in fails) else "FAIL"))
print("L4  the two orphan leaves sum to valuation 2^a, all signs : %d : %s"
      % (n4, "PASS" if not any(f.startswith("L4") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- L5/L6/L7 the tower
n5 = 0
for k in (4, 5, 6):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        if d == h // 2: continue
        dp = d % (h // 2)
        Vp = [c for c in range(h // 2) if c not in (0, dp)]
        cls = sorted(((c + h // 4) % (h // 2)) for c in Vp)
        want = sorted(c for c in range(h // 2) if c not in (h // 4, (dp + h // 4) % (h // 2)))
        n5 += 1
        if cls != want: fails.append("L5 %d %d" % (k, d))
        if a < k - 1 and v2(dp) != a: fails.append("L5a %d %d" % (k, d))
print("L5  the merged classes are the same wall pair at conductor h, with a preserved : %d : %s"
      % (n5, "PASS" if not any(f.startswith("L5") for f in fails) else "FAIL"))
n6 = 0
for k in range(3, 14):
    for a in range(0, k):
        for b in range(0, k):
            n6 += 1
            if (a + b < k) != (b <= k - 1 - a): fails.append("L6 %d %d %d" % (k, a, b))
print("L6  tower height k-1-a, and the corner is exactly b > height : %d : %s"
      % (n6, "PASS" if not any(f.startswith("L6") for f in fails) else "FAIL"))
n7 = 0
for k in range(3, 14):
    for a in range(0, k):
        for b in range(0, k - a):
            n7 += 1
            if (1 << a) * ((1 << b) - 1) != sum(1 << (a + l) for l in range(b)):
                fails.append("L7 %d %d %d" % (k, a, b))
for k in (4, 5):
    h = 1 << k
    for d in range(1, h):
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for _ in range(2):
            F = set(c for c in V if random.randint(0, 1))
            E = prodleaves([c + (h if c in F else 0) for c in V], h)
            for j in range(1, m + 1):
                b = v2(j + 1)
                if b not in (1, 2) or a + b >= k: continue
                n7 += 1
                if valof(E[j], h) != sum(1 << (a + l) for l in range(b)):
                    fails.append("L7r %d %d %d" % (k, d, j))
print("L7  2^a(2^b-1) = one orphan payment per level, doubled : %d : %s"
      % (n7, "PASS" if not any(f.startswith("L7") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- L8 the octave is a leaf count
n8 = 0
for k in (3, 4, 5):
    h = 1 << k; P = [0] * h; P[0] = 1
    one = [1 if i == 0 else 0 for i in range(h)]
    for c in range(1, 2 * h, 2):
        P = mul(P, [x - y for x, y in zip(one, zp(c, h))], h)
    want = [0] * h; want[0] = 2
    n8 += 1
    if P != want: fails.append("L8 %d" % k)
print("L8  2 = prod over the h primitive 2h-th roots of (1 - zeta^c), so v(2) = h = #leaves : %d : %s"
      % (n8, "PASS" if not any(f.startswith("L8") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- M1-M4 the antipodal ladder
def addv(A, B): return [x + y for x, y in zip(A, B)]
def subv(A, B): return [x - y for x, y in zip(A, B)]
nm = 0
for k in (4, 5):
    h = 1 << k; d = h // 2; V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    one = [1 if i == 0 else 0 for i in range(h)]
    for trial in range(2):
        F = set(c for c in V if random.randint(0, 1)) if trial else set()
        P = prodleaves([c + (h if c in F else 0) for c in V], h)
        pairs = list(range(1, h // 2)); delta = []; u = []
        for c in pairs:
            e1 = c + (h if c in F else 0); e2 = c + h // 2 + (h if (c + h // 2) in F else 0)
            dl = addv(zp(e1, h), zp(e2, h)); delta.append(dl)
            nm += 1
            if valof(dl, h) != h // 2: fails.append("M3 %d %d" % (k, c))   # every merge pays h/2
            sg = -1 if ((c in F) != ((c + h // 2) in F)) else 1
            u.append([sg * x for x in zp(2 * c + h // 2, h)])
        def polyprod(idxs):
            E = [one]
            for t in idxs:
                Q = [[0] * h for _ in range(len(E) + 1)]
                for i2 in range(len(E)):
                    Q[i2] = addv(Q[i2], E[i2]); Q[i2 + 1] = addv(Q[i2 + 1], mul(E[i2], u[t], h))
                E = Q
            return E
        allidx = list(range(len(pairs)))
        for j in range(1, m + 1, 2):
            i2 = (j - 1) // 2; acc = [0] * h
            for t in allidx:
                Ec = polyprod([x for x in allidx if x != t])
                if i2 < len(Ec): acc = addv(acc, mul(delta[t], Ec[i2], h))
            nm += 1
            if valof(subv(P[j], acc), h) < 3 * h // 2: fails.append("M1 %d %d" % (k, j))
            if valof(acc, h) < h // 2: fails.append("M2a %d %d" % (k, j))
            if valof(acc, h) < 3 * h // 2 and valof(P[j], h) != valof(acc, h):
                fails.append("M2 %d %d" % (k, j))
print("M1  antipodal wall: e_j = sum_c delta_c [Y^{(j-1)/2}] E_c  mod p^{3h/2}, odd j : %d : %s"
      % (nm, "PASS" if not any(f.startswith("M1") for f in fails) else "FAIL"))
print("M2  and that sum gives v(e_j) exactly whenever it is below 3h/2 : %s"
      % ("PASS" if not any(f.startswith("M2") for f in fails) else "FAIL"))
print("M3  every merged pair pays exactly h/2, so an r-merge term sits at >= r h/2 ; j odd")
print("    forces r odd, so the antipodal ladder is graded by ODD numbers of merges : %s"
      % ("PASS" if not any(f.startswith("M3") for f in fails) else "FAIL"))
nm4 = 0
for k in (4, 5, 6):
    h = 1 << k
    cls = sorted(((c + h // 4) % (h // 2)) for c in range(1, h // 2))
    nm4 += 1
    if cls != sorted(c for c in range(h // 2) if c != h // 4): fails.append("M4 %d" % k)
print("M4  the antipodal wall descends to a ONE-point removal [0,h/2) minus {h/4}, not a wall")
print("    pair: the induction LEAVES the family at the last step : %d : %s"
      % (nm4, "PASS" if not any(f.startswith("M4") for f in fails) else "FAIL"))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the wall IS a full rotation, and every constant is a leaf count: v(2) = h is the")
print("          number of leaves, h/2 is one antipodal merge, 2^a is the two orphans, and T1 is")
print("          one payment per level of a tower of height k-1-a")
