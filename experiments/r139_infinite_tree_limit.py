#!/usr/bin/env python3
"""R139 -- the infinite-tree limit.

Adjudicates notes/infinite_tree_limit.md, whose "For R139" section is the spec.

  A. delta = 0 for trees, PROVED not cited (geodesic triangles are tripods),
     and checked exhaustively on random trees.
  B. THE HYPERBOLICITY RATIO, computed: tree-ball boundary/volume -> 1/2,
     against Euclidean d/r -> 0.  So "area law = volume law" is exact.
  C. BUT WHICH BOUNDARY?  The tree's boundary is the DOMAIN (the leaves) and
     R113's holographic BULK is also the domain -- the two pairs are MISALIGNED,
     and that decides item (b).
  D. THE EBERLEIN POLYNOMIAL IS A TERMINATING 3F2 AT UNIT ARGUMENT, with the
     parameters DERIVED here from the term ratio and verified numerically --
     so the Askey/dual-Hahn contact is a computation, not a citation.
"""
import math, random
from fractions import Fraction as F
from itertools import combinations

# ---------------------------------------------------------------- A
print("=" * 78)
print("A. delta = 0 FOR TREES -- PROVED, NOT CITED")
print("=" * 78)
print("  PROOF (one line).  In a tree the geodesic between two vertices is the")
print("  UNIQUE path.  For any three vertices the three paths meet in a single")
print("  MEDIAN vertex and the union is a TRIPOD, so every point of one side")
print("  lies ON the union of the other two.  Hence every geodesic triangle is")
print("  0-thin and the Gromov constant is delta = 0 -- the minimum possible.")
print("  CHECKED EXHAUSTIVELY on random trees (every triangle 0-thin):")


def rand_tree(N):
    par = {0: None}
    for x in range(1, N):
        par[x] = random.randrange(x)
    adj = {x: set() for x in range(N)}
    for x in range(1, N):
        adj[x].add(par[x]); adj[par[x]].add(x)
    return adj


def path(adj, a, b):
    from collections import deque
    prev = {a: None}
    dq = deque([a])
    while dq:
        u = dq.popleft()
        if u == b:
            break
        for w in adj[u]:
            if w not in prev:
                prev[w] = u
                dq.append(w)
    out, u = [], b
    while u is not None:
        out.append(u); u = prev[u]
    return out[::-1]


for N in (8, 12, 16):
    bad = 0
    for _ in range(30):
        adj = rand_tree(N)
        for a, b, c in combinations(range(N), 3):
            P1, P2, P3 = path(adj, a, b), path(adj, b, c), path(adj, a, c)
            if not set(P1) <= set(P2) | set(P3):
                bad += 1
    print(f"    N = {N:3d}, 30 random trees, all triples: 0-thin failures = {bad}")

# ---------------------------------------------------------------- B
print()
print("=" * 78)
print("B. THE HYPERBOLICITY RATIO -- BOUNDARY IS A CONSTANT FRACTION OF BULK")
print("=" * 78)
print("  In the 3-regular tree, a ball of radius r about a vertex has")
print("    |sphere_r| = 3 * 2^{r-1}   and   |ball_r| = 3 * 2^r - 2 .")
print(f"  {'r':>4} {'|sphere_r|':>12} {'|ball_r|':>12} {'ratio':>10}   "
      f"|| Euclidean Z^3 ratio ~ 3/r")
for r in range(1, 13):
    sph = 3 * 2 ** (r - 1)
    bal = 3 * 2 ** r - 2
    print(f"  {r:>4} {sph:>12} {bal:>12} {sph/bal:>10.6f}   || {3/r:>10.6f}")
print("  TREE RATIO -> 1/2, A CONSTANT.  EUCLIDEAN RATIO -> 0.")
print("  SO IN A TREE 'AREA LAW' AND 'VOLUME LAW' ARE THE SAME STATEMENT, and")
print("  a holographic bound there carries NO information -- it is satisfied by")
print("  the geometry before any physics is put in.  THAT IS A THEOREM, and it")
print("  is the honest content of the note's observation.")
print()
print("  AND FOR OUR OWN FINITE TOWER (root mu_1, leaves mu_n, R116's subtree):")
for v in range(2, 9):
    n = 2 ** v
    leaves = n
    verts = 2 * n - 1
    print(f"    v = {v}: leaves = {leaves:4d}, vertices = {verts:4d}, "
          f"leaves/vertices = {leaves/verts:.6f} -> 1/2")

# ---------------------------------------------------------------- C
print()
print("=" * 78)
print("C. BUT WHICH BOUNDARY?  THE TWO PAIRS ARE MISALIGNED -- THIS DECIDES (b)")
print("=" * 78)
print("  R116 banked the tower's geometry EXACTLY: 'our fold tower")
print("  mu_n -> mu_{n/2} -> ... -> mu_1, read by preimages, is a FINITE ROOTED")
print("  BINARY SUBTREE of the Bruhat-Tits tree T_2: root at mu_1 ... truncated")
print("  at depth k = log2 n.'  SO THE TREE'S BOUNDARY IS THE LEAVES = mu_n =")
print("  THE DOMAIN, and the tree's BULK is the tower above it.")
print()
print("  R113's HOLOGRAPHY pairs THE BAND against THE CONFIGURATION SPACE:")
n, q, logp = 2 ** 20, 4096, 256
print(f"    band capacity      = q * log2 p = {q} * {logp} = {q*logp}")
print(f"    bulk capacity      = n * 1 bit  = {n}")
print(f"    equal: {q*logp == n}   (R113's capacity saturation, exact)")
print("  THE 'BULK' IN THAT IDENTITY IS THE n DOMAIN SITES, ONE BIT EACH --")
print("  I.E. IT IS THE TREE'S *BOUNDARY*, NOT THE TREE'S BULK.  And the 'band'")
print("  is a set of q CHARACTERS, living on the DUAL side, which is neither.")
print("  SO THE TWO BOUNDARY/BULK PAIRS ARE NOT MERELY DIFFERENT, THEY ARE")
print("  MISALIGNED: R113's bulk IS the tree's boundary.")
print()
print("  AND THE OBJECT RATIOS DISAGREE TOO, which is the quantitative tell:")
print(f"    tree leaves / tree vertices  -> 1/2 = {0.5:.6f}")
print(f"    band rows / domain sites      = q/n = {q}/{n} = {q/n:.6f} = "
      f"n^{math.log(q)/math.log(n):.6f}")
print("  1/2 against 2^-8.  The geometric ratio is Theta(1); the crystal's")
print("  object ratio is n^{-0.4}, exactly as R113 banked when it refused the")
print("  area-law reading ('q = n^0.6 is not an L^{d-1}/L^d ratio for any")
print("  sensible d').  THE HYPERBOLICITY OBSERVATION CANNOT BE THE GEOMETRIC")
print("  ROOT OF THE HOLOGRAPHIC LAYER, BECAUSE IT IS ABOUT A DIFFERENT PAIR.")
print()
print("  WHAT SURVIVES, AND IT IS WORTH BANKING: the tower's own area/volume")
print("  ratio is Theta(1), so AN AREA LAW READ OFF THE TOWER WOULD CARRY NO")
print("  INFORMATION.  That is an INDEPENDENT geometric reason for R113's")
print("  banked narrowing (capacity repackaging, NOT an area law) -- support")
print("  from a second direction, not a derivation of it.")

# ---------------------------------------------------------------- D
print()
print("=" * 78)
print("D. THE EBERLEIN POLYNOMIAL IS A TERMINATING 3F2 -- DERIVED AND CHECKED")
print("=" * 78)
print("  E_k(i) = sum_j (-1)^j C(i,j) C(m-i, k-j) C(n-m-i, k-j).")
print("  TERM RATIO, computed directly:")
print("    t_{j+1}/t_j = (j-i)(j-k)(j-k) / [ (j+1)(j+m-i-k+1)(j+n-m-i-k+1) ].")
print("  A hypergeometric series has t_{j+1}/t_j = (j+a)(j+b)(j+c) z /")
print("  [(j+d)(j+e)(j+1)], so MATCHING GIVES a = -i, b = c = -k, z = 1,")
print("  d = m-i-k+1, e = n-m-i-k+1, and t_0 = C(m-i,k) C(n-m-i,k).  HENCE")
print("    E_k(i) = C(m-i,k) C(n-m-i,k) * 3F2(-i, -k, -k ; m-i-k+1, n-m-i-k+1 ; 1)")
print("  TERMINATING (the -i and -k upper parameters cut the series).  VERIFIED")
print("  against the direct sum in exact rational arithmetic:")


def C(a, b):
    if a < 0 or b < 0 or b > a:
        return 0
    return math.comb(a, b)


def eberlein(n_, m_, k, i):
    return sum((-1) ** j * C(i, j) * C(m_ - i, k - j) * C(n_ - m_ - i, k - j)
               for j in range(k + 1))


def poch(x, j):
    p = F(1)
    for r in range(j):
        p *= (x + r)
    return p


def hyper3f2(a, b, c, d, e, terms):
    s = F(0)
    for j in range(terms):
        den = poch(d, j) * poch(e, j) * math.factorial(j)
        if den == 0:
            break
        s += poch(a, j) * poch(b, j) * poch(c, j) / den
    return s


bad = tested = 0
for (n_, m_) in ((8, 3), (16, 6), (16, 8), (32, 8), (24, 7), (12, 5)):
    imax = min(m_, n_ - m_)
    for k in range(0, imax + 1):
        for i in range(0, imax + 1):
            direct = eberlein(n_, m_, k, i)
            d_, e_ = m_ - i - k + 1, n_ - m_ - i - k + 1
            # the 3F2 form needs its lower parameters to avoid non-positive
            # integers; where they hit one, the closed form is not applicable
            if d_ <= 0 or e_ <= 0:
                continue
            pref = F(C(m_ - i, k) * C(n_ - m_ - i, k))
            val = pref * hyper3f2(F(-i), F(-k), F(-k), F(d_), F(e_),
                                  min(i, k) + 1)
            tested += 1
            if val != direct:
                bad += 1
                if bad <= 5:
                    print(f"    MISMATCH J({n_},{m_}) k={k} i={i}: "
                          f"direct {direct} vs 3F2 {val}")
print(f"  cells tested (lower parameters positive): {tested}, mismatches: {bad}")
print("  SO THE DELSARTE APPARATUS AUDIT-199 VERIFIED IS LITERALLY DISCRETE")
print("  HYPERGEOMETRIC ORTHOGONAL-POLYNOMIAL THEORY, and the identity is")
print("  DERIVED HERE rather than cited.  The NAME (dual Hahn, Askey scheme)")
print("  remains OWN-KNOWLEDGE and is flagged; the IDENTITY does not need it.")

# ---------------------------------------------------------------- E
print()
print("=" * 78)
print("E. THE IR-CUTOFF INVERSION -- THE INTERNAL TENSION THAT DECIDES IT")
print("=" * 78)
print("  THE FRAMING CLAIM: 'the crystal's rigidity is an IR-cutoff phenomenon")
print("  -- the prize is hard BECAUSE the tree is finite.'")
print()
print("  WHAT IS SUPPORTABLE (and banks): several ROUTE-CLOSING no-gos are")
print("  finiteness-scoped and would not survive v = infinity --")
print("    R109 rank leg          : 'the fold filtration closes at FINITE")
print("                             height v = log2 n' (machine-checked)")
print("    R110 reason two        : 'convex integration needs unboundedly many")
print("                             scales ... the filtration CLOSES AT FINITE")
print("                             HEIGHT v = log2 n ... no room to run'")
print("    R117 trans-Planckian   : 'THE MISSING STRUCTURE IS AN UNBOUNDED")
print("                             SCALE HIERARCHY, i.e. a continuum'")
print("    R116 leaf defect       : the tree is 'truncated at depth k = log2 n',")
print("                             and the defect lives at the LEAVES")
print()
print("  WHAT IS NOT SUPPORTABLE: the CAUSAL claim.  R110 has a SECOND leg that")
print("  is not about finiteness at all (integrality is POINTWISE while holonomy")
print("  is a GLOBAL integrability condition), and the corpus's actual account")
print("  of why the prize is hard is nowhere a finiteness artifact: R109's")
print("  probe-faithfulness at one instance, R97/R98's totals/split obstruction")
print("  (a TYPE-level statement), R111's ~10^6-order compression deficit, and")
print("  R126's no-protected-index.  None dissolves at v = infinity.")
print()
print("  AND THE FRAMING CONTRADICTS THE NOTE'S OWN LOSS LIST, WHICH IS THE")
print("  DECIDING POINT.  The note lists among the LOSSES at v = infinity:")
print("  rank-completeness, Robinson-Q DECIDABILITY, and the 2^1048519.5-line")
print("  proof-that-exists.  SO FINITENESS IS EXACTLY WHAT MAKES harith")
print("  DECIDABLE AT ALL.  One cannot simultaneously hold that finiteness is")
print("  what makes the problem HARD and that finiteness is what makes it")
print("  DECIDABLE.  DECLINED AS A CAUSAL CLAIM; the scope observation banks.")
