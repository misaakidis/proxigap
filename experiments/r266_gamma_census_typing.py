#!/usr/bin/env python3
"""R266 -- the gamma-resolved census: THE TYPING TASK.

Adjudicates notes/last_brainstorm_five_composes.md §A.

The proposal: the banked norm-ledger census N(p) was "only ever taken at
gamma = 0"; define and measure N(p, gamma) across the FRI pencil
fold_gamma = foldE + gamma*foldO (R253), and read the gamma-derivative of the
collision structure at the symmetry point.

THE TYPING TASK FIRST.  Sections:
  A  what the banked census's collision relation actually is -- and whether a
     fold (hence a gamma) occurs in it at all
  B  the word-level fold on an indicator: fold_0 = the antipodal AVERAGE, so
     T = 2*fold_0 lands in {0,1,2} -- multiplicity, not a set image
  C  THE THEOREM: for every gamma != 0, fold_gamma is INJECTIVE on
     configuration indicators.  Exhaustive over all gamma in F_p at two cells
  D  the ambient contrast: dim ker(fold_gamma) = n/2 for EVERY gamma, so the
     ambient merge count is gamma-CONSTANT while the sparse one is a point mass
  E  R253's two-relations separation reproduced: fold-collisions are not
     census-collisions

Every section prints a consistency column.
"""

import itertools
from math import comb

P = 97          # admissible: 97 = 1 mod 16
N = 16
SEP = "=" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


# ---- field helpers -------------------------------------------------------
def inv(a, p=P):
    return pow(a % p, p - 2, p)


def primitive_root_of_unity(n, p):
    """a generator of mu_n inside F_p (n | p-1)."""
    for g in range(2, p):
        w = pow(g, (p - 1) // n, p)
        if all(pow(w, d, p) != 1 for d in range(1, n)):
            return w
    raise RuntimeError("no primitive n-th root")


W = primitive_root_of_unity(N, P)
MU = [pow(W, j, P) for j in range(N)]           # mu_n as field elements
IDX = {x: j for j, x in enumerate(MU)}
# antipodal partner of exponent j is j + n/2
HALF = N // 2


def fold_gamma_values(fvals, gamma):
    """fold_gamma of a function given by its values on mu_n (indexed by
    exponent).  Returns the values on mu_{n/2}, indexed by exponent in
    0..n/2-1 of the SQUARED points.

        P_e(y) = (f(x) + f(-x)) / 2 ,  P_o(y) = (f(x) - f(-x)) / (2x)
        fold_gamma(f)(y) = P_e(y) + gamma * P_o(y)
    """
    out = []
    two_inv = inv(2)
    for j in range(HALF):                  # x = w^j, -x = w^(j+HALF)
        x = MU[j]
        fx, fmx = fvals[j] % P, fvals[j + HALF] % P
        pe = (fx + fmx) * two_inv % P
        po = (fx - fmx) * two_inv % P * inv(x) % P
        out.append((pe + gamma * po) % P)
    return tuple(out)


def indicator(cfg):
    v = [0] * N
    for a in cfg:
        v[a] = 1
    return v


# ---------------------------------------------------------------- A
hdr("A.  WHAT THE BANKED CENSUS'S COLLISION RELATION IS -- IS THERE A FOLD?")
print("   R247's banked FORM, verbatim:")
print('     "N(p) = #{delta in a fixed finite list of nonzero elements of')
print('      Z[zeta_n] : the prime above p divides delta}"')
print("   and R247(d): 'Row r of the syndrome is delta-hat(z^r)'.")
print("   So the relation is: delta = 1_A - 1_B with delta-hat vanishing on the")
print("   BAND rows.  Checked below that the two readings coincide.")
t, q = 4, 2
band = list(range(1, q + 1))
cfgs = list(itertools.combinations(range(N), t))


def syndrome(cfg):
    return tuple(sum(pow(MU[a], r, P) for a in cfg) % P for r in band)


def deltahat_vanishes(A, B):
    for r in band:
        s = (sum(pow(MU[a], r, P) for a in A) - sum(pow(MU[b], r, P) for b in B)) % P
        if s:
            return False
    return True


bysyn = {}
for c in cfgs:
    bysyn.setdefault(syndrome(c), []).append(c)
pairs_syn = [(a, b) for v in bysyn.values() for a, b in itertools.combinations(v, 2)]
agree = all(deltahat_vanishes(a, b) for a, b in pairs_syn)
# and the converse on a full sweep of pairs
allpairs = 0
mismatch = 0
for a, b in itertools.combinations(cfgs, 2):
    allpairs += 1
    s = (syndrome(a) == syndrome(b))
    d = deltahat_vanishes(a, b)
    if s != d:
        mismatch += 1
print(f"   cell (n,t,q,p) = ({N},{t},{q},{P})")
print(f"   {'configurations':<34} {len(cfgs):>10}")
print(f"   {'unordered pairs swept':<34} {allpairs:>10}")
print(f"   {'syndrome-colliding pairs':<34} {len(pairs_syn):>10}")
print(f"   {'delta-hat-on-band vanishing':<34} {str(agree):>10}")
print(f"   {'mismatches (both directions)':<34} {mismatch:>10}")
print("   => THE CENSUS'S RELATION IS A SPECTRAL CONDITION ON delta -- an")
print("      evaluation of delta-hat at band rows.  NO FOLD OCCURS IN IT, and")
print("      therefore NO gamma: fold_gamma is a parameter of the ROUND MAP")
print("      (R253), which the census's definition never invokes.")

# ---------------------------------------------------------------- B
hdr("B.  THE WORD-LEVEL FOLD ON AN INDICATOR (the sharpening, checked)")
print("   R253 banked 'THE CANONICAL FOLD IS THE gamma = 0 MEMBER EXACTLY,")
print("   T = 2*fold_0 verified'.  Here T is the pushforward (antipodal SUM)")
print("   and fold_0 is the antipodal AVERAGE.")
sample = list(itertools.islice(itertools.combinations(range(N), t), 200))
ok_T = True
vals_seen = set()
for c in sample:
    f = indicator(c)
    f0 = fold_gamma_values(f, 0)
    for j in range(HALF):
        T = (f[j] + f[j + HALF]) % P
        vals_seen.add(T)
        if T != (2 * f0[j]) % P:
            ok_T = False
print(f"   {'T = 2*fold_0 on 200 indicators':<40} {str(ok_T):>10}")
print(f"   {'values T takes on an indicator':<40} {str(sorted(vals_seen)):>10}")
print("   => CONFIRMED: the word-level fold ADDS the two branch values, so an")
print("      indicator's image lands in {0,1,2} -- MULTIPLICITY-COUNTING, not")
print("      the set image.  The set-level and word-level folds are different")
print("      maps (the banked multiset/subset boundary, R242/R245/R253).")
print("      BUT SEE (A): the census applies NEITHER of them.")

# ---------------------------------------------------------------- C
hdr("C.  THE THEOREM -- FOR EVERY gamma != 0, fold_gamma IS INJECTIVE ON")
print("    CONFIGURATIONS")
print("   PROOF (elementary, char p odd).  fold_gamma(f) = 0 at y = x^2 reads")
print("       f(x)*(x + gamma) + f(-x)*(x - gamma) = 0.")
print("   Let delta = 1_A - 1_B, so delta takes values in {-1,0,+1}.")
print("   If x = gamma: 2*gamma*delta(gamma) = 0 so delta(gamma) = 0 and")
print("       delta(-gamma) is FREE.")
print("   Otherwise delta(-x) = -delta(x)*(x+gamma)/(x-gamma); for a value in")
print("       {-1,0,1} the ratio (x+gamma)/(x-gamma) must be 0, 1 or -1:")
print("         = 0  <=>  x = -gamma ;   = 1  <=>  gamma = 0 ;   = -1 <=> x = 0.")
print("   With gamma != 0 and 0 not in mu_n, only x = -gamma survives, so AT")
print("   MOST ONE coefficient of delta can be nonzero.  But a difference of")
print("   two DISTINCT equal-size subsets has at least two nonzero")
print("   coefficients (one +1 and one -1).  Hence delta = 0.  QED")
print()
print("   EXHAUSTIVE CHECK -- fold_gamma-collisions among configurations, ALL")
print("   gamma in F_p:")
print(f"   {'cell':>10} {'#cfg':>7} {'gamma':>8} {'colliding pairs':>17} "
      f"{'classes':>9} {'injective':>10}")
for (nn, tt) in ((16, 4), (16, 6)):
    cf = list(itertools.combinations(range(nn), tt))
    ind = [indicator(c) for c in cf]
    for gamma in [0, 1, 2, 3, W, 50, P - 1]:
        classes = {}
        for c, f in zip(cf, ind):
            classes.setdefault(fold_gamma_values(f, gamma), []).append(c)
        colliding = sum(comb(len(v), 2) for v in classes.values())
        print(f"   {f'({nn},{tt})':>10} {len(cf):>7} {gamma:>8} {colliding:>17} "
              f"{len(classes):>9} {str(colliding == 0):>10}")
    # and the full sweep over every gamma, reported as a summary
    nonzero_hits = []
    for gamma in range(1, P):
        classes = {}
        for c, f in zip(cf, ind):
            key = fold_gamma_values(f, gamma)
            if key in classes:
                nonzero_hits.append(gamma)
                break
            classes[key] = c
    print(f"   FULL SWEEP at ({nn},{tt}): gammas in 1..{P-1} with ANY collision:"
          f" {len(nonzero_hits)}  (predicted 0)")

# ---------------------------------------------------------------- D
hdr("D.  THE AMBIENT CONTRAST -- dim ker(fold_gamma) = n/2 FOR EVERY gamma")


def rank_mod_p(rows, ncols, p=P):
    rows = [r[:] for r in rows]
    rank = 0
    for col in range(ncols):
        piv = None
        for i in range(rank, len(rows)):
            if rows[i][col] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        iv = inv(rows[rank][col], p)
        rows[rank] = [x * iv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


print("   fold_gamma as a matrix on the n-dimensional value space:")
print(f"   {'gamma':>8} {'rank':>6} {'dim ker':>9} {'pred n/2':>9} {'ok':>5}")
basis = []
for j in range(N):
    e = [0] * N
    e[j] = 1
    basis.append(e)
for gamma in (0, 1, 2, W, 41, 96):
    rows = [list(fold_gamma_values(e, gamma)) for e in basis]   # n rows x n/2 cols
    r = rank_mod_p(rows, HALF)
    print(f"   {gamma:>8} {r:>6} {N-r:>9} {HALF:>9} {str(N-r == HALF):>5}")
allok = True
for gamma in range(P):
    rows = [list(fold_gamma_values(e, gamma)) for e in basis]
    if N - rank_mod_p(rows, HALF) != HALF:
        allok = False
print(f"   ALL {P} gammas give dim ker = n/2 = {HALF}: {allok}")
print("   => R253's banked form line reproduced ('dimension n/2 for every")
print("      gamma').  SO THE TWO DOMAINS GIVE OPPOSITE ANSWERS:")
print("        AMBIENT (all words):      the merge count is gamma-CONSTANT")
print("        SPARSE  (configurations): the merge count is a POINT MASS at 0")
print("      A 'gamma-derivative of the collision structure' exists in neither:")
print("      constant in one, a delta function in the other.")

# ---------------------------------------------------------------- E
hdr("E.  R253's TWO-RELATIONS SEPARATION, REPRODUCED AT (16,6)")
nn, tt = 16, 6
cf = list(itertools.combinations(range(nn), tt))
ind = {c: indicator(c) for c in cf}
classes = {}
for c in cf:
    classes.setdefault(fold_gamma_values(ind[c], 0), []).append(c)
twin_pairs = sum(comb(len(v), 2) for v in classes.values())


def is_bright(c):
    s = set(c)
    return all(not (j in s and (j + HALF) % nn in s) for j in s)


bright = [c for c in cf if is_bright(c)]
disjoint_twins = 0
for v in classes.values():
    for a, b in itertools.combinations(v, 2):
        if not (set(a) & set(b)):
            disjoint_twins += 1
q2 = 2
bandE = list(range(1, q2 + 1))


def syn6(c):
    return tuple(sum(pow(MU[a], r, P) for a in c) % P for r in bandE)


bysyn6 = {}
for c in cf:
    bysyn6.setdefault(syn6(c), []).append(c)
window_disjoint = 0
window_disjoint_pairs = set()
for v in bysyn6.values():
    for a, b in itertools.combinations(v, 2):
        if not (set(a) & set(b)):
            window_disjoint += 1
            window_disjoint_pairs.add((a, b))
twin_disjoint_pairs = set()
for v in classes.values():
    for a, b in itertools.combinations(v, 2):
        if not (set(a) & set(b)):
            twin_disjoint_pairs.add((a, b))
inter = len(twin_disjoint_pairs & window_disjoint_pairs)
print(f"   {'quantity':<40} {'measured':>10} {'R253 banked':>12}")
print(f"   {'fold classes':<40} {len(classes):>10} {784:>12}")
print(f"   {'unordered fold-twin pairs':<40} {twin_pairs:>10} {92568:>12}")
print(f"   {'bright configurations':<40} {len(bright):>10} {1792:>12}")
print(f"   {'disjoint fold-twins':<40} {disjoint_twins:>10} {896:>12}")
print(f"   {'window-colliding disjoint pairs':<40} {window_disjoint:>10} {24:>12}")
print(f"   {'intersection':<40} {inter:>10} {8:>12}")
print("   => THE TWO RELATIONS ARE DIFFERENT OBJECTS, as R253 banked.  The")
print("      census counts the WINDOW relation; gamma deforms the FOLD")
print("      relation.  'The gamma-resolved census' asks a parameter of one")
print("      map to move a count defined by another.")

# ---------------------------------------------------------------- summary
hdr("SUMMARY -- THE TYPING VERDICT")
for line in [
    "[A] the banked census's relation is spectral (delta-hat on band rows):",
    "    NO FOLD, hence NO gamma -- the gamma-resolution of N(p) is NOT-POSABLE",
    "[B] the word-level fold IS multiplicity-counting (T in {0,1,2}); the",
    "    set/word distinction is real but the census applies neither map",
    "[C] THEOREM: for every gamma != 0, fold_gamma is INJECTIVE on",
    "    configurations -- exhaustively verified over all 96 nonzero gammas",
    "    at (16,4) and (16,6)",
    "[D] ambient: dim ker = n/2 for all 97 gammas -> merge count gamma-CONSTANT;",
    "    sparse: a POINT MASS at gamma = 0.  No derivative in either domain",
    "[E] fold-collisions != census-collisions (R253's 896/24/8 reproduced)",
]:
    print("   " + line)
print()
print("   NO BUILDER IS NEEDED: the proposed measurement is answered by a")
print("   two-line proof and an exhaustive small-cell check.")
print("   COUNTING LAW AT FULL STRENGTH: a typing verdict and a degeneracy")
print("   theorem about the pencil supply no constraint, bound or computation")
print("   on harith.  BIT-GAIN 0.0000.")
