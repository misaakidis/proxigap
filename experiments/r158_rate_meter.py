#!/usr/bin/env python3
"""R158 -- the rate meter: early arrival, three coordinates, one number.

Adjudicates the p*-film's early-arrival finding (notes/stark_cmb_pstar.md).

  A. THE ANCHORS.
  B. THE THEOREM, derived from B7 ALONE and then verified across rates.
  C. THE UNIFICATION: three instrument coordinates, one number log2(1/rate).
  D. THE DESIGN POINT, as a descriptive observation about the reference
     implementation.
"""
import csv, json, math, random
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


def v2(r):
    k = 0
    while r % 2 == 0:
        r //= 2
        k += 1
    return k


print("=" * 78)
print("A. THE ANCHORS")
print("=" * 78)
a = [
    check("B7's intertwining, the theorem's only input",
          "sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}"),
    check("R157's scope condition, which travels here",
          "THE FULLY-ERASED ENDPOINT REQUIRES n A POWER OF TWO"),
    check("the four-names precedent (R140b), the unification's shape",
          "FOUR-NAMES"),
    check("R142d -- layers are frequency shells",
          "THESE ARE FREQUENCY SHELLS, NOT SPATIAL STACKING"),
]
print(f"  ALL ANCHORS PRESENT: {all(a)}")
print()

print("=" * 78)
print("B. THE THEOREM -- DERIVED FROM B7 ALONE, THEN VERIFIED")
print("=" * 78)
print("  THE DERIVATION NEEDS NO POLYNOMIALS AND NO INSTRUMENT.  B7 banks")
print("  sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}, so iterating k times gives")
print("      spectrum of fold^k(c) at r  =  spectrum of c at 2^k r.")
print("  A vector is CONSTANT exactly when its spectrum vanishes at every")
print("  r != 0.  So fold^k(c) IS CONSTANT IFF sigma_n(c) VANISHES AT EVERY")
print("  NONZERO MULTIPLE OF 2^k.  Now let the codeword be BAND-LIMITED with")
print("  band edge D, i.e. sigma_n(c)_r = 0 for r >= D (rate = D/n).  The")
print("  nonzero multiples of 2^k below D are 2^k, 2*2^k, ..., and there are")
print("  NONE exactly when 2^k >= D.  THEREFORE:")
print("      fold^k(c) is constant  <==  2^k >= D = n * rate,")
print("      i.e.  k >= log2 n - log2(1/rate),")
print("  and the domain runs out at k = log2 n.  SO A RATE-1/2^s CODEWORD")
print("  ARRIVES AT CONSTANCY EXACTLY s = log2(1/rate) FRAMES EARLY.")
print("  THE CONVERSE DIRECTION IS GENERIC, NOT UNIVERSAL, and saying so is")
print("  part of the theorem: at k = v - s - 1 the multiple 2^k is below D, so")
print("  constancy requires sigma_n(c)_{2^k} = 0 -- true for special codewords")
print("  (a polynomial with no surviving even part) and false generically.")
print()
print("  VERIFIED IN-MODEL over a real prime, honest codewords built as random")
print("  polynomials of degree exactly D - 1 evaluated on mu_n, folded with the")
print("  plain corpus fold:")
print(f"    {'n':>6} {'v':>3} {'s':>3} {'D = n*rate':>11} {'predicted v-s':>14} "
      f"{'measured arrival':>17} {'melt arrival':>13} {'hit':>5}")


def prim_root(p):
    f, t_, d = set(), p - 1, 2
    while d * d <= t_:
        while t_ % d == 0:
            f.add(d); t_ //= d
        d += 1
    if t_ > 1:
        f.add(t_)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in f):
            return g


def first_constant(vec, p):
    k = 0
    while len(vec) > 1:
        if len(set(vec)) == 1:
            return k
        m = len(vec) // 2
        vec = [(vec[y] + vec[y + m]) % p for y in range(m)]
        k += 1
    return k


rng = random.Random(20260803)
allhit = True
for v in (6, 8, 10, 12):
    n = 2 ** v
    # a prime with p = 1 mod n
    p = n + 1
    while True:
        if p > 2 and all(p % q for q in range(2, int(p ** 0.5) + 1)):
            break
        p += n
    w = pow(prim_root(p), (p - 1) // n, p)
    for s in (1, 2, 3, 4):
        D = n >> s
        coeffs = [rng.randrange(1, p) for _ in range(D)]        # degree D-1
        cw = [sum(coeffs[j] * pow(w, (x * j) % n, p) for j in range(D)) % p
              for x in range(n)]
        melt = [rng.randrange(p) for _ in range(n)]
        got = first_constant(cw, p)
        gm = first_constant(melt, p)
        hit = (got == v - s)
        allhit &= hit
        print(f"    {n:>6} {v:>3} {s:>3} {D:>11} {v - s:>14} {got:>17} "
              f"{gm:>13} {str(hit):>5}")
print(f"  EVERY CELL A HIT: {allhit}")
print("  AND THE MELT ARRIVES ONLY WHEN THE DOMAIN RUNS OUT, at k = v, in")
print("  every row -- the contrast the films draw as a sectored core.")
print()
print("  THE HYPOTHESIS, STATED HONESTLY AS THE BRIEF REQUIRES: PLAIN CORPUS")
print("  FOLD (no FRI challenge, so B7 is an identity); RATE AN EXACT NEGATIVE")
print("  POWER OF TWO (else n*rate is not a 2-power and the multiples-of-2^k")
print("  count does not close); n = 2^v (R157's scope condition, and the same")
print("  reason -- the tower must halve all the way).  Outside those the")
print("  statement is not claimed.")
print()

print("=" * 78)
print("C. THE UNIFICATION -- THREE COORDINATES, ONE NUMBER")
print("=" * 78)
print("  THE COMMON CAUSE IS ONE LINE: THE BAND FRACTION IS FOLD-INVARIANT.")
print("  By B7 the surviving spectrum after k folds is {r : 2^k r < D} =")
print("  {0, ..., D/2^k - 1}, so the band edge is D/2^k while the domain is")
print("  n/2^k -- BOTH HALVE, so the fraction D/n = rate is unchanged at every")
print("  frame.  A fold-invariant fraction is exactly what a METER reads.")
print(f"    {'n':>6} {'s':>3} {'band edges down the tower':>34} "
      f"{'fractions':>12} {'invariant':>10}")
for v in (6, 10):
    n = 2 ** v
    for s in (2, 3):
        D = n >> s
        edges = [D >> k for k in range(v - s + 1)]
        doms = [n >> k for k in range(v - s + 1)]
        fr = {round(e / d, 12) for e, d in zip(edges, doms)}
        print(f"    {n:>6} {s:>3} {str(edges[:6]):>34} {str(fr):>12} "
              f"{len(fr) == 1:>10}")
print()
print("  NOW THE THREE COORDINATES, EACH COMPUTED FROM THE SAME BAND:")
print("  (i) EXTINCT v_2-SHELLS.  Layer j is {r : v_2(r) = j}; its smallest")
print("      element is 2^j; so layer j is entirely outside the band exactly")
print("      when 2^j >= D, i.e. j >= v - s -- which is s layers.  MEASURED:")
for v in (6, 10, 16):
    n = 2 ** v
    for s in (2, 3):
        D = n >> s
        ext = [j for j in range(v) if all(r >= D for r in range(1, n)
                                          if v2(r) == j)]
        print(f"    n=2^{v:<2} s={s}: extinct layers {ext} -> count {len(ext)}"
              f"  (s = {s})")
print("  (ii) DARK MULTIPOLES PER FRAME: the instruments measure s at every")
print("       frame that has s scales to hold it.  READ DESCRIPTIVELY from the")
print("       committed fall metrics:")
rows = [r for r in csv.DictReader(
    l for l in open("experiments/stark_cmb_fall_metrics.csv")
    if not l.startswith("#"))]
for key in (("babybear", "honest", "fri"), ("babybear", "corrupt", "fri")):
    sel = [r for r in rows if (r["field"], r["variant"], r["tower"]) == key]
    if sel:
        dk = [int(r["dark_scales"]) for r in sel]
        bf = {r["band_frac"] for r in sel}
        print(f"    {key[0]}/{key[1]:>8}: dark_scales per frame {dk[:8]}...; "
              f"band_frac values {sorted(bf)[:3]}")
print("  (iii) ARRIVAL TIME: s frames early, item B, measured at 16 cells.")
print()
print("  SO THE THREE ARE ONE NUMBER IN THREE INSTRUMENT COORDINATES --")
print("  v_2-SHELLS, HAAR SCALES, ARRIVAL TIME -- ALL EQUAL log2(1/rate),")
print("  BECAUSE ALL THREE READ THE SAME FOLD-INVARIANT BAND FRACTION.  The")
print("  R140b four-names shape a further time: one object, several")
print("  instrument-side names, and the composition is strict rather than")
print("  analogical because each coordinate is derived above from the same")
print("  band-edge statement.")
print()

print("=" * 78)
print("D. THE DESIGN POINT -- A DESCRIPTIVE OBSERVATION")
print("=" * 78)
print("  THE ARRIVAL FRAME HAS A SECOND DESCRIPTION, AND IT IS THE ONE THE")
print("  PROTOCOL USES.  At frame k = v - s the domain has n/2^{v-s} = 2^s =")
print("  1/rate POINTS.  So 'the honest word becomes constant' and 'the domain")
print("  reaches 1/rate points' are the same frame, by arithmetic:")
for v in (10, 16):
    for s in (2, 3, 4):
        print(f"    n=2^{v:<2} s={s}: arrival frame {v-s}, domain there = "
              f"2^{s} = {2**s} points = 1/rate")
print()
print("  AND THE REFERENCE IMPLEMENTATION STOPS EXACTLY THERE.  From")
print("  rust/README.md, quoted: rate '1/8 (log_blowup = 3)' with 'honest")
print("  message degree < n/8'; and 'final layer | 8 points | terminal constant")
print("  code, sent in clear'; with the folding described as running 'down the")
print("  tower; the final layer (degree < 1, i.e. constant)'.  SO THE")
print("  INSTRUMENT RE-DERIVED THE PROTOCOL'S TERMINAL-LAYER DESIGN POINT: THE")
print("  HONEST WORD IS CONSTANT PRECISELY WHEN FRI STOPS FOLDING, AND THAT IS")
print("  WHY THE TERMINAL LAYER CAN BE SENT IN THE CLEAR -- there is nothing")
print("  left to hide, the layer being one repeated value for an honest")
print("  prover.  DESCRIPTIVE AND DICTIONARY-LEVEL: this is an observation")
print("  ABOUT THE REFERENCE IMPLEMENTATION's parameter choice, NOT a")
print("  soundness claim, NOT a proof about FRI, and NOT a statement about the")
print("  protocol's security -- the rate-only soundness heuristic in the same")
print("  README carries its own honest caveat and is untouched here.")
print()
print("  COUNTING LAW ON THE NEW PHRASINGS: the theorem (B) is a strict")
print("  consequence of B7 plus band-limitation, both banked, so it adds a")
print("  DERIVATION and no new object; the unification (C) is a naming of one")
print("  banked number in three coordinates; the design point (D) is")
print("  descriptive.  NONE supplies a new constraint, bound or computation on")
print("  harith.  ALL ARE LENSES; BIT-GAIN 0.")
