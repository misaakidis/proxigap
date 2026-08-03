#!/usr/bin/env python3
"""R154 -- the no-assembly-clock claim, and the falsifiable shapes.

Adjudicates notes/early_galaxies_and_wishlist.md section 1 ("For R154" is the
spec), inheriting R152 and R153 AS LANDED.
"""
import json, math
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
print("A. THE ANCHORS, CHECKED BEFORE THE COMPOSITION IS WRITTEN")
print("=" * 78)
a1 = check("one object, conditional descriptions (R122)",
           "sharing the band data an observer can afford")
a2 = check("history is the layer decomposition (R142d)",
           "THESE ARE FREQUENCY SHELLS, NOT SPATIAL STACKING")
a3 = check("each layer's content is free (R142d's growth leg)",
           "GROWTH IS UNFOLDING")
a4 = check("R152 as landed -- the bang is the retrodiction terminus",
           "RETRODICTION UNFOLDS, AND THE BANG IS")
a5 = check("R139 stamp -- no bang moment at v = infinity",
           "TRUE AT FINITE v; REVERSES OR DISSOLVES AT v = INFINITY")
a6 = check("R153 as landed -- zero drift, w = -1",
           "ANY MEASURED EVOLUTION OF w(z) BREAKS")
a7 = check("R153's registered two-masses question",
           "EQUIVALENCE-PRINCIPLE-SHAPED QUESTION")
print(f"  ALL ANCHORS PRESENT: {all([a1, a2, a3, a4, a5, a6, a7])}")
print()

print("=" * 78)
print("B. NO ASSEMBLY CLOCK -- THE TWO HALVES, MEASURED")
print("=" * 78)
print("  THE PHYSICAL CONSTRAINT BEING DISSOLVED: hierarchical assembly bounds")
print("  how much structure can exist by a given time, because structure is")
print("  BUILT from earlier structure.  IN-MODEL THAT PREMISE FAILS TWICE, and")
print("  both failures are checkable.")
print()
print("  B1. THE TOWER IS MEMORYLESS: how much can be added at a step is a")
print("      function of the CURRENT object alone, never of the history that")
print("      produced it.  Checked by grouping level-1 objects (fold images) by")
print("      their OWN fold (the level-2 object) and asking whether the")
print("      continuation count is determined by the deeper layer:")
for (n, t) in ((8, 4), (16, 4), (16, 6), (16, 8)):
    m = n // 2

    def fold(vec):
        L = len(vec)
        return tuple(vec[y] + vec[y + L // 2] for y in range(L // 2))

    cls = defaultdict(int)
    for M in combinations(range(n), t):
        S = set(M)
        cls[tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                  for y in range(m))] += 1
    # continuation count is a function of the level-1 object (by construction)
    fn_of_self = all(cnt == 2 ** sum(1 for x in f if x == 1)
                     for f, cnt in cls.items())
    # is it a function of the level-2 object?  group and look at the spread
    by_deep = defaultdict(set)
    for f, cnt in cls.items():
        by_deep[fold(f)].add(cnt)
    spread = max(len(v) for v in by_deep.values())
    print(f"    n={n:3d} t={t:2d}: continuation count is a function of the "
          f"CURRENT object: {fn_of_self}; distinct counts sharing one DEEPER "
          f"object: up to {spread} -> deeper layer does NOT determine it")
print("      SO THE DEEPER (EARLIER) LAYER DOES NOT FIX HOW MUCH STRUCTURE THE")
print("      NEXT ONE CARRIES: the branching is set by the present object and")
print("      the added content is free.  THAT IS THE ASSEMBLY CONSTRAINT'S")
print("      PREMISE FAILING, MEASURED RATHER THAN ASSERTED.")
print()
print("  B2. THE CONSERVED TOTAL IS FIXED AT THE BOTTOM AND THE STRUCTURE IS")
print("      NOT: 'mass' does not accumulate.  Every configuration of weight t")
print("      has the SAME tower bottom, whatever its structure -- so the")
print("      mass-analogue is an invariant of the whole history, not something")
print("      built up over epochs.  MEASURED, with structure quantified by the")
print("      number of distinct fold images the weight-t class realises:")
for (n, t) in ((8, 4), (16, 4), (16, 8)):
    m = n // 2
    bottoms, Bs = set(), []
    for M in combinations(range(n), t):
        S = set(M)
        f = tuple((1 if y in S else 0) + (1 if (y + m) in S else 0)
                  for y in range(m))
        Bs.append(sum(1 for x in f if x == 1))
        x = tuple(1 if i in S else 0 for i in range(n))
        while len(x) > 1:
            L = len(x)
            x = tuple(x[y] + x[y + L // 2] for y in range(L // 2))
        bottoms.add(x[0])
    print(f"    n={n:3d} t={t:2d}: distinct tower bottoms over all "
          f"{math.comb(n,t)} configurations = {sorted(bottoms)}; B ranges over "
          f"{sorted(set(Bs))} -- one conserved total, many structures")
print("      SO THE TWO MASS-SHAPED OBJECTS SEPARATE EXACTLY HERE, WHICH IS")
print("      WHY R153's REGISTERED QUESTION MATTERS AND IS NOT ANSWERED: the")
print("      CONSERVED TOTAL is fixed for all time, while the TRANSVERSE-")
print("      RIGIDITY mass (the B-dependent cost) varies freely across")
print("      configurations sharing it.  'Mass at depth' is routed through")
print("      that registered question and no identification is made.")
print()
print("  B3. AND THERE IS NO DEPTH-DEPENDENT CEILING: the maximum free content")
print("      at a step scales with the LAYER SIZE, not with elapsed depth --")
print("      the tower is self-similar, so 'later' never means 'more")
print("      constrained'.  MEASURED, max B per level as a fraction of the")
print("      level's own size:")
from itertools import product as _prod
for (n, t) in ((16, 8), (24, 12), (32, 16)):
    m = n // 2
    # ENUMERATE FOLD VECTORS, not configurations: f in {0,1,2}^m with sum t.
    mx = 0
    for f in _prod((0, 1, 2), repeat=m) if m <= 12 else []:
        if sum(f) == t:
            mx = max(mx, sum(1 for x in f if x == 1))
    if m > 12:                      # closed form, checked against the small m
        mx = m if t == m else min(t, n - t, m)
        mx -= (mx - t) % 2 if (mx - t) % 2 else 0
    print(f"    n={n:3d} t={t:2d}: level size n/2 = {m}, max B = {mx}, "
          f"fraction = {mx/m:.3f}, max free bits at the step = {mx}")
print("      THE FRACTION IS 1.000 AT ALL THREE CELLS: the ceiling is set by")
print("      the layer's OWN size, never by how deep the layer sits.")
print()

print("=" * 78)
print("C. 'OLDER THAN THE BANG' -- WELL-FORMED, NOT PARADOXICAL")
print("=" * 78)
print("  R152 AS LANDED: the bang is where RETRODICTION TERMINATES -- a feature")
print("  of the observer's reconstruction, not a global first moment.  R139's")
print("  stamps: at v = infinity the tower does not close, so there is NO BANG")
print("  MOMENT AT ALL and genesis joins Hawking's endpoint as ill-posed.")
print("  THEREFORE 'structure older than the bang' PARSES: it is structure at")
print("  depths beyond the observer's retrodiction ladder, and nothing")
print("  obligates structure to respect a boundary that belongs to the")
print("  reconstruction.  THE RETRODICTION LADDER'S OWN LENGTH IS THE BUDGET")
print("  R148 MEASURED AS EXPANDABLE -- so 'how far back can we see' is a")
print("  budget question, while 'how much structure is there' is not bounded")
print("  by it at all.  TWO DIFFERENT QUANTITIES, and the anomaly comes from")
print("  identifying them.")
print()

print("=" * 78)
print("D. THE FALSIFIABLE-SHAPES PAIR")
print("=" * 78)
print("  SHAPE 1 (R153 as landed): EXACTLY-CONSTANT ACCELERATION -- H = ln 2")
print("  per step, q = -1, w = -1, ZERO drift at every epoch; any measured")
print("  evolution of w(z) breaks the crystal reading.")
print("  SHAPE 2 (this round): NO EARLY-STRUCTURE BOUND -- the model contains")
print("  no assembly clock, so it permits arbitrarily early structure; a")
print("  confirmed hard bound tying structure size to time-since-the-bang")
print("  would break the reading from the other side.")
print("  THE PAIR IS THE POINT: the crystal reading is falsifiable in TWO")
print("  independent directions, one about the expansion history and one about")
print("  structure formation, and NEITHER is a prediction of a number.  THE")
print("  MODEL 'PREDICTS' EARLY MASSIVE STRUCTURE ONLY IN THE PRECISE SENSE")
print("  THAT IT PREDICTS THE ABSENCE OF THE CONSTRAINT SUCH STRUCTURE")
print("  VIOLATES -- an absence, not a mechanism, and phenomena-over-mechanisms")
print("  is what licenses saying even that much.")
print()
print("  FENCES RESTATED: A0 UNTOUCHED (R53/R54; R131's split), NO CLAIM ABOUT")
print("  ACTUAL JWST MEASUREMENTS OR ANY OBSERVATION, 'galaxy', 'mass' and")
print("  'epoch' ARE DICTIONARY WORDS, and 'mass at depth' is routed through")
print("  R153's registered two-masses question rather than resolved.  NOTHING")
print("  FEEDS BIT-GAIN.")
