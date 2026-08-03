#!/usr/bin/env python3
"""R138 (task, the pantheon shortlist) -- seven adjudications.

Adjudicates notes/pantheon_brainstorm.md's shortlist.  Every item gets a
precondition test first; own-knowledge items are flagged and none is made
load-bearing.

  1. TOWER BOTTOM  -- the fixed point of total folding, exactly.
  2. TRANSPOSE RECIPROCITY -- the Gauss question; a THEOREM-grade "no".
  3. TOWER-LIMIT ALGEBRA -- the UHF/CAR identification and the trace claim.
  4. EKR STARS -- is Erdos-Ko-Rado ever binding on a fibre?
  5. SECOND NOETHER / BIANCHI -- are there identities among the totals?
  6. ZERO-ERROR / LOVASZ theta -- the confusability graph of the band channel.
  7. F IS TOTAL BY DIRICHLET -- with the AP corrected.
"""
import math
from fractions import Fraction as F
from itertools import combinations
from collections import Counter, defaultdict

# ---------------------------------------------------------------- 1
print("=" * 78)
print("1. THE TOWER BOTTOM -- THE FIXED POINT OF TOTAL FOLDING, EXACTLY")
print("=" * 78)
print("  The fold sends f on Z/2^k to (fold f)(y) = f(y) + f(y + 2^{k-1}) on")
print("  Z/2^{k-1}.  Iterating v times lands on Z/2^0 = Z/1, a SINGLE POINT.")


def fold(c):
    m = len(c) // 2
    return [c[y] + c[y + m] for y in range(m)]


for n in (8, 16, 32):
    ok = True
    for trial in range(200):
        import random
        c = [random.randint(0, 1) for _ in range(n)]
        t = sum(c)
        x = c[:]
        while len(x) > 1:
            x = fold(x)
        ok &= (x == [t])
    print(f"    n = {n:3d}: fold^v(c) == [weight(c)] on 200 random configs: {ok}")
print("  SO THE TERMINAL OBJECT IS THE WEIGHT, AND NOTHING ELSE SURVIVES.")
print()
print("  AND B7's INTERTWINING SAYS THE SAME THING FROM THE SYNDROME SIDE.")
print("  R128 banked sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}; iterating k times")
print("  gives sigma_{n/2^k}(fold^k c)_r = sigma_n(c)_{2^k r}.  At k = v the only")
print("  surviving row is r = 0, i.e. sigma_n(c)_0 = sum_x c(x) = t.  VERIFIED:")
for n in (8, 16):
    import random
    p = 97 if n == 8 else 193
    g = 5
    while pow(g, (p - 1) // 2, p) != p - 1:
        g += 1
    z = pow(g, (p - 1) // n, p)
    for _ in range(3):
        c = [random.randint(0, 1) for _ in range(n)]
        # sigma_n(c)_r = sum_x c(x) z^{r x}
        s0 = sum(c[x] for x in range(n)) % p
        x = c[:]
        k = 0
        while len(x) > 1:
            x = fold(x)
            k += 1
        print(f"    n={n:3d}: fold^{k}(c) = {x}, sigma_n(c)_0 mod p = {s0}, "
              f"equal: {x[0] % p == s0}")
print()
print("  THE PLACEMENT: the tower's terminal object is EXACTLY THE r = 0 ROW,")
print("  which is the ALWAYS-IMPOSED TOTAL (R97/R98's total; R116's marked")
print("  point; R133 item 7d's imposed weight row).  So the 'evaporation")
print("  endpoint' is a single conserved number and the erasure of everything")
print("  else is the Landauer-priced content of the fold (banked).  It is NOT")
print("  'the trivial crystal': at the last rung the domain has ONE point and")
print("  the crystal condition is VACUOUS -- the endpoint is not a configuration")
print("  at all, it is a NUMBER.")

# ---------------------------------------------------------------- 2
print()
print("=" * 78)
print("2. TRANSPOSE RECIPROCITY -- A THEOREM-GRADE 'NO', NOT A FAILED SEARCH")
print("=" * 78)
print("  The type is (G = Z/n, R = F_p) with ADMISSIBILITY n | p - 1.")
print("  A reciprocity law needs BOTH directions to be defined, as (p/q) and")
print("  (q/p) both are.  Here the exchanged statement is p | n - 1.")
print("  CLAIM: n | p-1 AND p | n-1 CANNOT BOTH HOLD, for any n, p >= 2.")
print("    n | p-1 => n <= p-1;  p | n-1 => p <= n-1;  so n <= p-1 <= n-2.")
print("    CONTRADICTION.  Verified by exhaustive search:")
bad = [(n, p) for n in range(2, 400) for p in range(2, 400)
       if (p - 1) % n == 0 and (n - 1) % p == 0]
print(f"    pairs (n,p) in [2,400]^2 with n | p-1 AND p | n-1: {bad}")
print("  (the only solutions are the degenerate n = p = ... none at all)")
print()
print("  AND THE TYPE REQUIREMENTS ARE INCOMPATIBLE INDEPENDENTLY OF THAT:")
print("  exchanging roles would need p to be a 2-POWER (it is odd, R136) and n")
print("  to be PRIME (it is 2^v with v >= 2).  DOUBLY IMPOSSIBLE.")
print("  VERDICT: NO CANDIDATE, and the reason is a one-line theorem about the")
print("  type's own admissibility condition -- IT IS ANTI-SYMMETRIC IN THE TWO")
print("  ROLES.  That is a better answer than 'nothing banked resembles it'.")

# ---------------------------------------------------------------- 3
print()
print("=" * 78)
print("3. THE TOWER-LIMIT ALGEBRA -- UHF LANDS, THE TRACE CLAIM DOES NOT")
print("=" * 78)
print("  TWO TOWERS MUST BE DISTINGUISHED AND THE NOTE CONFLATES THEM.")
print("  (i) THE FUNCTION ALGEBRAS C^{Z/2^k}: dimension 2^k, COMMUTATIVE.  Their")
print("      inductive limit is the commutative AF algebra C(Z_2) -- continuous")
print("      functions on the 2-adic integers, i.e. R43's solenoid picture.")
print("      A commutative algebra has a WHOLE SIMPLEX of traces (every")
print("      probability measure is one), so NO uniqueness there.")
print("  (ii) THE OPERATOR ALGEBRAS M_{2^k}(C): the fibres of Z/2^{k+1} -> Z/2^k")
print("      have size 2, so C^{Z/2^{k+1}} = C^{Z/2^k} tensor C^2 AS A SPACE, and")
print("      A -> A tensor I_2 is a UNITAL *-embedding of MULTIPLICITY 2.")
print("      THAT IS EXACTLY THE 2^infinity UHF/CAR PATTERN.  Dimensions:")
for k in range(1, 8):
    print(f"      level k = {k}: dim C^{{Z/2^k}} = {2**k:5d} (commutative), "
          f"dim M_{{2^k}} = {4**k:8d}, embedding multiplicity "
          f"{4**(k+1)//4**k // 2}")
print("  SO THE UHF IDENTIFICATION LANDS FOR THE OPERATOR TOWER (own-knowledge")
print("  flag on 'UHF 2^infinity has a UNIQUE tracial state' -- unscanned).")
print()
print("  BUT THE PROPOSED UPGRADE FAILS, AND THE FAILURE IS EXACT.  The unique")
print("  trace is tau(A) = 2^{-k} Tr(A), which on a multiplication operator M_f")
print("  is the UNIFORM (Haar) average of f over Z/2^k.  THE POWDER AVERAGE IS")
print("  THE GALOIS-ORBIT AVERAGE, and the two differ: uniform is the")
print("  ORBIT-SIZE-WEIGHTED COMBINATION of the orbit averages, so it FORGETS")
print("  WHICH ORBIT.  Measured at n = 8 and 16 (Galois orbits = v_2 levels,")
print("  R36/R70), on f(x) = x:")
for n in (8, 16, 32):
    orbits = defaultdict(list)
    for x in range(n):
        orbits[(x & -x) if x else n].append(x)   # v_2 level (x=0 its own orbit)
    f = {x: x for x in range(n)}
    uni = F(sum(f.values()), n)
    print(f"    n = {n:3d}: uniform average = {uni} = {float(uni):.4f}")
    for lvl, orb in sorted(orbits.items()):
        oa = F(sum(f[x] for x in orb), len(orb))
        print(f"        orbit (v_2 level {lvl:3d}) size {len(orb):3d}: "
              f"orbit average = {oa}")
print("  THE ORBIT AVERAGES ARE NOT ALL EQUAL, SO THE TRACE IS STRICTLY COARSER")
print("  THAN THE POWDER DATA.  HONEST VERDICT: the algebra identification is")
print("  RIGHT and the trace identification is WRONG -- the unique trace is the")
print("  UNIFORM average, the powder average is FINER, and the trace does not")
print("  determine it.  What survives: the trace is BLIND to orbit structure,")
print("  hence TOTAL-type (recorded as a placement, not a tally increment,")
print("  per R137's closure).")

# ---------------------------------------------------------------- 4
print()
print("=" * 78)
print("4. EKR STARS -- IS ERDOS-KO-RADO EVER BINDING ON A FIBRE?")
print("=" * 78)
print("  EKR (own-knowledge, unscanned): for n >= 2k the maximum INTERSECTING")
print("  family of k-subsets has size C(n-1, k-1), attained by stars.")
print("  PRECONDITION TEST FIRST: is a fibre intersecting?  NO -- R135 measured")
print("  disjoint pairs inside fibres at 27.9%, 7.7%, 0.71%, 0.51%, 0.13% of")
print("  fibre pairs, so a fibre is NOT an independent set in K(n,t) and EKR")
print("  does not bound Lambda_max at all.  And even if it did, it would not")
print("  bite -- the EKR bound against the measured truth:")
print(f"  {'n':>6} {'t':>4} {'EKR C(n-1,t-1)':>18} {'Lambda_max':>11} {'ratio':>14}")
for (n, t, lam) in ((8, 4, 6), (16, 4, 4), (16, 6, 5), (16, 8, 6), (32, 8, 44)):
    ekr = math.comb(n - 1, t - 1)
    print(f"  {n:>6} {t:>4} {ekr:>18} {lam:>11} {ekr/lam:>14.1f}x")
n, t = 2 ** 20, 520192
print(f"  AT THE PRIZE: log2 C(n-1, t-1) = "
      f"{(math.lgamma(n)-math.lgamma(t)-math.lgamma(n-t+1))/math.log(2):.1f} "
      f"against harith's target 128 bits")
print("  NON-BINDING BY ROUGHLY 2^1048392.  AND THE STRUCTURAL REASON IS R135's")
print("  ITEM 3 IN DUAL FORM: EKR constrains families avoiding ONE relation")
print("  (i = t, disjointness), while a fibre avoids relations 1..w -- a much")
print("  stronger condition on a much larger index set.  Forbidding one extreme")
print("  relation buys almost nothing, which is exactly what R135 measured when")
print("  the Kneser colouring lost at 0 of 50 cells.  NO banked type theorem")
print("  re-derives as an EKR corollary.")

# ---------------------------------------------------------------- 5
print()
print("=" * 78)
print("5. SECOND NOETHER / BIANCHI")
print("=" * 78)
print("  PRECONDITION TEST.  Noether II needs a symmetry group parametrised by")
print("  ARBITRARY FUNCTIONS on the base (a local/gauge symmetry), and returns")
print("  DIFFERENTIAL IDENTITIES among the Euler-Lagrange equations.")
print("  THE eps-FAMILY IS NOT THAT: it is a ONE-PARAMETER deformation of the")
print("  DOMAIN (R110), with R105 banking no symbol and R107 no state variable.")
print("  A one-parameter global deformation is not a function-valued gauge")
print("  parameter.  AND R104 ALREADY BANKED THE GAUGE SECTOR ABSENT: 'gauge is")
print("  three quotients, not one symmetry', and the phase torus DOES NOT ACT")
print("  ON THE CONFIGURATION SPACE AT ALL.  SO NOETHER II IS NOT POSABLE, and")
print("  the absence of a gauge sector is one more NAMED ABSENCE.")
print()
print("  BUT THE 'IF YES' BRANCH ALSO DELIVERS, WITH THE MECHANISM CORRECTED:")
print("  THERE ARE IDENTITIES AMONG THE TOTALS, AND THEY ARE ORTHOGONALITY, NOT")
print("  GAUGE.  Parseval splits by sigma-parity sector, giving")
print("      Q(c) + E_even(c) = n * t   identically,")
print("  with Q = sum_{m odd} |chat(m)|^2 (R107's action) and E_even the")
print("  even-sector energy.  R94's Bochner identity is the SAME statement with")
print("  the even half rewritten through the fold, and its banked form")
print("  Q + (n/2)||fold c||^2 = 2nt is for c = 1_A - 1_B (mass 2t); for a 0/1")
print("  indicator the mass is t and it reads Q + (n/2)||fold c||^2 = n t.")
print("  DERIVED not assumed: sum_{y<n/2}(c(y) -+ c(y+n/2))^2 = t -+ 2S, and the")
print("  two halves add to 2t.  Verified exactly at n = 8, 16, 32, no floats:")
for n in (8, 16, 32):
    import random
    bad = 0
    for _ in range(300):
        c = [random.randint(0, 1) for _ in range(n)]
        t = sum(c)
        # |chat(m)|^2 summed over all m equals n * sum_x c(x)^2 = n t
        # Q = sum over ODD m; E_even = sum over EVEN m.  Compute Q by R107's
        # exact integer identity Q = (n/2) * sum_{x<n/2} (c(x)-c(x+n/2))^2
        m = n // 2
        Q = m * sum((c[x] - c[x + m]) ** 2 for x in range(m))
        # even-sector energy = n*t - Q  by Parseval; check it is a NON-NEGATIVE
        # integer and that the fold's norm identity holds (R94's Bochner form)
        E_even = n * t - Q
        fold_c = [c[y] + c[y + m] for y in range(m)]
        # R94's Bochner identity, restated for 0/1 configurations.  R94 banked
        # Q + (n/2)||fold c||^2 = 2nt for c = 1_A - 1_B, whose mass is
        # sum c^2 = 2t; for a 0/1 indicator the mass is t, so the identity
        # reads Q + (n/2)||fold c||^2 = n t.  DERIVED HERE, not assumed:
        # sum_{y<m}(c(y) -+ c(y+m))^2 = t -+ 2S, and the two halves add to 2t.
        boch = Q + m * sum(y * y for y in fold_c)
        if E_even < 0 or boch != n * t:
            bad += 1
    print(f"    n = {n:3d}: Parseval split non-negative AND Bochner identity "
          f"Q + (n/2)||fold c||^2 = n t: failures = {bad} / 300")
print("  SO THE TOTALS DO GET INTERNAL STRUCTURE -- an ORTHOGONAL SECTOR")
print("  DECOMPOSITION, banked at R94 -- but calling it BIANCHI would be the")
print("  pun: Bianchi identities come from a gauge symmetry and ours come from")
print("  orthogonality.  BOTH BRANCHES BANK, and the mechanism is corrected.")

# ---------------------------------------------------------------- 6
print()
print("=" * 78)
print("6. ZERO-ERROR / LOVASZ theta -- THE CONFUSABILITY GRAPH IS PERFECT")
print("=" * 78)
print("  The band channel sends a configuration to its syndrome.  TWO INPUTS")
print("  ARE CONFUSABLE IFF THEY SHARE A SYNDROME -- and that is an EQUIVALENCE")
print("  RELATION, so THE CONFUSABILITY GRAPH IS A DISJOINT UNION OF CLIQUES,")
print("  one clique per syndrome.  CONSEQUENCES, all immediate:")
print("    - independent sets pick at most one member per fibre, so")
print("      alpha(G) = THE NUMBER OF FIBRES;")
print("    - a union of cliques is a PERFECT graph, so the Shannon capacity is")
print("      log alpha with NO gap, and Lovasz theta = alpha EXACTLY;")
print("    - Lambda_max is the MAXIMUM CLIQUE SIZE, i.e. omega(G).")
print("  SO theta COMPUTES THE FIBRE COUNT AND IS BLIND TO THE FIBRE SIZES.")
print("  MEASURED at small cells (exhaustive):")


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d); t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


print(f"  {'n':>4} {'t':>3} {'w':>3} {'p':>5} {'#configs':>9} "
      f"{'alpha = theta = #fibres':>24} {'omega = Lambda_max':>19}")
for (n, t, w, p) in ((16, 4, 2, 97), (16, 6, 2, 97), (16, 8, 3, 97),
                     (16, 8, 2, 193)):
    z = pow(prim_root(p), (p - 1) // n, p)
    dom = [pow(z, k, p) for k in range(n)]
    cnt = Counter()
    for M in combinations(range(n), t):
        key = tuple(sum(pow(dom[x], j, p) for x in M) % p for j in range(1, w + 1))
        cnt[key] += 1
    print(f"  {n:>4} {t:>3} {w:>3} {p:>5} {math.comb(n,t):>9} "
          f"{len(cnt):>24} {max(cnt.values()):>19}")
print("  alpha AND omega MOVE INDEPENDENTLY, AND theta TRACKS alpha ONLY.")
print("  VERDICT: harith is a statement about the CLIQUE side of a graph whose")
print("  INDEPENDENT-SET side is exactly solvable and carries no information")
print("  about it.  ZERO-ERROR CAPACITY IS THE WRONG INVARIANT, PROVABLY -- and")
print("  the entire Lovasz-theta apparatus, invented for the C_5 gap between")
print("  alpha and the capacity, has NOTHING TO DO HERE because the graph is")
print("  PERFECT.  PLACEMENT, NOT ROUTE, exactly as the brief predicted, and it")
print("  composes with the audited Schrijver level-1 null: both say the SDP")
print("  machinery has no gap to exploit in this geometry.")

# ---------------------------------------------------------------- 7
print()
print("=" * 78)
print("7. F IS TOTAL BY DIRICHLET -- WITH THE ARITHMETIC PROGRESSION CORRECTED")
print("=" * 78)
print("  The note says 'the AP 1 mod 2^v contains primes, so F is well defined'.")
print("  THAT AP GIVES v_2(p-1) >= v, NOT = v, AND F IS THE EXACT-DEPTH FUNCTION")
print("  (R131: depth-exactness is what forces the Proth multiplier to be ODD).")
print("  THE CORRECT PROGRESSION IS  p = 1 + 2^v  (mod 2^{v+1}):")
print("    gcd(1 + 2^v, 2^{v+1}) = 1 because 1 + 2^v is ODD for v >= 1,")
print("    so Dirichlet applies and the AP contains infinitely many primes,")
print("    every one of which has v_2(p-1) = v EXACTLY.")
print("  CHECK against R131's banked values of F:")
Fvals = [3, 5, 41, 17, 97, 193, 641, 257, 7681, 13313, 18433, 12289,
         40961, 114689, 163841, 65537, 1179649, 786433, 5767169, 7340033]
ok = True
for v, p in enumerate(Fvals, start=1):
    e = 0
    q = p - 1
    while q % 2 == 0:
        q //= 2
        e += 1
    good = (e == v) and (p % (2 ** (v + 1)) == (1 + 2 ** v) % (2 ** (v + 1)))
    ok &= good
    if v <= 8:
        print(f"    v = {v:2d}: F(v) = {p:8d}, v_2(F-1) = {e:2d}, "
              f"F mod 2^{v+1} = {p % 2**(v+1):6d}, 1 + 2^v = {1 + 2**v:6d}  "
              f"{'OK' if good else 'FAIL'}")
print(f"  all 20 banked values satisfy BOTH conditions: {ok}")
print("  SO F IS TOTAL, BY DIRICHLET, ON THE PROGRESSION 1 + 2^v MOD 2^{v+1}.")
print("  THE FENCE IS UNCHANGED: totality says F is DEFINED at every depth and")
print("  says NOTHING about which depth nature uses.  R53/R54 stand.")
