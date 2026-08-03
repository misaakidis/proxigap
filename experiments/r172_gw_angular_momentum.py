#!/usr/bin/env python3
"""R172 -- gravitational waves as radiated angular content, and the
angular-momentum standings.

Adjudicates notes/gw_angular_momentum.md ("For R172" is the spec), under
precondition-test-first, phenomena-over-mechanisms and consult-backwards-first.

THE BRIEF'S OWN VERDICT RULE GOVERNS: all three legs survive => downgrade the
gravitational-wave registry row; ANY LEG FAILS => the liability stands
unsoftened and the failure is the result.

  A.  LEG (i), THE SOURCE -- SURVIVES.  What the fold erases into the
      environment is exactly the angular (odd) content.
  B.  LEG (ii), THE DOUBLING -- FAILS, AND THE BRIEF ASKED FOR EXACTLY THIS
      CHECK.  The banked degree-2 doubling is the PULLBACK (unfold, up the
      tower); the radiating direction HALVES the label and CONSERVES the
      rotation number.  Nothing doubles on the way out.
  C.  LEG (iii), THE CHIRP -- AMBIGUOUS.  Two natural in-model frequency
      observables sweep in OPPOSITE directions and no banked principle
      selects between them.
  D.  THE STANDINGS ROW, which banks regardless.
  E.  THE CITE SWEEP.
"""
import os
import csv
import json
from collections import defaultdict
from itertools import combinations

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS, AND THE ONE CHECK THE BRIEF ITSELF DEMANDS")
print(BAR)
print("  The brief writes, of leg (ii): 'verify the rendered-frequency-")
print("  doubling statement carefully, it must be the pushforward direction,")
print("  not the pullback'.  THAT CHECK IS RUN FIRST BELOW AND IT DECIDES THE")
print("  ROUND.  The banked statements it is run against:")
print("    R129 (via R161): 'The spectral fold is squaring on roots of unity,")
print("      mu_{2^k} -> mu_{2^{k-1}}, whose kernel is {z : z^2 = 1}'.")
print("    #103 (via R161): 'Tchi_r = 2chi_{r/2} for r EVEN, 0 for r ODD, so")
print("      the rotation number r/n in Q/Z is conserved'.")
print("  NOTE WHAT THE SECOND ONE SAYS: the LABEL halves and the ROTATION")
print("  NUMBER is CONSERVED.  Neither is a doubling.")
print()

# ==================================================================== A
print(BAR)
print("A. LEG (i) -- THE SOURCE: THE FALL SHEDS ANGULAR CONTENT.  SURVIVES")
print(BAR)
print("  THE COMPOSITION: R161's filter says the fold ANNIHILATES the odd")
print("  modes; R144 verified the erased register IS layer 0; R160 measured")
print("  the consumed flux sector as the same set.  So what leaves the object")
print("  at every step is exactly the angular content of layer 0.")
print("  RE-VERIFIED HERE, the mechanism rather than the citation: within a")
print("  fold class the EVEN Fourier rows must be constant (they survive) and")
print("  the ODD rows must separate the members (they are what was erased).")
for (n, t) in ((8, 4), (16, 4), (16, 6)):
    cfgs = list(combinations(range(n), t))
    cls = defaultdict(list)
    for c in cfgs:
        m = n // 2
        S = set(c)
        key = tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                    for y in range(m))
        cls[key].append(c)
    W = np.exp(-2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n)

    def rows(c):
        v = np.zeros(n)
        for x in c:
            v[x] = 1
        return W @ v

    even_const = True
    odd_sep = True
    multi = 0
    for mem in cls.values():
        if len(mem) < 2:
            continue
        multi += 1
        R = np.array([rows(c) for c in mem])
        for r in range(n):
            spread = float(np.max(np.abs(R[:, r] - R[0, r])))
            if r % 2 == 0 and spread > 1e-9:
                even_const = False
            if r % 2 == 1 and spread < 1e-9 and len(mem) > 1:
                pass  # a single odd row need not separate; checked jointly
        # joint separation on the odd rows
        keys = {tuple(np.round(R[i, 1::2], 9)) for i in range(len(mem))}
        if len(keys) != len(mem):
            odd_sep = False
    print(f"    n={n:3d} t={t:2d}: {multi:4d} multi-member fold classes; "
          f"EVEN rows constant on every class: {even_const}; "
          f"ODD rows jointly separate every member: {odd_sep}")
print("    SO THE ERASED REGISTER IS ANGULAR DATA, EXACTLY.  LEG (i) SURVIVES")
print("    AS A STRICT COMPOSITION, and it is the round's one clean positive:")
print("    THE CRYSTAL'S RADIATION IS MADE OF ANGULAR MOMENTUM.")
print()

# ==================================================================== B
print(BAR)
print("B. LEG (ii) -- THE FREQUENCY DOUBLING.  FAILS, ON DIRECTION")
print(BAR)
print("  B1.  THE TWO DIRECTIONS COMPUTED SEPARATELY AND EXPLICITLY.")
print("  The fold on functions is (Tf)(y) = f(y) + f(y + n/2) on Z/(n/2);")
print("  the domain map is the squaring mu_n -> mu_{n/2}.  A character can")
print("  be moved either way and the two ways do OPPOSITE things:")
print()
print("    PUSHFORWARD (the FOLD, the radiating/forward direction):")
for n in (8, 16, 32):
    m = n // 2
    ok_even, ok_odd = True, True
    for r in range(n):
        vec = np.exp(2j * np.pi * r * np.arange(n) / n)
        img = vec[:m] + vec[m:]
        if r % 2 == 0:
            want = 2 * np.exp(2j * np.pi * (r // 2) * np.arange(m) / m)
            if np.max(np.abs(img - want)) > 1e-9:
                ok_even = False
        else:
            if np.max(np.abs(img)) > 1e-9:
                ok_odd = False
    print(f"      n={n:3d}: T chi_r = 2 chi_{{r/2}} for every even r: "
          f"{ok_even};  T chi_r = 0 for every odd r: {ok_odd}"
          f"   -> THE LABEL HALVES")
print()
print("    PULLBACK (the UNFOLD, along z -> z^2, up the tower):")
for n in (8, 16, 32):
    m = n // 2
    ok = True
    for mm in range(m):
        z = np.exp(2j * np.pi * np.arange(n) / n)
        pulled = z ** (2 * mm)                 # chi_mm(z^2)
        want = np.exp(2j * np.pi * (2 * mm) * np.arange(n) / n)
        if np.max(np.abs(pulled - want)) > 1e-9:
            ok = False
    print(f"      n={n:3d}: chi_m(z^2) = chi_{{2m}}(z) for every m < n/2: "
          f"{ok}   -> THE LABEL DOUBLES")
print()
print("  B2.  AND THE INVARIANT QUANTITY DOES NEITHER.  #103's banked form is")
print("  that the ROTATION NUMBER r/n in Q/Z is CONSERVED.  Checked: an even")
print("  mode r on Z/n becomes r/2 on Z/(n/2), and (r/2)/(n/2) = r/n exactly:")
for n in (8, 16, 32, 1024):
    bad = [r for r in range(0, n, 2)
           if (r // 2) * n != r * (n // 2)]
    print(f"      n={n:5d}: rotation number conserved on every even mode: "
          f"{not bad}")
print()
print("  B3.  THE VERDICT, AND IT IS THE ROUND'S RESULT.  THE OBSERVED FACT IS")
print("  f_GW = 2 * f_orbital: THE EMITTED SIGNAL IS AT TWICE THE SOURCE'S")
print("  FREQUENCY.  THE BRIEF NEEDS THE FORWARD/RADIATING DIRECTION TO")
print("  DOUBLE.  IT DOES NOT.  The forward direction HALVES the label and")
print("  CONSERVES the rotation number; the doubling belongs to the PULLBACK,")
print("  which is the UNFOLD -- R152's genesis/white-hole direction, read")
print("  BACKWARD, not the direction anything is radiated in.  THE BRIEF'S")
print("  OWN INSTRUCTION ('it must be the pushforward direction, not the")
print("  pullback') IS THE TEST, AND THE TEST FAILS.")
print()
print("  B4.  AND THE BANKED FREQUENCY PHENOMENON POINTS THE OTHER WAY, WHICH")
print("  MAKES THE FAILURE STRUCTURAL RATHER THAN A DETAIL.  The parts map")
print("  places REDSHIFT -- frequency HALVING -- on part 4, the fold, as the")
print("  arrow's own action on the angular face.  A model whose banked")
print("  forward-time frequency phenomenon is HALVING cannot supply a")
print("  DOUBLING at the same place by the same map.  THE DEGREE-2 NAMING IS")
print("  ABOUT THE FIBRE SIZE OF THE DOMAIN MAP (R161: 'THE DEGREE IS A")
print("  PROPERTY OF THE MAP, NOT OF A PARTICLE'), AND IT WAS ALREADY FENCED")
print("  AGAINST EXACTLY THIS KIND OF READING: 'DEGREE, NOT HELICITY ...")
print("  HELICITY HAS NO REFERENT here'.  The GW quadrupole factor 2 is a")
print("  helicity/multipole statement, which is the reading R161 forbade.")
print()

# ==================================================================== C
print(BAR)
print("C. LEG (iii) -- THE CHIRP.  AMBIGUOUS, AND THE AMBIGUITY IS MEASURED")
print(BAR)
print("  C1.  TWO NATURAL IN-MODEL FREQUENCY OBSERVABLES EXIST AND THEY SWEEP")
print("  IN OPPOSITE DIRECTIONS.  After k folds the surviving modes are")
print("  exactly {r : 2^k | r} on the ORIGINAL labelling, so:")
for v in (10, 14):
    n = 2 ** v
    lo = [2 ** k for k in range(v)]
    hi = [n // (2 ** k) for k in range(v)]
    print(f"    n=2^{v}: lowest surviving NONZERO label by depth: "
          f"{lo[:6]}...  -> CLIMBS")
    print(f"            highest label present (band edge) by depth: "
          f"{hi[:6]}...  -> FALLS")
print()
print("  C2.  THE COMMITTED FALL-FILM DATA SHOWS THE FALLING ONE, NOT THE")
print("  CLIMBING ONE (bdffb50, DESCRIPTIVE SUPPORT ONLY):")
mpath = os.path.join(ROOT, "experiments", "stark_cmb_fall_metrics.csv")
rows_csv = list(csv.DictReader(open(mpath)))
groups = defaultdict(list)
for r in rows_csv:
    groups[(r["field"], r["variant"], r["tower"])].append(r)
dec = exact_halve = frac_const = 0
for key, g in sorted(groups.items()):
    g.sort(key=lambda r: int(r["frame"]))
    be = [int(r["band_edge"]) for r in g]
    bf = {r["band_frac"] for r in g}
    if all(be[k] > be[k + 1] for k in range(len(be) - 1)):
        dec += 1
    if all(be[k] == be[0] // (2 ** k) for k in range(len(be))):
        exact_halve += 1
    if len(bf) == 1:
        frac_const += 1
print(f"    band_edge STRICTLY DECREASING on {dec}/{len(groups)} tracks")
print(f"    band_edge EXACTLY halving on {exact_halve}/{len(groups)} tracks "
      f"(the 4 'coset' tracks halve with a ceiling: 57345 -> 28673 -> ...)")
print(f"    band_frac CONSTANT on {frac_const}/{len(groups)} tracks "
      f"(the same 4 'coset' tracks drift 0.875 -> 1.000)")
print("    SO THE INSTRUMENT'S OWN FREQUENCY COORDINATE SWEEPS DOWNWARD ON")
print("    EVERY TRACK, AND THE RELATIVE BAND FRACTION EITHER DOES NOT SWEEP")
print("    AT ALL (8 tracks) OR SWEEPS UPWARD (4 tracks) -- A THIRD ANSWER,")
print("    AND ONE THAT IS NOT EVEN VARIANT-INDEPENDENT.  The 'waterfall")
print("    diagonal' the brief cites is the one-scale-per-frame LOSS, which")
print("    is a statement about how many scales remain, not about a rising")
print("    instantaneous frequency.")
print()
print("  C3.  VERDICT ON LEG (iii): AMBIGUOUS, NOT MERELY LAW-MISMATCHED.")
print("  The brief's caveat was 'the shapes agree in direction, not in law'.")
print("  THE MEASUREMENT SAYS THE DIRECTION ITSELF IS OBSERVABLE-DEPENDENT:")
print("  the low cutoff climbs, the band edge falls, and the band fraction is")
print("  flat on 8 tracks and rising on 4, AND NO BANKED PRINCIPLE SELECTS")
print("  WHICH IS 'THE FREQUENCY OF THE SIGNAL'.  A chirp claim needs ONE")
print("  instantaneous frequency and the model supplies three answers, one of")
print("  them variant-dependent.  The exponential-vs-power-law caveat")
print("  is real and survives, but it is the SECOND problem, not the first.")
print()

# ==================================================================== D
print(BAR)
print("D. THE VERDICT ON THE RE-ATTACHMENT, AND THE STANDINGS ROW")
print(BAR)
print("  D1.  THE BRIEF'S OWN VERDICT RULE APPLIES: 'Any leg fails => the")
print("  liability stands unsoftened and the failure is the result.'  LEG (ii)")
print("  FAILS ON DIRECTION and LEG (iii) IS AMBIGUOUS, SO THE GRAVITATIONAL-")
print("  WAVE REGISTRY ROW DOES NOT DOWNGRADE.  R168e's row stands exactly as")
print("  written: a PRESENT-TENSE LIABILITY, an observed object with no")
print("  in-model account.  AND THE ATTEMPT WAS WORTH MAKING, because it")
print("  localizes what would have to be true: a downgrade needs (1) a")
print("  forward-direction frequency doubling, which the banked maps refuse,")
print("  and (2) a principle selecting one instantaneous frequency, which the")
print("  corpus does not have.  BOTH ARE NOW NAMED.")
print()
print("  D2.  WHAT BANKS ANYWAY IS THE STANDINGS ROW, and leg (i) is its")
print("  sharpest line.  FOUR ENTRIES, ALL CITED:")
stand = [
    ("THE MODEL'S L IS THE ROTATION NUMBER",
     "AngularMomentum.lean / #103, machine-checked",
     "AngularMomentum", ledblob),
    ("CONSERVATION IS CONDITIONAL (the load-bearing fence)",
     "even modes carried with label halved, odd modes ANNIHILATED -- "
     "angular momentum is filtered by the arrow, not immune to it",
     "THE FOLD ANNIHILATES ODD MODES", routes),
    ("ITS QUANTUM STRUCTURE IS THE ORBIT STRUCTURE",
     "R106: the H-orbits on N-hat are exactly the 2-adic valuation levels",
     "THE H-ORBITS ON N-hat ARE EXACTLY THE 2-ADIC VALUATION LEVELS",
     ledblob),
    ("THE SHEDDING IDENTITY (leg i, and it is the user's observation "
     "read as a definition)",
     "what the filter removes is what the register carries: THE CRYSTAL'S "
     "RADIATION IS MADE OF ANGULAR MOMENTUM",
     "THE ERASED REGISTER IS EXACTLY LAYER 0", ledblob),
]
for name, why, needle, hay in stand:
    print(f"    [{'PRESENT' if present(needle, hay) else 'MISSING':7s}] "
          f"{name}")
    print(f"              {why}")
print()
print("  D3.  AND THE SURVIVORS STORY, RE-VERIFIED: what persists after k")
print("  steps is exactly the deep angular content, and at the bottom only")
print("  r = 0 -- so anything old in fold-time carries only DEEP spin.")
for v in (4, 6, 10):
    n = 2 ** v
    surv = [sum(1 for r in range(n) if r % (2 ** k) == 0)
            for k in range(v + 1)]
    print(f"    n=2^{v:<2d}: surviving modes by depth {surv} -> terminal "
          f"{surv[-1]} (r = 0 alone: {surv[-1] == 1})")
print()

# ==================================================================== E
print(BAR)
print("E. THE CITE SWEEP")
print(BAR)
cites = [
    ("R161 the fold annihilates odd modes",
     "THE FOLD ANNIHILATES ODD MODES", routes),
    ("R161 degree is a property of the map, not of a particle",
     "THE DEGREE IS A PROPERTY OF THE MAP, NOT OF A", routes),
    ("R161/R78 helicity has no referent", "HELICITY HAS NO REFERENT", routes),
    ("R129 the spectral fold is squaring on roots of unity",
     "The spectral fold is squaring on roots of unity", routes),
    ("#103 rotation number conserved (conditionally)",
     "rotation number r/n in Q/Z is conserved", ledblob),
    ("R144 the erased register is layer 0",
     "THE ERASED REGISTER IS EXACTLY LAYER 0", ledblob),
    ("R160 the fold consumes one flux sector per step",
     "consumes exactly one flux sector per step", routes),
    ("R106 orbits are the 2-adic valuation levels",
     "THE H-ORBITS ON N-hat ARE EXACTLY THE 2-ADIC VALUATION LEVELS",
     ledblob),
    ("R168e the waves are a present-tense liability",
     "PRESENT-TENSE LIABILITIES", ledblob),
    ("R167d agreement that costs nothing scores nothing",
     "AGREEMENT THAT COSTS THE MODEL NOTHING SCORES NOTHING", ledblob),
    ("R152 the bang is the unfold read backward",
     "genesis is the unfold read from the tower bottom", routes),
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
print("BIT-GAIN 0.0000 -- a failed re-attachment and a standings row supply")
print("no constraint, bound or computation on harith.")
print(BAR)
