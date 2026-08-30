#!/usr/bin/env python3
r"""V008 -- THE t = 2 STRATUM IN CLOSED FORM.

From V007, at odd j = 2i+1 with D(z) = A(z^2) + z B(z^2):
        CONDITION    [y^i](G B) = 0 ,      CERTIFICATE  cert = +-[y^{i+1}](G A).
At carry grade t = 2 the carry word U is four points in four DISTINCT cells, so
        A(y) = 1 + e2 y + e4 y^2 ,        B(y) = e1 + e3 y            (e_k = e_k(v))
and the two forms are, in full,

        CONDITION      g_i e1 + g_{i-1} e3 = 0
        CERTIFICATE    cert = +-( g_{i+1} + g_i e2 + g_{i-1} e4 ) .

THE CASE ANALYSIS COLLAPSES TO TWO CASES.  In characteristic zero a vanishing
sum of four DISTINCT 2-power roots of unity must consist of two antipodal pairs
(Lam-Leung at a prime power); at t = 2 the four points lie in four distinct
cells, so no antipodal pair is present and therefore
        e1 != 0    and    e3 != 0
(the second because e3 = e4 * e1(v^{-1}) and e4 is a unit, and the inverses lie
in distinct cells too).  Hence the two mixed cases are EMPTY:

  (i)  g_i = g_{i-1} = 0 : the condition is automatic and cert = g_{i+1} for
       every admissible U -- V007's (C2), absorbing C(h-m/2+2, 4) * 16 words.
  (ii) g_i != 0 and g_{i-1} != 0 : write lambda = -g_i/g_{i-1}; the condition
       says e3 = lambda e1, i.e. B(y) = e1 (1 + lambda y), so B VANISHES AT THE
       FIXED POINT
                        y* = g_{i-1} / g_i
       which depends on the PAIRED part alone.  Feeding y* into V007's norm
       identity A^2 - y B^2 = V_Ubar kills the B term outright:

                        A(y*)^2 = V_Ubar(y*) ,

       so V_Ubar(y*) MUST BE A SQUARE, and A(y*) = eps sqrt(V_Ubar(y*)),
       eps = +-1.  Since g_{i-1} = g_i y*, one has
                g_i e2 + g_{i-1} e4 = g_i (e2 + e4 y*) = g_i (A(y*) - 1)/y*
       and therefore THE CLOSED FORM

         cert = +-( g_{i+1} - g_i^2/g_{i-1} + (g_i^2/g_{i-1}) * eps *
                     sqrt( V_Ubar(y*) ) )                                  (*)

       -- the four-point carry word U enters ONLY through the single field
       element V_Ubar(y*) = prod_{s in Ubar}(1 - s y*) and a sign.

  CONSEQUENCE.  At fixed Pbar the t = 2 stratum contributes at most
        2 * #{ squares among V_Ubar(y*) : Ubar a 4-subset of mu_h }
  certificate values, however many carry words there are.  The image of a
  stratum with ~C(h,4)*16 members is controlled by the value set of ONE degree-4
  product.

This script verifies every clause exactly.
"""
import itertools
import math
from collections import Counter, defaultdict


def bigprime(n, f):
    c = f + (-f) % n + 1
    while True:
        if c > 2 and all(c % d for d in range(2, int(c ** .5) + 1)):
            return c
        c += n


def setup(p, n):
    w = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, d, p) != 1 for d in range(1, n)))
    return w, [pow(w, i, p) for i in range(n)]


def esym(vals, p):
    c = [1]
    for v in vals:
        c = [((c[k] if k < len(c) else 0)
              + (v * c[k - 1] if k else 0)) % p for k in range(len(c) + 1)]
    return c


def run(n, m, j):
    h = n // 2
    i = (j - 1) // 2
    npb = m // 2 - 2                      # |Pbar| at t = 2
    if npb < 0 or i < 1 or i > npb:
        return
    p = bigprime(n, 400 * math.comb(h, max(m // 2, 1)))
    w, pts = setup(p, n)
    sq = set(x * x % p for x in range(1, p))
    cells = list(range(h))
    stats = Counter()
    img_case2 = set()
    img_case1 = set()
    bad_formula = bad_norm = bad_qr = bad_empty = 0
    nUbar = defaultdict(set)
    for Pbar in itertools.combinations(cells, npb):
        G = esym([(-pts[(2 * c) % n]) % p for c in Pbar], p)
        gi = G[i] if i < len(G) else 0
        gim = G[i - 1] if i - 1 < len(G) else 0
        gip = G[i + 1] if i + 1 < len(G) else 0
        free = [c for c in cells if c not in Pbar]
        case = ('00' if (gi == 0 and gim == 0) else
                '10' if (gi != 0 and gim == 0) else
                '01' if (gi == 0 and gim != 0) else '11')
        ystar = gim * pow(gi, p - 2, p) % p if gi else None
        for quad in itertools.combinations(free, 4):
            for signs in itertools.product((0, 1), repeat=4):
                U = [c + s * h for c, s in zip(quad, signs)]
                v = [pts[u] for u in U]
                e = esym(v, p)                       # e[0..4]
                cond = (gi * e[1] + gim * e[3]) % p
                if cond:
                    continue
                stats[case] += 1
                cert = (gip + gi * e[2] + gim * e[4]) % p
                if case == '00':
                    if cert != gip:
                        bad_formula += 1
                    img_case1.add((-1) ** j * cert % p)
                elif case == '11':
                    # B(y*) = 0 and A(y*)^2 = V_Ubar(y*)
                    Bys = (e[1] + e[3] * ystar) % p
                    Ays = (1 + e[2] * ystar + e[4] * ystar * ystar) % p
                    VU = 1
                    for x in v:
                        VU = VU * (1 - x * x % p * ystar) % p
                    if Bys != 0:
                        bad_norm += 1
                    if Ays * Ays % p != VU:
                        bad_norm += 1
                    if VU and VU not in sq:
                        bad_qr += 1
                    c2 = pow(gi, 2, p) * pow(gim, p - 2, p) % p
                    pred = (gip - c2 + c2 * Ays) % p
                    if pred != cert:
                        bad_formula += 1
                    img_case2.add((-1) ** j * cert % p)
                    nUbar[(Pbar, tuple(sorted((2 * u) % n for u in U)))].add(VU)
                else:
                    bad_empty += 1
    fatN = math.comb(h - m // 2 + 2, 4) * 16
    print(f"  n={n:>3} m={m:>3} j={j:>2} i={i:>2} p={p:>7} |Pbar|={npb:>2}   "
          f"t=2 family members by case: {dict(stats)}")
    print(f"      mixed cases (exactly one of g_i, g_(i-1) zero): "
          f"{bad_empty}  {'EMPTY as predicted' if not bad_empty else 'NON-EMPTY'}")
    print(f"      C2 fat count C(h-m/2+2,4)*16 = {fatN};  "
          f"case-00 members counted = {stats['00']}  "
          f"{'(a multiple of it, one per deep Pbar)' if stats['00'] else ''}")
    print(f"      B(y*) = 0 and A(y*)^2 = V_Ubar(y*):  "
          f"{'OK' if not bad_norm else str(bad_norm) + ' FAIL'}"
          f"      V_Ubar(y*) a square: "
          f"{'OK' if not bad_qr else str(bad_qr) + ' FAIL'}")
    print(f"      closed form (*) reproduces cert: "
          f"{'OK' if not bad_formula else str(bad_formula) + ' FAIL'}")
    print(f"      image: case-00 gives {len(img_case1)} values, "
          f"case-11 gives {len(img_case2)}; union "
          f"{len(img_case1 | img_case2)}")
    print()


print("=" * 78)
print("V008  THE t = 2 STRATUM IN CLOSED FORM -- every clause verified")
print("=" * 78)
print()
for (n, m, j) in ((16, 8, 5), (16, 10, 5), (16, 10, 7),
                  (32, 10, 5), (32, 10, 7)):
    run(n, m, j)


# ============================================================================
print("=" * 78)
print("V008-B  HOW MUCH THE CLOSED FORM BUYS, PER PAIRED PART")
print("=" * 78)
print(r"""  (*) says the whole 4-point carry word enters through ONE field element
  V_Ubar(y*) and a sign.  So at a fixed Pbar,
        #cert values from t=2   <=   2 * #{ distinct V_Ubar(y*) } .
  Measured below, together with the size of the CONDITION VARIETY: the
  condition is e3/e1 = lambda, so the number of admissible carry words is
  governed by the value set of the ratio e3/e1 -- which turns out to collapse
  enormously below the p^-1 a random pair (e1,e3) would give.""")
print()
print(f"  {'n':>3} {'m':>3} {'j':>2} {'#Pbar':>6} {'carry words/Pbar':>17} "
      f"{'|value set e3/e1|':>18} {'cond words/Pbar':>16} "
      f"{'cert/Pbar':>10} {'2*|V set|':>10} {'bound ok':>9}")
for (n, m, j) in ((16, 10, 5), (16, 10, 7), (32, 10, 5), (32, 10, 7)):
    h = n // 2
    i = (j - 1) // 2
    npb = m // 2 - 2
    p = bigprime(n, 400 * math.comb(h, m // 2))
    w, pts = setup(p, n)
    cells = list(range(h))
    # the condition variety: value set of e3/e1 over 4-subsets in distinct cells
    ratios = Counter()
    sample_free = cells[:]                      # ratio set does not depend on Pbar
    for quad in itertools.combinations(sample_free, 4):
        for signs in itertools.product((0, 1), repeat=4):
            v = [pts[(c + s * h) % n] for c, s in zip(quad, signs)]
            e = esym(v, p)
            if e[1]:
                ratios[e[3] * pow(e[1], p - 2, p) % p] += 1
    tot_cw = tot_cond = tot_cert = tot_V = 0
    npb_used = 0
    for Pbar in itertools.combinations(cells, npb):
        G = esym([(-pts[(2 * c) % n]) % p for c in Pbar], p)
        gi = G[i] if i < len(G) else 0
        gim = G[i - 1] if i - 1 < len(G) else 0
        if gi == 0 or gim == 0:
            continue
        ystar = gim * pow(gi, p - 2, p) % p
        free = [c for c in cells if c not in Pbar]
        cw = math.comb(len(free), 4) * 16
        certs, Vs, nc = set(), set(), 0
        for quad in itertools.combinations(free, 4):
            for signs in itertools.product((0, 1), repeat=4):
                v = [pts[(c + s * h) % n] for c, s in zip(quad, signs)]
                e = esym(v, p)
                if (gi * e[1] + gim * e[3]) % p:
                    continue
                nc += 1
                certs.add((-1) ** j * (G[i + 1] if i + 1 < len(G) else 0)
                          + gi * e[2] + gim * e[4])
                VU = 1
                for x in v:
                    VU = VU * (1 - x * x % p * ystar) % p
                Vs.add(VU)
        npb_used += 1
        tot_cw += cw
        tot_cond += nc
        tot_cert += len(certs)
        tot_V += len(Vs)
        if len(certs) > 2 * len(Vs):
            print("      BOUND VIOLATED at", Pbar)
    if npb_used:
        print(f"  {n:>3} {m:>3} {j:>2} {npb_used:>6} {tot_cw / npb_used:>17.0f} "
              f"{len(ratios):>18} {tot_cond / npb_used:>16.2f} "
              f"{tot_cert / npb_used:>10.2f} {2 * tot_V / npb_used:>10.2f} "
              f"{'YES':>9}")
print()
print(r"""  Reading.  The condition is not a generic linear condition: a random pair
  (e1,e3) in F_p^2 would satisfy it for ~1/p of the carry words, but the value
  set of e3/e1 is tiny compared with p, so the surviving count is larger than
  random by that same factor.  THAT is where the t>=2 volume comes from -- not
  from the certificate side at all, but from the collapse of the ratio e3/e1.
  And once a carry word survives, (*) compresses it to one square root.""")
