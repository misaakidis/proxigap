#!/usr/bin/env python3
"""
R300 -- IS THE SPORADIC LATTICE AN IDEAL LATTICE?  THE ZETA-STABILITY TEST.

Brief: notes/BRIEF_R300_zeta_stability.md (committed BEFORE the round, 19c5ec6).
Owning row: THE.SPORADIC.SOLUTION.IS.A.NONZERO.SHORT.LATTICE.VECTOR.AND.THE.TWO.
CONDITIONS.LIVE.IN.DIMENSIONS.SIXTEEN.AND.EIGHT  [THM]

Everything re-derived from scratch (R289).  Pure stdlib -- no numpy, no sympy,
no fpylll, no Wolfram.  Shares no code with r297/r299.

Cell owned by this round: (n, m) = (32, 8).  R301 owns (128, 2) and the cost model.

Sections
  0.  window, primes, primitive roots            re-derived
  1.  THE NORM QUESTION -- settled from the row's own definition   [PRE-REGISTERED KILL]
  2.  the lattices Lambda_1, Lambda_2; covolume by determinant, not citation
  3.  ZETA-STABILITY: is Lambda_1 an ideal?  is Lambda_2?
  4.  lambda_1 exactly (LLL + Fincke-Pohst), against BOTH bounds
  5.  the cutoff B and the sign of (B - lambda_1)
  6.  THE MINKOWSKI EXISTENCE-FORCING CRITERION, tested rather than asserted
  7.  R296 SEPARATOR PROMPT
  8.  R297 OVER-MERGING CONTROL
"""

from fractions import Fraction
import itertools, math, sys

CHECKS = []
def check(name, cond, detail=""):
    CHECKS.append((name, bool(cond), detail))
    print(("  OK   " if cond else "  FAIL ") + name + (("  | " + detail) if detail else ""))
    return cond

def hdr(s):
    print("\n" + "=" * 78); print(s); print("=" * 78)

# ---------------------------------------------------------------- 0. window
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

N = 32
M = 8
WINDOW = [p for p in range(N*N, 4*N*N+1) if p % N == 1 and is_prime(p)]

def primitive_root_of_unity(p, order):
    """smallest zeta of exact multiplicative order `order` mod p"""
    assert (p-1) % order == 0
    for g in range(2, p):
        z = pow(g, (p-1)//order, p)
        if z == 1: continue
        ok = all(pow(z, order//q, p) != 1 for q in set(prime_factors(order)))
        if ok: return z
    raise RuntimeError

def prime_factors(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f

# ------------------------------------------------- exhaustive sporadic census
def antipodal_vectors(S):
    """S subset of Z/32 -> (a in {0,1,2}^16, c in {-1,0,1}^16, b in {-2..2}^8)"""
    a = [ (1 if r in S else 0) + (1 if (r+16) in S else 0) for r in range(16) ]
    c = [ (1 if r in S else 0) - (1 if (r+16) in S else 0) for r in range(16) ]
    b = [ a[s] - a[s+8] for s in range(8) ]
    return a, c, b

def sporadic_census(p):
    """meet-in-the-middle over 8-subsets of Z/32 with p1 = p2 = 0 mod p.
       returns (fibre_size, sporadics) where sporadic = not char-0 vanishing."""
    z = primitive_root_of_unity(p, N)
    pw  = [pow(z, j, p) for j in range(N)]
    pw2 = [pow(z, (2*j) % N, p) for j in range(N)]
    lo, hi = list(range(0, 16)), list(range(16, 32))
    table = {}
    for k in range(0, M+1):
        for T in itertools.combinations(lo, k):
            key = (k, sum(pw[j] for j in T) % p, sum(pw2[j] for j in T) % p)
            table.setdefault(key, []).append(T)
    fibre = []
    for k in range(0, M+1):
        for U in itertools.combinations(hi, M-k):
            s1 = sum(pw[j] for j in U) % p
            s2 = sum(pw2[j] for j in U) % p
            for T in table.get((k, (-s1) % p, (-s2) % p), []):
                fibre.append(tuple(sorted(T+U)))
    spor = []
    for S in fibre:
        a, c, b = antipodal_vectors(S)
        if any(c) or any(b):        # char-0 vanishing  <=>  c = 0 and b = 0
            spor.append(S)
    return len(fibre), spor

def legal_box_L1(p, vals, want=None):
    """ALL nonzero c in {-1,0,1}^16 cap Lambda_1 with wt(c) even and <= 8, i.e. all
       vectors satisfying the p_1 condition AND the full legality of section 1.
       Meet-in-the-middle over the two halves of 8 coordinates."""
    half = 8
    lo_tab = {}
    for c in itertools.product((-1,0,1), repeat=half):
        w = sum(1 for t in c if t)
        if w > M: continue
        s = sum(c[r]*vals[r] for r in range(half)) % p
        lo_tab.setdefault((w, s), []).append(c)
    out = []
    for c2 in itertools.product((-1,0,1), repeat=half):
        w2 = sum(1 for t in c2 if t)
        if w2 > M: continue
        s2 = sum(c2[r]*vals[half+r] for r in range(half)) % p
        for w1 in range(0, M-w2+1):
            if (w1 + w2) % 2: continue
            for c1 in lo_tab.get((w1, (-s2) % p), []):
                v = list(c1)+list(c2)
                if any(v):
                    out.append(v)
                    if want and len(out) >= want: return out
    return out

# ------------------------------------------------------------ lattice basics
def lattice_basis_kernel(vals, p):
    """basis (rows) of {x in Z^d : sum x_i vals_i = 0 mod p}, vals[0] invertible."""
    d = len(vals)
    inv0 = pow(vals[0], p-2, p)
    B = [[0]*d for _ in range(d)]
    B[0][0] = p
    for i in range(1, d):
        B[i][i] = 1
        B[i][0] = (-vals[i]*inv0) % p
    return B

def det_int(B):
    """exact determinant by fraction-free Gaussian elimination"""
    A = [[Fraction(x) for x in row] for row in B]
    n = len(A); det = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), None)
        if piv is None: return 0
        if piv != i: A[i], A[piv] = A[piv], A[i]; det = -det
        det *= A[i][i]
        inv = Fraction(1)/A[i][i]
        for r in range(i+1, n):
            f = A[r][i]*inv
            if f: A[r] = [A[r][k]-f*A[i][k] for k in range(n)]
    assert det.denominator == 1
    return int(det)

# ------------------------------------------------------------------- LLL
def gso(B):
    n = len(B)
    Bs, mu = [], [[Fraction(0)]*n for _ in range(n)]
    for i in range(n):
        v = [Fraction(x) for x in B[i]]
        for j in range(i):
            nj = sum(x*x for x in Bs[j])
            if nj == 0: mu[i][j] = Fraction(0); continue
            mu[i][j] = sum(Fraction(B[i][k])*Bs[j][k] for k in range(len(B[i])))/nj
            v = [v[k]-mu[i][j]*Bs[j][k] for k in range(len(v))]
        Bs.append(v)
    return Bs, mu

def lll(B, delta=Fraction(99,100)):
    B = [row[:] for row in B]
    n = len(B)
    Bs, mu = gso(B)
    nrm = [sum(x*x for x in v) for v in Bs]
    k = 1
    while k < n:
        for j in range(k-1, -1, -1):
            q = mu[k][j]
            r = int(q + Fraction(1,2)) if q >= 0 else -int(-q + Fraction(1,2))
            if r:
                B[k] = [B[k][t] - r*B[j][t] for t in range(len(B[k]))]
                Bs, mu = gso(B); nrm = [sum(x*x for x in v) for v in Bs]
        if nrm[k] >= (delta - mu[k][k-1]**2)*nrm[k-1]:
            k += 1
        else:
            B[k], B[k-1] = B[k-1], B[k]
            Bs, mu = gso(B); nrm = [sum(x*x for x in v) for v in Bs]
            k = max(k-1, 1)
    return B

def shortest_vector(B):
    """exact lambda_1^2 and a witness, by LLL then Fincke-Pohst enumeration."""
    B = lll(B)
    n = len(B)
    Bs, mu = gso(B)
    nrm = [sum(x*x for x in v) for v in Bs]
    best = min(sum(x*x for x in row) for row in B)
    bestv = min(B, key=lambda r: sum(x*x for x in r))[:]
    R2 = Fraction(best)

    x = [0]*n
    # depth-first over coefficient vectors, standard Schnorr-Euchner style
    def rec(i, partial, centers):
        nonlocal best, bestv, R2
        if nrm[i] == 0: return
        rem = R2 - partial
        if rem < 0: return
        span = rem / nrm[i]
        lim = int(math.isqrt(int(span))) + 1
        c = centers[i]
        cr = int(c + Fraction(1,2)) if c >= 0 else -int(-c + Fraction(1,2))
        for off in range(-lim-1, lim+2):
            xi = cr + off
            d = Fraction(xi) - c
            newp = partial + d*d*nrm[i]
            if newp > R2: continue
            x[i] = xi
            if i == 0:
                if any(x):
                    v = [sum(x[t]*B[t][k] for t in range(n)) for k in range(len(B[0]))]
                    q = sum(t*t for t in v)
                    if 0 < q < best:
                        best, bestv, R2 = q, v[:], Fraction(q)
            else:
                nc = list(centers)
                for j in range(i):
                    nc[j] = nc[j] - Fraction(xi)*mu[i][j]
                rec(i-1, newp, nc)
        x[i] = 0
    rec(n-1, Fraction(0), [Fraction(0)]*n)
    return best, bestv

# ============================================================== 0
hdr("0.  WINDOW AND PRIMES, RE-DERIVED (R289 -- nothing carried)")
print("  n = %d, m = %d, window p = 1 mod n in [n^2, 4n^2] = [%d, %d]" % (N, M, N*N, 4*N*N))
print("  |window| =", len(WINDOW), ":", WINDOW)
check("window has 23 primes", len(WINDOW) == 23, "got %d" % len(WINDOW))

hot, fibres = [], {}
for p in WINDOW:
    fib, spor = sporadic_census(p)
    fibres[p] = (fib, spor)
    if spor: hot.append(p)
print("  hot primes (N_sp >= 1):", hot)
check("hot set = {1153,1217,1249,1409,2113,2689,3457,4001}",
      hot == [1153,1217,1249,1409,2113,2689,3457,4001], str(hot))
check("N_sp in {0,1} throughout",
      all(len(fibres[p][1]) in (0, N) for p in WINDOW),
      "orbit sizes " + str(sorted({len(fibres[p][1]) for p in WINDOW})))
check("fibre = 60 hot / 28 cold",
      all(fibres[p][0] == (60 if p in hot else 28) for p in WINDOW))
LAM0 = fibres[WINDOW[0]][0] if WINDOW[0] not in hot else 28
check("Lambda_0 = 28 = C(8,2)", 28 == math.comb(8, 2))

# ============================================================== 1. THE NORM
hdr("1.  THE NORM QUESTION -- PRE-REGISTERED KILL, SETTLED FIRST")
print("""  The brief pre-registers: 'the band's cutoff is a SUPPORT / WEIGHT condition,
  which is Hamming-type.  If short means short-in-Hamming and not short-in-Euclidean
  the bridge is a costume.'   Settled from the OWNING ROW's own definition, quoted:

     c_r = [r in S] - [r+16 in S] in {-1,0,1}   (the antipodal DIFFERENCE)
     compatibility:  a_r = c_r mod 2,  |c_r| <= a_r,  |S| = sum_r a_r
     'the box {-1,0,1}^16 holds 3^16 points, so about 3^16/p lie in Lambda_1'

  The row fixes NO inner product.  Its 'short' is (i) a COORDINATE BOX, i.e. the
  ell-infinity unit ball, and (ii) a WEIGHT budget |S| = sum a_r = m.  Neither is
  Euclidean.  BUT on the box the two candidate norms are THE SAME FUNCTION:""")
# derive: on {-1,0,1}^16, ||c||_2^2 = Hamming weight of c, exactly.
coincide = all(sum(x*x for x in c) == sum(1 for x in c if x)
               for c in itertools.product((-1,0,1), repeat=6))
check("on the ell-inf unit box  ||c||_2^2 == wt(c)  identically (checked d=6 exhaustively)",
      coincide)
# and derive the legal region exactly, from the compatibility relations alone
legal_w = set()
for w in range(0, 17):
    for k in range(0, 17-w):
        if w + 2*k == M: legal_w.add(w)
print("  legality solved from compatibility: wt(c) = w is realisable by some 8-subset")
print("  iff w + 2k = 8 for some 0 <= k <= 16-w, i.e. w in", sorted(legal_w))
check("legal weights = {0,2,4,6,8}", sorted(legal_w) == [0,2,4,6,8])
# confirm against the census: every fibre element's c
allc = [antipodal_vectors(S)[1] for p in WINDOW for S in
        (fibres[p][1] if fibres[p][1] else [])]
check("every sporadic c lies in the ell-inf unit box",
      all(max(abs(x) for x in c) <= 1 for c in allc))
check("every sporadic c has ||c||_2^2 = wt(c) in {0,2,4,6,8}",
      all(sum(x*x for x in c) in legal_w for c in allc))
wts = sorted({sum(x*x for x in c) for c in allc})
print("  observed sporadic weights across all 8 hot primes:", wts)
B_CUT2 = max(legal_w)          # = 8
print("""
  NORM VERDICT: the pre-registered dichotomy is a FALSE DICHOTOMY on this object.
  The row's 'short' is ell-infinity-plus-weight; but because the antipodal
  DIFFERENCE vector is forced into {-1,0,1} by its own definition, the Hamming
  weight and the squared Euclidean norm COINCIDE ON THE LEGAL SET.  So the
  Euclidean reading is not imported -- it is the row's own weight budget, read
  as a norm.  The bridge is NOT a costume ON THE LEGAL SET.
  THE COINCIDENCE IS EXACTLY AS WIDE AS THE BOX AND NO WIDER: off the box they
  differ (e.g. c = (2,0,...,0): wt 1, ||c||^2 = 4), and lambda_1 is a statement
  about the WHOLE lattice, not the box.  That gap is section 5's business.""")

# ============================================================== 2. lattices
hdr("2.  THE LATTICES, WITH COVOLUME BY DETERMINANT (not by citation)")
LAT = {}
for p in WINDOW:
    z = primitive_root_of_unity(p, N)
    v1 = [pow(z, r, p) for r in range(16)]           # zeta^r
    v2 = [pow(z, (2*s) % N, p) for s in range(8)]    # eta^s, eta = zeta^2
    B1 = lattice_basis_kernel(v1, p)
    B2 = lattice_basis_kernel(v2, p)
    LAT[p] = (z, v1, v2, B1, B2)
p0 = 1153
z0, v1, v2, B1, B2 = LAT[p0]
check("Lambda_1 covolume = p  (det, p=1153)", abs(det_int(B1)) == p0, str(det_int(B1)))
check("Lambda_2 covolume = p  (det, p=1153)", abs(det_int(B2)) == p0, str(det_int(B2)))
check("covolume = p at ALL 23 primes, both lattices",
      all(abs(det_int(LAT[p][3])) == p and abs(det_int(LAT[p][4])) == p for p in WINDOW))
check("zeta_0 has exact order 32 mod p, all primes",
      all(pow(LAT[p][0], 32, p) == 1 and pow(LAT[p][0], 16, p) != 1 for p in WINDOW))
check("Phi_32 = X^16+1 holds at zeta_0: zeta_0^16 = -1",
      all(pow(LAT[p][0], 16, p) == p-1 for p in WINDOW))
# the sporadic c really is in Lambda_1
def in_lat(x, vals, p): return sum(xi*vi for xi, vi in zip(x, vals)) % p == 0
ok = True
for p in hot:
    for S in fibres[p][1]:
        a, c, b = antipodal_vectors(S)
        ok &= in_lat(c, LAT[p][1], p) and in_lat(b, LAT[p][2], p)
check("every sporadic gives c in Lambda_1 AND b in Lambda_2", ok)

# ============================================================== 3. zeta-stability
hdr("3.  THE ZETA-STABILITY TEST -- IS IT AN IDEAL LATTICE?")
def negacyclic(x):
    """multiplication by zeta in Z[X]/(X^16+1) on coefficient vectors"""
    d = len(x)
    return [-x[d-1]] + list(x[:d-1])
stab1 = stab2 = True
for p in WINDOW:
    z, w1, w2, Bb1, Bb2 = LAT[p]
    for row in Bb1: stab1 &= in_lat(negacyclic(row), w1, p)
    for row in Bb2: stab2 &= in_lat(negacyclic(row), w2, p)
check("zeta * Lambda_1  is contained in  Lambda_1   (all 23 primes, all 16 basis rows)", stab1)
check("eta  * Lambda_2  is contained in  Lambda_2   (all 23 primes, all  8 basis rows)", stab2)
print("""  So BOTH are ideals of Z[zeta_32] and Z[zeta_16] respectively.  Identified:
  Lambda_1 = ker( Z[zeta_32] -> F_p , zeta |-> zeta_0 ) = (p, zeta - zeta_0),
  a PRIME ideal above p (p = 1 mod 32 splits completely, 16 primes each of norm p).""")
# N(I) = index = covolume : verified above as det = p.  Also verify primality by
# checking the quotient is a field of size p (index p and p prime => F_p).
check("N(Lambda_1) = [Z^16 : Lambda_1] = p  and p prime  => quotient is F_p, ideal is PRIME",
      all(abs(det_int(LAT[p][3])) == p and is_prime(p) for p in WINDOW))
check("Lambda_1 is NOT the whole ring and NOT zero (proper nonzero ideal)",
      all(abs(det_int(LAT[p][3])) not in (0, 1) for p in WINDOW))
print("\n  ZETA-STABILITY VERDICT: PASSES, and passes TRIVIALLY -- the defining")
print("  condition sum c_r zeta_0^r = 0 mod p is preserved by multiplying by zeta_0.")
print("  The brief's SECOND candidate kill ('no ring action at all') is REFUTED.")

# ============================================================== 4. lambda_1
hdr("4.  lambda_1 EXACTLY, AGAINST BOTH BOUNDS")
print("""  Canonical (Minkowski) embedding norm on K = Q(zeta_32), degree d = 16:
     ||x||_can^2 = sum_sigma |sigma(x)|^2 = Tr(x xbar) = 16 * sum_r c_r^2
  because Tr(zeta^k) = 0 for k = 1..15 and the cross terms r-s never hit 0 mod 16.
  Verified numerically below.  So canonical norm = sqrt(d) * coefficient norm, and
  the scale-free ratio lambda_1 / covol^(1/d) is the same in either.  I work in the
  COEFFICIENT lattice throughout and quote Q := ||c||_2^2.

  AM-GM ideal lower bound (K totally imaginary, I an ideal):
     16 * sum c_r^2 = sum|sigma x|^2 >= 16 (prod |sigma x|^2)^(1/16) = 16 |N(x)|^(1/8)
     and |N(x)| >= N(I) = p     =>    Q >= p^(1/8).
  Minkowski/Hermite upper bound:  lambda_1^2 <= gamma_16 * covol^(2/16) = 4 * p^(1/8)
  (gamma_16 = 4, attained by Barnes-Wall BW16).  EXACTLY A FACTOR gamma_16 = 4 APART.""")
# numeric check of the trace identity
import cmath
def trace_check(c):
    tot = 0.0
    for k in range(16):
        e = 2*k+1                       # primitive 32nd roots zeta^(2k+1)
        w = cmath.exp(2j*cmath.pi*e/32)
        tot += abs(sum(c[r]*w**r for r in range(16)))**2
    return tot
tc = [1,-1,0,2,0,0,0,0,1,0,0,0,0,0,0,-3]
check("||x||_can^2 = 16 * sum c_r^2   (numeric, random c)",
      abs(trace_check(tc) - 16*sum(x*x for x in tc)) < 1e-6,
      "%.6f vs %d" % (trace_check(tc), 16*sum(x*x for x in tc)))

print("\n   p     hot  lam1^2(L1)  AMGM_lo  Mink_hi   ratio Q/p^(1/8)   lam1^2(L2)  AMGM_lo(L2)")
rows = []
for p in WINDOW:
    q1, w1v = shortest_vector([r[:] for r in LAT[p][3]])
    q2, w2v = shortest_vector([r[:] for r in LAT[p][4]])
    lo1 = p**(1/8); hi1 = 4*p**(1/8)
    lo2 = p**(1/4); hi2 = 2*p**(1/4)     # gamma_8 = 2
    rows.append((p, p in hot, q1, lo1, hi1, q2, lo2, hi2, w1v, w2v))
    print("  %5d  %s   %6d     %7.3f  %7.3f    %8.4f       %6d      %7.3f"
          % (p, "HOT" if p in hot else " . ", q1, lo1, hi1, q1/lo1, q2, lo2))

check("AM-GM lower bound holds for Lambda_1 at all 23 primes",
      all(r[2] >= r[3] - 1e-9 for r in rows))
check("Hermite upper bound holds for Lambda_1 at all 23 primes",
      all(r[2] <= r[4] + 1e-9 for r in rows))
check("AM-GM lower bound holds for Lambda_2 at all 23 primes",
      all(r[5] >= r[6] - 1e-9 for r in rows))
check("Hermite upper bound holds for Lambda_2 at all 23 primes",
      all(r[5] <= r[7] + 1e-9 for r in rows))
q1s = sorted({r[2] for r in rows}); q2s = sorted({r[5] for r in rows})
print("  lambda_1^2(Lambda_1) values over the window:", q1s)
print("  lambda_1^2(Lambda_2) values over the window:", q2s)
hotq  = sorted({r[2] for r in rows if r[1]})
coldq = sorted({r[2] for r in rows if not r[1]})
print("  hot :", hotq, "   cold:", coldq)
check("lambda_1(Lambda_1) DOES NOT SEPARATE hot from cold",
      set(hotq) & set(coldq) != set() or hotq == coldq,
      "hot %s cold %s" % (hotq, coldq))

# ========================================================= 4b. THE ONE-SIDED CRITERION
hdr("4b.  WHAT lambda_1 DOES SEE -- A ONE-SIDED CRITERION, DERIVED THEN MEASURED")
Q1 = {r[0]: r[2] for r in rows}
print("  lambda_1^2(Lambda_1) against hotness:")
for q in sorted({Q1[p] for p in WINDOW}):
    ps = [p for p in WINDOW if Q1[p] == q]
    print("    lam1^2 = %d : %2d primes, %d hot -> %s" %
          (q, len(ps), sum(1 for p in ps if p in hot),
           " ".join(("%d*" % p) if p in hot else str(p) for p in ps)))
# (i) the DERIVED half: does every hot prime carry a weight-4 sporadic?
w4 = {}
for p in hot:
    ws = sorted({sum(1 for t in antipodal_vectors(S)[1] if t) for S in fibres[p][1]})
    w4[p] = ws
    print("    p=%4d sporadic-orbit c-weights: %s" % (p, ws))
print("""
  MY FIRST DERIVATION WAS WRONG AND MY OWN CHECK CAUGHT IT (recorded, not edited out).
  I wrote: 'every hot prime carries a weight-4 sporadic, hence lambda_1^2 <= 4'.
  FALSE -- only 3 of 8 do (1249, 2689, 4001); five carry ONLY weight-8 sporadics.""")
check("the naive derivation FAILS: not every hot prime carries a wt-4 sporadic "
      "(3 of 8 do) -- recorded as my error",
      sum(1 for p in hot if 4 in w4[p]) == 3, "%s" % [p for p in hot if 4 in w4[p]])
print("""  THE REPAIR IS A BANKED ROW, NOT A PATCH.  R299's angular place records the form
  of every sporadic nucleus: c = zeta^a * v (sum c^2 = 4) or c = zeta^a (i-1) * v
  (sum c^2 = 8), i = zeta^8, with v minimal.  If that is right, the weight-8 nuclei
  are the RAMIFIED PRIME times a minimal vector, and lambda_1^2 <= 4 follows there
  too.  TESTED rather than cited -- (X^8-1)^{-1} = -(X^8+1)/2 in Q[X]/(X^16+1),
  since y = X^8 satisfies y^2 = -1, so the division is exact and checkable:""")
def negaconv(f, g):
    """product in Z[X]/(X^16+1), coefficient lists of length 16"""
    d = 16
    out = [0]*d
    for i, fi in enumerate(f):
        if not fi: continue
        for j, gj in enumerate(g):
            if not gj: continue
            k = i+j
            if k < d: out[k] += fi*gj
            else:     out[k-d] -= fi*gj
    return out
INV = [Fraction(-1,2) if k == 0 else (Fraction(-1,2) if k == 8 else Fraction(0))
       for k in range(16)]                      # -(1 + X^8)/2
def divide_by_ram(c):
    """c / (X^8 - 1) in Q[X]/(X^16+1); returns None if not integral"""
    d = 16
    out = [Fraction(0)]*d
    for i, ci in enumerate(c):
        if not ci: continue
        for j, gj in enumerate(INV):
            if not gj: continue
            k = i+j
            if k < d: out[k] += ci*gj
            else:     out[k-d] -= ci*gj
    if any(t.denominator != 1 for t in out): return None
    return [int(t) for t in out]
# sanity: (X^8-1) * INV = 1
ram = [0]*16; ram[8] = 1; ram[0] = -1
chk = negaconv(ram, [-1,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,0])
check("(X^8 - 1) * (-(1+X^8)) = 2 in Z[X]/(X^16+1)  (so the inverse is -(1+X^8)/2)",
      chk == [2 if k == 0 else 0 for k in range(16)], str(chk))
derived = {}
for p in hot:
    forms = []
    for S in fibres[p][1]:
        c = antipodal_vectors(S)[1]
        q = sum(t*t for t in c)
        if q == 4:
            forms.append(("minimal", 4))
        else:
            u = divide_by_ram(c)
            if u is None:
                forms.append(("NOT divisible by (i-1)", q))
            else:
                forms.append(("(i-1)*v, ||v||^2 = %d" % sum(t*t for t in u),
                              sum(t*t for t in u)))
    derived[p] = sorted(set(forms))
    print("    p=%4d : %s" % (p, derived[p]))
check("every weight-8 sporadic nucleus IS (i-1) times an INTEGRAL vector of Lambda_1",
      all(all("NOT divisible" not in f[0] for f in derived[p]) for p in hot))
check("and that vector has ||v||^2 = 4 at every hot prime -- so lambda_1^2 <= 4 IS "
      "derived after all, for all 8",
      all(all(f[1] == 4 for f in derived[p]) for p in hot))
print("""  DERIVATION, REPAIRED AND NOW COMPLETE:
       N_sp(32,8,p) >= 1  =>  Lambda_1 contains a vector of norm^2 exactly 4
                          =>  lambda_1^2(Lambda_1) <= 4,
  and with the AM-GM IDEAL lower bound lambda_1^2 >= p^(1/8) > 2.41 on this window,
       N_sp >= 1  =>  lambda_1^2(Lambda_1) in {3, 4}.
  The ideal structure is what closes the interval from below.  THAT IS THE ONE
  THING IT BUYS, AND IT BUYS IT IN THE EXCLUSION DIRECTION.""")
check("no prime in the window has lambda_1^2 = 3 (the AM-GM floor is not attained)",
      3 not in {Q1[p] for p in WINDOW})
check("lambda_1^2 <= 4 at every hot prime  (the derived necessary condition, 8/8)",
      all(Q1[p] <= 4 for p in hot))
check("lambda_1^2 = 5 CERTIFIES N_sp = 0  (contrapositive; 12 of 12 such primes cold)",
      all(p not in hot for p in WINDOW if Q1[p] == 5),
      "%d primes certified cold of %d cold" %
      (sum(1 for p in WINDOW if Q1[p] == 5), 23-len(hot)))
# exact one-sided Fisher / hypergeometric tail for the association
K = sum(1 for p in WINDOW if Q1[p] <= 4)
pv = math.comb(K, len(hot)) / math.comb(len(WINDOW), len(hot))
print("""
  MEASURED CONTENT, AND WHAT IS *NOT* MEASURED.  Because the implication is now
  DERIVED, the 8-for-8 agreement is a theorem and NOT evidence -- it could not have
  come out otherwise, so NO SIGNIFICANCE TEST IS REPORTABLE HERE.  (The exact
  hypergeometric tail C(%d,%d)/C(23,%d) = %.3e is computed above and DELIBERATELY
  NOT QUOTED AS A p-VALUE: it would be testing a tautology.)  The only empirical
  quantity is the criterion's BITE -- how often the certificate actually fires:
  lambda_1^2 = 5 at %d of 23 primes, %d of the 15 cold ones, i.e. EXCLUSION POWER
  %d/15 = %.3f, with 3 cold primes left undecided.""" %
      (K, len(hot), len(hot), pv, sum(1 for p in WINDOW if Q1[p] == 5),
       sum(1 for p in WINDOW if Q1[p] == 5 and p not in hot),
       sum(1 for p in WINDOW if Q1[p] == 5), sum(1 for p in WINDOW if Q1[p] == 5)/15))
print("""  NOT SUFFICIENT: %s have lambda_1^2 = 4 and N_sp = 0.
  So: lambda_1 is a CERTIFICATE OF ABSENCE, never of presence -- %d of 15 cold
  primes certified, 3 undecided, 0 false negatives.  This is the opposite polarity
  to the brief's conjecture, which wanted lambda_1 to FORCE EXISTENCE.""" %
      ([p for p in WINDOW if p not in hot and Q1[p] <= 4],
       sum(1 for p in WINDOW if Q1[p] == 5)))
check("the criterion is NECESSARY-ONLY: it has 3 false positives and 0 false negatives",
      sum(1 for p in WINDOW if p not in hot and Q1[p] <= 4) == 3
      and sum(1 for p in hot if Q1[p] > 4) == 0)
# the sporadic nucleus IS a shortest vector at hot primes
nuc_ok = True
for p in hot:
    for S in fibres[p][1]:
        c = antipodal_vectors(S)[1]
        if sum(1 for t in c if t) == 4:
            nuc_ok &= (sum(t*t for t in c) == Q1[p])
check("at every hot prime the weight-4 sporadic nucleus IS a shortest vector of Lambda_1",
      nuc_ok)

# ============================================================== 5. B - lambda_1
hdr("5.  THE CUTOFF B AND THE SIGN OF (B - lambda_1)")
print("  B^2 = max legal wt = %d  (derived in section 1 from the compatibility relations)" % B_CUT2)
for p in WINDOW[:1] + hot[:1]:
    pass
signs = [(p, B_CUT2 - q) for p, hot_, q, *_ in rows]
print("   p      B^2   lam1^2   B^2 - lam1^2   sign(B - lam1)")
for (p, h, q, lo, hi, q2, lo2, hi2, wv, w2v) in rows:
    print("  %5d   %3d   %6d      %+6d          %s" %
          (p, B_CUT2, q, B_CUT2-q, "+" if B_CUT2 > q else ("0" if B_CUT2 == q else "-")))
check("sign(B - lambda_1) is POSITIVE at every prime in the window",
      all(B_CUT2 > r[2] for r in rows))
print("""
  So the Euclidean criterion says 'a lattice vector shorter than the cutoff exists'
  at EVERY prime -- but N_sp = 0 at 15 of 23.  The criterion OVER-PREDICTS.  Why is
  in section 6.  Pinning quality: the two bounds are gamma_16 = 4 apart in Q, i.e.
  a factor 2 in lambda_1, and B^2 = 8 sits BETWEEN them at every prime:""")
strad = [(p, r[3], B_CUT2, r[4]) for r in rows for p in [r[0]] if r[3] < B_CUT2 < r[4]]
check("AM-GM_lo < B^2 < Hermite_hi at all 23 primes  (THE BOUNDS STRADDLE THE CUTOFF)",
      len(strad) == 23, "%d of 23" % len(strad))

# ============================================================== 6. Minkowski
hdr("6.  THE MINKOWSKI EXISTENCE-FORCING CRITERION -- TESTED, NOT ASSERTED")
print("""  The brief's surviving half: 'wherever the band's cutoff exceeds the Minkowski
  radius, the gap FAILS unconditionally, with no census.'  Made precise and tested.

  Minkowski in the ell-infinity norm (the row's own box):  for K the unit box,
  vol K = 2^d, lambda_1^inf <= 2 (covol / vol K)^(1/d) = covol^(1/d) = p^(1/d).""")
for d, nm in ((16, "Lambda_1"), (8, "Lambda_2")):
    for p in (1153, 4001):
        print("    %s d=%2d p=%4d : p^(1/d) = %.4f  => a nonzero lattice point with "
              "||.||_inf <= %d exists" % (nm, d, p, p**(1.0/d), int(p**(1.0/d))))
# verify the ell-inf claim directly at every prime
def has_box_point(B, vals, p, radius, d):
    """does a nonzero lattice vector with ||.||_inf <= radius exist?  via LLL basis
       + the shortest-vector witness, which certifies existence."""
    q, v = shortest_vector([r[:] for r in B])
    return max(abs(t) for t in v) <= radius, v, q
res = []
for p in WINDOW:
    r1 = int(p**(1.0/16)); r2 = int(p**(1.0/8))
    e1, v1w, _ = has_box_point(LAT[p][3], LAT[p][1], p, r1, 16)
    e2, v2w, _ = has_box_point(LAT[p][4], LAT[p][2], p, r2, 8)
    res.append((p, r1, e1, r2, e2))
check("Minkowski ell-inf radius for Lambda_1 is 1 at every prime in the window",
      all(r[1] == 1 for r in res))
check("Minkowski ell-inf radius for Lambda_2 is 2 at every prime in the window",
      all(r[3] == 2 for r in res))
check("a nonzero c in {-1,0,1}^16 cap Lambda_1 EXISTS at every prime (witness exhibited)",
      all(r[2] for r in res))
check("a nonzero b in {-2..2}^8 cap Lambda_2 EXISTS at every prime (witness exhibited)",
      all(r[4] for r in res))
print("""
  MINKOWSKI VERDICT -- THE EXISTENCE-FORCING HALF IS TRUE AND VACUOUS HERE.
  It is a genuine unconditional theorem: at EVERY prime of the window both boxes
  are forced to contain a nonzero lattice point, with no census.  And it forces
  NOTHING about sporadics, because N_sp = 0 at 15 of those same 23 primes.
  The reason is not the norm.  It is that 'sporadic' is not membership in either
  lattice's box.  It is SIMULTANEOUS membership under the COMPATIBILITY RELATIONS
     a_r = c_r mod 2,  |c_r| <= a_r,  sum_r a_r = m,  b_s = a_s - a_{s+8},
  which couple c and b through a SINGLE a and are NOT linear -- so the sporadic
  locus is not a lattice, not a coset of one, and not an intersection of two.
  The forcing criterion therefore CANNOT be a criterion for gap failure.""")
# demonstrate the failure of forcing concretely, at EVERY prime, by counting the
# vectors that satisfy the whole of predicate A (box + even weight + Lambda_1)
def realisable(c):
    w_ = sum(1 for t in c if t)
    return max(abs(t) for t in c) <= 1 and w_ % 2 == 0 and w_ <= M and any(c)

print("\n  Counting the FULLY LEGAL box vectors of Lambda_1 (predicate A) per prime:")
print("   p      hot   #{c != 0 in Lambda_1, ||c||_inf<=1, wt even <= 8}    N_sp")
legalA = {}
for p in WINDOW:
    L = legal_box_L1(p, LAT[p][1])
    legalA[p] = L
    print("  %5d   %s          %8d                          %d"
          % (p, "HOT" if p in hot else " . ", len(L), 1 if p in hot else 0))
check("predicate A has witnesses at EVERY prime of the window, hot and cold alike",
      all(len(legalA[p]) > 0 for p in WINDOW),
      "min %d" % min(len(legalA[p]) for p in WINDOW))
check("all enumerated A-witnesses really lie in Lambda_1 and are legal",
      all(realisable(c) and in_lat(c, LAT[p][1], p) for p in WINDOW for c in legalA[p][:50]))
coldp = [p for p in WINDOW if p not in hot][0]
w = legalA[coldp][0]
print("\n  Concretely at the cold prime p = %d:" % coldp)
print("    a fully legal nonzero c in Lambda_1 : %s" % w)
print("    wt = %d = ||c||_2^2 <= B^2 = %d, ||c||_inf = 1 -> passes EVERY box/weight/"
      "Euclidean test" % (sum(1 for t in w if t), B_CUT2))
print("    there are %d such vectors at this prime, and yet N_sp(%d) = 0."
      % (len(legalA[coldp]), coldp))
check("the forced cold-prime witnesses are even wt-legal and STILL not sporadics "
      "(the missing constraint is the COUPLED b, not the norm)",
      realisable(w) and not fibres[coldp][1])

# ============================================================== 7. separator
hdr("7.  R296 SEPARATOR PROMPT -- run on THIS round's central move")
print("""  Composition attempted: 'short vector of an index-p ideal lattice'  o  'sporadic'.
  Predicate A: c is a nonzero vector of Lambda_1 with ||c||_inf <= 1 and wt(c) even <= 8.
  Predicate B: S is an 8-subset of Z/32 with p_1 = p_2 = 0 mod p, not char-0 vanishing.
  Object satisfying A and not B, EXHIBITED:""")
print("    p = %d (cold),  c = %s   -- A holds, B has no witness at all at this prime." % (coldp, w))
sep_ok = realisable(w) and in_lat(w, LAT[coldp][1], coldp) and not fibres[coldp][1]
check("separating object exhibited: A holds, B empty", sep_ok)
print("  And A is not merely satisfiable but MASSIVELY satisfiable: %d witnesses at"
      % len(legalA[coldp]))
print("  the cold prime %d against N_sp = 0, and %d at the hot prime 1153 against"
      % (coldp, len(legalA[1153])))
print("  N_sp = 1.  The predicates differ by orders of magnitude, not by a constant.")
check("A-witness count is the same order at hot and cold primes (A does not see hotness)",
      min(len(legalA[p]) for p in hot) <= max(len(legalA[p]) for p in WINDOW if p not in hot)
      and max(len(legalA[p]) for p in hot) >= min(len(legalA[p]) for p in WINDOW if p not in hot),
      "hot range [%d,%d], cold range [%d,%d]" % (
          min(len(legalA[p]) for p in hot), max(len(legalA[p]) for p in hot),
          min(len(legalA[p]) for p in WINDOW if p not in hot),
          max(len(legalA[p]) for p in WINDOW if p not in hot)))
print("""  Object satisfying B and not A: none -- B implies A (section 2 verified c in
  Lambda_1 for every sporadic).  So the implication runs ONE WAY ONLY:
       sporadic  =>  short vector of the ideal lattice
       short vector of the ideal lattice  =/=>  sporadic
  THE COMPOSITION IS FORBIDDEN IN THE DIRECTION THE BRIEF NEEDED (a LOWER bound on
  N_sp / a forcing criterion).  It is licensed in the direction that gives an UPPER
  constraint on sporadics -- which is the direction harith does not need.""")

# ============================================================== 8. over-merging
hdr("8.  R297 OVER-MERGING CONTROL")
print("""  The ideal-lattice frame is offered for (32,8).  Enlarge: does it fit no worse
  at n = 16 (m = 8) too?  Lambda_1 there is an ideal of Z[zeta_16] of covolume p,
  the whole construction goes through verbatim -- AND N_sp = 0 at all 15 primes.""")
N16 = 16
W16 = [p for p in range(N16*N16, 4*N16*N16+1) if p % N16 == 1 and is_prime(p)]
check("n=16 window has 15 primes", len(W16) == 15, str(len(W16)))
ok16 = True
for p in W16:
    z = primitive_root_of_unity(p, N16)
    vv = [pow(z, r, p) for r in range(8)]
    Bx = lattice_basis_kernel(vv, p)
    ok16 &= abs(det_int(Bx)) == p
    for row in Bx: ok16 &= in_lat(negacyclic(row), vv, p)
check("at n=16 the SAME ideal-lattice frame applies: covolume p and zeta-stable, "
      "all 15 primes", ok16)
print("""  IT FITS EQUALLY WELL AND THE PHENOMENON IS ABSENT.  By R297's control that is
  the diagnostic signature of A FRAME THAT IS FITTING RATHER THAN EXPLAINING: the
  ideal structure is a property of the AMBIENT (any p = 1 mod n gives split primes
  of norm p in Z[zeta_n]) and carries no information about the sporadic sector.
  THE CONTROL FAILS.  The frame is real mathematics and it is not about sporadics.""")

# ============================================================== summary
hdr("SUMMARY")
bad = [c for c in CHECKS if not c[1]]
print("  %d checks, %d inconsistent" % (len(CHECKS), len(bad)))
for c in bad: print("   FAILED:", c[0], c[2])
print("""
  NORM VERDICT          : NOT REFUTED -- and not for the reason the conjecture needed.
                          Hamming and Euclidean COINCIDE on the legal box (||c||^2 = wt).
  ZETA-STABILITY VERDICT: PASSES.  Lambda_1 = (p, zeta - zeta_0) is a PRIME ideal of
                          Z[zeta_32] of norm exactly p.  Lambda_2 likewise in Z[zeta_16].
  lambda_1 PINNED       : p^(1/8) <= lambda_1^2 <= 4 p^(1/8); gap = gamma_16 = 4.
  sign(B - lambda_1)    : POSITIVE at all 23 primes.
  BUT                   : the criterion over-predicts 23 vs 8, the over-merging control
                          FAILS, and the separator forbids the composition in the needed
                          direction.  THE CONJECTURE'S CONCLUSION IS REFUTED WITH ITS
                          PRE-REGISTERED KILL NOT FIRING -- it dies at the compatibility
                          relations, which are not linear, not at the norm.""")
sys.exit(0 if not bad else 1)
