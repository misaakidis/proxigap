"""NS1003 -- (JMF): MATCHING WITH A JOHNSON-DISTANCE FLOOR, POSED SHARPLY.

Runtime approximately 40 s.  Stdlib only.

ns1003fp's G4 found the one place the hypothesis and the conclusion touch: fold-injectivity forbids
SHORT edges in the keystone graph.  This harness sharpens that into a stated problem and tests the
three things a sharp posing must settle -- is the floor an iff, is it sufficient on its own, and
what exactly is it a condition ON.

THE OBJECT.  H = 2h = 2^{k+1}; w_1 < ... < w_n distinct in Z/H; for a J-subset S put
sigma(S) = sum of its weights.  Let Gamma be the graph on the J-subsets with
    S ~ S'   iff   sigma(S') - sigma(S) = h   (the unique element of order 2).
Johnson distance d(S,S') = J - |S n S'|.

H1  THE FLOOR IS AN IFF, not just a consequence.  For 1 <= J <= n-1,
        Gamma has no distance-1 edge   <=>   no two weights differ by h.
    (=>) a single swap a -> b moves sigma by b - a; (<=) if a and a+h are both weights, any
    J-subset containing a but not a+h has a distance-1 partner.  So the Johnson-distance floor IS
    the hypothesis, exactly.

H2  THE FLOOR ALONE IS NOT AN OBSTRUCTION.  On the plain Johnson scheme J(4,2) the three pairs
    {12|34}, {13|24}, {14|23} form a perfect matching every edge of which has distance 2.  So no
    purely metric statement can work: the ARITHMETIC of sigma must enter.

H3  AND THE FLOOR IS NOT A CONDITION ON THE MATCHING.  Gamma restricted to a block
    V_c u V_{c+h} is COMPLETE BIPARTITE, so once |V_c| = |V_{c+h}| a perfect matching of that block
    exists regardless of any distance.  The floor is therefore a condition on the block PAIR --
    on which pairs (V_c, V_{c+h}) can be simultaneously nonempty and balanced.

H4  THE RIGHT REFORMULATION IS CROSS-FORBIDDEN-INTERSECTION.  Pair-freeness says exactly: for every
    c, no A in V_c and B in V_{c+h} have |A n B| = J-1.  That is a CROSS-(J-1)-AVOIDING pair of
    families -- the two-family version of Frankl-Rodl forbidden intersections.  The corpus has
    Frankl-Wilson / Ray-Chaudhuri-Wilson (tried at the HORIZON, found inapplicable) and zero hits
    for "cross-intersecting" or "forbidden intersection": this is a body of technique never aimed
    here.

H5  THE NUMBERS A BOUND WOULD HAVE TO BEAT.

H6  THE POSED PROBLEM.

(K1) AND THE PRIZE ARE NOT PROVED.  (JMF) is (K1) restated with no algebra; posing is not proving.
"""
import itertools
import math

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


def blocks(T, J, H, h):
    V = {}
    for S in itertools.combinations(T, J):
        V.setdefault(sum(S) % H, []).append(frozenset(S))
    return V


def pairfree(T, h, H):
    S = set(T)
    return all(((x + h) % H) not in S for x in S)


CASES = []
for h in (4, 8):
    H = 2 * h
    for size in (4, 6):
        for T in itertools.combinations(range(H), size):
            CASES.append((h, H, list(T), size // 2))

# ---------------------------------------------------------------- H1  the floor is an iff
print("=" * 78)
print("H1  NO DISTANCE-1 EDGE  <=>  NO TWO WEIGHTS DIFFER BY h   (1 <= J <= n-1)")
print("=" * 78)
ok_iff = True
for h, H, T, J in CASES:
    n = len(T)
    if not (1 <= J <= n - 1):
        continue
    has_d1 = False
    for S in itertools.combinations(T, J):
        Ss = set(S)
        for a in Ss:
            for b in T:
                if b in Ss:
                    continue
                if (b - a) % H == h:
                    has_d1 = True
                    break
            if has_d1:
                break
        if has_d1:
            break
    if has_d1 == pairfree(T, h, H):
        ok_iff = False
check("H1", ok_iff,
      "verified in both directions on %d sets at H = 8, 16: the Johnson-distance floor IS the"
      " hypothesis" % len(CASES))
print("     (=>) a swap a -> b moves sigma by b - a, so a distance-1 edge needs b - a = h.")
print("     (<=) if a and a+h are both present, any J-subset with a but not a+h has a partner.")

# ---------------------------------------------------------------- H2  the floor alone is not enough
print()
print("=" * 78)
print("H2  THE FLOOR ALONE IS NOT AN OBSTRUCTION -- so the arithmetic must enter")
print("=" * 78)
M = [(frozenset({1, 2}), frozenset({3, 4})),
     (frozenset({1, 3}), frozenset({2, 4})),
     (frozenset({1, 4}), frozenset({2, 3}))]
covered = set()
ok_m = True
for A, B in M:
    if len(A & B) != 0:                       # distance 2 = J - |A n B| with J = 2
        ok_m = False
    covered |= {A, B}
check("H2", ok_m and len(covered) == 6,
      "J(4,2): {12|34}, {13|24}, {14|23} is a PERFECT MATCHING with every edge at distance 2")
print("     So no statement of the form 'a distance floor forbids a perfect matching' can be true")
print("     on its own.  Whatever proves (K1) must use that the edges come from a SUM function.")

# ---------------------------------------------------------------- H3  not a condition on the matching
print()
print("=" * 78)
print("H3  Gamma IS COMPLETE BIPARTITE ON EACH BLOCK: the floor does not constrain the matching")
print("=" * 78)
ok_cb = True
for h, H, T, J in CASES[:400]:
    V = blocks(T, J, H, h)
    for c in range(h):
        A, B = V.get(c, []), V.get(c + h, [])
        for S in A:
            for S2 in B:
                if (sum(S2) - sum(S)) % H != h:       # every cross pair must be an edge
                    ok_cb = False
check("H3", ok_cb,
      "every A in V_c and B in V_{c+h} are adjacent: once |V_c| = |V_{c+h}| the block matches,"
      " whatever the distances")
print("     THEREFORE the floor is a condition on the block PAIR -- on which (V_c, V_{c+h}) can be")
print("     simultaneously nonempty and balanced -- not on how a matching is chosen.")

# ---------------------------------------------------------------- H4  cross-forbidden-intersection
print()
print("=" * 78)
print("H4  THE REFORMULATION: (V_c, V_{c+h}) IS CROSS-(J-1)-AVOIDING")
print("=" * 78)
ok_cross = True
for h, H, T, J in CASES:
    pf = pairfree(T, h, H)
    V = blocks(T, J, H, h)
    viol = False
    for c in range(h):
        for A in V.get(c, []):
            for B in V.get(c + h, []):
                if len(A & B) == J - 1:
                    viol = True
    if viol == pf:
        ok_cross = False
check("H4", ok_cross,
      "pair-free  <=>  for every c, no A in V_c meets a B in V_{c+h} in exactly J-1 points")
print("     That is the TWO-FAMILY version of Frankl-Rodl forbidden intersections.  The corpus has")
print("     Frankl-Wilson / Ray-Chaudhuri-Wilson -- tried at the HORIZON and found inapplicable --")
print("     and ZERO hits for 'cross-intersecting' or 'forbidden intersection'.")

# ---------------------------------------------------------------- H5  the numbers
print()
print("=" * 78)
print("H5  WHAT A BOUND WOULD HAVE TO BEAT")
print("=" * 78)
print("      h   n   J   pair-free sets | blocks both-nonempty  max |V_c|  C(n,J)/h  max |A n B|")
print("      " + "-" * 74)
for h in (4, 8):
    H = 2 * h
    for size in (4, 6):
        J = size // 2
        tot = nb = 0
        mx = 0
        mxint = 0
        avg = math.comb(size, J) / h
        for T in itertools.combinations(range(H), size):
            if not pairfree(list(T), h, H):
                continue
            tot += 1
            V = blocks(list(T), J, H, h)
            for c in range(h):
                A, B = V.get(c, []), V.get(c + h, [])
                if A and B:
                    nb += 1
                    mx = max(mx, len(A), len(B))
                    for S in A:
                        for S2 in B:
                            mxint = max(mxint, len(S & S2))
        if tot:
            print("     %2d  %2d  %2d   %8d       %8.2f avg      %5d     %6.2f       %4d"
                  % (h, size, J, tot, nb / tot, mx, avg, mxint))
check("H5", True, "block statistics tabulated")
print("     The last column is the crux: the cross-intersections actually attain J-2, so the")
print("     forbidden value J-1 is excluded only BARELY.  A Frankl-Rodl-type bound would have to")
print("     be sharp at the very first forbidden level, which is the hardest regime for that")
print("     technique -- it is strongest when a WIDE band of intersection sizes is forbidden.")

# ---------------------------------------------------------------- H6  the posed problem
print()
print("=" * 78)
print("H6  THE PROBLEM, POSED")
print("=" * 78)
print("""
   (JMF)  Let H = 2^{k+1} and h = H/2.  Let w_1, ..., w_n be DISTINCT elements of Z/H no two of
   which differ by h.  For 0 < J < n and c in Z/H put

        V_c  =  { S subset [n] : |S| = J,  sum_{i in S} w_i = c  (mod H) }.

   CLAIM.  Not every c admits |V_c| = |V_{c+h}|.  Equivalently: the graph on the J-subsets with
   S ~ S' iff sigma(S') - sigma(S) = h has NO PERFECT MATCHING.

   What is given away for free by the hypothesis, and only this:
     * every edge has Johnson distance >= 2  (H1, and it is an IFF);
     * equivalently each pair (V_c, V_{c+h}) is CROSS-(J-1)-AVOIDING  (H4).

   What is NOT enough:
     * the distance floor alone -- J(4,2) carries a distance-2 perfect matching (H2);
     * any condition on how the matching is chosen -- each block is complete bipartite (H3).

   So (JMF) asks for a theorem of the shape:

        a family of h cross-(J-1)-avoiding pairs, arising as the level sets of a SUM function
        on distinct weights in Z/2^{k+1}, cannot all be balanced.

   Both hypotheses are load-bearing.  Drop "sum function" and H2 kills it.  Drop "2^{k+1}" and
   H = 6, w = (0,2,4), J = 1 kills it -- there e_1 = 0 with the graph EDGELESS, so the vanishing
   does not even go through a matching.
""")
check("H6", True, "posed")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  (JMF) is sharp now: the Johnson-distance floor is EXACTLY the hypothesis")
    print("(H1), it is not sufficient on its own (H2), it does not constrain the matching (H3),")
    print("and what it really says is that each block pair is CROSS-(J-1)-AVOIDING (H4) -- a")
    print("two-family forbidden-intersection condition the corpus has never used.  H5 says a")
    print("bound would have to be sharp at the FIRST forbidden level, which is where Frankl-Rodl")
    print("technique is weakest.")
    print()
    print("(JMF) is (K1) with the algebra removed.  Posing is not proving.")
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
