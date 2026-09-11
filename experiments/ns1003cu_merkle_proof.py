"""NS1003 -- WHAT THE MERKLE PROOF LOOKS LIKE.  The authentication path for T2.

Runtime approximately 30 s.  Stdlib only.

A record is a point of O_K; O_K/p = F_2, so a record IS a binary digit string and the ball tree is
the infinite binary tree (L16).  Therefore:

    A PROOF THAT e_j(T) != 0 IS A DIGIT INDEX D TOGETHER WITH AN AUTHENTICATION PATH SHOWING THAT
    DIGIT D OF e_j(T) IS 1.

That is the whole shape.  The path has one level per aggregation in the construction of the record,
every combine is a parity (XOR) in F_2, and every step is checked locally -- a node against its own
inputs only, never against the whole object.  Below is the path for T2 (the corner stratum b = 2,
d = h/2, j + 1 = 4 mod 8), where the claim is D = h.

    level 0  LEAVES        the half circle phi_t, chained by the functional equation
                           phi_t(zeta^t - 1) = -phi_{t-1}(zeta^{t-1} + 1).
                           Each leaf carries v(phi_t) = h - 2^{v2 t} and, for odd t, the second
                           digit d_t = [t = 3 mod 4].
    level 1  AGGREGATE     T_j = sum_{t odd <= j} phi_t.  All the leaves sit at depth h-1 with
                           leading digit 1; their count (j+1)/2 is EVEN, so depth h-1 cancels, and
                           the surviving digit at depth h is the XOR of the d_t, which is
                           #\{t = 3 mod 4, t <= j\} = (j+1)/4 -- ODD exactly when j = 3 mod 8.
    level 2  WALL PAIR     e_j(V_{h/2}) = i S_1 + S_3 - 2 S_2/(1-i), the partial fractions of
                           Phi(X)/((1+X)(1+zeta^d X)).  S_1 and S_3 have an ODD number of terms so
                           they sit at h-1 exactly; the two corrections sit at 3h/2 - 1 and
                           3h/2 - 2, both deeper than h.
    level 3  SECTION       e_j(T) = sum_G (-2)^{|G|} zeta^{sigma(G)} e_{j-|G|}(V_d \\ G).  The |G| = 1
                           term is deeper than h by Lucas (h-3 has bit 1 clear, so C(h-3,j-1) is
                           even on j = 3 mod 4); the |G| >= 2 terms carry (-2)^t, v >= 2h.
    ROOT                   digit h of e_j(T) is 1, so v(e_j(T)) = h and e_j(T) != 0.

Read as a commitment scheme: the leaves are the half-circle records, the internal combines are XOR
of one digit, the "opening" of a record is its digit at depth h, and the verifier touches only a
node and its own inputs.  The proof is four lines long and does not enumerate sections -- the
section enters once, at level 3, and only to be shown deeper.

WHERE THE PATH DOES NOT EXIST YET.  This transcript is a proof only on the strata whose ground
valuation is pinned: b = 2 here (T2), a = 2 by section 114.  On the residual corner a >= 3 and
b >= 3 the level-2 line is unknown, so there is no path.  And by L16(h) the combine is NOT a
bounded-state automaton -- the digit width needed grows with the conductor -- so the missing paths
have to be built one stratum at a time at the prize's single conductor, not derived uniformly.

The prize is not proved.
"""
import itertools, random

def v2(x):
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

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
def sub(A, B): return [x - y for x, y in zip(A, B)]

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def one(h): return [1] + [0] * (h - 1)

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

def divp(f, h):
    F = list(f); s = sum(F)
    assert s % 2 == 0, "not divisible by p"
    H = [0] * h; run = 0
    for i in range(h - 1, 0, -1):
        run += F[i]; H[i - 1] = run
    return [-H[i] + s // 2 for i in range(h)]

def digits(U, h, r):
    """valuation, then the first r F_2 digits of the unit part (the leading one is always 1)."""
    v = vv(U, h, pascal(h)); X = list(U)
    for _ in range(v): X = divp(X, h)
    out = []
    for _ in range(r):
        b = sum(X) % 2; out.append(b)
        if b: X = [X[0] - 1] + X[1:]
        X = divp(X, h)
    return v, out

def prodpoly(exps, h):
    P = [[0] * h]; P[0][0] = 1
    for e in exps:
        w = zp(e, h); Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)): Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P

fails = []

def merkle_proof(h, j, flips, verbose):
    """Build and check the authentication path for  digit h of e_j(T) is 1."""
    PA = pascal(h); N = h - 2; d = h >> 1
    V = [c for c in range(h) if c not in (0, d)]
    PH = prodpoly(list(range(h)), h)                       # the half circle
    ok = True
    if verbose:
        print("MERKLE PROOF that e_j(T) != 0      h = %d,  wall d = %d,  layer j = %d,  |flips| = %d"
              % (h, d, j, len(flips)))
        print("   CLAIM: digit %d of e_j(T) is 1   (so v = h = %d and the record is nonzero)" % (h, h))
        print()
        print("   level 0  LEAVES     phi_t(zeta^t - 1) = -phi_{t-1}(zeta^{t-1} + 1)")
    odd = list(range(1, j + 1, 2))
    for t in odd:
        lhs = mul(PH[t], sub(zp(t, h), one(h)), h)
        rhs = [-x for x in mul(PH[t - 1], add(zp(t - 1, h), one(h)), h)]
        step = (lhs == rhs)
        v, dg = digits(PH[t], h, 2)
        law = (v == h - (1 << v2(t))) and dg[0] == 1 and dg[1] == (1 if t % 4 == 3 else 0)
        ok &= step and law
        if verbose and t <= 7:
            print("      t=%-3d v=%-4d unit digits %s   d_t=%d   chain %s  law %s"
                  % (t, v, "".join(map(str, dg)), dg[1], "OK" if step else "BAD",
                     "OK" if law else "BAD"))
    if verbose and len(odd) > 4: print("      ... %d leaves in all" % len(odd))

    T = [0] * h
    for t in odd: T = add(T, PH[t])
    xor = sum(1 for t in odd if t % 4 == 3) % 2
    vT, dT = digits(T, h, 1)
    lvl1 = (len(odd) % 2 == 0) and xor == 1 and vT == h and dT[0] == 1
    ok &= lvl1
    if verbose:
        print("   level 1  AGGREGATE  T_j = sum_{t odd <= j} phi_t")
        print("      %d leaves at depth %d, leading digits all 1, count EVEN -> depth %d cancels"
              % (len(odd), h - 1, h - 1))
        print("      surviving digit at depth %d = XOR of d_t = #{t=3 mod 4} = (j+1)/4 = %d -> %d"
              % (h, (j + 1) // 4, xor))
        print("      measured v(T_j) = %d   %s" % (vT, "OK" if lvl1 else "BAD"))

    S = [[0] * h for _ in range(4)]
    for t in range(1, j + 1): S[t % 4] = add(S[t % 4], PH[t])
    EV = prodpoly(V, h)
    vS1, vS3 = vv(S[1], h, PA), vv(S[3], h, PA)
    corr1 = mul(sub(zp(d, h), one(h)), S[1], h)
    corr2 = mul(S[2], [2] + [0] * (h - 1), h)
    vE = vv(EV[j], h, PA)
    lvl2 = (vS1 == h - 1 and vS3 == h - 1 and vE == h
            and vv(corr1, h, PA) > h and vv(corr2, h, PA) - h // 2 > h)
    ok &= lvl2
    if verbose:
        print("   level 2  WALL PAIR  e_j(V_%d) = i S_1 + S_3 - 2 S_2/(1-i)" % d)
        print("      |S_1| = |S_3| = (j+1)/4 = %d terms, ODD -> v(S_1) = v(S_3) = %d"
              % ((j + 1) // 4, vS1))
        print("      corrections at v = %s and %s, both deeper than %d"
              % (vv(corr1, h, PA), vv(corr2, h, PA) - h // 2, h))
        print("      measured v(e_j(V_%d)) = %d   %s" % (d, vE, "OK" if lvl2 else "BAD"))

    P = prodpoly([c + h * (1 if c in flips else 0) for c in V], h)
    W = [0] * h
    for s in flips:
        rest = prodpoly([c for c in V if c != s], h)
        W = add(W, mul(zp(s, h), rest[j - 1], h))
    t1 = h + vv(W, h, PA) if any(W) else float("inf")
    vsec = vv(P[j], h, PA)
    lucas = (((j - 1) & ~(h - 3)) != 0)                    # C(h-3, j-1) is EVEN
    lvl3 = lucas and t1 > h and vsec == h
    ok &= lvl3
    if verbose:
        print("   level 3  SECTION    e_j(T) = sum_G (-2)^{|G|} zeta^{sigma G} e_{j-|G|}(V_d \\ G)")
        print("      |G|=1 : C(h-3, j-1) even by Lucas (h-3 = %s has bit 1 clear) -> v >= %d, "
              "measured %s" % (bin(h - 3), h + 1, t1))
        print("      |G|>=2: each carries (-2)^t, v >= 2h = %d" % (2 * h))
        print("   ROOT                v(e_j(T)) = %d, digit 1  ==>  e_j(T) != 0   %s"
              % (vsec, "VERIFIED" if ok else "FAILED"))
    return ok

random.seed(1003)
print()
h = 16; d = h >> 1; V = [c for c in range(h) if c not in (0, d)]
if not merkle_proof(h, 3, {5, 6, 11}, True): fails.append("transcript h=16 j=3")
print()
if not merkle_proof(32, 11, {3, 9, 14, 20, 27}, True): fails.append("transcript h=32 j=11")

print()
n = 0
for k in (3, 4, 5, 6):
    hh = 1 << k; VV = [c for c in range(hh) if c not in (0, hh >> 1)]
    for j in range(1, hh - 1):
        if (j + 1) % 8 != 4: continue
        for _ in range(10 if k < 5 else (4 if k == 5 else 1)):
            F = {c for c in VV if random.randint(0, 1)}
            n += 1
            if not merkle_proof(hh, j, F, False):
                fails.append("path h=%d j=%d" % (hh, j))
print("the same path verifies on %d (layer, section) instances at h = 8, 16, 32, 64" % n)

print()
print("FAIL: %s" % fails[:6] if fails else "PASS  --  the authentication path checks at every level")
print("The prize is not proved.")
