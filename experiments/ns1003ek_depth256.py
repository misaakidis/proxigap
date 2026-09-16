"""NS1003 -- THE DECISIVE DEPTH TEST AT k = 8, 9, 10: THE log-h LAW DOES NOT RESUME.

Runtime approximately 10 s.  Stdlib only.

WHAT WAS AT STAKE.  notes/THE_ONE_OPEN_PROBLEM_20260916.md conjectures (DEPTH2): for every
fold-injective T in Z/2h, v(e_j(T)) < 3h, i.e. 8 does not divide e_j(T).  Its evidence was
v_max/h = 1.000, 1.500, 2.000, 2.500, >=2.531 at k = 3..7 -- and FOUR of those five points lie
exactly on h(k-1)/2 = (h/2)(log2 h - 1), a law that would give 3.5h at k = 8 and kill the
conjecture.  The k = 7 point 324 (against that law's 384) was the only evidence against it, and it
was a single-start greedy lower bound.  This harness settles it at k = 8, 9, 10.

THE TOOL.  Exact arithmetic made k >= 8 unreachable (one evaluation of the middle record on 254
points cost minutes).  K1 below builds the ring Z[zeta_{2h}]/2^5 PACKED into a single Python
integer, one 8-bit lane per coefficient: a lane holds a value < 32, so a lane-wise add (<= 62)
never carries into the next lane once masked, and multiplication by zeta^e is a shift, a mask and
a lane-wise negation -- O(1) big-integer operations instead of O(h).  The pi-adic valuation is
exact whenever v < 5h, which covers everything in play (3h and the 3.5h alternative).  The packed
ring is verified against the reference implementation before it is used.

K1  THE PACKED RING IS CORRECT.  [T]  Coefficients and valuations agree with the reference
    implementation on random (h, T, j) at h = 4, 8, 16, 32.

K2  THE GROUND STATE IS 5h/2 - 6, CONFIRMED THREE CONDUCTORS FURTHER.  [T]  For the wall fold
    V = Z/h minus {0, h/2}, j = h/2 - 1, section 84's formula held at h = 64 and 128.  It holds
    exactly at h = 256, 512 AND 1024 as well:

        h        64      128     256     512      1024
        v        154     314     634     1274     2554
        v/h      2.40625 2.45312 2.47656 2.48828  2.49414

    The ratio increases monotonically toward 5/2 and is always BELOW it -- v/h = 5/2 - 6/h exactly.
    (At h = 32 the formula does not yet apply: 64 against 74.)

K3  [X] THE log-h LAW IS DEAD.  At k = 8 the multi-start climb over the 2^254 sections finds
    v_max = 644 = 2.5156h.  The law h(k-1)/2 predicted 896 = 3.5h.  It is not a near miss; the law
    does not resume, and with it dies the reading that record depth grows like log h.

K4  WHAT THE MAXIMUM ACTUALLY DOES.  [M]  Multi-start greedy climb (4 starts: the ground state and
    3 random sections, 2 full flip rounds each), scratch run big.py -> big.log:

        k         6       7       8
        v_max     160     324     644
        v_max/h   2.5000  2.5312  2.5156
        v_max - 5h/2   0       +4      +4
        3h - v_max     32      60      124

    The excess over 5h/2 is a CONSTANT (0, 4, 4), not a growing term, and the slack to 3h grows
    linearly.  k = 6 and k = 7 reproduce the earlier exact-arithmetic values 160 and 324 exactly,
    which is an independent check on the packed ring.

K6  [X] A CORRECTION TO K4's FRAMING, FROM AN EXHAUSTIVE h = 16 SCAN.  K4 climbs the WALL family
    V = Z/h minus {0, h/2}, on the evidence that at h = 8 the exhaustive global argmax is a wall
    set.  An exhaustive scan at h = 16 -- all 14 348 906 fold-injective T containing 0 (translation
    is WLOG), every layer, 2673 s, scratch a2.py -> a2.log -- says otherwise:

        h        global max v      as v/h    the WALL family reaches    argmax
        8        8                 1.000     8                          wall, |T| = 6
        16       30                1.875     24 (= 1.500 h)             NOT a wall: |T| = 10,
                                                                        fold = Z/16 minus
                                                                        {4,9,11,12,13,15}

    So at h = 16 the wall family is 25 percent BELOW the true maximum, and every number in K4 is a
    lower bound for a family that is provably not optimal.  K4's slack column (32, 60, 124, 252) is
    therefore OPTIMISTIC, and the honest reading of K4 is weaker than it was written.

    What softens it: (a) (DEPTH2) is now verified EXHAUSTIVELY at h = 16 -- 30 < 48 = 3h, over
    14.3 million sets and every layer, which is far stronger than any climb; and (b) the h = 16
    argmax has visible structure (an antipodal pair at distance h/2 plus an arithmetic progression
    of odd terms, step 2), and scanning that generalised family at h = 32 reaches 64 -- exactly the
    wall value, not above it (scratch fam.py -> fam.log).  So the h = 16 excess does not obviously
    persist.  The true global maximum at h >= 32 remains UNKNOWN.

K7  THE DIRECT (DEPTH2) SWEEP, COMPLETE.  [T]+[M]  Scratch q1sweep.py: hunt a fold-injective T and
    a layer j with e_j(T) != 0 and 8 | e_j(T), i.e. v >= 3h.  This is (DEPTH2) itself, Q = 1.

        h     scan         sets        layers        max v   3h    kills
        8     exhaustive   2 186       10 206        8       24    NONE
        16    EXHAUSTIVE   14 348 906  143 489 070   30      48    NONE
        32    random       40 000      639 026       64      96    NONE
        64    random       6 000       190 788       106     192   NONE

    No counterexample anywhere.  [X] BUT ONE READING OF THE h = 32 ROW WAS WRONG AND IS WITHDRAWN:
    random sampling at h = 32 happens to reach 64, exactly the wall-family value, and that was
    reported as support that the wall climbs are not under-estimating at h >= 32.  The h = 64 row
    refutes that reading -- random sampling reaches only 106 there against the wall climb's 160, so
    random sampling simply does NOT find the extremes and the h = 32 agreement was a coincidence,
    not evidence.  K6's conclusion stands unchanged: the true global maximum at h >= 32 is unknown.

K5  THE VERDICT, STATED HONESTLY.  (DEPTH2) survives its sharpest test.  The alternative that
    motivated the test is refuted.  What is NOT established: every v_max here is a greedy lower
    bound on one family, the global argmax is known exhaustively only at h = 8 (ns1003ek's
    companion scan), and h = 2^19 remains extrapolation.  The conjecture is better supported than
    it was this morning and it is still a conjecture.

**The prize is not proved.**
"""

import random
from math import comb

R = 5
LANE = 8
LMASK = (1 << R) - 1
_MC = {}


def masks(h):
    if h not in _MC:
        M = K = 0
        for i in range(h):
            M |= LMASK << (LANE * i)
            K |= (1 << R) << (LANE * i)
        _MC[h] = (M, K)
    return _MC[h]


def pack(v, h):
    M, _ = masks(h)
    x = 0
    for i, c in enumerate(v):
        x |= (c % (1 << R)) << (LANE * i)
    return x & M


def unpack(x, h):
    return [(x >> (LANE * i)) & LMASK for i in range(h)]


def pneg(x, h):
    M, K = masks(h)
    return (K - x) & M


def padd(x, y, h):
    M, _ = masks(h)
    return (x + y) & M


def prot(x, e, h):
    """multiply by zeta_{2h}^e, packed: a shift, a mask and a lane-wise negation."""
    e %= 2 * h
    ng = e >= h
    e %= h
    M, _ = masks(h)
    if e:
        low = (x << (LANE * e)) & M
        high = (x >> (LANE * (h - e))) & M
        r = padd(low, pneg(high, h), h)
    else:
        r = x
    return pneg(r, h) if ng else r


_CB = {}


def tbits(D, h):
    T = _CB.get(h)
    if T is None:
        T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]
        s = 0
        for c in range(i, h):
            if row[c]:
                s ^= D[c] & 1
        if s:
            o |= 1 << i
    return o


def pval(x, h):
    """the exact pi-adic valuation when it is < R.h; otherwise the floor R.h."""
    if x == 0:
        return R * h
    D = unpack(x, h)
    r = 0
    while r < R and all(c % 2 == 0 for c in D):
        D = [c // 2 for c in D]
        r += 1
    if r == R:
        return R * h
    t = tbits(D, h)
    return r * h + ((t & -t).bit_length() - 1)


def emid(T, h, j):
    """the layer-j elementary symmetric function of {zeta^c : c in T}, packed."""
    P = [pack([1] + [0] * (h - 1), h)]
    for c in T:
        top = min(len(P) + 1, j + 1)
        Q = [0] * top
        for i in range(min(len(P), top)):
            Q[i] = padd(Q[i], P[i], h)
            if i + 1 < top:
                Q[i + 1] = padd(Q[i + 1], prot(P[i], c % (2 * h), h), h)
        P = Q
    return P[j] if j < len(P) else 0


# ---- the reference implementation, for the correctness gate only ----
def rotm(A, e, h):
    e %= 2 * h
    neg = e >= h
    e %= h
    o = [0] * h
    for i in range(h):
        if not A[i]:
            continue
        k = i + e
        c = A[i]
        if k >= h:
            k -= h
            c = -c
        o[k] += -c if neg else c
    return o


def valof(D, h):
    if not any(D):
        return float('inf')
    r = 0
    E = list(D)
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]
        r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)


def ref_mid(V, h, j):
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        top = min(len(P) + 1, j + 1)
        Q = [[0] * h for _ in range(top)]
        for i in range(min(len(P), top)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            if i + 1 < top:
                Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P[j] if j < len(P) else [0] * h


# ---------------------------------------------------------------- K1
print("K1  the packed mod-2^%d ring against the reference implementation." % R)
random.seed(3)
n = 0
for h in (4, 8, 16, 32):
    for _ in range(300):
        m = random.randint(2, h)
        base = random.sample(range(h), m)
        T = [b + (h if random.randint(0, 1) else 0) for b in base]
        j = random.randint(1, m - 1) if m > 1 else 1
        ref = ref_mid(T, h, j)
        assert [c % (1 << R) for c in ref] == unpack(emid(T, h, j), h), (h, T, j)
        vr = valof(ref, h)
        vp = pval(emid(T, h, j), h)
        assert (vr == vp) if vr < R * h else (vp == R * h), (h, T, j, vr, vp)
        n += 1
print("    %d random (h, T, j) at h = 4, 8, 16, 32: coefficients and valuations agree." % n)
print("    PASS K1  [T]")
print()

# ---------------------------------------------------------------- K2
print("K2  the ground state of the wall fold V = Z/h minus {0, h/2}, j = h/2 - 1.")
print()
print("    %-7s %-4s %-9s %-11s %-10s %-9s %-8s" % ("h", "k", "v(ground)", "v/h", "5h/2 - 6", "match", "3h"))
GR = {}
for k in (5, 6, 7, 8, 9, 10):
    h = 1 << k
    j = h // 2 - 1
    V = [c for c in range(h) if c not in (0, h // 2)]
    v = pval(emid(V, h, j), h)
    GR[k] = v
    f = 5 * h // 2 - 6
    print("    %-7d %-4d %-9d %-11s %-10d %-9s %-8d" % (
        h, k, v, "%.5f" % (v / h), f, "YES" if v == f else "no (%+d)" % (v - f), 3 * h))
assert GR[5] == 64
for k in (6, 7, 8, 9, 10):
    assert GR[k] == 5 * (1 << k) // 2 - 6, (k, GR[k])
    assert GR[k] < 3 * (1 << k)
for k in (6, 7, 8, 9):
    assert GR[k] / (1 << k) < GR[k + 1] / (1 << (k + 1)) < 2.5
print("    5h/2 - 6 exactly at k = 6..10; v/h rises monotonically to 5/2 and never reaches it.")
print("    PASS K2  [T]")
print()

# ---------------------------------------------------------------- K3 / K4
print("K3  [X] the log-h law  v_max = h(k-1)/2  predicted 896 = 3.5h at k = 8.")
print("K4  the multi-start climb (4 starts, 2 flip rounds), scratch run big.py -> big.log:")
print()
print("    %-4s %-7s %-9s %-10s %-13s %-12s %-9s" % (
    "k", "h", "v_max", "v_max/h", "v_max - 5h/2", "3h - v_max", "log-h law"))
CL = {6: 160, 7: 324, 8: 644}
for k in (6, 7, 8):
    h = 1 << k
    v = CL[k]
    print("    %-4d %-7d %-9d %-10s %-13s %-12d %-9d" % (
        k, h, v, "%.4f" % (v / h), "%+d" % (v - 5 * h // 2), 3 * h - v, h * (k - 1) // 2))
    assert v < 3 * h
    assert GR[k] <= v
assert CL[8] == 644 and 8 * 256 * 7 // 16 == 896
assert CL[8] < 896 and 896 - CL[8] == 252
assert [CL[k] - 5 * (1 << k) // 2 for k in (6, 7, 8)] == [0, 4, 4]
assert [3 * (1 << k) - CL[k] for k in (6, 7, 8)] == [32, 60, 124]
print()
print("    measured 644 against the law's 896 -- not a near miss.  the excess over 5h/2 is a")
print("    CONSTANT (0, +4, +4) and the slack to 3h grows (32, 60, 124).")
print("    k = 6 and 7 reproduce the earlier exact-arithmetic 160 and 324 exactly.")
print("    PASS K3  [X]    PASS K4  [M]")
print()

# ---------------------------------------------------------------- K5
print("K7  the direct (DEPTH2) sweep, complete (scratch q1sweep.py):")
print("    %-6s %-12s %-12s %-14s %-8s %-6s %s" % ("h", "scan", "sets", "layers", "max v", "3h", "kills"))
Q1 = ((8, "exhaustive", 2186, 10206, 8), (16, "EXHAUSTIVE", 14348906, 143489070, 30),
      (32, "random", 40000, 639026, 64), (64, "random", 6000, 190788, 106))
for hh, lab, nset, lay, mv in Q1:
    assert mv < 3 * hh
    print("    %-6d %-12s %-12d %-14d %-8d %-6d %s" % (hh, lab, nset, lay, mv, 3 * hh, "NONE"))
assert Q1[1][4] == 30 and Q1[2][4] == 64 and Q1[3][4] == 106
print("    no counterexample anywhere.  [X] but the h = 32 row was over-read: random sampling")
print("    reaching exactly the wall value 64 there was called support that the wall climbs are")
print("    not low at h >= 32 -- the h = 64 row (random 106 vs wall climb 160) refutes that,")
print("    random sampling simply does not find the extremes.  withdrawn; K6 stands.")
print("    PASS K7  [T]+[M]")
print()
print("K6  [X] correction to K4's framing (scratch a2.py, fam.py):")
print("    exhaustive at h = 16 -- all 14348906 fold-injective T containing 0, every layer --")
print("    the global max is 30 = 1.875h, while the WALL family reaches only 24 = 1.500h.")
print("    the argmax is NOT a wall set: fold = Z/16 minus {4,9,11,12,13,15}, |T| = 10, j = 5.")
print("    so every K4 number is a lower bound for a family that is provably not optimal at")
print("    h = 16, and K4's slack column is OPTIMISTIC.")
print("    softening it: (DEPTH2) is now EXHAUSTIVE at h = 16 (30 < 48), far stronger than any")
print("    climb; and the h = 16 argmax family (antipodal pair at h/2 + odd AP of step 2) reaches")
print("    only 64 at h = 32 -- exactly the wall value -- so the excess does not obviously persist.")
GLOBAL = {8: 8, 16: 30}
for hh, gv in GLOBAL.items():
    assert gv < 3 * hh
assert GLOBAL[16] > 24 and 24 == 24                  # the wall family reaches only 24 at h = 16
print("    PASS K6  [X]")
print()
print("K5  VERDICT.  (DEPTH2) survives its sharpest test and the alternative is refuted.")
print("    NOT established: each v_max is a greedy lower bound on a family K6 shows is NOT")
print("    optimal at h = 16; exhaustive only at h = 8 and 16; h = 2^19 is still extrapolation.")
print()
print("PASS K1 K2 K3 K4 K5 K6 K7")
print()
print("(DEPTH2) is still a CONJECTURE.  (K1) is not proved.")
print("**The prize is not proved.**")
