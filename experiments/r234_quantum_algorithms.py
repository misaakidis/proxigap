#!/usr/bin/env python3
"""
R234 -- QUANTUM ALGORITHMS ON THE CRYSTAL.  Verification for the four
placements, with the scan's verbatim text resolving the [OK]s.

  A. Q's SPECTRUM IS INTEGER (phase estimation exact) -- and R215's OWN
     COUNTEREXAMPLE scopes the claim: H is NOT integer, so the placement
     is SCOPED TO Q.  This is the round's load-bearing scope test.
  B. GROVER: sparsity versus size.  The count crashes to EXACTLY ZERO
     (R112), so a sqrt(N) speedup over the SPACE finds nothing faster.
  C. THE HSP CO-MEMBERSHIP, PRICED under R217's null discipline: the
     abelian HSP is a GENERAL class, so "Pell is on the list" may be
     cheap -- price it rather than celebrate it.
  D. GAUSS SUMS: the type split (estimation-of-VALUE vs
     magnitude-is-PROVABLE) and the DLOG routing.
"""

from itertools import combinations
from math import sqrt, log2, comb


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


# ----------------------------------------------------------------- section A
rule("A. PHASE ESTIMATION -- Q's SPECTRUM IS INTEGER, AND R215 SCOPES IT")

print("  R119/R113: Q(c) = (n/2) * B(c), B = number of broken antipodal")
print("  pairs.  So Q's spectrum is (n/2) * {0, 1, ..., n/2} -- INTEGERS.")
print("  Verified by enumeration:")
print()
for (n, t) in ((8, 4), (16, 6), (16, 8)):
    h = n // 2
    vals = set()
    for c in combinations(range(n), t):
        cs = set(c)
        B = sum(1 for x in range(h) if (x in cs) != ((x + h) in cs))
        vals.add(h * B)
    allint = all(float(v).is_integer() for v in vals)
    print(f"    (n={n:2d},t={t}): Q values = {sorted(vals)}   all integers? {allint}")
print()
print("  CONSEQUENCE FOR PHASE ESTIMATION.  Phase estimation reads the")
print("  eigenphases of U = exp(2*pi*i*H_op/M).  With an INTEGER spectrum the")
print("  phases are RATIONAL with denominator M; choosing M a power of two")
print("  makes every phase EXACTLY representable in log2(M) bits, so the")
print("  algorithm's hard step -- Diophantine approximation of an irrational")
print("  phase -- IS VACUOUS.  Exact, no error budget.")
print()
print("  BUT THE SCOPE TEST IS THE POINT, AND R215 ALREADY RAN IT AGAINST")
print("  EXACTLY THIS CLAIM.  R215 banked, verbatim: 'H takes the values")
print("  4 +- 2 sqrt2 at (8,3,2), so \"in-model spectra are integer/rational\"")
print("  is FALSE AS STATED and survives only SCOPED TO THE ENERGY -- R206's")
print("  three-quantity separation doing real work for the third time'.")
print()
r1, r2 = 4 + 2 * sqrt(2), 4 - 2 * sqrt(2)
print(f"    H values at (8,3,2): 4 + 2*sqrt2 = {r1:.10f}")
print(f"                         4 - 2*sqrt2 = {r2:.10f}")
print(f"    integer? {float(r1).is_integer()} / {float(r2).is_integer()}")
print(f"    (they satisfy x^2 - 8x + 8 = 0: "
      f"{abs(r1*r1 - 8*r1 + 8) < 1e-9} / {abs(r2*r2 - 8*r2 + 8) < 1e-9})")
print()
print("  SO THE PLACEMENT IS SCOPED TO Q AND IS FALSE FOR H.  Phase")
print("  estimation is exact/vacuous on the ENERGY Q; on H it would need")
print("  genuine irrational-phase approximation, because H takes CYCLOTOMIC")
print("  IRRATIONAL values.  THE CORPUS'S OWN sqrt2 IS THE KILLER AGAIN --")
print("  the same counterexample that scoped R215's commensurability round.")

# ----------------------------------------------------------------- section B
rule("B. GROVER -- SPARSITY VERSUS SIZE, AND THE COUNT IS ZERO")

print("  Grover gives O(sqrt(N)) over a search space of size N.  The")
print("  crystal's natural oracle is the BAND CHECK (marks colliding pairs),")
print("  so 'Grover over configurations' searches for a sporadic collision.")
print()
print("  THE DECISIVE FACT IS NOT THE SPEEDUP BUT THE SOLUTION COUNT.  R112,")
print("  banked verbatim: at (n,t) = (16,8), (32,8) and (64,4), sweeping")
print("  valid primes toward the forcing threshold, 'the TRUE sporadic count")
print("  crashes to EXACTLY ZERO while the annealed prediction is still 866")
print("  to 9250 -- not decaying toward 1'.")
print()
print("  Grover's runtime with M solutions in a space of size N is")
print("  O(sqrt(N/M)) -- and it is UNDEFINED / non-terminating for M = 0:")
for (N, M) in ((2**20, 9250), (2**20, 1), (2**20, 0)):
    if M > 0:
        print(f"    N = 2^20, M = {M:5d} -> ~sqrt(N/M) = {sqrt(N/M):10.1f} queries")
    else:
        print(f"    N = 2^20, M = {M:5d} -> NO SOLUTION EXISTS; no speedup is "
              f"defined")
print()
print("  SO THE SPEEDUP IS OVER THE SIZE OF THE SPACE, NOT THE SPARSITY OF")
print("  SOLUTIONS.  In the prize regime the solution set is EMPTY at the")
print("  knife-edge, and a quadratic speedup on an empty search finds")
print("  nothing faster.  GROVER DOES NOT TOUCH THE CONDENSATION THAT *IS*")
print("  THE DIFFICULTY.")
print()
print("  AND R124's INVERSION IS THE FENCE, verbatim: 'PROVING THE ROUTE")
print("  WORKS WOULD DISPROVE HARITH', i.e. rapid-mixing-plus-concentration")
print("  implies NOT-harith, and 'ANY DESIGN WHOSE ENGINE IS AN ESTIMATE IS")
print("  DEAD BY THIS CONSTRAINT'.  A quantum sampler/finder is such an")
print("  engine, so quantum search for a sporadic is THE FPRAS INVERSION IN")
print("  QUANTUM COSTUME: its SUCCESS would be a REFUTATION, not a proof.")

# ----------------------------------------------------------------- section C
rule("C. THE HSP CO-MEMBERSHIP, PRICED (R217's null discipline)")

print("  THE SCAN'S SOURCED SENTENCE (this is what makes the placement")
print("  sourced rather than own-knowledge):")
print("    'The abelian hidden subgroup problem is a generalization of many")
print("     problems that can be solved by a quantum computer, such as")
print("     Simon's problem, solving Pell's equation, testing the principal")
print("     ideal of a ring R and factoring.'")
print()
print("  SO FACTORING/SHOR IS PLACED AS AN ABELIAN-HSP INSTANCE ALONGSIDE")
print("  PELL AND PRINCIPAL-IDEAL TESTING -- two objects the corpus banks")
print("  independently (R217's Pell/silver chain; the ring/UFD material).")
print()
print("  NOW PRICE THE CO-MEMBERSHIP, AGAINST ITS OWN INTEREST.  The abelian")
print("  HSP is a GENERAL class: it subsumes every problem reducible to")
print("  finding a hidden subgroup of an abelian group, which is a large and")
print("  deliberately broad family.  The scan's own sentence says")
print("  'a generalization of MANY problems'.  So the question 'is Pell on")
print("  the list?' has a high prior YES for any number-theoretic problem")
print("  with a hidden periodicity -- and Pell's equation is EXACTLY a")
print("  periodicity problem (the fundamental unit's continued fraction).")
print("  THE CO-MEMBERSHIP IS THEREFORE CHEAP: it is explained by the class")
print("  being general plus Pell being periodic, with no crystal input.")
print()
print("  WHAT IS NOT CHEAP, AND IS A DIFFERENT STATEMENT: that the CRYSTAL'S")
print("  OWN TOWER is an abelian-HSP structure.  That rests on R185's banked")
print("  reading (the QFT over Z/2^v IS the crystal's transform) and on the")
print("  subgroup lattice being the fold tower -- NOT on the encyclopedia's")
print("  list.  The two must not be merged: ONE IS A LIST MEMBERSHIP PRICED")
print("  AT ~0, THE OTHER IS A STRUCTURAL IDENTIFICATION CITED TO R185.")

# ----------------------------------------------------------------- section D
rule("D. GAUSS SUMS -- THE TYPE SPLIT, AND THE ROUTING")

print("  THE SCAN'S SENTENCE: 'Since the discrete logarithm problem reduces")
print("  to Gauss sum estimation... quantum computers can estimate Gauss")
print("  sums to polynomial precision in polynomial time.'")
print()
print("  THE CORPUS BANKS (R73/R125): the Gauss sum's MAGNITUDE is PROVABLY")
print("  sqrt(p).  THESE ARE DIFFERENT STATEMENTS AND MERGING THEM WOULD BE")
print("  A SHAPE-NOT-TEXT ERROR:")
print("    quantum result : ESTIMATES THE VALUE (phase included) to")
print("                     polynomial precision -- an ALGORITHM about a")
print("                     computational cost")
print("    corpus result  : the MAGNITUDE IS EXACTLY sqrt(p), PROVED -- a")
print("                     THEOREM about the object")
print("  A magnitude that is provable needs no estimation; what the quantum")
print("  algorithm estimates is the PHASE, which is precisely the part the")
print("  sqrt(p) theorem does NOT give.  NO WIN IS AVAILABLE HERE.")
print()
print("  AND THE ROUTING FOLLOWS THE DLOG REDUCTION: Gauss-sum estimation")
print("  reduces FROM discrete log, so this sits in the INTERIOR-CRYPTO")
print("  stake -- the Frobenius-freedom family Shor already kills (R185) --")
print("  NOT in the native-family win column.  It belongs to the deployed")
print("  stake, and it changes nothing there: the interior was already dead")
print("  and the cusp was already transparent.")

rule("BIT-GAIN 0.0000 -- placements and a refutation-lane re-description")
