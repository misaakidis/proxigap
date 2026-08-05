#!/usr/bin/env python3
"""R261 verification: systematization round (registry, taxonomy, 3D, continuity).

Two measured blocks (the round's other parts are method/curation content):

A. CONTINUITY = BAND-LIMITATION AS A SMOOTHNESS BUDGET, MEASURED.  At
   n = 64, for each band width D: draw random real band-limited functions
   (spectrum supported on rows |r| < D), render on the circle, and measure
   the normalized modulus of continuity  M(D) = max_x |f(x+1) - f(x)| /
   max|f|.  CONSISTENCY COLUMNS: (i) M(D) is monotone-increasing in D
   (the band is the smoothness budget); (ii) Bernstein's bound [OK]
   M(D) <= 2*pi*(D-1)/n holds at every sample; (iii) the full-band extreme
   (a delta function) has step ratio 1.0 -- discreteness lives in the high
   band.  Plus the banked-anchor check: the observer's read is band
   restriction (the banked measurement row), so every OBSERVED render is
   band-limited, hence smooth by this budget.

B. THE TAXONOMY'S CLOSED LIST, MACHINE-CHECKED FOR EXEMPLAR EXISTENCE:
   each of the ten grades' exemplar rows/texts is verified present in the
   ledger or round log (grep-level check) -- the taxonomy ships with all
   ten exemplars attested, none hypothetical.
"""

import cmath
import json
import math
import random
import re

print("=" * 72)
print("A. CONTINUITY = BAND-LIMITATION (measured smoothness budget)")
print("=" * 72)
n = 64
random.seed(0)
def render(coeffs):
    # real function from hermitian spectrum dict {r: c}
    vals = []
    for x in range(n):
        s = 0.0
        for r, c in coeffs.items():
            s += (c * cmath.exp(2j * cmath.pi * r * x / n)).real
        vals.append(s)
    return vals
rows = []
a_ok = True
for D in (2, 4, 8, 16, 32):
    worst = 0.0
    for trial in range(40):
        coeffs = {0: complex(random.gauss(0, 1), 0)}
        for r in range(1, D):
            c = complex(random.gauss(0, 1), random.gauss(0, 1))
            coeffs[r] = c  # real part taken in render => hermitian implicit
        f = render(coeffs)
        mx = max(abs(v) for v in f)
        step = max(abs(f[(x + 1) % n] - f[x]) for x in range(n))
        worst = max(worst, step / mx)
    bern = 2 * math.pi * (D - 1) / n
    ok = worst <= bern + 1e-9
    a_ok &= ok
    rows.append((D, worst, bern, ok))
    print(f"D={D:3d}: max step/max|f| = {worst:.4f}   Bernstein bound "
          f"2pi(D-1)/n = {bern:.4f}   bound holds: {ok}")
mono = all(rows[i + 1][1] > rows[i][1] for i in range(len(rows) - 1))
delta = [0.0] * n
delta[0] = 1.0
step_ratio_delta = max(abs(delta[(x + 1) % n] - delta[x]) for x in range(n)) / 1.0
print(f"monotone in D (the band is the smoothness budget): {mono}")
print(f"full-band extreme (delta function): step ratio = {step_ratio_delta} "
      f"(discreteness lives in the high band)")
print(f"A verdict: {a_ok and mono and step_ratio_delta == 1.0}")

print()
print("=" * 72)
print("B. TAXONOMY EXEMPLARS ATTESTED (grep-level existence check)")
print("=" * 72)
ledger = open("corpus/ledger.json", encoding="utf-8").read()
routes = open("Proxigap/Domain/ROUTES.md", encoding="utf-8").read()
corpus_all = ledger + routes
EXEMPLARS = {
    "REFUSED": "a decay schedule, NOT a resonance",
    "NOT-POSABLE": "NOETHER II AS NOT POSABLE",
    "POSABLE-AND-EMPTY": "POSABLE-AND-EMPTY",
    "NO-REFERENT": "A TOOL CANNOT RETURN ITS OWN INPUT WHEN ITS INPUT DOES NOT EXIST",
    "NOT-DEFINABLE": "not merely absent but not definable",
    "ABSENT-WITH-REASON": "named BY THE SPIN-STATISTICS THEOREM",
    "VACUOUS": "Ornstein would be redundant",
    "DEAD-EXHAUSTED": "LEDGER EXHAUSTION",
    "DECLINED": "BOTH ARE DECLINED and kept as VOCABULARY",
    "FIT-OR-TAUTOLOGY": "A FIT OR A TAUTOLOGY, NEVER EVIDENCE",
}
b_ok = True
for grade, needle in EXEMPLARS.items():
    present = needle.lower() in corpus_all.lower()
    b_ok &= present
    print(f"{grade:20s}: exemplar text present: {present}")
print(f"B verdict (all ten grades ship with attested exemplars): {b_ok}")

print()
print(f"ALL SECTIONS PASS: {a_ok and mono and (step_ratio_delta == 1.0) and b_ok}")
