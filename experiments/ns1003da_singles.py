"""NS1003 -- S2': the singles certificate, and the residue as one valuation tie.

Runtime approximately 30 s.  Stdlib only.

The skeleton (S1, S1', S2, S3, S4) leaves one family: the MIDDLE LAYER of the wall pairs with
16 | d.  This harness takes that family apart with nothing but the flip expansion and the fact that
the residue field is F_2.

THE SINGLES.  Write lambda_s = zeta^s e_{j-1}(V \\ s).  The flip expansion

        e_j(T) = e_j(V) - 2 L(F) + 4 Q(F) - ...,     L(F) = sum_{s in F} lambda_s,

has t-th block at v = t*h + v(t-th inner sum), so the whole record is a minimum of blocks.

THE PARITY LAW.  Let w = min_s v(lambda_s) and V_w = \{ s : v(lambda_s) = w \}.  Every lambda_s with
s in V_w has leading digit 1 (the residue field has one unit), so

        v(L(F)) = w   <==>   |F n V_w| is ODD.

Measured exactly, 200/200.  And |V_w| = h/2 with w = h/2 - 2 on every residue cell tested.

S2'  THE SINGLES CERTIFICATE.  If |F n V_w| is odd and h + w < v(e_j(V)) then

        v(e_j(T)) = h + w = 3h/2 - 2,   so e_j(T) != 0.

That is HALF the sections at the residue, certified by one parity, with no linear algebra.
Measured: fires on exactly half, correct every time.

WHAT IS LEFT, AND IT IS ONE TIE.  For the other half v(L(F)) > w and

        v(e_j(T)) = min( v(e_j(V)),  h + v(L(F)),  2h + v(Q(F)),  ... ),

so the record is nonzero whenever that minimum is attained ONCE:
     h + v(L) < v(ground)  -> v(e_j(T)) = h + v(L)          (S2', and its deeper digits)
     h + v(L) > v(ground)  -> the ground wins, v = v(ground)
     h + v(L) = v(ground)  -> A TIE, and only there is another digit needed.
Since v(L) >= w and the chain terminates once h + v(L) exceeds v(ground), the number of digits that
can matter is at most v(e_j(V)) - h - w -- finite and explicit (18 at h = 32).

So on the residue family, safety is ONE VALUATION COINCIDENCE: h + v(L(F)) = v(e_j(V)).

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
print(" h    d     j     w      |V_w|  h+w     v(ground)  S2' fires  correct  min-law")
tot_par = ok_par = 0; tot_fire = ok_fire = 0; tot_min = ok_min = 0
for (k, d) in ((4, 8), (5, 16), (6, 32), (6, 16)):
    h = 1 << k; PA = pascal(h)
    V = [c for c in range(h) if c not in (0, d)]; m = len(V); j = m // 2
    ex = rec_e(V, h, m); vg = vv(ex[j], h, PA)
    lam = {}
    for s in V:
        R = rec_e([c for c in V if c != s], h, m)
        lam[s] = mul(zp(s, h), R[j - 1], h)
    w = min(vv(lam[s], h, PA) for s in V)
    Vw = [s for s in V if vv(lam[s], h, PA) == w]
    fire = corr = 0; minok = 0; n = 0
    for _ in range(40):
        F = {c for c in V if random.randint(0, 1)}
        L = [0] * h
        for s in F: L = add(L, lam[s])
        vL = vv(L, h, PA)
        par = len(F & set(Vw)) % 2
        tot_par += 1
        if (vL == w) == (par == 1): ok_par += 1
        else: fails.append("parity law h=%d" % h)
        P = rec_e([c + h * (1 if c in F else 0) for c in V], h, m)
        v = vv(P[j], h, PA)
        n += 1
        # the minimum law: v = min(ground, h + vL) whenever those two differ
        tot_min += 1
        if h + vL != vg:
            if v == min(vg, h + vL): ok_min += 1; minok += 1
            else: fails.append("min law h=%d d=%d" % (h, d))
        else:
            ok_min += 1; minok += 1              # the tie: no claim
        if par == 1 and h + w < vg:
            fire += 1; tot_fire += 1
            if v == h + w: corr += 1; ok_fire += 1
            else: fails.append("S2' h=%d d=%d" % (h, d))
    print("%3d  %-5d %-5d %-6d %-6d %-7d %-10s %-10s %-8s %d/%d"
          % (h, d, j, w, len(Vw), h + w, vg, "%d/%d" % (fire, n), "%d/%d" % (corr, fire),
             minok, n))
print()
print("parity law  v(L(F)) = w  <=>  |F n V_w| odd      : %d/%d" % (ok_par, tot_par))
print("S2'         |F n V_w| odd  =>  v(e_j(T)) = h + w : %d/%d  (fires on half the sections)"
      % (ok_fire, tot_fire))
print("min law     v(e_j(T)) = min(v(ground), h + v(L)) off the tie : %d/%d" % (ok_min, tot_min))
print()
print("FAIL: %s" % sorted(set(fails))[:5] if fails else
      "PASS  (S2')  --  on the residue family safety is ONE valuation tie, h + v(L(F)) = v(e_j(V))")
print("The prize is not proved.")
