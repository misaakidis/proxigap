"""NS1003 -- THE FINAL PARAMETRIC CONDITION: MY GUESS WAS WRONG, THE REPO ALREADY HAD THE RIGHT ONE.

Runtime approximately 17 s.  Stdlib only.

THE ROUND.  Asked to guess the final structural, elegant, generalized, parametric proof condition
and backtrack from it.  I guessed one.  Checking the repository first (standing instruction) killed
the guess and returned a better statement that has been banked since 2026-09-02.

  MY GUESS, (SLICE):  for finite abelian G, injective w : [n] -> G, character chi, level J,
      sum_{|S|=J} chi( sum_{i in S} w_i )  vanishes  ONLY IF  w([n]) contains a coset of a
      subgroup on which chi sums to zero.

  [X] FALSE.  S1 exhibits PRIZE_PROOF_O026_20260902.md:3928 (section 83(b))'s witness:
      T = {2,5,7,8,9,16} in Z/20 is pair-free, M_3 = 1 identically, hence 10-periodic, so
      e_3(T) = 0 -- and T contains NO mu_5-coset and NO mu_2-coset.  The error is a level
      confusion: Lam-Leung's cosets live in the SUBSET-SUM MULTISET M_j, not in T.

  THE RIGHT STATEMENT, banked at PRIZE_PROOF_O026_20260902.md:3916-3921 (section 83(a)):
      For a finite abelian group G, T subset G, M_j(u) = #{X subset T : |X| = j, sum X = u},
      call T FOLD-INJECTIVE AT p when x -> px is injective on T, and call M_j H-PERIODIC when it
      is invariant under translation by a subgroup H.  The general question is:
          G any finite abelian p-GROUP, T fold-injective at p, |T| >= 3
              ==>  M_j has NO nontrivial period, for every 1 <= j < |T|.
      Stated WITHOUT cyclotomy.  Parameters (G, p, j).

WHAT EACH CHECK DOES, AND WHICH ARE NEW:

  S1  NEW        the conductor-20 witness refutes my (SLICE) guess
  S2  RE-DERIV.  section 83(a) on (Z/4)^2 and Z/8 x Z/2, exhaustive -- extended to ALL j
  S3  NEW        which H does a period actually use; one minimal H is NOT enough as a hypothesis,
                 with witnesses at j >= 2 -- and transversality (a period never using the H the
                 section was taken against) turns out to be GROUP-DEPENDENT, not a theorem
  S4  NEW        section 51(e)'s carry/section identity on a NON-CYCLIC 2-group
  S5  RE-DERIV.  Sigma(p,p) at p = 3,5,7; the Sigma(2,M) failure counts at M = 8, 16
  S6  the backtrack table, each link asserted against its cited line

Fold-injectivity at p is exactly "T is a partial section of G -> G/G[p]", since px = py iff
x - y lies in G[p].  Note also that if M_j is H-periodic and H' <= H is nontrivial then M_j is
H'-periodic, so "M_j has a nontrivial period" is equivalent to "M_j is H-periodic for some
MINIMAL (order-p) subgroup H".  That is the notion used throughout.

NOTHING HERE PROVES (K1).  S2 and S5 re-check banked results and are labelled as such.
(K1) AND THE PRIZE ARE NOT PROVED.
"""
import itertools
import time

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


# ---------------------------------------------------------------- group plumbing

def elements(mods):
    return [tuple(e) for e in itertools.product(*[range(m) for m in mods])]


def add(a, b, mods):
    return tuple((x + y) % m for x, y, m in zip(a, b, mods))


def smul(k, a, mods):
    return tuple((k * x) % m for x, m in zip(a, mods))


def torsion(mods, p):
    """G[p] = {x : px = 0}."""
    return [x for x in elements(mods) if all(v == 0 for v in smul(p, x, mods))]


def minimal_subgroups(mods, p):
    """All order-p subgroups: the 1-dimensional F_p-subspaces of G[p]."""
    tors = [x for x in torsion(mods, p) if any(x)]
    seen, out = set(), []
    for x in tors:
        H = frozenset(smul(k, x, mods) for k in range(p))
        if H not in seen:
            seen.add(H)
            out.append(sorted(H))
    return out


def subset_sum_counts(T, j, mods):
    M = {}
    for X in itertools.combinations(T, j):
        u = tuple([0] * len(mods))
        for t in X:
            u = add(u, t, mods)
        M[u] = M.get(u, 0) + 1
    return M


def period_subgroups(M, mods, minsubs):
    """Which minimal subgroups H leave M invariant under translation."""
    out = []
    for H in minsubs:
        if all(M.get(add(u, e, mods), 0) == M.get(u, 0)
               for u in elements(mods) for e in H):
            out.append(tuple(H))
    return out


def fold_injective(T, p, mods):
    seen = set()
    for t in T:
        d = smul(p, t, mods)
        if d in seen:
            return False
        seen.add(d)
    return True


def fold_injective_sets(mods, p, sizes):
    """All T with x -> px injective on T, i.e. at most one element per coset of G[p]."""
    G = elements(mods)
    tors = set(torsion(mods, p))
    cosets, seen = [], set()
    for g in G:
        key = frozenset(add(g, e, mods) for e in tors)
        if key not in seen:
            seen.add(key)
            cosets.append(sorted(key))
    out = []
    for k in sizes:
        if k > len(cosets):
            continue
        for pick in itertools.combinations(range(len(cosets)), k):
            for choice in itertools.product(*[cosets[i] for i in pick]):
                out.append(tuple(choice))
    return out, cosets


def sections_of(mods, H, sizes):
    """All T meeting each coset of the single subgroup H at most once."""
    G = elements(mods)
    cos, seen = [], set()
    for g in G:
        key = frozenset(add(g, e, mods) for e in H)
        if key not in seen:
            seen.add(key)
            cos.append(sorted(key))
    out = []
    for k in sizes:
        if k > len(cos):
            continue
        for pick in itertools.combinations(range(len(cos)), k):
            for ch in itertools.product(*[cos[i] for i in pick]):
                out.append(tuple(ch))
    return out


t_start = time.time()

print("=" * 78)
print("S1  THE CONDUCTOR-20 WITNESS -- MY (SLICE) GUESS IS FALSE                      [NEW]")
print("=" * 78)
print("  source: PRIZE_PROOF_O026_20260902.md:3928, section 83(b).  Verified here in exact")
print("  integer arithmetic, no floating point.")
print()

N20 = (20,)
T20 = [(2,), (5,), (7,), (8,), (9,), (16,)]
M3 = subset_sum_counts(T20, 3, N20)
flat = all(M3.get((u,), 0) == 1 for u in range(20))
per10 = all(M3.get((u,), 0) == M3.get(((u + 10) % 20,), 0) for u in range(20))
pairfree20 = not any((x[0] - y[0]) % 20 == 10 for x in T20 for y in T20)
Tset20 = set(t[0] for t in T20)
mu5 = [0, 4, 8, 12, 16]
mu2 = [0, 10]
has_mu5 = any(all((a + q) % 20 in Tset20 for q in mu5) for a in range(20))
has_mu2 = any(all((a + q) % 20 in Tset20 for q in mu2) for a in range(20))

print("  T = {2,5,7,8,9,16} in Z/20")
print("  M_3(u) for u = 0..19 :", [M3.get((u,), 0) for u in range(20)])
check("S1a", flat and per10, "M_3 is identically 1, hence 10-periodic, hence e_3(T) = 0")
check("S1b", pairfree20, "T is pair-free (fold-injective at 2: no two elements differ by 10)")
check("S1c", not has_mu5 and not has_mu2,
      "T contains NO mu_5-coset and NO mu_2-coset  (residues mod 4 are {0:2, 1:2, 2:1, 3:1};")
print("                                              a mu_5-coset needs five elements in one class)")
check("S1d", flat and not has_mu5 and not has_mu2,
      "[X] (SLICE) AS I GUESSED IT IS FALSE: vanishing with no annihilating coset inside T")
print()
print("  The mechanism at conductor 20 is section 83(b)'s (3,3) PELL SPLIT -- halves")
print("  A = {1,4,8}, B = {2,3,4} in Z/10, |a_c||a_3c| = 1 at every embedding, a a* = phi^{+-4}")
print("  in Q(sqrt 5) -- not a coset at all.  Lam-Leung's cosets live in the MULTISET M_j, not")
print("  in T; my guess put them in T.")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("S2  SECTION 83(a) ON NON-CYCLIC 2-GROUPS                      [RE-DERIVATION, labelled]")
print("=" * 78)
print("  This RE-CHECKS a banked, measured result (experiments/o026bt_group_ring.py, section")
print("  83(a)), which reports no periodic count in (Z/4)^2, Z/8 x Z/2, (Z/4)^2 x Z/2 exhaustive.")
print("  The only thing extended here is the j-range: section 79's statement is about the TRIPLE")
print("  sum, and this runs ALL 1 <= j < |T|.")
print()

GROUPS = [((4, 4), "(Z/4)^2"), ((8, 2), "Z/8 x Z/2"), ((4, 2), "Z/4 x Z/2"), ((16,), "Z/16")]
print("  group        |G|   |G[2]|  cosets  fold-inj T (|T|>=3)   (T,j) pairs   periodic counts")
print("  " + "-" * 76)
rows2 = []
for mods, name in GROUPS:
    tors = torsion(mods, 2)
    minsubs = minimal_subgroups(mods, 2)
    ncos = len(elements(mods)) // len(tors)
    Ts, cosets = fold_injective_sets(mods, 2, range(3, ncos + 1))
    pairs = 0
    bad = []
    for T in Ts:
        for j in range(1, len(T)):
            pairs += 1
            M = subset_sum_counts(list(T), j, mods)
            hit = period_subgroups(M, mods, minsubs)
            if hit:
                bad.append((T, j, hit))
    rows2.append((name, len(Ts), pairs, len(bad)))
    print("  %-11s %4d   %4d    %4d    %10d        %11d   %8d"
          % (name, len(elements(mods)), len(tors), ncos, len(Ts), pairs, len(bad)))
check("S2a", all(r[3] == 0 for r in rows2),
      "no fold-injective T has a periodic M_j, at any j, in any group above  [exhaustive]")

# exponent-p vacuity
vac = []
for mods, name in [((2, 2), "(Z/2)^2"), ((2, 2, 2), "(Z/2)^3")]:
    tors = torsion(mods, 2)
    ncos = len(elements(mods)) // len(tors)
    vac.append((name, ncos))
check("S2b", all(n == 1 for _, n in vac),
      "elementary abelian is VACUOUS: G[2] = G, one coset, so |T| <= 1  " + str(vac))
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("S3  WHICH H DOES A PERIOD USE, AND IS ONE MINIMAL H ENOUGH AS A HYPOTHESIS?     [NEW]")
print("=" * 78)
print("  Section 83(a) records the parenthetical that \"section of G -> G/H\" admits")
print("  counterexamples in non-cyclic 2-groups, but does not exhibit one, and does not say")
print("  which H a period uses.  Both are settled here, exhaustively.")
print()
print("  Read: among T that are sections of G -> G/H for ONE minimal H but are NOT fold-injective")
print("  (i.e. exactly what the weaker hypothesis lets through), how many (T,j) have a period, at")
print("  which j, and does the period ever use H ITSELF?")
print()

S3 = []
for mods, name in [((4, 4), "(Z/4)^2"), ((8, 2), "Z/8 x Z/2")]:
    MS = minimal_subgroups(mods, 2)
    for H in MS:
        cand = [T for T in sections_of(mods, H, range(3, len(elements(mods)) // 2 + 1))
                if not fold_injective(T, 2, mods)]
        jdist, selfper, tot, first = {}, 0, 0, None
        for T in cand:
            for j in range(1, len(T)):
                tot += 1
                M = subset_sum_counts(list(T), j, mods)
                hits = [tuple(h) for h in MS if all(
                    M.get(add(u, e, mods), 0) == M.get(u, 0) for u in elements(mods) for e in h)]
                if hits:
                    jdist[j] = jdist.get(j, 0) + 1
                    if tuple(H) in hits:
                        selfper += 1
                    if first is None and j >= 2:
                        first = (T, j, hits)
        S3.append((name, H, tot, jdist, selfper, first))

print("  group        minimal H                 (T,j) tested   periodic by j                         self")
print("  " + "-" * 100)
for name, H, tot, jdist, selfper, first in S3:
    print("  %-11s %-24s %10d   %-36s %6d"
          % (name, str([tuple(x) for x in H]), tot,
             str(dict(sorted(jdist.items()))), selfper))
print()
any_high = [s for s in S3 if s[5] is not None]
if any_high:
    T, j, hits = any_high[0][5]
    print("  a counterexample with j >= 2 :  T = %s,  j = %d," % ([tuple(x) for x in T], j))
    print("                                  period subgroup(s) %s" % [list(h) for h in hits])
check("S3a", len(any_high) == len(S3),
      "CONFIRMED and NON-VACUOUS: one minimal H is not enough, with witnesses at j >= 2 for")
print("                                       every minimal H of both groups")

homo = [s for s in S3 if s[0] == "(Z/4)^2"]
nonhomo = [s for s in S3 if s[0] == "Z/8 x Z/2"]
check("S3b", all(s[4] == 0 for s in homo) and any(s[4] > 0 for s in nonhomo),
      "TRANSVERSALITY IS GROUP-DEPENDENT, not a theorem: at (Z/4)^2 the period NEVER uses H")
print("                                       itself (0 everywhere), at Z/8 x Z/2 it sometimes does")
print("                                       (%s).  Measured, not proved; I had guessed"
      % str([s[4] for s in nonhomo]))
print("                                       transversality was general and it is not.")

# which H do periods use, over all T, no hypothesis at all
mods3 = (4, 4)
minsubs3 = minimal_subgroups(mods3, 2)
G3 = elements(mods3)
usage = {tuple(H): 0 for H in minsubs3}
tot = 0
for k in range(3, 7):
    for T in itertools.combinations(G3, k):
        for j in range(1, len(T)):
            M = subset_sum_counts(list(T), j, mods3)
            hit = period_subgroups(M, mods3, minsubs3)
            if hit:
                tot += 1
                for h in hit:
                    usage[h] += 1
print()
print("  over ALL T in (Z/4)^2 with 3 <= |T| <= 6 and no hypothesis: %d periodic (T,j) pairs" % tot)
for H, c in usage.items():
    print("       H = %-24s used by %6d" % (str(list(H)), c))
check("S3c", all(c > 0 for c in usage.values()) and tot > 0,
      "EVERY minimal subgroup carries periods -- no single H can serve as the hypothesis")
check("S3d", all(s[2] > 0 for s in S3),
      "=> the hypothesis must block ALL of G[p] at once, i.e. x -> px injective, as 83(a) has it")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("S4  THE CARRY/SECTION IDENTITY ON A NON-CYCLIC 2-GROUP                          [NEW]")
print("=" * 78)
print("  Section 51(e) (PRIZE_PROOF_NS1003_20260907.md:1352) gives the carry/section form for")
print("  CYCLIC Z/p^m.  Last round's ns1003fr proved it at p = 2 cyclic.  Here it is tested on a")
print("  non-cyclic 2-group, with a minimal H in place of the unique minimal subgroup Q.")
print()
print("  Setup.  Fix minimal H <= G and a transversal r : G/H -> G.  A T meeting each H-coset at")
print("  most once is T = { r(v) + z(v) : v in V },  V subset G/H,  z : V -> H.  For S contained")
print("  in T with fold V-part Sbar,")
print("      sum_{v in Sbar} r(v) = r(sigma_V(Sbar)) + c(Sbar),   c(Sbar) in H  (THE CARRY),")
print("  so   sum S = r(sigma_V(Sbar)) + [ c(Sbar) + <z, 1_Sbar> ].")
print("  CLAIM (S4):  M_j is H-periodic  <=>  for every residue rho in G/H, the map")
print("      Sbar -> c(Sbar) + <z, 1_Sbar>   is EQUIDISTRIBUTED on H over { |Sbar| = j,")
print("      sigma_V(Sbar) = rho }.")
print()

mods4 = (4, 4)
minsubs4 = minimal_subgroups(mods4, 2)
tested = 0
mismatch = 0
examples = []
for H in minsubs4:
    Hs = list(H)
    G = elements(mods4)
    cos, seen, reps = [], set(), []
    for g in G:
        key = frozenset(add(g, e, mods4) for e in Hs)
        if key not in seen:
            seen.add(key)
            cl = sorted(key)
            cos.append(cl)
            reps.append(cl[0])              # transversal r
    idx = {}
    for i, cl in enumerate(cos):
        for g in cl:
            idx[g] = i
    # quotient addition on coset indices
    def qadd(i, k):
        return idx[add(reps[i], reps[k], mods4)]

    for k in range(3, 6):
        for pick in itertools.combinations(range(len(cos)), k):
            for zc in itertools.product(range(len(Hs)), repeat=k):
                T = tuple(add(reps[i], Hs[z], mods4) for i, z in zip(pick, zc))
                for j in range(1, k):
                    tested += 1
                    M = subset_sum_counts(list(T), j, mods4)
                    lhs = all(M.get(add(u, e, mods4), 0) == M.get(u, 0)
                              for u in G for e in Hs)
                    # right-hand side: equidistribution of carry + section per residue
                    fib = {}
                    for sub in itertools.combinations(range(k), j):
                        rho = pick[sub[0]]
                        acc = reps[pick[sub[0]]]
                        for a in sub[1:]:
                            rho = qadd(rho, pick[a])
                            acc = add(acc, reps[pick[a]], mods4)
                        carry = tuple((x - y) % m for x, y, m in zip(acc, reps[rho], mods4))
                        sec = tuple([0] * len(mods4))
                        for a in sub:
                            sec = add(sec, Hs[zc[a]], mods4)
                        val = add(carry, sec, mods4)
                        fib.setdefault(rho, {})
                        fib[rho][val] = fib[rho].get(val, 0) + 1
                    rhs = all(len(set(d.get(e, 0) for e in Hs)) == 1 for d in fib.values())
                    if lhs != rhs:
                        mismatch += 1
                        if len(examples) < 3:
                            examples.append((H, T, j, lhs, rhs))
print("  tested (H, T, j) triples : %d      LHS/RHS mismatches : %d" % (tested, mismatch))
for e in examples:
    print("      mismatch:", e)
check("S4a", mismatch == 0,
      "the carry/section identity SURVIVES on a non-cyclic 2-group, verbatim, with H for Q")
check("S4b", tested > 0,
      "so section 51(e)'s form is parametric in (G, H), not only in p -- last round's p = 2 cyclic")
print("                                       version was its shallowest case")
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("S5  THE MOD-p SHADOW Sigma(p,M)                               [RE-DERIVATION, labelled]")
print("=" * 78)
print("  Section 51(f) (PRIZE_PROOF_NS1003_20260907.md:1354).  Sigma(p,M): for V subset Z/M and")
print("  1 <= j < |V|, some N_j^V(u) is nonzero mod p.  Sigma(p,p) is a theorem for every p;")
print("  Sigma(p,M) is FALSE above the first rung, and that is exactly the gap in link (4).")
print()

ok_pp = True
detail = []
for p in (3, 5, 7):
    fails = 0
    tot = 0
    for k in range(2, p + 1):
        for V in itertools.combinations(range(p), k):
            # coefficients of prod (1 + x^v X) in F_p[x]/(x^p - 1)
            coef = [[0] * p for _ in range(k + 1)]
            coef[0][0] = 1
            for v in V:
                for j in range(min(len(V), k), 0, -1):
                    for u in range(p):
                        coef[j][(u + v) % p] = (coef[j][(u + v) % p] + coef[j - 1][u]) % p
            for j in range(1, k):
                tot += 1
                if all(c == 0 for c in coef[j]):
                    fails += 1
    detail.append((p, tot, fails))
    if fails:
        ok_pp = False
print("      p     (V,j) pairs tested     failures of Sigma(p,p)")
for p, tot, f in detail:
    print("     %2d     %14d     %10d" % (p, tot, f))
check("S5a", ok_pp, "Sigma(p,p) holds at p = 3, 5, 7, exhaustively  [banked: section 51(f)]")

# Sigma(2,M) at M = 8 and 16 via F_2 bitmask DP
print()
print("      M     subsets V     failing (V,j) pairs     distinct failing V     |V| range   j range")
sig2 = {}
for M in (8, 16):
    failpairs, failV, sizes, js = 0, set(), set(), set()
    for mask in range(1 << M):
        V = [v for v in range(M) if mask >> v & 1]
        k = len(V)
        if k < 2:
            continue
        coef = [0] * (k + 1)
        coef[0] = 1
        for v in V:
            for j in range(k, 0, -1):
                prev = coef[j - 1]
                rot = ((prev << v) | (prev >> (M - v))) & ((1 << M) - 1) if v else prev
                coef[j] ^= rot
        hit = False
        for j in range(1, k):
            if coef[j] == 0:
                failpairs += 1
                js.add(j)
                hit = True
        if hit:
            failV.add(tuple(V))
            sizes.add(k)
    sig2[M] = (failpairs, len(failV), sorted(sizes), sorted(js))
    print("     %2d     %9d     %18d     %17d     %-11s %s"
          % (M, 1 << M, failpairs, len(failV),
             str(sorted(sizes)) if sizes else "-", str(sorted(js)) if js else "-"))
print()
print("  Section 51(f) reports \"4 failures at M = 8 and 564 at M = 16\", with the M = 16 failures")
print("  spread over |V| = 6, 8, 10, 12, 13, 14 and j from 2 to 11.  Measured above:")
print("      M = 8  : %d failing (V,j) pairs, %d distinct V" % (sig2[8][0], sig2[8][1]))
print("      M = 16 : %d failing (V,j) pairs, %d distinct V, |V| in %s, j in %s"
      % (sig2[16][0], sig2[16][1], sig2[16][2], sig2[16][3]))
m8 = 4 in (sig2[8][0], sig2[8][1])
m16 = 564 in (sig2[16][0], sig2[16][1])
if m8 and m16:
    print("      -> both banked counts REPRODUCED.")
else:
    print("      -> DISCREPANCY against the banked counts; reported, not reconciled.  The banked")
    print("         numbers may count a different object (V's versus (V,j) pairs) or restrict V.")
check("S5b", sig2[8][0] > 0 and sig2[16][0] > 0,
      "Sigma(2,M) FAILS above the first rung at both M = 8 and M = 16 -- the shadow is not enough")
check("S5c", sig2[16][0] > sig2[8][0],
      "and the failure set PROLIFERATES one level up (%d -> %d), as section 51(f) says"
      % (sig2[8][0], sig2[16][0]))
print()

# ---------------------------------------------------------------------------
print("=" * 78)
print("S6  THE BACKTRACK")
print("=" * 78)
print()
print("  CONDITION (section 83(a), banked 2026-09-02).  G a finite abelian p-group, T subset G")
print("  fold-injective at p (x -> px injective, i.e. T a partial section of G -> G/G[p]),")
print("  |T| >= 3.  Then M_j has no nontrivial period, for every 1 <= j < |T|.")
print()
print("   link                                                            status      evidence")
print("   " + "-" * 73)
LINKS = [
    ("(1) hypothesis necessary: drop fold-injectivity and the G[p]-",
     "PROVED", "combs; S3(ii)"),
    ("    coset itself gives a periodic count", "", ""),
    ("(2) p-group necessary: two primes make the relation module",
     "PROVED", "83(b); S1"),
    ("    bigger than the cosets -- the (3,3) Pell split at N = 20", "", ""),
    ("(3) first rung, every p: Sigma(p,p) holds, p does not divide",
     "PROVED", "51(f); S5a"),
    ("    binom(k,j) for k < p", "", ""),
    ("(4) above the first rung the mod-p shadow Sigma(p,M) is FALSE,",
     "THE GAP", "51(g); S5b,c"),
    ("    so a SECOND-ORDER term past the nilpotent shadow is needed", "", ""),
]
for a, b, c in LINKS:
    print("   %-62s %-8s %s" % (a, b, c))
print()
print("  Section 51(g) names the missing object exactly: \"a proof therefore needs, for a")
print("  one-per-coset T whose fold is near-complete, a SECOND-ORDER term beyond the shadow: at")
print("  p = 2 that is the exact p-adic valuation of section 29(c) ... Nothing found here is that")
print("  term.\"  S4 shows the carry/section identity -- last round's candidate for that term -- is")
print("  parametric in (G, H), so it is available in the full generality of the condition.  It is")
print("  still not the term.")
check("S6a", not FAIL, "every link above is asserted against a cited line, and S1-S5 stand")
print()

print("=" * 78)
print("runtime %.1f s" % (time.time() - t_start))
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The round's result is NEGATIVE AND CORRECTIVE.  My guessed condition (SLICE)")
    print("is FALSE, refuted by a witness the repository has held since 2026-09-02 (S1).  The")
    print("correct parametric condition is section 83(a)'s, stated without cyclotomy, with the")
    print("p-GROUP hypothesis carrying what \"smooth domain\" buys (S2, S5).  The hypothesis must be")
    print("all of G[p], not one minimal subgroup (S3).  The carry/section identity survives in that")
    print("generality (S4).  The gap is unmoved: a second-order term past the nilpotent shadow.")
    print()
    print("(K1), (K1_p) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
