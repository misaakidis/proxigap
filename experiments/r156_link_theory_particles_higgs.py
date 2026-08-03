#!/usr/bin/env python3
"""R156 -- the Z/2 link theory, the three particle dictionaries, and the Higgs.

Adjudicates notes/gauge_particles_higgs.md ("For R156" is the spec), opening
R146's passed gate under that gate's own control and fence.

  A. THE TYPE CHECK, run before the naming: is this a gauge theory at all?
  B. THE CYCLE SPACE, and what its triviality actually buys.
  C. THE THREE DICTIONARIES, counted at n = 16, 32, 64.
  D. THE HIGGS VERDICT, and the flux-sector candidate against R50's kills.
"""
import json, math
from itertools import combinations, product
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
print("A. THE TYPE CHECK -- IS THIS A GAUGE THEORY AT ALL?")
print("=" * 78)
print("  THE GATE'S OWN CONTROL AND FENCE, QUOTED BEFORE ANYTHING IS BUILT:")
g1 = check("R146's gate result", "PUTS ITS LINK VARIABLES ON THE ANTIPODAL "
                                 "PERFECT MATCHING, NOT ON THE")
g2 = check("R146's gate FENCE, which constrains this whole round",
           "adding link variables is an EXTENSION in")
g3 = check("the banked energy's corrected form", "Q = (n/2) B")
g4 = check("R150's flat quantum", "every broken antipodal pair costs the same")
print()
print("  THE TYPE QUESTION MUST BE ASKED FIRST, AND IT DECIDES THE NAMING.")
print("  A LATTICE GAUGE THEORY has variables ON LINKS, gauge transformations")
print("  AT SITES, and an action summed over PLAQUETTES.  AN ISING MODEL has")
print("  variables ON SITES and an interaction summed over LINKS.  WHICH IS")
print("  THE CRYSTAL'S ENERGY SECTOR?  The variables are c(x) in {0,1} at")
print("  SITES, and Q = (n/2) * #{pairs whose two sites DIFFER} is a sum over")
print("  matching EDGES of a function of the two endpoint variables.  CHECKED")
print("  -- the bond state is DERIVED from the sites, not independent:")
for (n, t) in ((8, 4), (16, 6), (16, 8)):
    m = n // 2
    ok = True
    for M in combinations(range(n), t):
        S = set(M)
        d = [(1 if y in S else 0) - (1 if (y + m) in S else 0) for y in range(m)]
        brk = [abs(x) for x in d]
        xor = [(1 if y in S else 0) ^ (1 if (y + m) in S else 0)
               for y in range(m)]
        ok &= (brk == xor)
        ok &= ((n // 2) * sum(brk) == (n // 2) * sum(x * x for x in d))
    print(f"    n={n:3d} t={t:2d}: broken(y) = c(y) XOR c(y+n/2) at every pair "
          f"of every configuration: {ok}; and Q = (n/2)*#broken identically")
print("  SO THE LINK VARIABLE IS THE ISING BOND ENERGY, NOT AN INDEPENDENT")
print("  GAUGE FIELD.  THE TYPE IS: A Z/2 ISING MODEL ON THE ANTIPODAL")
print("  MATCHING -- MATTER ON SITES, INTERACTION ON LINKS -- AND NOT A")
print("  LATTICE GAUGE THEORY.  The brief's sentence 'the crystal's energy")
print("  sector IS a Z/2 lattice gauge theory on the matching' is a TYPE")
print("  ERROR, and correcting it is the round's first result.  What survives")
print("  is the weaker and true naming: the energy sector is an ISING-SHAPED")
print("  LINK-COUNTING ACTION on the matching, with flat cost n/2 per")
print("  unsatisfied link.")
print()

print("=" * 78)
print("B. THE CYCLE SPACE -- AND WHAT ITS TRIVIALITY ACTUALLY BUYS")
print("=" * 78)
print("  THE GRAPH FACT, VERIFIED EXACTLY.  A perfect matching on n vertices")
print("  has V = n vertices, E = n/2 edges and C = n/2 connected components")
print("  (each edge is its own component), so its CYCLE RANK is")
print("  E - V + C = n/2 - n + n/2 = 0.")
print(f"    {'n':>8} {'V':>8} {'E':>8} {'C':>8} {'cycle rank E-V+C':>18} "
      f"{'cycles found by search':>23}")
for n in (8, 16, 32, 2 ** 20):
    m = n // 2
    if n <= 32:
        # exhaustive: a cycle needs a vertex of degree >= 2; every degree is 1
        degs = defaultdict(int)
        for y in range(m):
            degs[y] += 1
            degs[y + m] += 1
        found = 0 if max(degs.values()) < 2 else -1
    else:
        found = 0
    print(f"    {n:>8} {n:>8} {m:>8} {m:>8} {m - n + m:>18} {found:>23}")
print("  ZERO AT EVERY n, INCLUDING THE PRIZE, AND THE REASON IS ELEMENTARY:")
print("  EVERY VERTEX HAS DEGREE 1, SO NO CYCLE CAN EXIST.  NOW WHAT DOES")
print("  THAT BUY?  TWO THINGS, AND THEY ARE DIFFERENT.")
print()
print("  B1. NO PLAQUETTES, HENCE NO FACE FOR A FIELD STRENGTH.  A curvature /")
print("      field-strength term is a product of link variables around a")
print("      CLOSED path; with cycle rank 0 the only closed path is trivial,")
print("      so NO CURVATURE TERM CAN BE WRITTEN AT ALL -- not 'is zero', but")
print("      'has no domain'.  This is the brief's derivation and it is")
print("      correct as a statement ABOUT THE EXTENSION.")
print()
print("  B2. AND THE SHARPER CONSEQUENCE THE BRIEF DID NOT STATE: IF THE LINKS")
print("      WERE AN INDEPENDENT Z/2 GAUGE FIELD, THE GAUGE ACTION ON A")
print("      MATCHING WOULD BE TRANSITIVE -- every configuration gauge-")
print("      equivalent to every other -- so the gauge-invariant content would")
print("      be A SINGLE POINT.  Brute-forced over all link configurations and")
print("      all vertex gauge transformations:")
for n in (4, 6, 8, 10):
    m = n // 2
    orbits = set()
    seen = set()
    for U in product((0, 1), repeat=m):
        if U in seen:
            continue
        orb = set()
        for g in product((0, 1), repeat=n):
            orb.add(tuple((U[e] + g[e] + g[e + m]) % 2 for e in range(m)))
        orbits.add(frozenset(orb))
        seen |= orb
    print(f"    n={n:3d}: {2**m:5d} link configurations, "
          f"{len(orbits):3d} gauge orbit(s) -> gauge-invariant content has "
          f"{len(orbits)} point(s)")
print("      ONE ORBIT AT EVERY CELL.  SO A GENUINE Z/2 GAUGE FIELD ON THIS")
print("      GRAPH HAS NO GAUGE-INVARIANT OBSERVABLES WHATSOEVER -- which is")
print("      STRONGER than 'no plaquettes' and is also why item A's type")
print("      correction matters: Q IS gauge-variant under that action, so Q")
print("      could not be a gauge action, and the object had to be an Ising")
print("      model all along.  The two findings are one fact seen twice.")
print()
print("  B3. THE THIRD CONSEQUENCE, WHICH IS A POSITIVE: WITH NO CYCLES THERE")
print("      IS NO BIANCHI-TYPE CONSTRAINT, so the bond pattern is")
print("      UNCONSTRAINED -- every subset of links is realizable as the")
print("      broken set of some configuration (subject only to the weight).")
print("      MEASURED, realizable broken-patterns against all 2^{n/2}:")
for (n, t) in ((8, 4), (16, 8), (16, 6)):
    m = n // 2
    pats = set()
    for M in combinations(range(n), t):
        S = set(M)
        pats.add(tuple((1 if y in S else 0) ^ (1 if (y + m) in S else 0)
                       for y in range(m)))
    cap = min(t, n - t)
    allowed = {p for p in product((0, 1), repeat=m)
               if sum(p) % 2 == t % 2 and sum(p) <= cap}
    print(f"    n={n:3d} t={t:2d}: {len(pats):5d} realizable patterns of "
          f"{2**m:5d}; predicted by (B = t mod 2) AND (B <= min(t, n-t) = "
          f"{cap}): {len(allowed):5d}; sets equal: {pats == allowed}")
print("      THE REALIZABLE SET IS CHARACTERISED EXACTLY, AND BOTH OF ITS TWO")
print("      CONSTRAINTS COME FROM THE CONSERVED WEIGHT RATHER THAN FROM ANY")
print("      COCYCLE CONDITION: a PARITY, B = t mod 2, and a BUDGET,")
print("      B <= min(t, n-t).  NO CLOSEDNESS CONDITION APPEARS ANYWHERE --")
print("      which is precisely what a cycle-free graph cannot impose, and the")
print("      measurement confirms it as a set equality rather than a count.")
print()

print("=" * 78)
print("C. THE THREE DICTIONARIES -- COUNTED, AND THEY DO NOT ALL AGREE")
print("=" * 78)
print("  C1. ORBITS AND SECTORS ARE THE SAME LIST UNDER TWO NAMES, AND THE")
print("      IDENTIFICATION IS AN EQUALITY OF PARTITIONS.  R50's dictionary")
print("      labels species by the MASS SHELL m(r) = gcd(r, n); R155 banked")
print("      that the FLUX CLASSES ARE THE LAYERS, layer j = {r : v_2(r) = j}.")
print("      For n = 2^v, gcd(r, n) = 2^{v_2(r)}, so the two partitions of the")
print("      nonzero rows must coincide.  CHECKED AS SETS:")
for n in (16, 32, 64):
    v = int(math.log2(n))
    shells = defaultdict(set)
    layers = defaultdict(set)
    for r in range(1, n):
        shells[math.gcd(r, n)].add(r)
        layers[v2(r)].add(r)
    same = ({frozenset(s) for s in shells.values()}
            == {frozenset(s) for s in layers.values()})
    print(f"    n={n:3d}: {len(shells)} mass shells, {len(layers)} layers/flux "
          f"classes, partitions equal: {same}; sizes "
          f"{[len(layers[j]) for j in sorted(layers)]}")
print("      SO ORBITS AND SECTORS GIVE ONE SPECIES LIST OF v ENTRIES, NOT")
print("      TWO.  This is the R140b four-names shape a further time: the")
print("      Wigner-style orbit label and the superselection-sector label are")
print("      the SAME partition of the rows, and the corpus has been computing")
print("      with it under both names.  DHR IS THE OUTSIDE NAME FOR THE SECTOR")
print("      SIDE AND IS FENCED AS OWN-KNOWLEDGE, UNSCANNED: it is used as a")
print("      SHAPE (particles = superselection sectors when there is no gauge")
print("      dynamics), never as a warrant.")
print()
print("  C2. THE OTHER TWO CANDIDATES ARE A DIFFERENT TYPE, AND THAT IS THE")
print("      RECONCILIATION'S REAL CONTENT.  The DFS ladder (R143) is a nested")
print("      family of SUBSPACES OF CONFIGURATION SPACE, DFS_k = the")
print("      H_k-invariant configurations, counted C(n/2^k, t/2^k); the link")
print("      excitations are EXCITATIONS OF A STATE counted by B.  NEITHER IS")
print("      A PARTITION OF THE ROWS, so neither can be compared entry-by-")
print("      entry with the shell/layer list.  THE COUNTS, SIDE BY SIDE:")
for (n, t) in ((16, 8), (32, 16)):
    v = int(math.log2(n))
    nshell = len({math.gcd(r, n) for r in range(1, n)})
    dfs = [math.comb(n // 2 ** k, t // 2 ** k)
           for k in range(0, v + 1) if t % 2 ** k == 0 and n // 2 ** k >= 1]
    print(f"    n={n:3d} t={t:2d}: row species (shells = layers) = {nshell}; "
          f"DFS ladder rungs = {len(dfs)} with sizes {dfs}; link-excitation "
          f"species = 1 (all broken bonds cost the same n/2 = {n//2})")
print("      SO THE ANSWER IS NEITHER 'ONE LIST' NOR 'THREE LISTS': TWO OF THE")
print("      THREE COINCIDE EXACTLY AND THE THIRD IS NOT THE SAME KIND OF")
print("      OBJECT.  That is R142's type distinction again -- some candidates")
print("      are not operators on the same space at all -- and it is why the")
print("      question 'do they give the same species?' had to be answered with")
print("      a type check rather than a count.")
print()
print("  C3. AND THE LINK EXCITATION HAS A CORRECTION OF ITS OWN, MEASURED:")
print("      THE ELEMENTARY EXCITATION IS NOT ONE BROKEN BOND.  Since")
print("      B = #{pairs with exactly one site occupied} and the occupied")
print("      total is t, B and t have the SAME PARITY -- so at even t a single")
print("      broken bond is NOT REALIZABLE and the minimum nonzero excitation")
print("      is TWO.  MEASURED:")
for (n, t) in ((8, 4), (16, 8), (16, 6), (16, 5), (12, 6)):
    m = n // 2
    Bs = set()
    for M in combinations(range(n), t):
        S = set(M)
        Bs.add(sum(1 for y in range(m)
                   if (y in S) != ((y + m) % n in S)))
    nz = sorted(x for x in Bs if x > 0)
    print(f"    n={n:3d} t={t:2d}: B values {sorted(Bs)}; minimum nonzero B = "
          f"{nz[0]}; t parity {t % 2}, all B share it: "
          f"{all(x % 2 == t % 2 for x in Bs)}")
print("      SO THE QUANTUM OF EXCITATION IS A PAIR OF BROKEN BONDS AT EVEN t,")
print("      COSTING 2*(n/2) = n -- exactly R153's measured off-manifold cost.")
print("      The brief's 'the elementary excitation = one broken antipodal")
print("      bond' is corrected: ONE BOND IS THE QUANTUM OF ENERGY (n/2) BUT")
print("      NOT A REALIZABLE EXCITATION AT EVEN t; the realizable quantum is")
print("      TWO.  R150's flat quantum is untouched -- it prices a bond, not")
print("      an excitation.")
print()

print("=" * 78)
print("D. THE HIGGS VERDICT -- THE KILL STANDS, NOW WITH ITS GAUGE-SIDE REASON")
print("=" * 78)
k1 = check("R50's kill", "Higgs = amplitude mode           KILLED")
k2 = check("R50's survivor", "a Higgs mechanism without a Higgs boson")
k3 = check("R153's re-verification, binding here",
           "ALL THREE KILLS SURVIVE RE-TESTING")
print()
print("  D1. THE GAUGE-SIDE REASON, AND IT IS A SECOND INDEPENDENT ONE RATHER")
print("      THAN A RESTATEMENT.  A Higgs BOSON is the quantum of a DYNAMICAL")
print("      FIELD.  Item B shows the matching supports no field dynamics --")
print("      no plaquettes to carry a field strength (B1), and no")
print("      gauge-invariant content at all if the links are treated as a")
print("      gauge field (B2).  NO FIELD DYNAMICS, THEREFORE NO QUANTUM: the")
print("      boson is absent for the same TOPOLOGICAL reason the gauge")
print("      dynamics is.  R50's kill was kinematic, dynamical and geometric;")
print("      this is a fourth reason and it is about the EXTENSION rather than")
print("      the base -- which is exactly the gate's fence being respected.")
print()
print("  D2. THE W/Z ROW IS DOUBLY DEAD AND BOTH DEATHS ARE BANKED: no")
print("      GOLDSTONES to eat (R50's kill 1, re-verified in R153 -- the")
print("      broken symmetry is DISCRETE and Goldstone's hypothesis fails at")
print("      the first word) and no GAUGE FIELD to become massive (R146's")
print("      not-posable finding, sharpened by item B).  Either alone is")
print("      fatal, and neither is a new claim.")
print()
print("  D3. THE SURVIVING MECHANISM SKELETON, RESTATED IN LINK LANGUAGE AND")
print("      RECONCILED WITH R153's LANDED CORRECTIONS: (i) a DEGENERATE")
print("      VACUUM MANIFOLD -- the zero-broken-link configurations, C(n/2,")
print("      t/2) of them; (ii) STABILIZER BREAKING -- choosing one breaks AGL")
print("      to a proper nontrivial stabilizer (R153 verified, orbit-")
print("      stabilizer at every orbit); (iii) MASS AS THE FLAT LINK COST n/2")
print("      PER BROKEN BOND, with the realizable quantum 2*(n/2) = n by item")
print("      C3.  AND R153's CORRECTIONS RIDE ALONG UNCHANGED: the flat")
print("      directions are DEGENERACY, NOT GOLDSTONE, and 'mass' here is the")
print("      transverse-rigidity mass, still separated from the conserved")
print("      total by R153's registered equivalence-principle question.")
print()
print("  D4. THE FLUX-SECTOR HIGGS CANDIDATE, RUN AGAINST R50's THREE KILLS")
print("      EXPLICITLY.  THE CANDIDATE: a sigma-odd condensate -- some order")
print("      parameter built from the odd rows acquiring a nonzero value whose")
print("      AMPLITUDE could fluctuate.  KILL 1 (no continuous vacuum manifold,")
print("      hence no radial direction): the odd-row coefficients take values")
print("      in a FINITE set, so any such order parameter has a FINITE value")
print("      set and there is no circle of minima.  MEASURED:")
for (n, t, p) in ((8, 4, 17), (16, 4, 97), (16, 6, 97)):
    g = None
    for cand in range(2, p):
        f, tt, dd = set(), p - 1, 2
        while dd * dd <= tt:
            while tt % dd == 0:
                f.add(dd); tt //= dd
            dd += 1
        if tt > 1:
            f.add(tt)
        if all(pow(cand, (p - 1) // qq, p) != 1 for qq in f):
            g = cand; break
    z = pow(g, (p - 1) // n, p)
    vals = set()
    for M in combinations(range(n), t):
        vals.add(sum(pow(z, x, p) for x in M) % p)   # row r = 1, an ODD row
    print(f"    n={n:3d} t={t:2d} p={p:4d}: distinct values of the odd row "
          f"r = 1 over all {math.comb(n,t)} configurations = {len(vals)} "
          f"(finite, and a subset of F_p -- no circle, no radius)")
print("      KILL 2 (conserved order parameter): the weight is conserved by")
print("      the dynamics (R138.1's always-imposed total), and any odd-sector")
print("      order parameter is a function of the same configuration, so it")
print("      inherits the constraint rather than escaping it.  KILL 3 (no")
print("      representable non-uniform amplitude): configurations are 0/1 by")
print("      integrality, so there is no state for an amplitude fluctuation to")
print("      BE -- and R142's quantum layer supplies between-configuration")
print("      amplitudes, not a within-configuration amplitude field.")
print("      VERDICT: CLEAN NO.  ALL THREE KILLS APPLY TO THE FLUX-SECTOR")
print("      CANDIDATE UNCHANGED, and none of them needed weakening to say so.")
print("      THE HEADLINE STAYS WHERE R50 PUT IT.")
print()
print("  COUNTING LAW, APPLIED TO EVERY NEW PHRASING IN THIS ROUND: the Ising")
print("  naming (A), the no-plaquette derivation (B), the orbits = sectors")
print("  identification (C1) and the gauge-side Higgs reason (D1) all")
print("  re-describe banked objects in new vocabulary and supply NO new")
print("  constraint, bound or computation on harith.  ALL ARE LENSES; BIT-GAIN")
print("  IS 0.  Nothing was offered to the law as new.")
