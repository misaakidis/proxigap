#!/usr/bin/env python3
"""R268 -- §D the singular-substrate meta-law under R214 at full strength,
§E the Ledger.lean register (cost estimate only).

Adjudicates notes/last_brainstorm_five_composes.md §D and §E.

THE CANDIDATE META-LAW: "every multiplicity the model's dictionary encounters
resolves to OBSERVER-SIDE plurality over a SINGULAR substrate object", with
exactly one open exception (the sporadic sector), and harith as the conjecture
that the exception is as-chance.

R214 AT FULL STRENGTH means both tests run and one counterexample kills it.

Sections
  A  the five claimed instances, audited against the banked rows
  B  THE COUNTEREXAMPLE: R258's census, sides tabulated
  C  the restatement test: what R261's costume registry already says
  D  the exception clause: is the R266 composition an edge or a rhyme?
     (the two relations recomputed, not cited)
  E  §E's tier table and cost estimate
"""

import itertools
from math import comb

SEP = "=" * 78
P, N = 97, 16
HALF = N // 2


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


# ---------------------------------------------------------------- A
hdr("A.  THE FIVE CLAIMED INSTANCES, AUDITED AGAINST THE BANKED ROWS")
rows = [
    ("one clock, many meters", "R240",
     "HOLDS",
     "the banked row is titled ONE.CLOCK.MANY.METERS...; its content is the"
     " clock table plus the reciprocity divergence"),
    ("one boundary type, many question-horizons", "R258",
     "INVERTED -- see (B)",
     "R258 banks SIX horizon-like boundaries in FIVE coordinates on THREE"
     " sides and 'NO TWO ARE THE SAME BOUNDARY'"),
    ("one unit group, four gauge hats", "R236",
     "HOLDS ONLY AT COMMON-ACTOR GRADE",
     "R261a: 'the unit group is the common actor', NEVER 'these are the same"
     " phenomenon' (R236's CORRECTED scope)"),
    ("one split, many costume families", "R261",
     "MIS-CITED",
     "the registry is a method row with FOUR grades, an admission rule and a"
     " negative space -- not 'one split with many families'"),
    ("one erasure register, four theory names", "R148",
     "HOLDS",
     "R261a's FOUR-NAMES-ONE-REFERENT grade is seeded from exactly this"
     " (GR / quantum-information / thermodynamics / coding)"),
]
print(f"   {'claimed instance':<42} {'cite':<6} {'verdict':<32} why")
for a, b, c, d in rows:
    print(f"   {a:<42} {b:<6} {c:<32} {d}")
held = sum(1 for _, _, v, _ in rows if v == "HOLDS")
print(f"   => {held} of {len(rows)} hold as stated; one holds only at a weaker")
print("      grade; one is mis-cited; one is INVERTED and kills the law.")

# ---------------------------------------------------------------- B
hdr("B.  THE COUNTEREXAMPLE -- R258's CENSUS, SIDES TABULATED")
print("   R258a, verbatim: 'the unique-decoding horizon is ONE OF SIX banked")
print("   horizon-like boundaries, in FIVE coordinates, on THREE sides, and NO")
print("   TWO ARE THE SAME BOUNDARY.'")
census = [
    ("(a) the erasure step", "step index", "dynamics, universal", False),
    ("(b) the budget boundary", "budget w", "observer", True),
    ("(c) the unique-decoding horizon", "w", "observer", True),
    ("(d) the list-decoding band ends", "rate/distance delta", "domain", False),
    ("(e) brightness expiry", "weight-vs-size", "domain/type", False),
    ("(f) the ledger's edge", "the prime p", "arithmetic/ensemble", False),
]
print()
print(f"   {'boundary':<34} {'coordinate':<22} {'side':<22} {'observer-side?':>14}")
for a, b, c, d in census:
    print(f"   {a:<34} {b:<22} {c:<22} {str(d):>14}")
obs = sum(1 for *_, d in census if d)
print(f"   observer-side: {obs} of {len(census)};  NOT observer-side:"
      f" {len(census)-obs} of {len(census)}")
print("   => FOUR OF SIX BANKED BOUNDARIES ARE NOT OBSERVER-SIDE, they sit in")
print("      FOUR DIFFERENT COORDINATES, and R258 states explicitly that no two")
print("      are the same boundary.  THIS IS A SUBSTRATE/DOMAIN-SIDE PLURALITY")
print("      OF DISTINCT OBJECTS, and it is one of the meta-law's OWN cited")
print("      instances.  THE LAW IS REFUTED BY A ROW IT CITED AS SUPPORT.")

# ---------------------------------------------------------------- C
hdr("C.  THE RESTATEMENT TEST -- WHAT THE COSTUME REGISTRY ALREADY SAYS")
grades = [
    ("IDENTITY", "layers = frequency shells = flux classes (R142d/R155)",
     "a banked EQUALITY"),
    ("FOUR-NAMES-ONE-REFERENT", "R148 item d's horizon package",
     "four theory names on ONE data package"),
    ("COMMON-ACTOR", "the unit group's four hats (R236, corrected scope)",
     "NEVER 'the same phenomenon'"),
    ("DUAL-FACE", "R257's lifetime law; R254's family P",
     "two faces of OPPOSITE monotonicity"),
]
print(f"   {'registry grade':<26} {'seed entry':<46} note")
for a, b, c in grades:
    print(f"   {a:<26} {b:<46} {c}")
print()
print("   THE META-LAW'S ONE SENTENCE MERGES ALL FOUR.  R261a's admission rule")
print("   exists to prevent exactly that: 'RESEMBLANCE AND SHARED WORDS ARE")
print("   INADMISSIBLE', and R236's corrected scope forbids reading common-actor")
print("   as identity.  So where the law is TRUE it is the registry restated at")
print("   a COARSER grade -- and coarsening a graded device is not a")
print("   consolidation, it is a loss.  BOTH R214 TESTS THEREFORE FAIL:")
print("     RESTATEMENT: it restates R261a, merging four grades into one")
print("     SCOPE:       R258's census is a counterexample among its own cites")

# ---------------------------------------------------------------- D
hdr("D.  THE EXCEPTION CLAUSE -- EDGE OR RHYME?  (recomputed, not cited)")


def inv(a, p=P):
    return pow(a % p, p - 2, p)


def prim_root(n, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, d, p) != 1 for d in range(1, n)):
            return w
    raise RuntimeError


W = prim_root(N, P)
MU = [pow(W, j, P) for j in range(N)]


def fold0(cfg):
    """the canonical fold's image as a multiset of antipodal-pair sums."""
    v = [0] * N
    for a in cfg:
        v[a] = 1
    return tuple((v[j] + v[j + HALF]) for j in range(HALF))


def syn(cfg, q=2):
    return tuple(sum(pow(MU[a], r, P) for a in cfg) % P for r in range(1, q + 1))


t = 6
cf = list(itertools.combinations(range(N), t))
foldcls, syncls = {}, {}
for c in cf:
    foldcls.setdefault(fold0(c), []).append(c)
    syncls.setdefault(syn(c), []).append(c)
fold_disjoint = {(a, b) for v in foldcls.values()
                 for a, b in itertools.combinations(v, 2) if not set(a) & set(b)}
win_disjoint = {(a, b) for v in syncls.values()
                for a, b in itertools.combinations(v, 2) if not set(a) & set(b)}
inter = fold_disjoint & win_disjoint
print("   THE PROPOSED COMPOSITION: 'the substrate's only multiplicity' (the")
print("   sporadic sector) and 'the pencil's only forgetful member' (gamma = 0)")
print("   may be the same singularity seen twice.")
print(f"   {'relation':<44} {'disjoint pairs at (16,6,q=2,p=97)':>34}")
print(f"   {'FOLD relation (gamma = 0 collisions)':<44} {len(fold_disjoint):>34}")
print(f"   {'WINDOW relation (the census/sporadics)':<44} {len(win_disjoint):>34}")
print(f"   {'INTERSECTION':<44} {len(inter):>34}")
print("   => the two objects are DIFFERENT RELATIONS with a small intersection")
print("      (R253's banked 896 / 24 / 8, recomputed here).  Two singularities")
print("      of two different relations sharing the word 'only' is a RHYME, and")
print("      R261a's admission rule makes a rhyme INADMISSIBLE to the registry.")
print("      NOT AN EDGE.  And with the law refuted there is nothing for an")
print("      exception clause to except from.")
print("   THE HARITH RE-DESCRIPTION IS PRICED AT ZERO: 'harith is the conjecture")
print("   that the substrate's only multiplicity carries no structure' identifies")
print("   a question and identifying a question passes no bits (R253's own")
print("   pricing; R247's counting law).  FAMILY B, NO ROUTE.")

# ---------------------------------------------------------------- E
hdr("E.  §E -- THE Ledger.lean REGISTER (cost estimate; NO formalizer spawned)")
print("   THE TARGET: R247's cutoff theorem -- 'the sporadic norms are a FIXED")
print("   FINITE list of NONZERO integers; therefore for admissible p above")
print("   every prime factor of that list, N(p) = 0 NECESSARILY'.")
print()
tiers = [
    ("TIER 1  the abstract cutoff lemma", "30-60 lines", "hours", "LOW RISK",
     "for a finite list L of NONZERO integers, p prime, p | x, x in L => p <= |x|;"
     " so above max |x| nothing divides.  This IS Nat.le_of_dvd + Finset.max"),
    ("TIER 2  the bridge to the crystal", "300-800 lines", "days", "REAL RISK",
     "define the sporadic delta list, Algebra.norm over the cyclotomic field,"
     " and N(p); needs the IsCyclotomicExtension API at working strength"),
    ("TIER 3  the explicit n = 16 instance", "certificate-heavy", "days",
     "MEDIUM RISK",
     "415 orbits / 23 distinct norms at (16,8) via native_decide, in the"
     " program's existing certificate style"),
]
print(f"   {'tier':<34} {'size':<18} {'time':<8} {'risk':<12} content")
for a, b, c, d, e in tiers:
    print(f"   {a:<34} {b:<18} {c:<8} {d:<12} {e}")
print()
print("   THE HONEST ASSESSMENT, WHICH IS THE REGISTER'S REAL CONTENT:")
print("   the LEAN value is concentrated in TIER 1, which is nearly")
print("   content-free -- it is Nat.le_of_dvd wearing a ledger -- while the")
print("   load-bearing hypothesis lives in TIER 2 and is, in R247's own words,")
print("   VERIFIED rather than proved: 'the load-bearing hypothesis is")
print("   nonzero-ness and it is verified: min |Norm| over sporadic orbits =")
print("   512 > 0'.  A formalization would therefore machine-check the trivial")
print("   half and carry the substantive half as a HYPOTHESIS.")
print("   RECOMMENDATION: register; do not spawn now; if spawned, spawn for")
print("   TIER 1 plus a CONDITIONAL statement with nonzero-ness explicit as a")
print("   hypothesis -- which is honest, matches the spine's fence discipline,")
print("   and is worth about a day of an opus formalizer.")
print("   SPINE CONTEXT (measured): 46,247 lines of Lean across Proxigap/,")
print("   zero sorry, CodeCrystal.lean's type-level conventions the model.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY")
for line in [
    "[A] instance audit: 2 hold, 1 only at a weaker grade, 1 mis-cited,",
    "    1 INVERTED",
    "[B] THE META-LAW IS REFUTED by R258's census -- four of six banked",
    "    boundaries are not observer-side and no two are the same",
    "[C] and where true it RESTATES R261a's registry at a coarser grade,",
    "    merging four grades the registry exists to keep apart",
    "[D] the exception clause: RHYME, not edge (896 / 24 / 8 recomputed);",
    "    the harith re-description is priced at zero bits",
    "[E] Ledger.lean registered with a three-tier estimate and the honest",
    "    assessment: Tier 1 is near-vacuous, the content is a hypothesis",
]:
    print("   " + line)
print()
print("   THE COUNTEREXAMPLE IS THE FINDING, exactly as the brief pre-registered.")
print("   COUNTING LAW: a refuted meta-law and a formalization register supply")
print("   no constraint, bound or computation on harith.  BIT-GAIN 0.0000.")
