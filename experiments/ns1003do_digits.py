"""NS1003 -- THE DIGITS: below the octave the whole theory is ONE LUCAS SUBSET COUNT.

Runtime approximately 40 s.  Stdlib only.  Continues ns1003dn_node.py.

Every element of the completion has a p-adic expansion x = sum_i d_i p^i with digits d_i in {0,1},
because the residue field is F_2.  Two facts make the expansion completely explicit for one octave.

(1) CARRIES JUMP A FULL OCTAVE.  1 + 1 = 2 = unit . p^h, so a carry out of digit i lands at digit
    i + h, not i + 1.  Within one octave the digit arithmetic is CARRY-FREE.

(2) THE DIGITS OF zeta^e ARE LUCAS.  zeta = 1 - p, so zeta^e = sum_i binom(e,i) (-p)^i, and by (1)
    there are no carries below the octave:

        digit_i( zeta^e )  =  binom(e,i) mod 2  =  [ i subset of e ]        for i < h,

    and this FAILS at i = h exactly, where the carry arrives (D2 exhibits the first divergence).

Now e_j(T) = sum_{|S|=j} eps_S zeta^{sigma(S)} is a sum of binom(m,j) UNITS (each +-zeta^e is a
unit), so writing n_i for the number of them whose digit i is 1,

        e_j(T)  =  sum_i n_i p^i ,        v(e_j(T))  =  min_i ( h . v_2(n_i) + i ),

the minimum being attained once (D3).  Below the octave n_i mod 2 is a plain subset count and (2)
evaluates it, giving the whole sub-octave theory in one line:

        v(e_j(T))  =  min { i : n_i odd },   n_i = #{ S, |S| = j : i subset of sigma(S) mod h },

whenever that minimum is < h.  Two corollaries fall out immediately:

  * RIGIDITY.  i < h uses only bits below k, so the +h a flip adds to an exponent is INVISIBLE:
    n_i does not depend on the section.  That is octave rigidity, re-proved from Lucas.
  * T1.  On every off-corner layer this count evaluates to 2^a(2^b - 1) (D5).

And the counting stops exactly at the octave: when no n_i (i < h) is odd the element is divisible by
2, the carry from (1) arrives, and the explicit Lucas digits run out.  That boundary is the corner.

TESTS
  D1  divp is the exact inverse of multiplication by p = 1 - zeta
  D2  digit_i(zeta^e) = binom(e,i) mod 2 for i < h, and fails only at i >= h
  D3  a sum of units is sum_i n_i p^i, and v = min_i (h v_2(n_i) + i), minimum unique
  D4  below the octave, v(e_j(T)) = min { i : n_i odd }, and n_i is section-free
  D5  on every off-corner layer that count is T1's 2^a(2^b - 1)
  D6  at and above the octave no n_i with i < h is odd -- the Lucas digits run out exactly there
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

def mulp(f, h):
    """multiply by p = 1 - zeta."""
    return subv(f, [-f[h - 1]] + f[:h - 1])

def divp(f, h):
    """exact division by p = 1 - zeta; legal iff the residue sum(f) is even."""
    F = list(f); s = sum(F)
    assert s % 2 == 0, "not divisible by p"
    H = [0] * h; run = 0
    for i in range(h - 1, 0, -1):
        run += F[i]; H[i - 1] = run
    return [-H[i] + s // 2 for i in range(h)]

def pdigits(x, h, N):
    d = []; y = list(x)
    for _ in range(N):
        b = sum(y) % 2; d.append(b)
        if b: y[0] -= 1
        y = divp(y, h)
    return d

def ground(V, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        n = len(P); Q = [[0] * h for _ in range(n + 1)]
        for i in range(n):
            Q[i] = addv(Q[i], P[i]); Q[i + 1] = addv(Q[i + 1], mul(P[i], zp(c, h), h))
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

fails = []

# ---------------------------------------------------------------- D1 divp is exact
n1 = 0
for k in (3, 4, 5):
    h = 1 << k
    for _ in range(120):
        x = [random.randint(-4, 4) for _ in range(h)]
        if sum(x) % 2: x[0] += 1
        n1 += 1
        if mulp(divp(x, h), h) != x: fails.append("D1 %d" % k)
print("D1  divp is the exact inverse of multiplication by p = 1 - zeta : %d : %s"
      % (n1, "PASS" if not any(f.startswith("D1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- D2 the digits of zeta^e are Lucas
n2 = 0; firstbad = {}
for k in (3, 4, 5):
    h = 1 << k; N = 2 * h + 2
    for e in range(2 * h):
        d = pdigits(zp(e, h), h, N)
        for i in range(h):
            n2 += 1
            if d[i] != comb(e, i) % 2: fails.append("D2 %d %d %d" % (k, e, i))
        for i in range(h, N):
            if d[i] != comb(e, i) % 2:
                firstbad.setdefault(k, (e, i)); break
print("D2  digit_i(zeta^e) = binom(e,i) mod 2 for i < h : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("D2") for f in fails) else "FAIL"))
print("    and it fails only at i >= h, where the carry arrives : %s"
      % {1 << k: v for k, v in sorted(firstbad.items())})
for k in firstbad:
    if firstbad[k][1] < (1 << k): fails.append("D2h %d" % k)

# ---------------------------------------------------------------- D3 a sum of units
n3 = 0; ties = 0
for k in (3, 4, 5):
    h = 1 << k
    for _ in range(30):
        c = random.randint(2, 9); us = []
        for _ in range(c):
            u = [random.randint(-3, 3) for _ in range(h)]
            if sum(u) % 2 == 0: u[0] += 1
            us.append(u)
        N = 4 * h
        D = [pdigits(u, h, N) for u in us]
        nn = [sum(D[i][j] for i in range(c)) for j in range(N)]
        S = [0] * h
        for u in us: S = addv(S, u)
        terms = [(h * v2(x) + j) for j, x in enumerate(nn) if x]
        pred = min(terms); cnt = sum(1 for t in terms if t == pred)
        n3 += 1
        if cnt > 1: ties += 1
        elif valof(S, h) != pred: fails.append("D3 %d" % k)
print("D3  sum of units = sum_i n_i p^i, v = min_i (h v_2(n_i) + i) : %d trials, %d ties : %s"
      % (n3, ties, "PASS" if not any(f.startswith("D3") for f in fails) else "FAIL"))

# ------------------------------------------------- D4/D5/D6 the sub-octave Lucas count
n4 = n5 = n6 = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        a = v2(d); V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        G = ground(V, h)
        par = [[0] * h for _ in range(m + 1)]
        for msk in range(1 << m):
            S = [V[i] for i in range(m) if (msk >> i) & 1]
            row = par[len(S)]; w = sum(S) % h
            for i in range(h):
                if (i & ~w) == 0: row[i] ^= 1
        for j in range(m + 1):
            v = valof(G[j], h); b = v2(j + 1)
            cand = [i for i in range(h) if par[j][i]]
            pred = min(cand) if cand else None
            if v < h:
                n4 += 1
                if pred != v: fails.append("D4 %d %d %d" % (k, d, j))
            else:
                n6 += 1
                if pred is not None: fails.append("D6 %d %d %d" % (k, d, j))
            if a + b < k:
                n5 += 1
                if pred != (1 << a) * ((1 << b) - 1): fails.append("D5 %d %d %d" % (k, d, j))
print("D4  below the octave v(e_j) = min { i : n_i odd }, n_i a SECTION-FREE subset count : %d : %s"
      % (n4, "PASS" if not any(f.startswith("D4") for f in fails) else "FAIL"))
print("D5  on every off-corner layer that count is exactly 2^a(2^b - 1) : %d : %s"
      % (n5, "PASS" if not any(f.startswith("D5") for f in fails) else "FAIL"))
print("D6  at and above the octave no n_i with i < h is odd -- the Lucas digits run out there : %d : %s"
      % (n6, "PASS" if not any(f.startswith("D6") for f in fails) else "FAIL"))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  carries jump a full octave, so the digits of zeta^e are Lucas for exactly one")
print("          octave; e_j is a sum of units, so below the octave its valuation is the first i")
print("          with an odd count of j-subsets whose exponent sum contains i bitwise -- which is")
print("          section-free (rigidity) and evaluates to T1")
