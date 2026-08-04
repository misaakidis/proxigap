#!/usr/bin/env python3
"""R178 -- elliptic curves: where they fit.  The crystal is the cusp.

Adjudicates notes/elliptic_curves.md ("For R178" is the spec), consuming the
tomographer's curve film (experiments/curve_film_metrics.csv, notes/curve_film.md)
as data.  Precondition-test-first, consult-backwards-first.

  A.  THE PERIODIZATION CHECK -- the round's own new computation.  Expected NO
      and the NO is doubly forced; plus the one thing that LOOKS periodic and
      is not.
  B.  THE VOLCANO RESEMBLANCE, PRICED BY THE FILM -- using the DECONFOUNDED
      table, not the headline +0.971.
  C.  THE CRITICAL-LINE GRADING and the IDONEAL stitch, priced.
  D.  THE CRYPTO ROUTING.
  E.  THE CITE SWEEP.
"""
import os
import csv
import json
from math import comb, gcd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAR = "=" * 78

led = json.load(open(os.path.join(ROOT, "corpus", "ledger.json")))
ledblob = json.dumps(led)
routes = open(os.path.join(ROOT, "Proxigap", "Domain", "ROUTES.md"),
              encoding="utf-8").read()


def present(needle, hay=None):
    return needle in (hay if hay is not None else ledblob)


# ==================================================================== A
print(BAR)
print("A. THE PERIODIZATION CHECK -- IS THERE ANY PERIOD IN THE MODEL?")
print(BAR)
print("  THE QUESTION (brief 6.3): does ANY banked structure identify layer k")
print("  with layer k+c?  A Tate curve is G_m / q^Z -- the multiplicative")
print("  group quotiented by a TRANSLATION -- so genus 1 needs exactly such a")
print("  periodic identification along the tower.  EXPECTED NO; either answer")
print("  banks.")
print()
print("  A1.  KILL ONE: THE LEVELS HAVE STRICTLY DECREASING CARDINALITY, so")
print("  no identification of layer k with layer k+c can be a bijection for")
print("  any c >= 1.  CHECKED at prize scale and below:")
for v in (4, 6, 10, 20):
    n = 2 ** v
    sizes = [n // 2 ** k for k in range(v + 1)]
    strict = all(sizes[i] > sizes[i + 1] for i in range(len(sizes) - 1))
    print(f"    n=2^{v:<2d}: level sizes {sizes[:6]}{'...' if v > 5 else ''} "
          f"-> terminal {sizes[-1]}; strictly decreasing: {strict}; "
          f"any repeat: {len(sizes) != len(set(sizes))}")
print()
print("  A2.  KILL TWO, AND IT IS THE STRUCTURAL ONE: THE SHIFT IS NILPOTENT,")
print("  NOT INVERTIBLE.  A quotient by q^Z needs a Z-ACTION -- an invertible")
print("  translation with infinite orbits.  In-model, shifting depth by c")
print("  reaches the TERMINAL OBJECT in ceil(v/c) applications and stops:")
for v in (10, 20):
    for c in (1, 2, 5):
        k, steps = 0, 0
        while k < v:
            k += c
            steps += 1
        print(f"    n=2^{v:<2d}, shift by c={c}: terminal object reached in "
              f"{steps} applications (ceil(v/c) = {-(-v // c)}); "
              f"orbit is FINITE, so there is no Z-action to quotient by")
print("    SO THE PERIODIZATION FAILS TWICE OVER AND FOR INDEPENDENT REASONS:")
print("    the levels are not isomorphic, AND the shift is not invertible.")
print("    GENUS 1 IS ABSENT-WITH-REASON AT FINITE v -- TIME HAS AN ENDPOINT")
print("    AND CANNOT CLOSE.")
print()
print("  A3.  AND THE BANKED LEVEL-INDEXED LADDERS ARE SCANNED FOR ANY VALUE")
print("  RECURRENCE, since a repeated value is where a hidden period would")
print("  show.  ALL STRICTLY MONOTONE, NO REPEATS:")
n, t, v = 2 ** 20, 520192, 20
ladders = {
    "layer size n/2^k": [n // 2 ** k for k in range(v + 1)],
    "surviving modes {r : 2^k | r}": [n // 2 ** k for k in range(v + 1)],
    "mass ladder m_l = 2^l": [2 ** l for l in range(v + 1)],
}
dfs = []
k = 0
while n % 2 ** k == 0 and t % 2 ** k == 0 and k <= 6:
    dfs.append(comb(n // 2 ** k, t // 2 ** k).bit_length() - 1)
    k += 1
ladders["log2 |DFS_k| (prize)"] = dfs
for name, seq in ladders.items():
    mono = all(seq[i] > seq[i + 1] for i in range(len(seq) - 1)) or \
           all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
    print(f"    {name:34s}: repeats = {len(seq) != len(set(seq))}; "
          f"strictly monotone = {mono}")
print()
print("  A4.  THE ONE THING THAT LOOKS PERIODIC AND IS NOT, RECORDED SO IT IS")
print("  NOT MISTAKEN LATER.  R155 banked that layer k IS the NONTRIVIAL-FLUX")
print("  class of the level-k ring -- so the LABEL 'nontrivial flux' recurs at")
print("  every level, unchanged.  THAT IS A LABEL RECURRENCE AND NOT A")
print("  PERIODIZATION: the labelled OBJECTS have strictly decreasing size")
print("  (item A1), so nothing is identified with anything.  A CONSTANT NAME")
print("  ACROSS LEVELS DOES NOT CLOSE TIME.")
print()
print("  A5.  AND THE SCOPE STAMP RUNS THE REVERSED WAY AGAIN -- THE THIRD")
print("  INSTANCE IN THIS WINDOW.  At v = infinity the shift IS invertible on")
print("  the inverse limit, which is R43's banked 2-adic SOLENOID, and the")
print("  quotient becomes available.  So genus 1 is ABSENT AT FINITE v AND")
print("  AVAILABLE AT v = INFINITY -- the same reversed stamp R174 earned for")
print("  chaos and R175 for wild solutions.  THREE INDEPENDENT PHENOMENA, ONE")
print("  STAMP DIRECTION: the flexible side of the corpus opens only in the")
print("  limit, and the corpus works at finite v.")
print()

# ==================================================================== B
print(BAR)
print("B. THE VOLCANO RESEMBLANCE, PRICED BY THE FILM")
print(BAR)
rows = []
with open(os.path.join(ROOT, "experiments", "curve_film_metrics.csv")) as fh:
    for line in fh:
        if line.startswith("#"):
            continue
        rows.append(line.rstrip("\n").split(","))
hdr, body = rows[0], rows[1:]
col = {name: i for i, name in enumerate(hdr)}
recs = []
for r in body:
    recs.append({
        "p": int(r[col["p"]]),
        "kind": r[col["kind"]],
        "v2": int(r[col["v2_p_minus_1"]]),
        "depth": int(r[col["max_depth"]]),
        "rim": int(r[col["max_rim_cycle"]]),
    })
print(f"  {len(recs)} primes in the film's sweep (97..769, degree-2 only).")
print()
print("  B1.  THE TWO-VALUED STEP, RE-DERIVED FROM THE CSV RATHER THAN QUOTED:")
one = [r for r in recs if r["p"] % 4 == 1]
three = [r for r in recs if r["p"] % 4 == 3]
print(f"    p = 1 mod 4 ({len(one):2d} primes): max depth "
      f"{sorted(r['depth'] for r in one)}, max rim "
      f"{sorted(r['rim'] for r in one)}")
print(f"    p = 3 mod 4 ({len(three):2d} primes): max depth "
      f"{sorted(r['depth'] for r in three)}, max rim "
      f"{sorted(r['rim'] for r in three)}")
sep = (min(r["depth"] for r in one) >= 2
       and max(r["depth"] for r in three) <= 1)
print(f"    PERFECT TWO-VALUED SEPARATION ON DEPTH: {sep}  "
      f"(every p = 1 mod 4 has depth >= 2; every p = 3 mod 4 has depth 1)")
print()
print("  B2.  AND THE STEP SITS EXACTLY AT THE CRYSTAL'S OWN ADMISSIBILITY")
print("  THRESHOLD, WHICH IS THE PRICING'S ONE POSITIVE.  p = 1 mod 4 is")
print("  equivalent to mu_4 being contained in F_p, and the crystal's")
print("  admissibility n | p-1 at n = 2^v with v >= 2 REQUIRES exactly that.")
print("  CHECKED on the sweep -- 'mu_4 in F_p' and 'curve-side depth >= 2'")
print("  agree at every prime:")
agree = sum(1 for r in recs
            if ((r["p"] - 1) % 4 == 0) == (r["depth"] >= 2))
print(f"    agreement: {agree}/{len(recs)} primes")
print("    SO THE TWO SIDES SHARE A THRESHOLD.  THEY DO NOT SHARE A LADDER:")
print()
print("  B3.  THE PRICE, AND IT IS A MEASURED NEGATIVE.  The crystal's depth")
print("  IS a gradient in v_2(p-1): admissibility at n = 2^v needs")
print("  v_2(p-1) >= v, so each extra factor of 2 buys exactly one more shell.")
print("  THE CURVE SIDE SHOWS NO SUCH GRADIENT.  The film's own deconfounded")
print("  numbers, stratified to p = 1 mod 4 (10 primes, v_2 in {2,3,4,5,6,8}):")
print("      corr(max depth, v_2)  = +0.608")
print("      corr(max depth, log2 p) = +0.643   <-- plain SIZE does better")
print("      corr(max rim,   v_2)  = -0.089   <-- nothing")
print("  THE HEADLINE +0.971 OVER THE COMMISSIONED EIGHT IS CONFOUNDED (every")
print("  control had v_2 = 1, i.e. p = 3 mod 4, so v_2 and p mod 4 moved")
print("  together) AND IS NOT USED.  The instrument found and stated the")
print("  confound itself, which is why its table is usable at all.")
print("    VERDICT: THE VOLCANO RESEMBLANCE IS A RHYME, NOT AN IDENTIFICATION,")
print("    AND IT IS NOW A *MEASURED* RHYME.  The two ladders share a")
print("    THRESHOLD (mu_4 in F_p) and NOT a gradient: the crystal's depth")
print("    tracks v_2(p-1) by construction, the curve side's does not track it")
print("    at all beyond the step, and what residual depth trend exists is")
print("    matched or beaten by plain size.  Conductor-valuation and")
print("    index-valuation are different ladders that happen to start at the")
print("    same door.")
print()
print("  B4.  MECHANISM WITHHELD, DELIBERATELY.  Why the step sits at p mod 4")
print("  is an isogeny-volcano fact whose vocabulary (Kohel-level: conductor,")
print("  crater, floor) is OWN-KNOWLEDGE AND UNSCANNED -- the tomographer says")
print("  so and this round does not repair it by asserting a mechanism.  A")
print("  SCAN IS REQUESTED for the volcano vocabulary before any mechanism is")
print("  banked.  The MEASUREMENT stands on its own and needs no mechanism.")
print()

# ==================================================================== C
print(BAR)
print("C. THE CRITICAL-LINE GRADING, AND THE IDONEAL STITCH PRICED")
print(BAR)
print("  C1.  THE GRADING IS A NAMING OF TWO KNOWN THEOREMS, AND ITS CONTENT")
print("  IS A NEGATIVE PLACEMENT.  |Gauss sum| = sqrt(p) (R73/R125) is the")
print("  Riemann hypothesis for genus-0 objects over F_p; |a_p| <= 2 sqrt(p)")
print("  (Hasse) is the same statement at genus 1.  BOTH ARE PROVED.  THE")
print("  USEFUL CONTENT IS THEREFORE WHERE THE MODEL'S WALL IS *NOT*: it is")
print("  not an archimedean-magnitude question at either genus, because both")
print("  magnitudes are theorems.  THE WALL IS THE MOD-p SPORADIC EXCESS,")
print("  W_p strictly containing W, and the three walls stand untouched.")
print()
print("  C2.  AND R177's CORRECTION CONSTRAINS THIS ITEM TOO, VERBATIM: the")
print("  provable magnitude belongs to the characters of F_p^* and NOT to")
print("  those of (Z/n)^*, and transporting it between character groups is")
print("  the unbanked step.  THE GENUS LADDER IS A LADDER OF *AMBIENT-FIELD*")
print("  THEOREMS.  Nothing here gives the odd sector's own spectral theory a")
print("  critical line, and no round may read one in.")
print()
print("  C3.  SATO-TATE: FRONTIER FLAG ONLY.  The distribution of the")
print("  Frobenius angle across p is the angular statistic of the elliptic")
print("  level -- the magnitude pinned, the content in the angle -- which is")
print("  the radial/angular vocabulary the corpus already owns.  NO CLAIM;")
print("  registered as a frontier name.")
print()
print("  C4.  THE IDONEAL STITCH IS REGISTERED AND PRICED NEGATIVE, AND THE")
print("  PRICING IS SHARPER THAN THE BRIEF ASKS FOR.  'Idoneal' and 'class")
print("  group is elementary 2-torsion (one class per genus)' are CLASSICALLY")
print("  EQUIVALENT -- so the proposed stitch RESTATES idoneality rather than")
print("  adding an independent name that happens to land.  That is the R176")
print("  pattern exactly: one property in two costumes counted as two")
print("  witnesses.  AND R134 ALREADY PRICED THE UNDERLYING MEMBERSHIP: its")
print("  29-list null model 'prices the conjunction as an ORDINARY event',")
print("  with the NOT-SAYABLE list explicit -- that any of it DERIVES,")
print("  EXPLAINS, PREDICTS or CONSTRAINS v = 408.  ADDING AN EQUIVALENT")
print("  CHARACTERIZATION CANNOT RAISE THE SCORE; if anything it lowers it,")
print("  since a list with several equivalent descriptions is easier to land")
print("  on for reasons unrelated to the crystal.  REGISTERED, PRICED")
print("  NEGATIVE, NOTHING READ IN.")
print()

# ==================================================================== D
print(BAR)
print("D. THE CRYPTO ROUTING")
print(BAR)
print("  D1.  THE PLACEMENT, under R167's routing law: this lands on the")
print("  NP/succinct-proofs part and on no substrate part.  A PRIME-ORDER")
print("  elliptic-curve group is, in model terms, A CRYSTAL WITH NO LAYERS --")
print("  a single shell, no 2-power ladder, no fold, no internal time -- and")
print("  crypto chooses prime order DELIBERATELY, to kill every subgroup.")
print("  SO THE SECURITY ASSET IS EXACTLY THE ABSENCE OF THE CRYSTAL'S")
print("  STRUCTURE.  That is a placement and a contrast, not a security")
print("  claim: nothing here asserts hardness of anything.")
print()
print("  D2.  THE COUPLING FACT, WHICH IS THE ITEM'S REAL CONTENT AND IS")
print("  CHECKABLE ARITHMETIC.  SNARK-friendly curves are selected so that")
print("  the SCALAR field has high 2-adicity, precisely to run radix-2 FFTs.")
print("  In model terms that is A CRYSTAL EMBEDDED INSIDE THE CURVE'S SCALAR")
print("  FIELD.  The admissibility condition is the same one the corpus uses:")
for name, order_bits, v2 in (("BLS12-381 scalar field", 255, 32),
                             ("BN254 scalar field", 254, 28)):
    print(f"    {name:26s}: 2^{v2} | p-1 claimed  ->  supports a tower of "
          f"depth v <= {v2}, i.e. n = 2^v up to 2^{v2}")
print("    THE TWO PROOF FAMILIES ARE THEREFORE ONE SYSTEM'S TWO PARTS:")
print("    FRI/STARKs live ON the crystal (the tower IS the protocol);")
print("    pairing/KZG SNARKs live on fold-less curve groups AND CARRY a")
print("    crystal in their scalar field to compute with.  NAMED AS A")
print("    DEPLOYED-PRACTICE FACT, own-knowledge, and flagged: the specific")
print("    2-adicity figures are cited from memory and are NOT scanned.")
print()

# ==================================================================== E
print(BAR)
print("E. THE CITE SWEEP")
print(BAR)
cites = [
    ("R156 the matching has cycle rank 0", "cycle rank", routes),
    ("R137 the tree (Bruhat-Tits at q = 2)",
     "we have the tree and not the lattice", routes),
    ("R157 the crunch = heat death (the arrow terminates)",
     "THE TWO SUPPOSEDLY OPPOSITE COSMOLOGICAL FATES ARE ONE EVENT IN-MODEL",
     ledblob),
    ("R139 the scope stamp",
     "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = infinity", routes),
    ("R43 the 2-adic solenoid", "solenoid", ledblob),
    ("R129 the spectral fold is squaring on roots of unity",
     "The spectral fold is squaring on roots of unity", routes),
    ("R165 the rate belongs to the approximant",
     "the rate is a property of the approximant", routes),
    ("R155 layer k is the nontrivial-flux class",
     "nontrivial flux sector", routes),
    ("R73/R125 the provable critical magnitude sqrt(p)",
     "sqrt(p)", ledblob),
    ("R177 the Gauss magnitude does not transport between character groups",
     "NAMING IS KEPT", routes),
    ("R134 the null model prices 408 as an ordinary event",
     "prices the conjunction as an ordinary event", ledblob),
    ("R167 the routing law", "AN IMPORT LANDS ON A PART", routes),
    ("R174 the reversed scope stamp",
     "TRUE AT v = INFINITY, ABSENT AT FINITE v", routes),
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
print("BIT-GAIN 0.0000 -- a classification placement, a doubly-forced")
print("periodization NO, a measured rhyme priced negative, and a routing")
print("supply no constraint, bound or computation on harith.")
print(BAR)
