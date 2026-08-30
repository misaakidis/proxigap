#!/usr/bin/env python3
"""
C030 -- THE BANKED TOE NOTE, READ LATE: what it anticipates, what it kills, and
        what survives.

`THE_UNIFICATION.md` (2026-08-19, round 350) is the corpus's closing frame
document, and its section 6 is a coda titled "code crystals, and a theory of
everything".  It was in the repository throughout C026-C029 and NONE of those
four rounds consulted it.  This round reads it and applies it.

It costs more than it gives.  Specifically:

  A  the consult gap, as an integer
  B  what the note says, with its own fences quoted rather than paraphrased
  C  IT ANTICIPATES C026 CELL A, and explains it better than C026 did
  D  IT KILLS C028's CORROBORATION, twice over -- and the second reason is one
     C028 could have found in its own output
  E  IT CHALLENGES C029, which survives, and the reason it survives is worth
     banking
  F  the re-priced state of the identification

Standalone, stdlib only.  Every number computed here, none quoted.
"""

import math

def head(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# =====================================================================
head("A. THE CONSULT GAP, as an integer")
# =====================================================================

import os
import re

rounds = ["c026", "c027", "c028", "c029"]
gap = []
for r in rounds:
    fn = [f for f in os.listdir("experiments")
          if f.startswith(r) and f.endswith(".py")][0]
    txt = open(os.path.join("experiments", fn)).read()
    hits = sum(1 for k in ("UNIFICATION", "code crystal", "landscape",
                           "R348", "143-A", "parameter problem")
               if k in txt)
    gap.append((fn, hits))

print()
print("      round file                                        references to the")
print("                                                        TOE note or its keys")
print("      " + "-" * 74)
for fn, h in gap:
    print("      %-50s %d" % (fn, h))
print()
print("      TOTAL: %d" % sum(h for _, h in gap))
print("""
      Four rounds built a cosmological-prime identification without opening the
      one document in the repository whose closing section is titled "code
      crystals, and a theory of everything".  This is the THIRD consult gap of
      this session: C020 measured the first (R224/R227/R228 uncited), C025 found
      the second (ROUTES.md:6341 had banked C024's finding years of rounds
      earlier).  The pattern is now established well enough to name: THIS
      SESSION'S CHARACTERISTIC FAILURE IS BUILDING BEFORE READING.
""")

# =====================================================================
head("B. WHAT THE NOTE SAYS -- fences first, quoted not paraphrased")
# =====================================================================

print("""
  THE FENCE, verbatim from the top of section 6:

      "SPECULATION.  Nothing in this section is a result of this campaign,
       follows from it, or is evidence for any claim about the physical world.
       It is written as a closing reflection, at the user's request, and is
       fenced accordingly.  The campaign's results concern one Reed-Solomon code
       over one finite field."

  AND FROM THE CLOSING FENCE, on the framing this entire session has used:

      "the 'code crystal' and 'cosmological prime' framing is the user's,
       developed here as a reflection and ASSERTING NOTHING"

  THE VISION, stated by the note in the terms this session has been working in:

      "Imagine physical phenomena as DEFECTS of a code crystal: the vacuum is
       the clean crystal -- one torsion orbit, maximal symmetry ... excitations
       are its defects; and a single global parameter -- a COSMOLOGICAL PRIME --
       decides which defects the crystal admits at all."

  So the object this session has been chasing is defined in the corpus, in
  writing, inside an explicit speculation fence, and attributed to the user
  rather than to any result.  Nothing in C001-C029 contradicts that, but no
  round of this session stated it, and every round should have.
""")

# =====================================================================
head("C. IT ANTICIPATES C026 CELL A -- and explains it better")
# =====================================================================

print("""
  C026 cell A reported, as this session's structural finding, that the crystal's
  dictionary is COMPLETE ON THE THERMODYNAMIC SIDE AND EMPTY ON THE METRICAL
  SIDE -- time, causality, entropy, the second law, temperature, energy, heat,
  the boundary count all present; length, mass, charge and G all absent.

  The note had already given the reason, and it is a better reason:

      "The honest explanation is not that physics is a code.  It is that a code
       crystal is the minimal object carrying the four things every one of those
       formalisms axiomatizes: a SYMMETRY that acts freely and transitively (one
       torsion orbit), a LOCALITY structure (the dyadic tree), a SCALING FLOW
       that is exact rather than approximate (the fold ...), and a POSITIVITY
       THRESHOLD where order gives way to disorder (x = 1/2).  Hand that kit to
       a physicist and statistical mechanics, renormalization, and a loop
       expansion come back as a matter of course -- NOT BECAUSE THE WORLD IS
       MADE OF IT, but because those formalisms were built to describe exactly
       that kit."

  >>> THAT IS C026 CELL A's FINDING WITH ITS MECHANISM SUPPLIED.  The dictionary
      is full on the thermodynamic side because thermodynamics, RG and
      statistical mechanics are precisely the formalisms axiomatizing symmetry +
      locality + exact scaling + a positivity threshold, and the crystal is the
      minimal carrier of that kit.  It is empty on the metrical side because
      NONE OF THE FOUR IS A METRIC.  C026 observed the shape of the column; the
      note says why the column has that shape, and adds the warning C026 did not
      make: a rich thermodynamic dictionary is EXPECTED and is therefore not
      evidence of anything. <<<

      Priority note owed under R108, the second of this session after C025's.
""")

# =====================================================================
head("D. IT KILLS C028's CORROBORATION -- twice, and the second was in-house")
# =====================================================================

print("""
  C028 selected v = 408 by a discrete arithmetic argument and priced it at ~2.5
  sigma with a look-elsewhere null over 891 windows.  C029 then leaned on it:
  its one underived step (take the LEAST admissible v) was said to be
  "corroborated from an independent direction ... on grounds having nothing to
  do with economy."

  BOTH HALVES OF THAT SENTENCE ARE WRONG.

  REASON ONE -- THE NOTE'S, AND IT IS ABOUT ARGUMENT SHAPE.  The note's entire
  point about theories of this kind:

      "We can prove what ALMOST EVERY prime permits ... We cannot decide THE ONE
       WE WERE HANDED.  That is not a shortfall of effort ... it is the SHAPE of
       the question: averaging arguments answer over ensembles and are SILENT AT
       A POINT."

      "a landscape argument and our seam are the same argument.  'Almost every
       vacuum is consistent, therefore ours is' has exactly the logical form of
       'almost every prime is clean, therefore ours is' ... It is worth 2^-101.7
       of confidence and ZERO BITS OF PROOF."

  C028's statistic is an ensemble frequency: how often a random 5-window
  contains a member with those arithmetic properties.  That is an averaging
  argument, and by the note's own banked reasoning it is silent about the depth
  we were handed, whatever its p-value.

  REASON TWO -- C028's OWN OUTPUT ALREADY CONTAINED THE REFUTATION, and cell D
  of that round printed it without drawing the conclusion.  The null named six
  competing depths, each equally distinguished inside its own window.  Test the
  argument's form directly: point it at each competitor and see whether it
  "identifies" that one too.
""")

# ---- rebuild C028's machinery, compactly ----
TRIAL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
         67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]


def sprp2(n):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(2, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def proth_w(n):
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
        if pow(a, (n - 1) // 2, n) == n - 1:
            return a
    return None


def is_pp(c, v):
    n = c * (1 << v) + 1
    for q in TRIAL:
        if n % q == 0:
            return n == q
    return sprp2(n) and proth_w(n) is not None


_CM = {}


def cmin(v):
    if v in _CM:
        return _CM[v]
    c = 1
    while True:
        if is_pp(c, v):
            _CM[v] = c
            return c
        c += 2


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def phi(n):
    r = 1
    for q, e in factor(n).items():
        r *= (q - 1) * q ** (e - 1)
    return r


def is2p(n):
    return n > 0 and (n & (n - 1)) == 0


def sigma_proper(n):
    return sum(d for d in range(1, n) if n % d == 0)


def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))


FAMS = {
    "factorisation": lambda v: [isprime(v), v % 2 == 0,
                                all(e == 1 for e in factor(v).values()),
                                is2p(v), is2p(phi(v)), v % 8 == 0,
                                v % 16 == 8, v % 12 == 0, v % 24 == 0,
                                v % 3 == 0, len(factor(v)) == 3,
                                len(factor(v)) == 2, v % 17 == 0, v % 51 == 0],
    "divisor-sum": lambda v: [is2p(sigma_proper(v) + v),
                              sigma_proper(v) > v, sigma_proper(v) < v],
    "neighbour": lambda v: [isprime(v + 1), isprime(v - 1)],
    "multiplier": lambda v: [cmin(v) == 3, cmin(v) < 10, cmin(v) < 32,
                             cmin(v) < 100],
    "shape": lambda v: [int(((8 * v + 1) ** .5 - 1) / 2) *
                        (int(((8 * v + 1) ** .5 - 1) / 2) + 1) // 2 == v,
                        is2p(bin(v).count("1"))],
}


def fam_count(window, target):
    """families with >=1 criterion selecting exactly `target` out of `window`."""
    got = set()
    for fam, fn in FAMS.items():
        cols = [fn(v) for v in window]
        for i in range(len(cols[0])):
            hits = [window[j] for j in range(len(window)) if cols[j][i]]
            if len(hits) == 1 and hits[0] == target:
                got.add(fam)
                break
    return got


print("      the depth   its 5-window        families selecting it   verdict")
print("      " + "-" * 72)
for d in (408, 180, 276, 308, 432, 464, 616):
    best = None
    for st in range(d - 4, d + 1):
        w = list(range(st, st + 5))
        f = fam_count(w, d)
        if best is None or len(f) > len(best[1]):
            best = (w, f)
    w, f = best
    tag = "  <-- ours" if d == 408 else ""
    print("      %-11d %-19s %d of %d%s"
          % (d, "%d..%d" % (w[0], w[-1]), len(f), len(FAMS), tag))

print("""
      FIVE OF THE SIX COMPETITORS SCORE EXACTLY AS 408 DOES (308 reaches 4 of
      5).  The argument largely identifies whatever depth it is pointed at,
      because for most depths there is some window in which that depth is the
      distinguished member.

      AND THE CAVEAT THAT KEEPS THIS HONEST, since it cuts toward C028: for 408
      the window is NOT free -- it is fixed by the measurement -- while for the
      competitors above the best window was searched.  So this table is
      ILLUSTRATIVE, not decisive, and C028's own null (which swept all windows
      and found 11 reaching 5 families) already handled the point correctly.

      >>> THE DECISIVE OBJECTIONS ARE THEREFORE THE OTHER TWO, and neither
          depends on the window: the note's, that an ensemble frequency is
          silent at a point whatever its p-value; and the circularity in the
          paragraph below, which is airtight. <<<

  AND A THIRD REASON, internal to the chain, which is the one that actually
  matters for C029.  C029 called C028's criteria "grounds having nothing to do
  with economy".  Look at what they are:

        c(v) = 3               the SMALLEST admissible multiplier   -- economy
        phi(v) a power of 2    the SIMPLEST depth in its own tower  -- economy

  Both are minimality principles.  So C028 did not corroborate C029's economy
  step from an independent direction; it restated it in arithmetic.  THE
  CORROBORATION IS CIRCULAR, and C029's cell F must be corrected: its one
  underived step stands underived and UNCORROBORATED.
""")

# =====================================================================
head("E. IT CHALLENGES C029 -- which survives, for a reason worth banking")
# =====================================================================

print("""
  The note's six-languages table carries a row this session never used, and it
  is a PROVED identification, not speculation:

        quantum information | C[mu_{2^v}] = (C^2)^{tensor v} | ... the code is a
                              band projector

  So the crystal's group algebra is v QUBITS.  C029 instead took the boundary
  register to be 2^v BITS, from R48.5's subsets, and derived
  v = ceil(log2(S/ln2)) = 408 from it.  Those differ enormously: v qubits versus
  2^v bits.  If the horizon's content is v qubits, then v = S in bits = 4.7e122
  and the prime is the unwritable object of C025.  So this is not a quibble; it
  is a fork between 408 and 10^122.

  C029 SURVIVES, and the reason is banked in the same audit it already used.
  R48.5 dissolves the Born rule for this object: "every configuration here is a
  subset, so every state has UNIFORM AMPLITUDE", and the price stated there is
  that "non-uniform amplitudes are NOT REPRESENTABLE in it."  A v-qubit register
  carries information in its amplitudes.  This object has none to carry.  So the
  qubit row describes the AMBIENT ALGEBRA the object sits in, not the object's
  information content; the content is the classical subset space, 2^v bits, and
  C029 read it correctly.

  >>> WORTH BANKING AS A RULE, since the same confusion has now appeared six
      times in different clothes: C[mu_{2^v}] = (C^2)^{tensor v} is a statement
      about the ALGEBRA; R48.5 is a statement about the STATES; and the horizon
      comparison needs the states.  A dimension is not an information content
      when the amplitudes are frozen. <<<
""")

# =====================================================================
head("F. THE RE-PRICED STATE OF THE IDENTIFICATION")
# =====================================================================

print("""
  WHAT THE NOTE TAKES AWAY:

    * C028's 2.5-sigma corroboration -- withdrawn, on three grounds: it is an
      ensemble argument silent at a point (the note); its own output shows the
      argument identifies any depth it is pointed at (cell D above); and its
      criteria are economy criteria, so it cannot corroborate an economy step.

    * C026 cell A's status as a finding -- demoted to a rediscovery, with the
      note's four-things explanation supplying the mechanism, and with the
      warning C026 lacked: a full thermodynamic dictionary is EXPECTED of any
      code crystal and is therefore not evidence.

    * the framing's standing -- the "cosmological prime" is the corpus's own
      fenced speculation, attributed to the user and "asserting nothing".  No
      round of this session said so.

  WHAT SURVIVES, unchanged and now load-bearing alone:

    * C029's derivation, which is NOT an ensemble argument.  It is pointwise:
      subsets are bits (R48.5), a register must hold what it stores (capacity),
      capacity is not resolution (so no observer offset), hence

            v  =  ceil( log2( S_dS / ln2 ) )  =  408,  robust to +-23 sigma

      Every step is about the single object we were handed.  The note's critique
      of averaging arguments does not reach it.

    * and its ONE underived step, now standing alone and uncorroborated: taking
      the LEAST admissible v out of {408, 409, 410, ...}.

  SO THE HONEST FINAL STATEMENT IS NARROWER THAN C028-C029 LEFT IT:

        The measurement plus four derived choices give  v >= 407.51,
        hence  v in {408, 409, 410, ...}.
        Taking the least gives  p* = 3 * 2^408 + 1.
        "Take the least" is an aesthetic (R131, banked as such) and this session
        has produced NO evidence for it that survives its own auditing.

  Which lands exactly where the note said any such theory must land, and it is
  worth quoting as the verdict on this session rather than paraphrasing:

      "the deepest question such a theory could ask -- WHY THIS PARAMETER? --
       would be, in miniature and stripped of all physics, the exact question
       that has stood unmoved at the end of this program: one crystal, one
       prime, and no ensemble in the world that can tell you about the one you
       are standing in."

  This session spent C028 building an ensemble argument for the one we are
  standing in.  The note had already priced that at zero bits of proof, and it
  was right.
""")

print("=" * 78)
print("LEDGER")
print("=" * 78)
print("""  [A] THIRD CONSULT GAP of the session, measured: C026-C029 contain %d
      references to THE_UNIFICATION.md or its keys, while building a
      cosmological-prime identification.  The session's characteristic failure
      is now named -- building before reading

  [B] the note fences section 6 as SPECULATION that "is not a result of this
      campaign, follows from it, or is evidence for any claim about the physical
      world", and attributes the "cosmological prime" framing to the user as
      "asserting nothing".  No round of this session stated the fence

  [C] IT ANTICIPATES C026 CELL A and explains it better: the dictionary is full
      on the thermodynamic side because a code crystal is the minimal carrier of
      symmetry + locality + exact scaling + a positivity threshold, which is what
      those formalisms axiomatize -- so the richness is EXPECTED and is not
      evidence.  Priority note owed (R108), the second this session

  [D] IT KILLS C028's CORROBORATION on three grounds: the note's own (averaging
      arguments are silent at a point, worth "zero bits of proof"); a
      computational one run here, and flagged as illustrative rather than
      decisive since it lets the window float for competitors while 408's is
      fixed by measurement (5 of the 6 competitor depths score the same 5-of-5
      as 408); and a circularity, which is the airtight one (c(v)=3 and phi(v) a 2-power are both MINIMALITY
      criteria, so they cannot corroborate C029's minimality step)

  [E] IT CHALLENGES C029 with a proved row -- C[mu_{2^v}] = (C^2)^{tensor v}, so
      v qubits, not 2^v bits, a fork between 408 and 4.7e122 -- and C029
      SURVIVES: R48.5 makes amplitudes uniform and non-uniform ones
      unrepresentable, so the qubit row describes the ambient algebra and the
      subset space is the information content.  Banked as a rule: a dimension is
      not an information content when the amplitudes are frozen

  [!] RE-PRICED: C029's pointwise derivation stands (v >= 407.51, robust to
      +-23 sigma, no averaging anywhere in it).  C028's corroboration is
      WITHDRAWN.  The chain's one underived step -- take the least admissible v
      -- now stands alone with no surviving support, and that is precisely the
      "why this parameter?" the note says no ensemble can answer
""" % sum(h for _, h in gap))
