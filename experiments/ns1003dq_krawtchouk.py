"""NS1003 -- THE KRAWTCHOUK CONSTRAINT: a gap forces the flip weight, for ANY leaf set.

Runtime approximately 30 s.  Stdlib only.  Uses the binomial form of ns1003dp_binomial.py.

The binomial form says e_j(T) = sum_i (-1)^i N_i p^i with N_i = sum_{|S|=j} eps_S binom(sigma(S), i).
Its FIRST coefficient does not see the exponents at all:

        N_0  =  sum_{|S| = j} eps_S  =  [z^j] (1-z)^f (1+z)^{m-f}  =  K_j(f; m),

the KRAWTCHOUK POLYNOMIAL, with f = |F| the flip weight.  So, for ANY leaf set of size m, ANY layer
and ANY section,

    (KR)     K_j(|F|; m) != 0   ==>   e_j(T) != 0 .

A gap therefore forces |F| to be an INTEGER ROOT of K_j -- which is exactly the object in Lloyd's
theorem for perfect codes.  Two families of roots exist, and both are proved by palindromy of
P(z) = (1-z)^f (1+z)^{m-f}, whose reciprocal is z^m P(1/z) = (-1)^f P(z):

    * j ODD   : K_j(m-x;m) = (-1)^j K_j(x;m), so x = m/2 is a root (m even).
    * f ODD   : P is ANTI-palindromic, P_j = -P_{m-j}, so the middle coefficient j = m/2 vanishes.

MEASURED: for m = 2^k - 2 with k <= 8 there are NO OTHER integer roots.  Hence for the leaf sets this
campaign cares about:

    * every EVEN layer is free -- K_j has no integer root at all -- for every leaf set and section;
    * a gap at an odd layer j != m/2 forces  |F| = m/2  exactly;
    * a gap at the middle layer j = m/2 forces  |F| odd.

That is a reduction of (K1) to one weight class, and it is completely general: it never mentions the
wall pair, the conductor, or the exponents.

THE NEXT MOMENT.  N_1 = sum_S eps_S sigma(S) also has a closed form.  Splitting sum_S eps_S sigma(S)
by which leaf is present,

        N_1  =  B . K_{j-1}(f; m-1)  -  A . K_{j-1}(f-1; m-1),    A = sum_{c in F} c,  B = sum_{c notin F} c,

so a gap pins the flip set's EXPONENT SUM as well as its size.  Each further N_i = 0 pins one more
moment of F, and there are many more equations than F has degrees of freedom -- which is why gaps are
hard to build, though that heuristic is not a proof.

TESTS
  KR1  N_0 = K_j(f;m), exhaustively on small m
  KR2  the two palindromy identities, and the two root families they force
  KR3  for m = 2^k - 2, k <= 8: no integer roots beyond those two families
  KR4  N_1 = B K_{j-1}(f;m-1) - A K_{j-1}(f-1;m-1)
  KR5  the consequence: every even layer is free for every leaf set and section
"""
import random, sys
from math import comb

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

# ---------------------------------------------------------------- KR5 every even layer is free
n5 = 0
for k in range(3, 9):
    m = (1 << k) - 2
    for j in range(0, m + 1, 2):
        for f in range(m + 1):
            n5 += 1
            if K(j, f, m) == 0: fails.append("KR5 %d %d %d" % (m, j, f))
print("KR5  every EVEN layer is free: K_j(f;m) is never zero, for every leaf set and every")
print("     section : %d cells : %s"
      % (n5, "PASS" if not any(f.startswith("KR5") for f in fails) else "FAIL"))

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  a gap forces the flip weight to be a Krawtchouk root: impossible at even layers,")
print("          and at odd layers it forces |F| = m/2 (or |F| odd at the middle layer).  This is")
print("          general -- it never mentions the wall, the conductor, or the exponents.")
