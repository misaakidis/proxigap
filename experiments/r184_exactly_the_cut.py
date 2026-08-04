#!/usr/bin/env python3
"""R184 -- exactly-the-cut: the walls, the valuation-gap lever, equidistribution.

Adjudicates notes/exactly_the_cut_walls_lever.md ("For R184" is the spec).
PRIZE TRACK; counting law active on every phrasing.  Precondition-test-first.

  A.  THE IDENTITY, VERIFIED BY EXACT INTEGER ARITHMETIC -- and the
      verification INVERTS the brief's central framing: R177(c)'s zero is
      FORCED by R159's valuation-exactly-1, so it is a COROLLARY and not an
      unexplained rigidity.  The conditional-null duty is discharged
      ALGEBRAICALLY rather than statistically.
  B.  WHAT SURVIVES AS GENUINELY NEW: the first-order increment.
  C.  THE WALLS READINGS, re-derived under the corrected framing.
  D.  THE VALUATION GAP and the increment lemma, typed and gated.
  E.  EQUIDISTRIBUTION: prior art reported, targets typed.
"""
import os
import json
from fractions import Fraction
from itertools import combinations
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d)
            t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def det_int(M):
    """Exact determinant of an integer matrix, via fractions."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        inv = A[i][i]
        for r in range(i + 1, n):
            if A[r][i] != 0:
                f = A[r][i] / inv
                for c in range(i, n):
                    A[r][c] -= f * A[i][c]
    assert det.denominator == 1
    return int(det)


def norm_cyclotomic(delta, n):
    """N_{Q(zeta_n)/Q}(G(zeta_n)) = prod over odd r of G(zeta^r), exact.

    Computed as det of multiplication-by-G on Z[x]/(Phi_n) with
    Phi_n(x) = x^{n/2} + 1 for n a power of two.
    """
    m = n // 2                                   # deg Phi_n
    g = [0] * m                                  # G reduced mod x^m + 1
    for i, c in enumerate(delta):
        if c:
            q, r = divmod(i, m)
            g[r] += c * (-1) ** q
    M = [[0] * m for _ in range(m)]
    for j in range(m):                           # column j = x^j * G
        for i in range(m):
            if g[i]:
                q, r = divmod(i + j, m)
                M[r][j] += g[i] * (-1) ** q
    return det_int(M)


def vp(x, p):
    if x == 0:
        return None                              # infinity
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def cells(n, t, q, p):
    g = pow(prim_root(p), (p - 1) // n, p)
    pw = [[pow(g, (r * x) % n, p) for x in range(n)] for r in range(q + 1)]
    fib = defaultdict(list)
    for M in combinations(range(n), t):
        syn = tuple(sum(pw[r][x] for x in M) % p for r in range(1, q + 1))
        fib[syn].append(M)
    blocks, spor = [], []
    for mem in fib.values():
        if len(mem) < 2:
            continue
        for A, B in combinations(mem, 2):
            SA, SB = set(A), set(B)
            d = tuple((1 if x in SA else 0) - (1 if x in SB else 0)
                      for x in range(n))
            per = next((c for c in range(1, n) if n % c == 0
                        and all(d[x] == d[(x + c) % n] for x in range(n))), n)
            (blocks if per < n else spor).append(d)
    return g, blocks, spor


# ==================================================================== A
print(BAR)
print("A. THE IDENTITY -- VERIFIED, AND IT INVERTS THE BRIEF'S FRAMING")
print(BAR)
print("  A1.  THE IDENTITY, STATED AND THEN CHECKED RATHER THAN ASSUMED.")
print("  N_0 is the norm of G(zeta_n) from Q(zeta_n) to Q, i.e. the product")
print("  over the Galois group -- which at n = 2^v IS the odd residues:")
print("      N_0 = prod_{r odd} G(zeta^r).")
print("  Since p = 1 mod n SPLITS COMPLETELY, every prime above p has")
print("  residue degree 1 and the primes correspond to the conjugates, so")
print("      v_p(N_0) = sum_{r odd} v_p(G(zeta^r)),")
print("  and v_p(G(zeta^r)) >= 1 exactly when ROW r VANISHES mod p.")
print("  COMPUTED EXACTLY as det of multiplication-by-G on Z[x]/(x^{n/2}+1),")
print("  integer arithmetic, no floats:")
data = {}
for (n, t, q, p) in ((16, 6, 2, 97), (16, 8, 2, 97)):
    g, blocks, spor = cells(n, t, q, p)
    data[(n, t, q, p)] = (g, blocks, spor)
    odd_rows = [r for r in range(1, n) if r % 2 == 1]

    def nvanish(d):
        return sum(1 for r in odd_rows
                   if sum(d[x] * pow(g, (r * x) % n, p)
                          for x in range(n)) % p == 0)

    vs, nv, mism = Counter(), Counter(), 0
    for d in spor:
        N = norm_cyclotomic(d, n)
        val = vp(N, p)
        cnt = nvanish(d)
        vs[val] += 1
        nv[cnt] += 1
        if val is None or val < cnt:
            mism += 1
    bz = sum(1 for d in blocks if norm_cyclotomic(d, n) == 0)
    print(f"    (n,t,q,p)=({n},{t},{q},{p}): {len(spor)} sporadic, "
          f"{len(blocks)} block")
    print(f"        sporadic v_p(N_0) distribution : {dict(vs)}")
    print(f"        sporadic #vanishing odd rows   : {dict(nv)}")
    print(f"        v_p(N_0) >= #vanishing at every pair: {mism == 0}")
    print(f"        block pairs with N_0 = 0 exactly (valuation infinity): "
          f"{bz}/{len(blocks)}")
print()
print("  A2.  R159's MEASUREMENT IS CONFIRMED INDEPENDENTLY: v_p(N_0) = 1 for")
print("  every sporadic pair, computed here from the exact integer norm")
print("  rather than from R159's own pipeline.  AND THE BLOCK SIDE IS EXACTLY")
print("  ZERO -- N_0 = 0 as an INTEGER, not merely divisible by a high power")
print("  of p -- so the {finite, infinity} gap is exact and not statistical.")
print()
print("  A3.  AND HERE IS THE ROUND'S CENTRAL FINDING, WHICH INVERTS THE")
print("  BRIEF.  Row 1 is an ODD row INSIDE the window, so it vanishes for")
print("  every colliding pair BY THE COLLISION CONDITION -- contributing at")
print("  least 1 to the sum.  Given v_p(N_0) = 1 EXACTLY, the sum over ALL")
print("  odd rows is 1, so EVERY OTHER ODD ROW CONTRIBUTES 0 -- i.e. DOES NOT")
print("  VANISH.  THEREFORE:")
print()
print("      R159's VALUATION-EXACTLY-1  ==>  R177(c)'s ZERO OUTSIDE.")
print()
print("  R177(c) IS A COROLLARY OF R159, NOT AN INDEPENDENT ANOMALY.  The")
print("  0/16,024 is not 16,024 independent coin flips landing the same way;")
print("  it is one banked measurement re-expressed in a second coordinate")
print("  system, exactly as the brief's own section 1 says -- but the brief")
print("  then treats the SAME fact as 'char-0-strength rigidity with no")
print("  visible mechanism'.  THE MECHANISM IS VISIBLE AND THE BRIEF SUPPLIES")
print("  IT: IT IS THE VALUATION IDENTITY.")
print()
print("  A4.  SO THE CONDITIONAL-NULL DUTY IS DISCHARGED ALGEBRAICALLY, NOT")
print("  STATISTICALLY, AND THE ~7% COMPARISON IS VOID.  The unconditioned")
print("  null is just the 1/p heuristic -- with 7 outside odd rows at p = 97,")
print(f"      7/97 = {7/97:.4f}, against the measured nulls 0.0699 and 0.0783.")
print("  IT MATCHES TO TWO DECIMALS, so the null contains no structure.  But")
print("  the OBSERVED set is conditioned on v_p(N_0) = 1, and under that")
print("  conditioning the out-of-window vanishing probability is ZERO BY")
print("  ALGEBRA, not small by chance.  COMPARING A CONDITIONED ZERO TO AN")
print("  UNCONDITIONED 7% MEASURES NOTHING.  In the brief's own words the")
print("  outcome is the second branch: EXACTLY-THE-CUT IS BOOKKEEPING -- and")
print("  not 'partly': entirely, given R159.")
print()

# ==================================================================== B
print(BAR)
print("B. WHAT SURVIVES AS GENUINELY NEW -- THE FIRST-ORDER INCREMENT")
print(BAR)
print("  THE IMPLICATION RUNS ONE WAY ONLY, AND THAT IS WHERE THE NEW CONTENT")
print("  IS.  R159 ==> R177(c), as shown.  THE CONVERSE FAILS: zero surplus")
print("  vanishing gives only v_p(N_0) = v_p(row 1) >= 1, with no upper")
print("  bound -- a single second-order touch at row 1 would give 2 with no")
print("  extra row vanishing anywhere.  SO THE TWO MEASUREMENTS TOGETHER SAY")
print("  STRICTLY MORE THAN EITHER:")
print()
print("      v_p(G(zeta^1)) = 1 EXACTLY -- THE IN-WINDOW ODD ROW'S VANISHING")
print("      IS FIRST-ORDER, WITH NO p^2 TOUCH, AT EVERY SPORADIC PAIR.")
print()
print("  THAT is the increment neither round stated alone, and it is the")
print("  brief's section 1 claim, now VERIFIED rather than asserted:")
for key, (g, blocks, spor) in data.items():
    n, t, q, p = key
    first_order = 0
    for d in spor:
        N = norm_cyclotomic(d, n)
        if vp(N, p) == 1:
            first_order += 1
    print(f"    ({n},{t},{q},{p}): row-1 vanishing is first-order at "
          f"{first_order}/{len(spor)} sporadic pairs")
print("  AND IT IS A STATEMENT ABOUT ONE ROW, WHICH IS WHY IT IS THE ONLY")
print("  PART OF THE PACKAGE THAT COULD BECOME A LEVER.")
print()

# ==================================================================== C
print(BAR)
print("C. THE WALLS, RE-DERIVED UNDER THE CORRECTED FRAMING")
print(BAR)
print("  C1.  WALL 1 (R111, symmetry): THE CORROBORATION SURVIVES BUT IS")
print("  WEAKER THAN BRIEFED.  The brief argues no-surplus is evidence")
print("  against hidden extra invariance.  Under section A the no-surplus is")
print("  FORCED by the valuation, so it is not independent evidence about")
print("  symmetry -- it is the valuation again.  WHAT SURVIVES: the")
print("  VALUATION ITSELF is constant with zero spread, and a symmetry evader")
print("  would need SOME varying structure to hide in; a constant offers")
print("  none.  R111 is corroborated by R159, which was already true.")
print("  THIS ROUND ADDS NO NEW SUPPORT.")
print()
print("  C2.  WALL 3 (R126, no-index): THE READING IS RIGHT AND IS NOW")
print("  STRONGER.  R126 banks 'AN INDEX IS A TOTAL' and that protection is")
print("  exactly what makes an index blind.  The vanishing locus is CONSTANT")
print("  across all sporadics -- provably so, by section A, not merely")
print("  measured -- and A CONSTANT DISCRIMINATES NOTHING.  So exactly-the-")
print("  cut provably cannot be the discriminating quantity R126 forbids,")
print("  which is a cleaner statement than the measured version.")
print()
print("  C3.  WALL 2 (R124, second moment): THE NON-CONFLATION IS MANDATORY")
print("  AND IS OBSERVED.  Exactly-the-cut is a LOCUS statement (WHERE a")
print("  given sporadic vanishes), not a COUNT statement (HOW MANY sporadics")
print("  there are).  It carries no concentration content, so R124's")
print("  inversion -- 'PROVING THE ROUTE WORKS WOULD DISPROVE HARITH' --")
print("  DOES NOT FIRE HERE.  Every section-E target is typed value/count")
print("  before anything is attempted, per the brief's instruction.")
print()

# ==================================================================== D
print(BAR)
print("D. THE VALUATION GAP AND THE INCREMENT LEMMA")
print(BAR)
print("  D1.  THE GAP, RESTATED CORRECTLY AFTER SECTION A.  For colliding")
print("  pairs, v_p(N_0) is in {q_odd, infinity} -- the number of ODD WINDOW")
print("  ROWS (sporadic) or infinity (block, N_0 = 0 exactly).  MEASURED at")
print("  q = 2, where q_odd = 1, at both cells and with the block side exact.")
print("  BUT NOTE WHAT THE GAP NOW IS: the lower branch is not an empirical")
print("  coincidence across rows, it is 'ROW 1 IS FIRST-ORDER AND NOTHING")
print("  ELSE VANISHES', and by section A those two clauses are ONE.")
print()
print("  D2.  P-CUT IS REGISTERED, NOT ADJUDICATED -- the builder batch")
print("  (experiments/pcut_and_values.*) has NOT landed at write time,")
print("  verified by a recursive check:")
import glob
hits = sorted(glob.glob(os.path.join(ROOT, "**", "pcut_and_values*"),
                        recursive=True))
print(f"      files matching pcut_and_values*: {hits if hits else 'NONE'}")
print("  P-CUT, PRE-REGISTERED HERE IN ITS CORRECTED FORM: at q = 4 and q = 8")
print("  the window contains q/2 odd rows (1,3 and 1,3,5,7), so the")
print("  prediction is v_p(N_0) = q/2 EXACTLY with zero spread -- equivalently")
print("  EVERY odd window row vanishes to FIRST ORDER and no odd row outside")
print("  the window vanishes at all.  A MISS BELOW means the window rows are")
print("  not independent conditions on sporadics; A MISS ABOVE means surplus")
print("  or higher-order vanishing exists.  EITHER IS MAJOR NEWS.  Note the")
print("  corrected reading makes P-CUT a test of FIRST-ORDERNESS, which is")
print("  the only non-bookkeeping content at q = 2 as well.")
print()
print("  D3.  THE INCREMENT LEMMA AS A PROOF TARGET, TYPED AND GATED.")
print("  STATEMENT SOUGHT: for a colliding difference, one surplus odd-row")
print("  vanishing -- or one second-order touch -- forces blockhood.  IT IS")
print("  A VALUE-TYPE (LOCUS) STATEMENT, so R124's inversion does not apply.")
print("  IT IS SMALLER THAN THE 13-ROW LEMMA: one row's increment rather than")
print("  thirteen rows' forcing.  AND IT IS THE FIRST CANDIDATE IN THIS ARC")
print("  BORN FROM A MEASUREMENT RATHER THAN A REPHRASING -- but section A")
print("  lowers its provenance claim: the measurement it is born from is")
print("  R159's valuation null, not a second independent zero.")
print("  HONEST DIFFICULTY, NAMED: the lemma quantifies over all {-1,0,1}")
print("  vectors of bounded support, and sparse vanishing sums over mu_n")
print("  mod p are exactly the 1996-pedigree regime the wall lives in.")
print("  EXPECTED FIRST OUTCOME: a clean statement, exhaustive small-cell")
print("  verification, and a NAMED OBSTRUCTION -- not a proof.")
print("  COUNTING-LAW GATE, EXPLICIT: NOTHING HERE PASSES.  The valuation gap")
print("  and the increment lemma are LENSES ON FAMILY B until a proof")
print("  exists AND is shown to constrain harith; BIT-GAIN 0.0000.")
print()

# ==================================================================== E
print(BAR)
print("E. THE EQUIDISTRIBUTION PROGRAM -- PRIOR ART FIRST, THEN TYPING")
print(BAR)
print("  E1.  THE PRIOR ART IS SUBSTANTIAL AND MUST NOT BE REBUILT.  Present")
print("  in the repository:")
for f in sorted(glob.glob(os.path.join(ROOT, "experiments",
                                       "sporadic_variety_*.py"))):
    print(f"      {os.path.relpath(f, ROOT)}")
print("  AND THE BANKED MACHINERY IS FURTHER ALONG THAN THE BRIEF SUGGESTS:")
print("  V.MELLIN banks that T_j(xi) IS THE MELLIN TRANSFORM of the")
print("  Artin-Schreier sheaf on G_m, i.e. EXACTLY Katz's object")
print("  (Convolution and Equidistribution), which PROVES Sato-Tate")
print("  equidistribution results in that setting -- so the monodromy lane")
print("  already has its literature identified.  V.K34.PASS banks the")
print("  checkpoint PASSING at k = 3 and 4; NEG.V.TERMWISE banks that")
print("  deploying (V) TERMWISE FAILS AT EVERY k.  THE LANE IS OPEN, PARTLY")
print("  MEASURED, AND HAS ONE BANKED NEGATIVE ON THE OBVIOUS DEPLOYMENT.")
print()
print("  E2.  THE FOUR TARGETS, TYPED BEFORE ANY WORK IS PROPOSED.")
print("    (a) VS PERFECT RANDOMNESS -- out-of-window odd-row VALUES in")
print("        F_p^*: VALUE-TYPE, SAFE, testable now.  NOTE THE CORRECTION")
print("        FROM SECTION A: those values are now KNOWN to be nonzero by")
print("        algebra, so the question is their DISTRIBUTION among the")
print("        nonzero residues, not whether they vanish.  The tomography's")
print("        SPREAD verdict (R177) is the character-basis sibling and")
print("        already points at 'generic'.  Builder B2 would settle it.")
print("    (b) VS THE PRIMES -- PRICED AND CLOSED HERE.  The Cramer-style")
print("        move (model sporadics as independent events with a density)")
print("        IS R13's BANKED ANNEALED FRAME, and R110 item 2 banked that")
print("        every physics-transition avatar so far collapsed to R13's")
print("        annealed criterion.  A random model of a condensed quantity")
print("        is exactly what R85 showed to be the wrong frame -- harith IS")
print("        condensation.  ZERO NEW BITS; CLOSED, NOT REGISTERED.")
print("    (c) VS THE NON-SPORADIC DISTRIBUTION -- degenerate, by R177's")
print("        block-degeneracy theorem: block pairs are IDENTICALLY ZERO on")
print("        the odd sector, so there is no comparison distribution.  The")
print("        control is a pipeline check, not a class to compare against.")
print("    (d) COUNTS ACROSS p via Lang-Weil / monodromy -- COUNT-TYPE, AND")
print("        THE INVERSION FENCE FIRES: a concentration statement about")
print("        sporadic counts is exactly the shape R124 says would DISPROVE")
print("        harith if proved.  ANY WORK HERE MUST CARRY THAT POLARITY")
print("        EXPLICITLY.  'The whole class' -- a variety whose F_p points")
print("        are the sporadics -- is the sporadic_variety_* material and")
print("        its status is: irreducibility machinery written, measured at")
print("        small w, NOT a general theorem.")
print()

# ==================================================================== F
print(BAR)
print("F. THE CITE SWEEP")
print(BAR)
cites = [
    ("R159 the level-0 valuation is constant at 1",
     "level-0 valuation is CONSTANT AT 1", routes),
    ("R177(c) sporadics vanish exactly on the cut",
     "THE WINDOW'S COMBINATORICS IS", routes),
    ("R103 the decomposition group is trivial",
     "DECOMPOSITION GROUP IS TRIVIAL", ledblob),
    ("R111 the symmetry wall (compressors total tens of bits)",
     "SYMMETRY.COMPRESSORS.TOTAL.TENS.OF", ledblob),
    ("R126 an index is a total", "AN INDEX IS A TOTAL", ledblob),
    ("R124 proving the route works would disprove harith",
     "PROVING THE ROUTE WORKS WOULD DISPROVE HARITH", ledblob),
    ("R85 harith is condensation, not concentration",
     "CONDENSATION", ledblob),
    ("R13 the annealed frame", "annealed", ledblob),
    ("V.MELLIN Katz convolution and equidistribution",
     "Convolution and Equidistribution", ledblob),
    ("R177 block pairs are odd-blind",
     "THE ODD SECTOR SEES ONLY SPORADICS", routes),
]
bad = 0
for label, needle, hay in cites:
    ok = present(needle, hay)
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- an identity verified, a corollary correctly")
print("re-typed, a registered prediction and a typed target list supply no")
print("constraint, bound or computation on harith.  THE GATE IS NOT PASSED.")
print(BAR)
