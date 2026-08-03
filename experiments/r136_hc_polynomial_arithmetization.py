#!/usr/bin/env python3
"""R136 (task #201) -- the Hamiltonian-cycle-polynomial round.

Adjudicates notes/proximity_droplets_hamiltonicity.md part 2.  This is an
APPLICATIONS adjudication, not a route.

  A. THE BOUNDED QUESTION, priced: does encoding Hamiltonicity via its HC
     polynomial beat generic QAP/AIR arithmetization of the Hamiltonicity
     VERIFIER?  Both sides costed at the same instance sizes.
  B. The PIT / Schwartz-Zippel bridge, stated precisely: what it does give
     (a randomised decision procedure, conditional on evaluation) and what
     it does not (succinct verification).
  C. The char-2 item: a PRECONDITION KILL, not merely a flag -- admissibility
     forces p odd, so char 2 is unavailable to the crystal BY AXIOM.
  D. The banked precedent: R99 ran exactly this pattern (algebraic
     characterisation -> certificate -> priced) and it lost by 2^17.5.

All figures are elementary arithmetic; own-knowledge items (Kogan, Bjorklund,
char-2 HC structure) are FLAGGED and none is load-bearing for the verdict.
"""
import math

print("=" * 78)
print("A. THE BOUNDED QUESTION -- BOTH ENCODINGS PRICED AT THE SAME INSTANCES")
print("=" * 78)
print("""
  GENERIC ARITHMETIZATION OF THE HAMILTONICITY *VERIFIER* (the QAP/AIR
  pattern the corpus already banks).  Witness: a permutation sigma on the N
  vertices, plus a rank labelling l.  Three constraint families, all standard:
     (i)   sigma is a permutation        -- grand-product / permutation argument
     (ii)  every arc (i, sigma(i)) is present -- a LOOKUP into the arc set
     (iii) sigma is a SINGLE N-cycle     -- l(sigma(i)) = l(i) + 1 mod N with l
                                            a bijection onto Z/N
  Trace length T ~ N + |E| rows.  Prover cost ~ O(T log T) field operations
  (FRI / low-degree extension).  Proof size polylog(T).  VERIFIER RELATION IS
  IN P -- that is the whole design.

  HC-POLYNOMIAL ENCODING.  HC(w) = sum over Hamiltonian cycles of the product
  of arc weights; not identically zero iff Hamiltonian.  To prove ANY statement
  about HC(w) the prover must first COMPUTE HC(w).  Monomial count (N-1)!;
  best known evaluation is permanent-grade, i.e. Ryser 2^N * N for the directed
  case, or Bjorklund's O*(1.657^N) for undirected Hamiltonicity (OWN-KNOWLEDGE,
  UNSCANNED -- and note the verdict below does not depend on which is used,
  because every candidate is exponential).
""")
rows = []
for N in (20, 50, 100, 1000, 10 ** 6):
    T = N + N * 3                      # generous: arcs ~ 3N for a sparse digraph
    air_ops = T * math.log2(max(T, 2))
    log_ryser = N + math.log2(N)                 # log2 of Ryser's N * 2^N
    log_bjork = N * math.log2(1.657)             # log2 of Bjorklund's 1.657^N
    log_monos = sum(math.log2(k) for k in range(1, N))
    rows.append((N, T, air_ops, log_ryser, log_bjork, log_monos))
print(f"  {'N':>9} {'AIR trace':>11} {'AIR ops':>14} {'log2 Ryser':>12} "
      f"{'log2 Bjork':>12} {'log2 (N-1)!':>13}")
for N, T, air, ry, bj, lm in rows:
    print(f"  {N:>9} {T:>11} {air:>14.3g} {ry:>12.1f} {bj:>12.1f} {lm:>13.1f}")
print()
print("  THE ANSWER IS NOT CLOSE AND IT IS NOT A TUNING QUESTION.  The generic")
print("  encoding is LINEAR-TIMES-LOG in the instance; every HC-polynomial")
print("  encoding is EXPONENTIAL for the prover.  At N = 100 the AIR prover does")
print(f"  about {rows[2][2]:.0f} field operations while the HC route needs at least")
print(f"  2^{rows[2][4]:.0f} -- a gap of 2^{rows[2][4] - math.log2(rows[2][2]):.0f}.")
print()
print("  AND THE STRUCTURAL REASON, WHICH IS THE ROUND'S SENTENCE:")
print("    A PROOF SYSTEM ARITHMETIZES THE VERIFIER, NOT THE LANGUAGE.")
print("  The verifier relation for Hamiltonicity is in P (check a permutation),")
print("  so its arithmetization is cheap.  The HC polynomial deliberately")
print("  packages the ENTIRE SEARCH into one algebraic object, which is the")
print("  opposite design goal -- it is a tool for ALGORITHMS, not for proofs.")
print()
print("  AND THE AXIS THE INSTINCT WANTED IS ALREADY CLOSED: a STARK proof of")
print("  the Hamiltonicity verifier is ALREADY succinct (polylog in T), so there")
print("  is no succinctness left to buy.  The only axis with room is PROVER")
print("  TIME, and the HC encoding makes it exponential.  IT LOSES ON THE ONLY")
print("  AXIS WHERE THERE WAS ROOM.")

print()
print("=" * 78)
print("B. THE PIT / SCHWARTZ-ZIPPEL BRIDGE, STATED PRECISELY")
print("=" * 78)
print("  WHAT IT GIVES.  deg HC = N (each monomial is a product of N arc")
print("  weights), so for a uniform random w in F^|E| with F large,")
print("     HC not identically 0  =>  Pr[HC(w) != 0] >= 1 - N/|F|.")
print("  ONE-SIDED AND EXACT IN ONE DIRECTION: if the digraph is NOT")
print("  Hamiltonian the polynomial is the EMPTY SUM, identically zero, so")
print("  every evaluation is 0 -- no false positives at all.")
for N, Fbits in ((100, 64), (100, 256), (1000, 256), (10**6, 256)):
    print(f"    N = {N:>8}, |F| = 2^{Fbits}: one-sided error <= N/|F| = "
          f"2^{math.log2(N) - Fbits:.1f}")
print()
print("  WHAT IT DOES NOT GIVE, AND THIS IS THE PRECISION THE BRIEF ASKS FOR.")
print("  (1) It is a DECISION procedure CONDITIONAL ON BEING ABLE TO EVALUATE,")
print("      and evaluation is the hard part -- see A.")
print("  (2) A nonzero evaluation is a CERTIFICATE OF EXISTENCE TO SOMEONE WHO")
print("      TRUSTS THE COMPUTATION.  It is NOT a witness in the NP sense: it")
print("      exhibits no cycle, and the verifier cannot recheck it without")
print("      redoing the exponential work.")
print("  (3) Making it verifiable means arithmetizing the EVALUATION ALGORITHM")
print("      -- i.e. proving a Bjorklund-style 1.657^N computation -- which is")
print("      strictly worse than arithmetizing the O(N) witness-checker.")
print("  (4) SO IT IS NOT A COMMITMENT SCHEME.  A commitment needs the prover")
print("      to compute the committed object efficiently; HC is permanent-hard")
print("      (Kogan -- OWN-KNOWLEDGE, UNSCANNED).  The note's own triage was")
print("      right and this round confirms it quantitatively.")

print()
print("=" * 78)
print("C. THE CHAR-2 ITEM IS A PRECONDITION KILL, NOT A FLAG")
print("=" * 78)
print("  Char 2 is where HC/permanent objects become determinant-like, because")
print("  the sign character of S_N is trivial there and per = det.")
print("  BUT THE CRYSTAL CANNOT USE IT, BY AXIOM: admissibility requires")
print("  p = 1 mod n with n = 2^v and v >= 2, so p = 1 mod 4 and p IS ODD.")
for v in range(2, 9):
    n = 2 ** v
    print(f"    v = {v}: n = {n:4d}; any admissible p = 1 mod {n} is odd "
          f"(p = 1 mod 4: True); char(F_p) = p != 2")
print("  So char(F_p) is NEVER 2 for any admissible instance, and the char-2")
print("  route is unavailable to the crystal before any complexity question is")
print("  asked.  THE RHYME WITH R123 IS A COINCIDENCE OF THE WORD 'SIGN' AND")
print("  THE TWO ABSENCES ARE DIFFERENT OBJECTS: R123's is the absence of an")
print("  ORDER on F_p (p = 1 mod 4 makes -1 a square, R89), while char 2 is the")
print("  triviality of a CHARACTER OF S_N.  Same word, different structures --")
print("  and our p = 1 mod 4 is what causes the first and forbids the second.")
print("  FLAG-LEVEL ONLY, as the brief instructs, now with a reason.")

print()
print("=" * 78)
print("D. THE BANKED PRECEDENT: THE CORPUS HAS RUN THIS PATTERN BEFORE")
print("=" * 78)
print("  R99 (SAYRE.IS.FINITENESS.IN.DISGUISE.AND.THE.EQUIVARIANT.CERTIFICATE.")
print("  SPACE.EXCEEDS.BRUTE.FORCE, THM): take the NP-ish property, characterise")
print("  it by polynomial (non-)vanishing, and certify -- and the kill was")
print("  QUANTITATIVE.  The equivariant certificate space was priced at")
print("  2^1048537 against a brute-force search of 2^1048519.5:")
a, b = 1048537, 1048519.5
print(f"    certificate space 2^{a}  vs  brute force 2^{b}")
print(f"    ratio 2^{a - b:.1f} -- the 'shortcut' is {2**(a-b):.0f}x LARGER")
print("  SO THE HC SEED IS A THIRD INSTANCE OF A PATTERN THE CORPUS HAS ALREADY")
print("  PRICED TWICE (R99's Sayre-Nullstellensatz, and R111's compression")
print("  budget where every symmetry compressor totalled TENS OF BITS against a")
print("  deficit of ~10^6 orders).  ALGEBRAIC CHARACTERISATION IS CHEAP;")
print("  ALGEBRAIC CERTIFICATION IS NOT, AND THE CORPUS'S OWN LEDGER SAYS SO.")
