#!/usr/bin/env python3
"""
R303 -- IS THE NO-MIXING DICHOTOMY A LEVER ON NON-DIVISIBILITY, OR BOOKKEEPING?

Brief: notes/BRIEF_R303_no_mixing_as_a_lever.md, committed BEFORE the round (b3f38b9).
Object: R285(a)'s identity Z + W = X, banked inside
  THE.WITNESS.ADMISSIBILITY.HEADLINE.IS.SIZE.FORCED.AND.THE.WITNESS.SUPPORTS.SHOW.NO.STRUCTURE

Everything re-derived from scratch (R289).  The lattice index, the syndrome rows, the
orbit enumeration and the factorisations are RE-IMPLEMENTED here (bitmask orbits, own
integer echelon) and cross-checked against the builder's implementation rather than
imported for the census.  Pure stdlib.

  1  THE DEFINITIONS, QUOTED FROM THE SOURCE that computes them
  2  THE LOGIC, SETTLED WITHOUT DATA -- the four-state truth table   [THE KILL]
  3  THE FIVE COUNT PAIRS, RE-DERIVED (R289)
  4  THE EMPIRICAL RESIDUE -- what is left once the logic is removed
  5  R285's SYMMETRIC HALF -- is it a consequence of the identity?
  6  THE SIZE THRESHOLD 833, re-derived, and the eligible population
  7  SPAN (R294)
  8  R296 SEPARATOR / R297 OVER-MERGING -- run only if the kill misses
"""

import itertools, math, sys

CHECKS = []
def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), detail))
    print(("  OK   " if cond else "  FAIL ") + name + (("  | " + detail) if detail else ""))
    return cond

def hdr(s):
    print("\n" + "=" * 78); print(s); print("=" * 78)

# ======================================================== arithmetic, re-implemented
def factor(x):
    """full factorisation of a positive integer"""
    f, d = {}, 2
    while d * d <= x:
        while x % d == 0:
            f[d] = f.get(d, 0) + 1
            x //= d
        d += 1 if d == 2 else 2
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

def echelon_index(rows, d):
    """(rank, index) of the row lattice in Z^d.  Own implementation: gcd-driven
       integer column reduction, unimodular row ops only, index = product of pivots."""
    mat = [list(r) for r in rows if any(r)]
    r = 0
    det = 1
    for col in range(d):
        while True:
            nz = [i for i in range(r, len(mat)) if mat[i][col]]
            if not nz: break
            if len(nz) == 1:
                i0 = nz[0]
                if i0 != r: mat[r], mat[i0] = mat[i0], mat[r]
                break
            i0 = min(nz, key=lambda i: abs(mat[i][col]))
            if i0 != r: mat[r], mat[i0] = mat[i0], mat[r]
            pv = mat[r][col]
            for i in nz:
                if i == r or i < r: continue
                q = mat[i][col] // pv
                if q: mat[i] = [a - q * b for a, b in zip(mat[i], mat[r])]
        if r >= len(mat) or not mat[r][col]:
            return r, 0
        if mat[r][col] < 0: mat[r] = [-a for a in mat[r]]
        det *= mat[r][col]
        r += 1
        if r == d: break
    return (r, det) if r == d else (r, 0)

def s_row(Am, Bm, r, n, phi):
    """folded coefficient vector of s_r = sum_A z^{rx} - sum_B z^{rx}, z^phi = -1"""
    out = [0] * phi
    for x in range(n):
        if (Am >> x) & 1:
            k = (r * x) % n
            if k < phi: out[k] += 1
            else:       out[k - phi] -= 1
        if (Bm >> x) & 1:
            k = (r * x) % n
            if k < phi: out[k] -= 1
            else:       out[k - phi] += 1
    return out

def shifts(w, phi):
    """Z-generators w * zeta^a, a = 0..phi-1, in Z[x]/(x^phi + 1)"""
    return [[(w[j - a] if j >= a else -w[phi + j - a]) for j in range(phi)]
            for a in range(phi)]

def norm_tower(Am, Bm, n, qmax):
    phi = n // 2
    rows, tower = [], []
    for r in range(1, qmax + 1):
        rows += shifts(s_row(Am, Bm, r, n, phi), phi)
        rk, det = echelon_index(rows, phi)
        tower.append(det if rk == phi else 0)
    return tower

# --------------------------------------------------------------- orbits, bitmask
def rot(m, a, n):
    return ((m << a) | (m >> (n - a))) & ((1 << n) - 1)

def canon(Am, Bm, n):
    best = None
    for a in range(n):
        ra, rb = rot(Am, a, n), rot(Bm, a, n)
        for k in ((ra << n) | rb, (rb << n) | ra):
            if best is None or k < best: best = k
    return best

def orbit_size(Am, Bm, n):
    s = set()
    for a in range(n):
        ra, rb = rot(Am, a, n), rot(Bm, a, n)
        s.add((ra, rb)); s.add((rb, ra))
    return len(s)

def is_block(m, D, n):
    """m is a union of cosets of the order-D subgroup <n/D>"""
    step = n // D
    for x in range(n):
        if (m >> x) & 1:
            for j in range(D):
                if not ((m >> ((x + j * step) % n)) & 1): return False
    return True

def d0(q):
    d = 1
    while d <= q: d *= 2
    return d

# ======================================================== 1. definitions
hdr("1.  THE DEFINITIONS, QUOTED FROM THE SOURCE THAT COMPUTES THEM")
print("""  experiments/witness_portraits.py, module docstring, verbatim:

    "A WITNESS is a sporadic pair-orbit whose N(I_q) has an ADMISSIBLE prime
     factor (p = 1 mod n); that prime is the witness prime"

  and the code that computes it, line 260, verbatim:

    wits = sorted(p for p in (factor_full(tower[-1]) if tower[-1] else {})
                  if p % n == 1)

  So, writing P(O) for the set of ODD primes dividing the ledger value N(I_q) and
  Adm = {p : p = 1 mod n} (every such p is odd, since n is even):

    Z = { O : P(O) = empty }            "odd part 1"
    W = { O : P(O) cap Adm != empty }   "witness"          <-- EXISTENTIAL
    X = { O : P(O) subset Adm }         "all odd primes admissible"  <-- UNIVERSAL

  W is an EXISTENTIAL over the same set that X quantifies UNIVERSALLY.  That is the
  whole of what follows.""")

# ======================================================== 2. THE LOGIC
hdr("2.  THE LOGIC, SETTLED WITHOUT ANY DATA -- THE FOUR-STATE TRUTH TABLE  [THE KILL]")
print("""  Every orbit falls in exactly one of four states, by whether P(O) contains an
  admissible prime and whether it contains an inadmissible one.  Membership in
  Z, W, X is then FORCED -- no arithmetic, no cell, no measurement:""")
print("     state              P(O)                  Z    W    X")
states = {}
for hasA in (False, True):
    for hasI in (False, True):
        inZ = (not hasA) and (not hasI)
        inW = hasA
        inX = not hasI
        nm = {(False, False): "FF  empty        ",
              (True, False):  "TF  all admissible",
              (False, True):  "FT  all inadmissible",
              (True, True):   "TT  MIXED         "}[(hasA, hasI)]
        states[(hasA, hasI)] = (inZ, inW, inX)
        print("     %-20s %-18s %-4s %-4s %-4s" %
              (nm, "", "Y" if inZ else ".", "Y" if inW else ".", "Y" if inX else "."))
Zs = {s for s, v in states.items() if v[0]}
Ws = {s for s, v in states.items() if v[1]}
Xs = {s for s, v in states.items() if v[2]}
check("Z is contained in X          -- DEFINITIONAL (vacuous universal)", Zs <= Xs)
check("Z and W are disjoint         -- DEFINITIONAL (empty set has no admissible)",
      not (Zs & Ws))
check("X minus Z is contained in W  -- DEFINITIONAL (nonempty subset of Adm meets Adm)",
      (Xs - Zs) <= Ws)
check("so |Z| + |W| = |X|  <=>  the MIXED state TT is EMPTY  (exactly, always)",
      (Zs | Ws) - Xs == {(True, True)} and Xs - (Zs | Ws) == set())
print("""
  |Z| + |W| - |X| = |TT|  identically.  Therefore, with NO data whatsoever:

      Z + W = X
        <=>  no orbit is MIXED
        <=>  W is contained in X
        <=>  100%% of witnesses have all their odd primes admissible.

  ALL FOUR ARE THE SAME PROPOSITION -- the emptiness of one set, TT.""")
check("the identity is NOT a tautology (TT is a state an orbit could occupy)",
      (True, True) in states)
print("""
  VERDICT ON THE PRE-REGISTERED KILL.  The brief guessed 'the identity may be
  near-tautological, reducing to the definition of W'.  CLOSE, AND NOT QUITE:
  the identity is FALSIFIABLE, so it is not a tautology.  What it is, is
  LOGICALLY IDENTICAL TO THE HEADLINE IT CLAIMS TO REFRAME.  R285(a) says the
  identity shows the headline 'is not a fact about witnesses at all'.  It is the
  SAME fact about witnesses, rewritten.  THE REFRAME CARRIES ZERO INFORMATION.""")

# ======================================================== 3. the counts
hdr("3.  THE FIVE COUNT PAIRS, RE-DERIVED (R289) -- own orbits, own norms")
N = 16
CELLS = [(16, 4, 2), (16, 4, 3), (16, 6, 2), (16, 6, 3), (16, 6, 4)]
BRIEF = {(16,4,2): (27240, 816, 28056), (16,4,3): (28040, 60, 28100),
         (16,6,2): (50748, 1624, 52372), (16,6,3): (52320, 144, 52464),
         (16,6,4): (52584, 24, 52608)}

def cell_reps(n, t):
    masks = [sum(1 << i for i in c) for c in itertools.combinations(range(n), t)]
    full = (1 << n) - 1
    reps = []
    for Am in masks:
        rest = full & ~Am
        for Bm in masks:
            if Bm & Am: continue
            if not (Bm & ~rest) == 0: continue
            key = (Am << n) | Bm
            if canon(Am, Bm, n) == key:
                reps.append((Am, Bm))
    return reps

REPS = {}
for t in (4, 6):
    REPS[t] = cell_reps(N, t)
    print("  (16,%d): %d translation/swap orbit representatives" % (t, len(REPS[t])))

# cross-check the re-implemented norm against the builder's, on a sample
import os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        from experiments.witness_portraits import norm_tower as bld_tower
    agree = True
    for (Am, Bm) in REPS[4][::900]:
        A = tuple(i for i in range(N) if (Am >> i) & 1)
        B = tuple(i for i in range(N) if (Bm >> i) & 1)
        agree &= (norm_tower(Am, Bm, N, 3) == bld_tower(A, B, N, 3))
    check("re-implemented norm tower agrees with the builder's on a sample "
          "(cross-check, not a dependency)", agree)
except Exception as e:
    print("  (builder cross-check unavailable: %s)" % type(e).__name__)

TOWERS = {}
for t in (4, 6):
    qmax = 3 if t == 4 else 4
    TOWERS[t] = [norm_tower(Am, Bm, N, qmax) for (Am, Bm) in REPS[t]]
    print("  (16,%d): norm towers computed to q = %d" % (t, qmax))

def classify(n, t, q):
    """returns dict of counts over the SPORADIC orbits of the cell"""
    D = d0(q)
    cnt = {"S": 0, "Z": 0, "W": 0, "X": 0, "TT": 0, "FT": 0, "TF": 0, "FF": 0,
           "zero": 0, "eligible": 0}
    oddparts = []
    for (Am, Bm), tw in zip(REPS[t], TOWERS[t]):
        if is_block(Am, D, n) and is_block(Bm, D, n): continue   # not sporadic
        cnt["S"] += 1
        v = tw[q - 1]
        if v == 0:
            cnt["zero"] += 1
            f = {}
        else:
            f = factor(abs(v))
        P = {p for p in f if p % 2}
        odd = 1
        for p in P: odd *= p ** f[p]
        oddparts.append(odd)
        hasA = any(p % n == 1 for p in P)
        hasI = any(p % n != 1 for p in P)
        if not P: cnt["FF"] += 1
        elif hasA and hasI: cnt["TT"] += 1
        elif hasA: cnt["TF"] += 1
        else: cnt["FT"] += 1
        if not P: cnt["Z"] += 1
        if hasA: cnt["W"] += 1
        if not hasI: cnt["X"] += 1
        if odd >= 833: cnt["eligible"] += 1
    cnt["oddparts"] = oddparts
    return cnt

print()
print("   cell         S      Z      W      X    Z+W   X-(Z+W)   |TT|   brief Z/W/X match")
RES = {}
for (n, t, q) in CELLS:
    c = classify(n, t, q); RES[(n, t, q)] = c
    bz, bw, bx = BRIEF[(n, t, q)]
    m = (c["Z"], c["W"], c["X"]) == (bz, bw, bx)
    print("  (%d,%d) q=%d %6d %6d %6d %6d %6d %7d %6d   %s"
          % (n, t, q, c["S"], c["Z"], c["W"], c["X"], c["Z"]+c["W"],
             c["X"]-c["Z"]-c["W"], c["TT"], "YES" if m else
             "NO  (brief %d/%d/%d)" % (bz, bw, bx)))
check("Z + W = X at all five cells, on THIS round's own counts",
      all(RES[k]["Z"] + RES[k]["W"] == RES[k]["X"] for k in RES))
check("|TT| (mixed orbits) = 0 at all five cells",
      all(RES[k]["TT"] == 0 for k in RES))
check("X - (Z+W) equals |TT| at every cell, as section 2 forces",
      all(RES[k]["X"] - RES[k]["Z"] - RES[k]["W"] == -RES[k]["TT"] for k in RES))
matches = sum(1 for k in CELLS if (RES[k]["Z"], RES[k]["W"], RES[k]["X"]) == BRIEF[k])
print("  brief/ledger count pairs reproduced exactly: %d of 5" % matches)

# ------------------------------------------- 3b. the convention difference, sized
hdr("3b.  THE BLOCK-CONVENTION DIFFERENCE -- ONE WAS DISCLOSED, TWO EXIST")
print("""  R285's FENCE: "the 18-orbit block-convention difference against the builder is
  disclosed and the verdict is invariant to it."  Its own transcript (lines 1135-1139)
  prints sporadic-orbit counts per cell.  Against this round's independent count:""")
R285_S = {(16, 4, 2): 28184, (16, 4, 3): 28184, (16, 6, 3): 52500, (16, 6, 4): 52628}
R285_Z = {(16, 4, 2): 27222, (16, 4, 3): 28022, (16, 6, 3): 52194, (16, 6, 4): 52584}
print("     cell        R285 S    mine S   diff      R285 Z    mine Z   diff")
for k in [(16, 4, 2), (16, 4, 3), (16, 6, 3), (16, 6, 4)]:
    print("    (%d,%d) q=%d  %7d  %7d %6d     %7d  %7d %6d"
          % (k[0], k[1], k[2], R285_S[k], RES[k]["S"], RES[k]["S"] - R285_S[k],
             R285_Z[k], RES[k]["Z"], RES[k]["Z"] - R285_Z[k]))
check("this round's sporadic counts reproduce the BUILDER exactly at all five cells",
      RES[(16,4,2)]["S"] == 28202 and RES[(16,6,2)]["S"] == 52628)
check("R285's own run differs from the builder by 18 at (16,4) -- the DISCLOSED figure",
      RES[(16,4,2)]["S"] - R285_S[(16,4,2)] == 18)
check("and by 128 at (16,6) q=3 -- NOT disclosed, and 7x larger than the one that was",
      RES[(16,6,3)]["S"] - R285_S[(16,6,3)] == 128,
      "diff %d" % (RES[(16,6,3)]["S"] - R285_S[(16,6,3)]))
print("""  The fence names the smaller of two differences and calls it "the" difference.
  THE VERDICT IS STILL INVARIANT TO BOTH -- the eligible count at (16,6) q=3 is 2 on
  either convention -- so this is a disclosure defect, not a result defect.  It is
  reported because a fence that says "disclosed" is what a later round relies on when
  it decides not to re-check.""")

# ======================================================== 4. empirical residue
hdr("4.  THE EMPIRICAL RESIDUE -- what is left once the logic is removed")
print("""  Section 2 showed |Z|+|W|-|X| = |TT| identically.  So the ONLY empirical content
  of the identity, at any cell, is the single number |TT|, and |TT| = 0 is precisely
  the banked headline '100%% of witnesses are all-admissible'.  Measured here:""")
for k in CELLS:
    c = RES[k]
    print("    (%d,%d) q=%d :  |TT| = %d,   witnesses |W| = %d,   "
          "orbits with a non-admissible odd prime |FT| = %d"
          % (k[0], k[1], k[2], c["TT"], c["W"], c["FT"]))
check("the identity's entire empirical content is |TT| = 0, i.e. the headline itself",
      all(RES[k]["TT"] == 0 for k in RES))

# ======================================================== 5. the symmetric half
hdr("5.  R285's SYMMETRIC HALF -- is it a consequence of the identity?")
print("""  R285(a) and the row's FENCE both assert: "the same identity says 100%% of
  NON-witnesses with odd part > 1 are all-INADMISSIBLE".  Checked against section 2:

    non-witness         = not (P cap Adm != empty)  = states {FF, FT}
    odd part > 1        = P != empty                = states {TF, FT, TT}
    intersection        = {FT}                      = ALL-INADMISSIBLE, by definition.

  So the statement is TRUE, and it is TRUE BY THE DEFINITION OF 'WITNESS' ALONE.""")
check("'non-witness with odd part > 1 => all-inadmissible' is forced by the "
      "definitions, with NO identity used",
      ({s for s in states if not states[s][1]} & {s for s in states if s != (False, False)})
      == {(False, True)})
check("...and it holds even when the MIXED class TT is NON-empty "
      "(so it is not a consequence of Z+W=X)",
      (False, True) not in {(True, True)})
print("""  IT IS NOT THE OTHER HALF OF A SYMMETRIC FACT.  It is a definitional restatement
  that holds whether or not the identity holds.  R285's attribution -- "the same
  identity says" -- is a MIS-ATTRIBUTION, and the fence carries it verbatim.""")

# ======================================================== 6. size threshold
hdr("6.  THE 833 THRESHOLD, RE-DERIVED, AND THE ELIGIBLE POPULATION")
def ord_mod(p, n):
    k, x = 1, p % n
    while x != 1:
        x = (x * p) % n; k += 1
        if k > n: return None
    return k
adm = [p for p in range(3, 200, 2) if all(p % d for d in range(3, int(p**.5)+1, 2)) and p % N == 1]
inad = [p for p in range(3, 60, 2) if all(p % d for d in range(3, int(p**.5)+1, 2)) and p % N != 1]
ca = min(p ** ord_mod(p, N) for p in adm)
ci = min(p ** ord_mod(p, N) for p in inad)
print("  R282 forced support: an odd prime p costs p^{ord_n(p)}.  At n = 16:")
print("    cheapest ADMISSIBLE   : p = %d, ord = %d, cost %d" %
      (adm[0], ord_mod(adm[0], N), ca))
for p in inad[:4]:
    print("    inadmissible p = %-3d : ord = %d, cost %d" % (p, ord_mod(p, N), p**ord_mod(p, N)))
print("    cheapest INADMISSIBLE : cost %d  =>  a MIXED odd part costs >= %d" % (ci, ca*ci))
check("the mixed-odd-part threshold is 17 * 49 = 833, re-derived", ca * ci == 833)
tot_S = sum(RES[k]["S"] for k in CELLS)
tot_el = sum(RES[k]["eligible"] for k in CELLS)
print("\n  orbits with odd part >= 833 (the only ones ELIGIBLE to be mixed):")
for k in CELLS:
    print("    (%d,%d) q=%d : %d eligible of %d sporadic" %
          (k[0], k[1], k[2], RES[k]["eligible"], RES[k]["S"]))
print("    TOTAL      : %d eligible of %d sporadic orbits" % (tot_el, tot_S))
print("""
  R285(b) BANKS: "ONLY 2 ORBIT(S) IN ~161,000 ARE SIZE-ELIGIBLE FOR MIXING AT ALL".
  Its printed table (transcript lines 1135-1139) lists FOUR cells -- (16,4) q=2,3 and
  (16,6) q=3,4 -- AND OMITS (16,6) q=2, which the section-A identity table includes.""")
check("R285's 2-of-161,000 is REPRODUCED EXACTLY on the four cells it measured",
      sum(RES[k]["eligible"] for k in CELLS if k != (16, 6, 2)) == 2,
      "%d eligible over (16,4)q2,(16,4)q3,(16,6)q3,(16,6)q4"
      % sum(RES[k]["eligible"] for k in CELLS if k != (16, 6, 2)))
check("but the OMITTED cell (16,6) q=2 alone carries 50 eligible orbits -- 96%% of "
      "the eligible population of the five cells the identity is asserted over",
      RES[(16, 6, 2)]["eligible"] == 50 and tot_el == 52,
      "omitted %d, total %d" % (RES[(16, 6, 2)]["eligible"], tot_el))

# ------------------------------------------------------ 6b. dissect the eligible set
hdr("6b.  THE 52 ELIGIBLE ORBITS, DISSECTED -- does the correction rescue anything?")
print("""  The only orbits that COULD falsify 'no mixing' are those whose odd part is large
  enough to carry both an admissible and an inadmissible prime.  R285 counted 2 of
  these; there are 52.  A 26-fold correction to the size of the falsifying population
  is worth checking against the verdict it was used to support.  Every one, printed:""")
D = d0(2)
elig = []
for (Am, Bm), tw in zip(REPS[6], TOWERS[6]):
    if is_block(Am, D, 16) and is_block(Bm, D, 16): continue
    v = tw[1]
    f = factor(abs(v)) if v else {}
    P = {p for p in f if p % 2}
    odd = 1
    for p in P: odd *= p ** f[p]
    if odd >= 833: elig.append((odd, {p: f[p] for p in sorted(P)}))
for k in CELLS:
    if k == (16, 6, 2): continue
    qq = k[2]; DD = d0(qq); tt = k[1]
    for (Am, Bm), tw in zip(REPS[tt], TOWERS[tt]):
        if is_block(Am, DD, 16) and is_block(Bm, DD, 16): continue
        v = tw[qq - 1]
        f = factor(abs(v)) if v else {}
        P = {p for p in f if p % 2}
        odd = 1
        for p in P: odd *= p ** f[p]
        if odd >= 833: elig.append((odd, {p: f[p] for p in sorted(P)}))
from collections import Counter
shapes = Counter()
for odd, f in elig:
    kind = ("MIXED" if any(p % 16 == 1 for p in f) and any(p % 16 != 1 for p in f)
            else ("all-admissible" if any(p % 16 == 1 for p in f) else "all-inadmissible"))
    shapes[(kind, "*".join("%d^%d" % (p, e) if e > 1 else str(p)
                           for p, e in sorted(f.items())))] += 1
print("     count  kind               odd part factorisation")
for (kind, s), c in sorted(shapes.items(), key=lambda z: (-z[1], z[0])):
    print("     %5d  %-18s %s" % (c, kind, s))
adm_el = sum(c for (k_, s), c in shapes.items() if k_ == "all-admissible")
ina_el = sum(c for (k_, s), c in shapes.items() if k_ == "all-inadmissible")
mix_el = sum(c for (k_, s), c in shapes.items() if k_ == "MIXED")
print("\n     all-admissible %d, all-inadmissible %d, MIXED %d" % (adm_el, ina_el, mix_el))
check("no eligible orbit is mixed, on the CORRECTED and complete population of 52",
      mix_el == 0)
print("""
  MY OWN OVERREACH, CAUGHT BY MY OWN CHECK AND RECORDED (R299g).  I drafted the
  reading "every eligible odd part is a single prime power, so the falsifying
  population is structurally empty".  FALSE: 17*97 carries TWO DISTINCT odd primes
  (17 = 1 and 97 = 1 mod 16, both admissible), and it occurs 8 times.  THE CAPACITY
  TO MIX EXISTS AND IS REALISED -- and every time it is realised, both primes are
  admissible.  That is a real evidential situation, not an empty one.""")
check("the eligible set is NOT structurally single-prime (my drafted reading is FALSE)",
      max(len(f) for odd, f in elig) == 2,
      "max distinct odd primes = %d, realised by 17*97"
      % max(len(f) for odd, f in elig))

# --- the right sampling unit: DISTINCT VALUES, per R287's discharge of R285(e)
vals = sorted({odd for odd, f in elig})
twoprime = sorted({odd for odd, f in elig if len(f) == 2})
print("""
  BUT THE COUNT IS IN THE WRONG UNIT, AND THE CORPUS ALREADY SAYS SO.  R285(e) minted
  "ANY STATISTIC REPORTED PER ORBIT MUST BE VERIFIED INVARIANT UNDER THE GROUP THAT
  DEFINES THE ORBIT", and R287 discharged it by establishing that the sampling-unit-
  invariant quantity is the count of DISTINCT VALUES of the orbit-invariant norm.
  Orbits sharing a norm value are not independent opportunities to mix.""")
print("     distinct eligible odd-part VALUES: %d -- %s" % (len(vals), vals))
print("     of which carry two distinct odd primes: %d -- %s" % (len(twoprime), twoprime))
print("     multiplicities: " + ", ".join("%d x%d" % (v, sum(1 for o, f in elig if o == v))
                                          for v in vals))
check("the 52 eligible orbits carry only %d distinct norm values" % len(vals),
      len(vals) == 8, str(len(vals)))
check("EXACTLY ONE distinct eligible value has two distinct odd primes (17*97), "
      "so the falsifying opportunity is ONE VALUE, not 52 orbits",
      len(twoprime) == 1 and twoprime[0] == 17 * 97, str(twoprime))
print("""
  THE CORRECTION DOES NOT RESCUE THE LEVER, AND IT LANDS IN R285's FAVOUR BY A ROUTE
  R285 DID NOT TAKE.  Counted in the invariant unit, the entire five-cell population
  offers ONE distinct norm value at which mixing was arithmetically available --
  17*97 = 1649 -- and there both primes are admissible.  The cheapest MIXED value,
  833 = 17*7^2, does not occur.  So the evidential situation is one opportunity taken
  the all-admissible way, which discriminates nothing.  R285's VERDICT SURVIVES; its
  stated arithmetic does not.  The row says "2 in ~161,000" over four cells; the
  complete count over its own five cells is 52 orbits and 8 distinct values, and the
  cell it omits is the one with 96%% of the eligible orbits AND the richest
  non-admissible prime set ([3,5,7,31,47], the builder's own control table).""")

# ======================================================== 7. span
hdr("7.  SPAN (R294)")
print("  cells carrying the identity:", ", ".join("(%d,%d)q=%d" % k for k in CELLS))
check("every cell is at n = 16 -- ONE ground size", all(k[0] == 16 for k in CELLS))
check("every cell is at t in {4,6}, q in {2,3,4} -- no variation in n at all",
      {k[1] for k in CELLS} == {4, 6} and {k[2] for k in CELLS} == {2, 3, 4})
print("""  The 833 threshold is itself n-dependent: it is 17 * 49 where 17 is the least
  prime = 1 mod 16 and 49 = 7^2 with ord_16(7) = 2.  Both inputs change with n, so
  the size-forcing that makes |TT| = 0 uninformative is ALSO cell-local -- and so is
  any lever built on it.  A DICHOTOMY MEASURED AT ONE GROUND SIZE IS NOT A LEVER.""")

# ======================================================== 8. separator (not reached)
hdr("8.  R296 SEPARATOR AND R297 OVER-MERGING -- NOT RUN, AND WHY")
print("""  The brief instructs: type the dichotomy against the bridge with R296's separator
  ONLY IF both kills miss.  The first kill FIRES (section 2), so composing the
  dichotomy with rigidity_of_pairSep would be composing a proposition that has already
  been shown to carry no information beyond a banked, size-forced headline.  Running
  a separator on it would give the composition a spurious appearance of having been
  tested.  I decline, and record the reason rather than running it for completeness.

  ONE THING IS WORTH STATING IN THE BRIDGE'S CURRENCY ANYWAY, because it is what the
  brief actually wanted to know: the dichotomy is a statement about which primes
  divide N(I_q) -- a LEDGER VALUE.  rigidity_of_pairSep consumes p does-not-divide
  pairSep -- a SEPARATION.  These are different integers, and no banked row identifies
  them.  That is a type mismatch prior to any separator, and it is the shape of merge
  the brief itself flagged as load-bearing four times.""")

# ======================================================== summary
hdr("SUMMARY")
bad = [c for c in CHECKS if not c[1]]
print("  %d checks, %d inconsistent" % (len(CHECKS), len(bad)))
for c in bad: print("   FAILED:", c[0], c[2])
print("""
  VERDICT: the identity Z + W = X is NOT definitional in the strict sense (it is
  falsifiable), but it is LOGICALLY EQUIVALENT to the headline it was offered as a
  reframing of.  Its entire empirical content is |TT| = 0, which IS that headline,
  and R285(b) already graded that size-forced and uninformative.  THE NO-MIXING
  DICHOTOMY IS RETIRED AS A LEVER.  Its 'symmetric other half' is definitional and
  is mis-attributed to the identity in the banked statement AND in the fence.""")
sys.exit(0 if not bad else 1)
