#!/usr/bin/env python3
r"""O026dy -- THE TERNARY AND THE WRAP: the ternary vector of a set is its sheet imbalance per diameter (the trit of a
diameter, read by the odd syndromes; antipodal pairs are 0 in it), the window of the rich rung wraps the cycle of phases by
exactly one and re-reads the top phase (the pin / the hole of charge -1), and a signed sum of 2-power roots of unity vanishes
iff every vector has a same-sign partner on the same diameter   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 65.  Runtime ~20 s.

 (a) [P] THE TRIT.  For a set c on mu_n the twisted fibre difference c^x(w) = sqrt(w) (c(sqrt w) - c(-sqrt w)) takes the values
     {0, +-sqrt w}: 0 when the diameter is empty or full, +-sqrt w when one end is present, the sign recording the sheet.  The
     fibre sum c^+(w) in {0, 1, 2} is the binary occupancy.  s_{2i}(c) = s_i(c^+) and s_{2i+1}(c) = s_i(c^x) (section 61.2): the even
     syndromes read the binary word, the odd syndromes the ternary word.  Checked on 2000 random sets of mu_32 and on all
     certificates of (32,16,3).
 (b) [P] THE WRAP.  rows(q) = floor((a + q)/M): at a = M + 1 exactly the top phase is read twice; at a = M + k the phases
     M-1, ..., M-k are read twice; at a = 2M every phase is.  The second reading pairs the ends of the phase (the row
     x Q(x) = -gamma zeta^j Q_{m'-1}): section 56's staircase, and section 191.2's hole of charge -1.  Tabulated for M = 2, 4, 8.
 (c) [P] SAME-ANGLE CANCELLATION.  For n = 2^m the half-polygon {zeta^s : s < n/2} is a Q-basis of Q(zeta_n), so a signed
     sum sum_s v_s zeta^s (v_s in {0, +-1}) vanishes iff v_s = v_{s+n/2} for every s: every vector is cancelled by a same-sign
     partner on the same diameter (281-A in the signed setting).  Exhaustive at n = 8 (3^8 vectors), sampled at n = 16.
 (d) [D] The deep holes +-u have the same angle mod pi; the odd-lift resultants all have the same angle (section 64.3); an
     accident (K) would be a signed cancellation that holds in F_r without a same-angle partner in C -- none has been found
     on these lines except at q = 17, where F_17^x is the polygon (section 51.3).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, itertools, cmath, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import build, Q

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, Q); pts = [pow(g, i, Q) for i in range(n)]; w = [pow(pts[i], 2, Q) for i in range(h)]
    # (a) the trit and the two syndrome channels
    def check(c):
        cplus = [c[i] + c[i + h] for i in range(h)]; cx = [(pts[i] * (c[i] - c[i + h])) % Q for i in range(h)]
        assert all(v in (0, 1, 2) for v in cplus) and all(cx[i] in (0, pts[i], (-pts[i]) % Q) for i in range(h))
        assert all((cx[i] == 0) == (cplus[i] in (0, 2)) for i in range(h))
        s = [sum(c[i] * pow(pts[i], k, Q) for i in range(n)) % Q for k in range(n)]
        assert all(s[2 * k] == sum(cplus[i] * pow(w[i], k, Q) for i in range(h)) % Q and s[2 * k + 1] == sum(cx[i] * pow(w[i], k, Q) for i in range(h)) % Q for k in range(h))
    rnd = random.Random(3)
    for _ in range(2000): check([rnd.randrange(2) for _ in range(n)])
    g2, mp, red, res, C = build(32, 16, 3, 2, [0], 1)
    for T, gm in C: check([1 if i in T else 0 for i in range(n)])
    print(f"(a) the trit c^x in {{0, +-sqrt w}}, zero iff the diameter is empty or full; even syndromes read the binary word, odd the ternary word  [{time.time()-t0:.0f}s]")
    # (b) the wrap
    for M in (2, 4, 8):
        for a in range(M + 1, 2 * M + 1):
            twice = [q for q in range(M) if (a + q) // M == 2]; assert twice == list(range(2 * M - a, M)) and all((a + q) // M <= 2 for q in range(M))
        assert [q for q in range(M) if (M + 1 + q) // M == 2] == [M - 1]
    print("(b) at a = M+1 exactly the top phase is read twice; at a = M+k the phases M-1..M-k; at a = 2M all  [M = 2, 4, 8]")
    # (c) same-angle cancellation of signed sums of 2-power roots of unity
    nn = 8; zs = [cmath.exp(2j * math.pi * s / nn) for s in range(nn)]; van = ok = 0
    for v in itertools.product((-1, 0, 1), repeat=nn):
        if abs(sum(v[s] * zs[s] for s in range(nn))) < 1e-9:
            van += 1; ok += all(v[s] == v[s + nn // 2] for s in range(nn // 2))
    assert van == ok == 3 ** (nn // 2)
    nn = 16; zs = [cmath.exp(2j * math.pi * s / nn) for s in range(nn)]; rnd = random.Random(5); van = ok = 0
    for _ in range(200000):
        v = [rnd.choice((-1, 0, 1)) for _ in range(nn)]
        if abs(sum(v[s] * zs[s] for s in range(nn))) < 1e-9: van += 1; ok += all(v[s] == v[s + 8] for s in range(8))
    assert van == ok
    print(f"(c) signed sums of 2-power roots of unity vanish iff v_s = v_(s+n/2): exhaustive at n = 8 ({3**4} vanishing vectors), {van} sampled at n = 16, all antipodally paired")
    print("OK -- the prize is not proved")
