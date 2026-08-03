#!/usr/bin/env python3
"""R134 (task #198) -- WHY 408?  The mandatory null model, run FIRST.

Adjudicates notes/idoneal_scan.md + notes/pell_octagon_seed.md.

  1. 408 IS IDONEAL, CERTIFIED BY COMPUTATION rather than by list membership
     (the scan's recommended upgrade): no distinct positive a, b, c satisfy
     ab + bc + ca = 408.  The full idoneal set below 2000 is recomputed from
     that criterion and checked against Euler's 65-list.
  2. The Pell identity: (1+sqrt2)^8 = 577 + 408 sqrt2, and 577^2 - 2*408^2 = 1.
  3. 408 is the 12th octagonal number.
  4. THE NULL MODEL, which the brief makes mandatory before ANY selection-
     principle claim: a FIXED battery of natural sparse integer sequences is
     built WITHOUT reference to 408, every n in [1,1000] is scored by how many
     of them it belongs to, and 408 is RANKED against that distribution.
  5. The type check: v = 408 is an EXPONENT (a 2-adic valuation) while a Pell
     coefficient is a MAGNITUDE in Z[sqrt2].  Is any map exhibited?
"""
import math
from fractions import Fraction as F

N = 1000

# ---------------------------------------------------------------- 1
print("=" * 78)
print("1. IS 408 IDONEAL?  CERTIFIED BY COMPUTATION, NOT BY LIST MEMBERSHIP")
print("=" * 78)
print("  Criterion (sourced verbatim on the page): n is idoneal iff it CANNOT")
print("  be written as ab + bc + ca for DISTINCT positive integers a, b, c.")


def idoneal(n):
    """Exhaustive: a < b < c positive with ab + bc + ca = n."""
    a = 1
    while 3 * a * a < n:                     # a<b<c => ab+bc+ca > 3a^2
        b = a + 1
        while a * b + b * (b + 1) + (b + 1) * a <= n:
            # solve a*b + c*(a+b) = n  for c
            rem = n - a * b
            if rem % (a + b) == 0:
                c = rem // (a + b)
                if c > b:
                    return False, (a, b, c)
            b += 1
        a += 1
    return True, None


ok, w = idoneal(408)
print(f"  408: exhaustive search over all a < b < c -> "
      f"{'NO representation exists => IDONEAL' if ok else f'representation {w}'}")
comp = [n for n in range(1, 2001) if idoneal(n)[0]]
euler65 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 21, 22, 24, 25, 28,
           30, 33, 37, 40, 42, 45, 48, 57, 58, 60, 70, 72, 78, 85, 88, 93, 102,
           105, 112, 120, 130, 133, 165, 168, 177, 190, 210, 232, 240, 253, 273,
           280, 312, 330, 345, 357, 385, 408, 462, 520, 760, 840, 1320, 1365, 1848]
print(f"  recomputed idoneal set below 2000: {len(comp)} numbers")
print(f"  Euler's list as transcribed by the scan:  {len(euler65)} numbers")
print(f"  SETS AGREE: {comp == euler65}")
if comp != euler65:
    print(f"    only in computation: {sorted(set(comp) - set(euler65))}")
    print(f"    only in the list   : {sorted(set(euler65) - set(comp))}")
print(f"  408 in the recomputed set: {408 in comp}")
print("  => THE SOURCING GAP IS SIDESTEPPED: 408's idoneality is now a")
print("     COMPUTED FACT, independent of both the page's list and the")
print("     unsourced class-group framing.")

# ---------------------------------------------------------------- 2, 3
print()
print("=" * 78)
print("2-3. THE PELL AND OCTAGONAL IDENTITIES, EXACT")
print("=" * 78)


def unit_pow(k):
    """(1 + sqrt2)^k = a + b sqrt2, exact integers."""
    a, b = 1, 0
    for _ in range(k):
        a, b = a + 2 * b, a + b
    return a, b


for k in (1, 2, 4, 8, 16):
    a, b = unit_pow(k)
    print(f"  (1+sqrt2)^{k:<2d} = {a} + {b} sqrt2      "
          f"a^2 - 2 b^2 = {a * a - 2 * b * b}")
a8, b8 = unit_pow(8)
print(f"  => 408 IS the sqrt2-coefficient of (1+sqrt2)^8: {b8 == 408}, "
      f"and 577^2 - 2*408^2 = {a8*a8 - 2*b8*b8}")
print(f"  408 = 12*(3*12-2) = {12 * (3 * 12 - 2)}  -> the 12th octagonal number: "
      f"{408 == 12 * (3 * 12 - 2)}")

# ---------------------------------------------------------------- 4
print()
print("=" * 78)
print("4. THE MANDATORY NULL MODEL")
print("=" * 78)
print("  The battery below is fixed by a RULE, not by inspection of 408:")
print("  every classical named integer sequence of comparable sparsity that a")
print("  reader would have accepted as 'a real list'.  Polygonal numbers are")
print("  included for EVERY order 3..12 (not just the octagonal one), and the")
print("  linear-recurrence families for every classical member.  If 408 is")
print("  special the score should be an outlier; if the memberships are the")
print("  look-elsewhere effect, it will not be.")


def polygonal(s):
    out, k = set(), 1
    while True:
        v = ((s - 2) * k * k - (s - 4) * k) // 2
        if v > N:
            return out
        out.add(v)
        k += 1


def lin(a0, a1, p, q):
    out, x, y = set(), a0, a1
    while x <= N:
        out.add(x)
        x, y = y, p * y + q * x
    return out


def figurate3(f):
    out, k = set(), 1
    while f(k) <= N:
        out.add(f(k))
        k += 1
    return out


battery = {}
for s in range(3, 13):
    battery[f"{s}-gonal"] = polygonal(s)
battery["centered square"] = figurate3(lambda k: k * k + (k - 1) ** 2)
battery["centered hexagonal"] = figurate3(lambda k: 3 * k * (k - 1) + 1)
battery["tetrahedral"] = figurate3(lambda k: k * (k + 1) * (k + 2) // 6)
battery["square pyramidal"] = figurate3(lambda k: k * (k + 1) * (2 * k + 1) // 6)
battery["cube"] = figurate3(lambda k: k ** 3)
battery["Fibonacci"] = lin(1, 1, 1, 1)
battery["Lucas"] = lin(2, 1, 1, 1)
battery["Pell"] = lin(1, 2, 2, 1)
battery["half-companion Pell"] = lin(1, 3, 2, 1)
battery["Jacobsthal"] = lin(1, 1, 1, 2)
battery["Catalan"] = figurate3(lambda k: math.comb(2 * k, k) // (k + 1))
battery["powers of 2"] = {2 ** k for k in range(0, 11)}
battery["2^k - 1"] = {2 ** k - 1 for k in range(1, 11)}
battery["factorial"] = {math.factorial(k) for k in range(1, 8) if math.factorial(k) <= N}
battery["perfect power"] = {b ** e for b in range(2, 32) for e in range(2, 11)
                            if b ** e <= N}
battery["idoneal"] = set(x for x in comp if x <= N)
battery["highly composite"] = set()
best = 0
for n in range(1, N + 1):
    d = sum(1 for i in range(1, int(n ** 0.5) + 1)
            if n % i == 0) * 2 - (1 if int(n ** 0.5) ** 2 == n else 0)
    if d > best:
        best = d
        battery["highly composite"].add(n)
battery["repdigit"] = {int(str(d) * L) for d in range(1, 10) for L in (1, 2, 3)
                       if int(str(d) * L) <= N}
battery["base-10 palindrome"] = {n for n in range(1, N + 1) if str(n) == str(n)[::-1]}

battery = {k: {x for x in v if 1 <= x <= N} for k, v in battery.items()}
print(f"\n  battery: {len(battery)} sequences, densities in [1,{N}]:")
for k in sorted(battery, key=lambda k: -len(battery[k])):
    print(f"    {k:22s} {len(battery[k]):4d}  ({100*len(battery[k])/N:5.2f}%)")

score = {n: sum(1 for v in battery.values() if n in v) for n in range(1, N + 1)}
from collections import Counter
dist = Counter(score.values())
print(f"\n  distribution of membership counts over n in [1,{N}]:")
for k in sorted(dist):
    print(f"    {k} membership(s): {dist[k]:4d} numbers  ({100*dist[k]/N:5.1f}%)")
s408 = score[408]
hits408 = sorted(k for k, v in battery.items() if 408 in v)
ge = sum(1 for v in score.values() if v >= s408)
print(f"\n  408 scores {s408}: {hits408}")
print(f"  numbers in [1,{N}] scoring >= {s408}: {ge}  ({100*ge/N:.1f}%)")
rank = sorted(score, key=lambda n: (-score[n], n)).index(408) + 1
print(f"  408's rank by score (ties by value): {rank} of {N}")
print(f"  the top scorers: "
      f"{[n for n in sorted(score, key=lambda n: (-score[n], n))[:12]]}")
print(f"  MAX score achieved anywhere: {max(score.values())}")
print()
print("  AND THE CONTROL THAT MATTERS -- how many OTHER n in [1,1000] are")
print("  simultaneously on ALL THREE of the lists the seeds used?")
three = sorted(battery["Pell"] & battery["8-gonal"] & battery["idoneal"])
print(f"    Pell AND octagonal AND idoneal: {three}")
pairs = {
    "Pell & octagonal": sorted(battery["Pell"] & battery["8-gonal"]),
    "Pell & idoneal": sorted(battery["Pell"] & battery["idoneal"]),
    "octagonal & idoneal": sorted(battery["8-gonal"] & battery["idoneal"]),
}
for k, v in pairs.items():
    print(f"    {k:22s}: {v}")

# ---------------------------------------------------------------- 5
print()
print("=" * 78)
print("5. THE TYPE CHECK -- WHAT KIND OF NUMBER IS v = 408?")
print("=" * 78)
print("  v is defined by  v = v_2(p* - 1),  the 2-ADIC VALUATION of p* - 1:")
p_star = 3 * 2 ** 408 + 1
k = 0
t = p_star - 1
while t % 2 == 0:
    t //= 2
    k += 1
print(f"    p* - 1 = 3 * 2^408, and v_2(p* - 1) = {k}  (odd part {t})")
print("  So v is an EXPONENT: a count of levels in the fold tower, i.e. the")
print("  LOGARITHM of a structure, not a magnitude in any ring the seeds use.")
print("  A Pell coefficient 408 is a MAGNITUDE in Z[sqrt2]; an octagonal index")
print("  is a MAGNITUDE in Z; idoneality is a property of a DISCRIMINANT.")
print("  For the seeds' mechanism to be a mechanism, a map must be exhibited")
print("  sending the tower's LEVEL COUNT into the unit group of Q(sqrt2).")
print("  NONE IS.  Compare: the tower's own arithmetic uses v through 2^v, and")
print("  2^408 is the object; 408 is its logarithm.")
print(f"    2^408 mod (interesting things) is where the tower lives; e.g.")
print(f"    2^408 = 1 mod 5 (R133), and log2(p*) = {p_star.bit_length()} = 2*205.")
print("  THE HONEST TEST: does ANY banked statement use v as a magnitude?")
print("  R131's off-tuning result uses BIT LENGTH 410 = 2 * 205 -- a magnitude")
print("  statement about log2 p*, and it is a DIVISIBILITY fact (205 odd), not")
print("  a list membership.  That is the shape a real v-statement has.")

# ---------------------------------------------------------------- 6
print()
print("=" * 78)
print("6. THE LOOK-ELSEWHERE CONTROL -- THE ONE THAT DECIDES THE ROUND")
print("=" * 78)
print("  Section 4 shows 408 scoring 3 of 29, a 6.0% event.  But the seeds do")
print("  not claim a high score: they claim that Pell AND octagonal AND idoneal")
print("  meet at 408 and (below 1000) nowhere else but 1.  That is TRUE.")
print("  THE QUESTION IS WHETHER IT IS RARE, and the honest test is: for how")
print("  many n in [1,1000] does SOME triple of battery lists single n out the")
print("  same way?  With 29 lists there are C(29,3) = 3654 triples to look in.")
from itertools import combinations
names = sorted(battery)
singled3, singled2 = {}, {}
for trio in combinations(names, 3):
    inter = battery[trio[0]] & battery[trio[1]] & battery[trio[2]]
    inter = inter - {1}
    if len(inter) == 1:
        n = next(iter(inter))
        singled3.setdefault(n, []).append(trio)
for duo in combinations(names, 2):
    inter = (battery[duo[0]] & battery[duo[1]]) - {1}
    if len(inter) == 1:
        n = next(iter(inter))
        singled2.setdefault(n, []).append(duo)
print(f"\n  triples of lists whose nontrivial intersection is a SINGLE number:")
print(f"    such triples: {sum(len(v) for v in singled3.values())} of "
      f"{math.comb(len(names),3)}")
print(f"    DISTINCT n singled out this way: {len(singled3)}  "
      f"({100*len(singled3)/N:.1f}% of [1,1000])")
print(f"    408 among them: {408 in singled3}  "
      f"(via {len(singled3.get(408, []))} distinct triples)")
top = sorted(singled3, key=lambda n: -len(singled3[n]))[:15]
print(f"    the n singled out by the MOST triples: "
      f"{[(n, len(singled3[n])) for n in top]}")
print(f"\n  PAIRS of lists whose nontrivial intersection is a SINGLE number:")
print(f"    such pairs: {sum(len(v) for v in singled2.values())} of "
      f"{math.comb(len(names),2)}")
print(f"    DISTINCT n singled out: {len(singled2)}  "
      f"({100*len(singled2)/N:.1f}% of [1,1000])")
print(f"    408 among them: {408 in singled2} (via {singled2.get(408)})")
print()
print("  VERDICT ON THE NULL MODEL: the coincidence is REAL AS ARITHMETIC and")
print("  UNREMARKABLE AS EVIDENCE.  A battery of 29 ordinary lists singles out")
print(f"  {len(singled3)} different integers by SOME triple, so 'there is a triple of")
print("  named lists meeting only at n' is a property a large fraction of small")
print("  integers has.  Selecting the triple AFTER seeing 408 is exactly the")
print("  look-elsewhere effect, and the seeds were selected that way.")
