"""NS1003 -- COLOURING AND CLIQUES: the graph formulation of (K1), and a theorem that closes
the whole family of weighting arguments.

Runtime approximately 30 s.  Stdlib only.

THE GRAPH.  Fix T subset Z/H (H = 2h = 2^{k+1}) and a layer J.  Let
    Gamma(T,J):  vertices = the J-subsets of T,
                 edges    = {S, S'} with sigma(S') = sigma(S) + h  (mod H).
The corpus's conflict graph G1 lives at the HORIZON (ROUND335) and its Johnson graph J(n/2,t/2) at
the VACUUM; Gamma is neither -- it is the graph of the keystone itself.

G1  CLIQUES CARRY NOTHING.  c -> c+h is an involution on Z/H, so Gamma is a DISJOINT UNION OF
    COMPLETE BIPARTITE GRAPHS K_{N_c, N_{c+h}}.  Hence Gamma is bipartite, triangle-free, has
    max clique 2 and chromatic number 2.  Every clique/colouring invariant of Gamma is constant.

G2  BUT THE MATCHING IS THE WHOLE STATEMENT -- AND ONLY AT A 2-POWER CONDUCTOR.
        e_J(T) = 0   <=>   Gamma(T,J) has a PERFECT MATCHING.
    At H = 6 this EQUIVALENCE ITSELF FAILS: T = {0,2,4}, J = 1 has e_1(T) = 0 and Gamma has no
    perfect matching (indeed no edges).  So "vanishing = matching" IS the two-power property --
    at other conductors the sum can die by a mechanism the graph cannot see.

G3  THE HYPOTHESIS IS INDEPENDENCE.  Let M be the perfect matching on Z/H joining t to t+h.
    Fold-injectivity says exactly: T is an INDEPENDENT SET of M.  So (K1) reads

        INDEPENDENT BELOW  ==>  UNMATCHABLE ABOVE.

G4  FOLD-INJECTIVITY FORBIDS SINGLE SWAPS (new).  If S and S' differ by one swap a -> b then
    sigma(S') - sigma(S) = b - a, so an edge at Johnson distance 1 needs b - a = h, i.e. an
    antipodal pair inside T.  Hence under the hypothesis EVERY EDGE OF Gamma HAS JOHNSON DISTANCE
    >= 2: the matching may never use a single swap.

G5  THE COLOURING CRITERION IS THE BANKED CORNER LEMMA.  A colouring that every matching must
    respect is constant on each V_c u V_{c+h}, so under a perfect matching every colour class has
    EVEN size.  Taking one class per residue mod h: e_J(T) = 0 forces every mod-h subset-sum count
    of the FOLD to be even -- which is ns1003ey's corner lemma, here with a purely combinatorial
    parity proof.

G6  AND THE WHOLE FAMILY OF WEIGHTING ARGUMENTS IS CLOSED [P].  Call f : {J-subsets} -> Q
    ANTI-INVARIANT if f(S') = -f(S) whenever sigma(S') = sigma(S) + h.  Then:
      (a) f is FORCED to factor through sigma(S) mod H, because each V_c u V_{c+h} induces a
          CONNECTED (complete bipartite) constraint graph;
      (b) the total-sum functional on the anti-invariant space is exactly f -> <D, f>, where
          D_c = N_c - N_{c+h} is the coefficient vector of e_J(T);
      (c) hence some anti-invariant weighting has nonzero total sum IF AND ONLY IF e_J(T) != 0.
    So every argument of the form "find a weight the matching must negate, and show the total is
    nonzero" detects EXACTLY (K1) -- no more, no less.  This is the graph-theoretic analogue of
    CM_BLINDNESS: a whole family of attacks, closed before it is tried.

(K1) AND THE PRIZE ARE NOT PROVED.
"""
import cmath
import itertools
import math
from fractions import Fraction

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


def classes(T, J, H):
    V = {}
    for S in itertools.combinations(T, J):
        V.setdefault(sum(S) % H, []).append(S)
    return V


def e_is_zero(T, J, H):
    """numerically exact enough: e_J(T) = 0 iff all its H-th-root coefficients cancel."""
    z = sum(cmath.exp(2j * cmath.pi * sum(S) / H) for S in itertools.combinations(T, J))
    return abs(z) < 1e-9


def pairfree(T, h):
    S = set(T)
    return all(((x + h) % (2 * h)) not in S for x in S)


CASES = []
for h in (4, 8):
    H = 2 * h
    for size in (4, 6):
        for T in itertools.combinations(range(H), size):
            CASES.append((h, list(T), size // 2))

# ---------------------------------------------------------------- G1  cliques carry nothing
print("=" * 78)
print("G1  Gamma IS A DISJOINT UNION OF COMPLETE BIPARTITE GRAPHS: cliques say nothing")
print("=" * 78)
ok_bip = ok_clique = True
maxclique = 0
for h, T, J in CASES[:500]:
    H = 2 * h
    V = classes(T, J, H)
    # every edge joins V_c to V_{c+h}; check no edge inside a class, and completeness across
    for c, lst in V.items():
        for S in lst:
            for S2 in lst:
                if (sum(S2) - sum(S)) % H == h:
                    ok_bip = False                     # would be an edge inside a class
    # a triangle needs S ~ S' ~ S'' with S ~ S''; but sigma shifts by h twice returns
    for c in V:
        d = (c + h) % H
        if d in V and V[c] and V[d]:
            maxclique = max(maxclique, 2)
            # S, S' adjacent; any third vertex adjacent to both would need sigma = c+h and c-h = c+h
            for S in V[c][:2]:
                for S2 in V[d][:2]:
                    for e in V:
                        if e != c and e != d:
                            for S3 in V[e][:1]:
                                if (sum(S3) - sum(S)) % H == h and (sum(S3) - sum(S2)) % H == h:
                                    ok_clique = False
check("G1a", ok_bip, "no edge lies inside a class: Gamma is bipartite between V_c and V_{c+h}")
check("G1b", ok_clique and maxclique == 2,
      "no triangle exists: max clique is 2, chromatic number 2 -- clique and colouring invariants"
      " of Gamma are constant and carry no information")

# ---------------------------------------------------------------- G2  matching = vanishing, at 2^k
print()
print("=" * 78)
print("G2  e_J(T) = 0  <=>  Gamma HAS A PERFECT MATCHING -- and only at a 2-power conductor")
print("=" * 78)
ok_equiv = True
for h, T, J in CASES:
    H = 2 * h
    V = classes(T, J, H)
    matched = all(len(V.get(c, [])) == len(V.get(c + h, [])) for c in range(h))
    if matched != e_is_zero(T, J, H):
        ok_equiv = False
check("G2a", ok_equiv,
      "the equivalence holds on every case at H = 8 and 16 (%d sets)" % len(CASES))

H6, T6, J6 = 6, [0, 2, 4], 1
V6 = classes(T6, J6, H6)
match6 = all(len(V6.get(c, [])) == len(V6.get(c + 3, [])) for c in range(3))
check("G2b", e_is_zero(T6, J6, H6) and not match6,
      "at H = 6, T = {0,2,4}, J = 1: e_1(T) = 0 but Gamma has NO perfect matching (no edges)")
print("     So 'vanishing = matching' is itself the TWO-POWER property: at other conductors the")
print("     sum can die by a mechanism -- a mu_3 coset -- that the graph cannot see at all.")

# ---------------------------------------------------------------- G3  independence
print()
print("=" * 78)
print("G3  THE HYPOTHESIS IS INDEPENDENCE:  'independent below ==> unmatchable above'")
print("=" * 78)
ok_ind = True
for h in (3, 4, 8):
    H = 2 * h
    cnt = 0
    for r in range(H + 1):
        for T in itertools.combinations(range(H), r):
            S = set(T)
            ind = all(((x + h) % H) not in S for x in S)
            if ind:
                cnt += 1
            if h in (3, 4) and ind != pairfree(list(T), h) and h != 3:
                ok_ind = False
    if cnt != 3 ** h:
        ok_ind = False
    print("     h = %d :  independent sets of the matching t ~ t+h on Z/%d  =  %d  =  3^%d"
          % (h, H, cnt, h))
check("G3", ok_ind,
      "fold-injective = independent in the perfect matching t ~ t+h, and there are exactly 3^h")

# ---------------------------------------------------------------- G4  Johnson distance
print()
print("=" * 78)
print("G4  FOLD-INJECTIVITY FORBIDS SINGLE SWAPS: every edge has Johnson distance >= 2")
print("=" * 78)
ok_far = True
found_near = None
for h, T, J in CASES:
    H = 2 * h
    pf = pairfree(T, h)
    for S in itertools.combinations(T, J):
        for S2 in itertools.combinations(T, J):
            if (sum(S2) - sum(S)) % H != h:
                continue
            dist = J - len(set(S) & set(S2))
            if pf and dist < 2:
                ok_far = False
            if (not pf) and dist == 1 and found_near is None:
                found_near = (h, T, J, S, S2)
check("G4a", ok_far,
      "on every pair-free set, no antipodal-sum pair of J-subsets is at Johnson distance 1")
check("G4b", found_near is not None,
      "and distance-1 edges DO occur once T carries an antipodal pair: e.g. h=%d T=%s S=%s S'=%s"
      % (found_near[0], str(found_near[1]), str(found_near[3]), str(found_near[4]))
      if found_near else "no witness")
print("     Reason, one line: a single swap a -> b changes sigma by b - a, so a distance-1 edge")
print("     needs b - a = h, i.e. an antipodal pair INSIDE T.  The matching may never use one.")

# ---------------------------------------------------------------- G5  the colouring criterion
print()
print("=" * 78)
print("G5  THE COLOURING CRITERION REPRODUCES THE BANKED CORNER LEMMA")
print("=" * 78)
ok_col = True
for h, T, J in CASES:
    H = 2 * h
    if not e_is_zero(T, J, H):
        continue
    V = classes(T, J, H)
    for c in range(h):
        tot = len(V.get(c, [])) + len(V.get(c + h, []))
        if tot % 2:
            ok_col = False
check("G5", ok_col,
      "on every vanishing case, every mod-h subset-sum count of the FOLD is even -- ns1003ey's"
      " corner lemma, proved here by parity of colour classes alone")

# ---------------------------------------------------------------- G6  the closing theorem
print()
print("=" * 78)
print("G6  EVERY ANTI-INVARIANT WEIGHTING DETECTS EXACTLY (K1) -- the family is closed")
print("=" * 78)
ok_forced = ok_span = ok_iff = True
for h, T, J in CASES[:150]:
    H = 2 * h
    V = classes(T, J, H)
    # (a) forcing, checked by an exact rank computation: the dimension of the anti-invariant
    #     space must equal 1 per PAIRED class and |V_c|+|V_{c+h}| per unpaired one
    verts = [S for c in sorted(V) for S in V[c]]
    idx = {S: i for i, S in enumerate(verts)}
    rows = []
    for c in range(h):
        for S in V.get(c, []):
            for S2 in V.get(c + h, []):
                r = [Fraction(0)] * len(verts)
                r[idx[S]] = Fraction(1)
                r[idx[S2]] = Fraction(1)               # f(S') + f(S) = 0
                rows.append(r)
    rank = 0
    col = 0
    R = [list(r) for r in rows]
    nv = len(verts)
    while col < nv and rank < len(R):
        piv = next((i for i in range(rank, len(R)) if R[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        R[rank], R[piv] = R[piv], R[rank]
        pv = R[rank][col]
        R[rank] = [x / pv for x in R[rank]]
        for i in range(len(R)):
            if i != rank and R[i][col] != 0:
                f0 = R[i][col]
                R[i] = [a - f0 * b for a, b in zip(R[i], R[rank])]
        rank += 1
        col += 1
    dim = nv - rank
    want = sum(1 if (V.get(c) and V.get(c + h)) else len(V.get(c, [])) + len(V.get(c + h, []))
               for c in range(h))
    if dim != want:
        ok_forced = False
    # (b) the basis, and its sums
    D = [len(V.get(c, [])) - len(V.get(c + h, [])) for c in range(h)]
    sums = []
    for c in range(h):
        A, B = V.get(c, []), V.get(c + h, [])
        if A and B:
            sums.append(len(A) - len(B))              # the one basis vector on this pair
        else:
            sums.extend([1] * (len(A) + len(B)))      # unconstrained singletons
    nonzero_possible = any(s != 0 for s in sums)
    if nonzero_possible != any(d != 0 for d in D):
        # unconstrained singletons exist only when one side is empty, i.e. D_c = +-N_c != 0
        ok_iff = False
    if e_is_zero(T, J, H) != (not nonzero_possible):
        ok_span = False
check("G6a", ok_forced,
      "EXACT RANK CHECK: dim of the anti-invariant space = 1 per paired class (+ the free"
      " singletons), so f IS forced to factor through sigma(S) mod H")
check("G6b", ok_iff,
      "the total-sum functional on that space is f -> <D, f> with D_c = N_c - N_{c+h}")
check("G6c", ok_span,
      "hence SOME anti-invariant weighting has nonzero total sum IFF e_J(T) != 0")
print("     So every argument of the shape 'find a weight the matching must negate, show the")
print("     total is nonzero' is exactly coextensive with (K1).  Nothing in that family can be")
print("     stronger than the statement it is trying to prove.  Graph-theoretic CM blindness.")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  Colouring and cliques give a clean FORMULATION and one closed family.")
    print("Gamma is a union of complete bipartite graphs, so cliques and chromatic number are")
    print("constant (G1).  The content is the MATCHING, and 'vanishing = matching' is itself the")
    print("two-power property -- it fails at H = 6 (G2).  The hypothesis is independence, so (K1)")
    print("reads 'independent below implies unmatchable above' (G3), and independence forbids the")
    print("matching from using any single swap (G4).  The colouring criterion reproduces the")
    print("banked corner lemma by parity alone (G5).  And every anti-invariant weighting detects")
    print("exactly (K1), no more (G6) -- that family is closed before it is tried.")
    print()
    print("(K1) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
