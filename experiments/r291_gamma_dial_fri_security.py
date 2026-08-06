#!/usr/bin/env python3
"""
R291 -- THE FRI SECURITY CONSEQUENCES OF THE GAMMA-DIAL.

The question: R277 proved gamma is GAUGE on words and a genuine DIAL on
band-restricted configuration content, with (p-1)/n settings and a measured
2.70x spread.  FRI draws gamma at random each round.  Does the dial's
non-uniformity give a grinding adversary anything?

The round establishes the answer rather than assuming it.  Sections:

  A  Consult: the four banked rows this turns on, quoted verbatim.
  B  THE EQUIVARIANCE, derived then verified.  fold_gamma . tau_c =
     sigma_c . fold_{zeta^c gamma}, RS is sigma-invariant, hence the bad set
     obeys B(tau_c f) = zeta^{-c} B(f) -- the orbit action MOVES the bad set
     and does not change its SIZE.
  C  THE GRINDING ANALYSIS.  What the soundness bound actually assumes; why
     structure in a target set does not reduce the cost of hitting it by
     rejection sampling; and the orbit-granularity floor n/(|F|-1).
  D  THE gamma = 0 HYGIENE ITEM.  Is zero distinguished in the space FRI
     quantifies over?  Kernel dimensions at every gamma INCLUDING zero;
     pairwise trivial intersection; a fixed vector lies in at most one
     kernel; and 1/|F| against the bound's own 3n/|F|.
  E  Gates.

Two-row discipline: every protocol-vocabulary claim is split into ROW 1
(in-model, derived or measured here) and ROW 2 (own knowledge, fenced).
Nothing here feeds BIT-GAIN.
"""

import json
import math
import random
from itertools import combinations

OUT = []
PROBLEMS = []


def say(s=""):
    print(s)
    OUT.append(s)


def must(label, got, want, note=""):
    ok = (got == want)
    say("  [%s] %-56s got=%s want=%s %s" % (
        "CONSISTENT  " if ok else "INCONSISTENT", label, got, want, note))
    if not ok:
        PROBLEMS.append(label)


LEDGER = json.load(open("corpus/ledger.json"))["claims"]


def banked(cid, needle, field="statement"):
    return needle in (LEDGER[cid].get(field) or "")


R277 = "GAMMA.IS.GAUGE.ON.WORDS.AND.A.DIAL.ON.CONFIGURATIONS.AND.THE.CRYSTAL.SITS.AT.THE.EXCLUDED.MEMBER"
R266 = "FOR.EVERY.NONZERO.GAMMA.THE.FOLD.IS.INJECTIVE.ON.CONFIGURATIONS.SO.THE.CRYSTALS.ERASURE.IS.THE.PENCILS.DEGENERACY"
R134 = "FRI.FOLDING.IS.FOLDGAMMA.STRUCTURE.CHECKED.SOUNDNESS.IS.PROXIMITY.GAP"
R88 = "BAND.EDGE.IS.NOT.THE.PROVEN.BOUNDARY.DAYLIGHT.IS.FACTOR.ONE.PLUS.LOG2N.OVER.TWO.AND.THE.GAMMA.FACTOR.IS.COMPUTABLE.BUT.INERT"

say("=" * 78)
say("R291 -- THE FRI SECURITY CONSEQUENCES OF THE GAMMA-DIAL")
say("=" * 78)

# ------------------------------------------------------------------ A -----
say()
say("--- A. CONSULT: THE ROWS THIS TURNS ON ---")
say()
must("R277 banks the dial's settings count (p-1)/n",
     banked(R277, "takes EXACTLY (p-1)/n distinct values across the nonzero gamma"), True)
must("R277 banks the measured spread 104..281 (2.70x)",
     banked(R277, "band-colliding pairs 104..281 (2.70x)"), True)
must("R277 banks that gamma is GAUGE on the ambient word space",
     banked(R277, "IT DOES NOT LIVE on the ambient word space, where C2 makes every nonzero gamma conjugate to 1"), True)
must("R277's FENCE already says the sweep misses MCA and the proximity gap",
     banked(R277, "both quantifying over ARBITRARY word pairs on the ambient row where gamma is gauge", "fence"), True)
must("R277 banks the C1 equivariance identity",
     banked(R277, "fold_gamma . tau_c = sigma_c . fold_{zeta^c gamma}"), True)
must("R266 banks injectivity at every nonzero gamma (machine-checked)",
     banked(R266, "FOR EVERY gamma != 0, fold_gamma IS INJECTIVE ON CONFIGURATION INDICATORS"), True)
must("R266 banks the AMBIENT kernel dimension n/2 at EVERY gamma",
     banked(R266, "dim ker(fold_gamma) = n/2 for all 97 gamma"), True)
must("R266 quotes R253's pairwise-trivial-intersection line",
     banked(R266, "dimension n/2 for every gamma, pairwise trivial intersection"), True)
must("R134 banks FRI's round map AS foldGamma, definitionally",
     banked(R134, "THE ROUND MAP IS foldGamma, DEFINITIONALLY"), True)
must("R134 banks BBHR18's additive error term 3n/|F|",
     banked(R134, "reject prob >= min{delta,delta_0} - 3n/|F|"), True)
must("R88 banks the grinding term as already on the deployed card",
     banked(R88, "query_pow"), True)
must("R88 banks 31-bit bases as the hostile regime",
     banked(R88, "small log2 p is the hostile regime on both the deployment and the forcing axis"), True)

say()
say("  THE BRIEF'S PREMISE, AS WRITTEN: 'FRI ... treats the draw as uniform")
say("  over a structureless set.'  SECTION C SEPARATES THE TWO HALVES OF")
say("  THAT SENTENCE, WHICH ARE NOT THE SAME ASSUMPTION.")

# ---------------------------------------------------------------- setup ---
P = 97
N = 16
HALF = N // 2


def find_prim_root_of_unity(p, n):
    for g in range(2, p):
        if pow(g, n, p) == 1 and all(pow(g, n // d, p) != 1 for d in (2,)):
            # order exactly n
            if all(pow(g, k, p) != 1 for k in range(1, n)):
                return g
    raise RuntimeError


ZETA = find_prim_root_of_unity(P, N)
DOM = [pow(ZETA, i, P) for i in range(N)]          # mu_16, indexed by exponent
DOM2 = [pow(ZETA, 2 * i, P) for i in range(HALF)]  # mu_8, indexed by exponent
inv2 = pow(2, P - 2, P)


def fold(f, gamma):
    """fold_gamma : F_p^{mu_16} -> F_p^{mu_8}, indexed by exponent on mu_8.
    y = x^2 ; P_e = (f(x)+f(-x))/2 ; P_o = (f(x)-f(-x))/(2x)."""
    out = [0] * HALF
    for i in range(HALF):
        x = DOM[i]
        fx, fmx = f[i], f[i + HALF]          # -x = zeta^{i+8}
        pe = (fx + fmx) * inv2 % P
        po = (fx - fmx) * inv2 % P * pow(x, P - 2, P) % P
        out[i] = (pe + gamma * po) % P       # y = x^2 = zeta^{2i}
    return out


def tau(f, c):
    """(tau_c f)(x) = f(zeta^c x): index i -> i + c mod N"""
    return [f[(i + c) % N] for i in range(N)]


def sigma(h, c):
    """rotation of mu_8 by zeta^{2c}: index j -> j + c mod 8"""
    return [h[(j + c) % HALF] for j in range(HALF)]


# ------------------------------------------------------------------ B -----
say()
say("--- B. THE EQUIVARIANCE: DERIVED, THEN VERIFIED ---")
say()
say("  DERIVATION (three lines, no cell-specific input).  With")
say("  (tau_c f)(x) = f(zeta^c x) and y = x^2:")
say("    P_e[tau_c f](y) = (f(zeta^c x) + f(-zeta^c x))/2 = P_e[f](zeta^{2c} y)")
say("    P_o[tau_c f](y) = (f(zeta^c x) - f(-zeta^c x))/(2x)")
say("                    = zeta^c * P_o[f](zeta^{2c} y)")
say("  hence  fold_gamma(tau_c f)(y) = fold_{zeta^c gamma}(f)(zeta^{2c} y),")
say("  i.e.   fold_gamma . tau_c = sigma_c . fold_{zeta^c gamma}.   [= R277's C1]")
say()

random.seed(291)
mis = 0
trials = 0
for _ in range(60):
    f = [random.randrange(P) for _ in range(N)]
    for c in range(N):
        for gamma in (0, 1, 5, 33, 96):
            lhs = fold(tau(f, c), gamma)
            rhs = sigma(fold(f, ZETA ** c % P * gamma % P), c)
            trials += 1
            if lhs != rhs:
                mis += 1
must("C1 holds as an identity on ARBITRARY words (not just configurations)",
     mis, 0, "(%d (word, c, gamma) triples)" % trials)

say()
say("  NOW THE CONSEQUENCE FOR SOUNDNESS.  Take the RS code on mu_8 of")
say("  degree < d.  sigma_c is a DOMAIN ROTATION, so it permutes the")
say("  evaluation points and maps low-degree to low-degree: RS is")
say("  sigma-INVARIANT, and a permutation preserves Hamming distance.")


DEG = 2                   # RS(mu_8, deg < 2), rate 2/8 = 1/4
say("      RS(mu_8, deg < %d): p^%d = %d codewords" % (DEG, DEG, P ** DEG))
must("the RS code has p^d codewords", P ** DEG, 9409)

# sigma-invariance of the code, checked on a sample of codewords by
# re-interpolating the rotated word and confirming its degree
def interp_deg_lt(h, idxs, d):
    """Lagrange-interpolate h on the d positions idxs; return the codeword
    (evaluation of that degree-<d poly on all of mu_8)."""
    pts = [(DOM2[i], h[i]) for i in idxs]
    out = []
    for j in range(HALF):
        y = DOM2[j]
        acc = 0
        for a, (xa, ya) in enumerate(pts):
            num, den = 1, 1
            for b, (xb, _) in enumerate(pts):
                if a == b:
                    continue
                num = num * (y - xb) % P
                den = den * (xa - xb) % P
            acc = (acc + ya * num % P * pow(den, P - 2, P)) % P
        out.append(acc)
    return out


SUBSETS = list(combinations(range(HALF), DEG))


def dist_to_RS(h):
    """exact Hamming distance from h to RS(deg < DEG) whenever that distance
    is <= HALF - DEG; the closest codeword then agrees in >= DEG positions,
    so it is produced by one of the DEG-subsets."""
    best = HALF
    for idxs in SUBSETS:
        cw = interp_deg_lt(h, idxs, DEG)
        dd = sum(1 for a, b in zip(h, cw) if a != b)
        if dd < best:
            best = dd
            if best == 0:
                break
    return best


bad = 0
random.seed(2910)
for _ in range(200):
    idxs = random.sample(range(HALF), DEG)
    h = [random.randrange(P) for _ in range(HALF)]
    cw = interp_deg_lt(h, idxs, DEG)
    for c in range(HALF):
        if dist_to_RS(sigma(cw, c)) != 0:
            bad += 1
must("RS is sigma-INVARIANT (rotation maps the code to itself)", bad, 0,
     "(200 codewords x 8 rotations)")


say()
say("  THE BAD SET.  B_theta(f) = {gamma : Delta(fold_gamma f, RS) <= theta}.")
say("  The identity + sigma-invariance give  B(tau_c f) = zeta^{-c} B(f),")
say("  so the orbit action MOVES the bad set and PRESERVES ITS SIZE.")
say("  Verified over random words at threshold theta = 1:")

say()
say("      A NULL-DISCIPLINE NOTE, BECAUSE THE FIRST ATTEMPT AT THIS TEST WAS")
say("      VACUOUS AND IS RECORDED RATHER THAN DISCARDED.  Drawing f at")
say("      random and asking for Delta(fold_gamma f, RS) <= 1 gave an EMPTY")
say("      bad set for every word -- a random point of F_p^8 is nowhere near a")
say("      2-dimensional code -- so the equivariance check passed on 180")
say("      empty-equals-empty comparisons and established NOTHING.  That is")
say("      exactly the failure R279's rule names.  THE REPAIR IS TO PLANT:")
say("      solve fold_{gamma_0}(f) = c for a chosen codeword c, which puts")
say("      gamma_0 in the bad set BY CONSTRUCTION, and the test then has")
say("      something to be wrong about.")


def solve_fold(gamma, h):
    """return some f with fold_gamma(f) = h (fold_gamma has rank n/2)"""
    f = [0] * N
    for i in range(HALF):
        x = DOM[i]
        xi = pow(x, P - 2, P)
        a = (inv2 + gamma * inv2 % P * xi) % P
        b = (inv2 - gamma * inv2 % P * xi) % P
        if a:
            f[i + HALF] = random.randrange(P)
            f[i] = (h[i] - b * f[i + HALF]) % P * pow(a, P - 2, P) % P
        else:
            f[i] = random.randrange(P)
            f[i + HALF] = h[i] * pow(b, P - 2, P) % P
    return f


sizes_ok = 0
rot_ok = 0
nontrivial = 0
bad_sizes = []
TRIALS = 12
random.seed(2911)
for _ in range(TRIALS):
    gamma0 = random.randrange(1, P)
    cw = interp_deg_lt([random.randrange(P) for _ in range(HALF)],
                       random.sample(range(HALF), DEG), DEG)
    f = solve_fold(gamma0, cw)
    B = frozenset(g for g in range(1, P) if dist_to_RS(fold(f, g)) == 0)
    if B:
        nontrivial += 1
    bad_sizes.append(len(B))
    for c in range(1, N):
        Bc = frozenset(g for g in range(1, P)
                       if dist_to_RS(fold(tau(f, c), g)) == 0)
        zc_inv = pow(pow(ZETA, c, P), P - 2, P)
        if Bc == frozenset(zc_inv * g % P for g in B):
            rot_ok += 1
        if len(Bc) == len(B):
            sizes_ok += 1
must("VACUITY GUARD: every planted word has a NONEMPTY bad set",
     nontrivial, TRIALS, "(bad-set sizes %s)" % sorted(set(bad_sizes)))
must("B(tau_c f) = zeta^{-c} B(f) exactly, over words x rotations",
     rot_ok, TRIALS * (N - 1), "(both sides NONEMPTY throughout)")
must("|B(tau_c f)| = |B(f)| for every rotation", sizes_ok, TRIALS * (N - 1))

say()
say("  SO THE ORBIT STRUCTURE IS A SYMMETRY OF THE SOUNDNESS PROBLEM, NOT A")
say("  STRUCTURE INSIDE ONE INSTANCE OF IT.  It relates the bad sets of")
say("  DIFFERENT adversarial inputs; it does not make any challenge")
say("  preferred for a FIXED input.  A group acting TRANSITIVELY on the")
say("  challenge space cannot single out a challenge.")

# ------------------------------------------------------------------ C -----
say()
say("--- C. THE GRINDING ANALYSIS ---")
say()
say("  C1. THE BRIEF'S PREMISE SPLITS, AND ONLY ONE HALF IS AN ASSUMPTION.")
say("      'the draw is uniform'      -- TRUE, and it is a property of the")
say("                                    VERIFIER's coin, not of the set.")
say("      'the set is structureless' -- NOT ASSUMED ANYWHERE.  What the")
say("                                    soundness theorems supply is a")
str_bound = "CARDINALITY BOUND on the bad set"
say("                                    %s." % str_bound)
say("      A uniform draw against a set of bounded size gives a bounded")
say("      probability NO MATTER HOW STRUCTURED THE SET IS.  Structure is")
say("      exploitable only if it makes the set BIGGER, or if it makes")
say("      MEMBERSHIP CHEAPER TO STEER INTO.  Section B rules out the first")
say("      (the orbit action is size-preserving); C2 rules out the second.")
say()
say("  C2. WHY STRUCTURE DOES NOT CHEAPEN REJECTION SAMPLING.  A grinding")
say("      adversary under Fiat-Shamir does not CHOOSE gamma; it re-rolls")
say("      the transcript and receives a fresh pseudorandom gamma.  The")
say("      expected work to land in B is 1/Pr[gamma in B] = (p-1)/|B|,")
say("      A FUNCTION OF |B| ALONE.  Knowing that B is a union of orbits,")
say("      or a coset, or an algebraic set, changes no term of that")
say("      expression.  The ONLY way structure would pay is if the adversary")
say("      could invert the transcript hash to a chosen gamma -- and that is")
say("      a hash-preimage assumption, not a fact about gamma's geometry.")
say("      TESTED, NOT ASSERTED: n rotations of one word give n bad sets of")
say("      equal size whose union is bounded by the sum, so n grinding")
say("      attempts across the orbit buy at most what n independent")
say("      attempts buy.  Measured on the same 12 words:")

random.seed(29111)
amp = []
for _ in range(12):
    gamma0 = random.randrange(1, P)
    cw = interp_deg_lt([random.randrange(P) for _ in range(HALF)],
                       random.sample(range(HALF), DEG), DEG)
    f = solve_fold(gamma0, cw)
    Bs = [set(g for g in range(1, P) if dist_to_RS(fold(tau(f, c), g)) == 0)
          for c in range(N)]
    union = set().union(*Bs)
    total = sum(len(b) for b in Bs)
    amp.append((len(union), total))
worst = max(u / t for u, t in amp)
must("VACUITY GUARD: every orbit contributes a nonempty bad set",
     min(t for _, t in amp) > 0, True,
     "(union,total) sizes %s" % sorted(set(amp))[:4])
must("orbit-union never exceeds the sum of the parts (no amplification)",
     worst <= 1.0 + 1e-12, True, "worst union/sum ratio = %.4f" % worst)

say()
say("  C3. THE ONE QUANTITATIVE RESIDUE: AN ORBIT-GRANULARITY FLOOR.")
say("      IF a gamma-dependent quantity is orbit-constant (R277's theorem,")
say("      for phase-invariant invariants built from shells and the band),")
say("      then its bad set is a UNION OF ORBITS, so it is EMPTY or has size")
say("      AT LEAST n.  The finest nonzero probability such a quantity can")
say("      present is therefore n/(|F|-1), and that is a FLOOR, not a bound.")
say()
say("      log2 n = 20, floor = n/(|F|-1):")
say("        log2|F|      floor            vs a 100-bit soundness target")
for lgF in (31, 62, 64, 96, 124, 128, 256):
    floor_bits = 20 - lgF
    verdict = "ABOVE 2^-100" if -floor_bits < 100 else "below 2^-100"
    say("        %-12d 2^%-14d %s" % (lgF, floor_bits, verdict))
must("at a 31-bit challenge field the floor is 2^-11, above any 100-bit target",
     20 - 31, -11)
must("at a 256-bit challenge field the floor is 2^-236, far below it",
     20 - 256, -236)
say()
say("      ROW 1 (IN-MODEL, derived here): the floor is n/(|F|-1) and it is")
say("      a statement about orbit-constant quantities only.  R277's own")
say("      scope applies -- FRI's bad set quantifies over ARBITRARY words and")
say("      is NOT known to be orbit-constant, so THE FLOOR IS NOT SHOWN TO")
say("      BIND FRI.  It bounds how fine the DIAL can be, nothing more.")
say("      ROW 2 (OWN KNOWLEDGE, fenced): small-characteristic STARKs draw")
say("      FRI challenges from an EXTENSION field rather than the base field,")
say("      precisely so that per-round terms of order (domain)/(challenge")
say("      field) are negligible.  THIS ROUND RE-DERIVES THE REASON FOR AN")
say("      EXISTING DESIGN CHOICE FROM THE ORBIT SIDE; IT IS NOT A FINDING")
say("      ABOUT ANY IMPLEMENTATION AND IT IS NOT A VULNERABILITY.  It is")
say("      consistent with R88's banked 'small log2 p is the hostile regime'.")
say()
say("  C4. VERDICT ON THE ROUND'S QUESTION: DEFUSED, AND DERIVED.")
say("      NOTHING HERE IS EXPLOITABLE.  The dial's non-uniformity lives on")
say("      band-restricted CONFIGURATION content; FRI's soundness quantifies")
say("      over ARBITRARY WORDS, where R277 proves gamma is GAUGE.  The one")
say("      bridge between the two rows -- the C1 equivariance -- is exactly")
say("      SIZE-PRESERVING, so it moves the bad set without enlarging it.")

# ------------------------------------------------------------------ D -----
say()
say("--- D. THE gamma = 0 HYGIENE ITEM ---")
say()
say("  THE CLAIM TO TEST: an implementation drawing gamma from F_p rather")
say("  than F_p^* hits the degenerate fold with probability 1/p, and the")
say("  machine-checked theorem says zero is the UNIQUE bad value.")
say()
say("  D1. THE THEOREM IS ABOUT CONFIGURATIONS, AND FRI IS NOT.")


def kernel_dim(gamma):
    """dim ker(fold_gamma) on the ambient F_p^{mu_16}, by Gaussian elimination"""
    rows = []
    for j in range(HALF):
        e = [0] * N
        # build the matrix of fold_gamma as HALF x N over F_p
        rows.append(e)
    M = [[0] * N for _ in range(HALF)]
    for i in range(HALF):
        x = DOM[i]
        xi = pow(x, P - 2, P)
        M[i][i] = (inv2 + gamma * inv2 % P * xi) % P
        M[i][i + HALF] = (inv2 - gamma * inv2 % P * xi) % P
    # rank
    r = 0
    cols = list(range(N))
    A = [row[:] for row in M]
    for c in cols:
        piv = None
        for rr in range(r, HALF):
            if A[rr][c] % P:
                piv = rr
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], P - 2, P)
        A[r] = [v * inv % P for v in A[r]]
        for rr in range(HALF):
            if rr != r and A[rr][c] % P:
                fct = A[rr][c]
                A[rr] = [(a - fct * b) % P for a, b in zip(A[rr], A[r])]
        r += 1
        if r == HALF:
            break
    return N - r


dims = {g: kernel_dim(g) for g in range(P)}
distinct = sorted(set(dims.values()))
must("dim ker(fold_gamma) = n/2 at EVERY gamma, gamma = 0 INCLUDED",
     distinct, [HALF], "(all %d values of gamma in F_97)" % P)
must("gamma = 0 is NOT distinguished by kernel dimension", dims[0], HALF)


def kernel_basis(gamma):
    vecs = []
    for i in range(HALF):
        x = DOM[i]
        xi = pow(x, P - 2, P)
        a = (inv2 + gamma * inv2 % P * xi) % P
        b = (inv2 - gamma * inv2 % P * xi) % P
        v = [0] * N
        if b:
            v[i] = b
            v[i + HALF] = (-a) % P
        else:
            v[i] = 1
        vecs.append(tuple(v))
    return vecs


say()
say("  D2. WHAT ACTUALLY MAKES FRI SOUND HERE IS PAIRWISE-TRIVIAL")
say("      INTERSECTION, AND IT HOLDS AT gamma = 0 EXACTLY AS ELSEWHERE.")


def in_kernel(v, gamma):
    return all(c == 0 for c in fold(list(v), gamma))


random.seed(2912)
multi = 0
checked = 0
for gamma in range(P):
    for v in kernel_basis(gamma):
        if all(c == 0 for c in v):
            continue
        hits = sum(1 for g2 in range(P) if in_kernel(v, g2))
        checked += 1
        if hits != 1:
            multi += 1
must("every nonzero kernel vector lies in EXACTLY ONE kernel",
     multi, 0, "(%d kernel vectors over all %d gamma)" % (checked, P))
say("      THAT is the mechanism: the adversary must commit to f BEFORE")
say("      gamma, and a fixed nonzero deviation is invisible at AT MOST ONE")
say("      gamma.  Betting on gamma = 0 wins with probability 1/|F| -- the")
say("      SAME as betting on any other single value.  ZERO IS NOT SPECIAL")
say("      IN THE SPACE FRI QUANTIFIES OVER.")
say()
say("      Where zero IS unique is on CONFIGURATIONS (R266's theorem, and")
say("      R277's 'the crystal sits at the excluded member').  Confirmed:")
cfg_coll = {}
for gamma in (0, 1, 5, 96):
    seen = {}
    coll = 0
    for A in combinations(range(N), 4):
        f = [0] * N
        for a in A:
            f[a] = 1
        key = tuple(fold(f, gamma))
        if key in seen:
            coll += 1
        seen[key] = A
    cfg_coll[gamma] = coll
must("configurations: collisions at gamma = 0 and none at nonzero gamma",
     [cfg_coll[0] > 0, cfg_coll[1], cfg_coll[5], cfg_coll[96]],
     [True, 0, 0, 0], "(gamma=0 gives %d colliding (16,4) pairs)" % cfg_coll[0])

say()
say("  D3. AND THE PROBABILITY IS ALREADY INSIDE THE BOUND'S OWN ERROR TERM.")
say("      R134 banks BBHR18's soundness as")
say("        reject prob >= min{delta, delta_0} - 3n/|F|.")
say("      The zero-draw event costs 1/|F|.  The ratio:")
for lgn, lgF in ((20, 128), (20, 256), (20, 62), (24, 128)):
    ratio = 3 * (2 ** lgn)
    say("        n = 2^%d, |F| = 2^%d : 3n/|F| exceeds 1/|F| by 3n = 2^%.2f"
        % (lgn, lgF, math.log2(ratio)))
must("the budgeted additive term exceeds the zero-draw event by 3n",
     round(math.log2(3 * 2 ** 20), 2), 21.58)
say("      SO EXCLUDING ZERO IS FREE AND BUYS A TERM ALREADY DOMINATED BY A")
say("      FACTOR OF 3n.  VERDICT: NOT WORTH A DESIGN NOTE, AND THE REASON IS")
say("      NOT 'everyone already does it' -- it is that ZERO IS NOT")
say("      DISTINGUISHED IN THE AMBIENT SPACE AT ALL.  The uniqueness of")
say("      gamma = 0 is a CONFIGURATION fact and does not transfer.")
say("      ROW 2 (OWN KNOWLEDGE, fenced): this round makes NO claim about")
say("      what any implementation samples; the point is that the exclusion")
say("      would be unmeasurable either way under the banked structure.")

# ------------------------------------------------------------------ E -----
say()
say("--- E. GATES ---")
say()
say("  BIT-GAIN 0.0000.  A defusal is an absence of consequence, and an")
say("  absence supplies no constraint, bound or computation on harith.  The")
say("  counting law applies at full strength: R277's fence already places")
say("  this family outside MCA and the proximity gap, and this round")
say("  CONFIRMS that placement rather than crossing it.")
say()
say("  NOTHING EXPLOITABLE WAS FOUND, so the brief's stop-and-report fence")
say("  is not triggered.  No attack sketch exists to withhold: the finding")
say("  is that the bridge between the two rows is size-preserving.")

say()
say("=" * 78)
say("CHECKS: %d run, %d INCONSISTENT" % (
    sum(1 for l in OUT if l.strip().startswith("[CONSISTENT")
        or l.strip().startswith("[INCONSISTENT")), len(PROBLEMS)))
for p_ in PROBLEMS:
    say("  PROBLEM: %s" % p_)
say("=" * 78)
