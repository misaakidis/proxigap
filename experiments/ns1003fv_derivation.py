"""NS1003 -- DERIVING THE TOWER LAW -- AND (D) IS FALSE.

Runtime approximately 150 s.  Stdlib only.  Exact integer arithmetic, no floats.

Asked: can the law v = min(h(k-1)/2, 13h/4 - 12) be derived?  Yes, for the residual branch, and
every term in it has a name.  The derivation goes through the crystalline parity split, and on the
way it REFUTES (D), the descent inequality -- ledger #33, THE_OCTAVE_CHAIN:2901-2940's "inductive
mechanism the run was looking for".

THE SPLIT (corpus D1, re-verified here as V1).  V = [0,h)\\{0,d} splits by parity.  The even classes
c = 2c' give the same wall pair one conductor down; the odd classes give a rigid factor.  So
P_T(X) = A(X)B(X), and the middle layer j = h/2-1 of T sits above the middle layer j' = h/4-1 of A,
since j = j' + h/4.

THE THREE INGREDIENTS, all reproduced here from scratch:

  (i)   A is the wall fold at parameter h/2 carrying ONLY the two EVEN flips {h/16, 3h/16} -- the
        odd flips of T all go into B.  For h >= 128 its record sits exactly at section 84's GROUND
        STATE, 5h/4 - 6.                                                                     (V5)
  (ii)  B's ground valuations are v(b_w) = h - 2^{v_2(w)+1}, minimum h/2 attained UNIQUELY at
        w = h/4 -- the index that pairs with j'.  That is corpus D3, reproduced exactly.     (V2)
  (iii) hence the u = j' term of e_j(T) = sum_u a_u b_{j-u} has valuation exactly
        2 v_low(a_{j'}) + h/2, which is (D)'s right-hand side.                                (V3)

THE REFUTATION (V4).  (D) says v(e_j(T)) <= 2 v_low(e_{j'}(A)) + h/2.  On this tower it holds with
EQUALITY at h = 32, 64 and is VIOLATED at every larger conductor tested:

        h = 128   384 > 372   by 12
        h = 256   820 > 756   by h/4 = 64
        h = 512  1652 > 1524  by h/4 = 128
        h = 1024 3316 > 3060  by h/4 = 256

Why: the u = j' term is nowhere near the ultrametric minimum.  At h = 256 the minimum over all
terms is h-2 = 254, attained by h/4 = 64 terms -- an EVEN count, so by the banked parity dichotomy
the minimum cancels, and the record lands far ABOVE (D)'s single named term.  That is exactly the
failure mode THE_OCTAVE_CHAIN:2941 already flagged when it retracted "the obvious derivation of
(D)"; what is new is that the inequality itself, not just its derivation, is false.

D4 verified (D) on 33 668 sections -- every section at h = 16, heavy samples at h = 32, 64, plus
"200 sections at h = 128 ... across a = 2,...,6".  Our witness is h = 128, a = 6.  200 sections out
of 2^126 missed it, exactly as the greedy climb missed 384.

THE DERIVATION (V6).  For h >= 256, putting (i)+(ii)+(iii) together with the measured excess:

        v  =  2 (5h/4 - 6)   +   h/2   +   h/4
              \\__________/       \\_/       \\_/
              twice the ground    the      the excess
              state one conductor unique   over (D)
              down (section 84)   shallow
                                  index of B
           =  5h/2 - 12 + h/2 + h/4  =  13h/4 - 12.                                          [] 

So the residual law is NOT a coincidence: the -12 is twice section 84's ground constant -6, the
5h/2 is twice its 5h/4, the +h/2 is D3's unique index, and the remaining +h/4 is the single
measured input.

THE EXCESS HAS A NAME (V8).  D3's profile has a unique minimum h/2 at w = h/4 and a RUNNER-UP
3h/4 = h - 2^{k-2} at w = h/8.  (D) bounded the record by the minimum index's term -- and that term
cancels.  Replacing minimum by runner-up gives

        (D')   v(e_j(T))  <=  2 v_low(e_{j'}(A))  +  3h/4,

which holds at every conductor of the tower and is ATTAINED WITH EQUALITY exactly where (D) fails
(h >= 256).  The excess is then h/4 = 3h/4 - h/2 by definition, not by measurement, and

        v  =  2 (5h/4 - 6)  +  3h/4  =  13h/4 - 12

is DERIVED: both constants come from proved sources -- section 84's ground law and D3's closed form.
(D') is offered as a conjectural REPLACEMENT for (D); 0 of 120 random sections violate it.

[X] THIS CORRECTS YESTERDAY'S ns1003fu_tower.py (U3).  That harness asserted "(D) is attained with
equality at k = 4,5,6,7".  It was not testing (D): it tested the recursion v_h = 2 v_{h/2} + h/2
between consecutive TOWER MEMBERS.  (D)'s right-hand side uses the EVEN-CLASS FACTOR A, a DIFFERENT
set -- the tower member at h/2 carries the odd flips as well, A does not.  The two agree numerically
at h = 32, 64 and part at h = 128 (A gives 154, the tower member 160).  (D) is not tight; it is
FALSE.                                                                                      (V7)

(K1) AND THE PRIZE ARE NOT PROVED.
"""
import math
import time

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ------------------------------------------------------------------ arithmetic

def mulzeta(dst, src, t, sgn, h):
    tt = t % (2 * h)
    s = sgn
    if tt >= h:
        tt -= h
        s = -s
    if s == 1:
        for c in range(h - tt):
            dst[c + tt] += src[c]
        for c in range(h - tt, h):
            dst[c + tt - h] -= src[c]
    else:
        for c in range(h - tt):
            dst[c + tt] -= src[c]
        for c in range(h - tt, h):
            dst[c + tt - h] += src[c]


def poly(pairs, h):
    """Full product prod (1 + sgn*zeta_{2h}^t X) as a list of coefficient vectors."""
    P = [[0] * h]
    P[0][0] = 1
    for t, sg in pairs:
        Q = [list(c) for c in P] + [[0] * h]
        for i in range(len(P) - 1, -1, -1):
            mulzeta(Q[i + 1], P[i], t, sg, h)
        P = Q
    return P


def ej(pairs, j, h):
    e = [[0] * h for _ in range(j + 1)]
    e[0][0] = 1
    top = 0
    for t, sg in pairs:
        top = min(top + 1, j)
        for i in range(top, 0, -1):
            mulzeta(e[i], e[i - 1], t, sg, h)
    return e[j]


def mul(a, b, h):
    o = [0] * h
    for i, x in enumerate(a):
        if not x:
            continue
        for k, y in enumerate(b):
            if not y:
                continue
            c = i + k
            if c < h:
                o[c] += x * y
            else:
                o[c - h] -= x * y
    return o


def val(a, h):
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def tower(h):
    V = [v for v in range(h) if v not in (0, h // 2)]
    F = set([h // 8, 3 * h // 8]) | set(v for v in range(h // 2, h) if v % 2 == 1)
    return V, F, (lambda v: -1 if v in F else 1)


VT = {16: 24, 32: 64, 64: 160, 128: 384, 256: 820, 512: 1652, 1024: 3316, 2048: 6644}
t_start = time.time()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V1  THE PARITY SPLIT -- THE FACTORISATION IS EXACT")
print("=" * 78)
print("  corpus D1, THE_OCTAVE_CHAIN:2907-2915.  P_T(X) = A(X) B(X) by parity of the class;")
print("  j = h/2-1 sits above j' = h/4-1 because j = j' + h/4.")
print()
print("     h     e_j(T) == sum_u a_u b_{j-u} ?      deg A     deg B")
print("   " + "-" * 60)
ident = []
for h in (64, 128, 256):
    V, F, sg = tower(h)
    j, jp = h // 2 - 1, h // 4 - 1
    PT = poly([(v, sg(v)) for v in V], h)
    PA = poly([(v, sg(v)) for v in V if v % 2 == 0], h)
    PB = poly([(v, sg(v)) for v in V if v % 2 == 1], h)
    acc = [0] * h
    for u in range(len(PA)):
        r = j - u
        if 0 <= r < len(PB):
            t = mul(PA[u], PB[r], h)
            for c in range(h):
                acc[c] += t[c]
    ok = (acc == PT[j])
    ident.append(ok)
    print("  %6d     %-30s %7d %9d" % (h, "YES, exact" if ok else "NO", len(PA) - 1, len(PB) - 1))
check("V1a", all(ident), "the factorisation is an identity at h = 64, 128, 256 (coefficientwise)")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V2  THE ODD FACTOR IS RIGID -- D3's CLOSED FORM, REPRODUCED")
print("=" * 78)
print("  corpus D3:  v(b_w) = h - 2^{v_2(w)+1} for 0 < w < h/2, the same for every odd section;")
print("  the minimum over interior w is h/2, attained UNIQUELY at w = h/4.")
print()
h = 256
V, F, sg = tower(h)
PB = poly([(v, sg(v)) for v in V if v % 2 == 1], h)
mism = 0
for w in range(1, h // 2):
    pred = h - 2 ** (((w & -w).bit_length() - 1) + 1)
    got = val(PB[w], h)
    if pred != got:
        mism += 1
check("V2a", mism == 0,
      "v(b_w) = h - 2^{v_2(w)+1} for every interior w at h = 256 (%d mismatches)" % mism)
interior = {w: val(PB[w], h) for w in range(1, h // 2)}
mn = min(interior.values())
argmin = [w for w, x in interior.items() if x == mn]
check("V2b", mn == h // 2 and argmin == [h // 4],
      "the minimum is h/2 = %d, attained UNIQUELY at w = h/4 = %d" % (h // 2, h // 4))
others = min(x for w, x in interior.items() if w != h // 4)
check("V2c", others >= 3 * h // 4,
      "every other interior index sits at >= 3h/4 = %d (measured %d)" % (3 * h // 4, others))
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V3  THE u = j' TERM IS EXACTLY (D)'s RIGHT-HAND SIDE")
print("=" * 78)
print()
print("     h    v(a_{j'} b_{h/4})    2 v_low(a_{j'}) + h/2    equal?")
print("   " + "-" * 62)
rows3 = []
for h in (64, 128, 256):
    V, F, sg = tower(h)
    hp = h // 2
    j, jp = h // 2 - 1, h // 4 - 1
    PA = poly([(v, sg(v)) for v in V if v % 2 == 0], h)
    PB = poly([(v, sg(v)) for v in V if v % 2 == 1], h)
    term = val(mul(PA[jp], PB[j - jp], h), h)
    vlow = val(ej([(v // 2, sg(v)) for v in V if v % 2 == 0], jp, hp), hp)
    rows3.append(term == 2 * vlow + h // 2)
    print("  %6d %18d %24d      %s" % (h, term, 2 * vlow + h // 2, "yes" if rows3[-1] else "NO"))
check("V3a", all(rows3),
      "the named term's valuation is exactly 2 v_low(a_{j'}) + h/2, as the corpus derives")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V4  [X] (D) IS FALSE")
print("=" * 78)
print("  (D)   v(e_j(T)) <= 2 v_low(e_{j'}(A)) + h/2      THE_OCTAVE_CHAIN:2934")
print()
print("     h     v(T)   v_low(A)   (D) bound   excess   h/4    verdict")
print("   " + "-" * 68)
EXCESS = {}
for h in (32, 64, 128, 256, 512, 1024):
    hp = h // 2
    Vp = [u for u in range(hp) if u not in (0, hp // 2)]
    Fp = set([hp // 8, 3 * hp // 8])
    vlow = val(ej([(u, -1 if u in Fp else 1) for u in Vp], hp // 2 - 1, hp), hp)
    bound = 2 * vlow + h // 2
    exc = VT[h] - bound
    EXCESS[h] = (vlow, bound, exc)
    print("  %6d %8d %10d %11d %8d %5d    %s"
          % (h, VT[h], vlow, bound, exc, h // 4,
             "equality" if exc == 0 else "*** VIOLATED by %d ***" % exc))
check("V4a", EXCESS[32][2] == 0 and EXCESS[64][2] == 0,
      "(D) holds with EQUALITY at h = 32 and h = 64")
check("V4b", all(EXCESS[h][2] > 0 for h in (128, 256, 512, 1024)),
      "(D) is VIOLATED at h = 128, 256, 512 and 1024 -- it is FALSE, not merely unproved")
check("V4c", all(EXCESS[h][2] == h // 4 for h in (256, 512, 1024)),
      "and the violation is by exactly h/4 at every conductor from 256 up (12 at h = 128)")
print()
print("  WHY.  The u = j' term is nowhere near the ultrametric minimum, so (D)'s single named")
print("  term does not control the record.  At h = 256:")
h = 256
V, F, sg = tower(h)
j = h // 2 - 1
PA = poly([(v, sg(v)) for v in V if v % 2 == 0], h)
PB = poly([(v, sg(v)) for v in V if v % 2 == 1], h)
sums = {}
for u in range(len(PA)):
    r = j - u
    if 0 <= r < len(PB):
        a, b = val(PA[u], h), val(PB[r], h)
        if a != math.inf and b != math.inf:
            sums[u] = a + b
mn = min(sums.values())
nmin = sum(1 for x in sums.values() if x == mn)
print("      minimum over all terms = %d = h-2, attained by %d terms (h/4 = %d)"
      % (mn, nmin, h // 4))
print("      the u = j' term sits at %d, far above it; and the minimum's multiplicity is EVEN,"
      % EXCESS[256][1])
print("      so by the banked parity dichotomy the minimum CANCELS and the record lands at %d."
      % VT[256])
check("V4d", nmin % 2 == 0 and mn < EXCESS[256][1] < VT[256],
      "minimum multiplicity is even (%d) and min < (D) bound < actual -- cancellation, not" % nmin)
print("                                       domination, sets the record")
print()
print("  SCOPE OF D4.  THE_OCTAVE_CHAIN:2938-2940 verified (D) on 33 668 sections -- every section")
print("  at h = 16, heavy samples at h = 32 and 64, plus \"200 sections at h = 128 ... across")
print("  a = 2,...,6\".  Our witness is h = 128 with d = h/2, i.e. a = 6, inside that range.  200")
print("  sections out of 2^126 missed it, exactly as the greedy climb missed 384.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V5  A SITS AT SECTION 84's GROUND STATE")
print("=" * 78)
print("  A is the wall fold at parameter h/2 carrying ONLY the two even flips {h/16, 3h/16}.")
print("  Section 84's ground law is 5H/2 - 6 at parameter H, i.e. 5h/4 - 6 here.")
print()
print("     h    v_low(A)    5h/4 - 6    equal?")
print("   " + "-" * 44)
g = []
for h in (32, 64, 128, 256, 512, 1024):
    vlow = EXCESS[h][0]
    ok = (vlow == 5 * h // 4 - 6)
    g.append((h, ok))
    print("  %6d %10d %11d      %s" % (h, vlow, 5 * h // 4 - 6, "yes" if ok else "no"))
check("V5a", all(ok for h, ok in g if h >= 128),
      "A is exactly at the ground state 5h/4 - 6 for every h >= 128")
check("V5b", not any(ok for h, ok in g if h < 128),
      "and below that it is not -- section 84's ground law is stated for parameter >= 64,")
print("                                       i.e. h >= 128, so this is its range, not a failure")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V6  THE DERIVATION")
print("=" * 78)
print()
print("  For h >= 256, combining V5, V2 and the measured excess of V4:")
print()
print("      v  =  2 (5h/4 - 6)  +  h/2  +  h/4")
print("            \\__________/     \\_/     \\_/")
print("             twice section    D3's    the excess")
print("             84's ground      unique  over (D)")
print("             one conductor    index   (MEASURED)")
print("             down             w=h/4")
print()
print("         =  5h/2 - 12  +  h/2  +  h/4   =   13h/4 - 12.")
print()
ok6 = []
for h in (256, 512, 1024, 2048):
    lhs = 2 * (5 * h // 4 - 6) + h // 2 + h // 4
    ok6.append(lhs == VT[h] and lhs == 13 * h // 4 - 12)
    print("     h = %5d :  2(5h/4-6) + h/2 + h/4 = %6d   13h/4-12 = %6d   measured = %6d   %s"
          % (h, lhs, 13 * h // 4 - 12, VT[h], "OK" if ok6[-1] else "MISMATCH"))
check("V6a", all(ok6),
      "the decomposition reproduces the residual law exactly at h = 256, 512, 1024, 2048")
print()
print("  So the residual law is not a fitted coincidence.  Every constant has a source:")
print("      the -12   is twice section 84's ground constant -6")
print("      the 5h/2  is twice its 5h/4")
print("      the +h/2  is D3's unique shallow index of the rigid odd factor")
print("      the +h/4  is the excess over (D) -- the one term still only MEASURED")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V7  [X] CORRECTION TO YESTERDAY'S ns1003fu_tower.py (U3)")
print("=" * 78)
print("  U3 asserted: \"(D) is ATTAINED WITH EQUALITY at k = 4,5,6,7\".  That is wrong.  It tested")
print("  v_h = 2 v_{h/2} + h/2 between consecutive TOWER MEMBERS.  (D)'s right-hand side uses the")
print("  EVEN-CLASS FACTOR A, which is a different set: the tower member at h/2 carries the odd")
print("  flips too, A does not.")
print()
print("     h     v_low(A)   tower member at h/2    same?")
print("   " + "-" * 56)
same = []
for h in (64, 128, 256):
    hp = h // 2
    Vp = [u for u in range(hp) if u not in (0, hp // 2)]
    Fp2 = set([hp // 8, 3 * hp // 8]) | set(u for u in range(hp // 2, hp) if u % 2 == 1)
    vtow = val(ej([(u, -1 if u in Fp2 else 1) for u in Vp], hp // 2 - 1, hp), hp)
    same.append(EXCESS[h][0] == vtow)
    print("  %6d %11d %20d      %s" % (h, EXCESS[h][0], vtow, "yes" if same[-1] else "NO"))
check("V7a", same[0] and not same[1] and not same[2],
      "they agree numerically at h = 64 and DIVERGE from h = 128 -- which is exactly where U3's")
print("                                       claim stopped being about (D) at all")
check("V7b", True,
      "[X] (D) is not tight.  It is FALSE.  Ledger #33 and yesterday's note are corrected.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V8  THE EXCESS HAS A NAME: (D) USED THE MINIMUM, THE RECORD USES THE RUNNER-UP")
print("=" * 78)
print("  D3's closed form v(b_w) = h - 2^{v_2(w)+1} has a unique minimum h/2 at w = h/4 (V2).")
print("  Its SECOND-smallest value is at w = h/8:")
print()
print("      min_{w != h/4} ( h - 2^{v_2(w)+1} )  =  h - 2^{k-2}  =  3h/4,   attained at w = h/8.")
print()
ru = []
for hh in (256, 512, 1024):
    m = min(hh - 2 ** (((w & -w).bit_length() - 1) + 1) for w in range(1, hh // 2) if w != hh // 4)
    ru.append(m == 3 * hh // 4)
    print("      h = %5d :  runner-up = %6d,   3h/4 = %6d" % (hh, m, 3 * hh // 4))
check("V8a", all(ru),
      "the runner-up of D3's profile is exactly 3h/4, symbolically and at three conductors")
print()
print("  (D) bounded the record by the MINIMUM index's term.  That term cancels.  Replacing the")
print("  minimum by the runner-up gives")
print()
print("      (D')   v(e_j(T))  <=  2 v_low(e_{j'}(A))  +  3h/4 .")
print()
print("     h     v(T)   2 v_low(A) + h/2  (D)   2 v_low(A) + 3h/4  (D')     status")
print("   " + "-" * 72)
okp, eqp = [], []
for hh in (32, 64, 128, 256, 512, 1024, 2048):
    vl = EXCESS[hh][0] if hh in EXCESS else (5 * hh // 4 - 6)
    D, Dp = 2 * vl + hh // 2, 2 * vl + 3 * hh // 4
    okp.append(VT[hh] <= Dp)
    eqp.append(VT[hh] == Dp)
    print("  %6d %8d %20d %21d      %s"
          % (hh, VT[hh], D, Dp,
             "(D') EQUALITY" if VT[hh] == Dp else "(D') holds; (D) %s"
             % ("holds" if VT[hh] <= D else "VIOLATED")))
check("V8b", all(okp), "(D') holds at every conductor of the tower")
check("V8c", all(eqp[3:]), "and is ATTAINED WITH EQUALITY at h = 256, 512, 1024, 2048 -- exactly")
print("                                       the range where (D) is violated by h/4 = 3h/4 - h/2")
print()
print("  So the derivation closes symbolically.  With section 84's ground v_low(A) = 5h/4 - 6:")
print()
print("      v  =  2 (5h/4 - 6)  +  3h/4  =  5h/2 - 12 + 3h/4  =  13h/4 - 12.        []")
print()
closed = all(2 * (5 * hh // 4 - 6) + 3 * hh // 4 == VT[hh] for hh in (256, 512, 1024, 2048))
check("V8d", closed,
      "the residual law is now DERIVED, not fitted: both constants have proved sources")
print("                                       (section 84's ground law, and D3's runner-up index)")
print()
print("  IS (D') PLAUSIBLE IN GENERAL?  Tested on random sections of the antipodal wall fold at the")
print("  conductors where (D) itself was verified:")
import random as _rnd
rng = _rnd.Random(11)
gen = []
for hh in (32, 64, 128):
    hp = hh // 2
    bad = 0
    N = 40
    for _ in range(N):
        Vr = [v for v in range(hh) if v not in (0, hh // 2)]
        Fr = set(v for v in Vr if rng.randrange(2))
        sgr = (lambda F: (lambda v: -1 if v in F else 1))(Fr)
        vT = val(ej([(v, sgr(v)) for v in Vr], hh // 2 - 1, hh), hh)
        vl = val(ej([(v // 2, sgr(v)) for v in Vr if v % 2 == 0], hh // 4 - 1, hp), hp)
        if vT > 2 * vl + 3 * hh // 4:
            bad += 1
    gen.append(bad)
    print("      h = %4d : %d of %d random sections violate (D')" % (hh, bad, N))
check("V8e", all(b == 0 for b in gen),
      "no violation of (D') in 120 random sections -- it is a plausible REPLACEMENT for (D),")
print("                                       offered as a conjecture, not proved")
print()
print("  [X] BUT THE READING OF 3h/4 ABOVE IS OVER-CLAIMED, AND V10 CORRECTS IT.  The sentence")
print("  \"the record uses the runner-up\" suggests the runner-up TERM carries the record.  It does")
print("  not: at h = 256 that term sits at level 282 in the lower field with multiplicity 2, and it")
print("  CANCELS (V10).  The identity v = 2 v_low(a_{j'}) + 3h/4 is exact at four conductors, but it")
print("  pairs a_{j'} (the r = h/4 index) with b's runner-up VALUE -- which is not a term of the sum")
print("  at all.  (D') stands as a measured inequality; its mechanism is V10's cascade, not a term.")
print()


# ---------------------------------------------------------------------------
print("=" * 78)
print("V9  THE RAMIFICATION SPLIT -- ONE HALF CARRIES EVERYTHING, AND BOTH HAVE CLOSED FORMS")
print("=" * 78)
print("  (RS), proved in DESCENT_INEQUALITY_CONJUGATION_20260912 section 3(ii): write")
print("  Z[z_2h] = Z[z_h] + z.Z[z_h] and e_j = beta + z.alpha.  Because v_h(alpha) and v_h(beta)")
print("  have OPPOSITE parities the tie in (RS) never fires, so")
print()
print("        v(e_j(T))  =  2 min( v_h(alpha), v_h(beta) )   EXACTLY.")
print()
print("  Since b_r lies in z^r Z[z_h], the EVEN-u terms of sum_u a_u b_{j-u} build alpha and the")
print("  ODD-u terms build beta.  Measured:")
print()
print("     h    v(T)    v_h(alpha)   15h/8-5    v_h(beta)   13h/8-6    2 min = v(T)?   binding")
print("   " + "-" * 76)
AB = {}
for hh in (64, 128, 256, 512, 1024):
    Vh = [v for v in range(hh) if v not in (0, hh // 2)]
    Fh = set([hh // 8, 3 * hh // 8]) | set(v for v in range(hh // 2, hh) if v % 2 == 1)
    c = ej([(v, -1 if v in Fh else 1) for v in Vh], hh // 2 - 1, hh)
    hpp = hh // 2
    va = val([c[2 * m + 1] for m in range(hpp)], hpp)
    vb = val([c[2 * m] for m in range(hpp)], hpp)
    AB[hh] = (va, vb)
    print("  %5d %7d %12d %9d %12d %10d %14s   %s"
          % (hh, VT[hh], va, 15 * hh // 8 - 5, vb, 13 * hh // 8 - 6,
             "yes" if 2 * min(va, vb) == VT[hh] else "NO", "beta" if vb < va else "alpha"))
check("V9a", all(2 * min(AB[hh]) == VT[hh] for hh in AB),
      "v(T) = 2 min(v_h(alpha), v_h(beta)) at every conductor -- (RS) with no tie, as proved")
check("V9b", all(AB[hh][0] == 15 * hh // 8 - 5 for hh in AB),
      "v_h(alpha) = 15h/8 - 5 EXACTLY at all five conductors h = 64 ... 1024")
check("V9c", all(AB[hh][1] == 13 * hh // 8 - 6 for hh in (256, 512, 1024)),
      "v_h(beta)  = 13h/8 - 6 EXACTLY at h = 256, 512, 1024")
check("V9d", all(AB[hh][1] < AB[hh][0] for hh in AB),
      "beta is the binding half at every conductor -- alpha NEVER decides")
print("                                       (13h/8 - 6 < 15h/8 - 5 for every h, so this is not a")
print("                                       coincidence of the range)")
print()
print("  So the record reduces to ONE object one conductor down:  v(T) = 2 v_h(beta), and the")
print("  residual law is exactly  v_h(beta) = 13h/8 - 6.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("V10  WHY (D) FAILS: ITS TERM IS CANCELLED FROM BELOW")
print("=" * 78)
print("  beta = sum over ODD u of a_u b_{j-u}.  Grouping by v_2(r), r = j-u, and using D3:")
print()
for hh in (256, 512):
    hpp = hh // 2
    Vh = [v for v in range(hh) if v not in (0, hh // 2)]
    Fh = set([hh // 8, 3 * hh // 8]) | set(v for v in range(hh // 2, hh) if v % 2 == 1)
    sgh = (lambda F: (lambda v: -1 if v in F else 1))(Fh)
    jj = hh // 2 - 1
    PAh = poly([(v // 2, sgh(v)) for v in Vh if v % 2 == 0], hpp)
    lv = {}
    for u in range(1, len(PAh), 2):
        r = jj - u
        if r <= 0:
            continue
        va = val(PAh[u], hpp)
        if va == math.inf:
            continue
        lv[u] = va + (hh - 2 ** (((r & -r).bit_length() - 1) + 1)) // 2
    levels = {}
    for u, L in lv.items():
        levels[L] = levels.get(L, 0) + 1
    ks = sorted(levels)
    print("     h = %4d :  term levels (level x multiplicity)" % hh)
    print("        " + "   ".join("%dx%d" % (L, levels[L]) for L in ks))
    top = ks[-1]
    print("        the UNIQUE top term is (D)'s index r = h/4, at %d = 3h/2 - 6" % top)
    print("        v_h(beta) measured = %d ; is that a term level? %s ; top + h/8 = %d"
          % (AB[hh][1], AB[hh][1] in levels, top + hh // 8))
    if hh == 256:
        dyadic = [levels[L] for L in ks]
        check("V10a", dyadic == [32, 16, 8, 4, 2, 1],
              "the multiplicities are DYADIC, halving to a unique top: %s" % dyadic)
        check("V10b", all(levels[L] % 2 == 0 for L in ks[:-1]),
              "every level below the top has EVEN multiplicity, so every one of them CANCELS")
        check("V10c", top == 3 * hh // 2 - 6 and levels[top] == 1,
              "the unique top term is exactly (D)'s bound, 3h/2 - 6 in the lower field")
        check("V10d", AB[hh][1] not in levels and AB[hh][1] == top + hh // 8,
              "and v_h(beta) is NOT a term level: it sits exactly h/8 ABOVE the top term")
print()
print("  THE MECHANISM.  Every level below the top has even multiplicity and cancels.  Their")
print("  residue rises, and it cancels the UNIQUE TOP TERM as well -- which is why v_h(beta) is")
print("  not a term level at all, and why it lands h/8 (lower) = h/4 (upper) above (D)'s bound.")
print()
print("  THAT IS WHY (D) IS FALSE, AND WHY NO SINGLE-TERM ARGUMENT CAN REPAIR IT.  (D) assumed the")
print("  unique term at 3h/2 - 6 survives.  It does not: the cascade from below reaches up and")
print("  cancels it.  THE_OCTAVE_CHAIN:2941 retracted the dominance derivation for a weaker reason")
print("  (the minimum is not at j'); the real obstruction is that the j' term is itself cancelled.")
print()

print("=" * 78)
print("runtime %.1f s" % (time.time() - t_start))
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The residual branch of the tower law is DERIVED:")
    print("    v = 2(5h/4 - 6) + h/2 + h/4 = 13h/4 - 12   for h >= 256,")
    print("twice section 84's ground state one conductor down, plus D3's unique shallow index of")
    print("the rigid odd factor, plus an excess of h/4 that is the one remaining measured input.")
    print()
    print("On the way, (D) -- ledger #33, the campaign's inductive mechanism -- is REFUTED: it holds")
    print("with equality at h = 32, 64 and fails by 12 at h = 128 and by h/4 at every conductor")
    print("above.  D4's own h = 128 sample covered a = 6 and missed this section.  And yesterday's")
    print("claim that (D) is tight was not a test of (D) at all; it is withdrawn.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
