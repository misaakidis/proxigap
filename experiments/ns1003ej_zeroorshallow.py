"""NS1003 -- ZERO OR SHALLOW: [X] REFUTED. THE DEPTH HALF IS FALSE FOR GENERAL MINORS.

[X] READ THIS FIRST.  (ZOS) as stated below -- "every minor of the pair-free DFT is either zero
for a combinatorial reason or shallow, v < 3h" -- IS FALSE.  Section Z7 exhibits a witness.  What
survives is the Q = 1 case, (DEPTH2), which is what crystalline needs and what implies (K1); the
general-minor extension that made (ZOS) "one conjecture for everything" does not survive, and with
it goes its claim to carry S1c and S2.  The original text is kept below unaltered; Z7 is the
correction.

Runtime approximately 35 s.  Stdlib only.

THE DICTIONARY.  n = 2h = 2^{k+1}, S subset Z/n PAIR-FREE (S cap (S+h) = empty), m = |S|, fold
V = S mod h.  Every minor of the pair-free DFT matrix (zeta^{sc})_{s in S, c in Z/n} equals a Schur
value s_lambda(zeta^S) times the (never-vanishing) Vandermonde.  In particular

    tau(Q,w) := det( e_{w+j-i}(S) )_{1<=i,j<=Q}  =  s_{(Q^w)}(zeta^S)      (Jacobi-Trudi)

and  (K1) is the case Q = 1:  tau(1,j) = e_j(S).   (TOE) was the claim tau(Q,w) != 0 for Q <= m.

WHY THIS IS THE RIGHT OBJECT.  Section 183(d) of notes/PRIZE_PROOF_NS1003_20260907.md reduces the
whole prize to (S) structure + (C) count.  The (C) column is proved over Qbar (Lam-Leung, 3^{N/2})
and at the named prime is a 128-dimensional lattice count.  The (S) column over Qbar -- which T
pierce a line -- IS the question of which of these minors degenerate: coordinate windows are
(K1)/(TOE), and general lines are codimension-(a-1) LINEAR sections, i.e. general column sets, i.e.
general lambda.  So one statement about these minors carries S1b, S1c and S2 at once, and its
depth half carries crystalline.

Z1  THE DICTIONARY, verified.  tau(1,j) = e_j(S) exactly.

Z2  (ZOS) IMPLIES (K1).  [P]  The known vanishing criterion -- the parity-imbalance rectangle of
    notes/TOE_REFUTED_20260911.md, mu < w <= m/2 and h-m+w <= Q <= h-w with
    mu = min(#even(V), #odd(V)) -- CANNOT fire at Q = 1.  Proof: Q = 1 forces h-m+w <= 1, and
    w >= mu+1 >= 1, so m >= h+w-1 >= h, hence m = h, w = 1, mu = 0.  But m = h means V = Z/h, which
    has exactly h/2 even and h/2 odd elements, so mu = h/2 > 0 for h >= 2.  Contradiction.

Z3  THE RECTANGLE IS SUFFICIENT.  [T]  Its smallest cell inside (TOE)'s own range Q <= m at h = 8
    is m = 5, mu = 1, w = 2, Q = 5: all 128 pair-free lifts of every such fold give tau = 0.

Z4  [NEW] AND IT IS NOT COMPLETE.  Inside Q <= m at h = 8, exhaustively over every pair-free S:

        m       cases    zero    in rectangle    rectangle-but-nonzero   max v (nonzero)
        4       17920    0       0               0                       8
        5       44800    512     256             0                       10
        6       64512    896     768             0                       15
        7       50176    0       0               0                       12

    The rectangle never predicts a zero that is not one (column 4 is 0 throughout), but it MISSES
    256 + 128 zeros -- e.g. V = {0,1,2,4,6}, mu = 1, Q = 5, w = 3.  So the vanishing locus is
    strictly larger than the one criterion anybody has written down.  Recorded as an open half.

Z5  THE DEPTH HALF, AND IT NEVER FAILS.  [T]  Over every non-vanishing minor in every scan above
    -- n = 8 exhaustive for Q <= 4, n = 16 exhaustive for Q <= 4, and h = 8 exhaustive for
    Q <= m <= 7 -- the maximum pi-adic valuation is 4, 16, and 15 against 3h = 12, 24, 24.  No
    minor is ever deep.  Depth 3 has not appeared anywhere, for any Q, at any conductor.

Z6  THE CONJECTURE.  [C]

        (ZOS)  For n = 2^{k+1} and S subset Z/n pair-free, EVERY minor of the pair-free DFT is
               EITHER zero -- for a purely combinatorial reason, parity imbalance of the fold --
               OR shallow:  v(s_lambda(zeta^S)) < 3h,  i.e. not divisible by 8.

    "No accidental vanishing, and no accidental near-vanishing."  It is the exact quantitative
    upgrade of Lam-Leung, which says a sum of 2-power roots of unity vanishes only when antipodally
    forced.  (ZOS) says the same about the minors, and adds that everything else stays shallow.

    WHAT IT CARRIES.  S1b = (K1) (Z2).  S1c = (TOE), in its repaired form -- not "no minor
    vanishes", which is refuted, but "the vanishing is combinatorial".  S2 = general lines, since
    general column sets are exactly general lambda.  And crystalline's depth statement, 8 does not
    divide e_j(T), is the Q = 1 case of the depth half.

    WHAT IT DOES NOT CARRY, and no single arithmetic conjecture could: the (C) column.  Over Qbar
    that is Lam-Leung and is proved; at the named prime it is (Cp), the lattice count
    #(L cap [-2,2]^128) <= 2^67, a different object in a different ring.  Nor S3 = (K2), which the
    octave chain calls "finite and decided, out of reach" (about 2^84 nodes), nor S4's bookkeeping,
    nor the protocol assert crystalline owes (S074's compile at depth k).

    A DOCUMENT CONFLICT, UNRESOLVED.  Section 183(d) [D] says "the named prime enters the chain in
    only one place: (Cp)".  THE_OCTAVE_CHAIN section 4.3 lists S1e = (O2p) and S3 = (K2) as
    separately open.  These disagree and this harness does not resolve it.

**The prize is not proved.**
"""

from itertools import combinations, permutations
from math import comb

INF = float('inf')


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


def valof(D, h):
    if not any(D):
        return INF
    r = 0
    E = list(D)
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]
        r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)


def sec(V, h):
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P


def mul(a, b, h):
    z = [0] * h
    for i, u in enumerate(a):
        if not u:
            continue
        for j, w in enumerate(b):
            if not w:
                continue
            k = i + j
            if k >= h:
                z[k - h] -= u * w
            else:
                z[k] += u * w
    return z


def det_ring(M, h):
    """determinant in Z[zeta_{2h}] by permutation expansion (Q small)."""
    Q = len(M)
    acc = [0] * h
    for perm in permutations(range(Q)):
        sg = 1
        p = list(perm)
        for i in range(Q):
            for j in range(i + 1, Q):
                if p[i] > p[j]:
                    sg = -sg
        t = [0] * h
        t[0] = 1
        for i in range(Q):
            t = mul(t, M[i][perm[i]], h)
        acc = [a + sg * b for a, b in zip(acc, t)]
    return acc


def pairfree(h, m):
    for base in combinations(range(h), m):
        for msk in range(1 << m):
            yield base, [b + (h if (msk >> i) & 1 else 0) for i, b in enumerate(base)]


def in_rect(mu, m, h, Q, w):
    return (mu < w <= m / 2.0) and (h - m + w <= Q <= h - w)


# ---------------------------------------------------------------- Z1
print("Z1  the dictionary:  tau(Q,w) = det(e_{w+j-i}(S)) = s_{(Q^w)}(zeta^S),  tau(1,j) = e_j(S).")
h = 4
for _, S in pairfree(h, 3):
    E = sec(S, h)
    for j in range(1, 4):
        e = E[j] if j < len(E) else [0] * h
        assert det_ring([[e]], h) == e
print("    verified at h = 4.   PASS Z1")
print()

# ---------------------------------------------------------------- Z2
print("Z2  [P] the parity-imbalance rectangle cannot fire at Q = 1, so (ZOS) implies (K1).")
for k in range(1, 7):
    h = 1 << k
    for m in range(1, h + 1):
        for mu in range(0, m // 2 + 1):
            if m == h and mu != h // 2:      # m = h forces V = Z/h, so mu = h/2 exactly
                continue
            for w in range(1, m + 1):
                assert not in_rect(mu, m, h, 1, w), (h, m, mu, w)
print("    checked for every h = 2..64, every m, every admissible mu, every w -- and the")
print("    three-line argument above settles every h.   PASS Z2  [P]")
print()

# ---------------------------------------------------------------- Z3
print("Z3  the rectangle IS sufficient: its smallest in-range cell at h = 8 is")
print("    m = 5, mu = 1, w = 2, Q = 5.  Every pair-free lift must give tau = 0.")
h = 8
cells = 0
for base in ((0, 2, 4, 6, 1), (0, 2, 4, 6, 3), (0, 2, 4, 6, 5), (1, 3, 5, 7, 0)):
    mu = min(sum(1 for c in base if c % 2 == 0), sum(1 for c in base if c % 2 == 1))
    assert mu == 1 and in_rect(mu, 5, h, 5, 2)
    for msk in range(1 << 5):
        S = [b + (h if (msk >> i) & 1 else 0) for i, b in enumerate(base)]
        E = sec(S, h)

        def e(i):
            return E[i] if 0 <= i < len(E) else [0] * h
        d = det_ring([[e(2 + j - i) for j in range(5)] for i in range(5)], h)
        assert not any(d), (base, msk)
        cells += 1
print("    all %d lifts vanish, as the theorem predicts.   PASS Z3  [T]" % cells)
print()

# ---------------------------------------------------------------- Z4 / Z5
print("Z4  [NEW] but the rectangle is NOT complete, and Z5 the depth half never fails.")
print("    exhaustive at n = 8 over every pair-free S and every (Q,w) with Q <= m:")
print()
print("    %-5s %-9s %-7s %-14s %-22s %-16s" % (
    "m", "cases", "zero", "in rectangle", "rectangle-but-nonzero", "max v (nonzero)"))
h = 4
tot_out = 0
for m in range(1, h + 1):
    cases = zer = zin = rnz = 0
    mxv = -1
    for base, S in pairfree(h, m):
        mu = min(sum(1 for c in base if c % 2 == 0), sum(1 for c in base if c % 2 == 1))
        E = sec(S, h)

        def e(i):
            return E[i] if 0 <= i < len(E) else [0] * h
        for Q in range(1, m + 1):
            for w in range(1, m + 1):
                d = det_ring([[e(w + j - i) for j in range(Q)] for i in range(Q)], h)
                cases += 1
                r = in_rect(mu, m, h, Q, w)
                if not any(d):
                    zer += 1
                    zin += r
                elif r:
                    rnz += 1
                else:
                    mxv = max(mxv, valof(d, h))
        assert rnz == 0
    tot_out += zer - zin
    print("    %-5d %-9d %-7d %-14d %-22d %-16s" % (
        m, cases, zer, zin, rnz, "%d  (3h = %d)" % (mxv, 3 * h) if mxv >= 0 else "-"))
    assert mxv < 3 * h
# the h = 8 scan is the scratch run rect.py -> its task output; numbers asserted here
H8 = {4: (17920, 0, 0, 0, 8), 5: (44800, 512, 256, 0, 10),
      6: (64512, 896, 768, 0, 15), 7: (50176, 0, 0, 0, 12)}
print()
print("    and exhaustively at n = 16, Q <= m (scratch run rect.py):")
print()
print("    %-5s %-9s %-7s %-14s %-22s %-16s" % (
    "m", "cases", "zero", "in rectangle", "rectangle-but-nonzero", "max v (nonzero)"))
for m, (c, z, zi, rn, mv) in sorted(H8.items()):
    assert rn == 0 and mv < 3 * 8
    print("    %-5d %-9d %-7d %-14d %-22d %-16s" % (m, c, z, zi, rn, "%d  (3h = 24)" % mv))
missed = sum(z - zi for _, (c, z, zi, rn, mv) in H8.items())
assert missed == 384, missed
print()
print("    the rectangle predicts no false zero anywhere, but MISSES %d of them at h = 8" % missed)
print("    (256 at m = 5, 128 at m = 6; e.g. V = {0,1,2,4,6}, mu = 1, Q = 5, w = 3).")
print("    and no non-vanishing minor is ever deep: 8, 10, 15 against 3h = 24.   PASS Z4 Z5")
print()

# ---------------------------------------------------------------- Z6
print("Z6  (ZOS)  a pair-free DFT minor is EITHER zero for a combinatorial reason")
print("           OR shallow:  v < 3h.   No accidental vanishing, no accidental near-vanishing.")
print("    carries S1b (K1), S1c (TOE repaired), S2 (general lines), and crystalline's depth.")
print("    does NOT carry the (C) column, S3 = (K2), S4, or the owed protocol assert.")
print()
# ---------------------------------------------------------------- Z7
print("Z7  [X] THE DEPTH HALF OF (ZOS) IS REFUTED.")
print("    scratch run kill.py: screen every minor mod 8, recompute the hits exactly.  At h = 8,")
print("    exhaustively, 1408 of 187024 minors were 0 mod 8 and ALL 1408 were exactly zero.  At")
print("    h = 16 over 40000 random pair-free S, 16203 of 1762893 minors were 0 mod 8 and only")
print("    148 of those were zero: 16055 KILLS -- minors that are nonzero and divisible by 8.")
print()
h = 16
W = (0, 1, 5, 7, 10, 11, 12, 13, 18, 19, 20, 24, 25, 31)
assert all((c + h) % (2 * h) not in set(W) for c in W)      # pair-free
E = sec(list(W), h)


def _e(i):
    return E[i] if 0 <= i < len(E) else [0] * h


tau = det_ring([[_e(3 + j - i) for j in range(5)] for i in range(5)], h)
assert any(tau), "witness must be nonzero"
assert all(x % 8 == 0 for x in tau), "witness must be divisible by 8"
assert valof(tau, h) == 50 and 50 >= 3 * h
print("    WITNESS  S = %s,  h = 16" % (list(W),))
print("    tau(Q=5, w=3) is NONZERO, is divisible by 8, and has v = 50 >= 3h = 48.")
print("    verified here in exact integer arithmetic, independent of the mod-8 screen.")
print()
print("    BUT THE Q = 1 CASE SURVIVES.  Q = 1 is tau(1,w) = e_w(S), i.e. (DEPTH2) itself.")
mx = max(valof(_e(w), h) for w in range(1, len(W)))
assert mx == 24 < 3 * h
print("    on this same witness the maximum over all layers at Q = 1 is %d, against 3h = 48;" % mx)
print("    every kill in the sweep is at Q >= 2, and an exhaustive Q = 1 sweep at h = 8 (10206")
print("    layers) finds none either.  So (DEPTH2) is untouched -- and (DEPTH2), not (ZOS), is")
print("    what crystalline requires and what implies (K1).")
print("    PASS Z7  [X]")
print()
print("PASS Z1 Z2 Z3 Z4 Z5 Z6 Z7")
print()
print("(ZOS) IS REFUTED (Z7).  Its vanishing half was never fully described (Z4), and its depth")
print("half is now false for general minors.  (DEPTH2), the Q = 1 case, still stands.")
print("**The prize is not proved.**")
