#!/usr/bin/env python3
"""
R230 -- VACUUM FITS (the three-category triage) and THE ENTROPY CLOCK
(the reader-type adjudication + the ledger growth law + the three-stamp
conditional chain).

Sections
  1. The dark-sector triage: shape-consistent / half-seated / refused,
     each row a cite; R132's not-posable verdict is the spine.
  2. THE LEDGER GROWTH LAW, derived from R157's conservation identity:
     LEDGER(k) = log2 C(n,t) - ACCESSIBLE(k), and its increment shape
     measured (roughly CONSTANT per fold -- neither exponential nor the
     brief's two hypotheses).
  3. LEDGER_max = log2 C(n,t) ~ n at t ~ n/2, so the terminal ledger is
     R228's calibrated holographic number -- condition (i) is a
     calibration, not a prediction.
  4. THE NOT-POSABLE WALL for the growth law at the universe instance:
     #level-k objects needs (n,t), which R132 showed is not posable
     (~2^407 free pairs).  Condition (ii) inherits R132's wall.
  5. THE READER-TYPE ADJUDICATION: R205's I(meter;k)=0 binds the
     INTERNAL fold-invariant RATIO meter; an EXTERNAL analyst holding an
     ABSOLUTE (observed entropy) escapes that theorem but is blocked at
     (ii) not-posable + (iii) missing map -- a debt and a wall, not
     R205's theorem-wall.
  6. THE ILLUSTRATION FENCED OUT: k ~ 346 assumes an exponential growth
     law; the banked law is roughly linear; and neither is evaluable.

Every cosmological word is dictionary (R132/R157/R205 fences).
"""

from math import log2, comb, lgamma, log


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def log2_binom(n, k):
    """log2 C(n,k) via lgamma, for large n."""
    if k < 0 or k > n:
        return float("-inf")
    return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / log(2.0)


# ----------------------------------------------------------------- section 1
rule("1. THE DARK-SECTOR TRIAGE -- THREE HONEST CATEGORIES, R132 THE SPINE")

print("VACUUM ENERGY -- REFUSED, and the refusal is R132's, repeated verbatim")
print("rather than softened:")
print("  the in-model vacuum is the TRIPLE (E, Omega, gap) = (0, C(n/2,t/2),")
print("  n/2) with T = 0 and F = E - TS = 0.  'THE FORMULA HALF IS NOT POSABLE")
print("  AT THE COSMOLOGICAL INSTANCE': F(v) determines p* and NOTHING else,")
print("  admissibility asks only n | 3*2^408, so n ranges over 408 2-powers")
print("  and t over every even value with 2t <= n -- ABOUT 2^407 FREE (n,t)")
print("  PAIRS, with no principle selecting one.  There is NO vacuum-energy")
print("  NUMBER, and the cosmological-constant VALUE (the 10^120 problem) is")
print("  refused at the constants law.  R120's type-level ceiling is not")
print("  raised.")
print()
print("DARK ENERGY -- SHAPE-CONSISTENT, EARNS NOTHING.  w = -1 exactly with")
print("zero drift (R164's registered falsifiable) is consistent with data")
print("centred on w ~ -1, but R208's no-FOR-side lesson governs: a negative")
print("prediction ('no new dynamics') has no informative confirmation, so")
print("'consistent with everyone's null' scores zero.")
print()
print("DARK MATTER -- HALF-SEATED, and R225 does NOT change the status.  R162:")
print("  'THE INVISIBLE HALF IS BANKED AND THE GRAVITATING HALF IS PRECISELY")
print("   THE ABSENT ONE' -- weight with zero band syndrome is mass-without-")
print("  light, but 'gravitates' has no in-model referent (R147 withdrew the")
print("  gravity noun).  R225-ENRICHMENT CHECK: R225's B=0 dark class is on")
print("  the ODD sector; R162's band-darkness is on the PROBE rows 1..q --")
print("  R225 c9's 'DIFFERENT ROW SETS'.  So R225 adds a THIRD dark notion")
print("  (darkness = losslessness) to the INVISIBLE side and leaves the")
print("  GRAVITATING half exactly as absent.  HALF-SEATED STANDS.")
print()
print("EXPANSION RATE -- REFUSED (value), SHAPE-CONSISTENT (constancy).")
print("  H = ln 2 per step, zero drift; tau_step in seconds is MAPPING-BLOCKED")
print("  (R205a: 'tau_step = ln2/H_0' is a claim that can be wrong, hence a")
print("  rendering, hence blocked).  No km/s/Mpc number.")
print()
print("VERDICT SHAPE: 'fits the data' decomposes into SHAPE-CONSISTENT")
print("(w=-1, constancy), HALF-SEATED (dark matter's invisible half), and")
print("REFUSED (every number).  Nothing is FIT in the numeric sense.")

# ----------------------------------------------------------------- section 2
rule("2. THE LEDGER GROWTH LAW, DERIVED FROM R157's CONSERVATION IDENTITY")

print("R157, verbatim: ACCESSIBLE(k) := log2(number of distinct level-k")
print("objects), LEDGER(k) := log2 C(n,t) - ACCESSIBLE(k), and 'THE SUM IS")
print("CONSTANT AT log2 C(n,t) AT EVERY DEPTH', accessible monotone DOWN,")
print("ledger monotone UP.  RE-MEASURED here at four cells (level counts by")
print("iterating the antipodal fold on the t-subset):")
print()


def level_counts(n, t):
    """Number of distinct level-k objects: at level k the domain is
    Z/(n/2^k) and the object is the k-fold antipodal image.  We count
    distinct images over all C(n,t) configurations by folding the
    indicator (multiplicities add), tracking the distinct multiset."""
    from itertools import combinations
    counts = []
    # level 0: the configurations themselves
    configs = [tuple(sorted(c)) for c in combinations(range(n), t)]
    # represent each as a vector over Z/n
    def fold(vec, m):
        h = m // 2
        return tuple(vec[x] + vec[x + h] for x in range(h))
    level = [tuple(1 if i in set(c) else 0 for i in range(n)) for c in configs]
    m = n
    while True:
        distinct = set(level)
        counts.append(len(distinct))
        if m == 1:
            break
        level = [fold(v, m) for v in level]
        m //= 2
    return counts


for (n, t) in ((8, 4), (16, 4), (16, 8), (12, 6)):
    lc = level_counts(n, t)
    total = log2_binom(n, t)
    acc = [log2(x) for x in lc]
    ledg = [total - a for a in acc]
    incs = [ledg[i + 1] - ledg[i] for i in range(len(ledg) - 1)]
    consts = all(abs((acc[i] + ledg[i]) - total) < 1e-9 for i in range(len(acc)))
    print(f"  (n={n:2d},t={t}): level counts {lc}")
    print(f"     ACCESSIBLE {[round(a,3) for a in acc]}")
    print(f"     LEDGER     {[round(l,3) for l in ledg]}  (sum const = {consts})")
    print(f"     ledger increments per fold: {[round(i,3) for i in incs]}")
print()
print("  THE INCREMENTS ARE ROUGHLY CONSTANT PER FOLD -- the growth is")
print("  APPROXIMATELY LINEAR IN k, NOT exponential.  R157 already identified")
print("  these increments AS the per-step backward branching (the B-bit")
print("  erasure).  SO THE BANKED GROWTH LAW IS NEITHER OF THE BRIEF'S TWO")
print("  HYPOTHESES (exponential-toward-2^408, or linear-from-zero as a free")
print("  choice): it is the EXACT accessible/ledger split, whose SHAPE is set")
print("  by the level-count sequence and is measured near-linear.")

# ----------------------------------------------------------------- section 3
rule("3. LEDGER_max = log2 C(n,t) ~ n AT t ~ n/2 -- CONDITION (i) IS R228's")
rule2 = None
print("The terminal ledger is LEDGER(v) = log2 C(n,t) (ACCESSIBLE(v) = 0).")
print("At t ~ n/2 the binomial is maximal and log2 C(n, n/2) ~ n bits:")
print()
for v in (20, 408):
    n = 2 ** v if v <= 30 else None
    if n is not None:
        lm = log2_binom(n, n // 2)
        print(f"  v={v}: n=2^{v}, log2 C(n, n/2) = {lm:.4f}  vs n = {n}  "
              f"(deficit {n - lm:.2f} bits)")
    else:
        # Stirling: log2 C(n,n/2) ~ n - 0.5*log2(pi*n/2)
        approx = 2.0 ** v - 0.5 * log2(3.14159 * 2 ** v / 2)
        print(f"  v={v}: log2 C(2^{v}, 2^{v-1}) ~ 2^{v} - 0.5*log2(pi*2^{v}/2)")
        print(f"        ~ 2^408 bits to every significant figure = 10^122.82 bits")
print()
print("  SO LEDGER_max ~ n = 2^408 bits ~ 10^122.82 -- THE SAME NUMBER R228")
print("  RULED A CALIBRATION.  Condition (i) of the entropy clock ('2^408")
print("  bits as the terminal entropy') is therefore NOT an independent")
print("  anchor: it is R228's calibration row (the terminal value was SET")
print("  FROM S_dS, two banked steps upstream).  THE CLOCK'S ZERO-POINT IS")
print("  CALIBRATED, NOT PREDICTED.")

# ----------------------------------------------------------------- section 4
rule("4. THE GROWTH LAW IS NOT POSABLE AT THE UNIVERSE INSTANCE (R132 WALL)")

print("LEDGER(k) needs ACCESSIBLE(k) = log2(#level-k objects), which needs")
print("(n,t).  R132: at the cosmological instance (n,t) is NOT PINNED --")
print("~2^407 free pairs, no principle selecting one.  So #level-k objects")
print("HAS NO VALUE at the universe crystal, and the growth law is POSABLE IN")
print("FORM (R157's identity) but NOT EVALUABLE.  CONDITION (ii) INHERITS")
print("R132's NOT-POSABLE WALL -- the same wall that refuses the vacuum")
print("formula refuses the entropy clock's growth law, for the same reason.")
print()
print("  Illustration of the sensitivity: even the TERMINAL ledger log2 C(n,t)")
print("  swings enormously with the unpinned t, at a FIXED n = 2^408:")
for frac, lab in ((0.5, "t = n/2 (max)"), (0.25, "t = n/4"),
                  (0.1, "t = n/10"), (0.01, "t = n/100")):
    # log2 C(n, f n) ~ n * H2(f) with H2 the binary entropy
    f = frac
    H2 = -f * log2(f) - (1 - f) * log2(1 - f)
    print(f"     {lab:16s}: log2 C(n,t) ~ n*H2({f}) = {H2:.4f} * 2^408 "
          f"= 10^{log2(H2) * 0 + 122.82 + log2(H2)/log2(10) if H2>0 else 0:.2f}")
print("  -> the terminal entropy itself ranges over orders of magnitude with")
print("     the free t; there is no single 'S_total' to divide S_obs by.")

# ----------------------------------------------------------------- section 5
rule("5. THE READER-TYPE ADJUDICATION -- THE ROUND'S CENTRE")

print("R205's theorem: I(meter; k) = 0 EXACTLY, because the banked meter is")
print("FOLD-INVARIANT ('a fold-invariant fraction is exactly what a meter")
print("reads').  ITS SCOPE, stated precisely by R205 b4: every in-model")
print("readable quantity is a RATIO; every depth-sensitive quantity is an")
print("ABSOLUTE; converting a ratio to an absolute needs the NORMALISER n =")
print("the TOTAL, which R126 banks blind.")
print()
print("THE READER-TYPE TABLE:")
print("  reader                          holds        blocked at        kind")
print("  ------------------------------  -----------  ----------------  --------")
print("  INTERNAL ratio meter            a RATIO      R205 theorem      WALL")
print("    (rate, extinct count, ...)                 I(meter;k)=0      (structural)")
print("  EXTERNAL analyst                an ABSOLUTE  (ii) not-posable  WALL (R132)")
print("    (observed entropy + a map)                 + (iii) map       + DEBT")
print()
print("THE ADJUDICATION: R205's THEOREM DOES NOT BIND THE EXTERNAL ANALYST.")
print("The theorem is about the fold-invariant INTERNAL meter, whose reading")
print("is constant; an external analyst holding an ABSOLUTE (observed entropy)")
print("supplies from OUTSIDE exactly the quantity the internal reader lacks,")
print("so I(meter;k)=0 does not apply to them.  BUT THE EXTERNAL READING IS")
print("STILL BLOCKED, at TWO OTHER POINTS, and neither is R205's wall:")
print("  (ii) the growth law LEDGER(k) is NOT POSABLE at the universe instance")
print("       (section 4, R132's wall) -- a STRUCTURAL block;")
print("  (iii) the map identifying observed entropy with LEDGER(k) DOES NOT")
print("        EXIST -- the same tree/Haar-to-observable rendering map R165/")
print("        R166/R228 found missing -- a MAP-DEBT (payable in principle).")
print("SO THE ANSWER TO THE BRIEF'S CENTRAL QUESTION: the external-analyst")
print("reading is NOT theorem-walled the way the internal meter is; it is")
print("blocked by a NOT-POSABLE growth law (a wall of R132's kind) AND a")
print("MISSING MAP (a debt).  R205's own two-kinds distinction (ROW TWO: a")
print("missing map vs a theorem) is what makes this typing available.")

# ----------------------------------------------------------------- section 6
rule("6. THE THREE-STAMP CHAIN, AND THE ILLUSTRATION FENCED OUT")

print("THE ENTROPY CLOCK as a conditional chain, every link stamped:")
print("  (i)   holographic calibration resolves  -> R228: CALIBRATION.")
print("        The terminal 2^408 bits is a calibration row, not a prediction")
print("        (section 3).  STAMP: the zero-point is calibrated.")
print("  (ii)  a growth law S(k) exists          -> R157's identity exists in")
print("        FORM but is NOT POSABLE at the universe instance (section 4).")
print("        STAMP: not-posable (R132 wall).")
print("  (iii) the map licenses S_obs = LEDGER(k) -> MISSING (section 5).")
print("        STAMP: map-debt.")
print("  THEN k solves from S_obs = LEDGER(k).  BUT (ii) and (iii) both fail,")
print("  so the chain does not close, and (i) shows even its anchor is")
print("  calibrated.  THE CLOCK CANNOT BE READ, and the reason is a WALL")
print("  (not-posable) plus a DEBT (missing map), not merely modesty.")
print()
print("THE ILLUSTRATION, FENCED OUT OF THE LEDGER (as R205's 9.6 Gyr was):")
print("  the brief's 'k ~ 346 if exponential' assumes an EXPONENTIAL growth")
print("  law.  Section 2 measured the banked law's increments to be ROUGHLY")
print("  CONSTANT (near-LINEAR), under which S_obs/S_total ~ 10^-18.6 reads")
print("  k ~ v * 10^-18.6 ~ 0.  SO THE TWO BRANCHES OF THE ILLUSTRATION GIVE")
print("  k ~ 346 (wrong law) OR k ~ 0 (banked law's shape), a 346-fold")
print("  disagreement DRIVEN ENTIRELY BY THE GROWTH-LAW ASSUMPTION -- which")
print("  is exactly why NO number may be banked.  And the input S_obs ~ 10^104")
print("  is itself own-knowledge-flagged and map-unlicensed.  NOTHING NUMERIC")
print("  SURVIVES INTO ANY BANKED ROW.")

rule("BIT-GAIN 0.0000 -- a triage, a derived-then-not-posable law, and a "
     "reader-type ruling supply no constraint on harith")
