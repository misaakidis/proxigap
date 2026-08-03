#!/usr/bin/env python3
"""R173 -- the numerator of sqrt(2)'s approximation: where 577 lives.

Adjudicates notes/sqrt2_numerator.md ("For R173" is the spec), under
precondition-test-first and consult-backwards-first.  Exact integer arithmetic
throughout; no floats anywhere in a decided statement.

  A.  THE PROVENANCE.  The trace/anti-trace split is exact and banks.
  B.  THE SIXTH COSTUME.  The brief's "another order-2 involution" is a PART
      ERROR in R167's sense -- the antipode lives in N (translations), the
      quadratic conjugation in H (units).  What IS true is sharper and
      conditional: the conjugation is the unit u = 1 + n/2, and z -> z^u
      agrees with the antipode EXACTLY on the primitive locus.
  C.  THE DEFECT-1 NAMING.  Norm-one unit; resemblance named, not identified.
  D.  THE PROTH FLAG, PRICED -- and the null model EXPLAINS it and predicts
      its failure at the next rungs.
  E.  THE CITE SWEEP.
"""
import os
import json
from math import gcd, isqrt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


def unit_pow(k):
    """(1 + sqrt2)^k = H + P*sqrt2, exact integers."""
    H, P = 1, 0
    for _ in range(k):
        H, P = H + 2 * P, H + P
    return H, P


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def v2(n):
    if n == 0:
        return -1                      # guard: H_1 - 1 = 0, excluded below
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS")
print(BAR)
print("  (i)  R134 banked the identity: (1+sqrt2)^8 = 577 + 408 sqrt2, with")
print("       408 = v the universe prime's exponent and the 408-idoneal null")
print("       model attached.  THE NUMERATOR'S PROVENANCE IS WHAT IS NEW.")
print("  (ii) THE COSTUME FAMILY AS BANKED: R163b banked the antipode, the")
print("       fold's kernel, the flux-pi half-turn and e^{i pi} = -1 as ONE")
print("       GROUP ELEMENT IN FOUR COSTUMES; R165 added the Legendre symbol")
print("       as a FIFTH, and CONDITIONALLY -- 'Legendre|_{mu_n} = Phi iff")
print("       d = (p-1)/n is odd, and TRIVIAL otherwise'.  THE PRECEDENT THE")
print("       BRIEF INVOKES IS THEREFORE A PRECEDENT FOR A HYPOTHESIS, AND")
print("       THIS ROUND SUPPLIES ONE.")
print("  (iii) R167's ROUTING LAW: an import lands on a PART, and naming the")
print("       wrong part is the kill pattern.  AGL = N x| H with N the")
print("       translations and H the units -- two different parts.")
print()

# ==================================================================== A
print(BAR)
print("A. THE PROVENANCE -- THE TRACE / ANTI-TRACE SPLIT, EXACT")
print(BAR)
H8, P8 = unit_pow(8)
print(f"  (1+sqrt2)^8 = {H8} + {P8} sqrt2       (R134's banked identity: "
      f"{H8 == 577 and P8 == 408})")
print("  Under the quadratic Galois involution sqrt2 -> -sqrt2, "
      "(1-sqrt2)^8 = H - P sqrt2, so")
print(f"      TRACE       (1+sqrt2)^8 + (1-sqrt2)^8 = 2H = {2*H8}, "
      f"half = {H8}")
print(f"      ANTI-TRACE  (1+sqrt2)^8 - (1-sqrt2)^8 = 2P sqrt2, "
      f"/(2 sqrt2) = {P8}")
print("  BOTH EXACT IN INTEGERS, no floats used.  SO THE NUMERATOR IS THE")
print("  GALOIS-EVEN (INVARIANT) HALF AND THE DENOMINATOR THE GALOIS-ODD")
print("  (ANTI-INVARIANT) HALF OF THE SAME UNIT POWER.")
print()
print("  AND THE TOWER POSITION IS EXACT: 8 = 2^3, so the eighth power is")
print("  THREE SQUARINGS of the fundamental unit -- the arrow's own map")
print("  (R129's squaring, R161's degree).  THE RUNGS:")
for j in range(0, 5):
    k = 2 ** j
    Hk, Pk = unit_pow(k)
    print(f"    rung j={j} (k=2^{j}={k:2d}): H={Hk:12d}  P={Pk:12d}  "
          f"H^2 - 2P^2 = {Hk*Hk - 2*Pk*Pk:+d}   H/P approximates sqrt2 "
          f"to {len(str(Hk))} digits of numerator")
print()

# ==================================================================== B
print(BAR)
print("B. THE SIXTH COSTUME -- A PART ERROR, AND THE REPAIR IS SHARPER")
print(BAR)
print("  B1.  THE BRIEF'S CLAIM: the quadratic conjugation joins the")
print("  antipode's costume family as 'another order-2 involution splitting a")
print("  structure into even/odd halves'.  THAT IS TRUE AND IS NOT ENOUGH.")
print("  R163b's banked family is 'ONE GROUP ELEMENT IN FOUR COSTUMES' -- an")
print("  identity of a single element, not a family resemblance among")
print("  order-2 maps.  AND THE TWO LIVE IN DIFFERENT FACTORS OF AGL:")
print("    THE ANTIPODE is the element -1 of mu_n, i.e. the half-shift, and")
print("      lives in N = Z/n, THE TRANSLATIONS.")
print("    THE QUADRATIC CONJUGATION is a GALOIS automorphism, hence an")
print("      element of H = (Z/n)^*, THE UNITS.")
print("  BY R167's ROUTING LAW THAT IS A PART ERROR: 'both are order 2' is")
print("  not 'the same element', and R106 banked that N and H play different")
print("  roles (N abelian normal, H acting on N-hat by multiplication).")
print()
print("  B2.  THE REPAIR, AND IT IS EXACT AND GENERAL.  sqrt2 = zeta_8 +")
print("  zeta_8^{-1} (R100/R134's banked mod-8 level), so the conjugation")
print("  sqrt2 -> -sqrt2 is induced by a unit u with zeta^u + zeta^{-u} =")
print("  -(zeta + zeta^{-1}).  THE UNIT IS u = 1 + n/2, AND THE COMPUTATION")
print("  IS ONE LINE: zeta^{1+n/2} = zeta * zeta^{n/2} = -zeta for zeta of")
print("  exact order n.  CHECKED AT EVERY 2-POWER SIZE:")
for v in range(2, 12):
    n = 2 ** v
    u = 1 + n // 2
    odd = u % 2 == 1
    # z -> z^u equals the antipode exactly on the primitive locus
    prim_ok = all((r * u) % n == (r + n // 2) % n
                  for r in range(n) if gcd(r, n) == 1)
    triv_ok = all((r * u) % n == r % n
                  for r in range(0, n, 2))          # mu_{n/2} = even exponents
    print(f"    n=2^{v:<2d}={n:5d}: u = 1 + n/2 = {u:5d}, a unit: {odd}; "
          f"z^u = -z on the PRIMITIVE locus: {prim_ok}; "
          f"z^u = z on mu_{{n/2}}: {triv_ok}")
print("  AND THE REAL-PART GENERATOR IS NEGATED AT EVERY n, WHICH IS THE")
print("  STATEMENT THE BRIEF WANTED: zeta^u + zeta^{-u} = -(zeta + zeta^{-1}),")
print("  i.e. the unit u = 1 + n/2 IS the quadratic conjugation on the real")
print("  subfield.  At n = 8 this is u = 5 and sqrt2 -> -sqrt2 exactly.")
print()
print("  B3.  SO THE SIXTH COSTUME BANKS WITH A HYPOTHESIS, EXACTLY AS THE")
print("  LEGENDRE COSTUME DID (R165's precedent, which the brief invoked and")
print("  which turns out to be needed): THE QUADRATIC CONJUGATION IS THE UNIT")
print("  u = 1 + n/2 ACTING BY z -> z^u, AND IT COINCIDES WITH THE ANTIPODE")
print("  ONLY ON THE PRIMITIVE LOCUS -- ON mu_{n/2} IT IS THE IDENTITY WHILE")
print("  THE ANTIPODE IS NOT.  IT IS A COSTUME IN H, NOT IN N.  Stated flat")
print("  ('a sixth costume of the antipode') the claim is FALSE; stated with")
print("  its locus it is exact.")
print()

# ==================================================================== C
print(BAR)
print("C. THE DEFECT-1 NAMING -- THE QUANTIZED MISS")
print(BAR)
print(f"  {H8}^2 - 2*{P8}^2 = {H8*H8} - {2*P8*P8} = {H8*H8 - 2*P8*P8}")
print("  So N(577 + 408 sqrt2) = 1: THE PAIR IS A NORM-ONE UNIT.  Exact")
print("  integer doubling x^2 = 2y^2 is impossible (sqrt2 irrational -- in")
print("  crystal terms the boundary branch never terminates, R89/R164's")
print("  transcendental/algebraic split), so the Pell solutions are the")
print("  MINIMAL-DEFECT near-solutions and the miss is quantized to 1.")
print("  VERIFIED ALONG THE WHOLE TOWER (the sign alternates, |defect| = 1):")
for k in range(1, 13):
    Hk, Pk = unit_pow(k)
    print(f"    k={k:2d}: H={Hk:8d} P={Pk:8d}  H^2 - 2P^2 = "
          f"{Hk*Hk - 2*Pk*Pk:+d}")
print("  AND THE COUNTING-LAW LINE, EXPLICIT: the knife-edge RESEMBLANCE (a")
print("  near-miss off exact doubling by the minimal unit) is NAMED AND NOT")
print("  IDENTIFIED.  The Pell defect is a UNIT-NORM fact about Z[sqrt2]; the")
print("  corpus's knife-edges are CAPACITY facts.  No identification is made,")
print("  and none is supported by anything computed here.")
print()

# ==================================================================== D
print(BAR)
print("D. THE PROTH FLAG, PRICED -- AND THE NULL MODEL EXPLAINS IT AWAY")
print(BAR)
print("  D1.  THE RAW OBSERVATION, SCORED RATHER THAN ASSUMED.  A Proth")
print("  number is N = k*2^m + 1 with k ODD and 2^m > k.  Scoring the")
print("  half-companion Pell numbers H_k (the convergents' numerators):")
proth_hits, prime_hits, rows = 0, 0, []
for k in range(2, 21):
    Hk, _ = unit_pow(k)
    m = v2(Hk - 1)
    kk = (Hk - 1) >> m
    proth = (2 ** m) > kk
    pr = is_prime(Hk)
    proth_hits += proth
    prime_hits += pr
    rows.append((k, Hk, m, kk, proth, pr))
    if k <= 14:
        print(f"    k={k:2d}: H={Hk:12d} = {kk}*2^{m} + 1   "
              f"Proth form: {str(proth):5s}   prime: {str(pr):5s}   "
              f"bits {Hk.bit_length():3d}, v2(H-1) = {m}")
print(f"    ... over k = 2..20: {proth_hits} Proth-form, {prime_hits} prime.")
print()
print("  D2.  THE NULL MODEL IS NOT A FREQUENCY COUNT, IT IS A MECHANISM --")
print("  AND THE MECHANISM IS AN IDENTITY.  H_{2k} = 2 H_k^2 - (-1)^k, so for")
print("  EVEN k,  H_{2k} - 1 = 2(H_k - 1)(H_k + 1),  giving")
print("      v2(H_{2k} - 1) = 1 + v2(H_k - 1) + v2(H_k + 1).")
print("  VERIFIED at every even k, and the recursion reproduces the measured")
print("  valuations exactly:")
ok_rec = True
for k in range(2, 20, 2):
    Hk, _ = unit_pow(k)
    H2k, _ = unit_pow(2 * k)
    lhs = v2(H2k - 1)
    rhs = 1 + v2(Hk - 1) + v2(Hk + 1)
    if lhs != rhs:
        ok_rec = False
    if k <= 10:
        print(f"    k={k:2d}: v2(H_{2*k}-1) = {lhs:3d}  vs  "
              f"1 + v2(H_{k}-1) + v2(H_{k}+1) = {rhs:3d}")
print(f"    recursion exact at every even k <= 18: {ok_rec}")
print()
print("  D3.  AND THE MECHANISM PREDICTS THE FLAG'S DEATH, WHICH IS WHAT A")
print("  NULL MODEL IS FOR.  v2(H-1) grows ROUGHLY LINEARLY along the")
print("  squaring tower while the BIT LENGTH grows EXPONENTIALLY, so the")
print("  Proth condition 2^m > k -- i.e. v2(H-1) > half the bit length --")
print("  must FAIL from some rung on.  MEASURED ON THE SQUARING TOWER ITSELF")
print("  (k = 2^j, the rungs 577 belongs to):")
for j in range(1, 9):
    k = 2 ** j
    Hk, _ = unit_pow(k)
    m = v2(Hk - 1)
    b = Hk.bit_length()
    kk = (Hk - 1) >> m
    print(f"    rung j={j:2d} (k={k:4d}): bits {b:5d}, v2(H-1) = {m:3d}, "
          f"Proth: {str((2**m) > kk):5s}   (needs v2 > ~{b//2})")
print("    SO 577's PROTH-NESS IS A SMALL-INDEX ACCIDENT: at rung j = 3 the")
print("    linear valuation still beats the half-bit-length threshold, and it")
print("    stops doing so immediately after.  THE FLAG IS EXPLAINED BY A")
print("    RECURSION AND DIES BY THE SAME RECURSION.")
print()
print("  D4.  VERDICT ON THE FLAG: CURIOSITY-FENCED, exactly as the brief")
print("  expected and for a better reason than rarity.  The shared")
print("  '2-power-plus-small-3-power' shape of 577 = 9*2^6 + 1 and")
print("  p* = 3*2^408 + 1 is NOT evidence of a common mechanism: the Pell")
print("  numerator's 2-adic structure is forced by the doubling recursion,")
print("  while p*'s is a CHOSEN Proth form (R53's certified instance).  TWO")
print("  DIFFERENT ORIGINS FOR THE SAME SILHOUETTE.  R134's null-model")
print("  discipline applies verbatim and nothing is read in.")
print()

# ==================================================================== E
print(BAR)
print("E. THE CITE SWEEP")
print(BAR)
cites = [
    ("R134 the banked identity (1+sqrt2)^8 = 577 + 408 sqrt2",
     "577", ledblob),
    ("R163b one group element in four costumes",
     "one group element in four costumes", routes),
    ("R165 the fifth costume is CONDITIONAL",
     "fifth costume", routes),
    ("R129 the spectral fold is squaring on roots of unity",
     "The spectral fold is squaring on roots of unity", routes),
    ("R165 the rate belongs to the approximant",
     "the rate is a property of the approximant", routes),
    ("R106 N abelian normal, H the units acting on N-hat",
     "ABELIAN NORMAL", ledblob),
    ("R167 the routing law: an import lands on a PART",
     "AN IMPORT LANDS ON A PART", routes),
    ("R134 the 408-idoneal null model", "idoneal", ledblob),
    ("R53 the certified Proth instance p* = 3*2^408 + 1",
     "Proth-certified with witness a = 11", ledblob),
    ("sqrt2 = zeta_8 + zeta_8^{-1} banked at the mod-8 level",
     "sqrt2 = zeta_8 + zeta_8^{-1}", routes),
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
print("BIT-GAIN 0.0000 -- a provenance identity, a corrected costume with its")
print("locus, a naming and a priced-away flag supply no constraint, bound or")
print("computation on harith.")
print(BAR)
