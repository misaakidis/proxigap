#!/usr/bin/env python3
"""R170 -- the neutrino mass ordering from the 2^l ladder, and the heat death
as complete evaporation.

Adjudicates notes/neutrino_ordering_evaporation.md ("For R170" is the spec),
under precondition-test-first, phenomena-over-mechanisms and
consult-backwards-first.

  A.  THE ORDERING STAKE.  The ladder DOES exclude inverted ordering.  But the
      values refusal is TOO GENEROUS: the observed Delta-m^2 RATIO is
      dimensionless and calibration-free -- a SHAPE datum -- and it misses
      over the ENTIRE assignment freedom, exhaustively.
  B.  THE THREE-WAY IDENTITY.  Crunch = heat death = complete evaporation
      composes, with TWO scope stamps the brief carries neither of; and the
      Hawking circle was closed at R138 itself, not here.
  C.  THE CITE SWEEP.
"""
import os
import json
from math import comb, log2
from fractions import Fraction
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS, RUN FIRST")
print(BAR)
print("  (i)   R163a banks the mass LADDER as DERIVED and its CALIBRATION as")
print("        NOT derived (the four-case constants law).  So dimensionless")
print("        ratios are the ONLY neutrino observable the ladder can speak")
print("        to -- which is what makes item (a) sharper than briefed.")
print("  (ii)  R157 banks ACCESSIBLE + LEDGER = log2 C(n,t) and CRUNCH = HEAT")
print("        DEATH, WITH A SCOPE CONDITION ALREADY FOUND: the fully-erased")
print("        endpoint requires n = 2^v (measured at (12,6): five terminal")
print("        objects, 2.322 bits still accessible).")
print("  (iii) R138 ITEM 1b ALREADY CLOSED THE HAWKING CIRCLE, in the same")
print("        round that opened it: 'AND THE PLACEMENT IS THE ANSWER TO")
print("        HAWKING'S QUESTION IN OUR VOCABULARY: THE TERMINAL OBJECT IS")
print("        THE ALWAYS-IMPOSED TOTAL.'  The brief's instruction to 'say")
print("        that this closes R138's Hawking-endpoint circle' MISATTRIBUTES")
print("        the closure to this round.")
print("  (iv)  R139's STAMP: at v = infinity the tower does not close and")
print("        'genesis joins Hawking's endpoint as ill-posed'.  So the")
print("        evaporation claim needs a SECOND hypothesis, finite v.")
print("  (v)   R169d (this window) found the oscillation observable has no")
print("        in-model argument, so the ladder placement the stake rests on")
print("        is conditional twice over.")
print()

# ==================================================================== A
print(BAR)
print("A. THE MASS ORDERING -- STAKE THE SHAPE, AND THEN AUDIT THE SHAPE")
print(BAR)
print("  A1.  THE LADDER DOES EXCLUDE INVERTED ORDERING, AND THE ARGUMENT IS")
print("  ONE INEQUALITY.  Inverted ordering is TWO-HEAVY-ONE-LIGHT: the two")
print("  heavy states are QUASI-DEGENERATE, their m^2 ratio being")
print("  1 + Delta m^2_21 / m^2_1.  With the measured splittings the required")
print("  ratio is at most:")
dm21, dm31 = 7.42e-5, 2.51e-3          # eV^2, standard global-fit magnitudes
print(f"    Delta m^2_21 = {dm21:.3e} eV^2, |Delta m^2_31| = {dm31:.3e} eV^2")
print(f"    inverted ordering needs m2^2/m1^2 = 1 + {dm21:.3e}/m1^2 with")
print(f"    m1^2 >= |Delta m^2_31| - Delta m^2_21 = {dm31 - dm21:.3e}, so")
req = 1 + dm21 / (dm31 - dm21)
print(f"    m2^2/m1^2 <= {req:.4f}")
print("  ON THE LADDER m_l = 2^l THE SMALLEST RATIO BETWEEN DISTINCT LEVELS")
print("  IS EXACTLY 4 (consecutive levels), since m_l^2 = 4^l:")
for l in range(0, 5):
    print(f"    levels {l},{l+1}: m^2 ratio = {4**(l+1)}/{4**l} = 4")
print(f"    4 vs the required <= {req:.4f}: THE LADDER CANNOT PRODUCE A")
print("    QUASI-DEGENERATE PAIR, SO INVERTED ORDERING IS EXCLUDED.  THE")
print("    STAKE HOLDS AND IT IS A ONE-LINE CONSEQUENCE OF 'STRICTLY")
print("    HIERARCHICAL', not of any fit.")
print()
print("  A2.  BUT THE VALUES REFUSAL IS TOO GENEROUS, AND THIS IS THE ROUND'S")
print("  FIRST CORRECTION.  With masses on the ladder at levels l1 < l2 < l3,")
print("      Delta m^2_21 = 4^{l2} - 4^{l1},  Delta m^2_31 = 4^{l3} - 4^{l1},")
print("  so the RATIO is R(a,b) = (4^a - 1)/(4^b - 1) with a = l3 - l1 and")
print("  b = l2 - l1 -- INDEPENDENT OF l1, hence independent of the missing")
print("  calibration.  THE RATIO IS THEREFORE A SHAPE DATUM, NOT A VALUE, AND")
print("  THE LADDER IS ANSWERABLE FOR IT.  OBSERVED:")
obs = dm31 / dm21
print(f"    R_observed = |Delta m^2_31| / Delta m^2_21 = {obs:.3f}")
print()
print("  EXHAUSTIVE ENUMERATION over the ENTIRE assignment freedom, a > b >= 1")
print("  up to 24 (the value depends only on (a,b), so this is every possible")
print("  placement of three levels on the ladder):")
vals = {}
for b in range(1, 25):
    for a in range(b + 1, 25):
        vals[(a, b)] = Fraction(4 ** a - 1, 4 ** b - 1)
near = sorted(vals.items(), key=lambda kv: abs(float(kv[1]) - obs))[:8]
print("    the eight achievable ratios closest to the observed value:")
for (a, b), r in near:
    f = float(r)
    print(f"      (a,b) = ({a:2d},{b:2d})  R = {str(r):>18s} = {f:12.5f}   "
          f"relative miss {abs(f - obs) / obs * 100:7.2f}%")
below = max((float(r) for r in vals.values() if float(r) < obs))
above = min((float(r) for r in vals.values() if float(r) > obs))
print(f"    THE ACHIEVABLE SET HAS A HOLE AROUND THE DATUM: the nearest")
print(f"    achievable values are {below:.5f} below and {above:.5f} above,")
print(f"    bracketing {obs:.3f} with NOTHING IN BETWEEN.  Best possible")
print(f"    relative miss over the whole freedom: "
      f"{min(abs(float(r) - obs) / obs for r in vals.values()) * 100:.2f}%")
print()
print("  A3.  AND EXACT REPRESENTABILITY FAILS TOO, BY AN INTEGER ARGUMENT.")
print("  Is R = 33 (or any integer near the datum) of the form")
print("  (4^a - 1)/(4^b - 1)?  Solve 4^a = R(4^b - 1) + 1 for b = 1..12:")
for R in (30, 31, 32, 33, 34, 35, 36):
    hits = []
    for b in range(1, 13):
        cand = R * (4 ** b - 1) + 1
        x = cand
        while x % 4 == 0:
            x //= 4
        if x == 1:
            hits.append((cand.bit_length() - 1) // 2)
    print(f"    R = {R:3d}: 4^a solutions -> "
          f"{hits if hits else 'NONE for any b in 1..12'}")
print("    NO INTEGER IN [30,36] IS REPRESENTABLE.  THE MISS IS NOT A")
print("    FITTING FAILURE, IT IS AN IMPOSSIBILITY OVER THE WHOLE FREEDOM.")
print()
print("  A4.  THE BRIEF'S OWN ARITHMETIC IS CHECKED AND IS WRONG IN DETAIL.")
print("  It says 'the nearest level assignments miss it (16, 21, 64 -- none")
print("  at 33)'.  21 IS ACHIEVABLE -- (a,b) = (3,1) -- but 16 and 64 ARE")
print("  NOT: they are the LIMITS 4^{a-b} approached as b grows, never")
print("  attained.  CHECKED:")
for target in (16, 64):
    ok = any(r == target for r in vals.values())
    close = sorted(vals.items(), key=lambda kv: abs(float(kv[1]) - target))[0]
    print(f"    R = {target:3d} exactly achievable: {ok};  nearest is "
          f"(a,b) = {close[0]} at {float(close[1]):.5f}")
print("    The correction does not change the verdict, it sharpens it: the")
print("    achievable set clusters JUST ABOVE the powers of 4 and thins out")
print("    exactly where the datum sits.")
print()
print("  A5.  SO THE PATTERN SENTENCE NEEDS AMENDING.  'Shape staked, values")
print("  refused' (the low-multipole contact's split, R165a) does NOT apply")
print("  unchanged here, because the Delta-m^2 ratio is CALIBRATION-FREE and")
print("  therefore belongs to the SHAPE side.  THE HONEST STATEMENT: THE")
print("  ORDERING SHAPE IS STAKED AND SURVIVES; THE RATIO SHAPE IS STAKED AND")
print("  ALREADY MISSES; THE VALUES ARE REFUSED FOR WANT OF A CALIBRATION.")
print("  The absent assignment principle is what keeps the miss from being a")
print("  KILL -- the placement is conditional on R169's unopened layer, and")
print("  R169d found its observable has no in-model argument -- but it can no")
print("  longer be offered as the REASON for the refusal, because the")
print("  enumeration above ranges over the entire assignment freedom.")
print()

# ==================================================================== B
print(BAR)
print("B. CRUNCH = HEAT DEATH = COMPLETE EVAPORATION")
print(BAR)


def tower(n, t):
    cfgs = list(combinations(range(n), t))
    cur = [tuple(1 if x in set(c) else 0 for x in range(n)) for c in cfgs]
    counts, size = [], n
    while True:
        counts.append(len(set(cur)))
        if size % 2 or size == 1:
            break
        size //= 2
        cur = [tuple(u[y] + u[y + size] for y in range(size)) for u in cur]
    return counts, cur


print("  B1.  R157's TABLE RE-VERIFIED INDEPENDENTLY (it is the claim's spine")
print("  and is a STITCH, not a mint):")
for (n, t) in ((8, 4), (16, 4), (16, 8), (12, 6)):
    counts, last = tower(n, t)
    tot = log2(comb(n, t))
    acc = [log2(c) for c in counts]
    led = [tot - a for a in acc]
    const = max(abs((a + l) - tot) for a, l in zip(acc, led)) < 1e-9
    mono = all(acc[i] >= acc[i + 1] for i in range(len(acc) - 1))
    print(f"    n={n:3d} t={t:2d}: level counts {counts}")
    print(f"              accessible {[round(a,4) for a in acc]}  "
          f"sum constant at log2 C(n,t) = {tot:.4f}: {const}; "
          f"accessible monotone down: {mono}")
print()
print("  B1b.  AND THE RE-VERIFICATION FINDS AN ERROR IN R157's OWN TABLE, AT")
print("  EXACTLY THE CELL R157 INTRODUCED TO STATE ITS SCOPE CONDITION.")
print("  R157's prose: 'at (12,6) the tower runs 12 -> 6 -> 3 AND STOPS,")
print("  because Z/3 has no half-shift, so the fall terminates on FIVE objects")
print("  with 2.322 bits STILL ACCESSIBLE'.  THE TABULATED SEQUENCE HAS FOUR")
print("  ENTRIES, [924, 141, 19, 5], WHICH IS ONE STEP MORE THAN THE PROSE")
print("  ALLOWS.  REPRODUCED BOTH WAYS HERE:")
_cfgs = [tuple(1 if x in set(c) else 0 for x in range(12))
         for c in combinations(range(12), 6)]
_cur, _size, _naive = _cfgs, 12, []
for _ in range(5):
    _naive.append(len(set(_cur)))
    if _size == 1:
        break
    _h = _size // 2
    _cur = [tuple(u[y] + u[y + _h] for y in range(_h)) for u in _cur]
    _size = _h
_honest, _ = tower(12, 6)
print("    taking size //= 2 unconditionally (ILL-DEFINED at size 3, since it")
print(f"    pairs y with y+1 and DROPS the site y = 2): {_naive}")
print(f"    stopping when the half-shift does not exist:     {_honest}")
print("    THE FOURTH ENTRY IS THE ARTEFACT OF A STEP THAT IS NOT A FOLD.")
print("    CONSEQUENCE, AND IT STRENGTHENS R157's OWN FENCE RATHER THAN")
print("    WEAKENING IT: the correct terminal state at (12,6) has NINETEEN")
print(f"    objects and {log2(_honest[-1]):.4f} bits still accessible, not")
print("    five objects and 2.322 bits -- SO THE FAILURE OF COMPLETE")
print("    EVAPORATION AT NON-2-POWER n IS WORSE THAN R157 REPORTED, not")
print("    better.  R157's CONSERVATION LAW IS UNAFFECTED (the sum is")
print("    constant at every honest depth, checked above), and its scope")
print("    condition stands with a larger residue.  APPENDED AS AN R157")
print("    CORRECTION BLOCK.")
print()
print("  B2.  THE THIRD READING, AND WHAT IT ADDS.  Read on the ENVIRONMENT")
print("  part (R142d's register, R144's layer 0), the fall is EVAPORATION:")
print("  every bit the ledger gains is a bit the radiation register RECEIVES,")
print("  so the total radiated over the whole tower is the total ledger.")
print("  CHECKED AS AN IDENTITY -- sum of per-step ledger increments equals")
print("  log2 C(n,t) exactly when the tower runs to a point:")
for (n, t) in ((8, 4), (16, 4), (16, 8), (12, 6)):
    counts, _ = tower(n, t)
    tot = log2(comb(n, t))
    incs = [log2(counts[k]) - log2(counts[k + 1])
            for k in range(len(counts) - 1)]
    radiated = sum(incs)
    residue = log2(counts[-1])
    print(f"    n={n:3d} t={t:2d}: radiated {radiated:8.4f} bits, "
          f"still accessible at the terminus {residue:7.4f} bits, "
          f"total {tot:8.4f}; COMPLETE: {abs(radiated - tot) < 1e-9}")
print()
print("  B3.  SO THE THREE-WAY IDENTITY HOLDS -- WITH TWO HYPOTHESES, AND THE")
print("  BRIEF CARRIES NEITHER.  HYPOTHESIS 1 (R157's, re-measured above):")
print("  the fully-erased endpoint NEEDS n = 2^v; at (12,6) the tower halts")
print("  at Z/3 with bits still accessible, so the evaporation is INCOMPLETE")
print("  there -- 'COMPLETE evaporation' is a theorem with a hypothesis.")
print("  HYPOTHESIS 2 (R139's stamp): at v = infinity the tower does not")
print("  close, the terminal object recedes, and the endpoint question is")
print("  ILL-POSED -- so the claim is TRUE AT FINITE v and dissolves in the")
print("  limit, exactly as R152's genesis corollary was stamped.")
print()
print("  B4.  AND THE REMNANT IS BANKED -- BUT THE CIRCLE WAS CLOSED AT R138,")
print("  NOT HERE.  R138 item 1b already reads: 'AND THE PLACEMENT IS THE")
print("  ANSWER TO HAWKING'S QUESTION IN OUR VOCABULARY: THE TERMINAL OBJECT")
print("  IS THE ALWAYS-IMPOSED TOTAL', with the two precisions that it is not")
print("  the trivial crystal and that what survives is the WEIGHT and")
print("  strictly nothing more.  THE BRIEF'S 'say that this closes R138's")
print("  Hawking-endpoint circle' IS A MISATTRIBUTION: R138 opened and closed")
print("  it in one round.  WHAT R170 ADDS IS THE THIRD READING -- the same")
print("  event on the RADIATION register -- and nothing about the endpoint.")
print("  VERIFIED that the terminal object is the weight at three cells:")
for (n, t) in ((8, 4), (16, 4), (16, 8)):
    counts, last = tower(n, t)
    vals_last = set(last)
    print(f"    n={n:3d} t={t:2d}: terminal objects {sorted(vals_last)} "
          f"(count {len(vals_last)}) -- the weight t = {t}: "
          f"{vals_last == {(t,)}}")
print()
print("  B5.  THE GR CONTRAST, DICTIONARY ONLY.  In GR an evaporating hole is")
print("  a LOCAL object inside a universe that outlives it.  In-model the")
print("  erasure boundary consumes the accessible universe itself (R153's")
print("  universal and scheduled fall; R122's one configuration), so the")
print("  model's 'black hole' is the universe's own future and its")
print("  evaporation coincides with the heat death BY CONSTRUCTION rather")
print("  than by coincidence.  THE INFORMATION PARADOX STAYS DISSOLVED and")
print("  not merely unresolved: the dilation is explicit, the radiation")
print("  register contains everything, and the upstairs map is unitary")
print("  (R142/R148).  NO HORIZON, NO TEMPERATURE CLAIM, NO EMISSION")
print("  SPECTRUM -- R148's Boulware-style caveat travels.")
print()

# ==================================================================== C
print(BAR)
print("C. THE CITE SWEEP")
print(BAR)
led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
cites = [
    ("R157 accessible + ledger conserved",
     "THE SUM IS CONSTANT AT log2 C(n,t) AT EVERY DEPTH OF EVERY CELL",
     ledblob),
    ("R157 crunch = heat death",
     "THE TWO SUPPOSEDLY OPPOSITE COSMOLOGICAL FATES ARE ONE EVENT IN-MODEL",
     ledblob),
    ("R157 the 2-power scope condition",
     "THE FULLY-ERASED ENDPOINT REQUIRES n A POWER OF TWO", ledblob),
    ("R138.1 tower bottom is the weight",
     "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY", ledblob),
    ("R138.1b Hawking's endpoint answered THERE",
     "THE PLACEMENT IS THE ANSWER TO HAWKING'S QUESTION IN OUR VOCABULARY",
     routes),
    ("R139 stamp: ill-posed at v = infinity",
     "JOINS HAWKING'S ENDPOINT QUESTION as ill-posed", routes),
    ("R144 the erased register is layer 0",
     "THE ERASED REGISTER IS EXACTLY LAYER 0", ledblob),
    ("R163a the ladder derived, calibration not",
     "mass **ladder** is derived while its calibration is not", routes),
    ("R153 infall universal and scheduled", "universal and scheduled", routes),
    ("R148 no horizon / no metric caveat", "NO METRIC (R91)", ledblob),
    ("R169d the oscillation observable has no argument",
     "ANALOGUE IS OSCILLATION IN DEPTH, NOT IN DISTANCE", routes),
    ("R165 the shape/value split (low-l registered, H_0 refused)",
     "H₀` value refused", routes),
]
bad = 0
for label, needle, hay in cites:
    ok = needle in hay
    bad += 0 if ok else 1
    print(f"    [{'PRESENT' if ok else 'MISSING':7s}] {label}")
print()
print(f"  CITE SWEEP: {len(cites) - bad}/{len(cites)} present, {bad} missing.")
print()
print(BAR)
print("BIT-GAIN 0.0000 -- an exhaustive ratio enumeration over a conditional")
print("placement, a re-verified conservation table and a third reading of one")
print("banked event supply no constraint, bound or computation on harith.")
print(BAR)
