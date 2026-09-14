"""NS1003 -- THE FOLD AS ONE POLYNOMIAL IDENTITY, AND WHY THE 2-ADIC SIDE CANNOT SAMPLE ITSELF.

Runtime approximately 10 s.  Stdlib only.

THE QUESTION.  Is there a smarter way to prove a unique commitment than shipping a Merkle path --
via a polynomial, or via the path itself?  There is one, it is exact, and it has a hard ceiling.
Both halves are measured here.

PART A -- THE FOLD IS A POLYNOMIAL IDENTITY, NOT A POINTWISE RULE.
experiments/ns1003cv_crystalline_path.py lines 15-22 define the crystalline merge pointwise:

    parent (y = x^2) :   f'(y)  =  ( f(x) + f(-x) ) / 2          <- THE UNIT DIVISION
    witness          :   g'(y)  =  ( f(x) - f(-x) ) / (2x)

Writing f(X) = f_e(X^2) + X f_o(X^2) shows f' = f_e and g' = f_o, so the SAME merge holds as an
identity of polynomials of degree < n:

    2  f'(X^2)  =  f(X) + f(-X),        2X g'(X^2)  =  f(X) - f(-X).

One whole LEVEL of the tree -- n/2 nodes -- is therefore ONE identity, not n/2 node checks.  Both
are verified below over Z and over F_p.

PART B -- WHAT THAT BUYS, AND WHAT IT DOES NOT.
Schwartz-Zippel: a wrong f' survives a random z in F with probability at most deg/|F|.  So the
CONSISTENCY OF THE FOLD costs 2 field elements per level along the chain z, z^2, z^4, ...
At the prize instance (n = 2^20, |F| = r ~ 2^255) that is ~1.3 KB for the whole tower at 2^-230.

It does NOT buy the commitment.  The verifier still has to OBTAIN f(z) and f(-z) at a point it
chose, and the identity says nothing about where those values come from.  That needs a Merkle tree
over the domain (a hash assumption), or a polynomial commitment (a different assumption), or the
counting bound.  The identity compresses the FOLD; it does not compress the BINDING.  The tamper
test below is run in exactly that honest form: the values are handed over, and only consistency is
checked.

This route is not new -- it is FRI.  CRYSTALLINE.md says so in its own words: "the FRI commit phase
is a randomized shadow of Crystalline's canonical fold (the same butterflies, with challenges where
Crystalline has digits)".

PART C -- WHY CRYSTALLINE CANNOT SUPPLY ITS OWN RANDOMNESS.  e f g = phi(n).
Randomness has to come from somewhere.  The natural hope is the 2-adic side: harvest challenges
from the places above 2 and keep the protocol coin-free.  That is impossible at the prize instance,
and the reason is a conservation law.  For n = 2^a m with m odd, in Q(zeta_n):

    e = phi(2^a)            the ramification index  =  v(2)  =  THE REGISTER (the octave)
    f = ord_m(2)            the residue degree
    g = phi(m)/ord_m(2)     the NUMBER OF PLACES ABOVE 2  =  THE SAMPLING SPACE
    and                     e * f * g = phi(n) = [Q(zeta_n):Q].

The degree is a fixed budget.  Spending all of it on ramification -- which is exactly what gives
the octave v(2) = h -- leaves g = 1: ONE place above 2, nothing to sample.  At n = 2^20:
e = 524288, f = 1, g = 1.  The structure that gives crystalline its unconditional binding is the
structure that denies it randomness; they are the same index.  The table below measures the
trade-off across n, and shows that a large g always costs the register.

AND THE INSTANCE HAS NO CHOICE.  The prize fixes the smooth domain as mu_{2^20} in F_r, so n = 2^20
exactly.  g = 1 is forced by the problem statement, not chosen.

CONCLUSION.  Short / information-theoretic / no-coins: pick two.  g = 1 is the mechanism.

The prize is not proved.
"""
import random
from math import gcd

random.seed(1003)
fails = []

# ---- PART A : the identity ----------------------------------------------------------------------
def split(f):
    """f -> (f_e, f_o) with f(X) = f_e(X^2) + X f_o(X^2)."""
    return f[0::2], f[1::2]

def subst_sq(p, n):
    """p(X) -> p(X^2), as a coefficient list of length n."""
    o = [0] * n
    for i, c in enumerate(p): o[2 * i] = c
    return o

def negate_arg(f):
    """f(X) -> f(-X)."""
    return [c if i % 2 == 0 else -c for i, c in enumerate(f)]

def shift(p, n):
    """p(X) -> X*p(X)."""
    return [0] + p[:n - 1]

print("PART A  the fold as a polynomial identity")
okA = okB = 0; nA = 0
for n in (8, 16, 64, 256, 1024):
    for _ in range(5):
        f = [random.randrange(-1000, 1000) for _ in range(n)]
        fe, fo = split(f)
        lhs1 = [2 * c for c in subst_sq(fe, n)]
        rhs1 = [a + b for a, b in zip(f, negate_arg(f))]
        lhs2 = [2 * c for c in shift(subst_sq(fo, n), n)]
        rhs2 = [a - b for a, b in zip(f, negate_arg(f))]
        nA += 1
        if lhs1 == rhs1: okA += 1
        else: fails.append("A1 n=%d" % n)
        if lhs2 == rhs2: okB += 1
        else: fails.append("A2 n=%d" % n)
print("   2 f'(X^2)  = f(X) + f(-X)   as POLYNOMIALS : %d/%d" % (okA, nA))
print("   2X g'(X^2) = f(X) - f(-X)   as POLYNOMIALS : %d/%d" % (okB, nA))
print("   => one whole LEVEL of the fold is ONE identity of degree < n, not n/2 node checks.")
print()

# ---- PART B : the random-point check, honest form ------------------------------------------------
P = (1 << 61) - 1                      # a prime, big enough to see the 2^-k behaviour

def ev(p, z, P):
    a = 0
    for c in reversed(p): a = (a * z + c) % P
    return a

print("PART B  the random-point check  --  consistency only, values handed over")
n = 1024; LEV = 10
f = [random.randrange(P) for _ in range(n)]
# honest chain: z, z^2, z^4, ... ; at each level check 2 f_{l+1}(z^2) = f_l(z) + f_l(-z)
cur = f; z = random.randrange(2, P); okchain = True
for lev in range(LEV):
    fe, fo = split(cur)
    lhs = (2 * ev(fe, z * z % P, P)) % P
    rhs = (ev(cur, z, P) + ev(cur, (P - z) % P, P)) % P
    if lhs != rhs: okchain = False
    cur = fe; z = z * z % P
print("   honest chain of %d levels, one point z -> z^2 -> z^4 ... : %s"
      % (LEV, "all consistent" if okchain else "FAILED"))
if not okchain: fails.append("B honest chain")

TR = 4000; caught = 0
for _ in range(TR):
    g0 = [random.randrange(P) for _ in range(64)]
    fe, _ = split(g0)
    bad = list(fe); j = random.randrange(len(bad)); bad[j] = (bad[j] + random.randrange(1, P)) % P
    z = random.randrange(2, P)
    lhs = (2 * ev(bad, z * z % P, P)) % P
    rhs = (ev(g0, z, P) + ev(g0, (P - z) % P, P)) % P
    if lhs != rhs: caught += 1
print("   tampered parent caught at one random z : %d/%d   (miss rate %.2e, bound deg/|F| = %.2e)"
      % (caught, TR, 1 - caught / TR, 32 / P))
if caught < TR - 5: fails.append("B tamper detection")

print()
print("   Schwartz-Zippel at n = 2^20, 21 levels:")
for name, bits in (("F_r (BLS12-381)", 255), ("64-bit field", 64), ("31-bit field", 31)):
    print("      %-18s per level 2^-%-4d   over 21 levels 2^-%.1f"
          % (name, bits - 20, bits - 20 - 4.4))
print("   cost of the FOLD-CONSISTENCY proof: 2 field elements per level")
print("      21 levels * 2 * 32 bytes = %d bytes  (~%.1f KB)" % (21 * 2 * 32, 21 * 2 * 32 / 1024.0))
print("   [FENCE] this is the fold, NOT the commitment.  The verifier must still OBTAIN f(z), f(-z)")
print("           at a point it chose -- a Merkle tree (hash assumption), a polynomial commitment")
print("           (another assumption), or the counting bound.  The identity compresses the fold;")
print("           it does not compress the binding.  This route is FRI.")
print()

# ---- PART C : e f g = phi(n) ----------------------------------------------------------------------
def phi(n):
    r = n; p = 2; m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r

def order2(m):
    if m == 1: return 1
    o = 1; x = 2 % m
    while x != 1: x = x * 2 % m; o += 1
    return o

print("PART C  e f g = phi(n)  --  the register and the sampling space are the same budget")
print()
print("   %-16s %-10s %-10s %-8s %-8s %-10s %s"
      % ("n", "phi(n)", "e = v(2)", "f", "g", "e*f*g", "what you get"))
rows = [2**20, 2**10, 2**4, 3 * 2**18, 5 * 2**18, 7 * 2**17, 7, 31, 127, 73, 8191, 3 * 5 * 7 * 11]
okC = 0
for n in rows:
    a = 0; m = n
    while m % 2 == 0: m //= 2; a += 1
    e = phi(2 ** a) if a else 1
    f = order2(m)
    g = phi(m) // f
    ok = (e * f * g == phi(n))
    if ok: okC += 1
    else: fails.append("C efg n=%d" % n)
    note = ("TOTALLY RAMIFIED: max register, NO sampling" if g == 1 and e > 1 else
            "UNRAMIFIED: sampling, NO register" if e == 1 else
            "split: %d places, register %d" % (g, e))
    print("   %-16d %-10d %-10d %-8d %-8d %-10d %s" % (n, phi(n), e, f, g, e * f * g, note))
print()
print("   e*f*g = phi(n) on all %d rows : %s" % (len(rows), "OK" if okC == len(rows) else "FAIL"))
print()
print("   THE PRIZE INSTANCE.  The smooth domain is mu_{2^20} in F_r, so n = 2^20 and m = 1:")
print("      e = %d   f = 1   g = 1." % phi(2 ** 20))
print("      ONE place above 2.  There is nothing to sample.  g = 1 is FORCED by the instance.")
print("      And e = phi(n) is exactly why v(2) = h -- the octave -- exists at all.")
print("      The register and the sampling space are the same index, spent one way or the other.")
print()
print("   COROLLARY (the trilemma, with a mechanism).")
print("      short + sound          -> randomness from F_r          = FRI, 2^-230, assumption-based")
print("      info-theoretic + short -> external coins (ZZ-projection), 6.7-10.8 KB paths")
print("      info-theoretic + no coins -> the counting bound, 33.4 MB at the prize instance")
print("      Pick two.  g = 1 is why you cannot have three.")
print()
print("FAIL: %s" % sorted(set(fails))[:6] if fails else "PASS  (A) (B) (C)")
print("The prize is not proved.")
