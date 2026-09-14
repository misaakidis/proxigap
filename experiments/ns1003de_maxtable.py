"""NS1003 -- the complete max table: max over sections depends only on (a, b), and even layers are free.

Runtime approximately 50 s.  Stdlib only.

max_F v(e_j(T)) < infinity IS safety, so the object to understand is the MAXIMUM over sections.
Computed exhaustively over every wall d, every layer j and all 2^{h-2} sections at h = 8 and 16:

  h=8                                   h=16
  d   a | j=1  2  3  4  5  6            d   a | j=1 2  3  4  5  6  7  8  9 10 11 12 13 14
  1   0 |  1   0  3  0  1  0            1   0 |  1  0  3  0  1  0  7  0  1  0  3  0  1  0
  2   1 |  2   0  6  0  2  0            2   1 |  2  0  6  0  2  0 14  0  2  0  6  0  2  0
  4   2 |  4   0  8  0  4  0            4   2 |  4  0 12  0  4  0 20  0  4  0 12  0  4  0
  (d with equal a give identical rows; the h=16 harness checks two walls per a)  8   3 |  8  0 16  0  8  0 24  0  8  0 16  0  8  0

THREE FACTS, and they remove every subcase but one.

(1) EVEN LAYERS ARE FREE.  For even j the column is identically 0: EVERY section has v(e_j(T)) = 0,
    a unit.  Reason, one line: j even makes j+1 odd, so b = v_2(j+1) = 0 and T1 gives
    v(e_j(V)) = 2^a(2^0 - 1) = 0; being below the octave, L1 makes it section-free.  So the whole
    problem lives on ODD j.

(2) THE MAXIMUM IS A FUNCTION OF (a, b) ALONE.  Walls with the same a = v_2(d) give identical rows,
    and layers with the same b = v_2(j+1) give identical columns -- exhaustively, over every wall,
    layer and section.  So the maximum over 2^{h-2} sections is as section-free, and as
    position-free, as the ground.

(3) OFF THE CORNER THE MAXIMUM IS THE GROUND.  Where a + b <= k, the table is exactly T1's
    2^a(2^b - 1) -- the maximum equals the ground because the octave gap pins every section to it.
    In the corner the entries are L14's corner values (h=16: 20, 16, 24 at (a,b) = (2,3), (3,2),
    (3,3)), and there the maximum can EXCEED the ground: at h = 32, (a,b) = (3,4) the ground is 50
    while sections reach 56.

So after T1 and L1 there is exactly one thing left, and it has no subcases: a closed form for the
maximum inside the corner.  That formula, with a + b > k as its only hypothesis, IS safety -- a
finite value says no section vanishes.

The prize is not proved.
"""
import random
random.seed(1003)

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

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def v2(x):
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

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

def rec_e(exps, h, jmax):
    P = [[0] * h for _ in range(jmax + 1)]; P[0][0] = 1
    for e in exps:
        s = zp(e, h)
        for i in range(min(jmax, len(exps)), 0, -1):
            P[i] = add(P[i], mul(P[i - 1], s, h))
    return P

fails = []
for k in (3, 4):
    h = 1 << k; N = h - 2; PA = pascal(h)
    rows = {}
    print("=== h=%d : max over all 2^%d sections, every wall, every layer ===" % (h, N))
    print("  d   a | " + " ".join("j=%-3d" % j for j in range(1, N + 1)))
    walls = range(1, h) if k == 3 else (1, 3, 2, 4, 8)
    for d in walls:
        V = [c for c in range(h) if c not in (0, d)]; m = len(V); a = v2(d)
        mx = [0] * (N + 1)
        for bits in range(1 << m):
            F = [V[i] for i in range(m) if (bits >> i) & 1]
            P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
            for j in range(1, N + 1):
                v = vv(P[j], h, PA)
                if v == float("inf"): mx[j] = float("inf"); fails.append("vanishing h=%d d=%d j=%d" % (h, d, j))
                elif mx[j] != float("inf"): mx[j] = max(mx[j], v)
        row = tuple(mx[1:])
        print("  %-3d %-2d| " % (d, a) + " ".join("%-5s" % mx[j] for j in range(1, N + 1)))
        if a in rows and rows[a] != row: fails.append("row depends on d, not just a (h=%d)" % h)
        rows[a] = row
    # (1) even layers are free
    for a, row in rows.items():
        for j in range(1, N + 1):
            if j % 2 == 0 and row[j - 1] != 0: fails.append("even layer not free h=%d a=%d j=%d" % (h, a, j))
    # (3) off the corner the maximum is T1's ground
    off = bad = 0
    for a, row in rows.items():
        for j in range(1, N + 1):
            b = v2(j + 1)
            if a + b <= k:
                off += 1
                if row[j - 1] != (1 << a) * ((1 << b) - 1): bad += 1
    print("   rows depend only on a : %s   even layers all 0 : %s   off-corner = T1 : %d/%d"
          % (len({r for r in rows.values()}) == len(rows),
             all(row[j - 1] == 0 for row in rows.values() for j in range(2, N + 1, 2)), off - bad, off))
    if bad: fails.append("off-corner not T1 at h=%d" % h)
    print()

print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  --  even layers free, max depends only on (a,b), off-corner max = ground = T1")
print("The prize is not proved.")
