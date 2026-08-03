#!/usr/bin/env python3
"""R155 -- the sigma-odd flux-pi sector against the binding rows.

The COUNTING LAW fence is pre-attached, as briefed: any one-sentence
re-phrasing of harith is a LENS on family B until inequivalence is PROVED, so
the expected outcome is a lens and BIT-GAIN is 0 unless something passes the
law explicitly.

  A. THE FLUX, MADE EXACT (what the Z/2 is, and that it is a character).
  B. THE FLUX CLASSES ARE THE LAYERS -- the round's identity.
  C. R15.3 IN FLUX LANGUAGE: what it becomes, and what it does NOT become.
  D. THE 13 MARKERS: is there a flux ladder?
"""
import json, math, cmath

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
print("A. THE FLUX, MADE EXACT")
print("=" * 78)
print("  THE TWO BANKED INPUTS, CHECKED FIRST:")
b1 = check("R146's sector", "THE SIGMA-ODD SECTOR IS THE FLUX-PI")
b2 = check("R15.3's exponent, in its banked derivation",
           "each ODD r &lt;= q the unit u = r^{-1} gives a DISTINCT prime")
b3 = check("R15.3's home, banked twice",
           "R15.3's forced divisibility sits on the ODD rows")
b4 = check("R142d(iii), the 13 markers",
           "THE 13 DYADIC ROWS ARE ONE MARKER PER ACCESSIBLE LAYER")
b5 = check("R142d(iv), the binding constraint's layer",
           "THE BINDING CONSTRAINT IS THE SURFACE LAYER")
print()
print("  THE FLUX IS THE HOLONOMY OF THE BASE RING'S FLAT mu_2 BUNDLE, and")
print("  R146 fixed it by the identity chi_m(x + n/2) = (-1)^m chi_m(x): as a")
print("  function on the BASE ring Z/(n/2), an odd character is not")
print("  single-valued, it returns with a sign.  SO THE FLUX OF ROW r IS")
print("  PHI(r) := (-1)^r, and the first thing to establish is that this is a")
print("  CHARACTER and not merely a label -- i.e. the flux of a sum is the")
print("  product of the fluxes, which is what makes it a holonomy at all:")
for n in (8, 16, 32):
    bad = sum(1 for r in range(n) for s in range(n)
              if (-1) ** ((r + s) % n if n % 2 == 0 else 0)
              != (-1) ** r * (-1) ** s)
    # careful: (-1)^r is well defined on Z/n only when n is even
    welldef = all(((-1) ** r) == ((-1) ** ((r + n) % (2 * n)))
                  for r in range(n))
    print(f"    n={n:3d}: PHI(r+s) = PHI(r)PHI(s) fails at {bad} of {n*n} "
          f"pairs; PHI well defined on Z/n (n even): {welldef}")
print("  SO PHI IS THE UNIQUE NONTRIVIAL CHARACTER Z/n -> mu_2, i.e. THE")
print("  PULLBACK OF THE mu_2 FLUX ALONG r.  Its kernel is the even rows and")
print("  its nontrivial coset is the odd rows.  ONE Z/2, NO FREE PARAMETER --")
print("  and that last clause is already the answer to one of the round's")
print("  questions, see item C2.")
print()

print("=" * 78)
print("B. THE FLUX CLASSES ARE THE LAYERS -- THE ROUND'S IDENTITY")
print("=" * 78)
print("  THE CONSTRUCTION THAT MAKES THIS NON-TRIVIAL: the flux above is the")
print("  flux of the TOP ring.  But every level of the tower is its own ring,")
print("  with its own half-shift and its own mu_2 flux.  B7 gives the")
print("  translation between levels: sigma_{n/2}(fold c)_r = sigma_n(c)_{2r},")
print("  so a row r AT LEVEL k is the top-level row 2^k r, and conversely a")
print("  top-level row R survives to level k iff 2^k | R, where its label is")
print("  R / 2^k.  ITS FLUX AT LEVEL k IS THEREFORE PHI_k(R) = (-1)^{R/2^k}.")
print("  THE CLAIM TO TEST: the nontrivial flux class AT LEVEL k is EXACTLY")
print("  layer k = {R : v_2(R) = k}.")
print(f"    {'n':>5} {'k':>3} {'|layer k| = n/2^{k+1}':>22} "
      f"{'|nontrivial flux class at level k|':>36} {'sets equal':>11}")
for n in (16, 32, 64):
    v = int(math.log2(n))
    for k in range(v):
        layer = {R for R in range(1, n) if v2(R) == k}
        fluxcls = {R for R in range(1, n) if R % (2 ** k) == 0
                   and (R // 2 ** k) % 2 == 1}
        print(f"    {n:>5} {k:>3} {len(layer):>22} {len(fluxcls):>36} "
              f"{str(layer == fluxcls):>11}")
print("  EQUAL AT EVERY LEVEL OF EVERY TOWER.  SO THE LAYER DECOMPOSITION IS")
print("  THE FLUX DECOMPOSITION: LAYER k IS THE SET OF ROWS CARRYING")
print("  NONTRIVIAL FLUX ON THE LEVEL-k RING, and R142d's frequency shells")
print("  acquire a gauge-theoretic identity rather than an analogy.  This is a")
print("  genuine composition of R146's sector with R142d's layers -- and it is")
print("  also why 'the fold peels exactly one layer per step' reads as 'each")
print("  step discharges exactly one level's flux class'.")
print()

print("=" * 78)
print("C. R15.3 IN FLUX LANGUAGE -- WHAT IT BECOMES, AND WHAT IT DOES NOT")
print("=" * 78)
print("  R15.3's BANKED DERIVATION, quoted: p = 1 mod n splits completely, Gal")
print("  acts simply transitively on the phi(n) primes above p, and 'for each")
print("  ODD r <= q the unit u = r^{-1} gives a DISTINCT prime dividing x_1',")
print("  so v_p(N(x_1)) >= #{odd r <= q} = ceil(q/2).")
print("  IN FLUX LANGUAGE THE COUNT IS EXACTLY THE SIZE OF THE NONTRIVIAL")
print("  FLUX CLASS AMONG THE BAND ROWS -- item B at k = 0, restricted to")
print("  r <= q.  MEASURED, including at the prize:")
print(f"    {'q':>8} {'#odd r <= q':>12} {'ceil(q/2)':>11} "
      f"{'|layer 0 ∩ band|':>17} {'all equal':>10}")
for q in (7, 8, 13, 4096):
    odd = sum(1 for r in range(1, q + 1) if r % 2 == 1)
    lay0 = sum(1 for r in range(1, q + 1) if v2(r) == 0)
    print(f"    {q:>8} {odd:>12} {-(-q // 2):>11} {lay0:>17} "
          f"{str(odd == -(-q // 2) == lay0):>10}")
print("  SO THE FLUX RESTATEMENT OF R15.3 IS EXACT AND IT IS ONE SENTENCE:")
print("  THE p-ADIC MULTIPLICITY IS THE NUMBER OF BAND ROWS CARRYING")
print("  NONTRIVIAL FLUX ON THE TOP RING -- 2048 of them at the prize.")
print()
print("  C2. AND NOW THE QUESTION THE ROUND WAS ASKED: IS THAT A FLUX-")
print("      QUANTIZATION STATEMENT?  NO, AND THE REASON IS STRUCTURAL RATHER")
print("      THAN A MATTER OF DEGREE.  Flux quantization says a continuous")
print("      holonomy parameter is confined to a discrete set -- it has")
print("      content precisely because there was a continuum to confine.  HERE")
print("      THE FLUX GROUP IS mu_2, WITH NO FREE PARAMETER AT ALL (item A),")
print("      so 'the flux is quantized' is CONTENT-FREE: there is nothing that")
print("      could have been unquantized.  R15.3's statement is a MULTIPLICITY")
print("      -- a COUNT of rows in a class -- and a count is not a")
print("      quantization condition.  SO THE TEMPTING POST-R146 CONFLATION")
print("      'THE BINDING CONSTRAINT IS FLUX QUANTIZATION FOR THE CRYSTAL' IS")
print("      KILLED, and what survives is the strictly weaker and true")
print("      sentence above.")
print("      SAME SHAPE AS THE CORPUS'S OTHER CAUGHT PUNS: R81's chi, R120's")
print("      category error, R135's antipodal word-match, R146's own Wilson")
print("      loop.  A NUMBER TRANSPORTS; THE THEOREM DOES NOT.")
print()
print("  C3. THE COUNTING LAW, APPLIED EXPLICITLY AS THE BRIEF REQUIRES.  The")
print("      surviving sentence re-describes ceil(q/2) -- a banked quantity --")
print("      in new vocabulary, and supplies NO new constraint, NO new bound")
print("      and NO new computation on harith.  IT IS THEREFORE A LENS ON")
print("      FAMILY B, and its BIT-GAIN is 0.  Nothing in this round was")
print("      offered to the law as new.")
print()

print("=" * 78)
print("D. THE 13 MARKERS -- IS THERE A FLUX LADDER?  YES, AND IT IS EXACT")
print("=" * 78)
print("  THE NAIVE READING FAILS FIRST, AND SAYING SO IS THE POINT: measured")
print("  against the TOP ring's flux, the 13 dyadic markers r = 2^l are ODD")
print("  only at l = 0, so 12 of the 13 carry trivial flux and there is no")
print("  ladder to see.  MEASURED:")
for q in (4096,):
    marks = [2 ** l for l in range(int(math.log2(q)) + 1)]
    print(f"    q={q}: markers {marks[:5]} ... ({len(marks)} of them); "
          f"top-ring flux -1 at {sum(1 for r in marks if r % 2 == 1)} of them")
print()
print("  BUT THE LEVEL-RELATIVE READING IS THE RIGHT ONE, AND IT IS A CLEAN")
print("  LADDER: by item B, marker R = 2^l lies in LAYER l, hence carries")
print("  NONTRIVIAL FLUX EXACTLY ON THE LEVEL-l RING -- and on no other level,")
print("  since it does not survive past level l and is even-labelled before")
print("  it.  CHECKED, marker by marker:")
for n in (16, 32, 64):
    v = int(math.log2(n))
    rows = []
    for l in range(v):
        R = 2 ** l
        lv = [k for k in range(v) if R % (2 ** k) == 0
              and (R // 2 ** k) % 2 == 1]
        rows.append((R, l, lv))
    ok = all(lv == [l] for (_, l, lv) in rows)
    print(f"    n={n:3d}: (marker, its layer, levels where its flux is -1) = "
          f"{rows}; ONE LEVEL EACH: {ok}")
print("  SO THERE IS A FLUX LADDER AND IT IS EXACTLY R142d(iii)'s MARKER")
print("  LADDER: ONE FLUX DATUM PER LAYER, THIRTEEN OF THEM AT THE PRIZE")
print("  (q = 4096, l = 0..12).  The dyadic markers are the flux ladder's")
print("  rungs, and 'the stack is rigid iff its thirteen markers are' reads")
print("  as 'iff its thirteen per-level fluxes are'.")
print()
print("  D2. AND THE LADDER IS NOT WHERE THE BINDING CONSTRAINT LIVES, WHICH")
print("      IS THE HONEST LIMIT OF THE WHOLE LENS.  R15.3's class is the")
print("      LEVEL-0 nontrivial flux class and it has ceil(q/2) = 2048 members")
print("      at the prize; the marker ladder has 13 rungs spread one per")
print("      level, of which exactly ONE (r = 1) lies in R15.3's class.")
print("      MEASURED:")
for q in (4096,):
    marks = [2 ** l for l in range(int(math.log2(q)) + 1)]
    inside = [r for r in marks if v2(r) == 0]
    print(f"    q={q}: |level-0 flux class ∩ band| = {-(-q//2)}, markers = "
          f"{len(marks)}, markers inside that class = {inside}")
print("      SO THE TWO OBJECTS ARE NOT THE SAME AND MUST NOT BE MERGED: the")
print("      binding constraint is a LARGE class at ONE level; the marker")
print("      ladder is a SINGLE datum at EVERY level.  The flux language")
print("      relates them -- both are flux classes -- and relates them")
print("      QUANTITATIVELY (2048 versus 13, meeting in one row), which is")
print("      exactly the shape of R140's obstruction seen once more: the")
print("      binding information is half the spectrum in the first layer,")
print("      while the marker ladder is one bit per layer all the way down.")
