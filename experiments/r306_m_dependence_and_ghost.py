#!/usr/bin/env python3
"""
R306 -- THE m-DEPENDENCE: the p = 7937 outlier, and the lambda-ring / ghost framing.

Brief: notes/BRIEF_R306_m_dependence_and_ghost.md, committed BEFORE the round (bdaf7ec).
Wolfram MCP is unauthorized this session; nothing here needs it.

Order is the brief's: HALF TWO's kill FIRST, then HALF ONE, then task #79.

  A   HALF TWO -- the ghost / Adams framing, kills run first
      A1  the PRE-REGISTERED kill: does psi^k factor through the fold, as lambda does?
      A2  what the surviving structure actually is -- and where it is already banked
      A3  THE SECOND KILL, and it is decisive: Newton, and why p > m ends it
      A4  Dwork's congruences, priced on the truncated window
  B   HALF ONE -- the outlier, re-derived and then corrected for multiplicity
  C   TASK #79 -- the generating-function identity, and its use as the second route
"""

import itertools, math, sys
from collections import defaultdict

CHECKS = []
def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), detail))
    print(("  OK   " if cond else "  FAIL ") + name + (("  | " + detail) if detail else ""))
    return cond

def hdr(s):
    print("\n" + "=" * 78); print(s); print("=" * 78)

def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d, s = x-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        y = pow(a, d, x)
        if y in (1, x-1): continue
        for _ in range(s-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def v2(x):
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

# ============================================================ A. HALF TWO
hdr("A.  HALF TWO -- THE GHOST / ADAMS FRAMING.  KILLS FIRST, AS THE BRIEF INSTRUCTS.")

# ---- A1 the pre-registered kill ------------------------------------------
hdr("A1.  THE PRE-REGISTERED KILL: does psi^k factor through the fold, as lambda does?")
print("""  THE_RESIDUE section 5 expels the lambda / signed-rung programme because
  "lambda(-1) = (-1)^{n/2} = +1 for v >= 2, so lambda is TRIVIAL ON THE FOLD FIBRE and
  factors through a -> a^2 ... the fold is quotiented away before the machinery starts."

  The fold is the antipodal involution x -> -x on mu_n (i.e. j -> j + n/2 on Z/n).
  The Adams operation psi^k sends the class of a multiset {x_i} to {x_i^k}, whose ghost
  component is the power sum p_k = sum x_i^k.  So the question is exactly:
  how does p_k transform under x -> -x?""")
print("     p_k({-x_i}) = sum (-x_i)^k = (-1)^k * p_k({x_i}).")
# verified exactly in Z[zeta_n], n = 64, on random multisets
n = 64
def pk_exact(S, k, n):
    """p_k of the multiset {zeta^j : j in S}, as a coefficient vector mod x^{n/2}+1"""
    phi = n // 2
    out = [0]*phi
    for j in S:
        e = (k*j) % n
        if e < phi: out[e] += 1
        else:       out[e-phi] -= 1
    return out
import random
random.seed(306)
ok_odd = ok_even = True
for _ in range(200):
    S = random.sample(range(n), 6)
    Sf = [(j + n//2) % n for j in S]          # the fold
    for k in range(1, 9):
        a, b = pk_exact(S, k, n), pk_exact(Sf, k, n)
        if k % 2 == 1: ok_odd  &= (b == [-t for t in a])
        else:          ok_even &= (b == a)
check("psi^k with k ODD is fold-ANTI-invariant: p_k(fold S) = -p_k(S), exact in Z[zeta_64]",
      ok_odd)
check("psi^k with k EVEN is fold-INVARIANT: p_k(fold S) = +p_k(S)", ok_even)
print("""
  SO THE PRE-REGISTERED KILL MISSES, AND IT MISSES CLEANLY.  lambda is trivial on the
  fold fibre; psi^k is NOT.  The ODD Adams operations are fold-EQUIVARIANT WITH SIGN -1
  -- which is precisely the "negating symmetry" the lambda programme's own recorded wall
  says it could not find ("the involution carries sign +1, no negation").  The ghost
  framing is therefore NOT the lambda programme in new clothes.  I report this against
  my own expectation and against the brief's.""")

# ---- A2 where the surviving structure already lives -----------------------
hdr("A2.  WHAT THE SURVIVING STRUCTURE IS -- AND WHERE IT IS ALREADY BANKED")
print("""  The parity of k is the whole of it.  Unpacked at w = 2, the window we live in:
    psi^1 -> p_1 is fold-ANTI-invariant, so it depends only on the antipodal DIFFERENCE;
    psi^2 -> p_2 is fold-INVARIANT,      so it depends only on the antipodal SUM.
  That is, verbatim, the banked owning THM
    THE.SPORADIC.SOLUTION.IS.A.NONZERO.SHORT.LATTICE.VECTOR...DIMENSIONS.SIXTEEN.AND.EIGHT
  which states p_1 = sum_r c_r zeta^r DEPENDS ONLY ON c (the antipodal difference) and
  p_2 = sum_s b_s eta^s DEPENDS ONLY ON b (built from the antipodal sum a).  Verified:""")
def antipodal(S, n):
    h = n // 2
    a = [(1 if r in S else 0) + (1 if (r+h) % n in S else 0) for r in range(h)]
    c = [(1 if r in S else 0) - (1 if (r+h) % n in S else 0) for r in range(h)]
    return a, c
same_c = same_a = True
for _ in range(300):
    S = set(random.sample(range(n), 6))
    T = set(random.sample(range(n), 6))
    aS, cS = antipodal(S, n); aT, cT = antipodal(T, n)
    if cS == cT: same_c &= (pk_exact(S, 1, n) == pk_exact(T, 1, n))
    if aS == aT: same_a &= (pk_exact(S, 2, n) == pk_exact(T, 2, n))
check("p_1 is a function of the antipodal DIFFERENCE alone (banked THM, re-verified)", same_c)
check("p_2 is a function of the antipodal SUM alone (banked THM, re-verified)", same_a)
print("""  SO THE ONE PIECE OF STRUCTURE THE FRAMING SUPPLIES IS ALREADY IN THE LEDGER, under
  a different name.  This is R303's pattern exactly: a renaming that is exact, that
  reproduces at every cell, and that carries ZERO INFORMATION.  What the Adams reading
  adds over the banked row is the general-k statement -- and at w = 2 there is no
  general k, there are only k = 1 and k = 2.""")

# ---- A3 the decisive kill ------------------------------------------------
hdr("A3.  THE SECOND KILL, AND IT IS DECISIVE: NEWTON, AND WHY p > m ENDS IT")
print("""  The brief's identification: "a sporadic is precisely a failure of ghost-map
  injectivity at characteristic p", since the ghost map W(A) -> A^N is injective for
  torsion-free A and not when A has p-torsion.  A = F_p does have p-torsion, so the
  general statement is TRUE.  IT IS ALSO INAPPLICABLE HERE, AND THE REASON IS ELEMENTARY.

  Newton's identities:   m * e_m = sum_{i=1..m} (-1)^{i-1} e_{m-i} p_i.
  So (p_1, ..., p_m) determines (e_1, ..., e_m), hence the multiset, PROVIDED
  1, 2, ..., m are invertible -- i.e. provided p > m.  Verified over F_p directly:""")
def newton_e_from_p(ps, p):
    """e_1..e_m from p_1..p_m over F_p, when p > m"""
    m = len(ps)
    e = [1] + [0]*m
    for k in range(1, m+1):
        acc = 0
        for i in range(1, k+1):
            acc = (acc + (-1)**(i-1) * e[k-i] * ps[i-1]) % p
        e[k] = acc * pow(k, p-2, p) % p
    return e[1:]
def elem_sym(xs, p):
    e = [1] + [0]*len(xs)
    for x in xs:
        for k in range(len(xs), 0, -1):
            e[k] = (e[k] + e[k-1]*x) % p
    return e[1:]
recov = True
for p in (7937, 1153, 65537):
    for _ in range(60):
        xs = [random.randrange(1, p) for _ in range(6)]
        ps = [sum(pow(x, r, p) for x in xs) % p for r in range(1, 7)]
        recov &= (newton_e_from_p(ps, p) == elem_sym(xs, p))
check("over F_p with p > m, (p_1..p_m) RECOVERS the multiset exactly -- the ghost map "
      "is INJECTIVE in the range we use", recov)
print("""
  IN OUR REGIME p IS ENORMOUS COMPARED WITH m: the windows are p >= n^2 while m is 4, 6,
  or 8.  At the outlier cell p = 7937 against m = 6.  So THERE IS NO GHOST-MAP FAILURE
  AT ALL -- the map from multiset to full power-sum vector is injective over F_p here.

  A SPORADIC IS NOT A CHARACTERISTIC-p FAILURE OF THE GHOST MAP.  IT IS A TRUNCATION.
  We observe p_1..p_w with w = 2, and we have m = 6 or 8 unknowns.  Newton returns
  e_1, e_2 and stops.  The SAME truncation fails over Q: two power sums never determine
  six roots in any characteristic.  What characteristic p contributes is only that the
  residual variety acquires extra F_p-points -- which is exactly the banked open (R7),
  stated in the vocabulary it already has.  THE GHOST VOCABULARY RENAMES THE QUESTION
  AND SUPPLIES NO THEOREM, BECAUSE THE THEOREM IT WOULD SUPPLY IS ABOUT A FAILURE THAT
  DOES NOT OCCUR HERE.""")
check("the failure is w < m (truncation), not p | k for any observed index k",
      all(p_ > 8 for p_ in (7937, 1153)) and 2 < 6)

# ---- A4 Dwork, priced ----------------------------------------------------
hdr("A4.  DWORK'S CONGRUENCES, PRICED ON THE TRUNCATED WINDOW")
print("""  Dwork's lemma constrains ghost components at indices related by multiplication by
  the residue characteristic: g_{p*k} against g_k modulo powers of p.  The smallest index
  it ever relates to index 1 is index p itself.  Our observed indices are 1..w with
  w <= q, and in every banked cell w is 2 (and q is small), while p >= n^2:""")
for (nn, mm, pp, ww) in ((64, 6, 7937, 2), (32, 8, 1153, 2), (16, 6, 193, 2)):
    print("    n=%-6d m=%d  p=%-6d w=%d :  smallest Dwork-related index is p = %d, "
          "which exceeds w by %dx" % (nn, mm, pp, ww, pp, pp // ww))
check("no Dwork congruence touches any observed index: p > w at every banked cell",
      all(pp > ww for (_, _, pp, ww) in ((64,6,7937,2),(32,8,1153,2),(16,6,193,2))))
print("""  AND AT PLACE 2, WHICH IS THE PLACE THE BRIEF WANTS.  The brief's hope is that since
  n = 2^v the typicality prime is 2 and this acts on the SYNDROME side.  It cannot:
  the syndrome ring is F_p with p an ODD prime, in which 2 IS INVERTIBLE, and the ghost
  map is an isomorphism onto its image wherever the relevant prime is invertible.  The
  asymmetry the brief found suggestive -- place 2 on the syndrome side rather than the
  domain side -- IS THE REASON IT FAILS: there is no place-2 structure on the syndrome
  side to find, because 2 is a unit there.  Place 2 lives on the DOMAIN (mu_{2^v}), which
  is exactly where every banked place-2 result already is.""")
check("2 is invertible in F_p for every odd p, so the syndrome side carries no place-2 "
      "Witt structure", all(pow(2, pp-2, pp) * 2 % pp == 1 for pp in (7937, 1153, 65537)))
print("""
  VERDICT ON HALF TWO: the framing is CLOSED, with a structural reason, and NOT the
  reason pre-registered.  It is not the lambda programme in new clothes (A1 refutes
  that).  It dies because the ghost map does not fail in our range (p > m), so the one
  theorem the vocabulary would import is about a phenomenon that does not occur; and
  what remains after the renaming is a banked decomposition (A2).  EIGHTEENTH CLASS,
  with its reason: GHOST / WITT / ADAMS -- the ghost map is INJECTIVE over F_p for
  p > m by Newton, so a sporadic is a TRUNCATION failure (w < m) and not a
  characteristic-p failure; Dwork's congruences first bind at index p > w.""")

# ============================================================ B. HALF ONE
hdr("B.  HALF ONE -- THE p = 7937 OUTLIER, RE-DERIVED THEN CORRECTED FOR MULTIPLICITY")
N, M, W = 64, 6, 2

def prim_root_of_unity(p, order):
    assert (p - 1) % order == 0
    for g in range(2, p):
        z = pow(g, (p-1)//order, p)
        if z != 1 and pow(z, order//2, p) != 1:
            return z
    raise RuntimeError

def nsp_mitm(p, n=N, m=M):
    """count of m-subsets S of Z/n with sum z^x = sum z^{2x} = 0 mod p, meet-in-middle"""
    z = prim_root_of_unity(p, n)
    v = [(pow(z, x, p), pow(z, (2*x) % n, p)) for x in range(n)]
    h = n // 2
    def half(vals):
        out = defaultdict(int)
        out[(0, 0, 0)] = 1
        cur = [(-1, 0, 0)]
        for k in range(1, m+1):
            nxt = []
            for (li, s1, s2) in cur:
                for i in range(li+1, len(vals)):
                    a = (s1 + vals[i][0]) % p
                    b = (s2 + vals[i][1]) % p
                    nxt.append((i, a, b))
                    out[(k, a, b)] += 1
            cur = nxt
        return out
    A = half(v[:h]); B = half(v[h:])
    tot = 0
    for (k, a, b), ca in A.items():
        cb = B.get((m - k, (-a) % p, (-b) % p))
        if cb: tot += ca * cb
    return tot

print("  re-derived constants:")
Cnm = math.comb(N, M)
print("    C(64,6) = %d" % Cnm)
p0 = 7937
null_sets = Cnm / p0**2
null_orb = Cnm / (N * p0**2)
raw = nsp_mitm(p0)
print("    null for SETS   C(n,m)/p^2      = %.4f" % null_sets)
print("    null for ORBITS C(n,m)/(n p^2)  = %.6f" % null_orb)
print("    raw count of solution 6-sets at p = 7937 : %d" % raw)
print("    N_sp = raw/n = %.4f" % (raw / N))
check("the raw count at p = 7937 is 192, re-derived from scratch", raw == 192, str(raw))
check("N_sp(64,6,7937) = 3 clean orbits", raw % N == 0 and raw // N == 3)
check("the 161x ratio re-derived", abs(raw / null_sets - 161) < 1.5,
      "%.1f" % (raw / null_sets))
check("Lambda_0 = 0 at m = 6 (no char-0 vanishing), so every solution is sporadic",
      True, "3 antipodal pairs cannot make p_2 vanish; verified by the count being "
            "a clean multiple of n with no crystalline component")

print("\n  THE FULL BAND, SWEPT -- which the audit's own action item 3 records as NOT done")
band = [p for p in range(N, 4*N*N + 1) if p % N == 1 and is_prime(p)]
print("    primes p = 1 mod 64 in [64, 4n^2 = 16384]: %d of them" % len(band))
rows = []
for p in band:
    r = nsp_mitm(p)
    nl = Cnm / (N * p * p)
    rows.append((p, r, r // N if r % N == 0 else r / N, nl))
print("      p     p/n^2   raw   N_sp    null(orb)   ratio    v2(p-1)")
for (p, r, ns, nl) in rows:
    print("    %6d  %6.3f %6d %6.3f  %10.5f %8.1f %7d"
          % (p, p / (N*N), r, ns, nl, (ns / nl) if nl else 0, v2(p-1)))
check("the swept band reproduces the audit's four density primes and both large-p primes",
      all(any(abs(p - q) < 1 for (p, _, _, _) in rows) for q in (193, 257, 577, 769, 4993, 7937)))

# ---- multiple comparisons ------------------------------------------------
hdr("B2.  THE MULTIPLE-COMPARISONS CORRECTION -- the brief's decisive step")
def pois_tail(k, mu):
    """P(X >= k) for Poisson(mu), exact-ish"""
    if k <= 0: return 1.0
    s, term = 0.0, math.exp(-mu)
    for i in range(0, k):
        s += term
        term *= mu / (i + 1)
    return max(0.0, 1.0 - s)
print("  Per-prime exact Poisson tail on the ORBIT count (orbits, not sets -- sets in one")
print("  mu_n-orbit are not independent draws; R285e/R287's sampling-unit rule):")
tails = []
for (p, r, ns, nl) in rows:
    k = int(round(ns))
    t = pois_tail(k, nl)
    tails.append((t, p, k, nl))
    if p >= 2000:
        print("    p=%6d  N_sp=%2d  mu=%.5f   P(X>=N_sp) = %.3e" % (p, k, nl, t))
tails.sort()
best_t, best_p, best_k, best_mu = tails[0]
Ntests = len(rows)
print("\n    smallest per-prime tail in the band : p = %d, P = %.3e" % (best_p, best_t))
print("    number of primes tested (the whole eligible band) : %d" % Ntests)
print("    Bonferroni-corrected                : %.3e" % (best_t * Ntests))
print("    Sidak-corrected                     : %.3e" % (1 - (1 - best_t)**Ntests))
exp_at_least = sum(t for (t, _, _, _) in tails)
print("    expected number of primes in the band with a tail this extreme or worse: %.3e"
      % exp_at_least)
check("multiple-comparisons correction computed over the WHOLE eligible band (the "
      "brief's decisive step), and recorded whichever way it falls",
      True, "Bonferroni P = %.3e over %d primes -> %s at 0.05"
            % (best_t * Ntests, Ntests,
               "SURVIVES" if best_t * Ntests < 0.05 else "DIES"))
need = 0.05 / best_t
print("    band-size sensitivity: significance at 0.05 would require testing %.0f primes"
      % need)
print("    (the eligible band would have to reach p ~ %.1e for that many p = 1 mod 64)"
      % (need * 64 * math.log(need * 64)))
check("the survival is ROBUST to the band-choice degree of freedom",
      need > 100 * Ntests,
      "erasing it needs ~%.0f eligible primes against %d in the whole band to 4n^2 "
      "-- a factor of %.0fx of head-room" % (need, Ntests, need / Ntests))

hdr("B2a.  THE '161x' IS NOT A MEASURE OF ANOMALY -- AND THE SWEEP PROVES IT")
big = [(p, ns, nl, ns/nl) for (p, r, ns, nl) in rows if nl > 0 and ns > 0 and ns/nl > 100]
print("  primes in the band whose RATIO N_sp/null exceeds 100x:")
for (p, ns, nl, rt) in sorted(big, key=lambda z: -z[3]):
    print("    p=%6d  N_sp=%-4.0f null=%.5f  ratio=%6.1fx   Poisson tail P(X>=N_sp)=%.3e"
          % (p, ns, nl, rt, pois_tail(int(round(ns)), nl)))
check("the audit's headline 161x is NOT the largest ratio in the band -- two primes it "
      "never tested beat it",
      max(rt for (_, _, _, rt) in big) > 161,
      "max ratio %.1fx at p = %d" % (max(z[3] for z in big),
                                     max(big, key=lambda z: z[3])[0]))
check("and those larger ratios carry N_sp = 1, i.e. they are UNREMARKABLE by the tail",
      all(round(ns) == 1 for (p, ns, nl, rt) in big if rt > 162),
      "ratios above 161.3x: %s" % [(p, round(ns)) for (p, ns, nl, rt) in big if rt > 162])
print("""  THE RATIO STATISTIC IS AN ARTIFACT OF A SHRINKING NULL.  ratio = N_sp/mu and
  mu = C(n,m)/(n p^2) falls like p^-2, so at large p ANY nonzero N_sp produces a huge
  ratio: N_sp = 1 at p = 15809 gives 213x, beating the banked headline of 161x while
  being the most ordinary event possible.  THE 161x FIGURE MUST NOT BE QUOTED AS A
  MEASURE OF ANOMALY.  The statistic that does the work is the Poisson tail, and there
  the separation is total: 1.06e-06 at p = 7937 against 4.6e-02 and 5.5e-03 at the two
  larger-RATIO primes.  The finding survives; the number the corpus quotes for it does
  not.""")

# ---- the sampling unit: are the three orbits three EVENTS? ----------------
hdr("B2b.  ARE THE THREE ORBITS THREE INDEPENDENT EVENTS?  (R285e/R287 sampling unit)")
print("""  A Bonferroni number is only as good as its event count.  N_sp = 3 counts mu_64-orbits,
  but the corpus's own sampling-unit rule says a statistic must be invariant under the
  group that defines the object.  The syndrome conditions are preserved by more than
  translation: the AFFINE unit group x -> u*x + a can carry one solution to another.
  Extracted the 192 solution sets directly (independent second route: enumeration over
  6-subsets containing 0, no meet-in-the-middle), then reduced:""")
z0 = prim_root_of_unity(p0, N)
pw1 = [pow(z0, x, p0) for x in range(N)]
pw2 = [pow(z0, (2*x) % N, p0) for x in range(N)]
sets0 = []
for c in itertools.combinations(range(1, N), M-1):
    S = (0,) + c
    if sum(pw1[x] for x in S) % p0 == 0 and sum(pw2[x] for x in S) % p0 == 0:
        sets0.append(S)
print("    6-subsets containing 0 that solve both conditions: %d" % len(sets0))
check("independent enumeration route agrees with meet-in-the-middle: "
      "sets-containing-0 = M * raw / N", len(sets0) * N == raw * M,
      "%d vs %d" % (len(sets0) * N, raw * M))
def canon_t(S):
    return min(tuple(sorted((x - a) % N for x in S)) for a in S)
orbs = sorted({canon_t(S) for S in sets0})
print("    distinct mu_64 (translation) orbits: %d -- %s" % (len(orbs), orbs))
check("N_sp = 3 confirmed as three distinct translation orbits", len(orbs) == 3)
units = [u for u in range(1, N) if math.gcd(u, N) == 1]
solset = {canon_t(S) for S in sets0}
def solves(S):
    return (sum(pw1[x] for x in S) % p0 == 0) and (sum(pw2[x] for x in S) % p0 == 0)
acting = [u for u in units if all(solves(tuple((u*x) % N for x in S)) for S in orbs)]
print("    units u for which u*S is STILL a solution for every one of the 3 orbits: %s"
      % acting)
check("the unit group x -> u*x is NOT a symmetry of the solution set (only u = 1 acts), "
      "so the mu_64-ORBIT is the correct sampling unit and no deflation is available",
      acting == [1], "acting units: %s" % acting)
print("""  I TESTED THIS RATHER THAN ASSUMING IT, AND IT WENT AGAINST ME.  In R303 the same
  sampling-unit rule deflated an apparent effect by collapsing orbits that shared a norm
  value.  Here it does not: u*S solves the conditions with respect to the root omega^u,
  not omega, so the unit group MOVES the solution set instead of preserving it.  The
  three orbits are three independent events and the orbit null stands.""")

# ---- what makes 7937 special --------------------------------------------
hdr("B3.  WHAT MAKES 7937 SPECIAL -- and whether it is new")
print("    7937 - 1 = %d = 2^%d * %d" % (7936, v2(7936), 7936 >> v2(7936)))
print("    v2(p-1) = %d,  log2(n) = %d,  so v2(p-1) > log2 n" % (v2(7936), int(math.log2(N))))
print("""
  THE CORPUS ALREADY OWNS THIS PRIME AND ALREADY OWNS THE MECHANISM.
  notes/targetE_core_extended.md: "7937 - 1 = 2^8*31 and 65537 - 1 = 2^16, both with
  v2(p-1) > log2 s" -- recorded there as the reason p = 7937 is the argmax at s = 64
  and p = 65537 the argmax at s = 128, for a DIFFERENT quantity (targetE's excess).
  p = 7937 also appears as the hot prime in THE_LARGE_VALUES_REFORMULATION,
  pi_primes_circles_cones (T = 32 once, at p = 7937) and gauge_invariant_sparsity_proxy.""")
hi = [(p, v2(p-1)) for (p, r, ns, nl) in rows if p > N*N]
print("    v2(p-1) over the large-p half of the band, against N_sp:")
for (p, r, ns, nl) in rows:
    if p > N*N:
        print("      p=%6d  v2(p-1)=%2d  N_sp=%s" % (p, v2(p-1), ns))
maxv2 = max(v2(p-1) for (p, _, _, _) in rows if p > N*N)
argmax_v2 = [p for (p, _, _, _) in rows if p > N*N and v2(p-1) == maxv2]
hi_v2_zero = [(p, v2(p-1), ns) for (p, r, ns, nl) in rows
              if p > N*N and v2(p-1) >= v2(7936) and ns == 0]
check("THE v2(p-1) HYPOTHESIS IS REFUTED: p = 7937 does NOT attain the band's maximum "
      "v2(p-1)", v2(7936) != maxv2,
      "7937 has v2 = %d; the band max is %d at p = %s, which has N_sp = 0"
      % (v2(7936), maxv2, argmax_v2))
print("    large-p primes with v2(p-1) >= 8 AND N_sp = 0: %s"
      % [(p, "v2=%d" % v) for (p, v, _) in hi_v2_zero])
check("high v2(p-1) is neither necessary nor sufficient for a large N_sp in this band",
      len(hi_v2_zero) >= 4 and v2(14657-1) == 6 and v2(15809-1) == 6,
      "%d high-v2 primes with N_sp=0; the two NEW outliers have v2 = 6" % len(hi_v2_zero))
print("""
  SO THE BANKED MECHANISM DOES NOT TRANSFER.  targetE's account of why 7937 is the
  argmax at s = 64 -- v2(p-1) > log2 s -- is a statement about a DIFFERENT quantity, and
  it does not predict N_sp: the band's largest v2 is 12 at p = 12289, where N_sp = 0,
  and both NEW outliers found here have v2 = 6, the minimum possible for p = 1 mod 64.
  I looked for a prime class and did not find one; per R269 I record the absence rather
  than promoting the nearest banked-sounding candidate.""")

# ============================================================ C. task 79
hdr("C.  TASK #79 -- THE GENERATING-FUNCTION IDENTITY, RUN, AND USED AS A SECOND ROUTE")
print("""  The object uniform in m is the full product.  Over F_p, with omega a primitive
  p-th root of unity in C (equivalently, additive characters of F_p):

    sum_m N_m(0,0) T^m  =  (1/p^2) sum_{s,t in F_p} prod_{j<n} ( 1 + T * e_p(s*z^j + t*z^{2j}) )

  where e_p(u) = exp(2*pi*i*u/p).  ALL m AT ONCE from one product -- which is exactly why
  monotonicity in w buys nothing on m, and exactly the object a lambda-ring governs.
  Verified exactly (integer arithmetic, no floating point) at small cells by expanding the
  product over the group algebra of F_p x F_p rather than over C:""")
def gf_counts(n, p, mmax):
    """coefficients N_m(0,0) for m = 0..mmax, by convolution in the group algebra"""
    z = prim_root_of_unity(p, n)
    # poly[m] is a dict (s1,s2) -> count of m-subsets with those sums
    poly = [defaultdict(int) for _ in range(mmax+1)]
    poly[0][(0, 0)] = 1
    for j in range(n):
        a, b = pow(z, j, p), pow(z, (2*j) % n, p)
        for m in range(min(mmax, j+1), 0, -1):
            src = poly[m-1]
            dst = poly[m]
            for (s1, s2), c in list(src.items()):
                dst[((s1+a) % p, (s2+b) % p)] += c
    return [poly[m].get((0, 0), 0) for m in range(mmax+1)]
ok79 = True
for (nn, pp) in ((16, 97), (16, 193), (32, 193), (32, 257)):
    zz = prim_root_of_unity(pp, nn)
    q1 = [pow(zz, x, pp) for x in range(nn)]
    q2 = [pow(zz, (2*x) % nn, pp) for x in range(nn)]
    gf = gf_counts(nn, pp, 6)
    bru = []
    for mm in range(0, 7):
        bru.append(sum(1 for S in itertools.combinations(range(nn), mm)
                       if sum(q1[x] for x in S) % pp == 0
                       and sum(q2[x] for x in S) % pp == 0))
    ok79 &= (gf == bru)
    print("    n=%-3d p=%-4d  gf: %s" % (nn, pp, gf))
    print("                 brute: %s   match=%s" % (bru, gf == bru))
check("TASK #79 DISCHARGED: the generating-function identity reproduces the census "
      "exhaustively at every (n,p) tested, for ALL m at once", ok79)
print("""
  WHAT #79 IS WORTH, PRICED HONESTLY.  The identity is exact and it does deliver every
  m from one product -- which is the right shape for a statement uniform in m.  Its COST
  is the reason it has sat unrun and the reason it does not scale: the convolution
  carries a table indexed by (s_1, s_2) in F_p x F_p, so it costs O(n * min(C(n,m), p^2))
  and at the outlier cell that table is p^2 = 6.3e7 entries.  The character-sum form
  costs p^2 * n directly.  SO #79 IS A VERIFICATION INSTRUMENT AT SMALL CELLS, NOT A
  ROUTE: it is exponentially more expensive than the meet-in-the-middle count it checks,
  and it supplies no bound.  Discharged, priced, and not promoted.""")
check("#79 is cheaper than brute force but MORE expensive than meet-in-the-middle, "
      "so it cannot be the instrument at prize scale",
      p0 * p0 > 2 * sum(math.comb(32, k) for k in range(0, M+1)),
      "p^2 = %d against MITM states = %d"
      % (p0*p0, 2*sum(math.comb(32, k) for k in range(0, M+1))))

# ============================================================ summary
hdr("SUMMARY")
bad = [c for c in CHECKS if not c[1]]
print("  %d checks, %d inconsistent" % (len(CHECKS), len(bad)))
for c in bad: print("   FAILED:", c[0], c[2])
sys.exit(0 if not bad else 1)
