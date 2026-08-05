#!/usr/bin/env python3
"""R281 -- adjudicating the cliff-gap atlas (builder commit de2f058).

  A  THE GATE -- six R269 cells + seven R275 citations, per precedent
  B  THE RELATION VERDICT RECOMPUTED -- Spearman, knee, and the exception
     typed; the coordinator's five-cell middle corrected to four
  C  THE CIRCULARITY VERDICT -- granted as pre-declared; the register closes
  D  THE (4t)^(phi/2) FORM -- HALF IS A THEOREM, derived here in two lines
     from R89's banked Parseval identity; the hold set stays measured
  E  METHOD ITEMS -- the disclosure, and the R279-rule reading confirmed
  F  CONSEQUENCES -- the screen graded; open registers updated
"""

import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))["claims"]
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()
out = open(os.path.join(ROOT, "experiments", "cliff_gap_atlas_out.txt"),
           encoding="utf-8").read()


def st(cid):
    return L[cid]["statement"] if cid in L else ""


def rule(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


def row(name, got, want):
    print(f"  {name:<58} got={str(got):<14} want={str(want):<14} "
          f"CONSISTENT={got == want}")


# ---------------------------------------------------------------------------
rule("A  THE GATE -- banked figures and citations, checked per precedent")

print("  A1  R269's six cells against the values banked in ROUTES (the R269")
print("      fence quotes gaps 1.50/1.67/2.41 and 9.92/10.36/10.83, R/d")
print("      bands [2.07, 2.58] and [0.47, 0.56]):")
row("R269's bands are banked as quoted",
    "R/d in [2.07, 2.58] (gaps 1.50, 1.67, 2.41)" in routes, True)
row("builder reproduces all six MATCH",
    out.count("MATCH") >= 10, True)
for g_, r_ in [("1.50", "2.074"), ("1.67", "2.084"), ("2.41", "2.583"),
               ("9.92", "0.472"), ("10.36", "0.560"), ("10.83", "0.547")]:
    row(f"  gate row gap {g_} / R-over-d {r_} present",
        g_ in out and r_ in out, True)
print()
print("  A2  the seven R275 citations, located verbatim before use:")
row("all seven FOUND lines present", out.count("'  FOUND") , 7)
r275 = open(os.path.join(ROOT, "experiments",
                         "witness_search_32_4_q4_out.txt"),
            encoding="utf-8").read()
for s_ in ["P_max(32,4,q=2) = 665,857", "P_max(32,4,q=3) = 257",
           "the q=3 admissible ledger, in full: [97, 193, 257]",
           "EXACT pair-orbit population: 11,505,022"]:
    row(f"  '{s_[:44]}' is in the R275 transcript", s_ in r275, True)
row("builder declares GATE: PASSED", "GATE: PASSED" in out, True)
print("  GATE GRANTED.")

# ---------------------------------------------------------------------------
rule("B  THE RELATION VERDICT, RECOMPUTED FROM THE PRINTED TABLE")

# the 15 R-sample cells (gap, R/d) transcribed from the plot-data
R = [("(16,6)q1", 1.50, 2.074), ("(16,7)q1", 1.58, 1.900),
     ("(16,5)q1", 1.63, 2.398), ("(16,4)q1", 1.67, 2.084),
     ("(16,3)q1", 2.36, 2.953), ("(32,4)q1", 2.41, 2.583),
     ("(16,2)q1", 3.60, 1.782), ("(32,3)q1", 4.90, 2.160),
     ("(32,2)q1", 6.43, 1.240), ("(16,5)q2", 6.59, 0.967),
     ("(16,7)q2", 9.45, 1.198), ("(16,8)q1", 9.92, 0.472),
     ("(16,6)q2", 10.36, 0.560), ("(16,4)q2", 10.83, 0.547),
     ("(64,2)q1", 11.85, 0.782)]
row("R-sample size", len(R), 15)


def spearman(pairs):
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        rk = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk
    xs = ranks([p[1] for p in pairs])
    ys = ranks([p[2] for p in pairs])
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = math.sqrt(sum((a - mx) ** 2 for a in xs)
                    * sum((b - my) ** 2 for b in ys))
    return num / den


rho = spearman(R)
row("Spearman(gap, R/d), recomputed", round(rho, 3), -0.786)
row("clause 1: |rho| >= 0.7", abs(rho) >= 0.7, True)

# knee scan: count misclassifications for every candidate threshold
best = None
for g_ in sorted(set([c[1] for c in R])) + [6.51]:
    mis = sum(1 for _, gap, rd in R
              if (gap <= g_ and rd < 1) or (gap > g_ and rd >= 1))
    if best is None or mis < best[1]:
        best = (g_, mis)
mis651 = sum(1 for _, gap, rd in R
             if (gap <= 6.51 and rd < 1) or (gap > 6.51 and rd >= 1))
row("misclassifications at g* = 6.51", mis651, 1)
row("no threshold does better than 1", best[1], 1)
row("the misclassified cell is (16,7) q=2",
    [c[0] for c in R if (c[1] > 6.51 and c[2] >= 1)], ["(16,7)q2"])
print()
print("  VERDICT (i) MONOTONE-WITH-KNEE IS CONFIRMED ON BOTH REGISTERED")
print("  CLAUSES, recomputed here from the builder's own printed table.")
print()
print("  THE EXCEPTION, TYPED HONESTLY.  (16,7) q=2: gap 9.45, R/d 1.198,")
print("  and #windows = 2 -- the thinnest R measurement in the low region.")
print("  It sits AT the old band edge (R269's low band began at gap ~9.9)")
print("  and its R/d lies BETWEEN the bands, on the interpolating trend.")
print("  TYPE: A BOUNDARY CELL OF A SMOOTH DECLINE, NOT AN OUTLIER -- when")
print("  the underlying relation is a smooth monotone fall, any single hard")
print("  threshold must misclassify near the crossing, and this cell is the")
print("  crossing.  The exception is EVIDENCE OF SMOOTHNESS, which is also")
print("  what the filled middle says.")
print()
print("  THE COORDINATOR'S 'five cells interpolating 2.95 -> 0.97' IS")
print("  CORRECTED: the empty middle (gap 3-9 bits) holds SEVEN alive cells")
print("  of which FOUR have computable R/d -- 1.782, 2.160, 1.240, 0.967,")
print("  spanning 2.16 -> 0.97.  The 2.953 belongs to (16,3) q=1 at gap")
print("  2.36, INSIDE R269's high band, not the middle.  (Streak: thirteen,")
print("  minor grade -- the interpolation claim itself is right.)")
mid = [c for c in R if 3.0 <= c[1] <= 9.0]
row("R/d-computable cells with gap in [3, 9]", len(mid), 4)
row("  their R/d span", (max(c[2] for c in mid), min(c[2] for c in mid)),
    (2.160, 0.967))
row("(16,3) q=1's gap is below 3", 2.36 < 3.0, True)

# ---------------------------------------------------------------------------
rule("C  THE CIRCULARITY VERDICT -- granted; the register closes")

row("(a) five counterexample groups printed", out.count("COUNTEREXAMPLE"), 5)
row("  worst spread 12.00 bits at (16, q=3, D=4)",
    "range 12.00 bits > 0.5" in out, True)
row("(c) P_max IS the largest witness prime (equivalence E)",
    "P_max IS the largest witness prime" in out, True)
row("the pre-declared CIRCULAR verdict fires",
    "VERDICT: CIRCULAR -- THE ATLAS IS DESCRIPTIVE, NOT A PREDICTOR" in out,
    True)
print()
print("  GRANTED AS PRE-DECLARED (my own consultation's failure mode): the")
print("  gap is not a function of (n,q,D) -- t enters, by counterexample --")
print("  and the bottom endpoint is the largest witness prime itself, so")
print("  computing the gap requires the factored enumeration that finds")
print("  every witness anyway.  THE 2c REGISTER CLOSES: DESCRIPTIVE, WITH")
print("  THE REASON.  Sweep-spending decisions do NOT become computations;")
print("  the consultation's hoped-for outcome fails at the bottom endpoint,")
print("  said plainly.")

# ---------------------------------------------------------------------------
rule("D  THE (4t)^(phi/2) FORM -- half of it IS a theorem, derived here")

print("  THE BUILDER'S GRADE: 'MEASURED, NOT A THEOREM'.  UPGRADED BY")
print("  DERIVATION, FOR THE BOUND HALF ONLY.  R89's banked Parseval")
print("  identity:")
R89 = ("THE.HALF.IN.P.TO.THE.Q.OVER.TWO.IS.A.PRIME.COUNT.THE.WEIL.ANALOGY."
       "INVERTS.AND.THE.PLACE.SELECTION.LAW")
row("R89 banks mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||^2",
    "mean_{m odd}|c^(m)|^2 = 4t" in st(R89), True)
print()
print("  THE TWO LINES.  For a q=1 ledger value N = |N(x_1)| with x_1 != 0:")
print("    N^2   = prod over the phi odd rows of |c^(m)|^2")
print("          <= ( mean |c^(m)|^2 )^phi          [AM-GM]")
print("          =  ( 4t - ||c_fold||^2 )^phi <= (4t)^phi   [R89, banked]")
print("    hence N <= (4t)^{phi/2}, ALWAYS, at q = 1 -- A THEOREM, from one")
print("    banked identity and AM-GM.  Attainment forces BOTH equality")
print("    cases: ||c_fold|| = 0 (the antipodal-flip class, banked as the")
print("    equality case in HEIGHT.FAMILY) AND a FLAT odd spectrum")
print("    (|c^(m)|^2 = 4t at every odd m).  The per-conjugate scale is")
print("    2 sqrt(t) -- exactly the Mahler/AM-GM scale R16.4/R20.3 banked.")
hf = ("HEIGHT.FAMILY.IS.DIRECTION.WRONG.AND.THE.ESTIMATE.IS.ATTAINED")
row("the flip class is banked as the equality case ||c_fold|| = 0",
    "||c_fold|| = 0" in st(hf), True)
print()
print("  CHECKED AGAINST EVERY q=1 ROW OF THE ATLAS (the bound must HOLD")
print("  everywhere, attained on the builder's hold set):")
q1 = [("(4,2)", 2, 2, 3.00), ("(8,2)", 4, 2, 6.00), ("(8,3)", 4, 3, 7.17),
      ("(8,4)", 4, 4, 7.00), ("(16,2)", 8, 2, 12.00), ("(16,3)", 8, 3, 14.34),
      ("(16,4)", 8, 4, 15.61), ("(16,5)", 8, 5, 17.05),
      ("(16,6)", 8, 6, 18.17), ("(16,7)", 8, 7, 19.23),
      ("(16,8)", 8, 8, 19.09), ("(32,2)", 16, 2, 24.00),
      ("(32,3)", 16, 3, 28.68), ("(32,4)", 16, 4, 31.23),
      ("(64,2)", 32, 2, 48.00)]
viol = []
exact = []
for name, phi, t_, top in q1:
    bound = phi / 2 * math.log2(4 * t_)
    if top > bound + 5e-3:   # print-rounding tolerance (2 decimals)
        viol.append(name)
    if abs(top - bound) < 5e-3:
        exact.append(name)
row("q=1 cells violating N <= (4t)^(phi/2)", viol, [])
row("q=1 cells attaining it exactly", len(exact), 9)
row("  the hold set is {t <= 3} union {t = n/2 - 1}",
    sorted(exact), sorted(["(4,2)", "(8,2)", "(8,3)", "(16,2)", "(16,3)",
                           "(16,7)", "(32,2)", "(32,3)", "(64,2)"]))
print()
print("  SCOPE OF THE UPGRADE, STATED HARD: the THEOREM is the q=1 UPPER")
print("  BOUND (and it explains 'the archimedean bound is never attained':")
print("  (2t)^phi = (4t^2)^{phi/2} > (4t)^{phi/2} for t > 1).  It does NOT")
print("  extend to q >= 2, where the ledger's top can EXCEED the bound --")
print("  the atlas's own rows (16,4) q=4 top 24.00 vs bound 16, (8,4) q=2")
print("  top 10.00 vs 8 -- because pairs with x_1 = 0 escape the")
print("  hypothesis.  THE HOLD-SET CHARACTERIZATION ({t <= 3} u {t = n/2-1})")
print("  STAYS MEASURED: attainment needs a flip pair with flat odd")
print("  spectrum to EXIST in the cell, and which (n,t) admit one is not")
print("  derived here.  REGISTERED (cheap, n <= 32 enumeration): the")
print("  attainment characterization -- NOT spawned, cost minutes.")
row("  q>=2 escape rows exist as printed",
    "(16,4) q=4      24.00" in out and "(8,4) q=2      10.00" in out, True)

# ---------------------------------------------------------------------------
rule("E  METHOD ITEMS")

row("the exposure disclosure is in the frozen header",
    "DISCLOSURE, FIRST: feasibility prototyping" in out, True)
row("what was NOT computed at freeze is itemized",
    "any R/d for any new\ncell" in out or "any R/d for any new" in out, True)
print("  ADJUDICATED: THE DISCIPLINE HELD AT THE LEVEL THAT MATTERS.  The")
print("  registered verdicts are RELATION-level ((i)/(ii)/knee/closed-form),")
print("  and none of those was computed when the thresholds froze; the")
print("  exposed per-cell figures could not tune a relation threshold that")
print("  had standard values (0.7/0.4 bands, 1-vs-3 misclassifications).")
print("  The disclosure itself is the R252-lineage practice -- log the")
print("  exposure, do not pretend it away -- and it is what makes the")
print("  freeze auditable.  HELD.")
print()
row("R_cond carried as sensitivity only, R/d registered",
    "R_cond IS CARRIED AS A SENSITIVITY COLUMN ONLY" in out, True)
row("no verdict reads R_cond",
    "it does not replace R/d and no verdict reads it" in out, True)
print("  CONFIRMED AS THE RIGHT READING OF MY OWN RULE: R279's rule demands")
print("  the null carry the sample's forced conditioning WHEN THE VERDICT IS")
print("  A SIGNIFICANCE CLAIM AGAINST THE NULL.  Here the verdict is a")
print("  RELATION between two columns, R/d is R269's ARTIFACT-typed")
print("  diagnostic (not a significance statistic), and the banked finding")
print("  is stated in R/d -- so commensurability wins, the conditioned")
print("  variant rides as sensitivity (R275's rho' precedent), and R_cond >")
print("  R/d everywhere confirms the direction of the conditioning without")
print("  changing any verdict.  RIGHT CALL.")

# ---------------------------------------------------------------------------
rule("F  CONSEQUENCES -- the screen graded; registers updated")

print("  THE SCREEN ('gap < 3 => R/d ~ 2+; gap > 9 => ~ 0.5'): GRADED AS")
print("  DESCRIPTIVE CONTENT INSIDE THE ATLAS ROW, NOT BANKED AS A TOOL.")
print("  Reasons, both structural: (1) the gap is computable only AFTER the")
print("  factored enumeration, at which point every witness prime is in")
print("  hand and the screen predicts nothing that is not already known;")
print("  (2) R/d is ARTIFACT-TYPED (R269) -- a screen on a normalization")
print("  diagnostic is bookkeeping about the null, not about the arithmetic.")
print("  What IS banked: the monotone-with-knee RELATION as the artifact's")
print("  measured mechanism curve -- R269's typing PREDICTED the direction")
print("  (a large gap inflates K(p) exactly where R is measured), and the")
print("  atlas confirms it as a populated monotone curve.  The relation is")
print("  the artifact's shape, said as that.")
print()
print("  REGISTERS UPDATED:")
print("   CLOSED   my consultation item 2c / the cliff-gap register --")
print("            answered: DESCRIPTIVE, with the pre-declared circularity")
print("            as the reason.  No successor register for prediction.")
print("   OPENED   the attainment characterization for (4t)^{phi/2} at q=1")
print("            (which (n,t) contain a flip pair with flat odd spectrum)")
print("            -- minutes at n <= 32, NOT commissioned.")
print("   STANDING R275's N(I_4)-support measurement; R279's REG-1 (32,t,2,97)")
print("            and REG-2 (full-scale conditioned null) -- unchanged.")
print()
print("  COUNTING LAW AT FULL STRENGTH (prize-lane arithmetic): a monotone")
print("  relation between a ledger summary and a null-normalization")
print("  diagnostic, a circularity verdict, and a two-line bound on a")
print("  finite family supply no constraint, bound or computation on")
print("  harith.  BIT-GAIN 0.0000.  NO ROUTE MINTED.")
