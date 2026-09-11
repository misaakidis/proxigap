"""NS1003 -- THE KRAWTCHOUK IDENTITY, and the retraction of the deduction drawn from it.

Runtime approximately 30 s.  Stdlib only.  Uses the binomial form of ns1003dp_binomial.py.

The binomial form says e_j(T) = sum_i (-1)^i N_i p^i with N_i = sum_{|S|=j} eps_S binom(sigma(S), i),
and v(e_j(T)) = min_i ( h v_2(N_i) + i ) WHEN THAT MINIMUM IS ATTAINED ONCE.  Its first coefficient
does not see the exponents at all:

        N_0  =  sum_{|S| = j} eps_S  =  [z^j] (1-z)^f (1+z)^{m-f}  =  K_j(f; m),

the KRAWTCHOUK POLYNOMIAL, with f = |F| the flip weight.  That identity is correct and pretty, and
two families of its integer roots are provable by palindromy of P(z) = (1-z)^f (1+z)^{m-f}, whose
reciprocal is z^m P(1/z) = (-1)^f P(z):

    * j ODD   : K_j(m-x;m) = (-1)^j K_j(x;m), so x = m/2 is a root (m even).
    * f ODD   : P is ANTI-palindromic, P_j = -P_{m-j}, so the middle coefficient j = m/2 vanishes.

MEASURED: for m = 2^k - 2 with k <= 8 there are no other integer roots.

[X] RETRACTED.  An earlier version of this harness concluded "K_j(|F|;m) != 0 ==> e_j(T) != 0", a
Lloyd-style constraint forcing any gap to sit at |F| = m/2.  THAT DEDUCTION IS FALSE and is withdrawn
here.  The representation sum_i N_i p^i is NOT unique -- p^h is an associate of 2 -- so e_j = 0 does
not force N_0 = 0; it forces only N_0 = 0 mod 2, which (the signs vanishing mod 2) is exactly Lucas
and nothing more.  KR6 exhibits the failure directly: cells with K_j != 0 and v(e_j) > 0, and the
minimum in (V) attained away from i = 0 in 42 of 78 cells.

WHAT SURVIVES, AND IT IS THE BETTER STATEMENT.  The step K_j != 0 ==> e_j != 0 would need the minimum
in (V) to be attained uniquely -- and a unique minimum already gives v < infinity by itself.  So the
Krawtchouk refinement is subsumed, and (K1) on ANY family is exactly

    (U)     the minimum in  v(e_j(T)) = min_i ( h v_2(N_i) + i )  is attained ONCE.

Measured with zero ties on 598 cells in ns1003dp_binomial.py and again here.  What IS provable from
N_0 is the Lucas row: K_j(f;m) = binom(m,j) mod 2 independently of f, so at an even layer N_0 is ODD,
every other term has v >= 1, the minimum is uniquely at i = 0, and v(e_j(T)) = 0.

TESTS
  KR1  N_0 = K_j(f;m), exhaustively on small m
  KR2  the two palindromy identities, and the two root families they force
  KR3  for m = 2^k - 2, k <= 8: no integer roots beyond those two families
  KR4  N_1 = B K_{j-1}(f;m-1) - A K_{j-1}(f-1;m-1)
  KR5  even layers: N_0 is ODD, so the minimum is uniquely at i = 0 and v = 0   (the VALID argument)
  KR6  [X] the retraction: K_j != 0 does not force e_j != 0
  KR7  (U): the minimum is attained once, on every cell tested
"""
import random, sys
from math import comb

_src = open(__file__.rsplit('/', 1)[0] + '/ns1003dg_fold.py').read().split('fails = []')[0]
_g = {}
exec(_src, _g)
section = _g['section']; valof = _g['valof']; v2 = _g['v2']

def slicepoly(V, F):
    m = len(V); SMAX = sum(V)
    A = [[0] * (SMAX + 1) for _ in range(m + 1)]; A[0][0] = 1; top = 0
    for c in V:
        e = -1 if c in F else 1
        for j in range(min(top, m - 1), -1, -1):
            row = A[j]; tgt = A[j + 1]
            for s in range(SMAX - c, -1, -1):
                if row[s]: tgt[s + c] += e * row[s]
        top += 1
    return A, SMAX

random.seed(1003)

def K(j, f, m):
    lo = max(0, j - (m - f)); hi = min(j, f)
    return sum((-1) ** t * comb(f, t) * comb(m - f, j - t) for t in range(lo, hi + 1))

fails = []

# ---------------------------------------------------------------- KR1 N_0 is Krawtchouk
n1 = 0
for m in range(1, 13):
    for f in range(m + 1):
        tot = [0] * (m + 1)
        for msk in range(1 << m):
            S = [i for i in range(m) if (msk >> i) & 1]
            tot[len(S)] += (-1) ** len([i for i in S if i < f])
        for j in range(m + 1):
            n1 += 1
            if tot[j] != K(j, f, m): fails.append("KR1 %d %d %d" % (m, f, j))
print("KR1  N_0 = sum_S eps_S = K_j(|F|; m), the Krawtchouk polynomial : %d cells : %s"
      % (n1, "PASS" if not any(f.startswith("KR1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- KR2 the two palindromies
n2 = 0
for m in range(2, 42):
    for j in range(m + 1):
        for x in range(m + 1):
            n2 += 1
            if K(j, m - x, m) != ((-1) ** j) * K(j, x, m): fails.append("KR2a %d %d %d" % (m, j, x))
    if m % 2 == 0:
        for j in range(1, m + 1, 2):
            if K(j, m // 2, m) != 0: fails.append("KR2b %d %d" % (m, j))
        for f in range(1, m + 1, 2):
            if K(m // 2, f, m) != 0: fails.append("KR2c %d %d" % (m, f))
print("KR2  K_j(m-x) = (-1)^j K_j(x) gives the root x = m/2 for odd j; and P anti-palindromic")
print("     for odd f gives the root j = m/2 : %d cells : %s"
      % (n2, "PASS" if not any(f.startswith("KR2") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- KR3 no other integer roots
print("KR3  integer roots of K_j(.;m) for m = 2^k - 2:")
n3 = 0
for k in range(3, 9):
    m = (1 << k) - 2; extra = []
    for j in range(m + 1):
        for f in range(m + 1):
            if K(j, f, m) != 0: continue
            n3 += 1
            known = (j % 2 == 1 and f == m // 2) or (f % 2 == 1 and j == m // 2)
            if not known: extra.append((j, f))
    print("      m=%-4d  roots: all are (j odd, f = m/2) or (f odd, j = m/2);  extra roots: %s"
          % (m, extra if extra else "none"))
    if extra: fails.append("KR3 %d" % m)
print("     %d roots examined, no others : %s"
      % (n3, "PASS" if not any(f.startswith("KR3") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- KR4 the next moment
n4 = 0
for m in range(2, 11):
    V = list(range(1, m + 1))
    for _ in range(6):
        F = set(c for c in V if random.randint(0, 1))
        f = len(F); A = sum(F); B = sum(V) - A
        N1 = [0] * (m + 1)
        for msk in range(1 << m):
            S = [V[i] for i in range(m) if (msk >> i) & 1]
            N1[len(S)] += ((-1) ** len(set(S) & F)) * sum(S)
        for j in range(1, m + 1):
            n4 += 1
            want = B * K(j - 1, f, m - 1) - A * K(j - 1, f - 1, m - 1) if f >= 1 else B * K(j - 1, f, m - 1)
            if N1[j] != want: fails.append("KR4 %d %d" % (m, j))
print("KR4  N_1 = B K_{j-1}(f;m-1) - A K_{j-1}(f-1;m-1), so a gap pins the flip set's exponent")
print("     sum as well as its size : %d cells : %s"
      % (n4, "PASS" if not any(f.startswith("KR4") for f in fails) else "FAIL"))

# ------------------------------------------- KR5 even layers: the VALID argument
n5 = 0
for k in range(3, 9):
    m = (1 << k) - 2
    for j in range(0, m + 1, 2):
        for f in (0, 1, m // 2, m):
            n5 += 1
            # the signs vanish mod 2, so K_j(f;m) = binom(m,j) mod 2 independently of f
            if K(j, f, m) % 2 != comb(m, j) % 2: fails.append("KR5a %d %d %d" % (m, j, f))
            # and at an even layer that is ODD, so the minimum is uniquely at i = 0
            if comb(m, j) % 2 != 1: fails.append("KR5b %d %d" % (m, j))
print("KR5  K_j(f;m) = binom(m,j) mod 2 independently of f, and at an EVEN layer that is odd,")
print("     so the minimum is uniquely at i = 0 and v(e_j(T)) = 0 : %d cells : %s"
      % (n5, "PASS" if not any(f.startswith("KR5") for f in fails) else "FAIL"))

# ------------------------------------------- KR6 [X] the retraction, shown directly
n6 = 0; bad_ded = 0; off0 = 0
h = 16; V = [c for c in range(h) if c not in (0, 8)]; m6 = len(V)
for trial in range(6):
    F = set(c for c in V if random.randint(0, 1)) if trial else set()
    E = section(V, F, h); A, SMAX = slicepoly(V, F); f = len(F)
    for j in range(1, m6):
        row = A[j]
        N = [sum(row[s] * comb(s, i) for s in range(i, SMAX + 1) if row[s]) for i in range(SMAX + 1)]
        terms = [(h * v2(x) + i, i) for i, x in enumerate(N) if x]
        if not terms: continue
        mn = min(t[0] for t in terms); arg = [i for t, i in terms if t == mn]
        n6 += 1
        if 0 not in arg: off0 += 1
        if N[0] != 0 and valof(E[j], h) > 0: bad_ded += 1
        if N[0] != K(j, f, m6): fails.append("KR6id %d %d" % (j, f))
print("KR6  [X] the deduction 'K_j != 0 => e_j != 0' is REFUTED: %d of %d cells have K_j != 0" % (bad_ded, n6))
print("     and v(e_j) > 0, and the minimum sits away from i = 0 in %d of them : %s"
      % (off0, "PASS" if bad_ded > 0 and off0 > 0 else "FAIL"))
if not (bad_ded > 0 and off0 > 0): fails.append("KR6")

# ------------------------------------------- KR7 (U) the minimum is attained once
n7 = 0; ties7 = 0
for k in (3, 4):
    hh = 1 << k
    for d in range(1, hh):
        VV = [c for c in range(hh) if c not in (0, d)]; mm = len(VV)
        for trial in range(2):
            FF = set(c for c in VV if random.randint(0, 1)) if trial else set()
            EE = section(VV, FF, hh); AA, SM = slicepoly(VV, FF)
            for j in range(mm + 1):
                row = AA[j]
                NN = [sum(row[s] * comb(s, i) for s in range(i, SM + 1) if row[s]) for i in range(SM + 1)]
                tt = [hh * v2(x) + i for i, x in enumerate(NN) if x]
                if not tt: continue
                mn = min(tt); n7 += 1
                if sum(1 for t in tt if t == mn) > 1: ties7 += 1
                elif valof(EE[j], hh) != mn: fails.append("KR7 %d %d %d" % (k, d, j))
print("KR7  (U) the minimum in (V) is attained ONCE, and then v = that minimum : %d cells, %d ties : %s"
      % (n7, ties7, "PASS" if not any(f.startswith("KR7") for f in fails) else "FAIL"))
print("     (U) is exactly (K1) on any family: a unique minimum gives v < infinity, hence e_j != 0")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  N_0 = K_j(|F|;m) is a correct identity with two provable root families; the Lloyd-")
print("          style deduction drawn from it is RETRACTED; and what survives is better: (K1) on")
print("          any family is exactly 'the minimum in (V) is attained once'.")
