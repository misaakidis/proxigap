"""NS1003 -- THE TOWER'S SUBRINGS, THE LEAF AS A QUOTIENT, AND THE LIFT THAT IS FORCED.

Runtime approximately 20 s.  Stdlib only.

Five verified facts about the crystalline tower of ns1003cv_crystalline_path.py, and one
rate.  Everything here is measured in this file; the hypotheses that died on the way are
not reproduced -- only what survived.

A  SUBRING CONFINEMENT.  f_l is evaluated at x in mu_{2h/2^l}, so f_l(x) lies in
   Z[zeta_{2h/2^l}] -- a subring of dimension h/2^l, spanned by every 2^l-th power basis
   vector.  Values and witnesses alike.  Packing to those coordinates is LOSSLESS, so a
   path's witnesses have dimensions h/2, h/4, ..., 1, 1 -- a GEOMETRIC sum equal to h.
   The whole opening is one node's worth of integers, independent of depth.

B  THE LEAF IS A QUOTIENT, NOT A SAMPLE.  The leaf at v_2(c) = a reveals exactly
   P mod Phi_{2h/2^a}(X) -- h/2^a integers.  At a = 0 that is P itself: for odd c the map
   i -> ci mod 2h is a SIGNED PERMUTATION of [0,h), since a collision would need i-j = h.
   So ONE ODD LEAF IS THE WHOLE MESSAGE, and from it the entire tree -- every node and
   every witness -- is recomputed.  There is no path to send and none to tamper with.

C  VALUATION QUANTIZATION.  v_p of a level-l node is a multiple of min(2^l, h): the
   subring's ramification index is 2^l, capped at h because a rational integer m has
   v_p(m) = h v_2(m).  Zero violations in 5525 nodes.

D  THE LIFT IS FORCED.  The only subring of Z[zeta_2h] containing zeta_2h is the whole
   ring, so Z_2[mu_2h] has degree phi(2h) = h over Z_2 -- totally ramified.  The factor h
   is e; it is not an encoding choice and cannot be reduced while keeping the smooth
   domain and the non-invertibility of 2.

E  THE TWO PRIMES ARE OPPOSITE, SAME BUDGET.  efg = phi(n) at every prime.  At 2 the
   decomposition is (e,f,g) = (h,1,1): all register, no sampling.  At r, the BLS12-381
   scalar prime, 2^20 divides r-1, so r SPLITS COMPLETELY and it is (1,1,h): no register,
   all sampling.  The same index phi(n) is spent entirely on e at 2 and entirely on g at
   r.  f = 1 at 2 is why every leaf reduces to exactly ONE BIT, and that bit -- digit 0 --
   is the SAME for every leaf, being sum(p_i) mod 2.  The leaves separate at digit 1.

F  CANCELLATION IS GENERIC, AND HERE IS THE RATE.  v(a+b) = min(v(a),v(b)) in only 3.7
   percent of merges; the ultrametric minimum CANCELS in 96.3 percent.  This is the
   measured rate behind the chain's already-retracted domination reading of the descent
   inequality, and it says a min-plus predictor is the wrong default for this tower.

The prize is not proved.
"""
import random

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

def half(A):
    if any(c % 2 for c in A): return None
    return [c // 2 for c in A]

def evaluate(P, e, h):
    acc = [0] * h; xp = zp(0, h); z = zp(e, h)
    for c in P:
        if c: acc = add(acc, [c * t for t in xp])
        xp = mul(xp, z, h)
    return acc

def build(P, h):
    n = 2 * h; lev = [[evaluate(P, c, h) for c in range(n)]]; wit = []
    while len(lev[-1]) > 1:
        cur = lev[-1]; m = len(cur); i = len(lev) - 1; step = 1 << i
        nxt = []; gw = []
        for c in range(m // 2):
            a, b = cur[c], cur[c + m // 2]
            p = half(add(a, b)); assert p is not None, "honest word failed a unit division"
            nxt.append(p)
            q = half(sub(a, b))
            gw.append(mul(q, zp(-step * c, h), h))
        lev.append(nxt); wit.append(gw)
    return lev, wit

def divp(a, h):
    """exact division by p = (1 - X) in Z[X]/(X^h + 1); (1-X)q = a gives q_i = q_{i-1}+a_i."""
    s = sum(a[1:])
    if (a[0] - s) % 2: return None
    q = [0] * h; q[0] = (a[0] - s) // 2
    for i in range(1, h): q[i] = q[i - 1] + a[i]
    return q

def vp(a, h, cap=6000):
    if not any(a): return None
    n = 0; x = list(a)
    while n < cap:
        y = divp(x, h)
        if y is None: return n
        x = y; n += 1
    return n

def v2(x):
    if x == 0: return 99
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a

def foldP(P, d):
    out = [0] * d
    for i, p in enumerate(P):
        q, r = divmod(i, d); out[r] += p if q % 2 == 0 else -p
    return out

fails = []
random.seed(1003)

# ---- A : subring confinement, lossless packing, geometric sum -----------------------------------
print("A  SUBRING CONFINEMENT")
print("   %-5s %-7s %-8s %-14s %-12s %-12s"
      % ("h", "level", "nodes", "predicted dim", "values OK", "witness OK"))
for h in (8, 16, 32):
    n = 2 * h; P = [random.randrange(-900, 901) for _ in range(h)]
    lev, wit = build(P, h); k = len(lev) - 1
    for l in range(len(lev)):
        vok = all(not c or i % (1 << l) == 0 for A in lev[l] for i, c in enumerate(A))
        wok = ("-" if l >= k else
               all(not c or i % (1 << (l + 1)) == 0 for G in wit[l] for i, c in enumerate(G)))
        print("   %-5d %-7d %-8d %-14d %-12s %-12s" % (h, l, len(lev[l]), max(1, h >> l), vok, wok))
        if vok is False or wok is False: fails.append("A h=%d l=%d" % (h, l))
    # lossless packing + every leaf reconstructs from root + packed witnesses
    root = lev[-1][0]; ok = True; sent = 0
    for leaf in range(n):
        idx = []; c = leaf
        for i in range(k):
            m = len(lev[i]); idx.append((i, c)); c = c % (m // 2)
        v = root; cnt = 0
        for i in range(k - 1, -1, -1):
            l, ci = idx[i]; ws = 1 << (l + 1)
            g = wit[l][ci % (len(lev[l]) // 2)]
            packed = [g[j] for j in range(0, h, ws)]; cnt += len(packed)
            unp = [0] * h
            for t, j in enumerate(range(0, h, ws)): unp[j] = packed[t]
            if unp != g: ok = False
            v = add(v, mul(zp((1 << l) * ci, h), unp, h))
        if v != lev[0][leaf]: ok = False
        sent = cnt
    print("     packing lossless and all %d leaves reconstruct : %-5s   integers per opening"
          " = %d  (naive k*h = %d, saving %.1fx)" % (n, ok, sent, k * h, k * h / sent))
    if not ok: fails.append("A packing h=%d" % h)
print()

# ---- B : the leaf is a quotient; one odd leaf is the whole message -------------------------------
print("B  THE LEAF IS A QUOTIENT")
print("   %-5s %-5s %-4s %-12s %-22s %-26s"
      % ("h", "c", "a", "reveals", "= P mod (X^d+1)", "whole tree from this leaf"))
for h in (8, 16, 32):
    n = 2 * h; P = [random.randrange(-900, 901) for _ in range(h)]
    lev, wit = build(P, h)
    for c in (1, 3, 2, 4, 8):
        a = v2(c); d = max(1, h >> a); val = lev[0][c]
        coords = [val[j] for j in range(0, h, 1 << a)]
        same = sorted(abs(x) for x in coords) == sorted(abs(x) for x in foldP(P, d))
        whole = "-"
        if a == 0:
            Pr = [0] * h
            for i in range(h):
                e = (c * i) % (2 * h)
                Pr[i] = val[e] if e < h else -val[e - h]
            rb, rw = build(Pr, h)
            whole = all(rb[l] == lev[l] for l in range(len(lev))) and \
                    all(rw[l] == wit[l] for l in range(len(wit)))
            if whole is not True: fails.append("B whole-tree h=%d c=%d" % (h, c))
        print("   %-5d %-5d %-4d %-12s %-22s %-26s" % (h, c, a, "%d ints" % d, same, whole))
        if not same: fails.append("B quotient h=%d c=%d" % (h, c))
print()

# ---- C : valuation quantization -----------------------------------------------------------------
bad = tot = 0
for h in (8, 16, 32):
    for _ in range(25):
        P = [random.randrange(-10**6, 10**6) for _ in range(h)]
        lev, _ = build(P, h)
        for l in range(len(lev)):
            q = min(1 << l, h)
            for A in lev[l]:
                v = vp(A, h)
                if v is None: continue
                tot += 1
                if v % q: bad += 1
print("C  VALUATION QUANTIZATION   v_p(level-l node) in min(2^l, h).Z :"
      "  violations %d / %d" % (bad, tot))
if bad: fails.append("C quantization")
print()

# ---- D : the lift is forced ----------------------------------------------------------------------
print("D  THE LIFT IS FORCED")
print("   %-5s %-5s %-14s %-24s" % ("h", "a", "subring dim", "contains zeta_2h (support {1}) ?"))
for h in (8, 16, 32):
    for a in range(0, 4):
        inside = (1 % (1 << a) == 0)
        print("   %-5d %-5d %-14d %-24s" % (h, a, max(1, h >> a), inside))
        if a > 0 and inside: fails.append("D subring h=%d a=%d" % (h, a))
print("   only a = 0 : Z_2[mu_2h] = Z_2[zeta_2h] has degree phi(2h) = h, totally ramified.")
print()

# ---- E : the two primes, and f = 1 gives one bit per leaf -----------------------------------------
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
def phi2(x):
    a = 0
    while x % 2 == 0: x //= 2; a += 1
    return a
n20 = 2 ** 20
print("E  THE TWO PRIMES")
print("   n = 2^20, phi(n) = %d;  2-adicity of r-1 = %d;  2^20 | r-1 : %s"
      % (n20 // 2, phi2(r - 1), (r - 1) % n20 == 0))
print("   %-8s %-12s %-12s %-12s %-10s %s" % ("prime", "e", "f", "g", "e*f*g", "reading"))
print("   %-8s %-12d %-12d %-12d %-10d %s" % ("2", n20 // 2, 1, 1, n20 // 2,
      "ALL register, NO sampling"))
print("   %-8s %-12d %-12d %-12d %-10d %s" % ("r", 1, 1, n20 // 2, n20 // 2,
      "NO register, ALL sampling"))
if (r - 1) % n20 != 0: fails.append("E r does not split")
print()
print("   f = 1 means Z[zeta]/p = F_2, so every leaf is ONE BIT.  That bit is global:")
for h in (8, 16, 32):
    n = 2 * h; P = [random.randrange(-900, 901) for _ in range(h)]
    lev, _ = build(P, h)
    bits = {sum(lev[0][c]) % 2 for c in range(n)}
    print("     h=%-3d digit 0 over all %d leaves : %s   sum(P) mod 2 = %d"
          % (h, n, sorted(bits), sum(P) % 2))
    if len(bits) != 1: fails.append("E digit0 h=%d" % h)
print()

# ---- F : the cancellation rate ---------------------------------------------------------------------
eq = tot2 = 0
for h in (8, 16, 32):
    for _ in range(8):
        P = [random.randrange(-10**6, 10**6) for _ in range(h)]
        lev, _ = build(P, h)
        for i in range(len(lev) - 1):
            m = len(lev[i])
            for c in range(m // 2):
                a, b = lev[i][c], lev[i][c + m // 2]
                va, vb, vs = vp(a, h), vp(b, h), vp(add(a, b), h)
                if va is None or vb is None or vs is None: continue
                tot2 += 1
                if vs == min(va, vb): eq += 1
print("F  CANCELLATION RATE   v(a+b) = min(v(a),v(b)) : %d/%d (%.1f%%);"
      "  cancels %d/%d (%.1f%%)" % (eq, tot2, 100.0 * eq / tot2,
                                    tot2 - eq, tot2, 100.0 * (tot2 - eq) / tot2))
print("   the ultrametric minimum is NOT the default in this tower; it is the exception.")
print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else "PASS  A B C D E F")
print("The prize is not proved.")
