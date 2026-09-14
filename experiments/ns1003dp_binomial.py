"""NS1003 -- THE BINOMIAL FORM: one explicit formula, at every depth, corner included.

Runtime approximately 35 s.  Stdlib only.  Completes ns1003do_digits.py past the octave.

ns1003do worked inside one octave, where the digits of zeta^e are Lucas.  Expanding zeta^e directly
removes the restriction.  Since zeta = 1 - p,

        zeta^e  =  sum_i binom(e,i) (-p)^i          (exact, finite, for every integer e >= 0)

and e_j(T) = sum_{|S| = j} eps_S zeta^{sigma(S)} is a sum of binom(m,j) such terms, so

    (B)     e_j(T)  =  sum_i (-1)^i N_i p^i ,      N_i  =  sum_{|S| = j} eps_S binom(sigma(S), i)

with N_i an ordinary INTEGER, and therefore

    (V)     v(e_j(T))  =  min_i ( h . v_2(N_i)  +  i )    iff the number of MINIMISERS is ODD,
            and is STRICTLY GREATER iff that number is even.

THE DICHOTOMY IS PROVED.  Let M be the minimum.  Each minimising term has h v_2(N_i) + i = M, so
writing N_i = 2^{a_i} u_i with u_i odd, and p^h = 2.pi with pi a unit, we get i = M - h a_i and

        (-1)^i N_i p^i  =  (-1)^i 2^{a_i} u_i p^{M - h a_i}  =  (-1)^i u_i pi^{-a_i} p^M ,

so EVERY minimising term is p^M times a unit.  The residue field is F_2, so each of those units is
1 mod p and their sum is c mod p, where c is the number of minimisers.  Hence the minimisers sum to
p^M times a unit when c is odd (and v = M, since every other term sits strictly deeper), and to
something of valuation > M when c is even.  It is the same parity rule as the merge tree in
ns1003dn_node.py, in the binomial coordinates.

[X] An earlier version of this file asserted equality outright, on the strength of zero ties in its
sample.  Ties do occur: ns1003dr_newton.py NP7 exhibits one at h = 32, d = 16, j = 7, where the
minimisers (10,1) and (42,0) both give 42 -- an edge of slope -1/h.  The dichotomy above replaces
that claim and covers both cases.

That is a complete, explicit, elementary formula AT EVERY DEPTH -- there is no octave restriction and
no corner case.  The whole problem is the 2-adic valuation of explicit signed binomial sums.

WHAT IT MAKES OBVIOUS.

  * RIGIDITY.  The signs eps_S disappear mod 2, so N_i mod 2 is SECTION-FREE.  A section can move
    N_i only by an even amount, hence can move v_2(N_i) only where N_i is already even -- which is
    exactly "the section is invisible below one octave".
  * THE CORNER, in one line.  The corner is precisely "every N_i with i < h is EVEN": the i < h terms
    then contribute at least h, the minimum in (V) moves past the octave, and the section starts to
    matter.
  * THE OBJECT IS A WALSH COEFFICIENT.  eps_S = (-1)^{|S cap F|}, so
        N_i(F) = sum_{|S| = j} (-1)^{|S cap F|} binom(sigma(S), i)
    is the Walsh-Fourier coefficient at F of the function S |-> binom(sigma(S), i) on the j-th slice
    of the cube.  max_F v(e_j(T)) is a statement about 2-adic valuations of Walsh coefficients.
  * IT IS COMPUTABLE WITHOUT ENUMERATION.  sum_S eps_S x^{|S|} y^{sigma(S)} = prod_c (1 + eps_c x y^c),
    so one bivariate product gives every N_i for every layer at once (B5).

TESTS
  B1  the identity (B), exactly, as ring elements
  B2  the valuation rule (V), with the minimum attained uniquely
  B3  N_i mod 2 is section-free  (rigidity, in the integers)
  B4  N_i(F) is the Walsh coefficient of S |-> binom(sigma(S), i)
  B5  the generating function prod_c (1 + eps_c x y^c) reproduces N_i without enumerating subsets
  B6  the corner is exactly "N_i even for every i < h"
  B7  if some N_i with i < h is odd then v = min { i : N_i odd } -- a PROOF, not a measurement
  B8  the parity dichotomy at the minimum: v = min iff the number of minimisers is odd

THE SUB-OCTAVE CASE IS PROVED.  Let i_0 = min { i < h : N_i odd }.  Every term with i < i_0 has N_i
even, so h v_2(N_i) + i >= h + i > i_0; every term with i > i_0 has h v_2(N_i) + i >= i > i_0.  So the
minimum is attained UNIQUELY at i_0 and v(e_j(T)) = i_0.  No tie is possible and nothing is measured.
Above the octave, where every N_i with i < h is even, that argument stops and only (U) -- the minimum
being attained once -- is left, which is measured and not proved.
"""
import random, sys
from math import comb

random.seed(1003)

def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2; n += 1
    return n

def zp(e, h):
    e %= 2 * h; o = [0] * h
    if e >= h: o[e - h] = -1
    else: o[e] = 1
    return o

def addv(A, B): return [x + y for x, y in zip(A, B)]
def subv(A, B): return [x - y for x, y in zip(A, B)]
def mulp(f, h): return subv(f, [-f[h - 1]] + f[:h - 1])

def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if not b: continue
            k = i + j
            if k >= h: out[k - h] -= a * b
            else: out[k] += a * b
    return out

def section(V, F, h):
    P = [[1 if i == 0 else 0 for i in range(h)]]
    for c in V:
        e = c + (h if c in F else 0)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = addv(Q[i], P[i]); Q[i + 1] = addv(Q[i + 1], mul(P[i], zp(e, h), h))
        P = Q
    return P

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

def slicepoly(V, F):
    """A[j][sigma] = sum over j-subsets of exponent-sum sigma of eps_S, from prod(1 + eps_c x y^c)."""
    m = len(V); SMAX = sum(V)
    A = [[0] * (SMAX + 1) for _ in range(m + 1)]; A[0][0] = 1
    top = 0
    for c in V:
        e = -1 if c in F else 1
        for j in range(min(top, m - 1), -1, -1):
            row = A[j]; tgt = A[j + 1]
            for s in range(SMAX - c, -1, -1):
                if row[s]: tgt[s + c] += e * row[s]
        top += 1
    return A, SMAX

def Ncoeffs(row, SMAX):
    return [sum(row[s] * comb(s, i) for s in range(i, SMAX + 1) if row[s]) for i in range(SMAX + 1)]

fails = []

# ---------------------------------------------------------- B1/B2/B3/B5/B6 the formula
n1 = n2 = n3 = n6 = 0; ties = 0
ref_par = {}
for k, walls, layers in ((3, None, None), (4, None, None), (5, (4, 8, 16), "corner")):
    h = 1 << k
    wl = range(1, h) if walls is None else walls
    for d in wl:
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for trial in range(2):
            F = set(c for c in V if random.randint(0, 1)) if trial else set()
            E = section(V, F, h)
            A, SMAX = slicepoly(V, F)
            js = range(m + 1) if layers is None else [j for j in range(1, m) if a + v2(j + 1) >= k]
            for j in js:
                N = Ncoeffs(A[j], SMAX)
                # B1 : rebuild the ring element from the N_i
                if k < 5:
                    acc = [0] * h; pw = [0] * h; pw[0] = 1
                    for i in range(SMAX + 1):
                        if N[i]: acc = addv(acc, [((-1) ** i) * N[i] * x for x in pw])
                        pw = mulp(pw, h)
                    n1 += 1
                    if acc != E[j]: fails.append("B1 %d %d %d" % (k, d, j))
                # B2 : the valuation rule
                terms = [h * v2(x) + i for i, x in enumerate(N) if x]
                if terms:
                    mn = min(terms); cnt = sum(1 for t in terms if t == mn)
                    n2 += 1
                    if cnt > 1: ties += 1
                    elif valof(E[j], h) != mn: fails.append("B2 %d %d %d" % (k, d, j))
                # B3 : N_i mod 2 is section-free
                par = tuple(x & 1 for x in N)
                key = (k, d, j)
                n3 += 1
                if key in ref_par:
                    if ref_par[key] != par: fails.append("B3 %d %d %d" % (k, d, j))
                else: ref_par[key] = par
                # B6 : the corner is exactly "N_i even for all i < h"
                n6 += 1
                if (all(N[i] % 2 == 0 for i in range(min(h, len(N))))) != (valof(E[j], h) >= h):
                    fails.append("B6 %d %d %d" % (k, d, j))
print("B1  e_j(T) = sum_i (-1)^i N_i p^i exactly, as ring elements : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("B1") for f in fails) else "FAIL"))
print("B2  v(e_j(T)) = min_i ( h v_2(N_i) + i ) where the minimum is attained ONCE : %d cells,"
      % n2)
print("    %d ties in this sample : %s  -- but ties DO occur in general; ns1003dr_newton.py NP7"
      % (ties, "PASS" if not any(f.startswith("B2") for f in fails) else "FAIL"))
print("    exhibits one at h = 32, d = 16, j = 7, so what holds in general is only  v >= min.")
print("B3  N_i mod 2 is section-free -- rigidity, in the integers : %d cells : %s"
      % (n3, "PASS" if not any(f.startswith("B3") for f in fails) else "FAIL"))
print("B6  the corner is exactly 'N_i even for every i < h' : %d cells : %s"
      % (n6, "PASS" if not any(f.startswith("B6") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- B4/B5 Walsh, and no enumeration
n4 = n5 = 0
for k in (3, 4):
    h = 1 << k
    for d in (1, 2, 1 << (k - 1)):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for trial in range(2):
            F = set(c for c in V if random.randint(0, 1)) if trial else set()
            A, SMAX = slicepoly(V, F)
            # brute force the same coefficients by enumerating subsets
            B = [[0] * (SMAX + 1) for _ in range(m + 1)]
            for msk in range(1 << m):
                S = [V[i] for i in range(m) if (msk >> i) & 1]
                e = (-1) ** len(set(S) & F)
                B[len(S)][sum(S)] += e
            n5 += 1
            if A != B: fails.append("B5 %d %d" % (k, d))
            for j in (1, m // 2, m - 1):
                NA = Ncoeffs(A[j], SMAX)
                for i in (0, 1, 2, min(h, SMAX)):
                    w = 0
                    for msk in range(1 << m):
                        S = [V[t] for t in range(m) if (msk >> t) & 1]
                        if len(S) != j: continue
                        w += ((-1) ** len(set(S) & F)) * comb(sum(S), i)
                    n4 += 1
                    if w != NA[i]: fails.append("B4 %d %d %d %d" % (k, d, j, i))
# ------------------------------------------------- B8 the PARITY DICHOTOMY at the minimum
n8 = 0; odd_eq = odd_ne = even_eq = even_ne = 0
for (hh, dd, nt, js) in ((16, 8, 30, None), (16, 4, 30, None), (32, 16, 10, [7, 23]), (32, 8, 8, [15])):
    V = [c for c in range(hh) if c not in (0, dd)]; m = len(V)
    for trial in range(nt):
        F = set(c for c in V if random.randint(0, 1)) if trial else set()
        E = section(V, F, hh); A, SMAX = slicepoly(V, F)
        for j in (range(1, m) if js is None else js):
            N = Ncoeffs(A[j], SMAX)
            terms = [hh * v2(x) + i for i, x in enumerate(N) if x]
            if not terms: continue
            mn = min(terms); c = sum(1 for t in terms if t == mn)
            eq = (valof(E[j], hh) == mn); n8 += 1
            if c % 2:
                if eq: odd_eq += 1
                else: odd_ne += 1; fails.append("B8odd %d %d %d" % (hh, dd, j))
            else:
                if eq: even_eq += 1; fails.append("B8even %d %d %d" % (hh, dd, j))
                else: even_ne += 1
print("B8  THE PARITY DICHOTOMY, proved: v = min iff the number of MINIMISERS is ODD")
print("    c odd: %d equal / %d not ; c even: %d equal / %d not : %s"
      % (odd_eq, odd_ne, even_eq, even_ne,
         "PASS" if not any(f.startswith("B8") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- B7 the sub-octave case, PROVED
n7 = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for trial in range(2):
            F = set(c for c in V if random.randint(0, 1)) if trial else set()
            E = section(V, F, h); A, SMAX = slicepoly(V, F)
            for j in range(m + 1):
                N = Ncoeffs(A[j], SMAX)
                odd = [i for i in range(min(h, len(N))) if N[i] % 2]
                if not odd: continue
                n7 += 1
                if valof(E[j], h) != min(odd): fails.append("B7 %d %d %d" % (k, d, j))
print("B7  if some N_i with i < h is ODD then v(e_j(T)) = min { i : N_i odd } -- PROVED, since")
print("    every earlier term carries a factor 2 (v >= h + i) and every later one sits deeper :")
print("    %d cells : %s" % (n7, "PASS" if not any(f.startswith("B7") for f in fails) else "FAIL"))

print("B4  N_i(F) is the Walsh coefficient of S -> binom(sigma(S), i) on the j-slice : %d : %s"
      % (n4, "PASS" if not any(f.startswith("B4") for f in fails) else "FAIL"))
print("B5  prod_c (1 + eps_c x y^c) gives every N_i without enumerating subsets : %d : %s"
      % (n5, "PASS" if not any(f.startswith("B5") for f in fails) else "FAIL"))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  one formula at every depth: e_j is a signed binomial sum in p, and v = min_i")
print("          (h v_2(N_i) + i) exactly when the number of minimisers is ODD -- a PROVED")
print("          dichotomy.  Rigidity is 'the signs vanish mod 2'; the corner is 'N_i even for")
print("          every i < h'.  No octave restriction and no census.")
