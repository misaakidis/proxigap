#!/usr/bin/env python3
"""R280 -- zeta + Ramanujan on the crystal.

  A  THE THEOREM-LEAK CHECK on R272's kernel (R279's rule, one round old):
     verdict NO LEAK -- the row already carries its proof; the name is added
  B  THE CLASSICAL FACTS, VERIFIED: Hoelder at 2-power modulus; the shell
     basis IS the Ramanujan-sum basis; the banked closed form re-derived
  C  THE NAMING SWEEP: fourth name on R70's three; rowEnergy and the
     even-row descent are NOT Ramanujan expansions
  D  THE TWO ZETAS (addendum sect. 2'): the substrate ring owns the Dedekind
     zeta; the census owns a finite excerpt; the 17-floor is a closed-point
     statement and R279 composes
  E  RAMANUJAN-PETERSSON: the naming is REFUSED against R89's and R137's
     actual verdicts (two brief errors, quoted)
  F  THE RH-REGISTER TABLE: not in R198, and refused on its own merits
  G  DECLINED LIST + pre-refusals
"""

import json
import math
import os
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<58} got={str(got):<14} want={str(want):<14} "
          f"CONSISTENT={got == want}")


R272 = ("THE.D2.CONNES.DISTANCE.IS.A.FUNCTION.OF.V2.ALONE.AND.WHAT.IS."
        "MEASURED.IS.FAITHFULNESS.NOT.DISCOVERY")
R89 = ("THE.HALF.IN.P.TO.THE.Q.OVER.TWO.IS.A.PRIME.COUNT.THE.WEIL.ANALOGY."
       "INVERTS.AND.THE.PLACE.SELECTION.LAW")
R137 = ("A.TREE.HAS.NO.IHARA.ZETA.THE.CRYSTAL.GRAPH.IS.NOT.RAMANUJAN.AND."
        "MIXING.CANNOT.CERTIFY.A.ZERO")
R247 = ("THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS."
        "LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE")
R279row = ("THE.UNIT.PART.STRUCTURE.DIES.ON.THE.P.CONDITIONED.NULL.AND.THE."
           "TWO.POWER.FLOOR.IS.A.THEOREM.AT.SEVENTEEN")

# ---------------------------------------------------------------------------
rule("A  THE THEOREM-LEAK CHECK (R279's rule) -- verdict: NO LEAK")

print("  THE BRIEF: 'the measured law -- |c(u)| a function of v_2(u) ALONE --")
print("  is [OK] a KNOWN property ... re-grade the v_2-dependence derived-")
print("  not-measured'.  CONSULTED, R272's row as banked:")
row("R272 carries the unit-symmetry PROOF in-row",
    "proved, then independently re-measured" in st(R272), True)
row("R272: 'c(au) = c(u)' (the invariance) proved there",
    "c(au) = c(u)" in st(R272), True)
row("R272: the closed form RE-DERIVED INDEPENDENTLY there",
    "RE-DERIVED INDEPENDENTLY HERE from the definition" in st(R272), True)
row("R272: kernel identified as Ramanujan sums there already",
    "Ramanujan sum of 2-power modulus" in st(R272), True)
print()
print("  VERDICT: NO R279-TYPE LEAK EXISTS TO FIX.  The R279 pattern is a")
print("  theorem presented AS measured structure; R272's row presents the")
print("  v_2-law WITH its proof (unit symmetry) and the closed form WITH its")
print("  derivation, and already names the Ramanujan sums.  THE BRIEF'S")
print("  PHRASE 'the measured law' MISDESCRIBES THE ROW -- the law was banked")
print("  proved; what was measured is the FAITHFULNESS verdict and the")
print("  certified distances, exactly as the row's own headline says.  What")
print("  this round can add is only the ESTABLISHED-THEORY NAME (Hoelder /")
print("  von Sterneck) and the classical identity behind the shell basis --")
print("  section B verifies both.  No re-grade is needed or performed.")

# ---------------------------------------------------------------------------
rule("B  THE CLASSICAL FACTS, VERIFIED EXACTLY")


def ram(q, u):
    """Ramanujan sum c_q(u), exactly, by direct summation over units mod q."""
    tot = 0
    for a in range(1, q + 1):
        if math.gcd(a, q) == 1:
            ang = 2 * math.pi * a * u / q
            tot += complex(math.cos(ang), math.sin(ang))
    return round(tot.real)


def hoelder_2pow(k, u):
    """Hoelder's closed form at q = 2^k: c depends on v_2(u) only."""
    if k == 0:
        return 1
    v2 = 0
    x = u
    while x and x % 2 == 0:
        x //= 2
        v2 += 1
    if u == 0:
        v2 = 10 ** 9
    if v2 >= k:
        return 2 ** (k - 1)            # phi(2^k)
    if v2 == k - 1:
        return -2 ** (k - 1)           # mu(2) * phi(2^k)/phi(2)
    return 0


print("  B1  HOELDER AT 2-POWER MODULUS -- c_{2^k}(u) is a function of v_2(u)")
print("      alone: 2^{k-1} if v_2 >= k, -2^{k-1} if v_2 = k-1, 0 otherwise.")
bad = 0
for k in range(1, 7):
    q = 2 ** k
    for u in range(0, 2 * q):
        if ram(q, u) != hoelder_2pow(k, u):
            bad += 1
row("  Hoelder verified against direct summation, k = 1..6, all u", bad, 0)

print()
print("  B2  THE SHELL BASIS IS THE RAMANUJAN-SUM BASIS: the shell-j exponent")
print("      sum equals c_{n/2^j}(u), i.e. sum over {r : v_2(r) = j} of")
print("      omega^{ru} = c_{n/2^j}(u), at n = 16 and 32, all u, all shells.")
bad = 0
for n in (16, 32):
    v = n.bit_length() - 1
    for j in range(v):
        for u in range(n):
            s_ = 0j
            for r_ in range(1, n):
                rv = 0
                x = r_
                while x % 2 == 0:
                    x //= 2
                    rv += 1
                if rv == j:
                    ang = 2 * math.pi * r_ * u / n
                    s_ += complex(math.cos(ang), math.sin(ang))
            if round(s_.real) != ram(n >> j, u) or abs(s_.imag) > 1e-9:
                bad += 1
row("  shell-sum = Ramanujan-sum identity, n in {16,32}", bad, 0)

print()
print("  B3  THE BANKED CLOSED FORM RE-DERIVED FROM HOELDER.  The builder's")
print("      kernel is c(u) = (1/n)[sum_j 2^{-j} c_{n/2^j}(u) + DC], and")
print("      substituting Hoelder and summing the geometric series gives")
print("      |c(u)| = (4^{v_2(u)+1} - 1)/(3 n^2) off-diagonal -- R272's")
print("      banked form, now derived from the classical identity:")
bad = 0
for n in (16, 32):
    v = n.bit_length() - 1
    for u in range(1, n):
        tot = sum(F(1, 2 ** j) * hoelder_2pow(v - j, u) for j in range(v))
        tot = (tot + F(1, n)) / n      # gcd DC convention
        v2 = 0
        x = u
        while x % 2 == 0:
            x //= 2
            v2 += 1
        want = F(4 ** (v2 + 1) - 1, 3 * n * n)
        if abs(tot) != want:
            bad += 1
row("  |c(u)| = (4^{v2+1}-1)/(3n^2) from Hoelder, n in {16,32}", bad, 0)
print("      (the 4^j geometric sum: sum_{j<=v2} 4^j = (4^{v2+1}-1)/3 -- the")
print("       banked numerator IS the geometric series of shell weights)")

# ---------------------------------------------------------------------------
rule("C  THE NAMING SWEEP")

print("  R70's banked line: 'spectral = Galois = radial is ONE decomposition")
print("  with three names' (quoted inside R167c).  B2 adds the FOURTH NAME:")
row("R70's three-names line is banked",
    "spectral = Galois = radial is ONE decomposition" in json.dumps(L), True)
print("  THE RAMANUJAN-SUM BASIS -- the shell-indicator functions ARE the")
print("  Ramanujan sums c_{2^m} at 2-power modulus, and the import that makes")
print("  the name worth having is HOELDER'S CLOSED FORM, now available at")
print("  every shell computation.  NAMING AT R211's FENCE: it organizes (a")
print("  closed form attaches to a banked basis), it predicts nothing new,")
print("  and it is graded VOCABULARY-WITH-ONE-IMPORT, not a result.")
print()
print("  THE REST OF THE SWEEP, ONE LINE EACH:")
print("   rowEnergy = 2t exactly -- Parseval on unit-modulus rows, no c_q")
print("     grouping anywhere; NOT a Ramanujan expansion.")
print("   the even-row descent (Ghat(r) = Shat(2r)/2) -- decimation, one")
print("     row to one row; NOT a Ramanujan expansion.")
print("   the shell DECOMPOSITION itself -- IS the c_q basis (B2); this is")
print("     the naming row's whole content, once.")

# ---------------------------------------------------------------------------
rule("D  THE TWO ZETAS (addendum) -- and the R279 composition")

print("  D1  THE SUBSTRATE RING OWNS THE INFINITE ZETA, AND R97 ALREADY USES")
print("      IT: R97's residue package is zeta_K = zeta * prod L(s,chi) with")
print("      the residue at s = 1 carrying h.R -- the Dedekind zeta of")
print("      Q(zeta_n), on the nose.  The addendum's composition is a CITE.")
row("R97's machinery is in ROUTES (zeta_K = zeta * prod L)",
    "zeta_K = zeta * prod_{chi != 1} L(s,chi)" in routes, True)
print()
print("  D2  THE CENSUS OWNS A FINITE EXCERPT.  D(s) = sum_p N(p) p^{-s} is")
print("      a DIRICHLET POLYNOMIAL: N(p) = 0 necessarily beyond the largest")
print("      prime factor of R247's fixed list (the cutoff theorem), so the")
print("      sum is finite BY THEOREM, entire, and HAS NO POLE AT s = 1 --")
print("      an absence WITH REASON: a finite sum has no pole to carry a")
print("      residue, so the class-number data lives on zeta_K and NOWHERE")
print("      in the census.  TYPE: defining D(s) is a NAMING on a banked")
print("      coefficient list (the ledger IS the coefficients); no new")
print("      object, no analytic content, and NO zero-structure claim of any")
print("      kind is licensed -- both pre-refusals in G.")
row("R247's cutoff theorem is banked",
    "NECESSARILY" in st(R247) or "N(p) = 0" in st(R247), True)
print()
print("  D3  THE R279 COMPOSITION, AND IT IS REAL: ord_n(l) IS THE RESIDUE")
print("      DEGREE.  Classical: an odd prime l is unramified in Q(zeta_n)")
print("      with residue degree f = ord_n(l), so the closed points of")
print("      Spec Z[zeta_16] above l have norm l^{ord_16(l)} -- R279's")
print("      '17-floor' is exactly THE SMALLEST ODD CLOSED-POINT NORM:")
best = None
for l in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
    d = 1
    x = l % 16
    while x != 1:
        x = (x * l) % 16
        d += 1
    val = l ** d
    if best is None or val < best[0]:
        best = (val, l, d)
row("  min over odd l of l^{ord_16(l)} (= min odd closed-point norm)",
    best[0], 17)
print(f"      attained at l = {best[1]}, f = {best[2]} -- so R279's floor is")
print("      a statement about the closed points of Spec Z[zeta_16], and the")
print("      two rounds compose: THE LEDGER READS DIVISIBILITY BY SMALL")
print("      CLOSED POINTS, WHICH IS EXACTLY THE EULER DATA zeta_K ENCODES")
print("      WHOLESALE.  The excerpt framing types cleanly.")
print()
print("  D4  BASEL (addendum sect. 2''), THE ONE-SENTENCE TEST: 'zeta(2) =")
print("      pi^2/6 is a special value of zeta priced at the RENDERED place")
print("      (R130's rendering-price row), and h.R is the residue special")
print("      value of zeta_K at the SUBSTRATE ring (R97)' -- one sentence,")
print("      every clause a cite, no new object.  IT TYPES, and it is banked")
print("      AS AN ANNOTATION inside the excerpt row, not as a row: R254's")
print("      sort blocked pattern-merges at two instances, and 'special")
print("      values live one per place' is a SIGN-OF-SHAPE, not a family")
print("      member.  The finite Basel sum's own row is untouched:")
row("  FINITE.BASEL row banked (sum x^-2 = 0 over F_p*, p > 3)",
    "FINITE.BASEL.VANISHES.AND.THE.TRICHOTOMY.MUST.CLASSIFY.BY.PROVENANCE."
    "NOT.ALGEBRAIC.TYPE" in L, True)

# ---------------------------------------------------------------------------
rule("E  RAMANUJAN-PETERSSON -- the naming is REFUSED, on the rows' own text")

print("  THE BRIEF: 'R89 banked the critical-line avatar as square-root")
print("  cancellation (exponent 1/2)' and 'the bridge may be real at the")
print("  graph place'.  BOTH CITATIONS FAIL AGAINST THE BANKED TEXT:")
row("R89: the 1/2 avatar is KILLED ('COUNTING NUMEROLOGY')",
    "COUNTING NUMEROLOGY [KILLED as a self-dual axis]" in st(R89), True)
row("R89: cancellation is an IDENTITY the crystal already has",
    "it is what we ALREADY HAVE" in st(R89), True)
row("R137: a tree has NO Ihara zeta (Euler product EMPTY)",
    "zeta_tree(u) = 1 IDENTICALLY" in st(R137), True)
row("R137: graph-RH is VACUOUSLY TRUE on the tower",
    "VACUOUSLY TRUE ON THE TOWER AND COMPUTES NOTHING" in st(R137), True)
row("R137: the Cayley graph is Ramanujan AT n = 8 ONLY",
    "RAMANUJAN AT n = 8 ONLY" in st(R137), True)
row("R137: the gap closes like 1/n^2 (flat objects don't expand)",
    "SPECTRAL GAP CLOSES LIKE 1/n^2" in st(R137)
    or "1/n^2" in st(R137), True)
print()
print("  ADJUDICATION.  There is NO 'R89 avatar' awaiting a name: R89 KILLED")
print("  the critical-line reading (the 1/2 is a VALUATION, a prime count --")
print("  category error, third instance) and banked square-root cancellation")
print("  as a PARSEVAL IDENTITY -- 'not what harith needs; what we already")
print("  have'.  Naming an identity after a purity CONJECTURE/THEOREM would")
print("  reverse its epistemic sign.  And at the graph place the bridge has")
print("  nothing to land on: the Ihara zeta is trivial on the tower and the")
print("  corpus's one honest 3-regular graph FAILS Ramanujan at every")
print("  n >= 16, with a banked cause.  THE PARENT NAME IS REFUSED UNDER")
print("  R211 -- it organizes nothing and misleads twice.  COSTUME #8 IS")
print("  CONFIRMED, NOT RISKED: shared word 'Ramanujan', two theorems, two")
print("  places, no bridge.  One line stands, at [OK]-vocabulary grade: the")
print("  established name FOR THE SHAPE 'square-root cancellation' is")
print("  Ramanujan-Petersson purity, and the crystal's instance of the shape")
print("  is an identity, which is precisely why the name does not attach.")

# ---------------------------------------------------------------------------
rule("F  THE RH-REGISTER TABLE -- not in R198, and refused on its merits")

print("  R198's five registers ARE checked first, per the brief:")
row("R198's registers: arithmetic/algebraic/geometric/local-global/",
    "STATISTICAL-MECHANICAL" in routes, True)
print("  They are COSTUMES OF HARITH -- not an RH-shaped-content table, so")
print("  the proposed table is NOT already banked.  BUT IT IS REFUSED ANYWAY,")
print("  BECAUSE TWO OF ITS THREE ROWS MISDESCRIBE THEIR OWN CONTENTS:")
print("    'GRAPH: theorem (R137)' -- what R137 banks is VACUOUSLY TRUE on a")
print("      zeta that is identically 1, plus a Cayley graph that FAILS the")
print("      Ramanujan property; calling that 'theorem' launders a vacuity.")
print("    'OPEN: harith's critical-line costume' -- R89 KILLED the costume;")
print("      harith is open, its critical-line READING is not.")
print("    'STRUCTURAL: R125' -- the one honest row, with R125's own fence")
print("      (the self-dual shell exists only at even v).")
print("  THE HONEST RESIDUE IS ONE SENTENCE, RECORDED HERE AND NOT AS A ROW:")
print("  RH-shaped content in this corpus is vacuous at the graph place,")
print("  half-scoped structure at the xi place, and a KILLED reading at")
print("  harith -- there is no RH register in which harith is 'the open")
print("  case', and no consolidation exists to make.")

# ---------------------------------------------------------------------------
rule("G  DECLINED, ONE LINE EACH; PRE-REFUSALS")

print("   1/pi series as rendering prices: DECLINED -- ornament without a")
print("     mechanism; R130's fence governs.")
print("   tau-congruences vs admissibility congruences: DECLINED -- shared")
print("     word 'congruence' only; resemblance inadmissible.")
print("   zeta universality: DECLINED -- R88 owns it; nothing to add.")
print("   Riemann-zeros numerology: DECLINED -- no object, no route.")
print("   16*sqrt(pi) / R61: not reopened; its verdict stands as banked.")
print()
print("  PRE-REFUSED, COUNTING LAW AT FULL STRENGTH (prize-adjacent):")
print("   'zeros of D(s) <-> harith' -- a Dirichlet polynomial has zeros and")
print("     nothing licenses an RH question about them; ANY such link is a")
print("     route and dies at the gate.  ZERO BITS.")
print("   'GRH for zeta_{Q(zeta_n)} <-> harith' -- same refusal one level up:")
print("     the substrate ring's zeta has a genuine RH (GRH) and it is NOT")
print("     this program's question; no round may route through it.")
print()
print("  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
