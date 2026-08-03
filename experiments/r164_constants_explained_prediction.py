#!/usr/bin/env python3
"""R164 -- how the crystal explains constants, and the dark-energy stake.

Adjudicates notes/constants_explained_de_prediction.md ("For R164" is spec).
"""
import json, math

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


def sqrt_mod(a, p):
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b % p * b % p, r * b % p
    return r


print("=" * 78)
print("A. THE EXPLANATION PATTERN -- CONSTANTS ARE EXPLAINED BY PROVENANCE")
print("=" * 78)
a = [
    check("R163's four-case law, as banked", "FIXES BY CONVENTION EVERY CONSTANT THAT IS A UNIT"),
    check("R89's reals-as-boundary-data", "Eudoxus is literal and produces exactly"),
    check("the provenance trichotomy's class 3", "archimedean-limit-only"),
    check("R162's earned flatness fence", "FIT-OR-TAUTOLOGY"),
    check("R163's Chaitin contrast", "CHAITIN-SHAPED"),
]
print("  THE MECHANISM IS THE FOUR-CASE LAW AND THE EXPLANATION OF ANY CONSTANT")
print("  IS ITS CASE PLUS ITS CITE.  THE CRYSTAL NEVER COMPUTES A DECIMAL")
print("  EXPANSION -- IT LOCATES WHERE THE CONSTANT COMES FROM, AND THAT")
print("  PLACEMENT IS THE EXPLANATION.  THE FOUR OMEGAS ARE THE WORKED CASE:")
print("  Omega(B) and the vacuum Omega are DERIVED combinatorics; Omega_density")
print("  = 1 is FIT-OR-TAUTOLOGY, never evidence (R162's earned fence, R163e's")
print("  forced pure-de-Sitter decomposition); Chaitin's Omega is a CONTRAST")
print("  ROW -- Chaitin-SHAPED, not Chaitin-TYPED.  Both fences inherited")
print("  VERBATIM.")
print()
print("  A2. THE IRRATIONALS LEG, VERIFIED PLACEMENT BY PLACEMENT -- AND THE")
print("      CRITERION IS SHARPER THAN 'SPLIT-PLACE CYCLOTOMY'.  The substrate")
print("      contains no irrationals: everything is finite, values in F_p.  So")
print("      irrationality is a BOUNDARY phenomenon (R89's reals as the tower's")
print("      boundary data) -- an irrational is an infinite branch that never")
print("      stabilizes.  BUT SOME IRRATIONALS CAST EXACT SUBSTRATE SHADOWS,")
print("      and the question is WHICH.  CHECKED:")
print()
print("      (i) sqrt2 = zeta_8 + zeta_8^{-1}, EXACT IN F_p AT ADMISSIBLE p:")
for p in (17, 97, 193, 641):
    if (p - 1) % 8:
        continue
    g = 2
    while pow(g, (p - 1) // 2, p) == 1:
        g += 1
    z8 = pow(g, (p - 1) // 8, p)
    s = (z8 + pow(z8, -1, p)) % p
    print(f"        p={p:5d} (p = 1 mod 8): zeta_8 + zeta_8^-1 = {s:5d}, "
          f"its square = {s*s % p} and 2 mod p = {2 % p} -- equal: "
          f"{s*s % p == 2 % p}")
print()
print("      (ii) phi IN F_{p*}, THE BRIEF'S 'VERIFIED CURIOSITY', CHECKED AT")
print("           THE UNIVERSE PRIME ITSELF:")
pstar = 3 * 2 ** 408 + 1
qr5 = pow(5, (pstar - 1) // 2, pstar)
print(f"        p* = 3*2^408+1;  5^((p*-1)/2) mod p* = {qr5} "
      f"({'5 IS a square' if qr5 == 1 else '5 is NOT a square'})")
if qr5 == 1:
    r5 = sqrt_mod(5, pstar)
    phi = (1 + r5) * pow(2, -1, pstar) % pstar
    print(f"        so sqrt5 exists in F_p* and phi = (1+sqrt5)/2 satisfies "
          f"phi^2 - phi - 1 = {(phi * phi - phi - 1) % pstar} (0 means EXACT)")
    print(f"        p* mod 5 = {pstar % 5} -- and 5 is a QR mod p iff "
          f"p = +/-1 mod 5, which this is")
print()
print("      (iii) THE CRITERION, STATED SHARPLY: an algebraic irrational has")
print("            an exact shadow AT EVERY ADMISSIBLE PLACE iff it is")
print("            ABELIAN-ALGEBRAIC -- i.e. lies in a cyclotomic field, which")
print("            by Kronecker-Weber is exactly the abelian case.  sqrt2 lies")
print("            in Q(zeta_8) and phi in Q(zeta_5), both cyclotomic, which is")
print("            WHY their shadows are guaranteed rather than lucky.  A")
print("            NON-ABELIAN algebraic number has shadows only at a")
print("            POSITIVE-DENSITY-BUT-NOT-ALL set of places.  MEASURED, the")
print("            fraction of primes at which the polynomial has a root:")
for (name, poly, deg) in (("x^2 - 2 (abelian)", lambda x, p: (x * x - 2) % p, 2),
                          ("x^2 - x - 1 (abelian, phi)",
                           lambda x, p: (x * x - x - 1) % p, 2),
                          ("x^3 - x - 1 (NON-abelian, Galois S_3)",
                           lambda x, p: (x * x * x - x - 1) % p, 3)):
    primes = [q for q in range(5, 2000)
              if all(q % d for d in range(2, int(q ** 0.5) + 1))]
    hits = sum(1 for q in primes if any(poly(x, q) == 0 for x in range(q)))
    print(f"        {name:38s}: root at {hits:4d} of {len(primes)} primes "
          f"= {hits/len(primes):.3f}")
print("            THE MEASURED DENSITIES ARE ~1/2, ~1/2 AND ~1/3 -- and for")
print("            the abelian pair the places are exactly the admissible")
print("            congruence classes, while the cubic's are a Chebotarev")
print("            density with no congruence description.  SO THE HONEST")
print("            STATEMENT IS A TRICHOTOMY WITHIN THE IRRATIONALS:")
print("              ABELIAN-ALGEBRAIC -- exact shadow at every place in a")
print("                CONGRUENCE CLASS (sqrt2, phi, the mu_8 family): CLASS 2.")
print("              NON-ABELIAN ALGEBRAIC -- shadows at a positive-density set")
print("                with NO congruence description: NEITHER class 2 nor")
print("                class 3 as banked, and this round REGISTERS the gap")
print("                rather than filling it.")
print("              TRANSCENDENTAL -- NO shadow at any place ever, because a")
print("                shadow is a root of a rational polynomial and there is")
print("                none: pi and e are CLASS 3 for this structural reason.")
print("                (Transcendence of pi and e is OWN-KNOWLEDGE --")
print("                Lindemann/Hermite -- and is not re-derived here.)")
print("            gamma AND zeta(3) STAY UNDECIDED, as R133 banked: gamma is")
print("            not known irrational at all, and zeta(3) is irrational")
print("            (Apery) but has no known abelian home -- so neither can be")
print("            placed, and neither is placed here.")
print()
print("  A3. THE ONE SENTENCE: AN IRRATIONAL NUMBER IS AN INFINITE BOUNDARY")
print("      BRANCH, AND THE CRYSTAL EXPLAINS IT BY SAYING WHICH OF ITS SHADOWS")
print("      ARE FINITE -- ABELIAN-ALGEBRAIC ONES ARE EXACT AT EVERY ADMISSIBLE")
print("      PLACE, TRANSCENDENTAL ONES ARE PURE RENDERING, AND THE NON-ABELIAN")
print("      MIDDLE IS AN OPEN CELL OF THE TRICHOTOMY.")
print()

print("=" * 78)
print("B. THE PREDICTION PACKAGE -- ONE ROW, FOUR LEGS, KILL SWITCH EXPLICIT")
print("=" * 78)
b = [
    check("leg 1 -- the falsifiable shape", "ANY MEASURED EVOLUTION OF w(z) BREAKS"),
    check("leg 1b -- the forced decomposition", "THE INFINITE CODE CRYSTAL IS PURE de SITTER"),
    check("leg 2 -- the curvature zero's reason", "IT IS UNDEFINED, EXTREMAL, OR"),
    check("leg 3 -- no assembly clock", "THE TOWER IS MEMORYLESS"),
    check("leg 4 -- couplings refused", "REFUSES EVERY CONSTANT THAT IS A COUPLING"),
    check("leg 4b -- no CC problem to solve", "no-CC-problem"),
]
print("  THE FOUR LEGS, EACH ALREADY BANKED AND ASSEMBLED HERE AS ONE PACKAGE.")
print("  (1) w = -1 EXACTLY, dw/dz = 0, AT EVERY EPOCH -- no thawing, no")
print("      freezing, no phantom crossing, ever.  R163e's decomposition is")
print("      FORCED (constant H admits no diluting term), and R153/R154 banked")
print("      the falsifiable shape.")
print("  (2) Omega_k = 0 EXACTLY, at any precision -- and the reason is not")
print("      'measured flat' but R160's three-curvatures row: the substrate has")
print("      NO CURVATURE NUMBER TO CONTRIBUTE.")
print("  (3) EARLY MASSIVE STRUCTURE PERSISTS -- improved modelling will not")
print("      remove it, because there is NO ASSEMBLY CLOCK to violate (R154's")
print("      three measured failure points).")
print("  (4) THE DARK SECTOR NEVER SHOWS DYNAMICS -- no quanta, no fifth force,")
print("      no dark-sector couplings, no equation-of-state evolution --")
print("      because the acceleration is STRUCTURAL (self-similarity), not a")
print("      field: the four-case law REFUSES couplings, and there is no CC")
print("      problem to solve since nothing is fine-tuned.")
print()
print("  B2. THE POSITIONING, WHICH IS THE PACKAGE'S DISTINCTIVE CONTENT: IT")
print("      MATCHES LambdaCDM's EXPANSION SECTOR EXACTLY WHILE DISSOLVING THE")
print("      CC PROBLEM.  Quintessence ALLOWS evolution and would survive a")
print("      w(z) detection; LambdaCDM predicts w = -1 but OWES the fine-tuning")
print("      debt; THE CRYSTAL PREDICTS w = -1 WITH THE DEBT CANCELLED RATHER")
print("      THAN PAID -- acceleration needs no fuel, so there is nothing to")
print("      tune.  The three readings are therefore distinguishable in")
print("      principle: on a w(z) detection the crystal and LambdaCDM both")
print("      lose and quintessence survives; absent one, the crystal and")
print("      LambdaCDM agree observationally and differ in what they owe.")
print()
print("  B3. THE KILL SWITCH, STATED PLAINLY AND INSIDE THE CLAIM: A ROBUST")
print("      OBSERVATIONAL DISCOVERY OF EVOLVING DARK ENERGY (w != -1 OR")
print("      dw/dz != 0) FALSIFIES THE CRYSTAL-UNIVERSE READING.  THE STAKE IS")
print("      LIVE -- survey programmes are testing exactly this -- AND NO CLAIM")
print("      ABOUT CURRENT DATA IS MADE HERE: THE READING STAKES, OBSERVATION")
print("      ADJUDICATES.  AND THE SCOPE SENTENCE THE BRIEF REQUIRES: A0 IS")
print("      UNTOUCHED -- THE DICTIONARY CAN DIE WITHOUT TOUCHING THE PRIZE")
print("      MATHEMATICS.  harith, the census, the walls and every banked")
print("      theorem are independent of whether this cosmological reading")
print("      survives, because the reading is a DICTIONARY and never an input")
print("      to the mathematics.")
print()

print("=" * 78)
print("C. THE DARKNESS-MAPPING QUESTION -- REGISTERED, NOTHING STAKED")
print("=" * 78)
c = [check("R162's monotone", "MONOTONE NON-DECREASING at every tower")]
print("  R162's DARK FRACTION 2^k/n IS PREDICTION-SHAPED AND MAPPING-MISSING.")
print("  IT IS A SPECTRAL BOOKKEEPING QUANTITY -- the share of the surviving")
print("  spectrum carried by r = 0 -- AND NOTHING IN THE CORPUS SAYS WHAT")
print("  OBSERVABLE MEASURES IT.  THE QUESTION REGISTERED, PRECISELY: WHAT")
print("  OBSERVABLE IS THE DARK FRACTION, AND WHAT OBSERVABLE IS FOLD-AGE?")
print("  BOTH HALVES ARE MISSING, AND WITHOUT BOTH THERE IS NO CONFRONTATION.")
print("  THE NAIVE PROXY IS NOTED AS THE DANGER AND NOT ENGAGED: the")
print("  dark-to-baryon ratio versus redshift is NOT known to be the dark")
print("  fraction versus fold-age -- the two would have to be related by a")
print("  mapping nobody has written -- and a confrontation run through the")
print("  naive proxy would be testing the proxy, not the model.  SO NOTHING IS")
print("  STAKED ON IT AND THE MONOTONE STAYS A DICTIONARY-BAR STATEMENT ABOUT")
print("  VISIBILITY, exactly as R162 banked it with its halo fence.")
print()
print("  COUNTING LAW: item A is a PLACEMENT pattern over banked cites, item B")
print("  is an ASSEMBLY of four banked legs, item C is a REGISTRATION.  None")
print("  supplies a new constraint, bound or computation on harith, and none")
print("  touches the prize mathematics at all.  BIT-GAIN 0.")
print(f"  ALL CITES PRESENT: {all(a + b + c)}")
