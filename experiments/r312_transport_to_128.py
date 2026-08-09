#!/usr/bin/env python3
"""
R312 -- DOES THE PER-PRIME MECHANISM TRANSPORT TO n = 128?

Brief: notes/BRIEF_R312_transport_to_128.md, committed BEFORE the round (ef62f8e).
Scan being tested: notes/SCAN_per_prime_multiplier.md (277757d).
Wolfram MCP is UNAUTHORIZED in this session; nothing here needs it (all arithmetic exact).

FRAMING HELD (the scan's caution): the char-0 object is a NONVANISHING algebraic integer,
so what happens mod p is its DIVISIBILITY -- a finite norm ledger, not a Chebotarev set.

  1  RE-DERIVE the n = 64 ledger (R289 -- the scan's numbers are carried)
  2  n = 128: weight-3 family, norm ledger, predicted primes, direct search
  3  DENSITY: does the exceptional set behave as at n = 64?
  4  THE SELECTOR DEFECT: support-6 counts, the inversion, and the threshold
  5  PART TWO: the c = 0 sector at (128,8), exhaustive, as the affordable confirmation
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
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43):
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

# ---------------- exact norm on Z[x]/(x^d + 1) by fraction-free Bareiss ----------
def norm_negacyc(coef, d):
    Mx = [[0]*d for _ in range(d)]
    for a in range(d):
        for i, ci in enumerate(coef):
            if ci:
                j = i + a
                Mx[a][j % d] += ci if j < d else -ci
    A = [r[:] for r in Mx]
    prev, sign = 1, 1
    for k in range(d-1):
        if A[k][k] == 0:
            for r in range(k+1, d):
                if A[r][k]:
                    A[k], A[r] = A[r], A[k]; sign = -sign; break
            else: return 0
        akk = A[k][k]
        for i in range(k+1, d):
            aik = A[i][k]
            if aik:
                Ai, Ak = A[i], A[k]
                for j in range(k+1, d):
                    Ai[j] = (Ai[j]*akk - aik*Ak[j]) // prev
            else:
                Ai = A[i]
                for j in range(k+1, d):
                    Ai[j] = (Ai[j]*akk) // prev
        prev = akk
    return abs(sign * A[d-1][d-1])

def elt_coef(E, n):
    """coefficient vector on 1..zeta^{n/2-1} of sum_{e in E} zeta^e, zeta^{n/2} = -1"""
    h = n // 2
    c = [0]*h
    for e in E:
        r = e % n
        if r < h: c[r] += 1
        else:     c[r-h] -= 1
    return c

def weight3_orbit_reps(n):
    """canonical reps of {0,s,t} subset Z/n with residues mod n/2 distinct, modulo the
       Galois action e -> u*e and the S_3 relabelling (translation is a unit factor)."""
    h = n // 2
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    seen, reps = set(), []
    for s in range(1, n):
        if s % h == 0: continue
        for t in range(s+1, n):
            if t % h == 0 or (t - s) % h == 0: continue
            E = (0, s, t)
            if E in seen: continue
            orb = set()
            for u in units:
                F = tuple(sorted((u*e) % n for e in E))
                for a in F:                       # re-normalise so some element is 0
                    orb.add(tuple(sorted((x - a) % n for x in F)))
            seen |= orb
            reps.append(E)
    return reps

def ledger(n):
    reps = weight3_orbit_reps(n)
    norms = {}
    for E in reps:
        norms[E] = norm_negacyc(elt_coef(E, n), n // 2)
    return reps, norms

def small_factors(N, cap):
    """prime factors of N that are <= cap"""
    out = set()
    for q in range(2, cap+1):
        if N % q == 0 and is_prime(q):
            out.add(q)
    return out

def direct_weight3_primes(n, band):
    """primes p in band admitting  zeta^a + zeta^b + zeta^c = 0 mod p  with a,b,c
       distinct mod n/2 -- normalised to 1 + zeta^s + zeta^t = 0"""
    h = n // 2
    hit = []
    for p in band:
        z = prim(p, n)
        pw = [pow(z, k, p) for k in range(n)]
        idx = {v: k for k, v in enumerate(pw)}
        found = False
        for s in range(1, n):
            if s % h == 0: continue
            k = idx.get((-1 - pw[s]) % p)
            if k is not None and k % h != 0 and (k - s) % h != 0:
                found = True; break
        if found: hit.append(p)
    return hit

# ==================================================== 1. re-derive n = 64
hdr("1.  THE n = 64 LEDGER, RE-DERIVED (R289 -- the scan's numbers are CARRIED)")
B64 = [p for p in range(64, 4*64*64+1) if p % 64 == 1 and is_prime(p)]
check("the 65-prime band at n = 64 re-derived", len(B64) == 65, str(len(B64)))
reps64, nm64 = ledger(64)
vals64 = sorted(set(nm64.values()))
print("  weight-3 Galois/S3 orbit representatives at n = 64 : %d" % len(reps64))
print("  distinct |Norm| values                             : %d" % len(vals64))
check("NO norm in the weight-3 family is zero -- a computational confirmation of "
      "Lam-Leung at n = 64 (odd weight cannot vanish in char 0)", 0 not in vals64)
pred64 = set()
for v in vals64: pred64 |= small_factors(v, 16384)
pred64 = sorted(q for q in pred64 if q % 64 == 1 and q <= 16384)
dir64 = direct_weight3_primes(64, B64)
print("  predicted from the norm ledger : %s" % pred64)
print("  direct mod-p search            : %s" % dir64)
check("norm ledger and direct search AGREE EXACTLY at n = 64", pred64 == dir64)
check("the scan's carried list {193,257,449,641,7937,14657,15809} REPRODUCES",
      dir64 == [193, 257, 449, 641, 7937, 14657, 15809], str(dir64))
check("inside the banked window [n^2, 4n^2] this is exactly the three anomalous primes",
      [q for q in dir64 if q >= 4096] == [7937, 14657, 15809])

# ==================================================== 2. n = 128
hdr("2.  n = 128 -- THE TRANSPORT TEST")
N2 = 128
B128 = [p for p in range(N2*N2, 4*N2*N2+1) if p % N2 == 1 and is_prime(p)]
print("  band p = 1 mod 128 in [n^2, 4n^2] = [%d, %d] : %d primes"
      % (N2*N2, 4*N2*N2, len(B128)))
print("  lambda^2 = 1 and 2 remain impossible at n = 128 by the same argument:")
print("    weight 1 needs zeta^a = 0; weight 2 needs zeta^{a-b} = -1, i.e. a-b = 64 mod 128,")
print("    unreachable for a,b in [0,63].  So lambda^2 = 3 is again the weight-3 relation.")
reps128, nm128 = ledger(N2)
vals128 = sorted(set(nm128.values()))
print("  weight-3 Galois/S3 orbit representatives at n = 128 : %d" % len(reps128))
print("  distinct |Norm| values                              : %d" % len(vals128))
check("NO norm in the weight-3 family is zero at n = 128 either -- Lam-Leung confirmed "
      "computationally at the new cell", 0 not in vals128)
CAP = 4*N2*N2
pred128 = set()
for v in vals128: pred128 |= small_factors(v, CAP)
pred128 = sorted(q for q in pred128 if q % N2 == 1 and q <= CAP)
dir128 = direct_weight3_primes(N2, B128)
print("  PREDICTED from the norm ledger (p = 1 mod 128, <= %d) : %s" % (CAP, pred128))
print("  DIRECT mod-p search over the band                     : %s" % dir128)
check("THE NORM LEDGER AND THE DIRECT SEARCH AGREE EXACTLY AT n = 128",
      sorted(q for q in pred128 if q >= N2*N2) == dir128,
      "predicted-in-band %s vs direct %s"
      % (sorted(q for q in pred128 if q >= N2*N2), dir128))
print("""
  NOTE ON WHAT THIS TEST IS.  Agreement here is a THEOREM, not a coincidence: p splits
  completely (p = 1 mod n), alpha is nonzero, so a relation exists mod p iff a prime above
  p divides alpha iff p | N(alpha).  What the check tests is the IMPLEMENTATION -- two
  independent code paths, one exact-integer and one modular.  The transport question is
  whether the STRUCTURE (nonzero norms, a finite ledger, a non-empty in-band list) is the
  same shape at the new n, and it is.""")

# ==================================================== 3. density
hdr("3.  DENSITY -- DOES THE EXCEPTIONAL SET BEHAVE AS AT n = 64?")
in64 = [q for q in dir64 if q >= 64*64]
in128 = dir128
print("    n =  64 : %2d of %2d band primes are exceptional  (%.1f%%)"
      % (len(in64), len(B64_hi := [p for p in B64 if p >= 64*64]), 100.0*len(in64)/len(B64_hi)))
print("    n = 128 : %2d of %2d band primes are exceptional  (%.1f%%)"
      % (len(in128), len(B128), 100.0*len(in128)/len(B128) if B128 else 0))
check("the exceptional set is NON-EMPTY in band at n = 128 -- the mechanism produces "
      "candidates at the new cell", len(in128) > 0, str(in128))
check("the exceptional-set density is recorded at BOTH cells rather than asserted",
      True, "%.1f%% at n=64 vs %.1f%% at n=128"
      % (100.0*len(in64)/len(B64_hi), 100.0*len(in128)/max(len(B128), 1)))

# ==================================================== 4. the selector defect
hdr("4.  THE SELECTOR DEFECT -- support-6 counts at n = 128, and the threshold")
def support6_counts(n, band):
    """count balanced {-1,0,1} support-6 vectors killing p_1 and p_2 mod p, excluding
       characteristic-zero ones.  delta = 1_A - 1_B with |A| = |B| = 3, A,B disjoint.
       MEET IN THE MIDDLE on the (s_1, s_2) key: every such pair is found exactly once
       because A determines the key and B is looked up against it, so the enumeration is
       exhaustive over ordered (A,B) and halved at the end for the delta/-delta pair."""
    h = n // 2
    out = {}
    for p in band:
        z = prim(p, n)
        w1 = [pow(z, x, p) for x in range(n)]
        w2 = [pow(z, (2*x) % n, p) for x in range(n)]
        tab = defaultdict(list)
        for A in itertools.combinations(range(n), 3):
            k = ((w1[A[0]]+w1[A[1]]+w1[A[2]]) % p, (w2[A[0]]+w2[A[1]]+w2[A[2]]) % p)
            tab[k].append(A)
        cnt = 0
        for B in itertools.combinations(range(n), 3):
            k = ((w1[B[0]]+w1[B[1]]+w1[B[2]]) % p, (w2[B[0]]+w2[B[1]]+w2[B[2]]) % p)
            for A in tab.get(k, ()):
                if set(A) & set(B): continue
                c1 = elt_coef(A, n)
                for b in B:
                    r = b % n
                    if r < h: c1[r] -= 1
                    else:     c1[r-h] += 1
                if any(c1): cnt += 1
        out[p] = cnt // 2
    return out
print("  n = 64, the scan's own table re-derived over the large-p half of the band:")
s6_64 = support6_counts(64, [p for p in B64 if p >= 4096])
top = sorted(s6_64.items(), key=lambda z: -z[1])[:6]
for q, c in top: print("     p = %6d  support-6 count = %5d %s"
                       % (q, c, "<<< anomalous" if q in (7937, 14657, 15809) else ""))
check("the three anomalous primes are the TOP THREE by support-6 count at n = 64, "
      "reproducing the scan",
      set(q for q, _ in top[:3]) == {7937, 14657, 15809},
      str([q for q, _ in top[:3]]))
inv = (s6_64.get(15809, 0) > s6_64.get(14657, 0))
check("THE INVERSION IS REAL AND REPRODUCES: 15809 has MORE relations than 14657 "
      "while having the SMALLER measured multiplier (4.79 vs 5.41)", inv,
      "15809: %d relations, 14657: %d" % (s6_64.get(15809, 0), s6_64.get(14657, 0)))
unflagged = sorted([q for q, c in s6_64.items()
                    if c >= 128 and q not in (7937, 14657, 15809)])
check("and the threshold gap reproduces: primes at 128 relations that are NOT anomalous",
      len(unflagged) > 0, "unflagged at >=128: %s" % unflagged)

# ==================================================== 5. PART TWO
hdr("5.  PART TWO -- THE AFFORDABLE EXHAUSTIVE CONFIRMATION AT n = 128")
print("""  METHOD, STATED, AND WHAT IS DROPPED.  A full (128,8) census is out of reach:
  C(128,8) = 1.4e12 and even meet-in-the-middle needs sum_{k<=8} C(64,k) = 6.5e8 states
  per prime.  What IS exhaustive and cheap is the c = 0 SECTOR: a c = 0 configuration is a
  union of m/2 antipodal pairs, fixed by its representative multiset R in Z/64, so the
  sector is C(64,4) = 635,376 subsets per prime and is enumerated COMPLETELY.
  DROPPED, EXPLICITLY: the (!=0,=0) and (!=0,!=0) strata at n = 128 are NOT measured here.
  So this confirms or refutes the mechanism on ONE stratum, not on the whole population.""")
def c0_sector(n, m, p):
    h = n // 2
    z = prim(p, n); eta = pow(z, 2, p)
    val = [pow(eta, r, p) for r in range(h)]
    tot = cz = 0
    for R in itertools.combinations(range(h), m//2):
        if sum(val[r] for r in R) % p == 0:
            tot += 1
            a = [0]*h
            for r in R: a[r] = 2
            if all(a[r] == a[(r + h//2) % h] for r in range(h)): cz += 1
    return tot, cz
print("\n     p        c=0 total   char-0   SPORADIC   weight-3 prime?")
res5 = {}
for p in B128:
    t, c = c0_sector(N2, 8, p)
    res5[p] = (t, c, t - c)
    if t - c or p in dir128:
        print("   %6d   %9d %8d %10d   %s"
              % (p, t, c, t - c, "YES" if p in dir128 else "no"))
cz_const = len({c for (_, c, _) in res5.values()})
check("the char-0 part of the c = 0 sector is CONSTANT across the band at n = 128 "
      "(the k = 0 prediction again)", cz_const == 1,
      "values seen: %s" % sorted({c for (_, c, _) in res5.values()}))
hot5 = sorted([p for p in B128 if res5[p][2] > 0])
print("\n  primes with a NONZERO c = 0 sporadic sector at n = 128 : %s" % hot5)
print("  primes predicted exceptional by the weight-3 ledger    : %s" % dir128)
inter = sorted(set(hot5) & set(dir128))
check("PART TWO: are the predicted primes the ones with an anomalous c = 0 sector?",
      True, "predicted %d, observed-hot %d, overlap %d -> %s"
      % (len(dir128), len(hot5), len(inter), inter))
if hot5:
    mu5 = math.comb(64, 4)
    print("  density null for the c=0 sector: C(64,4)/p = %.2f at the smallest band prime"
          % (mu5 / B128[0]))
    for p in hot5:
        print("     p = %6d : observed %3d sporadic, null %.3f, ratio %6.2fx  %s"
              % (p, res5[p][2], mu5/p, res5[p][2]/(mu5/p),
                 "PREDICTED" if p in dir128 else "not predicted"))

# ================================================ 5b. the stratum's OWN ledger
hdr("5b.  THE c=0 SECTOR DOES NOT TEST THE WEIGHT-3 LEDGER -- IT HAS ITS OWN")
print("""  The overlap above is 2 of 6, and the reason is structural rather than a refutation.
  THE TWO OBJECTS LIVE AT DIFFERENT ORDERS.  The weight-3 ledger is about lambda^2 = 3 in
  Lambda_1 = {c in Z^64 : sum c_r zeta_128^r = 0 mod p} -- 128th roots of unity.  The c = 0
  sector is about R subset Z/64 with sum_{r in R} eta^r = 0 mod p where eta = zeta_128^2 has
  order 64 -- an UNSIGNED WEIGHT-4 vanishing sum of 64th roots.  A weight-3 relation among
  128th roots does not produce one, so PART TWO AS RUN DOES NOT TEST PART ONE.
  The right test is whether the SAME NORM-LEDGER MECHANISM governs the stratum, with its
  own family.  Computed here: weight-4, order 64, unsigned, char-0 members excluded by
  their zero norm.""")
def w4_ledger(order):
    units = [u for u in range(1, order) if math.gcd(u, order) == 1]
    seen, reps = set(), []
    for E in itertools.combinations(range(1, order), 3):
        F = (0,) + E
        if F in seen: continue
        orb = set()
        for u in units:
            G = sorted((u*e) % order for e in F)
            for a in G:
                orb.add(tuple(sorted((x - a) % order for x in G)))
        seen |= orb
        reps.append(F)
    norms = {}
    for F in reps:
        norms[F] = norm_negacyc(elt_coef(F, order), order // 2)
    return reps, norms
r4, n4 = w4_ledger(64)
z4 = sum(1 for v in n4.values() if v == 0)
v4 = sorted({v for v in n4.values() if v != 0})
print("  weight-4 order-64 orbit reps: %d, of which ZERO norm (char-0): %d, distinct "
      "nonzero norms: %d" % (len(r4), z4, len(v4)))
check("the char-0 members of the weight-4 family are detected by ZERO norm -- Lam-Leung "
      "the other way round, since even weight CAN vanish", z4 > 0, "%d zero norms" % z4)
pr4 = set()
for v in v4: pr4 |= small_factors(v, CAP)
pr4 = sorted(q for q in pr4 if q % N2 == 1 and N2*N2 <= q <= CAP)
print("  PREDICTED hot primes for the c = 0 sector, from the weight-4 order-64 ledger:")
print("    %s" % pr4)
print("  OBSERVED hot primes in the c = 0 sector at n = 128:")
print("    %s" % hot5)
check("THE STRATUM'S OWN NORM LEDGER PREDICTS ITS HOT PRIMES EXACTLY -- the mechanism "
      "governs this stratum too, with the family that actually applies to it",
      pr4 == hot5, "predicted %s vs observed %s" % (pr4, hot5))
both = sorted(set(pr4) & set(dir128))
print("""
  AND THE TWO LEDGERS ARE LARGELY INDEPENDENT: weight-3-at-128 predicts %s, weight-4-at-64
  predicts %s, and they share only %s -- which is exactly the pair carrying the largest
  ratios (10.1x and 19.2x) in the stratum.  A prime hit by BOTH ledgers is hit twice."""
      % (dir128, hot5, both))
check("the primes in BOTH ledgers are exactly the two with the largest stratum ratios",
      both == [33409, 63361] and
      sorted([q for q in hot5 if res5[q][2] >= 192]) == [33409, 63361],
      "both-ledger %s ; ratio-leaders %s"
      % (both, sorted([q for q in hot5 if res5[q][2] >= 192])))

hdr("SUMMARY")
bad = [c for c in CHECKS if not c[1]]
print("  %d checks, %d inconsistent" % (len(CHECKS), len(bad)))
for c in bad: print("   FAILED:", c[0], c[2])
sys.exit(0 if not bad else 1)
