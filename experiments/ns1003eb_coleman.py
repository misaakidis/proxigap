"""NS1003 -- ROUTE C TRIED: NORM-COHERENCE UP THE COLEMAN TOWER, AND WHY IT IS NOT A NEW ENGINE.

Runtime approximately 20 s.  Stdlib only.

notes/HOW_TO_PROVE_SAFETY_20260914.md ranked three shapes a proof of (K1) could take and called
route C -- norm-coherence up the Coleman tower -- "the only route that would prove (K1) outright
rather than family by family", and the only one nobody had tried.  This file tries it.  The verdict
is NEGATIVE and sharp, and the negative is worth more than the hope was.

WHAT WAS WITHDRAWN, AND WHAT RE-POSING IT CORRECTLY LOOKS LIKE.  NS1003 s60(e) withdrew the Coleman
lead because the norm in s54's identity E_T(-Y^2) = E_T~(Y)E_T~(-Y) is taken in the EVALUATION
variable Y, not in the tower parameter zeta - 1, so Coleman's setting does not transfer.  That is
right.  Re-posed in the TOWER parameter, the object is immediate: a finite set T~ of 2-adic integers
and a layer j give ONE power series

    F(X) = sum_{|S| = j} eps_S (1+X)^{sigma(S)}   in   Z_2[[X]],   sigma(S) = sum of S,

and since zeta_{2^{m+1}} = 1 - pi_m,

    e_j(T~ mod 2^{m+1})  =  F(-pi_m)      for EVERY level m, exactly.          (W1)

That IS Coleman's variable.  And F is not a new object: its coefficients are the N_i of
M.binomial_form.  THE REPOSITORY ALREADY HAD THE COLEMAN POWER SERIES, UNDER ANOTHER NAME.

WHAT THE MACHINERY THEN GIVES.  Weierstrass preparation writes F = 2^mu . P . U with P
distinguished of degree lambda, mu = min_i v_2(N_i), lambda = min{ i : v_2(N_i) = mu }.  These are
invariants of the 2-adic set ALONE -- they do not depend on the level.  The valuation of the record
is the Newton polygon of F read at slope -1/2^m:

    v(e_j(T_m))  =  min_i ( 2^m . v_2(N_i) + i )       (the banked M.parity_dichotomy)

and when lambda < 2^m that minimum is attained UNIQUELY at i = lambda, so the odd-count hypothesis
holds automatically and

    lambda < 2^m   =>   v(e_j(T_m)) = mu . 2^m + lambda   EXACTLY   =>   e_j(T_m) != 0.     (W3)

So the corner is exactly lambda(F) >= 2^m, and for a fixed 2-adic set the valuation is CONSTANT in
m once 2^m > lambda (W4, checked m = 3..9).

AND HERE IS WHAT KILLS IT.  mu(F) = 0, ALWAYS.  A finite set of DISTINCT integers has a UNIQUE
maximal j-subset sum -- the j largest elements -- so the top coefficient N_D is +-1 and is odd.
Hence mu = 0 for every set, every layer, every section and EVERY LIFT (W2).  The Iwasawa mu-invariant
is vacuous here; the mu.2^m growth never happens; the law degenerates to v = lambda; and lambda is
exactly the banked i_0 = min{ i : N_i odd }.  Route C's upper bound is therefore

    v(e_j(T)) <= i_0 ,

which is M.v_le_i0 -- ALREADY REFUTED in the ledger.  Its failure mode is the same one: an even
minimiser count.  ROUTE C IS NOT AN INDEPENDENT ENGINE.  It is M.parity_dichotomy in Iwasawa
coordinates.

AND THE FAMILY IS NOT NORM-COHERENT (W6).  N_{K_{m+1}/K_m}(e_j(T_{m+1})) != e_j(T_m) in every case
tested.  The correct identity is different in kind: with sigma : zeta -> -zeta sending the section F
to F xor (odd classes),

    N(e_j(T_F))  =  e_j(T_F) . e_j(T_{F xor odd}) ,

a product of two records at the SAME level, not the record one level down.  So there is no
norm-coherent sequence and no Coleman power series in his sense; the F above is a SPECIALISATION
series, a strictly weaker object, and Coleman's interpolation theorem has nothing to act on.  What
IS coherent is the VALUATION -- v(x_{m+1}) = v(x_m), because both equal lambda -- and that is a
consequence of level-independence, not of norm-coherence.  Reading the matching valuations as
evidence for coherence would be the mistake this file exists to prevent.

WHAT SURVIVES.  One theorem, and it is worth keeping: mu = 0 identically, so the corner is exactly
lambda(F) >= 2^m, and any future attempt to extract growth from an Iwasawa mu-invariant is dead on
arrival.  W7 records the exact criterion for mu >= 1 and why no set of distinct integers meets it.

TESTS
  W1  F(-pi_m) = e_j(T_m), exactly, at every level
  W2  mu = 0 always: the maximal j-subset sum is unique, so N_D = +-1
  W3  lambda < 2^m => unique minimiser => v = mu.2^m + lambda; failures are exactly lambda >= 2^m
  W4  level-independence: v(e_j(T_m)) constant in m for a fixed 2-adic set
  W5  the corner is lambda >= 2^m, and v <= lambda is not a theorem (M.v_le_i0, refuted)
  W6  NOT norm-coherent, and the replacement identity N(e_j(T_F)) = e_j(T_F).e_j(T_{F xor odd})
  W7  mu >= 1 <=> every j-subset-sum value has even multiplicity -- never, for distinct integers

The prize is not proved.
"""
import sys
from math import comb
from itertools import combinations

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def recs(Tl, h, flip=()):
    """all e_j of {eps_s zeta^s : s in Tl} in Z[zeta_2h]."""
    P = [[0] * h]; P[0][0] = 1
    for s in Tl:
        e = (s + (h if s in flip else 0)) % (2 * h)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], e, h))]
        P = Q
    return P

def mulr(A, B, h):
    o = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: o[k - h] -= a * b
            else: o[k] += a * b
    return o

_CB = {}
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o

def valof(D, h):
    if not any(D): return float('inf')
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def v2(x):
    if x == 0: return float('inf')
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

def Fseries(Tl, j, flip=()):
    """the Coleman-variable power series F(X) = sum_S eps_S (1+X)^{sigma(S)} : its coefficients N_i."""
    sg = []
    for S in combinations(Tl, j):
        e = 1
        for s in S:
            if s in flip: e = -e
        sg.append((sum(S), e))
    D = max(s for s, _ in sg)
    N = [sum(e * comb(s, i) for s, e in sg if s >= i) for i in range(D + 1)]
    return N, D

def iwa(N):
    nz = [i for i, x in enumerate(N) if x]
    if not nz: return None
    mu = min(v2(N[i]) for i in nz)
    lam = min(i for i in nz if v2(N[i]) == mu)
    return mu, lam

INF = float('inf')
fails = []
SETS = [([0, 1, 3, 6], 2), ([0, 1, 3, 6], 3), ([0, 1, 2, 5, 7], 2), ([0, 1, 2, 5, 7], 3),
        ([1, 2, 3, 5, 6, 7], 3), ([0, 3, 5, 6, 9, 10], 3), ([0, 1, 4, 11], 2)]

# ---------------------------------------------------------------- W1  the identification
n1 = 0
for Tl, j in SETS:
    N, D = Fseries(Tl, j)
    for m in (3, 4, 5, 6):
        h = 1 << m
        acc = [0] * h; pw = [0] * h; pw[0] = 1
        pi = [0] * h; pi[0] = 1; pi[1] = -1                # pi = 1 - zeta
        for i in range(D + 1):
            if N[i]: acc = [a + ((-1) ** i) * N[i] * b for a, b in zip(acc, pw)]
            pw = mulr(pw, pi, h)
        n1 += 1
        if acc != recs(Tl, h)[j]: fails.append("W1 %s %d %d" % (Tl, j, m))
print("W1  F(-pi_m) = e_j(T_m) exactly, at every level : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("W1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- W2  mu = 0 always
print("W2  mu = 0 ALWAYS -- the maximal j-subset sum is unique, so N_D = +-1")
print("    %-20s %-4s %-6s %-8s %-10s %-14s" % ("T~", "j", "mu", "lambda", "deg F", "N_D"))
for Tl, j in SETS:
    for flip in ((), tuple(Tl[::2])):
        N, D = Fseries(Tl, j, flip)
        mu, lam = iwa(N)
        if mu != 0: fails.append("W2 %s %d" % (Tl, j))
        if abs(N[D]) != 1: fails.append("W2 top %s %d" % (Tl, j))
        if not flip:
            print("    %-20s %-4d %-6d %-8d %-10d %-14d" % (str(Tl), j, mu, lam, D, N[D]))
print("    and with a section (signs on alternate elements) : mu = 0 there too : %s"
      % ("PASS" if not any(f.startswith("W2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- W3/W4/W5  the law and its limit
print("W3/W4/W5  v = min_i(2^m.v_2(N_i)+i);  lambda < 2^m => unique minimiser => v = mu.2^m+lambda")
print("    %-20s %-4s %-7s %-6s %-30s" % ("T~", "j", "lambda", "mu", "v at m = 3..9  (* = lambda >= 2^m)"))
n3 = 0; corner = 0
for Tl, j in SETS:
    N, D = Fseries(Tl, j); mu, lam = iwa(N)
    row = []
    for m in range(3, 10):
        h = 1 << m
        v = valof(recs(Tl, h)[j], h)
        poly = min(h * v2(N[i]) + i for i in range(D + 1) if N[i])
        cnt = sum(1 for i in range(D + 1) if N[i] and h * v2(N[i]) + i == poly)
        n3 += 1
        if cnt % 2 == 1 and v != poly: fails.append("W3 poly %s %d %d" % (Tl, j, m))
        if lam < h:
            if cnt != 1: fails.append("W3 uniq %s %d %d" % (Tl, j, m))
            if v != mu * h + lam: fails.append("W3 law %s %d %d" % (Tl, j, m))
            row.append("%d" % v)
        else:
            corner += 1; row.append("%d*" % v)
    print("    %-20s %-4d %-7d %-6d %-30s" % (str(Tl), j, lam, mu, " ".join(row)))
print("    %d cells, %d of them in the corner (lambda >= 2^m) : %s"
      % (n3, corner, "PASS" if not any(f.startswith("W3") for f in fails) else "FAIL"))
print("    v is CONSTANT in m once 2^m > lambda -- the level-independence of (mu,lambda).")

# ---------------------------------------------------------------- W6  not norm-coherent
print("W6  NORM-COHERENCE: N_{K_{m+1}/K_m}(e_j(T_{m+1})) vs e_j(T_m)")
print("    %-20s %-4s %-4s %-12s %-12s %-14s %-22s"
      % ("T~", "j", "m", "v(x_{m+1})", "v(x_m)", "N == x_m ?", "N == x.x^sigma at level m"))
n6 = 0; coh = 0
for Tl, j in SETS[:5]:
    for m in (3, 4, 5):
        h = 1 << m; H = 2 * h
        xm = recs(Tl, h)[j]; xM = recs(Tl, H)[j]
        NN = mulr(xM, [c if i % 2 == 0 else -c for i, c in enumerate(xM)], H)
        even = all(NN[i] == 0 for i in range(1, H, 2))
        pull = [NN[2 * i] for i in range(h)] if even else None
        n6 += 1
        if not even: fails.append("W6 even %s %d %d" % (Tl, j, m))
        if pull == xm: coh += 1
        # the replacement identity, at level m: N(e_j) = e_j(T_F) . e_j(T_{F xor odd})
        odd = tuple(s for s in Tl if s % 2)
        rhs = mulr(xm, recs(Tl, h, flip=odd)[j], h)
        lhsN = mulr(xm, [c if i % 2 == 0 else -c for i, c in enumerate(xm)], h)
        okrep = (lhsN == rhs)
        if not okrep: fails.append("W6 rep %s %d %d" % (Tl, j, m))
        if m == 3:
            print("    %-20s %-4d %-4d %-12s %-12s %-14s %-22s"
                  % (str(Tl), j, m, valof(xM, H), valof(xm, h), pull == xm, okrep))
print("    %d cells: norm-coherent in %d of them; the replacement identity holds in all : %s"
      % (n6, coh, "PASS" if not any(f.startswith("W6") for f in fails) else "FAIL"))
if coh: fails.append("W6 coherent")
print("    the VALUATIONS do match (both equal lambda) -- that is level-independence, NOT coherence.")

# ---------------------------------------------------------------- W7  when could mu >= 1?
print("W7  mu >= 1  <=>  every j-subset-sum VALUE has EVEN multiplicity  (distinct degrees =>")
print("    the (1+X)^sigma are independent over F_2).  For DISTINCT integers the maximum is")
print("    attained once, so it never happens:")
print("    %-20s %-4s %-14s %-16s %-12s" % ("T~", "j", "max mult", "max sum unique", "mu"))
for Tl, j in SETS:
    sg = [sum(S) for S in combinations(Tl, j)]
    mx = max(sg); N, D = Fseries(Tl, j); mu, lam = iwa(N)
    print("    %-20s %-4d %-14d %-16s %-12d"
          % (str(Tl), j, max(sg.count(x) for x in set(sg)), sg.count(mx) == 1, mu))
    if sg.count(mx) != 1 or mu != 0: fails.append("W7 %s %d" % (Tl, j))

print()
if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  route C re-posed correctly, and it is M.parity_dichotomy in Iwasawa coordinates.")
print("          mu = 0 identically, so the corner is exactly lambda >= 2^m and the upper bound it")
print("          yields is the already-refuted v <= i_0.  The family is not norm-coherent.")
print("The prize is not proved.")
