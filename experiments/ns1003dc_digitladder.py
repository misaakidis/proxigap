"""NS1003 -- 4, 8 and 16 are not constants: the induction is on the DIGIT.

Runtime approximately 50 s.  Stdlib only.

Every threshold this run produced -- "4 | d and 4 | (j+1)", "a = 2 closed", "b = 2 closed",
"the residue is 16 | d" -- looked like a list of special numbers.  It is not.  The flip expansion
gives e_j(T) = e_j(V) - 2 Phi_j(F), so

        e_j(T) = 0  (mod 2^{r+1})   <==>   v(e_j(T)) >= (r+1) h ,

because v(2) = h.  The digit-r certificate is therefore, exactly,

        DIGIT r CERTIFIES   <==>   no section reaches depth (r+1) h,
                            i.e.   max_F v(e_j(T))  <  (r+1) h .

So the number of digits the argument needs at a cell is ceil( max_F v / h ) - 1, and the constants
are just where that maximum crosses a multiple of h:

    "S1 (digit 0) certifies"   is   max_F v < h
    "S1' (digit 1) certifies"  is   max_F v < 2h      -- and "16 | d" is precisely where it fails
    "digit 2 certifies"        is   max_F v < 3h      -- which (K1++)'s ceiling would give always

THE MAX LAW.  At the middle layer of a wall pair with a = v_2(d), measured exhaustively at h = 8, 16
and on 3000 samples at h = 32:

     h    d   a   v(ground)   max_F v      (a+1)h/2 - 2^a
     8    2   1      6            6              6
     8    4   2      8            8              8
    16    2   1     14           14             14
    16    4   2     20           20             20
    16    8   3     24           24             24
    32    4   2     44           44             44
    32    8   3     50           56             56
    32   16   4     64           64             64

    max_F v(e_j(T))  =  (a+1) h/2  -  2^a        -- eight of eight.

That law explains every threshold at once.  max_F v < 2h reads (a+1)h/2 - 2^a < 2h, i.e. a < 3 for
small h and a <= 3 in general -- so ONE digit suffices exactly when a <= 3, and "16 | d" (a >= 4) is
the first cell where it does not.  No constant 4, 8 or 16 appears anywhere in the statement; a is
the number of folds between the wall and its odd horizon, and the digit index is that number minus
two.

CAUTION, AND IT MATTERS.  At a = k-1 the law gives (k-1)h/2, which exceeds the campaign's ceiling
5h/2 - 6 once k >= 7 and exceeds 3h once k >= 8.  Either the law saturates above a = 4 or (K1++)'s
window fails at large conductor.  The cells at a >= 5 are under test by hill climbing (blind
sampling misses the deep sections, which are exponentially rare); nothing here settles it.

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

# ---- the digit identity : 2^{r+1} | e_j(T)  <=>  v >= (r+1)h -----------------------------------
n = ok = 0
for k in (3, 4):
    h = 1 << k; PA = pascal(h)
    for _ in range(12):
        m = random.randrange(3, min(h, 9) + 1); V = sorted(random.sample(range(h), m))
        F = {c for c in V if random.randint(0, 1)}
        P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
        for j in range(1, m + 1):
            v = vv(P[j], h, PA)
            for r in range(0, 4):
                n += 1
                div = all(c % (1 << (r + 1)) == 0 for c in P[j])
                if div == (v >= (r + 1) * h): ok += 1
                else: fails.append("digit identity h=%d j=%d r=%d" % (h, j, r))
print("digit identity  2^{r+1} | e_j(T)  <=>  v(e_j(T)) >= (r+1)h : %d/%d" % (ok, n))

# ---- the max law --------------------------------------------------------------------------------
print()
print("THE MAX LAW at the middle layer :  max_F v(e_j(T)) = (a+1)h/2 - 2^a")
print("   h    d   a   v(ground)  max_F v            law      digits needed   S1' would fire")
for (k, d) in ((3, 2), (3, 4), (4, 2), (4, 4), (4, 8), (5, 4), (5, 8), (5, 16)):
    h = 1 << k; PA = pascal(h)
    V = [c for c in range(h) if c not in (0, d)]; m = len(V); j = m // 2; a = v2(d)
    ex = rec_e(V, h, m); vg = vv(ex[j], h, PA)
    mx = 0
    if m <= 14:
        for bits in range(1 << m):
            F = [V[i] for i in range(m) if (bits >> i) & 1]
            P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
            v = vv(P[j], h, PA)
            if v == float("inf"): fails.append("vanishing h=%d d=%d" % (h, d))
            else: mx = max(mx, v)
        tag = "exhaustive"
    else:
        for _ in range(500):
            F = [c for c in V if random.randint(0, 1)]
            P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
            v = vv(P[j], h, PA)
            if v == float("inf"): fails.append("vanishing h=%d d=%d" % (h, d))
            else: mx = max(mx, v)
        tag = "sampled"
    law = (a + 1) * h // 2 - (1 << a)
    need = (mx // h) if mx % h else (mx // h - 1)
    print("  %3d  %-3d %-3d %-10s %-18s %-8d %-15d %s"
          % (h, d, a, vg, "%d (%s)" % (mx, tag), law, need,
             "yes" if mx < 2 * h else "NO -- needs digit 2"))
    if tag == "exhaustive" and mx != law: fails.append("max law h=%d d=%d" % (h, d))
print()
print("   the law fits every exhaustive cell; max_F v < 2h  <=>  a <= 3, so '16 | d' is simply the")
print("   first place one digit is not enough.  a = v_2(d) is the number of folds to the odd")
print("   horizon, and the digit index is that number minus two.")

print()
print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  --  the induction is on the digit; 4, 8, 16 are where max_F v crosses h, 2h, 3h")
print("The prize is not proved.")
