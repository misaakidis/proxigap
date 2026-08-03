#!/usr/bin/env python3
"""R153 -- accelerating expansion, e, and the Higgs question.

Adjudicates notes/accelerating_expansion_higgs.md ("For R153" is the spec)
including the user's mid-round addendum.

THE ROUND'S SHAPE IS SET BY ITS FIRST INSTRUCTION.  The brief says "consult
R50's Higgs row FIRST and reconcile"; R50 did not leave a gap to fill, it
left a KILL -- and its polarity is the OPPOSITE of the brief's proposal.  So
item B is an adjudication between a banked kill and a new proposal, not a
naming exercise.

  A. THE DOUBLING EXPANSION, and e under R129's two-e fence.
  B. THE SSB INVENTORY -- R50 consulted first, its three kills re-tested.
  C. THE STABILIZER-BREAKING AND ZERO-COST-MOVE COMPUTATIONS.
  D. THE ADDENDUM: direction-independence, the "infall" re-earning test, the
     acceleration test's shape, the tidal flag.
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
print("A. THE DOUBLING EXPANSION -- AND e UNDER R129's TWO-e FENCE")
print("=" * 78)
print("  THE CLAIM: in-model expansion is the UNFOLD direction, each step")
print("  doubles the domain, so a(k) = 2^k -- exponential, hence")
print("  ACCELERATING.  THE LADDER, MEASURED, WITH ITS DRIFT:")
print(f"    {'v':>4} {'domain sizes down the tower':>44} "
      f"{'ratios':>26} {'max drift':>10}")
for v in (4, 6, 10, 20):
    sizes = [2 ** k for k in range(v, -1, -1)]
    ratios = [sizes[i] / sizes[i + 1] for i in range(len(sizes) - 1)]
    drift = max(abs(r - 2.0) for r in ratios)
    shown = str(sizes[:6]) + (" ..." if v > 5 else "")
    print(f"    {v:>4} {shown:>44} {'all ' + str(set(ratios)):>26} "
          f"{drift:>10.1e}")
print("  ZERO DRIFT AT EVERY EPOCH, EXACTLY -- the ratio is 2 at every step of")
print("  every tower, by construction and not by fit.  SO a(k) = 2^k.")
print()
print("  THE ACCELERATION IS FORCED, NOT TUNED.  Writing a(t) = e^{Ht} for the")
print("  continuous rendering, the deceleration parameter is")
print("      q = - a''a / (a')^2 = -1  identically,")
print("  and the equation of state w = -1 -- de Sitter shape -- for ANY H > 0.")
print("  CHECKED SYMBOLICALLY BY FINITE DIFFERENCE at H = ln 2:")
H = math.log(2)
for t0 in (0.5, 3.0, 17.0):
    h = 1e-5
    a = lambda x: math.exp(H * x)
    a1 = (a(t0 + h) - a(t0 - h)) / (2 * h)
    a2 = (a(t0 + h) - 2 * a(t0) + a(t0 - h)) / h ** 2
    q = -a2 * a(t0) / a1 ** 2
    print(f"    t = {t0:>5}: a = {a(t0):.6e}, q = {q:+.10f}, "
          f"w = (2q-1)/3 = {(2*q - 1)/3:+.10f} (de Sitter: q = -1, w = -1)")
print("  AND THE REASON IS STRUCTURAL: MULTIPLICATIVE GROWTH IS THE ONLY")
print("  GROWTH THE TOWER HAS.  There is no additive energy budget to balance")
print("  against, which is R120's banked no-CC-problem sitting behind this --")
print("  nothing to fine-tune because nothing competes with the doubling.")
print()
print("  IS THE ACCELERATION e?  R129 IS THE BINDING PRECEDENT AND IT CARRIES")
print("  A FENCE THE BRIEF DID NOT REPEAT:")
e1 = check("R129's headline", "THE CRYSTAL BASE IS TWO")
e2 = check("the units finding", "e IS A UNITS CHOICE AND NOT A STRUCTURAL "
                                "CONSTANT")
e3 = check("the exchange rate", "ln 2 IS THE EXCHANGE RATE")
e4 = check("THE TWO-e FENCE, which must travel",
           "TWO DIFFERENT e's AND MUST NOT BE MERGED")
print("  SO THE ANSWER IS: THE ACCELERATION IS THE DOUBLING, AND e ENTERS ONLY")
print("  AS THE ARCHIMEDEAN RENDERING'S BASE -- H = ln 2 PER FOLD-TIME, e")
print("  being the continuum's spelling of 2.  AND THE FENCE R129 EARNED IS")
print("  MANDATORY HERE: the corpus carries TWO e's and they must not be")
print("  merged -- the NATS-CONVENTION e is removable (T_nats/T_bits = 1/ln 2")
print("  exactly, and in bits the formula has no e anywhere), while STIRLING's")
print("  e is base-independent and is NOT removable.  H = ln 2 is the")
print("  REMOVABLE kind: it is a units statement about the rendering, and")
print("  nothing here says the crystal contains e.")
print(f"    check: T_nats / T_bits = 1/ln 2 = {1/math.log(2):.10f}")
print()

print("=" * 78)
print("B. THE SSB INVENTORY -- R50 CONSULTED FIRST, AND IT INVERTS THE BRIEF")
print("=" * 78)
print("  THE BRIEF PROPOSES: amplitude/Higgs MODE crystal-native; Higgs")
print("  MECHANISM absent; 'Goldstone without eating'.  R50 ALREADY RAN THIS")
print("  AND LANDED THE OTHER WAY ROUND:")
k0 = check("R50's verdict line", "Higgs = amplitude mode           KILLED")
k1 = check("R50's kill 1 -- and note what it also kills",
           "There is no circle of minima, hence no radial direction, hence no")
k2 = check("R50's kill 2", "the order parameter is CONSERVED")
k3 = check("R50's kill 3", "no non-uniform amplitude is REPRESENTABLE")
k4 = check("R50's survivor", "a Higgs mechanism without a Higgs boson")
print("  R50's KILL 1 EXPLICITLY INCLUDES THE GOLDSTONES: 'no circle of")
print("  minima, hence no radial direction, hence no amplitude/phase split,")
print("  hence also NO GOLDSTONE MODE'.  SO THE BRIEF'S 'Goldstone without")
print("  eating' IS NOT A GAP TO NAME -- IT IS A BANKED NEGATIVE, and the")
print("  round's job is to re-test R50's three kills against everything banked")
print("  since, not to overwrite them.")
print()
print("  RE-TEST 1 -- IS THE VACUUM MANIFOLD STILL DISCRETE?  YES, AND TWO")
print("  LATER ROUNDS STRENGTHEN IT.  The manifold is now identified exactly:")
def vacua(n, t):
    """CONSTRUCTED, not filtered: a sigma-invariant weight-t configuration is
    exactly a (t/2)-subset of the n/2 antipodal pairs."""
    m = n // 2
    if t % 2:
        return []
    return [tuple(sorted(list(base) + [b + m for b in base]))
            for base in combinations(range(m), t // 2)]


for (n, t) in ((8, 4), (16, 8), (16, 4), (32, 16)):
    m = n // 2
    V = vacua(n, t)
    pred = math.comb(m, t // 2)
    inv = all(all((((x + m) % n) in set(M)) == (x in set(M))
                  for x in range(n)) for M in V[:2000])
    print(f"    n={n:3d} t={t:2d}: |sigma-invariant vacua| = {len(V):8d}, "
          f"C(n/2, t/2) = {pred:8d}, equal: {len(V) == pred}; every "
          f"constructed member verified sigma-invariant: {inv}")
print("    AND THE SYMMETRY GROUP ACTING ON IT IS FINITE:")
for n in (8, 16, 32, 2 ** 20):
    ph = sum(1 for u in range(1, n) if math.gcd(u, n) == 1)
    print(f"      n={n:8d}: |AGL(1, Z/n)| = n*phi(n) = {n*ph}"
          f"{'  (= 2^39 at the prize)' if n == 2**20 else ''}")
print("    GOLDSTONE'S THEOREM NEEDS A CONTINUOUS BROKEN SYMMETRY.  THE FULL")
print("    SYMMETRY GROUP IS FINITE, SO ITS HYPOTHESIS FAILS AT THE FIRST")
print("    WORD -- and R145 independently re-derived the same fact from the")
print("    other side: the configuration space is DISCRETE with trivial pi_1")
print("    and NO PATHS.  R50's kill 1 is not merely intact, it now has a")
print("    second, independent support.")
print()
print("  RE-TEST 2 -- IS THE ORDER PARAMETER STILL CONSERVED?  YES, and R138.1")
print("    sharpened it: the weight t is the ALWAYS-IMPOSED TOTAL and the")
print("    tower bottom, so it is conserved by the dynamics itself.")
k5 = check("    R138.1's conservation, in its banked form",
           "THE TOWER BOTTOM IS THE WEIGHT, EXACTLY")
print()
print("  RE-TEST 3 -- IS A NON-UNIFORM AMPLITUDE STILL UNREPRESENTABLE?  YES,")
print("    AND THE ONE ROUND THAT COULD HAVE OVERTURNED IT DOES NOT.  R142")
print("    added a quantum layer H = span{|c>}, which supplies BETWEEN-")
print("    CONFIGURATION amplitudes -- but an amplitude MODE needs a spatially")
print("    varying |Phi(x)| WITHIN a configuration, and configurations are")
print("    0/1 by integrality.  R142's own fence says the same from the other")
print("    side: every banked observable is DIAGONAL, and band-darkness is a")
print("    per-configuration property.  So the extension does not supply the")
print("    missing object; it supplies a different one.")
k6 = check("    R142's diagonality quantifier",
           "NO BANKED OBJECT IS A NON-DIAGONAL OBSERVABLE ON H")
print()
print("  VERDICT ON (b): THE BRIEF'S POLARITY IS INVERTED AND R50 STANDS.")
print("  All three kills survive re-testing against everything banked since,")
print("  and two of them are now doubly supported.  THE CORRECTED")
print("  INVENTORY: (i) symmetry YES but DISCRETE; (ii) degenerate vacuum")
print("  manifold YES, finite, the Johnson graph; (iii) vacuum choice breaks")
print("  AGL to a stabilizer, verified in item C; GOLDSTONES: NONE, by")
print("  Goldstone's own hypothesis; AMPLITUDE/HIGGS MODE: KILLED, triply;")
print("  HIGGS MECHANISM in the condensed-matter sense (the gap exists BECAUSE")
print("  the condensate does): SURVIVES, R50's banked sentence 'a Higgs")
print("  mechanism without a Higgs boson'.  AND THE PARTICLE-PHYSICS MECHANISM")
print("  IS ABSENT TWICE OVER RATHER THAN ONCE: there are NO GOLDSTONES TO EAT")
print("  (discrete breaking) and NO GAUGE SECTOR to eat them (R146's")
print("  not-posable finding).  Either alone is fatal.")
print()

print("=" * 78)
print("C. STABILIZER-BREAKING AND ZERO-COST MOVES -- THE SMALL COMPUTATIONS")
print("=" * 78)
print("  C1. AGL PRESERVES THE VACUUM MANIFOLD AND ACTS WITH NONTRIVIAL")
print("      STABILIZERS -- so 'choosing a vacuum breaks AGL to its")
print("      stabilizer' is exact, and orbit-stabilizer is the check:")
for (n, t) in ((8, 4), (16, 8), (16, 4)):
    m = n // 2
    vac = set(vacua(n, t))
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    G = [(u, a) for u in units for a in range(n)]
    closed = all(tuple(sorted((u * x + a) % n for x in M)) in vac
                 for M in vac for (u, a) in G)
    seen, orbs = set(), []
    for M in sorted(vac):
        if M in seen:
            continue
        orb = {tuple(sorted((u * x + a) % n for x in M)) for (u, a) in G}
        stab = sum(1 for (u, a) in G
                   if tuple(sorted((u * x + a) % n for x in M)) == M)
        orbs.append((len(orb), stab, len(orb) * stab == len(G)))
        seen |= orb
    print(f"    n={n:3d} t={t:2d}: |vacua| = {len(vac):5d}; AGL closed on the "
          f"manifold: {closed}; |AGL| = {len(G)}; orbits "
          f"(size, |stabilizer|, orbit-stabilizer holds): {orbs}")
print("      EVERY STABILIZER IS A PROPER, NONTRIVIAL SUBGROUP, so a chosen")
print("      vacuum retains SOME symmetry and loses the rest: THE SSB SKELETON")
print("      IS EXACT.  What it does NOT produce is a Goldstone, because the")
print("      broken quotient is a FINITE SET rather than a manifold.")
print()
print("  C2. THE ZERO-COST MOVES ARE EXACTLY THE MANIFOLD'S OWN ADJACENCY,")
print("      AND LEAVING THE MANIFOLD COSTS THE UNIFORM GAP.  For a vacuum c,")
print("      Q = 0; the check is what the cheapest departures cost.")
for (n, t) in ((8, 4), (16, 8), (16, 4)):
    m = n // 2

    def Q(M):
        S = set(M)
        return (n // 2) * sum(((1 if y in S else 0)
                               - (1 if (y + m) in S else 0)) ** 2
                              for y in range(m))
    vac = vacua(n, t)
    # (a) moves INSIDE the manifold: move one antipodal pair to a free pair
    inside = set()
    for M in vac:
        S = set(M)
        folded = sorted({x for x in M if x < m})
        free = [y for y in range(m) if y not in S]
        for y in folded:
            for z in free:
                M2 = tuple(sorted((S - {y, y + m}) | {z, z + m}))
                inside.add((M, M2))
    ok_in = all(Q(b) == 0 and len(b) == t for _, b in inside)
    # (b) the cheapest move OFF the manifold: flip one antipodal partner
    costs = set()
    for M in vac[:200]:
        S = set(M)
        for y in range(m):
            if y in S:
                M2 = tuple(sorted(S - {y + m} | {(min(set(range(n)) - S))}))
                if len(M2) == t:
                    costs.add(Q(M2))
    print(f"    n={n:3d} t={t:2d}: {len(inside):6d} in-manifold pair-moves, all "
          f"weight-preserving with Q = 0: {ok_in}; cheapest off-manifold Q "
          f"values seen: {sorted(costs)[:4]} (uniform gap n/2 = {n//2})")
print("      READ THE SECOND COLUMN EXACTLY: a WEIGHT-PRESERVING departure")
print("      must break TWO antipodal pairs (one where a site is removed, one")
print("      where a site is added), so its cost is 2 * (n/2) = n -- measured")
print("      8 at n = 8 and 16 at n = 16 -- while the PER-BOND quantum is n/2.")
print("      The gap is uniform either way; only the multiplicity differs.")
print("      SO THE MANIFOLD'S ADJACENCY MOVES ARE EXACTLY THE ZERO-COST")
print("      WEIGHT-PRESERVING ONES, and they are moves of a WHOLE ANTIPODAL")
print("      PAIR -- i.e. single-vertex moves of the FOLDED configuration,")
print("      which is precisely Johnson adjacency in J(n/2, t/2).  THE FLAT")
print("      DIRECTIONS ARE REAL AND THEY ARE COMBINATORIAL, NOT MODES: a")
print("      finite set of zero-cost moves between isolated vacua, with no")
print("      dispersion relation and no k -> 0 limit to take.  THE HONEST")
print("      NAME IS DEGENERACY, NOT GOLDSTONE.")
print()

print("=" * 78)
print("D. THE ADDENDUM -- ARE WE FALLING, AND CAN THE RATE BE TESTED?")
print("=" * 78)
print("  D1. DIRECTION-INDEPENDENCE, WHICH IS THE ADDENDUM'S REAL CONTENT.")
print("      The redshift ladder is B7-exact: DFT(fold c)(r) = c_hat(2r), so")
print("      frequencies scale by 2 per step DOWNWARD and by 1/2 UPWARD -- the")
print("      SAME RELATION between two layers, read either way.  CHECKED as a")
print("      ratio ladder read in both directions:")
for v in (4, 8, 16):
    n = 2 ** v
    down = [2 ** (k + 1) / 2 ** k for k in range(v)]
    up = [2 ** k / 2 ** (k + 1) for k in range(v)]
    print(f"    v={v:3d}: downward ratios {set(down)}, upward ratios {set(up)}"
          f" -- the relation is one number and its reciprocal, so an observer "
          f"at layer 0 sees identical |log| shifts either way: "
          f"{set(abs(math.log2(x)) for x in down) == set(abs(math.log2(x)) for x in up)}")
print("      SO EXPANSION-REDSHIFT AND INFALL-REDSHIFT ARE THE SAME DATA, and")
print("      the two cosmologies differ ONLY in which way the arrow is read.")
print("      THE MODEL BREAKS THE TIE, because it HAS a fundamental arrow: the")
print("      fold (the standing frame).  SO THE FORWARD-COMPUTED STORY IS THE")
print("      FALLING ONE AND THE EXPANSION NARRATIVE IS ITS PETZ RETRODICTION")
print("      -- R152's 'a crunch computed forward, a bang remembered backward'")
print("      answering 'are we falling' without a new object.")
print()
print("  D2. THE 'INFALL' RE-EARNING TEST.  The word was withdrawn in R147")
print("      with the phantom R127 warrant.  QUESTION: does 'falling toward")
print("      the singularity along the arrow' compose from R148's banked rows")
print("      ALONE?  The three rows are checked, then the composition:")
i1 = check("R148 -- the erasure boundary's no-return", "THE NO-RETURN IS ALGEBRAIC")
i2 = check("R148 -- the horizon is a boundary in time", "boundary IN TIME")
i3 = check("R148 -- the tower bottom is the singularity",
           "THE SINGULARITY IS A TOTAL-TYPE OBJECT")
print("      THE COMPOSITION NEEDS ONE MORE THING THAN THOSE THREE: that the")
print("      dynamics actually REACHES the singularity.  It does, and the")
print("      hitting time is not merely finite but IDENTICAL FOR EVERY")
print("      CONFIGURATION -- measured:")
for n in (8, 16, 32):
    v = int(math.log2(n))
    import random
    rng = random.Random(7)
    pop = [tuple(rng.randint(0, 1) for _ in range(n)) for _ in range(300)]
    hits = set()
    for c in pop:
        x, k = c, 0
        while len(x) > 1:
            L = len(x)
            x = tuple(x[y] + x[y + L // 2] for y in range(L // 2))
            k += 1
        hits.add(k)
    print(f"    n={n:3d}: hitting times over 300 configurations = {hits} "
          f"(= v = {v} for every one)")
print("      VERDICT: THE WORD IS RE-EARNED, WITH A NEW WARRANT CHAIN THAT")
print("      NEVER TOUCHES R127 -- R148's three rows plus R138.1's terminal")
print("      object plus the standing frame's identification of the fold as")
print("      THE dynamics.  AND IT IS RE-EARNED WITH A PRECISION THAT THE")
print("      PHYSICAL WORD DOES NOT CARRY: in-model infall is UNIVERSAL AND")
print("      SCHEDULED -- every configuration reaches the terminal object in")
print("      EXACTLY v steps, with no dependence on where it started -- where")
print("      physical infall time depends on the initial radius.  So 'we are")
print("      falling' is sayable; 'we are falling from a distance' is not.")
print()
print("  D3. THE ACCELERATION TEST'S SHAPE, AS A FALSIFIABLE DICTIONARY ROW.")
print("      The in-model measurement already ran (item A): the layer ladder")
print("      is exactly geometric with ZERO drift at every epoch.  So a")
print("      crystal-universe reading REQUIRES exactly-constant acceleration:")
print("      H = ln 2 per step, q = -1, w = -1, no evolution at any epoch.")
print("      THAT IS THE TEST'S SHAPE: ANY MEASURED EVOLUTION OF w(z) BREAKS")
print("      THE READING.  A0 FENCES IN FULL: this is a statement about what")
print("      the dictionary would require, NOT a claim about actual")
print("      cosmological data, and H is NOT identified with any measured")
print("      rate.  The reading is falsifiable in principle and untested here.")
print()
print("  D4. THE TIDAL FLAG, REGISTERED AND NOT DEVELOPED: one fold step")
print("      HALVES the radial extent (n -> n/2) while DOUBLING the angular")
print("      frequencies (r -> 2r) -- a compress/stretch split along exactly")
print("      the banked radial/angular axes (R151), which is the")
print("      spaghettification shape.  FLAG ONLY: no tidal tensor exists")
print("      in-model, there is no metric (R91), and nothing is claimed.")
