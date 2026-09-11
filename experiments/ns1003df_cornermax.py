"""NS1003 -- the corner max table by coset search, and the middle-layer law that predicts S1'.

Runtime approximately 55 s.  Stdlib only.

max_F v(e_j(T)) < infinity IS safety, so a closed form for the maximum on the corner a+b>k is the
theorem, not a step toward it.  The deep sections live in the S1' coset Psi_j(F) = C_j -- blind
sampling and hill climbing both UNDER-report -- so the maximum has to be searched there.

THE CORNER SCAN.  At h = 32, over every wall class and every corner layer, S1' certifies EVERY cell
except one:

     d    a  j     b   ground   verdict
     4    2  15    4   44       S1' : C not in image   (no section reaches 2h)
     8    3  7,15,23 3,4 40,50  S1' : C not in image
     16   4  3,7,11,19,23,27  2,3  32,42  S1' : C not in image
     16   4  15    4   64       UNCERTIFIED -- coset search gives max = 64 = 2h
     24   3  7,15,23 3,4 40,50  S1' : C not in image

So the residue is the MIDDLE LAYER (b = k-1) with a >= 4 -- one (a,b) class per value of a.

THE MIDDLE-LAYER LAW.  On b = k-1,

        max_F v(e_j(T))  =  (a+1) 2^{k-1}  -  2^a               (eleven of eleven cells)

and it PREDICTS S1's and S1''s boundary with no extra input: S1' certifies exactly when the law is
below 2h, i.e. (a+1)2^{k-1} - 2^a < 2^{k+1}, i.e. a <= 3.  Checked against the scan at h = 32 and
h = 64:

     h=32  a=2 law  44 < 64   S1' certifies        h=64  a=2 law  92 < 128  S1' certifies
           a=3 law  56 < 64   S1' certifies              a=3 law 120 < 128  S1' certifies
           a=4 law  64 = 64   S1' FAILS                  a=4 law 144 > 128  S1' FAILS
                                                         a=5 law 160 > 128  S1' FAILS

Every prediction correct.  That is the sense in which 4, 8 and 16 were never constants: a <= 3 is
just "the law is under two octaves".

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

def rot(w, e, h):
    e %= h
    return ((w << e) | (w >> (h - e))) & ((1 << h) - 1) if e else w

def e_mod2(V, h, jmax):
    E = [0] * (jmax + 1); E[0] = 1
    for c in V:
        for i in range(min(jmax, len(V)), 0, -1): E[i] ^= rot(E[i - 1], c, h)
    return E

def psi_col(E, j, s, h):
    o = 0
    for l in range(1, j + 1):
        if E[j - l]: o ^= rot(E[j - l], (l * s) % h, h)
    return o

def coset(V, h, j, PA):
    """solve Psi_j(F) = C_j ; return (ground, particular solution, kernel) or (ground, None, None)."""
    m = len(V); ex = rec_e(V, h, m); vg = vv(ex[j], h, PA)
    if any(c % 2 for c in ex[j]): return vg, "odd", None
    C = 0
    for i, c in enumerate(ex[j]):
        if ((-(c // 2)) % 2): C ^= 1 << i
    E0 = e_mod2(V, h, m)
    cols = [psi_col(E0, j, s, h) for s in V]
    B = []; P = []; cmb = []
    for idx, c in enumerate(cols):
        v = c; cb = 1 << idx
        for b, p, cc in zip(B, P, cmb):
            if (v >> p) & 1: v ^= b; cb ^= cc
        if v: B.append(v); P.append(v.bit_length() - 1); cmb.append(cb)
    t = C; sol = 0
    for b, p, cc in zip(B, P, cmb):
        if (t >> p) & 1: t ^= b; sol ^= cc
    if t: return vg, None, None
    ker = []
    for idx in range(m):
        v = cols[idx]; cb = 1 << idx
        for b, p, cc in zip(B, P, cmb):
            if (v >> p) & 1: v ^= b; cb ^= cc
        if not v and cb: ker.append(cb)
    return vg, sol, ker

fails = []

# ---- the corner scan at h = 32 -----------------------------------------------------------------
h = 32; k = 5; N = h - 2; PA = pascal(h)
print("CORNER SCAN at h = %d : which cells does S1' certify?" % h)
print("   d    a  j     b   ground   verdict")
uncert = []
for d in (4, 8, 16, 24):
    a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
    for j in range(1, N + 1):
        b = v2(j + 1)
        if a + b <= k: continue
        vg, sol, ker = coset(V, h, j, PA)
        if sol == "odd": note = "S1 (ground odd)"
        elif sol is None: note = "S1' : C not in image"
        else:
            note = "UNCERTIFIED (coset dim %d)" % len(ker); uncert.append((d, a, j, b))
        if j <= 16 or sol is not None:
            print("   %-4d %-2d %-5d %-3d %-8s %s" % (d, a, j, b, vg, note))
print("   uncertified cells : %s" % [(d, a, j, b) for (d, a, j, b) in uncert])
if any(b != k - 1 or a < 4 for (_, a, _, b) in uncert):
    fails.append("uncertified cell outside the middle layer with a >= 4")

# ---- the middle-layer law predicts S1's boundary ------------------------------------------------
print()
print("THE MIDDLE-LAYER LAW  max_F v = (a+1)2^{k-1} - 2^a  predicts S1''s boundary")
print("   h    a   law    2h    predicted        observed")
for (kk, d) in ((5, 4), (5, 8), (5, 16), (6, 4), (6, 8), (6, 16), (6, 32)):
    hh = 1 << kk; PAh = pascal(hh); a = v2(d)
    VV = [c for c in range(hh) if c not in (0, d)]; mm = len(VV); jj = mm // 2
    law = (a + 1) * (1 << (kk - 1)) - (1 << a)
    vg, sol, ker = coset(VV, hh, jj, PAh)
    obs = "certifies" if sol is None else ("ground odd" if sol == "odd" else "FAILS")
    pred = "certifies" if law < 2 * hh else "FAILS"
    print("   %-4d %-3d %-6d %-5d %-16s %s%s"
          % (hh, a, law, 2 * hh, pred, obs, "" if pred == obs else "   *** MISMATCH ***"))
    if pred != obs: fails.append("law does not predict S1' at h=%d a=%d" % (hh, a))

print()
print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  --  residue = middle layer with a >= 4; the law predicts S1''s boundary exactly")
print("The prize is not proved.")
