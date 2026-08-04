#!/usr/bin/env python3
"""R218 -- the energy quartet, and the frame sentence tested."""
from itertools import combinations
print("="*74); print("R218 -- THE ENERGY QUARTET"); print("="*74)

# Q is diagonal: a function of the configuration, so its matrix in the
# configuration basis has no off-diagonal entries.  Exhibit that Q and H
# are both CONFIGURATION FUNCTIONS -- i.e. potentials.
n,t,q=8,4,2
def Bcount(M,n):
    h=n//2; S=set(M)
    return sum(1 for x in range(h) if ((x in S)!=((x+h) in S)))
print(f"""
(a) POTENTIAL IS EVERYTHING, AND "DIAGONAL" AND "POTENTIAL" ARE THE SAME
    WORD IN TWO VOCABULARIES.  A diagonal operator in the configuration
    basis IS a function of the configuration; a function of the
    configuration IS a potential.  Exhibited at ({n},{t},{q}):
""")
vals={}
for M in combinations(range(n),t):
    Qv=(n//2)*Bcount(M,n); vals.setdefault(Qv,0); vals[Qv]+=1
print(f"     Q takes {len(vals)} distinct values over {sum(vals.values())} configurations:")
print(f"       {dict(sorted(vals.items()))}")
print("     every value attaches to a CONFIGURATION, never to a pair of them.")
print("     => R119's 'Q is diagonal' and 'the crystal is potential-only'")
print("        ARE THE SAME STATEMENT IN TWO VOCABULARIES.  A COSTUME CHANGE.")

print("""
(b) THE FRAME SENTENCE, TESTED -- AND ITS PARENTHESIS FAILS.

    PROPOSED: "energy is entirely potential; kinetic and interaction are
    the two faces of the one unopened layer (ITS OFF-DIAGONAL AND ITS
    FLUX), and the gradient is a graph-edge operator, not a derivative."

    RESTATEMENT TEST: the first clause is R119's diagonality in physics
    vocabulary -- a COSTUME CHANGE, and it must be declared as one.  The
    third clause is a naming of existing structure.  So only the middle
    clause could be new, and that is where the test bites.

    SCOPE / CONTENT TEST ON THE PARENTHESIS.  R175c's five debts are:
    neutrino oscillations (interference BETWEEN sectors), the strong
    force (a COUPLING), K41's cascade (a FLUX), GW propagation (a
    source-to-field MAP), and the Born rule's non-uniformity (an
    OFF-DIAGONAL element).  SO 'FLUX' AND 'OFF-DIAGONAL' ARE TWO OF THE
    FIVE INSTANCES OF THE ONE DEBT -- and R175c attaches the FLUX to the
    CASCADE and the OFF-DIAGONAL to the BORN RULE, NOT to 'interaction'
    and 'kinetic' respectively.

    THE PROPOSED PAIRING IS THEREFORE A NEW ASSIGNMENT, NOT A CITATION,
    AND HALF OF IT IS WRONG:
      kinetic = off-diagonal   SOUND -- a kinetic term is precisely an
                               off-diagonal element in the position basis;
      interaction = flux       NOT SOUND -- a flux is TRANSPORT (R175a
                               attaches it to the cascade), while an
                               interaction is a COUPLING BETWEEN
                               CONFIGURATIONS, which is ALSO off-diagonal.

    SO KINETIC AND INTERACTION ARE NOT TWO FACES: BOTH ARE OFF-DIAGONAL
    CONTENT.  They differ in WHAT the off-diagonal element connects, not
    in kind.  The 'two faces' framing re-splits a debt R175c had already
    collapsed -- it un-does the one-debt consolidation while citing it.
""")
print("""
(c) WHAT SURVIVES, AND IT IS THE FRAME WITHOUT ITS PARENTHESIS:
      ENERGY IS ENTIRELY POTENTIAL (= R119 in physics costume, declared);
      KINETIC AND INTERACTION ARE BOTH OFF-DIAGONAL AND ARE THE SAME DEBT
        (= R175c's one-debt row, NOT a new two-face split);
      THE GRADIENT IS A GRAPH-EDGE OPERATOR, NOT A DERIVATIVE (a naming).
""")
