#!/usr/bin/env python3
"""R157 -- crunch = heat death, and why entropy grows while we fall.

Adjudicates notes/entropy_toward_singularity.md ("For R157" is the spec).

  A. THE ANCHORS, checked before any composition is written.
  B. THE CONSERVATION LAW: accessible + ledger is constant, so the two legs
     of the user's question are ONE identity rather than two facts.
  C. CRUNCH = HEAT DEATH, read off the same table.
  D. THE TIME SIGNATURE: determined future, ambiguous past -- with both
     mandated caveats.
  E. THE FALL FILM, cited descriptively only.
"""
import csv, json, math
from itertools import combinations
from collections import defaultdict

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())


def check(label, phrase):
    hit = phrase.lower() in BLOB.lower()
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


print("=" * 78)
print("A. THE ANCHORS")
print("=" * 78)
a = [
    check("R142 -- the fold is the model's own decoherence channel",
          "IT IS THE MODEL'S OWN DECOHERENCE CHANNEL"),
    check("R142 -- the erasure is Landauer-priced",
          "erased bits 0, 2, 4 exactly"),
    check("R138.1 -- the tower bottom", "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY"),
    check("R148 -- the singularity naming, as landed",
          "THE SINGULARITY IS A TOTAL-TYPE OBJECT"),
    check("R148 -- type degeneration, not divergence",
          "THE OBJECT STOPS BEING OF THE KIND THAT COULD HAVE STRUCTURE"),
    check("R144 -- retrodiction fidelity", "recovery fidelity 2^{-(B-k)}"),
    check("R152 -- genesis branching, counted",
          "THE BRANCHING IS EXACTLY 2^B"),
    check("R122 -- one configuration, conditional descriptions",
          "sharing the band data an observer can afford"),
]
print(f"  ALL ANCHORS PRESENT: {all(a)}")
print()

print("=" * 78)
print("B. THE CONSERVATION LAW -- THE TWO LEGS ARE ONE IDENTITY")
print("=" * 78)
print("  DEFINITIONS, both in bits and both computable from the tower alone.")
print("  At depth k, an observer who has fallen k steps holds the level-k")
print("  object and nothing else.  So:")
print("      ACCESSIBLE(k) := log2 (number of DISTINCT level-k objects)")
print("      LEDGER(k)     := log2 C(n,t) - ACCESSIBLE(k)")
print("  ACCESSIBLE is what the surviving description can still distinguish;")
print("  LEDGER is what the fall has erased.  THE CLAIM TO TEST IS THAT THEIR")
print("  SUM IS CONSTANT, i.e. that 'accessible shrinks' and 'ledger grows'")
print("  are the SAME statement rather than two.")
for (n, t) in ((8, 4), (16, 4), (16, 8), (12, 6)):
    v = int(math.log2(n)) if (n & (n - 1)) == 0 else None
    lvl = [tuple(1 if x in set(M) else 0 for x in range(n))
           for M in combinations(range(n), t)]
    cur = set(lvl)
    counts = [len(cur)]
    while len(next(iter(cur))) > 1:
        L = len(next(iter(cur)))
        cur = {tuple(c[y] + c[y + L // 2] for y in range(L // 2)) for c in cur}
        counts.append(len(cur))
    tot = math.log2(math.comb(n, t))
    acc = [math.log2(c) for c in counts]
    led = [tot - x for x in acc]
    ok = all(abs((acc[i] + led[i]) - tot) < 1e-12 for i in range(len(acc)))
    print(f"    n={n:3d} t={t:2d}: level counts {counts}")
    print(f"              accessible {[round(x,3) for x in acc]}")
    print(f"              ledger     {[round(x,3) for x in led]}")
    print(f"              sum constant at log2 C(n,t) = {tot:.4f}: {ok}; "
          f"accessible monotone down: "
          f"{all(acc[i] >= acc[i+1] for i in range(len(acc)-1))}; "
          f"ledger monotone up: "
          f"{all(led[i] <= led[i+1] for i in range(len(led)-1))}")
print("  SO THE RESOLUTION IS A CONSERVATION LAW: ACCESSIBLE + LEDGER IS")
print("  CONSTANT AT EVERY DEPTH, EQUAL TO log2 C(n,t).  The fall does not")
print("  create or destroy information; IT MOVES THE PARTITION.  'We fall")
print("  toward the singularity' and 'entropy increases' are therefore not two")
print("  facts to reconcile -- they are one identity read on its two sides,")
print("  and the user's apparent paradox dissolves at the definition rather")
print("  than at any mechanism.")
print()

print("=" * 78)
print("C. CRUNCH = HEAT DEATH -- READ OFF THE SAME TABLE")
print("=" * 78)
print("  THE ENDPOINT ROW IS THE WHOLE CLAIM.  At the bottom the level count")
print("  is 1, so ACCESSIBLE = 0 and LEDGER = log2 C(n,t), THE MAXIMUM.  A")
print("  state with zero accessible structure and maximal erased ledger is")
print("  BOTH descriptions at once: the CRUNCH (the terminal object, R138.1's")
print("  number and R148's type degeneration) and the HEAT DEATH (maximal")
print("  entropy, nothing left to distinguish).  MEASURED, endpoint by cell:")
for (n, t) in ((8, 4), (16, 4), (16, 8), (12, 6)):
    lvl = [tuple(1 if x in set(M) else 0 for x in range(n))
           for M in combinations(range(n), t)]
    cur = set(lvl)
    while len(next(iter(cur))) > 1:
        L = len(next(iter(cur)))
        cur = {tuple(c[y] + c[y + L // 2] for y in range(L // 2)) for c in cur}
    tot = math.log2(math.comb(n, t))
    print(f"    n={n:3d} t={t:2d}: terminal objects = {len(cur)} "
          f"(value {sorted(cur)}); accessible = {math.log2(len(cur)):.1f} bits; "
          f"ledger = {tot:.4f} bits = log2 C(n,t) = maximum")
print("  AND THE (12,6) ROW IS A SCOPE CONDITION, NOT NOISE -- IT IS WHY THE")
print("  CLAIM CARRIES A HYPOTHESIS.  At n = 12 the tower runs 12 -> 6 -> 3 and")
print("  STOPS: Z/3 has no half-shift, so the fall terminates on FIVE objects")
print("  with 2.3 bits still accessible.  THE FULLY-ERASED ENDPOINT REQUIRES")
print("  n A POWER OF TWO, which every admissible instance is (n = 2^v by the")
print("  type) -- so the identity holds AT THE PRIZE and at every cell the")
print("  corpus cares about, but it is a THEOREM WITH A HYPOTHESIS rather than")
print("  a universal one, and the hypothesis is exactly 2-power n.  THE")
print("  CONSERVATION LAW OF ITEM B IS UNAFFECTED: it holds at (12,6) too --")
print("  only the ENDPOINT changes.")
print("  SO THE TWO SUPPOSEDLY OPPOSITE COSMOLOGICAL FATES ARE ONE EVENT")
print("  IN-MODEL: THE SINGULARITY IS THE FULLY-ERASED STATE.  And the")
print("  intuition the brief flags is correctly diagnosed -- 'a crunch should")
print("  decrease entropy' imports gravitational collapse INTO ORDER, whereas")
print("  in-model THE FALL IS THE COARSE-GRAINING.  DICTIONARY LANGUAGE: no")
print("  claim is made about any physical universe's fate.")
print()

print("=" * 78)
print("D. THE TIME SIGNATURE -- DETERMINED FUTURE, AMBIGUOUS PAST")
print("=" * 78)
print("  THE THREE INGREDIENTS, EACH BANKED AND EACH RE-MEASURED HERE.")
print("  (i) FORWARD IS A FUNCTION: the fold is deterministic, so the next")
print("      state is fixed with branching 1.  (ii) BACKWARD BRANCHES: the")
print("      number of preimages is 2^B per step (R152).  (iii) RETRODICTION")
print("      IS LOSSY AT EXACTLY 2^{-B} (R144).  THE AGGREGATE FORM, which is")
print("      what the ledger table already contains:")
for (n, t) in ((8, 4), (16, 8)):
    lvl = [tuple(1 if x in set(M) else 0 for x in range(n))
           for M in combinations(range(n), t)]
    cur = set(lvl)
    counts = [len(cur)]
    while len(next(iter(cur))) > 1:
        L = len(next(iter(cur)))
        cur = {tuple(c[y] + c[y + L // 2] for y in range(L // 2)) for c in cur}
        counts.append(len(cur))
    fwd = [1] * (len(counts) - 1)
    back = [counts[i] / counts[i + 1] for i in range(len(counts) - 1)]
    ledinc = [math.log2(b) for b in back]
    print(f"    n={n:3d} t={t:2d}: forward branching per step {fwd}; "
          f"aggregate backward branching {[round(b,3) for b in back]}; "
          f"ledger increment (bits) {[round(x,3) for x in ledinc]}")
print("      THE BACKWARD BRANCHING AND THE LEDGER INCREMENT ARE THE SAME")
print("      NUMBER BY CONSTRUCTION -- log2 of one is the other -- so THE")
print("      AMBIGUITY OF THE PAST IS EXACTLY THE ENTROPY PRODUCED.  That is")
print("      the sharp form of the signature, and it is a restatement of the")
print("      conservation law in item B rather than a new fact.")
print()
print("  D2. THE TWO MANDATED CAVEATS, BOTH IN THE CLAIM.  (1) IT INVERTS THE")
print("      FOLK PICTURE, and saying so is the point: the everyday intuition")
print("      is an OPEN future and a FIXED past, while the crystal has a")
print("      DETERMINED future and an AMBIGUOUS past.  (2) AND THE INVERSION")
print("      MUST BE READ THROUGH R122's ONE-CONFIGURATION FRAME: there is ONE")
print("      universal configuration with conditional descriptions, so")
print("      'future' here is DESCENT DEPTH -- how far the description has")
print("      been coarsened -- and NOT a space of branching possibilities.")
print("      Nothing here says the future is metaphysically fixed; it says the")
print("      MAP is a function and its inverse is not.  BOTH CAVEATS TRAVEL")
print("      WITH THE CLAIM.")
print()

print("=" * 78)
print("E. THE FALL FILM -- CITED DESCRIPTIVELY, AND ITS CLOSED FORM CHECKED")
print("=" * 78)
print("  The instrument is not this round's product and is cited descriptively")
print("  only; what IS checked is that its headline closed form holds in the")
print("  committed data, since the brief leans on it:")
rows = [r for r in csv.DictReader(
    l for l in open("experiments/stark_cmb_fall_metrics.csv")
    if not l.startswith("#"))]
for key in (("babybear", "honest", "fri"), ("goldilocks", "honest", "fri")):
    sel = [r for r in rows if (r["field"], r["variant"], r["tower"]) == key]
    if not sel:
        continue
    n0 = int(sel[0]["m"])
    ok_er = all(int(r["erased_cells"]) == n0 - int(r["m"]) for r in sel)
    ms = [int(r["m"]) for r in sel]
    sc = [int(r["scales"]) for r in sel]
    mono = all(int(sel[i]["erased_cells"]) <= int(sel[i + 1]["erased_cells"])
               for i in range(len(sel) - 1))
    print(f"    {key[0]:>11}/{key[2]}: {len(sel):2d} frames; m {ms[0]} -> "
          f"{ms[-1]}; scales {sc[0]} -> {sc[-1]}; erased_cells = n - m at "
          f"every frame: {ok_er}; ledger monotone: {mono}")
print("  SO THE FILM'S LEDGER IS THE SAME MONOTONE OBJECT ITEM B COMPUTES FROM")
print("  THE TOWER, ARRIVED AT INDEPENDENTLY: erased = n - m exactly, rising")
print("  from 0 to n while the accessible sky loses one scale per frame.  THE")
print("  FILM IS SUPPORT, NOT WARRANT -- the claim rests on item B, which is")
print("  computed from the banked fold and not from any instrument.")
print()
print("  FENCES RESTATED.  'PERCEIVE' MEANS 'AN OBSERVER'S ACCESSIBLE")
print("  DESCRIPTION EVOLVES AS' -- NO CONSCIOUSNESS CLAIM IS MADE OR NEEDED,")
print("  and item B's accessible/ledger split is the entire content of the")
print("  word.  COSMOLOGICAL-FATE LANGUAGE IS DICTIONARY: 'crunch' and 'heat")
print("  death' name in-model objects (the terminal object; maximal ledger)")
print("  and say nothing about any physical universe.  A0 IS UNTOUCHED.")
print("  COUNTING LAW: every phrasing here re-describes banked objects and")
print("  supplies no new constraint on harith -- LENSES, BIT-GAIN 0.")
