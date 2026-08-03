"""R166 -- the low-ell count from the universe's rate, and "gauge bosons are
massless".

Adjudicates notes/lowell_rate_massless_gauge.md ("For R166" is the spec).

  (a) THE BACKWARD METER.  R158 fixes s = log2(1/rate) exactly, so a
      PREDICTION of s needs a banked universe RATE.  Mechanically scanned for
      one -- ledger and ROUTES, no truncation -- and there is none.  Hence
      the meter runs BACKWARD: an observed count MEASURES the rate.  And the
      backward reading is weaker than the brief states: without the 2-power
      hypothesis it returns an INTERVAL, not a value.
  (b) THE TWO DISCRIMINATING SIGNATURES, measured: SHARPNESS (a step, hard
      zero, no roll-off) and INTEGER-s QUANTIZATION.
  (c) DESCRIPTIONS DON'T WEIGH -- verified as a computation at two cells, and
      CORRECTED: the naming holds for R102's redundancy (relabelling) and
      FAILS for R156's hypothetical link gauge, under which Q is banked
      gauge-VARIANT.  The claim must name its gauge.

Dictionary throughout.  No observational-data claims.  A0 untouched.
Counting law.  Nothing feeds BIT-GAIN.
"""

import json
import os
import re
from itertools import combinations

ROUTES = open("Proxigap/Domain/ROUTES.md").read()
LEDGER = json.load(open("corpus/ledger.json"))["claims"]
BLOB = ROUTES + "\n".join(
    (k.replace(".", " ") + " " + c.get("statement", "") + " "
     + str(c.get("note", "")) + " " + str(c.get("fence", "")))
    for k, c in LEDGER.items())

ALL_OK = True


def check(label, phrase):
    global ALL_OK
    hit = phrase.lower() in BLOB.lower()
    ALL_OK = ALL_OK and hit
    print(f"    [{'PRESENT' if hit else 'ABSENT ':>7}] {label}: \"{phrase}\"")
    return hit


def rule(title):
    print()
    print("=" * 78)
    print(title)
    print("=" * 78)


def wrap(text, indent="  "):
    import textwrap
    for para in text.strip("\n").split("\n\n"):
        for line in textwrap.wrap(" ".join(para.split()), 74):
            print(indent + line)
        print()


# ========================================================= A. BACKWARD METER

rule("A. THE BACKWARD METER -- NO BANKED UNIVERSE RATE EXISTS")

check("R158's meter, as banked",
      "CODEWORD ARRIVES s = log2(1/rate) FRAMES EARLY")
check("R131's free-data collapse", "free data drops from")
check("R53's cosmological instance", "3*2^408 + 1" if "3*2^408 + 1" in BLOB
      else "v_2(p-1) = 408")
check("R54's no-load-bearing-row verdict", "THE TABLE HAS NO LOAD-BEARING")
check("R165a's class", "SUBSTRATE SIGNATURES AWAITING")

wrap("""
A1. THE ABSENCE IS ESTABLISHED BY A FULL MECHANICAL SCAN, NOT BY MEMORY --
R162's hygiene lesson applied: an absence claim must come from an
exhaustive search with no truncation anywhere.  Scanning EVERY claim in the
ledger and EVERY line of ROUTES for a row that assigns a RATE, a BAND EDGE
D, or a syndrome count q to the COSMOLOGICAL instance:
""")

cos_terms = ("408", "p*", "cosmolog", "universe prime")
rate_terms = ("rate", "band edge", "blowup", "log_blowup")
hits = []
for k, c in LEDGER.items():
    body = (k + " " + c.get("statement", "") + " " + str(c.get("note", ""))
            + " " + str(c.get("fence", ""))).lower()
    if any(t in body for t in cos_terms) and any(t in body for t in rate_terms):
        hits.append(k)
print(f"    ledger claims mentioning a cosmological term AND a rate term: "
      f"{len(hits)} of {len(LEDGER)}")
for k in hits:
    print(f"      - {k}")

lines = ROUTES.split("\n")
rl = [i for i, L in enumerate(lines)
      if any(t in L.lower() for t in cos_terms)
      and any(t in L.lower() for t in rate_terms)]
print(f"    ROUTES lines mentioning both: {len(rl)} of {len(lines)} "
      f"(scanned in full, no head, no truncation)")
for i in rl[:8]:
    print(f"      L{i+1}: {lines[i].strip()[:88]}")

print()
print("  A2. WHAT THE TWO INSTANCES ACTUALLY FIX, SIDE BY SIDE:")
print()
print("        instance      n            t         q       D        rate      s")
n_prize, t_prize, q_prize, D_prize = 1 << 20, 520192, 4096, 8192
import math
s_prize = int(round(math.log2(n_prize / D_prize)))
print(f"        prize         2^20         {t_prize}    {q_prize}    {D_prize}     "
      f"2^-{s_prize}      {s_prize}")
print(f"        universe      (v = 408)    --        --      --       --        --")
print()
print("      THE PRIZE INSTANCE HAS A RATE -- D/n = 2^13/2^20 = 2^-7, so s = 7.")
print("      THE COSMOLOGICAL INSTANCE HAS NONE: R53 fixes p* = 3*2^408 + 1 and")
print("      v = 408 with a Proth certificate and NOTHING ELSE; R131 collapses")
print("      its free data to v ALONE; and R54's priced table -- scanned above,")
print("      row by row -- carries no rate row to inherit.")
print()
check("R132's banked not-posable verdict",
      "NOT.POSABLE.AT.THE.COSMOLOGICAL.INSTANCE".replace(".", " "))
check("reasoner #6's handoff, quoted", "There is no banked `(n,t)` for the cosmological")
wrap("""
    AND THE ABSENCE IS NOT THIS ROUND'S DISCOVERY -- IT IS BANKED, WHICH IS
    STRONGER THAN A SCAN.  Reasoner #6's handoff note states it verbatim:
    "There is no banked `(n,t)` for the cosmological instance, and there
    cannot be one from `F` alone" -- because F determines p* and nothing
    else, admissibility requires only n | 3*2^408, so n may be ANY 2-power
    up to 2^408, and t is unconstrained beyond 2t <= n.  R132 then banked
    the corresponding verdict as NOT POSABLE at the cosmological instance.
    WITHOUT (n,t) THERE IS NO D, WITHOUT D THERE IS NO RATE, AND WITHOUT A
    RATE THERE IS NOTHING FOR THE METER TO PREDICT FROM.  The scan above
    CONFIRMS a banked negative rather than establishing a new one.
""", indent="    ")

wrap("""
    A2b. AND A DISAMBIGUATION THE ITEM CANNOT PROCEED WITHOUT, BECAUSE THE
    CORPUS USES THE WORD "RATE" FOR THREE DIFFERENT NUMBERS AND ONLY ONE OF
    THEM IS THE METER'S VARIABLE.  (i) THE CODE RATE D/n -- R158's meter
    input, 2^-7 at the prize.  (ii) THE WEIGHT RATE t/n -- the handoff's
    "the rate 1/2 that fixes t = n/2 - q", verified: n/2 - q = 524288 - 4096
    = 520192 = t EXACTLY.  (iii) THE REFERENCE IMPLEMENTATION'S DEFAULT 1/8,
    a software parameter (R158's design point).  THESE ARE THREE DIFFERENT
    NUMBERS -- 2^-7, ~1/2 and 2^-3 -- AND READING A LOW-ell COUNT THROUGH THE
    WRONG ONE WOULD BE A ROUTING ERROR, NOT A SMALL ONE.  The backward meter
    reads (i) and only (i).
""", indent="    ")
assert (1 << 20) // 2 - 4096 == 520192

wrap("""
A3. SO THE METER RUNS BACKWARD, AND THAT IS THE ITEM'S HONEST DIRECTION.
There is nothing to predict s FROM.  What R158's theorem gives instead is a
MEASUREMENT: AN OBSERVED SUPPRESSION COUNT s WOULD MEASURE THE UNIVERSE'S
RATE, not be predicted by it.  The arithmetic of the inversion, stated as
arithmetic and nothing else: s = 2 reads rate 1/4, s = 3 reads rate 1/8.
THAT IS AN ILLUSTRATION OF THE METER'S ARITHMETIC AND NOT A DATA CLAIM -- no
assertion is made here that the large-angle deficit is real, that it has any
particular significance, or that any count has been observed.  AND THE
COINCIDENCE IS TO BE DISTRUSTED, SAID OUT LOUD: the instruments' default
rate is 1/8 because that is the reference implementation's parameter choice
(R158's design point), so an s = 3 reading agreeing with it would be an
agreement with a SOFTWARE DEFAULT and evidence of nothing.  Note also that
the PRIZE instance's own rate is 2^-7, not 1/8 -- the corpus does not even
have one rate.
""")

print("  A4. AND THE BACKWARD READING IS WEAKER THAN THE BRIEF STATES.  R158's")
print("      theorem carries the hypothesis that the rate is an EXACT NEGATIVE")
print("      2-POWER.  Drop it and the extinct-shell count still exists but no")
print("      longer determines the rate.  COUNTED for non-2-power band edges:")
print()
print("        n      D      extinct shells   s_obs   log2(n/D)   rate interval")
for (v, D) in ((10, 1024 >> 3), (10, 100), (10, 200), (10, 300),
               (12, 4096 >> 4), (12, 700), (12, 1500)):
    n = 1 << v
    extinct = [j for j in range(v) if (1 << j) >= D]
    s_obs = len(extinct)
    lo, hi = 2.0 ** (-(s_obs + 1)), 2.0 ** (-s_obs)
    exact = (D & (D - 1)) == 0
    print(f"        2^{v:<4d} {D:<6d} {s_obs:<16d} {s_obs:<7d} "
          f"{math.log2(n/D):<11.4f} ({lo:.5f}, {hi:.5f}]"
          f"{'   <- exact 2-power' if exact else ''}")
    assert lo < D / n <= hi

wrap("""
SO THE COUNT ALWAYS RETURNS AN INTEGER AND THEREFORE PINS THE RATE ONLY TO A
DYADIC INTERVAL (2^{-(s+1)}, 2^{-s}] -- IT RETURNS THE EXACT VALUE 2^{-s}
ONLY WHEN THE 2-POWER HYPOTHESIS IS IMPOSED.  That hypothesis is a design
condition of the protocol, not something an observation could supply, so the
backward meter's honest output is AN INTERVAL PLUS A HYPOTHESIS, and the
sentence "an observed count measures the rate as 2^{-s}" must carry the
hypothesis with it.  THE BRIEF'S INVERSION SURVIVES; ITS PRECISION DOES NOT.
""")

# ============================================================= B. SIGNATURES

rule("B. THE TWO DISCRIMINATING SIGNATURES, MEASURED")


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def admissible_prime(n, start=2):
    k = start
    while True:
        p = k * n + 1
        if is_prime(p):
            return p
        k += 1


def spectrum(coeffs, n, p, z):
    """sigma_r = sum_x c_x z^{rx} for r = 0..n-1, over F_p."""
    return [sum(coeffs[x] * pow(z, (r * x) % n, p) for x in range(n)) % p
            for r in range(n)]


print("  B1. SHARPNESS.  Honest codewords = random polynomials of degree < D,")
print("      evaluated on mu_n over an admissible prime.  Per FREQUENCY SHELL")
print("      j = {r : v_2(r) = j}, the count of NONZERO spectral entries:")
print()
import random
random.seed(1665)
for v, s in ((6, 2), (6, 3), (8, 3)):
    n = 1 << v
    D = n >> s
    p = admissible_prime(n, 2)
    g = 2
    while pow(g, (p - 1) // 2, p) == 1 or pow(g, (p - 1) // n, p) == 1:
        g += 1
    z = pow(g, (p - 1) // n, p)
    # honest word: coefficients of a degree-<D polynomial, evaluated on mu_n;
    # its DFT is supported exactly on r < D
    coef = [random.randrange(1, p) for _ in range(D)] + [0] * (n - D)
    vals = [sum(coef[d] * pow(z, (d * x) % n, p) for d in range(n)) % p
            for x in range(n)]
    # inverse transform recovers the spectrum (support = the band)
    zi = pow(z, -1, p)
    ninv = pow(n % p, -1, p)
    spec = [(ninv * sum(vals[x] * pow(zi, (r * x) % n, p)
                        for x in range(n))) % p for r in range(n)]
    print(f"      n = 2^{v}, rate = 1/2^{s} (D = {D}), p = {p}")
    print(f"        shell j :  ", end="")
    for j in range(v):
        print(f"{j:>6d}", end="")
    print()
    print(f"        nonzero :  ", end="")
    counts = []
    for j in range(v):
        shell = [r for r in range(n) if r and (r & -r).bit_length() - 1 == j]
        c = sum(1 for r in shell if spec[r] != 0)
        counts.append((j, c, len(shell)))
        print(f"{c:>6d}", end="")
    print()
    print(f"        of      :  ", end="")
    for j, c, tot in counts:
        print(f"{tot:>6d}", end="")
    print()
    extinct = [j for j, c, tot in counts if c == 0]
    assert extinct == list(range(v - s, v)), (extinct, v, s)
    print(f"        -> extinct shells {extinct} = the top {s}, EXACTLY, and every")
    print(f"           lower shell is nonzero.  A STEP, NOT A RAMP.")
    print()

wrap("""
THE ZEROS ARE EXACT AND THE TRANSITION IS ONE SHELL WIDE: shells v-s..v-1
carry IDENTICALLY ZERO (not "small"), shell v-s-1 carries nonzero entries,
and there is no monotone decay approaching the edge -- the lower shells'
occupancy does not taper.  THAT IS THE SHARPNESS SIGNATURE, and it is what
would discriminate the crystal reading from an account producing gradual
suppression: A GRADUAL ROLL-OFF WOULD BREAK THE READING, because the
substrate's zeros are algebraic (the shell lies outside the band) and
algebraic zeros do not taper.
""")

print("  B2. INTEGER-s QUANTIZATION, WHICH IS THE SECOND SIGNATURE AND WAS")
print("      ALREADY HALF-MEASURED IN A4.  The count is a CARDINALITY, so it")
print("      is an integer by construction; and R158's theorem needs the rate")
print("      to be an exact negative 2-power for the count to READ it.  So a")
print("      crystal-universe reading cannot place the deficit depth BETWEEN")
print("      integer mode counts: the depth is quantized because the shells")
print("      are, and the shells are because n = 2^v.")

wrap("""
B3. BOTH SIGNATURES JOIN R165a's CLASS -- SUBSTRATE SIGNATURES AWAITING
RENDERING MAPS -- AND NEITHER IS STAKED.  They satisfy the membership test:
each is EXACT and banked on the substrate, each is PREDICTION-SHAPED (a
roll-off or a fractional depth would break the reading), and each has NO
IDENTIFIED OBSERVABLE because the tree/Haar-to-spherical-harmonic map is
still missing.  Their value is that they are SHAPE signatures rather than
VALUE signatures: they would survive the mapping without needing a rate,
which is exactly what item A shows the corpus does not have.  AND THE
INVERSION SENTENCE IS THE CLASS'S FIRST BACKWARD-RUNNING MEMBER: a member
whose confrontation, once mapped, would MEASURE a substrate parameter rather
than test a substrate value.
""")

# ================================================ C. DESCRIPTIONS DON'T WEIGH

rule("C. 'GAUGE BOSONS ARE MASSLESS' -- AND THE NAMING MUST NAME ITS GAUGE")

check("R102's redundancy pillar, as R146 restated it", "generator-artifact")
check("R146's one-sentence verdict", "GAUGE REDUNDANCY AND GAUGE HOLONOMY BUT NO GAUGE DYNAMICS")
check("R156's no-plaquette result", "NO FACE FOR A FIELD STRENGTH")
check("R156's stronger consequence", "the gauge-invariant content is A SINGLE POINT")
check("R156's gauge-variance of Q", "Q is gauge-VARIANT under that action")
check("R50.6's photon kill", "R50.6 killed both photon candidates")
check("R153's corrected naming", "THE HONEST NAME IS DEGENERACY, NOT GOLDSTONE")
check("R156's double death", "NO GOLDSTONES TO EAT")
check("R160's structural gravity", "THE SEMIGROUP DEFICIT IS THE GEOMETRY OF THE FALL")

print()
print("  C1. THE TRIVIALITY, VERIFIED AS A COMPUTATION RATHER THAN ASSERTED.")
print("      R102's redundancy is a RELABELLING of the domain: x -> u*x + a")
print("      with u a unit of Z/n.  Since n is a 2-power every unit is ODD, so")
print("      u*(n/2) = n/2 and THE ANTIPODAL MATCHING IS PRESERVED SETWISE.")
print("      Hence Q = (n/2)*#broken cannot move.  CHECKED EXHAUSTIVELY over")
print("      every configuration and every relabelling:")
print()


def broken_count(cfg, n):
    m = n // 2
    S = set(cfg)
    return sum(1 for y in range(m) if (y in S) != ((y + m) in S))


print("        (n,t)     #configs  #relabellings  Q fixed  B fixed  t fixed  "
      "shells fixed   [n=12 is a SCOPE PROBE, not admissible]")
for n, t in ((8, 4), (8, 3), (12, 6), (16, 6)):
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    cfgs = list(combinations(range(n), t))
    okQ = okB = okT = okS = True
    for cfg in cfgs:
        b0 = broken_count(cfg, n)
        q0 = (n // 2) * b0
        for u in units:
            for a in range(n):
                img = tuple(sorted((u * x + a) % n for x in cfg))
                if broken_count(img, n) != b0:
                    okB = False
                if (n // 2) * broken_count(img, n) != q0:
                    okQ = False
                if len(img) != t:
                    okT = False
    # shells: r -> u*r preserves v_2(r) since u is odd
    for u in units:
        for r in range(1, n):
            if ((u * r) % n) == 0:
                okS = False
                continue
            v2 = lambda x: (x & -x).bit_length() - 1
            if v2((u * r) % n) != v2(r):
                okS = False
    print(f"        ({n},{t})    {len(cfgs):<9d} {len(units)*n:<14d} "
          f"{okQ!s:<8} {okB!s:<8} {okT!s:<8} {okS}")
    assert okQ and okB and okT
    # SCOPE, found by running the probe rather than assumed: shell (v_2)
    # invariance needs n = 2^v.  At n = 12 the unit 5 sends r = 4 to 8, and
    # v_2 jumps 2 -> 3.  Q, B and t survive for ANY even n; the shells do not.
    assert okS == ((n & (n - 1)) == 0)

wrap("""
SO GAUGE-EQUIVALENT DESCRIPTIONS HAVE IDENTICAL Q, IDENTICAL BOND COUNT AND
IDENTICAL WEIGHT -- exhaustively, at four cells, over every configuration
crossed with every relabelling.  THE CLAIM NOW CITES A COMPUTATION AND NOT A
SHRUG.  AND THE SCOPE PROBE EARNED ITS PLACE: THE SHELL COLUMN FAILS AT
n = 12.  The energy invariance needs only that every unit is odd, which
holds for any even n; the FREQUENCY-SHELL invariance needs v_2(u*r) = v_2(r),
which needs n = 2^v -- at n = 12 the unit 5 sends r = 4 to 8 and the
valuation jumps from 2 to 3.  Every admissible instance has n = 2^v so
nothing is lost, but the two invariances have DIFFERENT hypotheses and the
claim states them separately rather than bundling them.  ONE HONEST CAVEAT, RECORDED
RATHER THAN HIDDEN: the BAND {r < D} is NOT relabelling-invariant, because
r -> u*r permutes the shells' interiors and can carry an in-band index out
of the band; what is invariant is the SHELL STRUCTURE (v_2 is preserved
because u is odd).  Translations x -> x + a preserve everything including
the band, since they only multiply sigma_r by a phase.  The redundancy that
leaves the ENERGY alone and the redundancy that leaves the BAND alone are
therefore not the same subgroup, and the claim is made only about the
energy.
""")

print("  C2. AND HERE IS THE CORRECTION THE BRIEF NEEDS: 'GAUGE-EQUIVALENT")
print("      DESCRIPTIONS HAVE IDENTICAL Q' IS TRUE FOR ONE GAUGE AND FALSE")
print("      FOR THE OTHER, AND R156 BANKED THE FALSE ONE.  Under R156's")
print("      HYPOTHETICAL Z/2 link gauge action -- links flipped by vertex")
print("      transformations -- the corpus banks that 'Q is gauge-VARIANT")
print("      under that action, so Q could never have been a gauge action'.")
print("      RE-VERIFIED HERE at (8,4) and (16,6): a vertex flip at one site")
print("      changes the broken-bond count, hence Q:")
print()
for n, t in ((8, 4), (16, 6)):
    m = n // 2
    changed = 0
    total = 0
    for cfg in combinations(range(n), t):
        b0 = broken_count(cfg, n)
        S = set(cfg)
        for y in range(m):          # flip the site y (a vertex gauge move)
            S2 = set(S)
            if y in S2:
                S2.discard(y)
            else:
                S2.add(y)
            b1 = sum(1 for w in range(m) if (w in S2) != ((w + m) in S2))
            total += 1
            if b1 != b0:
                changed += 1
    print(f"        ({n},{t}): vertex flips changing #broken (hence Q): "
          f"{changed} of {total} = {changed/total:.4f}")
    assert changed == total

wrap("""
EVERY SINGLE VERTEX FLIP MOVES Q.  So the sentence "descriptions don't
weigh" is TRUE OF R102's RELABELLING REDUNDANCY -- the pillar R146 banked as
"GAUGE REDUNDANCY AND GAUGE HOLONOMY BUT NO GAUGE DYNAMICS" -- AND FALSE OF
THE LINK-GAUGE ACTION R156 CONSIDERED AND REJECTED.  The naming must name
its gauge, and this round banks it only for the relabelling pillar.  (There
is no contradiction with R156: that round's point was precisely that Q's
gauge-variance under the link action PROVES the object is an Ising model
rather than a gauge theory.  Here the object acting is a different group.)
""")

wrap("""
C3. THE THREE-WAY LANDING, EACH LEG A CITE.  (1) THERE ARE NO GAUGE BOSONS
AT ALL, massless or otherwise: a boson is the quantum of a DYNAMICAL field,
and the gauge sector has no dynamics -- R156's "NO FACE FOR A FIELD
STRENGTH" (cycle rank 0, so a curvature term has no domain) and, stronger,
"the gauge-invariant content is A SINGLE POINT" if the links were a gauge
field at all; the photon specifically died at R50.6, where "R50.6 killed
both photon candidates".  THERE IS NO FIELD TO QUANTIZE.  (2) THE
MASSLESSNESS PHENOMENON EXISTS as the zero-cost moves on the vacuum
manifold, banked with R153's corrected naming which travels VERBATIM: "THE
HONEST NAME IS DEGENERACY, NOT GOLDSTONE".  (3) THE LOGIC SURVIVES AS THE
TRIVIALITY: established masslessness follows from gauge invariance
forbidding a mass term; in-model, gauge is REDUNDANCY (R102's
generator-artifact pillar), and redundancy is WEIGHTLESS BY TYPE -- C1's
computation.  THE CRYSTAL EXPLAINS GAUGE-BOSON MASSLESSNESS BY HAVING
NOTHING THERE TO WEIGH: GAUGE CONTENT IS DESCRIPTIVE, AND DESCRIPTIONS DON'T
WEIGH.  (4) W/Z: the DOUBLY-IMPOSSIBLE object, both deaths banked -- "NO
GOLDSTONES TO EAT" (discrete breaking) and no gauge field to become massive
(R156).  Read strictly, the user's statement is CONSISTENT with the model:
gauge bosons per se are massless, and the massive ones require exactly the
mechanism the model lacks.
""")

wrap("""
C4. AND THE PRICE, STATED IN THE CLAIM RATHER THAN LEFT TO THE READER.  This
is a CONSISTENCY result and not evidence.  The model agrees with observed
gauge-boson masslessness by having no gauge bosons at all, which is agreement
of the cheapest kind -- a theory with nothing in a sector agrees with every
null measurement in that sector automatically.  R54's discipline applies
verbatim, the same pricing flatness received: agreement that costs the model
nothing scores nothing.  THE VALUE OF THE ROW IS THAT THE THREE LANDINGS ARE
CONSISTENT WITH EACH OTHER AND WITH FOUR BANKED KILLS, NOT THAT THE MODEL
PREDICTED ANYTHING.
""")

# ==================================================================== CLOSING

rule("COUNTING LAW AND BIT-GAIN")

wrap("""
ITEM a is a NEGATIVE (no banked rate) plus an INVERSION, weakened to an
interval; item b is a REGISTRATION of two shape signatures into R165a's
class; item c is a NAMING banked with its gauge specified, plus a
verification and a correction.  NONE supplies a new constraint, bound or
computation on harith.  Every new one-sentence phrasing is a LENS on family
B until inequivalence is PROVED.  BIT-GAIN 0.0000.
""")

print(f"  ALL CITES PRESENT: {ALL_OK}")
