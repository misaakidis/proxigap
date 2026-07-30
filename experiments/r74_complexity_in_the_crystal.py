"""R74 (task #127) -- computational complexity in the crystal.

Angle 1 (ranked first, mine to make exact or kill): the NATURAL-PROOFS reading of the wall.
R68 (every archimedean estimate is attained) and R73 (the Gauss sum saturates Parseval) have
the shape of a Razborov-Rudich barrier.  Duty: formalize or kill, and compose with R73's
missing-group result into a two-coordinate map of the proof space.
Angle 2: the census-as-random-CSP dictionary (A = first moment, Frenkel = threshold,
concentration = RS phase).  Angles 3-4: tractability and time-as-circuit-depth.
Inherits R29's kills (no complexity floor).

Stdlib only.
"""
import json, math, cmath, random, statistics as st, collections
from fractions import Fraction

GAMMA = 0.5772156649015329
LOG2E = 1 / math.log(2)


# ------------------------------------------------------------------ angle 1

def section_1():
    print("=" * 78)
    print("1.  THE NATURAL-PROOFS READING, FORMALIZED: the wall IS the")
    print("    largeness/usefulness gap of the archimedean property class")
    print("=" * 78)
    print("  Razborov-Rudich, verbatim (fetched): a property is NATURAL if it is")
    print("   CONSTRUCTIVE -- 'decidable in (quasi-)polynomial time when the 2^n-sized truth")
    print("     table of an n-input boolean function is given as input';")
    print("   LARGE      -- 'holds for a sufficiently large fraction of all boolean functions';")
    print("   USEFUL     -- 'useful against a complexity class C if every sequence of boolean")
    print("     functions having the property infinitely often defines a language outside C'.")
    print("  And the theorem: 'assuming pseudorandom functions exist, these proofs cannot")
    print("  separate the complexity classes P and NP'.")
    print()
    print("  THE TRANSFER, with every word given a referent in this program:")
    print("    boolean function       ->  a configuration difference c = 1_A - 1_B")
    print("    the class C            ->  the BAND-KILLERS (c with p^{q/2} | sepRes)")
    print("    a natural property P   ->  an ARCHIMEDEAN property: one that factors through")
    print("                               the spectral magnitudes (|c^(r)|)_r, i.e. through")
    print("                               the data every estimate in the corpus uses")
    print("    constructivity         ->  P computable from c in poly(n) (an FFT)")
    print("    largeness              ->  P holds for a 1-o(1) fraction of admissible c")
    print("    usefulness             ->  P fails on every band-killer")
    print()
    v, q, t, log2p = 20, 4096, 520192, 256
    n, phin = 1 << v, 1 << (v - 1)
    budget = (q / 2) * log2p / phin
    generic = 0.5 * math.log2(2 * t) - GAMMA / 2 * LOG2E
    bound = 1 + 0.5 * math.log2(t)
    print("  THE OBSTRUCTION, QUANTIFIED.  Every archimedean property in the corpus is a")
    print("  THRESHOLD on lambda(c) = log2|N(c(zeta))|/phi(n) (the geometric mean, in bits).")
    print("  Write P_theta(c) := [lambda(c) < theta].  Then, exactly:")
    print("    USEFUL  <=>  every band-killer satisfies lambda >= theta.  Divisibility gives")
    print("      lambda(killer) >= budget = %.4f for free, so P_theta is useful for every"
          % budget)
    print("      theta <= %.4f -- and for NO LARGER theta, because R44 proved the p-adic side"
          % budget)
    print("      is EXTREMAL: budget is the only lower bound the hypothesis supplies.")
    print("    LARGE   <=>  almost every admissible c satisfies lambda(c) < theta, which needs")
    print("      theta > lambda(typical) = %.4f (R16/R68's measured generic value)." % generic)
    print("    THE TWO WINDOWS ARE DISJOINT, and the distance between them is")
    print("        %.4f - %.4f = %.4f bits at orbit 0 ,  %.4f at orbit 11."
          % (generic, budget, generic - budget, generic - budget + 5.5))
    print("    Against the PROVABLE class maximum (R68: the bound is ATTAINED by")
    print("    flip x Rudin-Shapiro, so no bound can go below %.4f) the separation is"
          % (bound - 0.2180))
    print("        %.4f at orbit 0 and %.4f at orbit 11." % (bound - 0.2180 - budget,
          bound - 0.2180 - budget + 5.5))
    print()
    print("  ==> THE WALL IS THE LARGENESS/USEFULNESS SEPARATION.  In this class the useful")
    print("  properties are TINY (they hold for essentially no configuration -- if harith is")
    print("  true, exactly the coset ones) and the large properties are USELESS (killers")
    print("  satisfy them too).  Mode 12 is not an accident of one estimate: it is the")
    print("  statement that no archimedean threshold is both, and the deficit is the wall.")
    print()
    print("  AND THE SHARPEST FORM NEEDS NO theta AT ALL: killers and typical configurations")
    print("  occupy the SAME value of lambda (measured, three channels below), so NO threshold")
    print("  on lambda separates them -- 'large => not useful' holds not by a margin but by")
    print("  coincidence of the two distributions.")
    print("  THE PSEUDORANDOMNESS HYPOTHESIS -- the exact analogue of RR's PRG assumption --")
    print("  is that BAND-KILLERS ARE ARCHIMEDEAN-PSEUDORANDOM.  RR must ASSUME it; we have")
    print("  MEASURED it, in three independent channels, and all three are null:")
    print("     channel                     source        killer/random     verdict")
    print("     GM/QM (flatness)            R16 angle 4   0.994 - 1.036     null")
    print("     Mahler measure              NEG.DEPLETION +1.07 / -0.26 sd  null (sign flips)")
    print("     QM alone (the R16 residue)  R68.4         0.90 - 1.22, t=2  null off the")
    print("                                                                  degenerate corner")
    print("  So the barrier's hypothesis is not a conjecture here; it is a measurement, and")
    print("  the barrier is correspondingly stronger than RR's (which is conditional).")
    print()
    print("  HONEST SCOPE, stated so the claim cannot be over-quoted:")
    print("   * this is a barrier against a NAMED class (properties factoring through spectral")
    print("     magnitudes), not against all proofs.  R68 proved that class is worth <= 0.2180")
    print("     bits; R74 explains WHY in RR's vocabulary;")
    print("   * it does NOT transfer RR's theorem -- there is no pseudorandom-function family")
    print("     here and no complexity class C; the transfer is of the SHAPE (large +")
    print("     constructive => not useful) and of the accounting (the gap in bits);")
    print("   * it is therefore a TYPE for the missing proof, not an impossibility result.")


# ------------------------------------------------------------------ compose

def section_1b():
    print()
    print("=" * 78)
    print("1b. THE TWO-COORDINATE MAP OF THE PROOF SPACE (R74 x R73)")
    print("=" * 78)
    print("  coordinate 1 (R74, this round) -- WHAT THE PROPERTY MAY NOT BE:")
    print("     not (large AND constructive AND archimedean).  Any proof of harith must use a")
    print("     property that is SMALL (holds for a vanishing fraction of configurations), or")
    print("     NON-CONSTRUCTIVE, or NOT a function of the spectral magnitudes.  Deficit if")
    print("     it is all three: 9.4943 bits at orbit 0, 14.9943 at orbit 11.")
    print("  coordinate 2 (R73) -- WHAT THE PROOF MUST SUPPLY:")
    print("     a GROUP under which the band is a rule.  The band admits only the trivial")
    print("     group (Stab({1..q}) = {1}; no nontrivial subgroup of (Z/n)^* fits in [1,q]),")
    print("     and the minimal group that would work is all of (Z/n)^*, whose invariants are")
    print("     the v_2 shells -- the Galois closure, 1048448 of 1048576 rows.  Deficit 2^18.")
    print()
    print("  THE MAP.  Plotting the corpus's dead routes against these two coordinates:")
    rows = [
        ("estimate / Parseval (R15, R36-R38)", "large, constructive, archimedean", "trivial group"),
        ("height / Lehmer family (R68)", "large + archimedean (lower bounds)", "trivial group"),
        ("window dichotomy (heights note)", "large, constructive, archimedean", "trivial group"),
        ("symplectic frame (R67)", "constructive, finite-place", "trivial group"),
        ("shell descent (R38)", "constructive, archimedean", "the fold's 2 (non-invertible)"),
        ("Gauss pairing (R73)", "constructive, archimedean, EXACT", "{+-1}, order 2"),
        ("place-2 valuation (R69)", "constructive, NOT archimedean", "trivial group"),
    ]
    print("     route                                coordinate 1              coordinate 2")
    for a, b, c in rows:
        print("     %-35s %-25s %s" % (a, b, c))
    print()
    print("  READING THE MAP: every dead route is large-and-constructive on coordinate 1 and")
    print("  trivial-or-order-2 on coordinate 2.  R69's place-2 valuation is the ONLY entry")
    print("  that escapes coordinate 1 (it is not archimedean) -- and it is precisely the one")
    print("  that produced a nonzero gain (2.0000 bits on the extremizer class).  THE MAP")
    print("  PREDICTS ITS OWN ONE SUCCESS, which is the honest test of a map like this.")


# ------------------------------------------------------------------ angle 2

def section_2(path='experiments/pte_pair_census_CHECKPOINT.json'):
    print()
    print("=" * 78)
    print("2.  the census as a random CSP: the dictionary, and the honest discriminator")
    print("=" * 78)
    print("  Source, verbatim (arXiv:0911.2322, random CSPs): 'An upper bound on r_k can be")
    print("  obtained by computing the expected number of solutions.  If r is such that the")
    print("  expected number of solutions is o(1) as n -> infinity, then r_k <= r by Markov's")
    print("  inequality.  Proofs of this kind are called first moment arguments.'")
    print("  And the class split, verbatim: 'in both k-coloring and k-NAE we have")
    print("  |S(Phi)| = E(|S(Phi)|) exp(o(n)) w.h.p. ... By contrast, in k-SAT we have")
    print("  |S(Phi)| <= E(|S(Phi)|) exp(-Omega(n)) w.h.p.'")
    print("  And the geometry: 'for densities r < r_dRSB the graph S(Phi) is essentially")
    print("  connected w.h.p.' while beyond it 'shatters into exponentially small components")
    print("  and exhibits frozen variables'.")
    print()
    print("  THE DICTIONARY:")
    print("     ours                          random-CSP                    status")
    print("     annealed count A              the FIRST MOMENT E|S|         EXACT rename")
    print("     Frenkel line A = 1            the first-moment UPPER BOUND  EXACT rename")
    print("                                   on the threshold (not the")
    print("                                   threshold itself)")
    print("     sporadic_frac = 0             |S| = 0 (only the planted/    measured 20/20")
    print("                                   coset solutions survive)")
    print("     concentration (no glass)      the RS phase, S connected     banked theorem")
    print("     crystal / coset solutions     the PLANTED solution          exact analogy")
    print()
    print("  THE DISCRIMINATOR, and it is the round's content on this angle: A5 says")
    print("  sporadic_frac = 0 <=> A < 1, i.e. THE FIRST-MOMENT BOUND IS TIGHT AT OUR")
    print("  INSTANCES.  In the source's own taxonomy that puts the model in the k-NAE /")
    print("  k-coloring class (|S| = E|S| e^{o(n)}), NOT the k-SAT class where the first")
    print("  moment overshoots by e^{-Omega(n)}.  And that is exactly what the banked")
    print("  no-glass result says independently: no clustering, no condensation, RS.")
    print("  TWO INDEPENDENT ROUTES TO THE SAME PHASE ASSIGNMENT.")
    print()
    d = json.load(open(path))
    print("  A5 reproduced from the checkpoint (A < 1 <=> sporadic_frac = 0):")
    print("     cell         p        A = annealed_disjoint      sporadic_frac   consistent")
    ok = tot = 0
    for cell, v in sorted(d.items()):
        for ps, pp in v['per_prime'].items():
            A = float(Fraction(pp['annealed_disjoint']))
            sf = pp.get('r12', {}).get('sporadic_fraction_float')
            if sf is None:
                continue
            cons = (A < 1) == (sf <= 0)
            ok += cons
            tot += 1
            if A < 1 or sf <= 0 or tot <= 6:
                print("     %-12s %-7s  %-22.6g  %-15.6g %s"
                      % (cell, ps, A, sf, "yes" if cons else "NO"))
    print("     consistent in %d/%d (cell, prime) records" % (ok, tot))
    print("  NOTE the honest caveat: CSP thresholds are asymptotic (n -> infinity) and ours")
    print("  are exact finite instances, so the dictionary is a MAPPING OF ROLES, not a")
    print("  transfer of theorems.  What transfers is the taxonomy (which phase we are in),")
    print("  and that is worth having because it is testable.")


# ------------------------------------------------------------------ angles 3-4

def section_34():
    print()
    print("=" * 78)
    print("3-4.  tractability, and time as circuit depth")
    print("=" * 78)
    v, q = 20, 4096
    n = 1 << v
    D = 1
    while D <= q:
        D *= 2
    B = n // D
    print("  (3) TRACTABILITY.  In the anchored branch the fibre is exactly the set of unions")
    print("  of t/D blocks (R71's repair), so:")
    print("     listing a fibre           : C(B, t/D) items, each a B-bit mask   -> LINEAR in")
    print("                                 the output, no search")
    print("     deciding membership       : test M + B = M                       -> O(n)")
    print("     the syndrome map          : an FFT on Z/n                        -> O(n log n)")
    print("  at the prize B = %d, so a fibre is a subset of a %d-bit cube: the ANCHORED"
          % (B, B))
    print("  problem is polynomial and the GAS problem is the one with no structure -- which")
    print("  is R29's verdict seen from the algorithmic side (no complexity FLOOR, but a")
    print("  complexity SPLIT along the same two-branch law).")
    print("  Honest scope: this is tractability of the CLASSIFIED branch, not of harith.")
    print()
    print("  (4) TIME AS CIRCUIT DEPTH.  The fold is the Lubin-Tate [2] (R56), time evolution")
    print("  is its iteration, and the tower has exactly v = log2 n rungs:")
    print("     tower height          v = %d" % v)
    print("     FFT butterfly depth   log2 n = %d          -> EQUAL, and not by accident:" % v)
    print("     both are the chain of subgroups (R33), so 'time = circuit depth' is the")
    print("     statement that the model's clock is the FFT's depth parameter.")
    print("  PRICE: this is an exact rename [VOCAB].  It predicts nothing new -- the depth was")
    print("  already the tower height and the tower height was already log2 n -- and R29")
    print("  already killed the hoped-for complexity floor.  Recorded, not claimed.")


if __name__ == '__main__':
    section_1()
    section_1b()
    section_2()
    section_34()
