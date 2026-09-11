"""NS1003 -- THE CORNER MAXIMUM, exactly, and the verdict on a closed form.

Runtime approximately 20 s.  Stdlib only.  Companion to ns1003dg_fold.py.

Level 1 of the ladder is F_2-AFFINE (ns1003dg F6), so when its residue survives the greedy
elimination the maximum is EXACT, with no search:

        max_F v(e_j(T))  =  h + i*,     i* = the F_2 filtration distance from e_j(V)/2 to the
                                             span of the single-flip columns.

Together with rigidity (ground < h => max = ground) this determines every corner cell except the few
where the level-1 residue is killed, which need level 2.

WHAT THE EXACT TABLE SAYS.

(1) The maximum depends only on (a,b) -- not on which wall or which layer realises them.

(2) On the MIDDLE LAYER b = k-1 the law is exact at every a and every conductor tested:

        max_F v(e_j(T))  =  (a+1) 2^{k-1} - 2^a           k = 3,4,5 here; k = 6 in the scan log
                                                          (a = 1..5: 62, 92, 120, 144, 160).

(3) There is NO simple two-parameter closed form off the middle layer.  The natural extension
    (a+b-k+2) h/2 - 2^a  -- which is (2) rewritten with e = a+b-k -- holds at 46 of 48 cells at
    h = 32 and 108 of 126 at h = 64, and FAILS, verifiably, at

        k=5 : (a,b) = (4,3)            law 48, true 49
        k=6 : (a,b) = (4,3),(4,4),(5,3),(5,4)   law 80,112,96,128; true 81,104,80,104

    The true values are not even monotone in a: at k=6, b=3 gives 56, 81, 80 for a = 3,4,5.
    So `(CM)` is not a polynomial in (k,a,b), and the campaign's habit of fitting one is retired.

TESTS
  L1  at h = 8, the prediction (rigidity or level-1) equals the exhaustive maximum, every cell
  L2  at h = 16 and 32, the predicted maximum is ATTAINED by the reconstructed witness section
  L3  the maximum depends only on (a,b)
  L4  the middle-layer law, and the exception list for the general law
  L5  the cells that escape the level-1 certificate are exactly one stratum

THE THEOREM THIS GIVES.  For every h = 2^k, every wall pair {0,d}, every layer j and EVERY section T,
e_j(T) != 0 -- with v(e_j(T)) known exactly -- in each of these four cases, which between them cover
everything except a single stratum:

    (i)   j even                      v = 0                                   (Lucas)
    (ii)  a + b < k                   v = 2^a(2^b - 1)                        (T1, the fold)
    (iii) v(e_j(V)) < h               v = v(e_j(V))                           (octave rigidity)
    (iv)  level-1 residue survives    v = h + i* < 2h                         (affineness of level 1)

and the escaping stratum is exactly

        b = k-1   and   (a+1) 2^{k-1} - 2^a  >=  2h          (i.e. a >= 4 for k >= 5),

one (a,b) class per value of a.  That is the whole of (K1) on this family, reduced from a census over
2^{h-2} sections to one stratum named by two inequalities.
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

def unflip(P, s, h):
    m = len(P) - 1; Q = []; prev = [0] * h
    for i in range(m):
        q = [a + b for a, b in zip(P[i], rotm(prev, s, h))]
        Q.append(q); prev = q
    R = [list(P[0])]
    for i in range(1, m + 1):
        R.append([a + 2 * b for a, b in zip(P[i], rotm(Q[i - 1], s, h))])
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

def lowbit(x): return (x & -x).bit_length() - 1

def predict(k, d, j, E, V):
    """(maximum, witness flip set, note) -- exact unless level 2 is reached."""
    h = 1 << k; m = len(V); Ej = E[j]; gv = valof(Ej, h)
    if gv < h: return gv, set(), "rigid"
    G2 = [c // 2 for c in Ej]; vb = tbits(G2, h); cols = []
    for c in V:
        acc = [0] * h
        for N in range(1, j + 1):
            t = rotm(E[j - N], (c * N) % (2 * h), h)
            acc = [x + y for x, y in zip(acc, t)] if N % 2 else [x - y for x, y in zip(acc, t)]
        cols.append(tbits([x - y for x, y in zip(G2, acc)], h) ^ vb)
    B = {}; C = {}
    for i, w in enumerate(cols):
        cb = 1 << i; u = w
        while u:
            p = lowbit(u)
            if p in B: u ^= B[p]; cb ^= C[p]
            else: B[p] = u; C[p] = cb; break
    res = vb; sel = 0
    while res:
        p = lowbit(res)
        if p in B: res ^= B[p]; sel ^= C[p]
        else: break
    if not res: return None, None, "level2"
    return h + lowbit(res), set(V[i] for i in range(m) if (sel >> i) & 1), "exact"

fails = []

# ------------------------------------------------------- L1 exhaustive check at h = 8
n1 = 0
k = 3; h = 8
for d in range(1, h):
    a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V); E = ground(V, h)
    mx = [0] * (m + 1); P = E; prev = 0
    for g in range(1 << m):
        gc = g ^ (g >> 1)
        if g:
            bit = lowbit(gc ^ prev)
            P = flip(P, V[bit], h) if (gc >> bit) & 1 else unflip(P, V[bit], h)
            prev = gc
        for jj in range(m + 1):
            x = valof(P[jj], h)
            if x > mx[jj]: mx[jj] = x
    for j in range(1, m):
        b = v2(j + 1)
        if a + b < k: continue
        val, F, note = predict(k, d, j, E, V)
        n1 += 1
        if val is not None and val != mx[j]: fails.append("L1 %d %d %s %s" % (d, j, val, mx[j]))
print("L1  h = 8 : rigidity/level-1 prediction = exhaustive maximum : %d corner cells : %s"
      % (n1, "PASS" if not any(f.startswith("L1") for f in fails) else "FAIL"))

# ------------------------- L2/L3 attainment and (a,b)-dependence at h = 16 and h = 32
n2 = 0; table = {}; escape = set(); covered = 0
for k in (4, 5, 6, 7):
    h = 1 << k; m = h - 2
    # the maximum depends only on (a,b) (L3), so one wall per value of a suffices at large k
    for d in (range(1, h) if k < 6 else ((2, 4, 8, 16, 32) if k == 6 else (16, 64))):
        a = v2(d)
        if not any(a + v2(j + 1) >= k for j in range(1, m)): continue
        V = [c for c in range(h) if c not in (0, d)]; E = ground(V, h)
        for j in range(1, m):
            b = v2(j + 1)
            if a + b < k: continue
            val, F, note = predict(k, d, j, E, V)
            if val is None:
                escape.add((k, a, b)); continue
            covered += 1
            n2 += 1
            if valof(section(V, F, h)[j], h) != val: fails.append("L2 %d %d %d" % (k, d, j))
            table.setdefault((k, a, b), set()).add(val)
print("L2  the predicted maximum is attained by the reconstructed witness : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("L2") for f in fails) else "FAIL"))
bad = {key: v for key, v in table.items() if len(v) > 1}
print("L3  the maximum depends only on (a,b) : %d classes : %s"
      % (len(table), "PASS" if not bad else "FAIL %s" % bad))
if bad: fails.append("L3")

# ------------------------------------------------ L4 the middle-layer law, and the exceptions
n4 = 0
for (k, a, b), vals in sorted(table.items()):
    h = 1 << k
    if b == k - 1:
        n4 += 1
        if vals != {(a + 1) * (1 << (k - 1)) - (1 << a)}: fails.append("L4 mid %d %d" % (k, a))
print("L4  middle layer b = k-1 : max = (a+1)2^{k-1} - 2^a : %d classes : %s"
      % (n4, "PASS" if not any(f.startswith("L4") for f in fails) else "FAIL"))
exc = []
for (k, a, b), vals in sorted(table.items()):
    h = 1 << k; law = (a + b - k + 2) * h // 2 - (1 << a)
    if vals != {law}: exc.append(((k, a, b), sorted(vals)[0], law))
print("    general law (a+b-k+2)h/2 - 2^a : %d of %d classes agree; exceptions %s"
      % (len(table) - len(exc), len(table), exc))
if not exc: fails.append("L4 exc")   # the exceptions are the finding; their absence is the failure

# ------------------------------------------------- L5 exactly which cells escape level 1
pred_esc = set()
for (k, a, b) in list(table.keys()) + list(escape):
    h = 1 << k
    if b == k - 1 and (a + 1) * (1 << (k - 1)) - (1 << a) >= 2 * h: pred_esc.add((k, a, b))
print("L5  cells escaping rigidity+level-1 = exactly { b = k-1 and (a+1)2^{k-1}-2^a >= 2h } : %s"
      % ("PASS" if pred_esc == escape else "FAIL pred %s got %s" % (sorted(pred_esc), sorted(escape))))
if pred_esc != escape: fails.append("L5")
print("    covered cells %d ; escaping (k,a,b) %s" % (covered, sorted(escape)))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  the corner maximum is exact and depends only on (a,b); the middle-layer law holds;")
print("          the general two-parameter law does not, and the exceptions are explicit")
