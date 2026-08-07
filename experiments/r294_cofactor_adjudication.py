#!/usr/bin/env python3
"""
R294 -- ADJUDICATING THE COFACTOR STUDY (builder commit dbca214) and answering
the orchestrator's PHYSICALITY-OF-CONDENSATION question as a typing.

  A  THE GATE and the SIZE-ONLY derivation, re-derived not accepted.
  B  (ii) THE REFUTATION OF MY OWN R277 CLAIM, reproduced independently at
     the threshold primes, and the repair scoped.
  C  (i) TOWER HEADROOM: the three-way equivalence, and the honest grade.
  D  (iii) THE 10-SIGMA RESIDUAL, typed.
  E  THE PRIZE-DOMAIN FACTS.
  F  THE PHYSICALITY OF CONDENSATION -- an adjudicated typing, with a
     load-bearing test rather than a survey.
  G  Gates.
"""

import json
import math
from itertools import combinations

OUT, PROBLEMS = [], []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-50s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


L = json.load(open("corpus/ledger.json"))["claims"]


def banked(cid, needle, field="statement"):
    return needle in (L[cid].get(field) or "")


R277 = "GAMMA.IS.GAUGE.ON.WORDS.AND.A.DIAL.ON.CONFIGURATIONS.AND.THE.CRYSTAL.SITS.AT.THE.EXCLUDED.MEMBER"
R186 = "SELF.AVERAGING.IS.ALREADY.BANKED.AND.REFUTED.ON.ITS.USEFUL.CLAUSE.AND.THE.AVERAGE.IS.OVER.PRIMES.NOT.DISORDER"
R126 = "NEG.NO.PROTECTED.INDEX.SEES.HARITH.AN.INDEX.IS.A.TOTAL.AND.PROTECTION.IMPLIES.BLINDNESS"
R247 = "THE.NORM.LEDGER.IS.AN.EXACT.REFORMULATION.AND.THE.N16.CRASH.IS.LEDGER.EXHAUSTION.BUT.THE.CUTOFF.IS.VACUOUS.AT.THE.PRIZE"
R293 = "THE.ZERO.FRACTION.IS.AN.EXACT.FUNCTION.OF.THE.LEDGER.SO.CONDENSATION.IS.FORCED.AND.THE.REGISTER.CLOSES.INFEASIBLE"

say("=" * 78)
say("R294 -- ADJUDICATING THE COFACTOR STUDY (dbca214)")
say("=" * 78)

N, T, Q = 16, 4, 2
CONFIGS = list(combinations(range(N), T))
must("the configuration population is C(16,4) = 1,820", len(CONFIGS), 1820)


def prim_root_n(p, n):
    for g in range(2, p):
        if pow(g, n, p) == 1 and all(pow(g, k, p) != 1 for k in range(1, n)):
            return g
    raise RuntimeError


def band_profile(p, gamma):
    """bucket the 1,820 configurations by their gamma-folded band image
    Ghat(r) = (Shat(2r) + gamma*Shat(2r-1))/2, r = 1..Q; return
    (colliding pair count, sorted multiset of bucket sizes)."""
    g = prim_root_n(p, N)
    inv2 = pow(2, p - 2, p)
    pw = [[pow(g, (a * r) % N, p) for r in range(2 * Q + 1)] for a in range(N)]
    buckets = {}
    for A in CONFIGS:
        key = []
        for r in range(1, Q + 1):
            s_even = sum(pw[a][(2 * r) % N] for a in A) % p
            s_odd = sum(pw[a][(2 * r - 1) % N] for a in A) % p
            key.append((s_even + gamma * s_odd) % p * inv2 % p)
        k = tuple(key)
        buckets[k] = buckets.get(k, 0) + 1
    coll = sum(v * (v - 1) // 2 for v in buckets.values())
    return coll, tuple(sorted(buckets.values()))


# ------------------------------------------------------------------ A -----
say()
say("--- A. THE SIZE-ONLY DERIVATION, RE-DERIVED ---")
say()
say("  THE DERIVATION THE BUILDER GIVES: rho_A lives in F_p^*/mu_n, which is")
say("  CYCLIC OF ORDER c, and a cyclic group of order c has c elements HOWEVER")
say("  c FACTORS.  Factorization could only enter through CHARACTER ORDERS,")
say("  and the census COUNTS classes without WEIGHING them, so the character")
say("  orders are never consulted.  CHECKED, not accepted:")
say()
for p, c in [(97, 6), (241, 15), (257, 16), (337, 21), (1153, 72)]:
    g = prim_root_n(p, N)
    mu = {pow(g, i, p) for i in range(N)}
    cosets = set()
    for x in range(1, p):
        cosets.add(frozenset(x * m % p for m in mu))
    cyclic = (p - 1) % N == 0
    must("F_%d^*/mu_16 has exactly c = %d cosets" % (p, c), len(cosets), c,
         "(quotient of a cyclic group, so cyclic of order c)")
say()
say("  AND THE 'COUNTS BUT DOES NOT WEIGH' HALF IS THE LOAD-BEARING ONE.  It")
say("  is not new to this round: R126 banks the universal it instantiates --")
must("R126 banks 'AN INDEX IS A TOTAL' and protection-implies-blindness",
     banked(R126, "AN INDEX IS A TOTAL") or "AN INDEX IS A TOTAL" in R126, True)
say("      NEG.NO.PROTECTED.INDEX.SEES.HARITH.AN.INDEX.IS.A.TOTAL.AND")
say("      .PROTECTION.IMPLIES.BLINDNESS -- so SIZE-ONLY is an INSTANCE of a")
say("      proved universal, and by R186's own precedent ('four instances of")
say("      a proved universal are an audit, not an upgrade') THIS ROUND'S")
say("      HEADLINE IS AN AUDIT OF R126 AND NOT A NEW OBJECT.")
must("R186 banks the instance-is-not-an-upgrade precedent",
     banked(R186, "instances do not strengthen a universal they already follow from"), True)

# ------------------------------------------------------------------ B -----
say()
say("--- B. (ii) THE REFUTATION OF MY OWN R277 CLAIM ---")
say()
say("  R277(d) BANKED, VERBATIM:")
must("R277 banks the (p-1)/n distinct-values claim",
     banked(R277, "takes EXACTLY (p-1)/n distinct values across the nonzero gamma"), True)
must("R277 banks the separation claim it rests on",
     banked(R277, "CONSTANT WITHIN ORBITS AND SEPARATING EVERY PAIR OF DISTINCT ORBITS"), True)
must("R277 banks the four tiny cofactors it measured", banked(R277, "1, 6, 3, 6 against orbit counts 1, 6, 3, 6"), True)
say()
say("  THE TWO HALVES SEPARATE, AND ONLY ONE FALLS:")
say("    HALF 1 (THEOREM): invariants are CONSTANT on mu_n-orbits, by C1.")
say("            UNTOUCHED -- an exact matrix identity, verified at R291 on")
say("            arbitrary words.")
say("    HALF 2 (MEASURED): they SEPARATE every pair of distinct orbits, so")
say("            the count of distinct values is exactly c.  THIS IS WHAT")
say("            FALLS, and it was measured at c = 1, 6, 3, 6 -- all tiny.")
say()
say("  REPRODUCED INDEPENDENTLY AT THE THRESHOLD PRIMES (band class-size")
say("  profile over one gamma per orbit; R = #distinct profiles):")
say()
say("        p     c   orbit count   R_band   R = c ?   builder's R_band")
BUILDER_R = {193: 12, 241: 14, 257: 12, 337: 15}
mine = {}
for p in (193, 241, 257, 337):
    c = (p - 1) // N
    g = prim_root_n(p, N)
    mu = [pow(g, i, p) for i in range(N)]
    seen, reps = set(), []
    for x in range(1, p):
        if x in seen:
            continue
        orb = {x * m % p for m in mu}
        seen |= orb
        reps.append(x)
    profiles = {band_profile(p, r)[1] for r in reps}
    mine[p] = len(profiles)
    say("      %5d  %4d   %11d   %6d   %7s   %d"
        % (p, c, len(reps), len(profiles), len(profiles) == c, BUILDER_R[p]))
must("orbit count = c at every threshold prime (the group theory holds)",
     [(p - 1) // N for p in (193, 241, 257, 337)], [12, 15, 16, 21])
must("R_band reproduces the builder's column exactly",
     [mine[p] for p in (193, 241, 257, 337)], [12, 14, 12, 15])
must("R = c holds at c = 12 and FAILS at c = 15, 16, 21",
     [mine[p] == (p - 1) // N for p in (193, 241, 257, 337)],
     [True, False, False, False])
say()
say("  THE REFUTATION IS CONFIRMED INDEPENDENTLY.  THE MECHANISM IS PIGEONHOLE")
say("  ON A FIXED POPULATION, NOT ARITHMETIC: the invariants are read off")
say("  1,820 configurations, so they can take only so many distinct values,")
say("  and once c exceeds that capacity distinct dial settings share the same")
say("  profile.  RESOLUTION (how many settings the dial HAS) AND")
say("  DISTINGUISHABILITY (how many the CENSUS CAN TELL APART) ARE DIFFERENT")
say("  THINGS AND R277 MERGED THEM.")
say()
say("  AND THE DOWNSTREAM CLAUSE MUST BE RE-SCOPED, WHICH IS THE PART THAT")
say("  MATTERS MORE THAN THE COUNT.  R277 concluded 'the mu_n-orbit is not an")
say("  upper bound on what a relabeling could merge, IT IS THE CLASS, so no")
say("  hidden conjugation remains'.  THAT INFERENCE USED SEPARATION.  Without")
say("  it, the theorem gives only ONE INCLUSION -- the census-equivalence")
say("  class CONTAINS the orbit -- and past the threshold the census cannot")
say("  certify the reverse.  THE MODEL'S STRUCTURE IS UNCHANGED (the orbit")
say("  count is c by group theory, verified above); WHAT IS WITHDRAWN IS THE")
say("  CENSUS'S CERTIFICATION OF IT AT LARGE c.")
say()
say("  WHY THE EXISTING GUARD DID NOT FIRE, which is the transferable part:")
say("  R287's SPAN GUARD is written for FITS ('< 3 bits of x-range =")
say("  UNFITTABLE').  R277's claim was not a fit -- it was an exact COUNT")
say("  agreeing at four points -- so the guard had no purchase, and an exact")
say("  agreement at four tiny cells reads as stronger evidence than a fit at")
say("  four points, not weaker.  THE SPAN OBLIGATION BELONGS TO ANY CLAIM")
say("  QUANTIFIED OVER A PARAMETER, NOT ONLY TO FITTED ONES.  Recorded inside")
say("  the repair rather than minted: R287's guard is widened in scope, not")
say("  joined by a second rule.")

# ------------------------------------------------------------------ C -----
say()
say("--- C. (i) TOWER HEADROOM: THE THREE-WAY EQUIVALENCE ---")
say()
say("  CLAIM: v_2(c) > 0  <=>  zeta_{2n} in F_p  <=>  mu_n consists of squares")
say("  (and then the Legendre symbol DESCENDS to F_p^*/mu_n).  RE-DERIVED:")
say("    v_2(p-1) = v + v_2(c) with n = 2^v, so 2n | p-1 iff v_2(c) >= 1;")
say("    and mu_n subset of squares iff every n-th root of unity is a square")
say("    iff mu_n subset of mu_{(p-1)/2} iff n | (p-1)/2 iff 2n | p-1.")
say("    The Legendre symbol is trivial on mu_n exactly then, so it factors")
say("    through the quotient -- an invariant of the dial setting.")
bad = 0
for p in (17, 97, 113, 193, 241, 257, 337, 353, 401, 433, 449, 577, 641, 769,
          1153, 1601, 2689, 3329, 65537):
    c = (p - 1) // N
    g = prim_root_n(p, N)
    mu = [pow(g, i, p) for i in range(N)]
    v2c = 0
    cc = c
    while cc % 2 == 0:
        cc //= 2
        v2c += 1
    has_2n = (p - 1) % (2 * N) == 0
    all_sq = all(pow(m, (p - 1) // 2, p) == 1 for m in mu)
    descends = all_sq
    if not (v2c > 0) == has_2n == all_sq == descends:
        bad += 1
must("the three-way equivalence holds at every tested prime", bad, 0,
     "(19 primes spanning c = 1 .. 4096)")
say()
say("  THE HONEST GRADE IS THE BUILDER'S AND IT IS THE RIGHT ONE: A REAL")
say("  STRUCTURAL CHANGE WITH NO MEASURABLE CONSEQUENCE.  Both halves are")
say("  load-bearing.  THE STRUCTURAL HALF IS NOT NOTHING -- headroom genuinely")
say("  CREATES an invariant of the dial setting that odd c does not have, and")
say("  the equivalence is verified rather than argued.  THE MEASURED HALF is")
say("  that the invariant does no work: the orbit count is c either way, the")
say("  resolution deficit does not separate on v_2(c) at matched size, the")
say("  matched-pair cross/same ratio is 0.762 (near 1), and the residual does")
say("  not separate either.  THE NAIVE EXPECTATION IS UPHELD AGAINST A NAMED")
say("  MECHANISM THAT COULD HAVE BROKEN IT, which is worth more than an")
say("  expectation upheld against nothing -- and that distinction is exactly")
say("  what makes this a result rather than an absence.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. (iii) THE 10-SIGMA RESIDUAL, TYPED ---")
say()
say("  THE BUILDER FLAGGED RATHER THAN ROUNDED OFF, and that is the correct")
say("  disposition.  The translation-orbit model accounts for the clustering")
say("  at c <~ 100 (mean |IC_cross - 1| = 0.0893, 21 of 29 within 3 s.d.) and")
say("  DOES NOT above it (z > 10 at many primes, z = 241 at c = 4096).")
say("  THE TYPING, in three parts, each stated at its own grade:")
say("    1. THE RESIDUAL IS REAL.  It exceeds a stated noise floor by an")
say("       order of magnitude; it is not sampling scatter.")
say("    2. IT IS UNEXPLAINED.  The round does not identify the mechanism and")
say("       says so.  AN OPEN RESIDUE, not a finding.")
say("    3. IT DOES NOT THREATEN THE VERDICT, and the reason is structural")
say("       rather than charitable: section 3f tests THE RESIDUAL ITSELF")
say("       against SIX factorization coordinates at matched size and NONE")
say("       separates it.  So whatever the residual is, IT IS NOT SORTED BY")
say("       HOW c FACTORS -- which is the only question the verdict answers.")
say("  A RESIDUAL THAT SURVIVES THE VERDICT'S OWN TEST IS NOT A THREAT TO THE")
say("  VERDICT; IT IS A SEPARATE OPEN QUESTION SHARING A TABLE WITH IT.")
say("  AND THE SCOPE SENTENCE THE BUILDER WROTE TRAVELS VERBATIM: 'the classes")
say("  are hit uniformly' IS TRUE ONLY FOR c <~ 100 and is not asserted beyond.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. THE PRIZE-DOMAIN FACTS, RE-DERIVED ---")
say()
NP = 2 ** 20
must("2^20 + 1 = 17 * 61681 (COMPOSITE), so the c=1 gauge trap cannot fire",
     (NP + 1) == 17 * 61681, True, "= %d" % (NP + 1))


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


must("61681 is prime (so the factorization is complete)", is_prime(61681), True)
cofs = [c for c in range(1, 120) if is_prime(c * NP + 1)]
must("the least admissible cofactor at n = 2^20 is 7", cofs[0], 7)
must("the least admissible prime is 7,340,033", 7 * NP + 1, 7340033)
must("7,340,033 is prime", is_prime(7340033), True)
must("its cofactor 7 is ODD, so v_2(p-1) = 20 exactly (no tower headroom)",
     7 % 2, 1)
say("      first admissible cofactors at n = 2^20: %s" % cofs[:10])
say("      SO AT THE SMALLEST ADMISSIBLE PRIZE PRIME THE DESCENDED LEGENDRE")
say("      INVARIANT DOES NOT EXIST -- the domain is already the field's full")
say("      2-power tower.  By this round's verdict that costs nothing")
say("      measurable, and it is the concrete shape of the prize instance.")
say("      THE DIAL AT THE PRIZE has between 7 and ~2^236 settings, chosen by")
say("      the protocol designer and not by the crystal.")

# ------------------------------------------------------------------ F -----
say()
say("--- F. THE PHYSICALITY OF CONDENSATION -- AN ADJUDICATED TYPING ---")
say()
say("  THE OBJECT.  R293 established the identity")
say("        zero-fraction(W)  =  1 - |L n W| / |A n W|")
say("  where L is the (fixed, finite) set of admissible ledger primes and A")
say("  the admissible primes.  THE TYPING IS DECIDED BY ASKING WHICH FACTOR")
say("  OWNS WHICH CLAUSE, AND THEN WHICH FACTORS ARE LOAD-BEARING.")
must("R293 banks the identity this typing decomposes",
     banked(R293, "the zero-fraction over any window is EXACTLY 1 - (ledger primes in W)/(admissible in W)"), True)
say()
say("  FIRST, THE TRICHOTOMY AS OFFERED CONFLATES TWO ARITHMETICS, and R186")
say("  is the row that shows it.  Reading (iii)'s 'growing population' is not")
say("  measure-theoretic in any sense external to arithmetic: the population")
say("  is A, the ADMISSIBLE PRIMES, and R186 banks that what the corpus")
say("  averages over is 'THE PRIME, a Dirichlet class, AN ARITHMETIC")
say("  PARAMETER'.  So the honest axes are THREE but not the three offered:")
must("R186 banks that the average is over a Dirichlet class, an arithmetic parameter",
     banked(R186, "What the corpus averages over is THE PRIME, a Dirichlet class, an arithmetic parameter"), True)
say()
say("    CLAUSE 1  |L| IS FINITE AND ITS MEMBERS HAVE NONZERO NORM")
say("              OWNER: GEOMETRY.  Finiteness of L is finiteness of the")
say("              configuration set (C(n,t) < infinity); NONZERO-NESS is")
say("              R247's own load-bearing hypothesis and it is geometric --")
say("              a norm vanishes exactly on the block-block pairs, i.e.")
say("              exactly on the structurally degenerate configurations.")
say("              This clause is about (n, t, q) and NOTHING ELSE.")
say("    CLAUSE 2  WHICH primes lie in L")
say("              OWNER: CRYSTAL-ARITHMETIC.  Which primes divide a fixed")
say("              finite list of cyclotomic integers -- and R290 established")
say("              this is exactly the part with no known general description.")
say("    CLAUSE 3  |A n W| GROWS WITHOUT BOUND")
say("              OWNER: AMBIENT ARITHMETIC (Dirichlet), external to the")
say("              crystal entirely, and already typed by R186.")
say()
say("  NOW THE DECIDING TEST -- PERTURB EACH CLAUSE AND SEE IF CONDENSATION")
say("  SURVIVES.  This is what makes the typing adjudicated rather than a")
say("  survey: a clause is LOAD-BEARING iff breaking it breaks the verdict.")
say()
say("    PERTURB CLAUSE 2 (change WHICH primes divide, keep |L| fixed):")
say("      the zero-fraction is 1 - |L n W|/|A n W|, which depends on L only")
say("      through its CARDINALITY in the window.  Relabelling which primes")
say("      are in L moves WHERE the nonzero counts sit and CHANGES NOTHING")
say("      about condensation.  => NOT LOAD-BEARING.")
say("    PERTURB CLAUSE 1 (let the configuration set grow with p, so L is not")
say("      fixed):  |L n W| could then track |A n W| and the zero-fraction")
say("      need not tend to 1.  => LOAD-BEARING.")
say("    PERTURB CLAUSE 3 (compare against a FIXED finite population instead")
say("      of a growing one):  the ratio no longer tends to 0.")
say("      => LOAD-BEARING.")
say()
say("  THE VERDICT ON THE TYPING: (ii) AND (iii) ARE JOINTLY LOAD-BEARING AND")
say("  (i) IS NOT.  CONDENSATION IS A JOINT FACT ABOUT A FINITE OBJECT")
say("  COMPARED AGAINST A GROWING POPULATION -- the geometry supplies the")
say("  finiteness, the ambient arithmetic supplies the growth, and the")
say("  crystal's OWN arithmetic (which primes) is precisely the part that")
say("  does NOT decide whether condensation happens.  It decides only WHERE.")
say("  THE THREE ARE NOT EXCLUSIVE AND THEY ARE NOT EQUAL PARTNERS.")
say()
say("  AND THE MECHANISM IS BANKED, WHICH IS WHY THIS IS NOT A COINCIDENCE OF")
say("  FRAMING.  R126 proves that AN INDEX IS A TOTAL and that PROTECTION")
say("  IMPLIES BLINDNESS; this round's own SIZE-ONLY derivation is the same")
say("  sentence in the cofactor's costume ('the census only COUNTS classes")
say("  and never WEIGHS them, so the character orders are never consulted').")
say("  A COUNTING FUNCTIONAL IS BLIND TO EVERY ARITHMETIC REFINEMENT OF THE")
say("  OBJECTS IT COUNTS -- and the zero-fraction is a counting functional.")
say("  So clause 2's inertness is R126's universal, instantiated a third time")
say("  this window (R290's S(P) degeneracy, R294's descended Legendre symbol,")
say("  and now the condensation typing).")
say()
say("  WHAT WOULD DISTINGUISH THEM, stated because a typing that cannot be")
say("  wrong is not a typing: a measurement in which the ZERO-FRACTION")
say("  DEPENDED ON WHICH PRIMES DIVIDE, at matched |L| and matched window,")
say("  would refute the (i)-is-inert half.  That measurement is available and")
say("  cheap -- it is the cofactor study's own design, applied to L rather")
say("  than to the dial -- and it is REGISTERED, NOT COMMISSIONED.")
say()
say("  FENCE ON THIS TYPING, AND IT IS ABSOLUTE: NOTHING HERE BEARS ON WHETHER")
say("  harith IS TRUE.  Condensation is NECESSARY AND NOT SUFFICIENT (R85's")
say("  inversion) and is FORCED (R293).  Typing a forced fact as geometric")
say("  rather than arithmetic REDISTRIBUTES NO PROBABILITY: harith is a")
say("  statement about ONE prime, and every clause above is a statement about")
say("  an ENSEMBLE of primes.  Family B, prize-adjacent, ZERO BITS.")

# ------------------------------------------------------------------ G -----
say()
say("--- G. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A size-only verdict, an inert invariant, a corrected")
say("  resolution claim and a typing of a forced fact supply no constraint,")
say("  bound or computation on harith.  Counting law at full strength.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for x in OUT if x.strip().startswith("[CONSISTENT")
        or x.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
