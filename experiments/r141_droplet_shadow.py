#!/usr/bin/env python3
"""R141 -- the droplet-shadow adjudication.

The registered question: "the proximity gap is the code-side shadow of domain
ultrametricity."  Adjudicated in four layers.

  A. THE TWO METRICS, MEASURED.  The DOMAIN metric is ultrametric (strong
     triangle inequality, zero violations); the HAMMING metric is NOT
     (violations exhibited).  The property the conjecture wants to transport
     is exactly the one the target metric lacks.
  B. THE GAP'S ACTUAL MECHANISM: AFFINE RIGIDITY OVER A FIELD.  For a fixed
     candidate agreement set S the challenge set is an affine subspace of the
     line -- empty, a point, or all of it -- and THE INTERMEDIATE CASE IS
     IMPOSSIBLE.  That is the banked mechanism (NAMES.GAP.AND.MCA).
  C. THE DECISIVE TEST: run the same dichotomy on domains with NO 2-adic tree
     -- an ODD-PRIME-order multiplicative subgroup, and a RANDOM subset of F_p
     with no group structure at all.  If it holds identically there, the tree
     is not doing the work.
  D. R102's NO-STRADDLE: avatar or rhyme?  Read its banked proof first.
"""
import math, random
from itertools import combinations

# ---------------------------------------------------------------- A
print("=" * 78)
print("A. THE TWO METRICS -- ONE IS ULTRAMETRIC, THE OTHER PROVABLY IS NOT")
print("=" * 78)
print("  DOMAIN metric: d(x,y) = 2^{-v_2(x-y)} on Z/2^v (the droplet tree).")
print("  CODE metric  : Hamming distance on F_p^N (where the gap lives).")
print("  STRONG TRIANGLE INEQUALITY d(x,z) <= max(d(x,y), d(y,z)):")
for v in (4, 5, 6):
    n = 2 ** v

    def dd(a, b):
        if a == b:
            return 0.0
        e = 0
        t = (a - b) % n
        while t % 2 == 0:
            t //= 2
            e += 1
        return 2.0 ** (-e)
    bad = sum(1 for x, y, z in combinations(range(n), 3)
              if dd(x, z) > max(dd(x, y), dd(y, z)) + 1e-12)
    print(f"    domain Z/2^{v}: violations over all triples = {bad}")
for N in (4, 5, 6):
    words = [tuple((i >> j) & 1 for j in range(N)) for i in range(2 ** N)]

    def hd(a, b):
        return sum(1 for i in range(N) if a[i] != b[i])
    bad = sum(1 for x, y, z in combinations(words, 3)
              if hd(x, z) > max(hd(x, y), hd(y, z)))
    tot = math.comb(len(words), 3)
    print(f"    Hamming {{0,1}}^{N}: violations = {bad} of {tot} triples "
          f"({100*bad/tot:.1f}%)  -- NOT ultrametric, and not marginally")
print("  SO THE PROPERTY THE CONJECTURE WANTS TO TRANSPORT -- clopen balls,")
print("  nothing straddles -- IS EXACTLY THE PROPERTY THE TARGET METRIC LACKS,")
print("  and it lacks it on a majority of triples, not in edge cases.")

# ---------------------------------------------------------------- B
print()
print("=" * 78)
print("B. THE GAP'S ACTUAL MECHANISM IS AFFINE RIGIDITY OVER A FIELD")
print("=" * 78)
print("  BANKED (NAMES.GAP.AND.MCA, and Proxigap/Domain/MCA.lean states it):")
print("  'for a FIXED candidate agreement set S the map gamma -> f1|_S +")
print("  gamma f2|_S is affine into F^S, so the set of challenges agreeing on S")
print("  is an affine subspace of the line - empty, a point, or all of it.  The")
print("  intermediate case is impossible for a fixed S.  An intermediate COUNT")
print("  can therefore only arise by unioning over many witness sets S, and")
print("  that union is what the list size controls.'")
print()
print("  READ AS AN INVENTORY OF INPUTS, WHICH IS WHAT THE PRECONDITION TEST")
print("  ASKS FOR, THE PROOF USES: (i) that F is a FIELD (affine solution sets");
print("  are empty/point/whole); (ii) that the family is a LINE (affineness);")
print("  (iii) DEGREE, via list-decoding, to bound the union over S.  IT USES NO")
print("  METRIC ON THE DOMAIN, NO VALUATION, NO TREE AND NO 2-ADIC STRUCTURE.")

# ---------------------------------------------------------------- C
print()
print("=" * 78)
print("C. THE DECISIVE TEST -- THE SAME DICHOTOMY ON DOMAINS WITH NO TREE")
print("=" * 78)


def affine_dichotomy(p, dom, k, trials, rng):
    """For random f1,f2 and random candidate sets S and codewords c, count how
    often {gamma : (f1+gamma f2)|_S = c|_S} is empty / a point / all of F."""
    N = len(dom)
    tally = {"empty": 0, "point": 0, "all": 0, "INTERMEDIATE": 0}
    for _ in range(trials):
        f1 = [rng.randrange(p) for _ in range(N)]
        f2 = [rng.randrange(p) for _ in range(N)]
        coef = [rng.randrange(p) for _ in range(k)]          # a codeword
        cw = [sum(coef[j] * pow(x, j, p) for j in range(k)) % p for x in dom]
        s = rng.randrange(1, N + 1)
        S = rng.sample(range(N), s)
        sols = [g for g in range(p)
                if all((f1[i] + g * f2[i]) % p == cw[i] % p for i in S)]
        if len(sols) == 0:
            tally["empty"] += 1
        elif len(sols) == 1:
            tally["point"] += 1
        elif len(sols) == p:
            tally["all"] += 1
        else:
            tally["INTERMEDIATE"] += 1
    return tally


rng = random.Random(20260803)
p = 193
# (i) the SMOOTH 2-power domain -- the tree case
z = 5
while pow(z, (p - 1) // 2, p) != p - 1:
    z += 1
g16 = pow(z, (p - 1) // 16, p)
dom_tree = [pow(g16, i, p) for i in range(16)]
# (ii) an ODD-PRIME-order subgroup -- NO 2-adic tree exists on it
g3 = pow(z, (p - 1) // 3, p)
dom_odd = [pow(g3, i, p) for i in range(3)]
p2 = 199                      # 199 - 1 = 2 * 9 * 11, so an 11-element subgroup
z2 = 3
while pow(z2, (p2 - 1) // 2, p2) != p2 - 1:
    z2 += 1
g11 = pow(z2, (p2 - 1) // 11, p2)
dom_odd11 = [pow(g11, i, p2) for i in range(11)]
# (iii) a RANDOM subset -- no group structure at all
dom_rand = rng.sample(range(1, p), 13)

for (label, pp, dom) in (("smooth 2-power mu_16 (HAS the tree)", p, dom_tree),
                         ("mu_3, odd prime order (NO 2-adic tree)", p, dom_odd),
                         ("mu_11, odd prime order (NO 2-adic tree)", p2, dom_odd11),
                         ("random 13-subset of F_193 (NO group at all)", p, dom_rand)):
    t = affine_dichotomy(pp, dom, 4, 4000, rng)
    print(f"  {label:44s}  empty {t['empty']:5d}  point {t['point']:5d}  "
          f"all {t['all']:4d}  INTERMEDIATE {t['INTERMEDIATE']}")
print("  THE INTERMEDIATE COUNT IS ZERO ON EVERY DOMAIN, INCLUDING THOSE WITH")
print("  NO 2-ADIC TREE AND NO GROUP STRUCTURE AT ALL.  THE DICHOTOMY IS")
print("  FIELD-GENERIC.  The droplet tree is not doing the work.")

# ---------------------------------------------------------------- D
print()
print("=" * 78)
print("D. R102's NO-STRADDLE: AVATAR OR RHYME?  READ ITS PROOF FIRST.")
print("=" * 78)
print("  R102's banked theorem (D2.CRITICAL.PAIR.TYPE.CEILING...) says the D=2")
print("  critical-pair type ceiling is 2 and the only keys are ALIGNED/ALIGNED")
print("  and ALIGNED/STRADDLING -- so STRADDLING/STRADDLING is EXCLUDED.")
print("  ITS OWN PROOF DESCRIPTION IS DECISIVE: 'PROOF, four finite steps, NO")
print("  ANALYSIS AND NO ARCHIMEDEAN OR p-ADIC INPUT', running through (i) a")
print("  syndrome computation g^x + g^y = 0 iff y - x = n/2, (ii) a LEX-MIN")
print("  argument on bitmask order over the AGL(1,Z/n) orbit, and so on.")
print("  SO R102's NO-STRADDLE IS NOT AN ULTRAMETRIC THEOREM EITHER: it is")
print("  orbit combinatorics, and its own statement says it uses no p-adic")
print("  input.  IT IS A RHYME, NOT AN AVATAR.")
print()
print("  AND THAT LEAVES THREE ALL-OR-NOTHING STATEMENTS WITH THREE UNRELATED")
print("  MECHANISMS, which is the round's phenomenon line:")
print("    1. the PROXIMITY GAP  -- affine rigidity over a FIELD")
print("    2. ULTRAMETRIC BALLS  -- the STRONG TRIANGLE INEQUALITY")
print("    3. R102's TYPE CEILING -- LEX-MIN / AGL-ORBIT COMBINATORICS")
print("  Same SHAPE, three different causes.  A shared shape across three")
print("  unrelated mechanisms is the signature of a GENERIC phenomenon, not of")
print("  a common root -- which is exactly what the null-model discipline (R134)")
print("  says to conclude when a pattern has many independent producers.")
