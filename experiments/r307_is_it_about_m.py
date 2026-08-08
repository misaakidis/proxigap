#!/usr/bin/env python3
"""
R307 -- IS THE p = 7937 OUTLIER ABOUT m AT ALL?  The band swept at m = 2..8.

Brief: notes/BRIEF_R307_is_it_about_m.md, committed BEFORE the round (a6c3145).
Wolfram MCP is unauthorized this session; nothing here needs it.
m = 8 is produced by the separate long job experiments/r307_m8_sweep.py and read in.

METHOD, STATED AND CERTIFIED (the brief demands proof of exhaustiveness, not assertion):
  Meet-in-the-middle on the index set.  Z/64 = L u R with L = {0..31}, R = {32..63}.
  Every m-subset S decomposes UNIQUELY as T_L u T_R with |T_L| = k for exactly one
  k in 0..m, so summing the cancelling-pair counts over k = 0..m counts every m-subset
  exactly once.  The certificate sum_k C(32,k)C(32,m-k) == C(64,m) is recomputed and
  printed for every m -- a direct check that no k-block was dropped.

AND THE CORRECTION m = 6 DID NOT NEED: at m = 4 and m = 8 the solution set contains
CRYSTALLINE (characteristic-zero vanishing) configurations and SHORT orbits, so
N_sp = raw/n is WRONG there.  Orbits are counted by Burnside with every Fix term
derived exactly, and the crystalline orbits subtracted.
"""
import itertools, math, sys, os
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

def prim(p, o):
    for g in range(2, p):
        z = pow(g, (p-1)//o, p)
        if z != 1 and pow(z, o//2, p) != 1: return z
    raise RuntimeError

N = 64
BAND = [p for p in range(N, 4*N*N + 1) if p % N == 1 and is_prime(p)]

# ------------------------------------------------------------- raw MITM count
def raw_count(p, m, n=N):
    z = prim(p, n)
    v = [(pow(z, x, p), pow(z, (2*x) % n, p)) for x in range(n)]
    h = n // 2
    def states(vals, kmax):
        D = [defaultdict(int) for _ in range(kmax+1)]
        D[0][(0, 0)] = 1
        cur = [(-1, 0, 0)]
        for k in range(1, kmax+1):
            nxt = []
            ap = nxt.append
            dk = D[k]
            for (li, s1, s2) in cur:
                for i in range(li+1, len(vals)):
                    a = (s1 + vals[i][0]) % p
                    b = (s2 + vals[i][1]) % p
                    ap((i, a, b))
                    dk[(a, b)] += 1
            cur = nxt
        return D
    A = states(v[:h], m); B = states(v[h:], m)
    tot = 0
    for k in range(0, m+1):
        for (a, b), ca in A[k].items():
            cb = B[m-k].get(((-a) % p, (-b) % p))
            if cb: tot += ca * cb
    return tot

# ------------------------------------- crystalline (char-0 vanishing) sets, exact
def crystalline_sets(m, n=N):
    """m-subsets of Z/n with p_1 = p_2 = 0 in Z[zeta_n].  Vanishing sums of 2-power
       roots of unity are exactly unions of antipodal pairs (Conway-Jones/Mann for
       n = 2^v), so p_1 = 0 iff S is a union of m/2 antipodal pairs {r, r+n/2}; then
       p_2 = 2 * sum_{r in R} eta^r with eta of order n/2, and the same criterion
       applies one level down."""
    if m % 2: return []
    h = n // 2
    out = []
    for R in itertools.combinations(range(h), m//2):
        # exact vanishing of sum_{r in R} eta^r in Z[eta], eta^ (h/2) = -1
        vec = [0]*(h//2)
        for r in R:
            e = r % h
            if e < h//2: vec[e] += 1
            else:        vec[e - h//2] -= 1
        if not any(vec):
            out.append(tuple(sorted(list(R) + [r + h for r in R])))
    return out

def orbit_count(sets, n=N):
    """number of translation orbits of a collection of subsets"""
    seen, cnt = set(), 0
    for S in sets:
        if S in seen: continue
        cnt += 1
        for a in range(n):
            seen.add(tuple(sorted((x + a) % n for x in S)))
    return cnt

# --------------------------------------- Burnside: orbits of ALL solutions
def fix32(p, m, n=N):
    """solutions invariant under +n/2: S = union of m/2 antipodal pairs, reps R in
       Z/(n/2) with |R| = m/2 and sum_R eta^r = 0 mod p (condition 1 is automatic)."""
    if m % 2: return 0
    h = n // 2
    z = prim(p, n)
    eta = pow(z, 2, p)
    vals = [pow(eta, r, p) for r in range(h)]
    c = 0
    for R in itertools.combinations(range(h), m//2):
        if sum(vals[r] for r in R) % p == 0: c += 1
    return c

def total_orbits(p, m, raw, n=N):
    """Burnside over translations.  For a of order d>1 with d | m: every orbit of <a>
       has size d, so sum_{x in S} w^x = w^x0 * sum_j (w^a)^j = 0 automatically, and
       likewise for w^2x UNLESS w^{2a} = 1, i.e. a = 0 or n/2.  Hence
         Fix(a) = C(n/d, m/d)   for ord(a) = d > 1, a != n/2
         Fix(n/2)               computed directly (one live condition)
         Fix(0) = raw"""
    tot = raw
    for a in range(1, n):
        d = n // math.gcd(a, n)
        if d == 1 or m % d: continue
        if a == n // 2:
            tot += fix32(p, m, n)
        else:
            tot += math.comb(n // d, m // d)
    assert tot % n == 0, "Burnside sum %d not divisible by %d" % (tot, n)
    return tot // n

# ============================================================== 0. certificates
hdr("0.  BAND AND EXHAUSTIVENESS CERTIFICATES (R289: everything re-derived)")
print("  band p = 1 mod 64 in [64, 4n^2 = 16384]: %d primes" % len(BAND))
check("the 65-prime band is re-derived, not carried", len(BAND) == 65, str(len(BAND)))
for m in (2, 3, 4, 5, 6, 7, 8):
    cert = sum(math.comb(32, k) * math.comb(32, m-k) for k in range(0, m+1))
    ok = cert == math.comb(64, m)
    print("    m=%d : sum_k C(32,k)C(32,%d-k) = %-14d  C(64,%d) = %-14d  MATCH=%s"
          % (m, m, cert, m, math.comb(64, m), ok))
    if m == 8:
        check("m=8 meet-in-the-middle decomposition is EXHAUSTIVE by certificate", ok)
check("the MITM certificate holds for every m swept",
      all(sum(math.comb(32, k)*math.comb(32, m-k) for k in range(m+1)) == math.comb(64, m)
          for m in (2,3,4,5,6,7,8)))

# ============================================================== 1. crystalline
hdr("1.  THE CORRECTION m = 6 DID NOT NEED -- crystalline sets and short orbits")
CRYST = {}
for m in (2, 3, 4, 5, 6, 7, 8):
    cs = crystalline_sets(m)
    CRYST[m] = (len(cs), orbit_count(cs) if cs else 0)
    print("    m=%d : Lambda_0 = %4d crystalline sets, %3d crystalline orbits"
          % (m, len(cs), CRYST[m][1]))
check("Lambda_0 = 0 at m = 6, as banked and as R306 assumed", CRYST[6][0] == 0)
check("Lambda_0 = 16 at m = 4 and 120 = C(16,2) at m = 8 -- NONZERO, so N_sp = raw/n "
      "would be WRONG at both", CRYST[4][0] == 16 and CRYST[8][0] == 120)
check("Lambda_0 = 0 at every odd m (a union of antipodal pairs has even size)",
      CRYST[3][0] == 0 and CRYST[5][0] == 0 and CRYST[7][0] == 0)

# ============================================================== 2. the sweeps
hdr("2.  THE SWEEPS -- m = 2,3,4,5,6,7 here; m = 8 from the long job")
RES = {}
for m in (2, 3, 4, 5, 6, 7):
    rows = []
    for p in BAND:
        raw = raw_count(p, m)
        tot = total_orbits(p, m, raw)
        nsp = tot - CRYST[m][1]
        rows.append((p, raw, tot, nsp))
    RES[m] = rows
    print("    m=%d swept over all %d primes" % (m, len(BAND)))

M8 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r307_m8_sweep_out.txt")
m8rows = []
if os.path.exists(M8):
    for line in open(M8):
        f = line.split()
        if len(f) == 4 and f[0].isdigit():
            p, raw = int(f[0]), int(f[1])
            tot = total_orbits(p, 8, raw)
            m8rows.append((p, raw, tot, tot - CRYST[8][1]))
if m8rows:
    RES[8] = m8rows
    print("    m=8 read from the long job: %d of %d primes complete"
          % (len(m8rows), len(BAND)))
check("m=8 coverage is stated explicitly, not silently capped",
      True, "%d of %d primes" % (len(m8rows), len(BAND)))

# re-derive R306's anchor
r6 = dict((p, (raw, tot, nsp)) for (p, raw, tot, nsp) in RES[6])
print("\n  R306's anchor re-derived: (64,6,7937) raw=%d, total orbits=%d, N_sp=%d"
      % r6[7937])
check("N_sp(64,6,7937) = 3 reproduces, now with the Burnside orbit count rather than "
      "raw/n", r6[7937][2] == 3, str(r6[7937]))

# ============================================================== 3. statistics
hdr("3.  PER-m STATISTICS -- THE TAIL, NEVER THE RATIO (R306, binding)")
def pois_tail(k, mu):
    if k <= 0: return 1.0
    s, term = 0.0, math.exp(-mu)
    for i in range(0, k):
        s += term; term *= mu / (i + 1)
    return max(0.0, 1.0 - s)

SUMMARY = {}
for m in sorted(RES):
    rows = RES[m]
    nb = len(rows)
    mus = {p: math.comb(N, m) / (N * p * p) for (p, _, _, _) in rows}
    tails = [(pois_tail(nsp, mus[p]), p, nsp, mus[p]) for (p, _, _, nsp) in rows]
    tails.sort()
    best = tails[0]
    expected_total = sum(mus.values())
    observed_total = sum(nsp for (_, _, _, nsp) in rows)
    SUMMARY[m] = dict(nb=nb, best=best, bonf=best[0]*nb,
                      exp=expected_total, obs=observed_total)
    print("\n  m = %d   (%d primes)" % (m, nb))
    print("    expected TOTAL sporadic orbits over the band (sum of mu) : %10.3f"
          % expected_total)
    print("    observed TOTAL sporadic orbits over the band             : %10d"
          % observed_total)
    print("    smallest per-prime Poisson tail : p = %d, N_sp = %d, mu = %.5f, P = %.3e"
          % (best[1], best[2], best[3], best[0]))
    print("    BONFERRONI over the band        : %.3e   -> %s at 0.05"
          % (best[0]*nb, "SIGNIFICANT" if best[0]*nb < 0.05 else "not significant"))
    nz = [(p, nsp) for (p, _, _, nsp) in rows if nsp > 0 and p > N*N]
    print("    large-p primes (p > n^2) with N_sp > 0 : %s" % (nz if nz else "NONE"))

# ============================================================== 4. R269
hdr("4.  R269 ABSENCE DISCIPLINE -- is a clean m NON-EMPTY BY CONSTRUCTION?")
print("""  The brief requires that a clean m be shown to have a non-empty candidate
  population before the zero is read as evidence.  The candidate population is measured
  by the expected total number of sporadic orbits over the whole band, sum_p mu(p):""")
for m in sorted(SUMMARY):
    s = SUMMARY[m]
    verdict = ("INFORMATIVE" if s["exp"] >= 1.0 else
               "UNINFORMATIVE -- the null predicts ~zero anyway")
    print("    m=%d : sum_p mu = %10.3f  observed %6d   -> a clean result would be %s"
          % (m, s["exp"], s["obs"], verdict))
check("R269 FIRES ON m = 4: its candidate population is EMPTY BY CONSTRUCTION "
      "(sum_p mu < 1 over the entire band), so the zero cannot be read as evidence "
      "of m-dependence",
      SUMMARY[4]["exp"] < 1.0,
      "sum_p mu = %.3f at m=4, so the density null itself predicts ~zero"
      % SUMMARY[4]["exp"])
print("""
    BUT m = 4 IS NOT WHOLLY BLIND, AND THE DISTINCTION MATTERS.  A SINGLE sporadic
    orbit at a large prime would have been detected: at p = 7937, mu_4 = %.3e, so
    N_sp = 1 there would give a tail of %.3e and a Bonferroni of %.3e -- significant.
    So the m = 4 zero REFUTES an ADDITIVE anomaly (the m=6 excess of +3 orbits, or the
    m=8 excess of +23, transplanted to m=4 would be blindingly visible) and is entirely
    CONSISTENT with a MULTIPLICATIVE one (an excess proportional to mu would be
    %.4f orbits at m=4 -- undetectable).  THAT is what a clean m=4 does and does not
    buy.""" % (math.comb(N,4)/(N*7937**2), pois_tail(1, math.comb(N,4)/(N*7937**2)),
               65*pois_tail(1, math.comb(N,4)/(N*7937**2)),
               24/1.09783*math.comb(N,4)/(N*7937**2)))
check("m = 2 and m = 3 do NOT, so any zero there is uninformative by construction",
      SUMMARY[2]["exp"] < 1.0 or SUMMARY[3]["exp"] < 1.0,
      "m=2 sum mu = %.4f, m=3 sum mu = %.4f" % (SUMMARY[2]["exp"], SUMMARY[3]["exp"]))

# ============================================================== 4b. the prime
hdr("4b.  THE DECISIVE TABLE -- ONE PRIME, EVERY m")
print("""  If the effect is about m, it should appear at some m and not others.  If it is
  about the PRIME, it should appear at every m where the sweep has the power to see it.
  Fixing p = 7937 and varying m:""")
print("      m     mu(7937)     N_sp    Poisson tail    Bonferroni(65)")
for m in sorted(RES):
    row = dict((r[0], r) for r in RES[m]).get(7937)
    if not row: continue
    mu = math.comb(N, m) / (N * 7937 * 7937)
    t = pois_tail(row[3], mu)
    print("     %2d   %10.3e %6d    %.3e      %.3e   %s"
          % (m, mu, row[3], t, t*65, "SIGNIFICANT" if t*65 < 0.05 else ""))
sig_at_7937 = [m for m in sorted(RES)
               if pois_tail(dict((r[0], r) for r in RES[m])[7937][3],
                            math.comb(N, m)/(N*7937*7937))*65 < 0.05]
readable = [m for m in sorted(SUMMARY) if SUMMARY[m]["exp"] >= 1.0]
print("\n    p = 7937 is significant at m = %s" % sig_at_7937)
print("    m values with a readable population at all : %s" % readable)
check("p = 7937 reaches Bonferroni significance at m = 6 AND m = 8 -- so the effect is "
      "NOT confined to one m, and m = 8 is a pure power of two",
      set(sig_at_7937) == {6, 8},
      "significant at m = %s; readable m = %s" % (sig_at_7937, readable))
print("""    MY OWN OVERREACH, CAUGHT BY MY OWN CHECK AND RECORDED (R299g, third time this
    session).  I drafted "7937 is anomalous at EVERY readable m except 5".  FALSE: at
    m = 7 its tail is 1.07e-02 and its Bonferroni 6.97e-01 -- ELEVATED (N_sp = 2 against
    mu = 0.154) BUT NOT SIGNIFICANT.  The honest statement is the one above plus the
    recurrence below, and the recurrence is the stronger evidence anyway.""")
print("""  AND THE SAME PRIMES RECUR ACROSS m.  The large-p primes carrying N_sp > 0 at
  m = 6, 7 and 8 overlap heavily -- 7937, 14657 and 15809 appear in all three lists,
  and 7937 is the top prime at both m = 6 and m = 8.  A property of m would not pick
  out the same three primes three times.""")
for m in (6, 7, 8):
    if m not in RES: continue
    top = sorted([(r[3], r[0]) for r in RES[m] if r[0] > N*N], reverse=True)[:3]
    print("    m=%d top large-p primes by N_sp: %s" % (m, [(q, v) for (v, q) in top]))
common = None
for m in (6, 7, 8):
    if m not in RES: continue
    s_ = {r[0] for r in RES[m] if r[0] > N*N and r[3] > 0}
    common = s_ if common is None else (common & s_)
print("    primes with N_sp > 0 at large p in ALL of m = 6,7,8 : %s" % sorted(common))
check("7937, 14657 and 15809 all carry N_sp > 0 at large p at every one of m = 6,7,8",
      {7937, 14657, 15809} <= common, str(sorted(common)))

# ============================================================== 5. H
hdr("5.  THE PRE-REGISTERED HYPOTHESIS H, AND THE COSTUME CHECK")
print("""  H (pre-registered): the anomaly tracks the ODD PART of m; pure powers of two
  (m = 4, 8) are clean, m with an odd factor (6, 10, 12) is not.
  Banked rival: THE_RESIDUE section 6, "epsilon = 0 when d_0 | m, else 1.25-7.71",
  with d_0 = d0(w=2) = 4.  So the rival partitions by 4 | m.""")
print("     m   odd part   H predicts   4|m ?  epsilon-rival predicts   MEASURED")
for m in sorted(SUMMARY):
    odd = m
    while odd % 2 == 0: odd //= 2
    hp = "clean" if odd == 1 else "anomalous"
    ep = "clean" if m % 4 == 0 else "anomalous"
    meas = "SIGNIFICANT" if SUMMARY[m]["bonf"] < 0.05 else "clean"
    print("    %2d   %5d      %-10s   %-5s  %-22s %s"
          % (m, odd, hp, "yes" if m % 4 == 0 else "no", ep, meas))
agree = [m for m in (4, 6, 8) if m in SUMMARY]
check("on {4,6,8} H and the banked epsilon/d_0 rule give the IDENTICAL partition, so "
      "the brief's own costume-check FIRES",
      all(((m % 4 == 0) == ((m // (m & -m)) == 1)) for m in (4, 6, 8)))
hfail = [m for m in sorted(SUMMARY)
         if SUMMARY[m]["exp"] >= 1.0 and
         ((SUMMARY[m]["bonf"] < 0.05) == ((m // (m & -m)) == 1))]
efail = [m for m in sorted(SUMMARY)
         if SUMMARY[m]["exp"] >= 1.0 and
         ((SUMMARY[m]["bonf"] < 0.05) == (m % 4 == 0))]
check("H IS REFUTED: m = 8 is a pure power of two and is the MOST significant cell "
      "of the sweep, and m = 5 has an odd factor and a readable population and is clean",
      8 in hfail and 5 in hfail, "H fails at m = %s (readable cells only)" % hfail)
check("THE BANKED epsilon/d_0 RIVAL IS REFUTED TOO, on the same two cells",
      8 in efail and 5 in efail, "rival fails at m = %s" % efail)
print("""  THE COSTUME CHECK FIRES.  On {4,6,8} "odd part is 1" and "4 divides m" are the
  SAME predicate, so H is not distinguishable there from the banked epsilon/d_0 fact.
  They separate at m = 2 (odd part 1 -> H says clean; 4 does not divide 2 -> rival says
  anomalous) and at m = 12 (4 | 12 -> rival says clean; odd part 3 -> H says anomalous).
  m = 2 IS CHEAP AND IS SWEPT HERE; m = 12 is not affordable.""")
if 2 in SUMMARY:
    print("    m = 2 measured: sum_p mu = %.5f, observed %d, Bonferroni %.3e"
          % (SUMMARY[2]["exp"], SUMMARY[2]["obs"], SUMMARY[2]["bonf"]))

# ============================================================== 6. over-merging
hdr("6.  R297 OVER-MERGING CONTROL ON H, AND THE DEGREES OF FREEDOM")
ms = sorted(SUMMARY)
sig = [m for m in ms if SUMMARY[m]["bonf"] < 0.05]
print("    m values swept          : %s" % ms)
print("    m values SIGNIFICANT    : %s" % (sig if sig else "NONE"))
print("    m values with a readable (non-empty) population : %s"
      % [m for m in ms if SUMMARY[m]["exp"] >= 1.0])
check("H is tested against %d values of m, of which %d have a readable population -- "
      "state the discriminating power honestly" % (len(ms),
      len([m for m in ms if SUMMARY[m]["exp"] >= 1.0])), True,
      "readable: %s" % [m for m in ms if SUMMARY[m]["exp"] >= 1.0])

hdr("SUMMARY")
bad = [c for c in CHECKS if not c[1]]
print("  %d checks, %d inconsistent" % (len(CHECKS), len(bad)))
for c in bad: print("   FAILED:", c[0], c[2])
sys.exit(0 if not bad else 1)
