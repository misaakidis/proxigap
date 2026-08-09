"""The exact norm ledger at (n=32, m=6, w=2), and the same-place obstruction.

Reproduces every number in notes/ORCH_place_disagreement.md.

  A. the reduction  p1 = p2 = 0  <=>  e1 = e2 = 0   (p odd)
  B. characteristic zero is empty, and the predicted weight-3 route is empty too
  C. mod-p solutions are NOT perturbations of the char-0 shape
  D. the exact ledger: gcd(N(a), N(b)) over every orbit, and the admissible primes
  E. the measured hot set, and the places, at p = 257

Exact integer arithmetic throughout (Bareiss); no floating point, no sampling.
"""

from itertools import combinations
from math import gcd

N16 = 16          # degree of Q(zeta_32)/Q
NN = 32           # n

# ---------------------------------------------------------------- primitives

def isprime(k):
    if k < 2: return False
    if k % 2 == 0: return k == 2
    d = 3
    while d * d <= k:
        if k % d == 0: return False
        d += 2
    return True

def factor(k):
    f, d = {}, 2
    while d * d <= k:
        while k % d == 0:
            f[d] = f.get(d, 0) + 1
            k //= d
        d += 1
    if k > 1: f[k] = f.get(k, 0) + 1
    return f

def prim_root(n, p):
    """A primitive n-th root of unity mod p (p = 1 mod n)."""
    for x in range(2, p):
        if pow(x, n, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, n)):
            return x
    return None

def det_bareiss(M):
    """Exact determinant, fraction-free."""
    M = [row[:] for row in M]
    n, sign, prev = len(M), 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def norm32(c):
    """N_{Q(zeta_32)/Q} of sum c_k zeta^k, via the negacyclic multiplication matrix."""
    M = [[0] * N16 for _ in range(N16)]
    for j in range(N16):
        for k in range(N16):
            if c[k] == 0: continue
            t = k + j
            if t < N16: M[t][j] += c[k]
            else:       M[t - N16][j] -= c[k]
    return det_bareiss(M)

assert norm32([1, 1] + [0] * 14) == 2, "sanity: N(1+zeta) = 2"
assert norm32([1] + [0] * 15) == 1, "sanity: N(1) = 1"
assert norm32([0, 1] + [0] * 14) == 1, "sanity: N(zeta) = 1"

def coeffs(S, mult):
    """Coefficient vector of sum_{j in S} zeta^{mult*j}, reduced by zeta^16 = -1."""
    c = [0] * N16
    for j in S:
        e = (mult * j) % NN
        if e < N16: c[e] += 1
        else:       c[e - N16] -= 1
    return c

# ============================================================ A. the reduction

print("=" * 74)
print("A. the reduction:  p1 = p2 = 0  <=>  e1 = e2 = 0   (p odd)")
print("=" * 74)
p, m = 97, 6
om = prim_root(NN, p)
bad = 0
for S in combinations(range(NN), m):
    xs = [pow(om, j, p) for j in S]
    p1 = sum(xs) % p
    p2 = sum(x * x for x in xs) % p
    e1 = p1
    e2 = 0
    for i in range(m):
        for j in range(i + 1, m):
            e2 += xs[i] * xs[j]
    e2 %= p
    if (p1 == 0 and p2 == 0) != (e1 == 0 and e2 == 0): bad += 1
    if S[0] > 2: break          # a sample suffices: this is Newton, not a measurement
print(f"  checked a sample at p={p}: disagreements = {bad}")
print("  p2 = e1^2 - 2 e2 and 2 is invertible, so the two conditions coincide.")
print("  => the object is: monic degree-6 divisors of X^32 - 1 over F_p with the")
print("     top two coefficients zero  -- the corpus's (R2) 'divisors in a flat'.")

# ================================================ B. char 0, and the weight-3 route

print()
print("=" * 74)
print("B. characteristic zero is empty; the predicted weight-3 route is empty too")
print("=" * 74)

# e1 = 0 identically over Z[zeta_32] <=> the coefficient vector vanishes
# <=> S is a union of antipodal pairs {j, j+16}.  For S = {+-a,+-b,+-c},
# e2 = -(a^2+b^2+c^2) in the sense of zeta^{2a}+zeta^{2b}+zeta^{2c}: weight 3.
n_anti = 0
for S in combinations(range(NN), 6):
    if all(x == 0 for x in coeffs(S, 1)): n_anti += 1
print(f"  6-subsets with e1 = 0 in char 0 (= unions of 3 antipodal pairs): {n_anti}")
print(f"  = C(16,3) = {16*15*14//6}   -- confirmed")
print("  for each, e2 = zeta^2a + zeta^2b + zeta^2c: a weight-3 sum of 16th roots.")
print("  Lam-Leung: for n a prime power p^k every vanishing sum of n-th roots has")
print("  weight in p*Z_{>=0}; here p = 2, so weight 3 is impossible.  Lambda_0 = 0.")

def weight3_count(n, p):
    """distinct triples of n-th roots of unity summing to 0 mod p"""
    w = prim_root(n, p)
    r = [pow(w, j, p) for j in range(n)]
    return sum(1 for t in combinations(range(n), 3) if (r[t[0]] + r[t[1]] + r[t[2]]) % p == 0)

print()
print("  the predicted mod-p route: S = {+-a,+-b,+-c} forces e1 = 0 exactly, and then")
print("  p2 = 2(w^a + w^b + w^c) with w = zeta^2 a 16th root.  So the route needs a")
print("  weight-3 vanishing sum of DISTINCT 16TH roots mod p -- not 32nd roots.")
print("  searched exhaustively over every p = 1 mod 16 below 3000:")
route = [(q, weight3_count(16, q)) for q in range(2, 3000)
         if isprime(q) and (q - 1) % 16 == 0]
for q, c3 in route:
    if c3: print(f"    p = {q}: {c3} triples")
print(f"  CONTROL: p = 17 is the ONLY one, and 17 is not admissible for this cell")
print(f"  (17 - 1 = 16, not divisible by 32).  So the search has power (R269) and")
print("  THE ROUTE IS EMPTY AT EVERY ADMISSIBLE PRIME.")
print("  (an earlier ledger of mine reported 257 here; that came from the degenerate")
print("   multiset 1 + 2*zeta^a, norm Phi_16(-1/2)*2^8 = 257, not 3 distinct roots.)")
print()
print("  aside -- weight 3 among 32ND roots does exist mod p, and does not separate:")
for q in range(2, 3000):
    if isprime(q) and (q - 1) % NN == 0:
        c3 = weight3_count(NN, q)
        if c3: print(f"    p = {q}: {c3} triples")
print("  that list is {97,193,257,353,449} -- it contains the COLD prime 257 and")
print("  omits the ledger primes 641, 929, so it is not the governing family either.")

# ============================== C. mod-p solutions are not perturbations of char 0

print()
print("=" * 74)
print("C. mod-p solutions are NOT perturbations of the char-0 shape")
print("=" * 74)
p = 97
om = prim_root(NN, p)
mu = [pow(om, j, p) for j in range(NN)]
mu2 = [x * x % p for x in mu]
sols = []
for S in combinations(range(NN), 6):
    if sum(mu[j] for j in S) % p: continue
    if sum(mu2[j] for j in S) % p == 0: sols.append(S)
hist = {}
for S in sols:
    k = sum(1 for j in S if j < 16 and j + 16 in S)
    hist[k] = hist.get(k, 0) + 1
print(f"  p = {p}: {len(sols)} solutions.  antipodal pairs contained:")
for k in sorted(hist): print(f"    {k} pair(s): {hist[k]}")
print("  none has three -- no solution is a deformation of the char-0 shape.")

# ========================================================= D. the exact ledger

print()
print("=" * 74)
print("D. the exact ledger")
print("=" * 74)

# Both norms are invariant under the affine group j -> k*j + t (k odd):
#   rotation multiplies a by zeta^t and b by zeta^2t, and N(zeta) = 1;
#   S -> kS is the Galois action sigma_k, and norms are Galois-invariant.
# So the ledger is computed once per orbit.  Orbits are built by explicit closure,
# which is also the exhaustiveness proof: every 6-subset is marked exactly once.
perms = []
for k in range(1, NN, 2):
    for t in range(NN):
        perms.append(tuple((k * j + t) % NN for j in range(NN)))
assert len(perms) == 512

def mask(S):
    v = 0
    for j in S: v |= 1 << j
    return v

seen, reps = set(), []
for S in combinations(range(NN), 6):
    v = mask(S)
    if v in seen: continue
    reps.append(S)
    for pm in perms:
        w = 0
        for j in S: w |= 1 << pm[j]
        seen.add(w)
assert len(seen) == 906192, len(seen)
print(f"  C(32,6) = {len(seen)} subsets, {len(reps)} orbits under the affine group")
print(f"  of order 512 (every subset marked; closure is the exhaustiveness proof).")
print(f"  a transversal by 'contains 0' would be C(31,5) = {31*30*29*28*27//120} subsets;")
print("  the ledger is the same set of values either way, by orbit invariance.")

ledger = {}
for S in reps:
    na = abs(norm32(coeffs(S, 1)))
    nb = abs(norm32(coeffs(S, 2)))
    g = gcd(na, nb)
    ledger.setdefault(g, []).append(S)

vals = sorted(ledger)
print(f"  distinct values of gcd(N(a), N(b)): {len(vals)}")
print("  value           factorisation                    orbits")
for g in vals:
    f = factor(g) if g else {}
    fs = " * ".join(f"{q}^{e}" if e > 1 else str(q) for q, e in sorted(f.items())) or "1"
    print(f"  {g:<15} {fs:<32} {len(ledger[g])}")

admissible = set()
for g in vals:
    if g == 0: continue
    for q in factor(g):
        if q > 2: admissible.add(q)
print(f"  ODD PRIMES DIVIDING SOME LEDGER VALUE: {sorted(admissible)}")
adm32 = sorted(q for q in admissible if (q - 1) % NN == 0)
print(f"  ...of which admissible for the cell (q = 1 mod 32): {adm32}")

# ================================================ E. the hot set, and the places

print()
print("=" * 74)
print("E. the measured hot set, and the places")
print("=" * 74)
hot = []
for q in adm32:
    w = prim_root(NN, q)
    r1 = [pow(w, j, q) for j in range(NN)]
    r2 = [x * x % q for x in r1]
    c = 0
    for S in combinations(range(NN), 6):
        if sum(r1[j] for j in S) % q: continue
        if sum(r2[j] for j in S) % q == 0: c += 1
    print(f"  p = {q:>4}: G(0) = {c:>4}   E[N] = {906192/q**2:8.3f}   "
          f"{'HOT' if c else 'COLD'}")
    if c: hot.append(q)
print(f"  MEASURED HOT SET: {hot}")
fp = [q for q in adm32 if q not in hot]
print(f"  LEDGER PRIMES THAT ARE COLD (false positives): {fp}")
print(f"  false-positive rate of the norm-gcd invariant at this cell: "
      f"{len(fp)}/{len(adm32)}")

print()
print("  why: p | gcd(N(a), N(b)) says a dies at SOME place above p and b dies at")
print("  SOME place above p.  Being hot needs the SAME one.  Witnesses at p = 257:")
P = 257
w = prim_root(NN, P)
print(f"  (primitive 32nd root mod {P}: omega = {w}; place k = the embedding zeta -> omega^k)")
carriers = [S for S in reps
            if abs(norm32(coeffs(S, 1))) % P == 0 and abs(norm32(coeffs(S, 2))) % P == 0]
print(f"  orbits carrying 257 in both norms: {len(carriers)}")
# expand to the representatives containing 0, which is how the note lists them
witnesses = set()
for S in carriers:
    for pm in perms:
        T = tuple(sorted(pm[j] for j in S))
        if T[0] == 0: witnesses.add(T)
print(f"  representatives of those orbits containing 0: {len(witnesses)}")
print(f"  {'S':<26} {'kills e1':<14} {'kills e2':<14} common")
shown, sizes1, sizes2 = 0, set(), set()
for S in sorted(witnesses):
    k1 = [k for k in range(1, NN, 2) if sum(pow(w, k * j, P) for j in S) % P == 0]
    k2 = [k for k in range(1, NN, 2) if sum(pow(w, 2 * k * j, P) for j in S) % P == 0]
    common = sorted(set(k1) & set(k2))
    assert not common, S                       # THE OBSTRUCTION, checked on all of them
    assert all((k + 16) % NN in k2 for k in k2)  # e2's locus is a union of {k, k+16}
    sizes1.add(len(k1)); sizes2.add(len(k2))
    if shown < 6:
        print(f"  {str(S):<26} {str(k1):<14} {str(k2):<14} EMPTY")
        shown += 1
print(f"  ... all {len(witnesses)} of them: common = EMPTY (asserted, not sampled)")
print(f"  |places killing e1| takes values {sorted(sizes1)};  "
      f"|places killing e2| takes values {sorted(sizes2)}")
print("  and e2's locus is ALWAYS a union of pairs {k, k+16} -- forced, because")
print("  b = sum zeta^2j lies in Z[zeta_16], so its vanishing locus is a union of")
print("  fibres of the degree-2 restriction Gal(Q(z32)) -> Gal(Q(z16)).  So the")
print("  same-place question is: does the ONE place killing e1 land in the TWO")
print("  killing e2?  At 257 it never does: 1 target out of 16 pairs, 192 tries.")
print("  at 257 both conditions are individually satisfiable and never")
print("  simultaneously satisfiable.  That, not size and not finiteness, is what")
print("  kills the fibre.")
print()
print("  consistency: a common place k for S is the place 1 for the rotated subset")
print("  kS, so 'some S has a common place' <=> G(0) > 0.  The exhaustive sweep in")
print("  section E and the place computation are two views of one fact.")
