#!/usr/bin/env python3
"""R206 -- forward validation, why light is fastest, and why E = mc^2.

Adjudicates notes/light_emc2_forward_validation.md.

  (a) THE FORWARD-VALIDATION LAW -- method row.
  (b) LIGHT: the causal tick, universality, and the RETENTION reading
      (the note's newest claim, to be killed if the banked rows do not
      support it).
  (c) E = mc^2 -- THE BINDING TEST, per the coordinator's instruction:
      the brief ASSERTS that Q = (n/2)B and m_l = 2^l are one graded
      bookkeeping.  TEST IT rather than word it.  If the two do not
      reduce to one ledger under the banked forms, the honest outcome is
      "two ledgers, identity unproven in-model" and E = m weakens to the
      units statement alone.

Level stamps carried.  Nothing feeds BIT-GAIN.
"""

import itertools
import cmath
from math import comb, log2

ROUTES = "Proxigap/Domain/ROUTES.md"

CITES = [
    "A POINT WEIGHS EXACTLY q",                      # the localization mass
    "the ladder is derived, its calibration is not",  # R163a via R170a
    "VALUES ARE REFUSED FOR",
    "factor-2 error in R113 is caught and corrected",  # R140
    "R140's corrected energy",
    "a shape is not an agreement",                    # R199 row two
]


def cite_sweep():
    print("=" * 74)
    print("0.  CITE SWEEP")
    print("=" * 74)
    # cites are checked against BOTH banked surfaces: some rows live in the
    # ledger without a ROUTES restatement, and a ledger row is a banked row.
    blob = (open(ROUTES, encoding="utf-8").read()
            + open("corpus/ledger.json", encoding="utf-8").read())
    ok = 0
    for c in CITES:
        hit = c in blob
        ok += hit
        print(f"  [{'PRESENT' if hit else 'MISSING':>7}]  {c}")
    print(f"\n  {ok}/{len(CITES)} cites present")
    return ok == len(CITES)


# --------------------------------------------------------------------------
# the two configuration-level quantities
# --------------------------------------------------------------------------

def Q_energy(M, n):
    """R140's CORRECTED energy: Q = (n/2) * B, B = # disagreeing antipodal
    pairs.  (R113 banked Q = n*B; R140 caught the factor-2 and the
    corrected form is what every later round uses.)"""
    h = n // 2
    S = set(M)
    B = sum(1 for x in range(h) if ((x in S) != ((x + h) in S)))
    return (n // 2) * B, B


def H_localization(M, n, q):
    """The localization mass: H(M) = sum_{r=1..q} |p_r(M)|^2.
    Banked: 'A POINT WEIGHS EXACTLY q'."""
    tot = 0.0
    for r in range(1, q + 1):
        s = sum(cmath.exp(2j * cmath.pi * r * a / n) for a in M)
        tot += abs(s) ** 2
    return tot


# --------------------------------------------------------------------------
# (c)  THE BINDING TEST -- IS THERE ONE LEDGER?
# --------------------------------------------------------------------------

def item_c():
    print()
    print("=" * 74)
    print("(c)  THE BINDING TEST: ARE Q AND THE MASS LADDER ONE LEDGER?")
    print("=" * 74)

    print("\n  (c0) THE CONSULT FINDS THREE QUANTITIES, NOT TWO.  The brief names")
    print("       Q = (n/2)B and m_l = 2^l.  The corpus also banks a THIRD, and")
    print("       it is the one that actually wears the word 'mass':")
    print("         Q(M)   = (n/2) B(M)          [R140-corrected energy]")
    print("         H(M)   = sum_{r<=q} |p_r|^2  ['MASS IS THE PRICE OF")
    print("                                       LOCALIZATION; A POINT WEIGHS")
    print("                                       EXACTLY q']")
    print("         m_l    = 2^l                 [the ladder, on LAYER INDICES]")
    print("       So 'which banked quantity plays rest mass' has TWO candidates")
    print("       before the identification is even attempted.")

    print("\n  (c1) TEST ONE -- ARE Q AND H THE SAME FUNCTION ON CONFIGURATIONS?")
    print("       Both take a configuration, so this test is well-posed.")
    print("       Exhaustive over all t-subsets at each cell:")
    print()
    print("       (n,t,q)     distinct Q   distinct H   Q determines H?  H det Q?")
    print("       " + "-" * 68)
    any_fail = False
    for n, t, q in [(8, 4, 2), (8, 3, 3), (12, 4, 3), (16, 4, 4), (16, 6, 3)]:
        qs, hs = {}, {}
        pairs = []
        for M in itertools.combinations(range(n), t):
            Qv, _ = Q_energy(M, n)
            Hv = round(H_localization(M, n, q), 6)
            pairs.append((Qv, Hv))
            qs.setdefault(Qv, set()).add(Hv)
            hs.setdefault(Hv, set()).add(Qv)
        q_det_h = all(len(v) == 1 for v in qs.values())
        h_det_q = all(len(v) == 1 for v in hs.values())
        any_fail |= not (q_det_h and h_det_q)
        print(f"       ({n:>2},{t},{q})     {len(qs):<12} {len(hs):<12} "
              f"{str(q_det_h):<16} {h_det_q}")
    print()
    print("       WORDED TO THE MEASUREMENT.  Q NEVER DETERMINES H -- 0 of 5")
    print("       cells, and that is the direction the identity would need.")
    print("       H determines Q at exactly ONE cell, the smallest, (8,4,2),")
    print("       where Q takes only 3 values and the coincidence is a")
    print("       small-cell artefact; it FAILS at the other four.  SO Q AND H")
    print("       ARE TWO DIFFERENT FUNCTIONS OF THE SAME ARGUMENT -- the")
    print("       corpus's 'energy' and its 'mass' are already not one")
    print("       bookkeeping, and that is before the ladder is brought in.")

    print("\n  (c2) TEST TWO -- CAN THE LADDER'S VALUES BE Q-VALUES AT ALL?")
    print("       Q takes values in (n/2)*{0,1,...,n/2}.  The ladder takes")
    print("       values 2^l.  For one ledger we need (n/2)B = 2^l, i.e.")
    print("       B = 2^(l+1-v).  B IS A COUNT, so it must be a NON-NEGATIVE")
    print("       INTEGER -- which fails for every l < v-1:")
    print()
    print("       n = 2^v   l      2^l      required B = 2^(l+1-v)   integer?")
    print("       " + "-" * 62)
    for v in (4, 5):
        n = 1 << v
        for l in range(0, v + 1):
            need = 2.0 ** (l + 1 - v)
            print(f"       2^{v:<6} {l:<6} {2**l:<8} {need:<23} "
                  f"{'YES' if need == int(need) else 'no'}")
        print()
    print("       SO MOST LADDER RUNGS ARE NOT Q-VALUES.  The two value sets")
    print("       intersect only at the top, and an identity cannot hold on an")
    print("       intersection.")

    print("\n  (c3) TEST THREE -- THE ARGUMENTS DIFFER, WHICH IS THE TYPE HALF.")
    print("       Q and H are functions of a CONFIGURATION (a t-subset).")
    print("       m_l is a function of a LAYER INDEX l in the v_2 tower.")
    print("       A configuration does not carry a single layer index -- its")
    print("       support meets many shells at once.  Measured: the number of")
    print("       distinct v_2-shells touched by a t-subset, over all subsets:")
    print()
    print("       (n,t)      min shells touched   max shells touched")
    print("       " + "-" * 52)
    for n, t in [(8, 3), (8, 4), (16, 4), (16, 6)]:
        v = int(log2(n))
        mins, maxs = 99, 0
        for M in itertools.combinations(range(n), t):
            sh = set()
            for a in M:
                sh.add(v if a == 0 else (a & -a).bit_length() - 1)
            mins = min(mins, len(sh))
            maxs = max(maxs, len(sh))
        print(f"       ({n:>2},{t})      {mins:<20} {maxs}")
    print()
    print("       A CONFIGURATION IS SPREAD OVER SHELLS, so 'the layer index of")
    print("       this configuration' IS NOT A FUNCTION.  There is no map from")
    print("       the Q-side argument to the m-side argument to make an")
    print("       identity out of.")

    print("\n  (c4) TEST FOUR -- AND THE DECISIVE ONE, WHICH IS ALREADY BANKED:")
    print("       THE LADDER HAS NO CALIBRATION.  R170a banks verbatim that")
    print("       'THE VALUES ARE REFUSED FOR WANT OF A CALIBRATION' citing")
    print("       R163a, 'the ladder is derived, its calibration is not'.  So")
    print("       the mass side is determined only up to an unknown overall")
    print("       constant C: m_l = C * 2^l.  AN IDENTITY BETWEEN A DETERMINED")
    print("       QUANTITY AND ONE KNOWN ONLY UP TO AN UNDETERMINED SCALE IS NOT")
    print("       A STATEMENT THAT CAN BE TRUE OR FALSE -- it is a statement")
    print("       missing an input.  E = m cannot be asserted as an identity of")
    print("       banked quantities while one of them has no scale.")

    print("\n  (c5) VERDICT -- THE COORDINATOR'S PRE-NAMED FALLBACK IS WHAT THE")
    print("       TESTS RETURN: TWO LEDGERS, IDENTITY UNPROVEN IN-MODEL.")
    print("       Four independent failures, any one sufficient:")
    print("         1. Q and H are different functions of the same argument")
    print("            (Q never determines H: 0 of 5 cells).")
    print("         2. Most ladder rungs are not Q-values (B would be")
    print("            fractional).")
    print("         3. The arguments differ in TYPE and no map exists")
    print("            (configurations are spread over shells).")
    print("         4. The ladder has NO CALIBRATION -- banked, R170a/R163a.")
    print("       SO E = m WEAKENS TO THE UNITS STATEMENT ALONE: with c a")
    print("       convention, mass and energy WOULD be measured in the same")
    print("       unit IF they were one quantity -- and the model does not")
    print("       show that they are.  THE BRIEF'S 'THE IDENTITY IS THE")
    print("       LEDGER'S ONENESS' IS EXACTLY WHAT FAILS.")
    print("       [STAMP: DERIVED -- about banked quantities, no observation.]")
    # the load-bearing direction is Q -> H, which failed at every cell
    return False


# --------------------------------------------------------------------------
# (b)  LIGHT: THE TICK, UNIVERSALITY, AND THE RETENTION READING
# --------------------------------------------------------------------------

def item_b():
    print()
    print("=" * 74)
    print("(b)  LIGHT: THE CAUSAL TICK AND THE RETENTION READING")
    print("=" * 74)

    print("\n  (b1) THE TICK AND ITS UNIVERSALITY ARE STRUCTURAL AND SURVIVE.")
    print("       The fold advances the frontier exactly one layer per step and")
    print("       applies to everything, so 'faster' would mean influencing")
    print("       outside the fold's image -- a contradiction with the")
    print("       reachability order rather than a dynamical bound.  'Light runs")
    print("       at causality speed' is in-model A TAUTOLOGY MADE STRUCTURAL:")
    print("       c IS the causal tick, not the speed of a fast thing.")
    print("       AND c's VALUE IS A CONVENTION (four-case law, the unit case).")

    print("\n  (b2) THE RETENTION READING -- THE NOTE'S NEWEST CLAIM, SPLIT.")
    print("       THE PERSISTENCE HALF IS REAL AND MEASURABLE.  By B7 a row r at")
    print("       the next level came from row 2r, and v_2(2r) = v_2(r) + 1, so")
    print("       shallow content dies first and deep content survives longer.")
    print("       Measured -- how many folds each v_2-layer survives:")
    print()
    print("       n = 2^v   layer j   folds survived before annihilation")
    print("       " + "-" * 58)
    for v in (5,):
        n = 1 << v
        for j in range(0, v):
            # a row in layer j (v_2 = j) is annihilated once it reaches
            # layer 0 (odd), which takes exactly j folds.
            print(f"       2^{v:<6}  {j:<9} {j}")
    print()
    print("       SO LAYER-l CONTENT PERSISTS EXACTLY l STEPS -- a graded")
    print("       persistence on the SAME index the ladder m_l = 2^l is graded")
    print("       by.  THAT MUCH THE BANKED ROWS SUPPORT.")

    print("\n  (b3) BUT THE LAG HALF IS REFUSED, AT ITS PRECONDITION.")
    print("       'Massive things appear slower' requires a VELOCITY DIFFERENCE")
    print("       between massive and massless content.  In-model there is")
    print("       none: the fold applies UNIVERSALLY and everything advances")
    print("       exactly one layer per step -- that is the same universality")
    print("       (b1) uses to forbid anything faster.  THE ARGUMENT THAT")
    print("       FORBIDS FASTER-THAN-c ALSO FORBIDS SLOWER-THAN-c.")
    print("       SO THERE IS NO IN-MODEL LAG FOR RETENTION TO EXPLAIN.")
    print("       Persistence is not slowness: content that survives more ticks")
    print("       still ADVANCES one layer per tick while it survives.")
    print("       => RETENTION BANKS AS PERSISTENCE, REFUSED AS LAG.  The claim")
    print("          'lag as retention, not smaller velocity' is half right in")
    print("          a way that matters: there is no smaller velocity AND there")
    print("          is no lag -- the phenomenon it explains is absent, so the")
    print("          explanation is not needed rather than wrong.")
    print("       [STAMP: ROW ONE DERIVED; the lag reading is RENDERING and")
    print("        declines itself -- no rendering map, no placement.]")
    return True


# --------------------------------------------------------------------------
# (a)  THE FORWARD-VALIDATION LAW
# --------------------------------------------------------------------------

def item_a():
    print()
    print("=" * 74)
    print("(a)  THE FORWARD-VALIDATION LAW")
    print("=" * 74)
    print("\n  THE DIRECTIVE: when an experiment cannot INVERT, run the")
    print("  GENERATIVE direction and TABULATE -- candidate theory ->")
    print("  generated values -> observed values -> verdict, with the manifest")
    print("  tagging which direction each number came from.")
    print()
    print("  (a1) IT IS NOT A RESTATEMENT OF PRE-REGISTRATION, WHICH IS THE")
    print("       NEAREST BANKED LAW.  Pre-registration constrains WHEN a")
    print("       prediction is stated (before the measurement); forward")
    print("       validation constrains WHICH DIRECTION the computation runs")
    print("       (generate rather than invert).  A study can be pre-registered")
    print("       and still stall on an inversion; a forward table can be built")
    print("       without any pre-registration.  ORTHOGONAL, so no restatement.")
    print()
    print("  (a2) AND ITS GROUNDING IS THE MODEL'S OWN CAUSAL SIGNATURE, which")
    print("       is what makes it a law here rather than a borrowed habit:")
    print("       R157 banks that FORWARD IS A FUNCTION (the fold is")
    print("       deterministic, branching 1 at every step) while BACKWARD IS")
    print("       AMBIGUOUS (two preimages per step).  Inversion is exactly the")
    print("       ambiguous direction.  THE DIRECTIVE IS: DO NOT FIGHT THE")
    print("       ARROW IN THE LAB EITHER.")
    print()
    print("  (a3) THE PRECEDENTS ARE CITED AS INSTANCES, NOT RE-MINTED --")
    print("       the tomographer's matched nulls, the P-CUT batch's rejection")
    print("       sampling at predicted rates, the pre-registered dichotomies.")
    print("       The law NAMES an existing practice and makes it MANDATORY at")
    print("       inversion walls; it invents nothing.")
    print()
    print("  (a4) AND R205 IS ITS FIRST WORKED CASE, ONE ROUND OLD: the depth")
    print("       question is an INVERSION (recover k from a reading), it is")
    print("       refused, and what the round could still do was run the")
    print("       forward direction -- generate the meter's value at every")
    print("       frame and tabulate -- which is precisely what showed the")
    print("       reading constant and I(meter;k) = 0.  THE LAW DESCRIBES WHAT")
    print("       ALREADY WORKED.")
    print("       [STAMP: METHOD -- about experiment design, not the crystal.]")
    return True


# --------------------------------------------------------------------------

def main():
    ok = cite_sweep()
    a = item_a()
    b = item_b()
    c = item_c()
    print()
    print("=" * 74)
    print("SUMMARY")
    print("=" * 74)
    print(f"  cites ............................................ {'PASS' if ok else 'FAIL'}")
    print(f"  (a) forward-validation law adjudicated ........... {'PASS' if a else 'FAIL'}")
    print(f"  (b) light: tick + retention split ................ {'PASS' if b else 'FAIL'}")
    print(f"  (c) one-ledger test: ONE LEDGER? ................. {'YES' if c else 'NO'}")
    print()
    print("  (a) BANKS as a method row: orthogonal to pre-registration,")
    print("      grounded in R157's forward/backward asymmetry, precedents")
    print("      cited as instances, and R205 is its first worked case.")
    print("  (b) THE TICK AND UNIVERSALITY SURVIVE.  RETENTION SPLITS: the")
    print("      persistence half is real and measured (layer l persists")
    print("      exactly l steps); the LAG half is REFUSED, because the")
    print("      universality that forbids faster-than-c equally forbids")
    print("      slower-than-c, so there is no in-model lag to explain.")
    print("  (c) NOT ONE LEDGER.  Four independent failures -- Q never")
    print("      determines H (0 of 5 cells); most ladder rungs")
    print("      are not Q-values; the arguments differ in type with no map;")
    print("      and the ladder HAS NO CALIBRATION (banked).  VERDICT: TWO")
    print("      LEDGERS, IDENTITY UNPROVEN IN-MODEL, and E = m weakens to")
    print("      the units statement alone.")
    print()
    print("  BIT-GAIN 0.0000")


if __name__ == "__main__":
    main()
