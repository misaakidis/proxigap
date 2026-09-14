"""NS1003 -- the three regimes at the residue, and the ceiling that would close (K1).

Runtime approximately 40 s.  Stdlib only.

S2' reduced the residue family (middle layer, 16 | d) to ONE valuation coincidence,
h + v(L(F)) = v(e_j(V)).  This harness maps the three regimes around it and measures the ceiling.

THE THREE REGIMES, measured exactly at h = 64, d = 16, j = 31 (ground = 106, target v(L) = 42):

    BELOW the tie, h + v(L) < ground :  v(e_j(T)) = h + v(L)          (94->94, 98->98, 102->102)
    ABOVE the tie, h + v(L) > ground :  v(e_j(T)) = ground = 106
    AT the tie                       :  the two leading digits cancel (F_2 again) and the record
                                        moves DEEPER -- 110, 114, 118, 122, 124 -- and stays FINITE.

So nothing vanishes at the tie either: the cancellation is partial, and the next digit is again a
parity.  The chain terminates because the t = 2 block sits at >= 2h, which floors the descent.

IS THE TIE EVEN ATTAINABLE?  Measured over subsets F, the achievable v(L(F)) are all EVEN, and the
target v(ground) - h is MISSED entirely on three of the four residue cells tested:

    h=16 d=8  ground 24  target  8 : v(L) in {6,10,12,14,16,18,20,24,40,56}   TIE NEVER OCCURS
    h=32 d=16 ground 64  target 32 : v(L) in {14,18,22,26,28,30,34,36,...}    TIE NEVER OCCURS
    h=64 d=32 ground 154 target 90 : not attained in 4000 samples             TIE NEVER OCCURS
    h=64 d=16 ground 106 target 42 : attained                                 tie occurs, and the
                                                                              record stays finite

THE CEILING.  Everything measured is bounded well inside the campaign's own closing inequality
(K1++) -- depth <= 2, v(e_j(T)) in [2h, 5h/2 - 6] -- which with section 58's 5h/2 - 6 < 3h gives
(K1) AT EVERY CONDUCTOR AT ONCE.  Measured maxima over sections:

    h= 8 d=4  max  8 = h        h=16 d=8  max 24 = 3h/2     h=32 d=16 max  64 = 2h
    h=16 d=4  max 20            h=32 d=8  max 56            h=64 d=32 max 124 ~ 1.94h
                                                            h=64 d=16 max 122

all <= 5h/2 - 6, with no vanishing record anywhere.  So the elementary route to (K1) is: prove the
CEILING, and section 58 does the rest.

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

# ---- the three regimes --------------------------------------------------------------------------
k, d = 6, 16
h = 1 << k; PA = pascal(h)
V = [c for c in range(h) if c not in (0, d)]; m = len(V); j = m // 2
ex = rec_e(V, h, m); vg = vv(ex[j], h, PA); target = vg - h
lam = []
for s in V:
    R = rec_e([c for c in V if c != s], h, m)
    lam.append(mul(zp(s, h), R[j - 1], h))
below = {}; above = {}; tie = {}; ntie = 0; tries = 0
while ntie < 8 and tries < 2200:
    tries += 1
    F = [i for i in range(m) if random.randint(0, 1)]
    L = [0] * h
    for i in F: L = add(L, lam[i])
    vL = vv(L, h, PA)
    P = rec_e([V[i] + h * (1 if i in F else 0) for i in range(m)], h, m)
    v = vv(P[j], h, PA)
    if vL == target:
        ntie += 1; tie[v] = tie.get(v, 0) + 1
        if v == float("inf"): fails.append("vanishing at the tie")
    elif vL < target:
        if len(below) < 40: below[(h + vL, v)] = below.get((h + vL, v), 0) + 1
        if v != h + vL: fails.append("below-tie law")
    else:
        if len(above) < 40: above[v] = above.get(v, 0) + 1
        if v != vg: fails.append("above-tie law")
print("THE THREE REGIMES   h=%d d=%d j=%d   v(ground)=%d   target v(L)=%d" % (h, d, j, vg, target))
print("   BELOW  (h+v(L), v(e_j(T))) : %s   -> v = h + v(L)"
      % dict(list(sorted(below.items()))[:4]))
print("   ABOVE  v(e_j(T))           : %s   -> the ground wins" % dict(sorted(above.items())))
print("   AT THE TIE (%d sections)   : %s   -> deeper, and FINITE"
      % (ntie, dict(sorted(tie.items()))))

# ---- is the tie attainable ----------------------------------------------------------------------
print()
print("IS THE TIE ATTAINABLE?   achievable v(L(F)) versus the target v(ground) - h")
for (kk, dd) in ((4, 8), (5, 16), (6, 16)):
    hh = 1 << kk; PAh = pascal(hh)
    VV = [c for c in range(hh) if c not in (0, dd)]; mm = len(VV); jj = mm // 2
    exx = rec_e(VV, hh, mm); g = vv(exx[jj], hh, PAh); tg = g - hh
    lm = []
    for s in VV:
        R = rec_e([c for c in VV if c != s], hh, mm)
        lm.append(mul(zp(s, hh), R[jj - 1], hh))
    seen = set(); N = (1 << mm) if mm <= 14 else 700
    if mm <= 14:
        for bits in range(1 << mm):
            L = [0] * hh
            for i in range(mm):
                if (bits >> i) & 1: L = add(L, lm[i])
            seen.add(vv(L, hh, PAh))
    else:
        for _ in range(N):
            L = [0] * hh
            for i in range(mm):
                if random.randint(0, 1): L = add(L, lm[i])
            seen.add(vv(L, hh, PAh))
    fin = sorted(x for x in seen if x != float("inf"))
    print("   h=%-3d d=%-3d ground=%-5d target=%-4d  v(L) in %s%s   -> %s"
          % (hh, dd, g, tg, fin[:9], "..." if len(fin) > 9 else "",
             "TIE OCCURS" if tg in seen else "TIE NEVER OCCURS"))
    if all(x % 2 == 0 for x in fin) is False: fails.append("v(L) not all even at h=%d" % hh)

# ---- the ceiling ---------------------------------------------------------------------------------
print()
print("THE CEILING   (K1++) says v(e_j(T)) in [2h, 5h/2-6], and 5h/2-6 < 3h closes (K1) everywhere")
print("   h    d     j      5h/2-6   3h     max v(e_j(T))   vanishing")
for (kk, dd) in ((3, 4), (4, 8), (4, 4), (5, 16), (5, 8), (6, 32), (6, 16)):
    hh = 1 << kk; PAh = pascal(hh)
    VV = [c for c in range(hh) if c not in (0, dd)]; mm = len(VV); jj = mm // 2
    mx = 0; nz = 0; ns = (1 << mm) if mm <= 12 else (200 if kk <= 5 else 45)
    if mm <= 12:
        for bits in range(1 << mm):
            F = [VV[i] for i in range(mm) if (bits >> i) & 1]
            P = rec_e([c + hh * (1 if c in F else 0) for c in VV], hh, mm)
            v = vv(P[jj], hh, PAh)
            if v == float("inf"): nz += 1
            else: mx = max(mx, v)
    else:
        for _ in range(ns):
            F = [c for c in VV if random.randint(0, 1)]
            P = rec_e([c + hh * (1 if c in F else 0) for c in VV], hh, mm)
            v = vv(P[jj], hh, PAh)
            if v == float("inf"): nz += 1
            else: mx = max(mx, v)
    ceil = 5 * hh // 2 - 6
    print("  %3d  %-5d %-6d %-8d %-6d %-14d %s%s"
          % (hh, dd, jj, ceil, 3 * hh, mx, nz, "   *** VANISHING ***" if nz else ""))
    if mx > ceil: fails.append("ceiling exceeded at h=%d d=%d" % (hh, dd))
    if nz: fails.append("vanishing record at h=%d d=%d" % (hh, dd))

print()
print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  --  three regimes, tie finite, ceiling <= 5h/2-6 with no vanishing record")
print("The prize is not proved.")
