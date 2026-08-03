#!/usr/bin/env python3
"""R175 -- turbulence and Navier-Stokes: the cascade's skeleton vs its flesh.

Adjudicates notes/turbulence_navier_stokes.md ("For R175" is the spec), under
precondition-test-first, phenomena-over-mechanisms and consult-backwards-first.

  A.  THE CASCADE SKELETON SPLITS IN TWO AND ONLY HALF SURVIVES.  Fine-end
      DISSIPATION is crystal-native and exact.  SCALE-TO-SCALE TRANSFER IS
      ABSENT: B7's intertwining makes the fold DIAGONAL in the mode basis --
      every surviving row has exactly ONE source row -- so there is no flux
      between scales.  A relabelling is not a cascade.
  B.  THE FREE SPECTRUM IS EXACTLY WHITE, and this is a one-line derivation
      rather than a measurement: E|chat(r)|^2 = t(n-t)/(n-1) for every
      r != 0.  So K41's -5/3 is absent EXACTLY.
  C.  THE LAYER'S DEBTS -- one row, so they stop scattering.
  D.  THE NAVIER-STOKES PLACEMENTS, RE-CITED NOT RESTATED.
  E.  THE CITE SWEEP.
"""
import os
import json
from itertools import combinations
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


def hat(vec, n, r):
    return sum(vec[x] * np.exp(-2j * np.pi * r * x / n) for x in range(n))


# ==================================================================== 0
print(BAR)
print("0. CONSULT-BACKWARDS")
print(BAR)
print("  (i)  R103 item 1a is the banked Navier-Stokes placement and its")
print("       form is one clause: NS SUPERCRITICALITY MATCHES harith's SHAPE")
print("       because 'conservation pins totals, the question needs splits'.")
print("       R97/R98's TOTALS NEVER SPLIT is the general form.  RE-CITED,")
print("       NOT RESTATED, as the brief requires.")
print("  (ii) R103 ALSO BANKS THE FENCE THAT GOVERNS THIS WHOLE ROUND:")
print("       'Yang-Mills (R101) and Navier-Stokes (this round) are LIMIT")
print("       problems -- their difficulty is a continuum limit or a")
print("       small-scale blow-up, i.e. a limit-interchange failure'.  The")
print("       crystal is finite and has no limit, so every NS statement here")
print("       is about SHAPE and never about the problem.")
print("  (iii) R110 killed the transported convex-integration builder, and")
print("       R139's stamp scopes it.  The brief's 'no wild solutions' is a")
print("       COROLLARY of that kill, not a new result.")
print("  (iv) R169 specified the interaction layer (L0-L6) and left it")
print("       UNOPENED with emptiness ruled out only at the generator level.")
print("       Everything nonlinear in this round routes there.")
print()

# ==================================================================== A
print(BAR)
print("A. THE CASCADE SKELETON -- DISSIPATION YES, TRANSFER NO")
print(BAR)
print("  A1.  B7's INTERTWINING, RE-VERIFIED, IS THE WHOLE MECHANISM.  The")
print("  banked form is sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}: the folded")
print("  object's row r IS the original's row 2r.  CHECKED EXACTLY over")
print("  every configuration of three cells:")
for (n, t) in ((8, 4), (12, 4), (16, 4)):
    m = n // 2
    worst = 0.0
    for c in combinations(range(n), t):
        vec = np.zeros(n)
        for x in c:
            vec[x] = 1
        S = set(c)
        fv = np.array([(1 if y in S else 0) + (1 if (y + m) in S else 0)
                       for y in range(m)], dtype=float)
        for r in range(m):
            worst = max(worst, abs(hat(fv, m, r) - hat(vec, n, 2 * r)))
    print(f"    n={n:3d} t={t:2d}: max |sigma_{{n/2}}(fold c)_r - "
          f"sigma_n(c)_{{2r}}| over all configs, all r = {worst:.2e}")
print()
print("  A2.  AND THAT IDENTITY SAYS THE MAP IS DIAGONAL, WHICH IS THE ITEM'S")
print("  RESULT.  Row r of the output depends on row 2r of the input AND ON")
print("  NOTHING ELSE.  A CASCADE IS A FLUX -- energy LEAVING one scale and")
print("  ARRIVING at another -- and a flux needs the target row to receive")
print("  content from a DIFFERENT row.  MEASURED, the dependency structure:")
for (n, t) in ((8, 4), (16, 4)):
    m = n // 2
    # perturb one input row at a time and see which output rows move
    dep = defaultdict(set)
    for src in range(n):
        for _ in range(1):
            base = np.zeros(n)
            base[0] = 1.0
            pert = np.zeros(n, dtype=complex)
            for x in range(n):
                pert[x] = np.exp(2j * np.pi * src * x / n) / n
            b = base + 0.0
            fb = np.array([b[y] + b[y + m] for y in range(m)], dtype=complex)
            bp = base + pert
            fbp = np.array([bp[y] + bp[y + m] for y in range(m)],
                           dtype=complex)
            for r in range(m):
                if abs(hat(fbp, m, r) - hat(fb, m, r)) > 1e-9:
                    dep[r].add(src)
    sizes = sorted({len(s) for s in dep.values()})
    correct = all(dep[r] == {(2 * r) % n} or dep[r] == set()
                  for r in range(m))
    print(f"    n={n:3d}: output row -> set of input rows it depends on; "
          f"distinct fan-in sizes {sizes}; every output row's source is "
          f"exactly {{2r}}: {correct}")
print("    FAN-IN IS EXACTLY ONE AT EVERY OUTPUT ROW.  THE FOLD IS DIAGONAL")
print("    IN THE MODE BASIS UP TO RELABELLING, SO NO CONTENT EVER MOVES")
print("    BETWEEN SCALES.  THERE IS NO SCALE-TO-SCALE TRANSFER, AND")
print("    'THE ARROW IS A CASCADE' IS FALSE.")
print()
print("  A3.  WHAT IS TRUE IS THE OTHER HALF, AND IT IS EXACT.  The odd rows")
print("  -- the finest content in the window, layer 0 -- are annihilated at")
print("  every step and go into the environment register at the banked")
print("  Landauer price (R161's filter, R144's layer-0 register, R142's")
print("  ledger).  SO THE HONEST STATEMENT IS: THE ARROW IS A FINE-END")
print("  TRUNCATION WITH EXACT BOOKKEEPING -- DISSIPATION WITHOUT CASCADE.")
print("  Richardson's picture has BOTH, and the crystal has ONE.")
print()
print("  A4.  AND THIS DEEPENS THE BRIEF'S OWN SECTION 2 RATHER THAN")
print("  CONTRADICTING IT.  The brief says the -5/3 EXPONENT is missing")
print("  because it needs nonlinearity.  The stronger and correct statement:")
print("  THE CASCADE ITSELF IS MISSING, BECAUSE A CASCADE *IS* A FLUX AND A")
print("  FLUX *IS* THE NONLINEARITY.  The layer does not owe an exponent on")
print("  top of a cascade; it owes the transfer that would make a cascade")
print("  exist at all.")
print()

# ==================================================================== B
print(BAR)
print("B. THE FREE SPECTRUM IS EXACTLY WHITE -- DERIVED, NOT MEASURED")
print(BAR)
print("  THE ONE-LINE DERIVATION.  For a uniformly random t-subset M of Z/n,")
print("    E|chat(r)|^2 = sum_{x,y} P(x,y in M) zeta^{r(x-y)}")
print("                 = t + [t(t-1)/(n(n-1))] * (|sum_x zeta^{rx}|^2 - n)")
print("  and for r != 0 the inner sum vanishes, leaving")
print("    E|chat(r)|^2 = t - t(t-1)/(n-1) = t(n-t)/(n-1),")
print("  INDEPENDENT OF r.  THE FREE SPECTRUM IS FLAT BY AN IDENTITY, not by")
print("  a measurement on a film.  VERIFIED EXHAUSTIVELY:")
for (n, t) in ((8, 4), (8, 3), (12, 4), (16, 4), (16, 6)):
    cfgs = list(combinations(range(n), t))
    acc = np.zeros(n)
    for c in cfgs:
        vec = np.zeros(n)
        for x in c:
            vec[x] = 1
        for r in range(n):
            acc[r] += abs(hat(vec, n, r)) ** 2
    acc /= len(cfgs)
    pred = t * (n - t) / (n - 1)
    dev = max(abs(acc[r] - pred) for r in range(1, n))
    print(f"    n={n:3d} t={t:2d}: predicted t(n-t)/(n-1) = {pred:.6f}; "
          f"max deviation over r = 1..n-1: {dev:.2e}; "
          f"r = 0 row = {acc[0]:.1f} (= t^2 = {t*t})")
print("    SO THE FREE STATIONARY SPECTRUM IS EQUIPARTITION-WHITE, k^0,")
print("    EXACTLY AND AT EVERY CELL.  K41's E(k) ~ k^{-5/3} IS THEREFORE")
print("    ABSENT WITH AN EXACT REASON RATHER THAN A MEASURED ONE, and the")
print("    contrast is between an IDENTITY (white) and a SELECTED exponent")
print("    (-5/3) that only a nonlinear flux can select.")
print()
print("  B2.  THE REYNOLDS READING, STATED AS A ROUTING AND NOT A NUMBER.")
print("  Re ~ inertia/viscosity ~ transfer/dissipation.  Section A measured")
print("  the transfer to be ZERO and the dissipation to be exact, so THE FREE")
print("  CRYSTAL SITS AT Re = 0 -- the Stokes limit -- BY CONSTRUCTION AND")
print("  NOT BY TUNING.  TURBULENCE ONSET IS THEREFORE A LAYER PHENOMENON BY")
print("  DEFINITION, which is a placement and carries no number: there is no")
print("  in-model Reynolds number, only the ratio's two ends, one of which")
print("  is identically zero.")
print()

# ==================================================================== C
print(BAR)
print("C. THE LAYER'S DEBTS -- ONE ROW, SO THEY STOP SCATTERING")
print(BAR)
print("  Four rounds of this window have each routed something to the")
print("  unopened interaction layer.  COLLECTED, WITH THE ROUND THAT OWES IT:")
debts = [
    ("NEUTRINO OSCILLATIONS", "R169d",
     "needs species interference AND a depth->baseline map; coherence "
     "budgeted on the DFS ladder"),
    ("THE STRONG FORCE'S FLESH", "R167e",
     "confinement is native by conservation, but g_s is refused and "
     "asymptotic freedom is not posable"),
    ("K41's -5/3 AND THE CASCADE ITSELF", "R175 (this round)",
     "a flux IS the nonlinearity; the free spectrum is exactly white"),
    ("GRAVITATIONAL-WAVE PROPAGATION", "R172d",
     "the third missing piece after the forward doubling and the "
     "frequency-selection principle"),
    ("THE BORN RULE's NON-UNIFORMITY", "R168a",
     "the weights are dyadic and flat; non-uniform amplitudes need "
     "something the base does not have"),
]
for name, owed, why in debts:
    print(f"    {name}")
    print(f"        owed since {owed}: {why}")
print()
print("  AND THE PATTERN THE COLLECTION EXPOSES IS THE ROW'S CONTENT: EVERY")
print("  DEBT IS A NONLINEARITY.  Oscillation needs interference between")
print("  sectors; the strong force needs a coupling; the cascade needs a")
print("  flux; wave propagation needs a source-to-field map; non-uniform")
print("  amplitudes need something off-diagonal.  THE LAYER IS NOT OWED FIVE")
print("  DIFFERENT THINGS -- IT IS OWED ONE THING, FIVE TIMES.  That sharpens")
print("  R169's specification: L0-L6 describe WHAT a coupling must respect,")
print("  and this row says WHAT IT MUST PRODUCE, namely transfer between")
print("  sectors that the diagonal base cannot express.")
print()

# ==================================================================== D
print(BAR)
print("D. THE NAVIER-STOKES PLACEMENTS -- RE-CITED, NOT RESTATED")
print(BAR)
print("  D1.  SUPERCRITICALITY.  R103 item 1a is banked and its form is one")
print("  clause: NS supercriticality matches harith's shape because")
print("  'conservation pins totals, the question needs splits' -- Parseval")
print("  pins sum_m |chat(m)|^2 = 2tn while harith needs the SPLIT, with an")
print("  exhibited falsifier (at n = 8 the radial profile [6,2,2,0] carries")
print("  |N| = 2 and |N| = 98, ratio 49).  RE-CITED VERBATIM AND NOT")
print("  RESTATED, per the brief's instruction.  R97/R98's TOTALS NEVER")
print("  SPLIT is the general form.")
print()
print("  D2.  REGULARITY / BLOW-UP: NOT POSABLE, and the reason is prior to")
print("  the physics.  There are no derivatives on the base object (no")
print("  metric, R91; no order and no angle at the finite place), so there is")
print("  NO SMOOTHNESS TO LOSE.  This is a precondition refusal in R167e's")
print("  sense -- like asymptotic freedom, the question needs an object the")
print("  model does not have.")
print()
print("  D3.  WILD SOLUTIONS / NONUNIQUENESS: A COROLLARY OF R110's KILL AND")
print("  NOT A NEW RESULT.  R110 banked that the transported")
print("  convex-integration builder is UNAVAILABLE, and R139's stamp scopes")
print("  the finite-v side.  Oscillatory constructions need room at")
print("  infinitely many scales; the finite tower has exactly v.  SO THE")
print("  CRYSTAL HAS NO WILD SOLUTIONS, AND NONUNIQUENESS OF THE MODERN")
print("  NS/EULER TYPE IS A v = INFINITY PHENOMENON -- the SAME reversed")
print("  scope stamp R174 just earned for chaos, and the second instance of")
print("  it in two rounds.  R110's five fences, three of them attribution,")
print("  travel whole.")
print()
print("  D4.  THE EQUATION'S PARTS, ROUTED -- TWO PLACEMENTS AND TWO FLAGS.")
print("    VISCOSITY -> PART 4, the fold: the ledger IS the dissipation, and")
print("      it is exact bookkeeping rather than a modelled coefficient.")
print("      PLACEMENT.")
print("    NONLINEARITY -> PART 16, the unopened layer.  PLACEMENT, and by")
print("      section C it is the layer's single recurring debt.")
print("    INCOMPRESSIBILITY -> the band conditions are the model's")
print("      constraint idiom.  FLAG ONLY -- no divergence operator exists,")
print("      so the analogy is of SHAPE (a linear constraint on the state)")
print("      and nothing transfers.")
print("    PRESSURE -> the multiplier of that constraint.  FLAG ONLY, and it")
print("      inherits the previous flag's weakness: without a constraint")
print("      there is no multiplier.")
print("  THE TWO FLAGS ARE RECORDED SO THEY ARE NOT RE-MINTED AS PLACEMENTS")
print("  BY A LATER ROUND -- R116's anti-overfitting clause, applied here.")
print()

# ==================================================================== E
print(BAR)
print("E. THE CITE SWEEP")
print(BAR)
cites = [
    ("R103 NS supercriticality = totals vs splits",
     "Navier-Stokes supercriticality (conservation pins totals, "
     "the question needs splits)", ledblob),
    ("R103 NS and YM are LIMIT problems",
     "are LIMIT problems", ledblob),
    ("R110 the convex-integration builder is unavailable",
     "A TRANSPORTED CONVEX-INTEGRATION BUILDER", ledblob),
    ("R139 the scope stamp",
     "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = infinity", routes),
    ("B7 intertwining sigma(fold c)_r = sigma(c)_{2r}",
     "sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}", routes),
    ("R144 the erased register is layer 0",
     "THE ERASED REGISTER IS EXACTLY LAYER 0", ledblob),
    ("R161 the fold annihilates odd modes",
     "THE FOLD ANNIHILATES ODD MODES", routes),
    ("R91 no order and no angle at the finite place",
     "neither order", ledblob),
    ("R169 the layer is specified and unopened",
     "THE DESIGN LAW IS SATISFIABLE", routes),
    ("R167e asymptotic freedom is not posable",
     "a running coupling needs a coupling and a scale to run", routes),
    ("R116's anti-overfitting clause (declined overfits recorded)",
     "recorded so they are not re-minted", ledblob),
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
print("BIT-GAIN 0.0000 -- a halved placement, an exact white-spectrum")
print("identity, a debts inventory and two re-cited placements supply no")
print("constraint, bound or computation on harith.")
print(BAR)
